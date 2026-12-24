package main

import (
	"crypto/subtle"
	"embed"
	"encoding/json"
	"errors"
	"fmt"
	"io/fs"
	"net/http"
	"os"
	"path/filepath"
	"runtime"
	"strconv"
	"sync/atomic"
	"time"

	"github.com/shirou/gopsutil/v4/disk"
)

//go:embed web
var webFS embed.FS

var clients atomic.Int32

type handler func(r *http.Request) (any, error)

func newServer(host, token string) http.Handler {
	mux := http.NewServeMux()
	static, _ := fs.Sub(webFS, "web")
	mux.Handle("GET /", http.FileServerFS(static))

	// Jede API-Anfrage braucht das Token; Host-Prüfung blockt DNS-Rebinding.
	auth := func(next http.HandlerFunc) http.HandlerFunc {
		return func(w http.ResponseWriter, r *http.Request) {
			k := r.Header.Get("X-Roentgen")
			if k == "" && r.Method == http.MethodGet {
				k = r.URL.Query().Get("k")
			}
			if subtle.ConstantTimeCompare([]byte(k), []byte(token)) != 1 {
				http.Error(w, "nicht erlaubt", http.StatusForbidden)
				return
			}
			next(w, r)
		}
	}
	api := func(pattern string, h handler) {
		mux.HandleFunc(pattern, auth(func(w http.ResponseWriter, r *http.Request) {
			v, err := h(r)
			w.Header().Set("Content-Type", "application/json; charset=utf-8")
			if err != nil {
				w.WriteHeader(http.StatusBadRequest)
				v = map[string]string{"error": err.Error()}
			}
			json.NewEncoder(w).Encode(v)
		}))
	}

	mux.HandleFunc("GET /api/live", auth(liveStream))
	api("GET /api/info", getInfo)
	api("POST /api/scan", func(r *http.Request) (any, error) {
		var q struct{ Path string }
		if err := body(r, &q); err != nil {
			return nil, err
		}
		return ok, startScan(q.Path)
	})
	api("POST /api/scan/cancel", func(*http.Request) (any, error) { scan.cancel.Store(true); return ok, nil })
	api("GET /api/scan", func(*http.Request) (any, error) { return scanStatus(), nil })
	api("GET /api/tree", func(r *http.Request) (any, error) { return treeView(r.URL.Query().Get("path")) })
	api("GET /api/files", func(r *http.Request) (any, error) {
		q := r.URL.Query()
		num := func(k string) int64 { n, _ := strconv.ParseInt(q.Get(k), 10, 64); return n }
		return findFiles(query{Under: q.Get("under"), Text: q.Get("q"), Cat: q.Get("cat"),
			MinSize: num("min"), OlderDays: num("older"), Sort: q.Get("sort"), Limit: int(num("limit")), Dirs: q.Get("dirs") == "1"})
	})
	api("POST /api/dupes", func(r *http.Request) (any, error) {
		var q struct {
			Path    string
			MinSize int64
		}
		if err := body(r, &q); err != nil {
			return nil, err
		}
		return ok, startDupes(q.Path, q.MinSize)
	})
	api("POST /api/dupes/cancel", func(*http.Request) (any, error) { dupes.cancel.Store(true); return ok, nil })
	api("GET /api/dupes", func(*http.Request) (any, error) { return dupesStatus(), nil })
	api("POST /api/dupes/trash", mutate(func(r *http.Request) (any, error) {
		var q struct{ Paths []string }
		if err := body(r, &q); err != nil {
			return nil, err
		}
		return trashDupes(q.Paths)
	}))
	api("GET /api/junk", func(*http.Request) (any, error) { return measureJunk(), nil })
	api("POST /api/junk/clean", mutate(func(r *http.Request) (any, error) {
		var q struct{ IDs []string }
		if err := body(r, &q); err != nil {
			return nil, err
		}
		return cleanJunk(q.IDs), nil
	}))
	api("GET /api/sort", func(r *http.Request) (any, error) { return sortPlan(r.URL.Query().Get("path")) })
	api("POST /api/sort", mutate(func(r *http.Request) (any, error) {
		var q struct {
			Path string
			Skip []string
		}
		if err := body(r, &q); err != nil {
			return nil, err
		}
		return sortApply(q.Path, q.Skip)
	}))
	api("POST /api/sort/undo", mutate(func(*http.Request) (any, error) { return sortUndo() }))
	api("GET /api/autostart", func(*http.Request) (any, error) { return listAutostart() })
	api("POST /api/autostart", mutate(func(r *http.Request) (any, error) {
		var q struct {
			ID string
			On bool
		}
		if err := body(r, &q); err != nil {
			return nil, err
		}
		return ok, setAutostart(q.ID, q.On)
	}))
	api("POST /api/trash", mutate(func(r *http.Request) (any, error) {
		var q struct{ Paths []string }
		if err := body(r, &q); err != nil {
			return nil, err
		}
		return trashPaths(q.Paths), nil
	}))
	api("POST /api/reveal", func(r *http.Request) (any, error) {
		var q struct{ Path string }
		if err := body(r, &q); err != nil {
			return nil, err
		}
		if _, err := os.Lstat(q.Path); err != nil || !filepath.IsAbs(q.Path) {
			return nil, errors.New("Die Datei gibt es nicht mehr.")
		}
		return ok, reveal(q.Path)
	})
	api("POST /api/kill", func(r *http.Request) (any, error) {
		var q struct{ Name string }
		if err := body(r, &q); err != nil {
			return nil, err
		}
		return killGroup(q.Name)
	})

	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Host != host {
			http.Error(w, "falscher Host", http.StatusForbidden)
			return
		}
		h := w.Header()
		h.Set("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'")
		h.Set("X-Content-Type-Options", "nosniff")
		h.Set("Referrer-Policy", "no-referrer")
		h.Set("Cache-Control", "no-store")
		mux.ServeHTTP(w, r)
	})
}

