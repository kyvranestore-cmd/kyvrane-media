//go:build !windows

package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"time"
)

// Linux-Variante, hauptsächlich zum Entwickeln und Testen.

func longPath(p string) string     { return p }
func isCloudOnly(os.FileInfo) bool { return false }
func isHidden(i os.FileInfo) bool  { return strings.HasPrefix(i.Name(), ".") }
func isAdmin() bool                { return os.Geteuid() == 0 }
func showError(msg string)         { fmt.Fprintln(os.Stderr, msg) }
func fixedDrives() []driveInfo     { return []driveInfo{{Path: "/", Label: "System"}} }
func homeDir() string              { h, _ := os.UserHomeDir(); return h }
func downloadsDir() string         { return filepath.Join(homeDir(), "Downloads") }
func skipDir(p string) bool        { return p == "/proc" || p == "/sys" || p == "/dev" || p == "/run" }

func systemDirs() []string {
	return []string{"/usr", "/bin", "/sbin", "/lib", "/lib64", "/etc", "/boot", "/var", "/opt", "/proc", "/sys", "/dev", "/run"}
}
func appDataDirs() []string {
	h := homeDir()
	return []string{h + "/.config", h + "/.local/share", h + "/.cache"}
}

func userFolders() [][2]string {
	var out [][2]string
	for _, f := range [][2]string{{"Downloads", "Downloads"}, {"Desktop", "Desktop"}, {"Dokumente", "Documents"}, {"Bilder", "Pictures"}, {"Videos", "Videos"}, {"Musik", "Music"}} {
		out = append(out, [2]string{f[0], filepath.Join(homeDir(), f[1])})
	}
	return out
}

func trashDir() string { return filepath.Join(homeDir(), ".local/share/Trash") }

func moveToTrash(paths []string) {
	os.MkdirAll(trashDir()+"/files", 0o700)
	os.MkdirAll(trashDir()+"/info", 0o700)
	for _, p := range paths {
		to := freeName(filepath.Join(trashDir(), "files", filepath.Base(p)))
		info := fmt.Sprintf("[Trash Info]\nPath=%s\nDeletionDate=%s\n", p, time.Now().Format("2006-01-02T15:04:05"))
		if os.Rename(p, to) == nil {
			os.WriteFile(filepath.Join(trashDir(), "info", filepath.Base(to)+".trashinfo"), []byte(info), 0o600)
		}
	}
}

func recycleBin() (size, n int64) {
	filepath.Walk(trashDir()+"/files", func(_ string, i os.FileInfo, err error) error {
		if err == nil && !i.IsDir() {
			size += i.Size()
			n++
		}
		return nil
	})
	return
}

func emptyRecycleBin() error {
	return errors.Join(os.RemoveAll(trashDir()+"/files"), os.RemoveAll(trashDir()+"/info"))
}

func reveal(p string) error { return exec.Command("xdg-open", filepath.Dir(p)).Start() }

func openWindow(url string) error {
	for _, b := range []string{"chromium", "google-chrome", "microsoft-edge"} {
		if exec.Command(b, "--app="+url, "--user-data-dir="+filepath.Join(configDir, "Fenster")).Start() == nil {
			return nil
		}
	}
	return exec.Command("xdg-open", url).Start()
}

func junkRules() []junkRule {
	c := filepath.Join(homeDir(), ".cache")
	return []junkRule{
		{ID: "browser", Name: "Browser-Cache", Desc: "Chrome und Firefox. Logins, Verlauf und Lesezeichen bleiben.", Globs: []string{c + "/google-chrome", c + "/mozilla"}, Default: true},
		{ID: "temp", Name: "Temporäre Dateien", Desc: "Reste von Programmen, älter als 3 Tage.", Globs: []string{c + "/temp"}, MinAge: 72 * time.Hour, Default: true},
		{ID: "thumbs", Name: "Vorschaubilder", Desc: "Werden neu aufgebaut.", Globs: []string{c + "/thumbnails"}},
	}
}

type autoItem struct {
	ID     string `json:"id"`
	Name   string `json:"name"`
	Cmd    string `json:"cmd"`
	On     bool   `json:"on"`
	Locked bool   `json:"locked"`
}

func listAutostart() (any, error) {
	items := []autoItem{}
	m, _ := filepath.Glob(filepath.Join(homeDir(), ".config/autostart/*.desktop"))
	for _, f := range m {
		b, _ := os.ReadFile(f)
		it := autoItem{ID: filepath.Base(f), Name: strings.TrimSuffix(filepath.Base(f), ".desktop"), On: !strings.Contains(string(b), "Hidden=true")}
		for _, l := range strings.Split(string(b), "\n") {
			if v, ok := strings.CutPrefix(l, "Exec="); ok {
				it.Cmd = v
			}
		}
		items = append(items, it)
	}
	return items, nil
}

func setAutostart(id string, on bool) error {
	f := filepath.Join(homeDir(), ".config/autostart", filepath.Base(id))
	b, err := os.ReadFile(f)
	if err != nil {
		return errors.New("Diesen Eintrag gibt es nicht mehr.")
	}
	s := strings.ReplaceAll(string(b), "Hidden=true\n", "")
	if !on {
		s = strings.Replace(s, "[Desktop Entry]\n", "[Desktop Entry]\nHidden=true\n", 1)
	}
	return os.WriteFile(f, []byte(s), 0o644)
}
