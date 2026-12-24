package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"path/filepath"
	"strings"
	"time"
)

var sortFolders = map[uint8]string{catVideo: "Videos", catImage: "Bilder", catAudio: "Musik", catDoc: "Dokumente",
	catApp: "Programme", catArchive: "Archive", catCode: "Code"}

type move struct {
	From string `json:"from"`
	To   string `json:"to"`
}

type sortRow struct {
	Name   string `json:"name"`
	Folder string `json:"folder"`
	Size   int64  `json:"size"`
	Mtime  int64  `json:"mtime"`
	Cat    string `json:"cat"`
}

func journalFile() string { return filepath.Join(configDir, "sortieren-rueckgaengig.json") }

func readJournal() (m []move) {
	if b, err := os.ReadFile(journalFile()); err == nil {
		json.Unmarshal(b, &m)
	}
	return
}

func planRows(dir string) ([]sortRow, error) {
	dir, err := cleanDir(dir)
	if err != nil {
		return nil, err
	}
	home, _ := os.UserHomeDir()
	if filepath.Dir(dir) == dir || samePath(dir, home) {
		return nil, errors.New("Hier sortiere ich nicht. Wähl einen Ordner wie Downloads oder Desktop.")
	}
	for _, d := range append(systemDirs(), appDataDirs()...) {
		if within(dir, d) || within(d, dir) {
			return nil, errors.New("Das ist ein Systemordner, da räume ich nicht auf.")
		}
	}
	entries, err := os.ReadDir(dir)
	if err != nil {
		return nil, errors.New("Der Ordner lässt sich nicht lesen.")
	}
	rows := []sortRow{}
	for _, e := range entries {
		info, err := e.Info()
		folder, known := sortFolders[category(e.Name())]
		// Nur fertige, sichtbare Dateien: Downloads, die noch laufen, sind frisch oder haben unbekannte Endungen.
		if err != nil || !known || !e.Type().IsRegular() || strings.HasPrefix(e.Name(), ".") ||
			time.Since(info.ModTime()) < 10*time.Minute || isHidden(info) {
			continue
		}
		rows = append(rows, sortRow{e.Name(), folder, info.Size(), info.ModTime().Unix(), catNames[category(e.Name())]})
	}
	return rows, nil
}

func sortPlan(dir string) (any, error) {
	rows, err := planRows(dir)
	if err != nil {
		return nil, err
	}
	return map[string]any{"rows": rows, "undo": len(readJournal())}, nil
}

// freeName hängt (2), (3) … an, damit nie etwas überschrieben wird.
func freeName(p string) string {
	ext := filepath.Ext(p)
	base := strings.TrimSuffix(p, ext)
	for i := 2; ; i++ {
		if _, err := os.Lstat(p); os.IsNotExist(err) {
			return p
		}
		p = fmt.Sprintf("%s (%d)%s", base, i, ext)
	}
}

func sortApply(dir string, skip []string) (any, error) {
	rows, err := planRows(dir)
	if err != nil {
		return nil, err
	}
	dir, _ = cleanDir(dir)
	no := map[string]bool{}
	for _, s := range skip {
		no[s] = true
	}
	moves := []move{}
	failed := 0
	for _, r := range rows {
		if no[r.Name] {
			continue
		}
		target := filepath.Join(dir, r.Folder)
		m := move{From: filepath.Join(dir, r.Name)}
		if os.MkdirAll(target, 0o755) != nil {
			failed++
			continue
		}
		m.To = freeName(filepath.Join(target, r.Name))
		// Erst notieren, dann verschieben: so bleibt auch nach einem Absturz alles umkehrbar.
		b, _ := json.Marshal(append(moves, m))
		if err := os.WriteFile(journalFile(), b, 0o600); err != nil {
			return nil, errors.New("Das Rückgängig-Protokoll lässt sich nicht schreiben, deshalb Abbruch.")
		}
		if os.Rename(m.From, m.To) != nil {
			failed++
			continue
		}
		moves = append(moves, m)
	}
	if len(moves) > 0 {
		b, _ := json.Marshal(moves)
		os.WriteFile(journalFile(), b, 0o600)
	} else {
		os.Remove(journalFile())
	}
	return map[string]int{"moved": len(moves), "failed": failed}, nil
}

func sortUndo() (any, error) {
	moves := readJournal()
	if len(moves) == 0 {
		return nil, errors.New("Es gibt nichts rückgängig zu machen.")
	}
	left := []move{}
	done := 0
	for _, m := range moves {
		if _, err := os.Lstat(m.To); err != nil {
			continue // wurde inzwischen selbst verschoben oder gelöscht
		}
		if os.Rename(m.To, freeName(m.From)) != nil {
			left = append(left, m)
			continue
		}
		done++
		os.Remove(filepath.Dir(m.To)) // nur wenn leer
	}
	if len(left) == 0 {
		os.Remove(journalFile())
	} else {
		b, _ := json.Marshal(left)
		os.WriteFile(journalFile(), b, 0o600)
	}
	return map[string]int{"moved": done, "failed": len(left)}, nil
}
