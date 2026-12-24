package main

import (
	"crypto/sha256"
	"errors"
	"io"
	"io/fs"
	"os"
	"path/filepath"
	"regexp"
	"sort"
	"strings"
	"sync"
	"sync/atomic"
)

type dupeFile struct {
	Path  string `json:"path"`
	Mtime int64  `json:"mtime"`
	mnano int64
	info  os.FileInfo
}

type dupeGroup struct {
	Size  int64      `json:"size"`
	Cat   string     `json:"cat"`
	Files []dupeFile `json:"files"`
}

type dupeState struct {
	mu      sync.Mutex
	groups  []*dupeGroup
	path    string
	done    bool
	running atomic.Bool
	cancel  atomic.Bool
	seen    atomic.Int64
	todo    atomic.Int64
	read    atomic.Int64
}

var dupes dupeState

func startDupes(path string, minSize int64) error {
	path, err := cleanDir(path)
	if err != nil {
		return err
	}
	if !dupes.running.CompareAndSwap(false, true) {
		return errors.New("Die Suche läuft schon.")
	}
	dupes.cancel.Store(false)
	dupes.seen.Store(0)
	dupes.todo.Store(0)
	dupes.read.Store(0)
	go func() {
		defer dupes.running.Store(false)
		g := findDupes(path, max(minSize, 1))
		if dupes.cancel.Load() {
			return
		}
		dupes.mu.Lock()
		dupes.groups, dupes.path, dupes.done = g, path, true
		dupes.mu.Unlock()
	}()
	return nil
}

func dupesStatus() any {
	dupes.mu.Lock()
	defer dupes.mu.Unlock()
	// Kopie, damit das JSON nicht mit trashDupes kollidiert.
	groups := []dupeGroup{}
	var waste int64
	for _, g := range dupes.groups {
		waste += g.Size * int64(len(g.Files)-1)
		if len(groups) < 400 {
			groups = append(groups, dupeGroup{g.Size, g.Cat, append([]dupeFile(nil), g.Files...)})
		}
	}
	return map[string]any{"running": dupes.running.Load(), "done": dupes.done, "path": dupes.path, "seen": dupes.seen.Load(),
		"todo": dupes.todo.Load(), "read": dupes.read.Load(), "groups": groups, "total": len(dupes.groups), "waste": waste}
}

// Ordner, in denen Kopien normal sind und Löschen Programme kaputt macht.
var dupeSkip = map[string]bool{"appdata": true, "node_modules": true, "$recycle.bin": true, "windows": true,
	"program files": true, "program files (x86)": true, "programdata": true, "system volume information": true,
	"steamapps": true, "venv": true, "site-packages": true, "__pycache__": true}

func findDupes(root string, minSize int64) []*dupeGroup {
	bySize := map[int64][]dupeFile{}
	filepath.WalkDir(root, func(p string, d fs.DirEntry, err error) error {
		if dupes.cancel.Load() {
			return filepath.SkipAll
		}
		if err != nil {
			if d != nil && d.IsDir() {
				return filepath.SkipDir
			}
			return nil
		}
		if d.IsDir() {
			if p != root && (dupeSkip[strings.ToLower(d.Name())] || strings.HasPrefix(d.Name(), ".") || skipDir(p)) {
				return filepath.SkipDir
			}
			return nil
		}
		if d.Type()&^os.ModeIrregular != 0 {
			return nil
		}
		info, err := d.Info()
		if err != nil || info.Size() < minSize || isCloudOnly(info) {
			return nil
		}
		dupes.seen.Add(1)
		bySize[info.Size()] = append(bySize[info.Size()], dupeFile{p, info.ModTime().Unix(), info.ModTime().UnixNano(), info})
		return nil
	})

	type job struct {
		size  int64
		files []dupeFile
	}
	jobs := make(chan job)
	var out []*dupeGroup
	var mu sync.Mutex
	var wg sync.WaitGroup
	for range 4 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for j := range jobs {
				for _, similar := range split(j.files, j.size, false) {
					same := [][]dupeFile{similar}
					if j.size > 2*edge {
						dupes.todo.Add(j.size * int64(len(similar)))
						same = split(similar, j.size, true)
					}
					for _, fs := range same {
						sort.Slice(fs, func(a, b int) bool { return likelierOriginal(fs[a], fs[b]) })
						mu.Lock()
						out = append(out, &dupeGroup{j.size, catNames[category(fs[0].Path)], fs})
						mu.Unlock()
					}
				}
			}
		}()
	}
	for size, files := range bySize {
		if len(files) > 1 && !dupes.cancel.Load() {
			if files = dropHardlinks(files); len(files) > 1 {
				jobs <- job{size, files}
			}
		}
	}
	close(jobs)
	wg.Wait()
	sort.Slice(out, func(i, j int) bool {
		return out[i].Size*int64(len(out[i].Files)-1) > out[j].Size*int64(len(out[j].Files)-1)
	})
	return out
}

