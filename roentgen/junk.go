package main

import (
	"io/fs"
	"os"
	"path/filepath"
	"strings"
	"sync"
	"time"
)

// junkRule: Globs auf Ordner, deren Inhalt Programme jederzeit neu anlegen.
type junkRule struct {
	ID, Name, Desc string
	Globs          []string
	MinAge         time.Duration
	Default        bool
	Match          string // optional: nur Dateien mit diesem Muster
}

type junkItem struct {
	ID      string `json:"id"`
	Name    string `json:"name"`
	Desc    string `json:"desc"`
	Size    int64  `json:"size"`
	Files   int64  `json:"files"`
	Default bool   `json:"default"`
}

const trashID = "recycle"

func junkDirs(r junkRule) []string {
	home, _ := os.UserHomeDir()
	var out []string
	for _, g := range r.Globs {
		if !filepath.IsAbs(g) { // Umgebungsvariable fehlte
			continue
		}
		m, _ := filepath.Glob(g)
		for _, d := range m {
			st, err := os.Lstat(d)
			if err != nil || !st.IsDir() || within(home, d) || strings.Count(d, string(filepath.Separator)) < 2 {
				continue
			}
			out = append(out, d)
		}
	}
	return out
}

// eachJunk ruft fn für jede löschbare Datei und danach dirFn für alte Ordner (tiefste zuerst).
func eachJunk(r junkRule, fn func(p string, size int64), dirFn func(p string)) {
	limit := time.Now().Add(-r.MinAge)
	for _, root := range junkDirs(r) {
		var dirs []string
		filepath.WalkDir(root, func(p string, d fs.DirEntry, err error) error {
			if err != nil {
				if d != nil && d.IsDir() {
					return filepath.SkipDir
				}
				return nil
			}
			info, err := d.Info()
			if err != nil {
				return nil
			}
			if d.IsDir() {
				if p != root && !info.ModTime().After(limit) {
					dirs = append(dirs, p)
				}
				return nil
			}
			if !d.Type().IsRegular() || info.ModTime().After(limit) {
				return nil
			}
			if r.Match != "" {
				if hit, _ := filepath.Match(r.Match, strings.ToLower(d.Name())); !hit {
					return nil
				}
			}
			fn(p, info.Size())
			return nil
		})
		if dirFn != nil && r.Match == "" {
			for i := len(dirs) - 1; i >= 0; i-- {
				dirFn(dirs[i])
			}
		}
	}
}

func measureJunk() []junkItem {
	rules := junkRules()
	items := make([]junkItem, len(rules))
	var wg sync.WaitGroup
	for i, r := range rules {
		wg.Add(1)
		go func() {
			defer wg.Done()
			it := junkItem{ID: r.ID, Name: r.Name, Desc: r.Desc, Default: r.Default}
			eachJunk(r, func(_ string, s int64) { it.Size += s; it.Files++ }, nil)
			items[i] = it
		}()
	}
	wg.Wait()
	out := []junkItem{}
	for _, it := range items {
		if it.Files > 0 {
			out = append(out, it)
		}
	}
	if size, n := recycleBin(); n > 0 {
		out = append(out, junkItem{trashID, "Papierkorb", "Endgültig leeren. Danach ist nichts mehr wiederherstellbar.", size, n, false})
	}
	return out
}

func cleanJunk(ids []string) any {
	var freed, count, locked int64
	want := map[string]bool{}
	for _, id := range ids {
		want[id] = true
	}
	for _, r := range junkRules() {
		if !want[r.ID] {
			continue
		}
		eachJunk(r, func(p string, s int64) {
			if os.Remove(p) == nil {
				freed += s
				count++
			} else {
				locked++
			}
		}, func(p string) { os.Remove(p) }) // klappt nur bei leeren Ordnern
	}
	if want[trashID] {
		size, n := recycleBin()
		if emptyRecycleBin() == nil {
			freed += size
			count += n
		}
	}
	return map[string]int64{"freed": freed, "count": count, "locked": locked}
}