var ok = map[string]bool{"ok": true}

func mutate(h handler) handler {
	return func(r *http.Request) (any, error) {
		busy.Add(1)
		defer busy.Add(-1)
		return h(r)
	}
}

func body(r *http.Request, v any) error {
	if err := json.NewDecoder(http.MaxBytesReader(nil, r.Body, 32<<20)).Decode(v); err != nil {
		return fmt.Errorf("ungültige Anfrage: %w", err)
	}
	return nil
}

func liveStream(w http.ResponseWriter, r *http.Request) {
	fl, can := w.(http.Flusher)
	if !can {
		http.Error(w, "kein Streaming", 500)
		return
	}
	clients.Add(1)
	defer clients.Add(-1)
	w.Header().Set("Content-Type", "text/event-stream")
	t := time.NewTicker(time.Second)
	defer t.Stop()
	for {
		if b := latest.Load(); b != nil {
			fmt.Fprintf(w, "data: %s\n\n", *b)
			fl.Flush()
		}
		select {
		case <-r.Context().Done():
			return
		case <-t.C:
		}
	}
}

type driveInfo struct {
	Path  string  `json:"path"`
	Label string  `json:"label"`
	Total uint64  `json:"total"`
	Free  uint64  `json:"free"`
	Used  float64 `json:"used"`
}

func getInfo(*http.Request) (any, error) {
	home, _ := os.UserHomeDir()
	host, _ := os.Hostname()
	drives := []driveInfo{}
	for _, d := range fixedDrives() {
		u, err := disk.Usage(d.Path)
		if err != nil || u.Total == 0 {
			continue
		}
		// Bezug ist Free inkl. Reserven, damit "voll" zur Anzeige im Explorer passt.
		d.Total, d.Free, d.Used = u.Total, u.Free, 100*float64(u.Total-u.Free)/float64(u.Total)
		drives = append(drives, d)
	}
	folders := []map[string]string{}
	for _, f := range userFolders() {
		if st, err := os.Stat(f[1]); err == nil && st.IsDir() {
			folders = append(folders, map[string]string{"name": f[0], "path": f[1]})
		}
	}
	return map[string]any{"host": host, "os": runtime.GOOS, "home": home, "downloads": downloadsDir(),
		"drives": drives, "folders": folders, "sep": string(filepath.Separator), "version": version, "admin": isAdmin()}, nil
}
