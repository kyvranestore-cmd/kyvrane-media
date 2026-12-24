package main

import (
	"container/heap"
	"crypto/sha1"
	"encoding/hex"
	"encoding/json"
	"errors"
	"math"
	"os"
	"path/filepath"
	"runtime"
	"sort"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const (
	catOther = iota
	catVideo
	catImage
	catAudio
	catDoc
	catApp
	catArchive
	catCode
	numCats
)

var catNames = [numCats]string{"other", "video", "image", "audio", "doc", "app", "archive", "code"}

var extCat = func() map[string]uint8 {
	m := map[string]uint8{}
	for c, exts := range map[uint8]string{
		catVideo:   "mp4 mkv avi mov wmv webm m4v flv mpg mpeg m2ts vob 3gp mts",
		catImage:   "jpg jpeg png gif webp bmp tif tiff heic heif avif svg psd ai raw cr2 cr3 nef arw dng ico xcf blend",
		catAudio:   "mp3 wav flac aac ogg m4a wma opus aiff mid midi flp als",
		catDoc:     "pdf doc docx xls xlsx ppt pptx txt md rtf odt ods odp csv epub mobi pages numbers key",
		catApp:     "exe msi dll sys msix appx msixbundle appxbundle pak vpk bsp uasset ucas utoc bundle assets forge bin so apk jar bat cmd lib",
		catArchive: "zip rar 7z tar gz bz2 xz zst iso img cab tgz vhd vhdx vmdk vdi wim esd bak",
		catCode:    "js ts jsx tsx py go rs c h cpp hpp cs java kt php rb html css scss json xml yml yaml toml sh ps1 sql ipynb lua vue map",
	} {
		for _, e := range strings.Fields(exts) {
			m[e] = c
		}
	}
	return m
}()

func category(name string) uint8 {
	return extCat[strings.ToLower(strings.TrimPrefix(filepath.Ext(name), "."))]
}

type node struct {
	name   string
	parent *node
	kids   []*node
	size   int64
	mtime  int64
	files  int32
	dir    bool
	cat    uint8 // bei Ordnern: die Kategorie mit dem meisten Platz
}

func (n *node) path() string {
	if n.parent == nil {
		return n.name
	}
	parts := []string{}
	for ; n.parent != nil; n = n.parent {
		parts = append(parts, n.name)
	}
	var b strings.Builder
	b.WriteString(n.name)
	for i := len(parts) - 1; i >= 0; i-- {
		if s := b.String(); !os.IsPathSeparator(s[len(s)-1]) {
			b.WriteByte(filepath.Separator)
		}
		b.WriteString(parts[i])
	}
	return b.String()
}

type scanState struct {
	mu      sync.RWMutex // schützt den Baum und alles unterhalb
	root    *node
	path    string
	growth  []growthRow
	since   int64
	took    float64
	err     string
	running atomic.Bool
	cancel  atomic.Bool
	files   atomic.Int64
	bytes   atomic.Int64
	denied  atomic.Int64
	cloud   atomic.Int64
	current atomic.Pointer[string]
}

var scan scanState

func startScan(path string) error {
	path, err := cleanDir(path)
	if err != nil {
		return err
	}
	if !scan.running.CompareAndSwap(false, true) {
		return errors.New("Es läuft schon ein Scan.")
	}
	scan.cancel.Store(false)
	scan.files.Store(0)
	scan.bytes.Store(0)
	scan.denied.Store(0)
	scan.cloud.Store(0)
	go func() {
		defer scan.running.Store(false)
		start := time.Now()
		root := walkTree(path)
		if scan.cancel.Load() {
			return
		}
		aggregate(root)
		growth, since := compareSnapshot(root)
		scan.mu.Lock()
		scan.root, scan.path, scan.growth, scan.since, scan.took = root, path, growth, since, time.Since(start).Seconds()
		scan.mu.Unlock()
	}()
	return nil
}

func cleanDir(path string) (string, error) {
	path = strings.Trim(strings.TrimSpace(path), `"`)
	if len(path) == 2 && path[1] == ':' {
		path += `\`
	}
	if !filepath.IsAbs(path) {
		return "", errors.New("Bitte einen vollständigen Pfad angeben.")
	}
	path = filepath.Clean(path)
	if st, err := os.Stat(path); err != nil || !st.IsDir() {
		return "", errors.New("Diesen Ordner gibt es nicht: " + path)
	}
	return path, nil
}

// walkTree liest den Baum parallel ein. Links und Junctions werden nie verfolgt.
func walkTree(path string) *node {
	root := &node{name: path, dir: true}
	sem := make(chan struct{}, max(8, runtime.NumCPU()*2))
	var wg sync.WaitGroup
	var walk func(n *node, p string)
	walk = func(n *node, p string) {
		if scan.cancel.Load() {
			return
		}
		entries, err := os.ReadDir(longPath(p))
		if err != nil {
			scan.denied.Add(1)
		}
		scan.current.Store(&p)
		n.kids = make([]*node, 0, len(entries))
		var files, bytes int64
		for _, e := range entries {
			if e.IsDir() {
				full := filepath.Join(p, e.Name())
				if skipDir(full) {
					continue
				}
				k := &node{name: e.Name(), parent: n, dir: true}
				n.kids = append(n.kids, k)
				select {
				case sem <- struct{}{}:
					wg.Add(1)
					go func() {
						defer func() { <-sem; wg.Done() }()
						walk(k, full)
					}()
				default:
					walk(k, full)
				}
				continue
			}
			if e.Type()&^os.ModeIrregular != 0 {
				continue
			}
			info, err := e.Info()
			if err != nil {
				continue
			}
			size := info.Size()
			if isCloudOnly(info) { // liegt nur online, belegt hier nichts
				scan.cloud.Add(size)
				size = 0
			}
			n.kids = append(n.kids, &node{name: e.Name(), parent: n, size: size, mtime: info.ModTime().Unix(), files: 1, cat: category(e.Name())})
			files++
			bytes += size
		}
		scan.files.Add(files)
		scan.bytes.Add(bytes)
	}
	walk(root, path)
	wg.Wait()
	return root
}

func aggregate(n *node) [numCats]int64 {
	var sums [numCats]int64
	if !n.dir {
		sums[n.cat] = n.size
		return sums
	}
	n.size, n.files, n.mtime = 0, 0, 0
	for _, k := range n.kids {
		s := aggregate(k)
		for i := range sums {
			sums[i] += s[i]
		}
		n.size += k.size
		n.files += k.files
		n.mtime = max(n.mtime, k.mtime)
	}
	n.cat = 0
	for i := range sums {
		if sums[i] > sums[n.cat] {
			n.cat = uint8(i)
		}
	}
	sort.Slice(n.kids, func(a, b int) bool { return n.kids[a].size > n.kids[b].size })
	return sums
}

func scanStatus() any {
	cur := ""
	if p := scan.current.Load(); p != nil {
		cur = *p
	}
	scan.mu.RLock()
	defer scan.mu.RUnlock()
	return map[string]any{"running": scan.running.Load(), "files": scan.files.Load(), "bytes": scan.bytes.Load(),
		"denied": scan.denied.Load(), "cloud": scan.cloud.Load(), "current": cur, "done": scan.root != nil,
		"path": scan.path, "took": scan.took, "growth": scan.growth, "since": scan.since}
}

// lookup findet den Knoten zu einem Pfad; der Aufrufer hält scan.mu.
func lookup(path string) *node {
	n := scan.root
	if n == nil {
		return nil
	}
	if path == "" || samePath(path, n.name) {
		return n
	}
	rel, err := filepath.Rel(n.name, path)
	if err != nil || strings.HasPrefix(rel, "..") {
		return nil
	}
next:
	for _, part := range strings.Split(rel, string(filepath.Separator)) {
		for _, k := range n.kids {
			if samePath(k.name, part) {
				n = k
				continue next
			}
		}
		return nil
	}
	return n
}

// forget nimmt einen gelöschten Pfad aus dem Baum und korrigiert alle Summen darüber.
func forget(path string) {
	scan.mu.Lock()
	defer scan.mu.Unlock()
	n := lookup(path)
	if n == nil || n.parent == nil {
		return
	}
	for i, k := range n.parent.kids {
		if k == n {
			n.parent.kids = append(n.parent.kids[:i:i], n.parent.kids[i+1:]...)
			break
		}
	}
	for p := n.parent; p != nil; p = p.parent {
		p.size -= n.size
		p.files -= n.files
	}
}

type treeNode struct {
	Name  string     `json:"n"`
	Size  int64      `json:"s"`
	Files int32      `json:"f"`
	Dir   bool       `json:"d,omitempty"`
	Cat   string     `json:"c"`
	Rest  int        `json:"r,omitempty"` // Anzahl zusammengefasster Kleinteile
	Kids  []treeNode `json:"k,omitempty"`
}

func treeView(path string) (any, error) {
	scan.mu.RLock()
	defer scan.mu.RUnlock()
	n := lookup(path)
	if n == nil {
		return nil, errors.New("Dieser Ordner ist nicht im Scan.")
	}
	least := n.size / 2500
	var build func(n *node, depth int) treeNode
	build = func(n *node, depth int) treeNode {
		t := treeNode{Name: n.name, Size: n.size, Files: n.files, Dir: n.dir, Cat: catNames[n.cat]}
		if depth == 0 {
			return t
		}
		var rest treeNode
		var restCats [numCats]int64
		for _, k := range n.kids {
			if k.size == 0 {
				continue
			}
			if k.size < least || len(t.Kids) >= 400 {
				rest.Size += k.size
				rest.Files += k.files
				rest.Rest++
				restCats[k.cat] += k.size
				continue
			}
			t.Kids = append(t.Kids, build(k, depth-1))
		}
		if rest.Rest > 0 {
			best := 0
			for i, s := range restCats {
				if s > restCats[best] {
					best = i
				}
			}
			rest.Cat = catNames[best]
			t.Kids = append(t.Kids, rest)
		}
		return t
	}
	var sums [numCats]int64
	var sum func(*node)
	sum = func(n *node) {
		if !n.dir {
			sums[n.cat] += n.size
		}
		for _, k := range n.kids {
			sum(k)
		}
	}
	sum(n)
	cats := map[string]int64{}
	for i, s := range sums {
		cats[catNames[i]] = s
	}
	return map[string]any{"path": n.path(), "root": scan.root.name, "tree": build(n, 5), "cats": cats}, nil
}

type query struct {
	Under, Text, Cat, Sort string
	MinSize, OlderDays     int64
	Limit                  int
	Dirs                   bool
}

type fileRow struct {
	Path  string `json:"path"`
	Name  string `json:"name"`
	Size  int64  `json:"size"`
	Mtime int64  `json:"mtime"`
	Cat   string `json:"cat"`
	Dir   bool   `json:"dir"`
	Lock  bool   `json:"lock"`
}

type topK struct {
	items []*node
	less  func(a, b *node) bool
}

func (t *topK) Len() int           { return len(t.items) }
func (t *topK) Less(i, j int) bool { return t.less(t.items[i], t.items[j]) }
func (t *topK) Swap(i, j int)      { t.items[i], t.items[j] = t.items[j], t.items[i] }
func (t *topK) Push(x any)         { t.items = append(t.items, x.(*node)) }
func (t *topK) Pop() any {
	x := t.items[len(t.items)-1]
	t.items = t.items[:len(t.items)-1]
	return x
}

func findFiles(q query) (any, error) {
	scan.mu.RLock()
	defer scan.mu.RUnlock()
	start := lookup(q.Under)
	if start == nil {
		return nil, errors.New("Noch kein Scan vorhanden.")
	}
	if q.Limit <= 0 || q.Limit > 500 {
		q.Limit = 200
	}
	words := strings.Fields(strings.ToLower(q.Text))
	newest := int64(math.MaxInt64)
	if q.OlderDays > 0 {
		newest = time.Now().Unix() - q.OlderDays*86400
	}
	top := &topK{less: func(a, b *node) bool { return a.size < b.size }}
	if q.Sort == "new" {
		top.less = func(a, b *node) bool { return a.mtime < b.mtime }
	}
	var hits, bytes int64
	var walk func(*node)
	walk = func(n *node) {
		for _, k := range n.kids {
			if k.dir {
				walk(k)
				if !q.Dirs {
					continue
				}
			}
			if k.size < q.MinSize || k.mtime > newest || (q.Cat != "" && (k.dir || catNames[k.cat] != q.Cat)) {
				continue
			}
			if len(words) > 0 {
				low := strings.ToLower(k.name)
				miss := false
				for _, w := range words {
					if !strings.Contains(low, w) {
						miss = true
						break
					}
				}
				if miss {
					continue
				}
			}
			hits++
			if !k.dir {
				bytes += k.size
			}
			if top.Len() < q.Limit {
				heap.Push(top, k)
			} else if top.less(top.items[0], k) {
				top.items[0] = k
				heap.Fix(top, 0)
			}
		}
	}
	walk(start)
	sort.Slice(top.items, func(i, j int) bool { return top.less(top.items[j], top.items[i]) })
	rows := make([]fileRow, 0, top.Len())
	for _, n := range top.items {
		p := n.path()
		rows = append(rows, fileRow{p, n.name, n.size, n.mtime, catNames[n.cat], n.dir, protected(p) != ""})
	}
	return map[string]any{"rows": rows, "hits": hits, "bytes": bytes}, nil
}

// ---- Vergleich mit dem letzten Scan ----

type growthRow struct {
	Path  string `json:"path"`
	Delta int64  `json:"delta"`
	Size  int64  `json:"size"`
}

type snapshot struct {
	Time int64
	Dirs map[string]int64
}

func compareSnapshot(root *node) ([]growthRow, int64) {
	h := sha1.Sum([]byte(strings.ToLower(root.name)))
	file := filepath.Join(configDir, "scan-"+hex.EncodeToString(h[:6])+".json")
	now := snapshot{time.Now().Unix(), map[string]int64{}}
	var collect func(*node, int)
	collect = func(n *node, depth int) {
		if !n.dir || (n.size < 20<<20 && n.parent != nil) {
			return
		}
		now.Dirs[n.path()] = n.size
		if depth < 6 {
			for _, k := range n.kids {
				collect(k, depth+1)
			}
		}
	}
	collect(root, 0)
	var old snapshot
	if b, err := os.ReadFile(file); err == nil {
		json.Unmarshal(b, &old)
	}
	// Alten Stand 12 h behalten, sonst löscht ein zweiter Scan sofort den Vergleich.
	if now.Time-old.Time > 12*3600 {
		if b, err := json.Marshal(now); err == nil {
			os.WriteFile(file, b, 0o600)
		}
	}
	if old.Time == 0 {
		return []growthRow{}, 0
	}
	return diffDirs(old.Dirs, now.Dirs), old.Time
}

// diffDirs meldet nur den tiefsten Ordner, der eine Änderung im Wesentlichen erklärt.
func diffDirs(old, now map[string]int64) []growthRow {
	delta := map[string]int64{}
	for p, s := range now {
		delta[p] = s - old[p]
	}
	for p, s := range old {
		if _, still := now[p]; !still {
			delta[p] = -s
		}
	}
	abs := func(n int64) int64 { return max(n, -n) }
	explained := map[string]bool{}
	for p, d := range delta {
		parent := filepath.Dir(p)
		pd, has := delta[parent]
		if has && parent != p && abs(d) >= 20<<20 && (d > 0) == (pd > 0) && abs(d) >= abs(pd)*7/10 {
			explained[parent] = true
		}
	}
	rows := []growthRow{}
	for p, d := range delta {
		if abs(d) >= 20<<20 && !explained[p] {
			rows = append(rows, growthRow{p, d, now[p]})
		}
	}
	sort.Slice(rows, func(i, j int) bool { return abs(rows[i].Delta) > abs(rows[j].Delta) })
	return rows[:min(len(rows), 12)]
}
