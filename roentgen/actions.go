package main

import (
	"os"
	"path/filepath"
	"runtime"
	"strings"
)

type trashFail struct {
	Path string `json:"path"`
	Why  string `json:"why"`
}

type trashResult struct {
	Done   []string    `json:"done"`
	Failed []trashFail `json:"failed"`
	Freed  int64       `json:"freed"`
}

func samePath(a, b string) bool {
	if runtime.GOOS == "windows" {
		return strings.EqualFold(a, b)
	}
	return a == b
}

// within: liegt p in dir (oder ist es selbst)?
func within(p, dir string) bool {
	if dir == "" {
		return false
	}
	if samePath(p, dir) {
		return true
	}
	if !os.IsPathSeparator(dir[len(dir)-1]) {
		dir += string(filepath.Separator)
	}
	return len(p) > len(dir) && samePath(p[:len(dir)], dir)
}

// protected liefert den Grund, warum ein Pfad tabu ist, oder "".
func protected(p string) string {
	if !filepath.IsAbs(p) {
		return "kein vollständiger Pfad"
	}
	p = filepath.Clean(p)
	if filepath.Dir(p) == p {
		return "ganzes Laufwerk"
	}
	for _, d := range systemDirs() {
		if within(p, d) || within(d, p) {
			return "gehört zum System"
		}
	}
	switch strings.ToLower(filepath.Base(p)) {
	case "pagefile.sys", "hiberfil.sys", "swapfile.sys", "$recycle.bin", "system volume information", "ntuser.dat":
		return "gehört zum System"
	}
	home, _ := os.UserHomeDir()
	if within(home, p) || within(configDir, p) {
		return "enthält dein Benutzerprofil"
	}
	for _, f := range userFolders() {
		if within(f[1], p) {
			return "wichtiger Benutzerordner"
		}
	}
	for _, d := range appDataDirs() {
		if within(d, p) {
			return "hier liegen die Daten deiner Programme"
		}
	}
	if exe, err := os.Executable(); err == nil && within(exe, p) {
		return "das bin ich selbst"
	}
	return ""
}

// trashPaths verschiebt in den Papierkorb, löscht also nie endgültig.
func trashPaths(paths []string) trashResult {
	res := trashResult{Done: []string{}, Failed: []trashFail{}}
	sizes := map[string]int64{}
	var list []string
	for _, p := range paths {
		// Links und Kurznamen (PROGRA~1) auflösen, damit der Schutz nicht umgangen wird.
		real := filepath.Clean(p)
		if dir, err := filepath.EvalSymlinks(filepath.Dir(real)); err == nil {
			real = filepath.Join(dir, filepath.Base(real))
		}
		why := protected(p)
		if why == "" {
			why = protected(real)
		}
		st, err := os.Lstat(longPath(p))
		if why == "" && err != nil {
			why = "gibt es nicht mehr"
		}
		if why != "" {
			res.Failed = append(res.Failed, trashFail{p, why})
			continue
		}
		sizes[p] = st.Size()
		if st.IsDir() {
			sizes[p] = 0
			scan.mu.RLock()
			if n := lookup(p); n != nil {
				sizes[p] = n.size
			}
			scan.mu.RUnlock()
		}
		list = append(list, p)
	}
	for len(list) > 0 {
		n := min(len(list), 100)
		moveToTrash(list[:n])
		for _, p := range list[:n] {
			if _, err := os.Lstat(longPath(p)); err == nil {
				res.Failed = append(res.Failed, trashFail{p, "ist gerade in Benutzung oder gesperrt"})
				continue
			}
			forget(p)
			res.Done = append(res.Done, p)
			res.Freed += sizes[p]
		}
		list = list[n:]
	}
	return res
}