var copyName = regexp.MustCompile(`(?i)(kopie|copy|sicherung|backup|\(\d+\))`)

// likelierOriginal: ältere zuerst. Kopieren erhält das Datum oft, dann entscheiden Name und Ort.
func likelierOriginal(a, b dupeFile) bool {
	if a.Mtime != b.Mtime {
		return a.Mtime < b.Mtime
	}
	score := func(p string) (n int) {
		if copyName.MatchString(filepath.Base(filepath.Dir(p)) + "/" + filepath.Base(p)) {
			n += 2
		}
		for _, f := range userFolders()[:2] { // Downloads und Desktop sind eher Ablage als Zuhause
			if within(p, f[1]) {
				n++
			}
		}
		return
	}
	if sa, sb := score(a.Path), score(b.Path); sa != sb {
		return sa < sb
	}
	if len(a.Path) != len(b.Path) {
		return len(a.Path) < len(b.Path)
	}
	return a.Path < b.Path
}

func dropHardlinks(files []dupeFile) []dupeFile {
	if len(files) > 200 { // paarweiser Vergleich wäre zu teuer; Inhalt wird trotzdem geprüft
		return files
	}
	var keep []dupeFile
next:
	for _, f := range files {
		// Frisch abfragen: die Datei-ID aus der Ordnerliste ist nicht auf jedem Dateisystem gefüllt.
		info, err := os.Lstat(longPath(f.Path))
		if err != nil {
			continue
		}
		f.info = info
		for _, k := range keep {
			if os.SameFile(f.info, k.info) {
				continue next
			}
		}
		keep = append(keep, f)
	}
	return keep
}

const edge = 64 << 10

func split(files []dupeFile, size int64, full bool) [][]dupeFile {
	m := map[[32]byte][]dupeFile{}
	for _, f := range files {
		if dupes.cancel.Load() {
			return nil
		}
		if h, err := hashFile(f.Path, size, full); err == nil {
			m[h] = append(m[h], f)
		}
	}
	var out [][]dupeFile
	for _, g := range m {
		if len(g) > 1 {
			out = append(out, g)
		}
	}
	return out
}

// hashFile liest entweder alles oder nur Anfang und Ende (schneller Vorfilter).
func hashFile(path string, size int64, full bool) (sum [32]byte, err error) {
	f, err := os.Open(longPath(path))
	if err != nil {
		return
	}
	defer f.Close()
	h := sha256.New()
	if full {
		buf := make([]byte, 1<<20)
		for {
			if dupes.cancel.Load() {
				return sum, errors.New("abgebrochen")
			}
			n, e := f.Read(buf)
			h.Write(buf[:n])
			dupes.read.Add(int64(n))
			if e == io.EOF {
				break
			}
			if e != nil {
				return sum, e
			}
		}
	} else if size <= 2*edge {
		if _, err = io.Copy(h, f); err != nil {
			return
		}
	} else {
		if _, err = io.CopyN(h, f, edge); err != nil {
			return
		}
		if _, err = f.Seek(-edge, io.SeekEnd); err != nil {
			return
		}
		if _, err = io.Copy(h, f); err != nil {
			return
		}
	}
	h.Sum(sum[:0])
	return
}

// trashDupes garantiert, dass von jeder Gruppe mindestens eine unveränderte Datei bleibt.
func trashDupes(paths []string) (any, error) {
	want := map[string]bool{}
	for _, p := range paths {
		want[p] = true
	}
	unchanged := func(f dupeFile, size int64) bool {
		st, err := os.Lstat(longPath(f.Path))
		return err == nil && st.Mode().IsRegular() && st.Size() == size && st.ModTime().UnixNano() == f.mnano
	}
	dupes.mu.Lock()
	defer dupes.mu.Unlock()
	var del []string
	skipped := []trashFail{}
	for _, g := range dupes.groups {
		var drop []string
		keeper := false
		for _, f := range g.Files {
			same := unchanged(f, g.Size)
			switch {
			case !want[f.Path]:
				keeper = keeper || same
			case same:
				drop = append(drop, f.Path)
			default:
				skipped = append(skipped, trashFail{f.Path, "wurde seit der Suche verändert"})
			}
		}
		if keeper {
			del = append(del, drop...)
			continue
		}
		for _, p := range drop {
			skipped = append(skipped, trashFail{p, "es bliebe keine Kopie übrig"})
		}
	}
	res := trashPaths(del)
	res.Failed = append(res.Failed, skipped...)
	gone := map[string]bool{}
	for _, p := range res.Done {
		gone[p] = true
	}
	var left []*dupeGroup
	for _, g := range dupes.groups {
		var fs []dupeFile
		for _, f := range g.Files {
			if !gone[f.Path] {
				fs = append(fs, f)
			}
		}
		if g.Files = fs; len(fs) > 1 {
			left = append(left, g)
		}
	}
	dupes.groups = left
	return res, nil
}
