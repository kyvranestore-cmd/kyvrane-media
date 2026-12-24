package main

import (
	"errors"
	"os"
	"path/filepath"
	"strings"

	"golang.org/x/sys/windows"
	"golang.org/x/sys/windows/registry"
)

type autoItem struct {
	ID     string `json:"id"`
	Name   string `json:"name"`
	Cmd    string `json:"cmd"`
	On     bool   `json:"on"`
	Locked bool   `json:"locked"` // braucht Adminrechte
}

const cv = `Software\Microsoft\Windows\CurrentVersion\`

type autoSource struct {
	id       string
	root     registry.Key
	run      string // Registry-Pfad oder "" bei Ordnern
	folder   *windows.KNOWNFOLDERID
	approved string
}

var autoSources = []autoSource{
	{"cu", registry.CURRENT_USER, cv + "Run", nil, cv + `Explorer\StartupApproved\Run`},
	{"lm", registry.LOCAL_MACHINE, cv + "Run", nil, cv + `Explorer\StartupApproved\Run`},
	{"lm32", registry.LOCAL_MACHINE, `Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Run`, nil, cv + `Explorer\StartupApproved\Run32`},
	{"cuf", registry.CURRENT_USER, "", windows.FOLDERID_Startup, cv + `Explorer\StartupApproved\StartupFolder`},
	{"lmf", registry.LOCAL_MACHINE, "", windows.FOLDERID_CommonStartup, cv + `Explorer\StartupApproved\StartupFolder`},
}

// approved liest denselben Schalter wie der Task-Manager: ungerades erstes Byte = aus.
func (s autoSource) enabled(name string) bool {
	k, err := registry.OpenKey(s.root, s.approved, registry.QUERY_VALUE|registry.WOW64_64KEY)
	if err != nil {
		return true
	}
	defer k.Close()
	b, _, err := k.GetBinaryValue(name)
	return err != nil || len(b) == 0 || b[0]&1 == 0
}

func (s autoSource) entries() map[string]string {
	out := map[string]string{}
	if s.folder != nil {
		dir := known(s.folder)
		list, _ := os.ReadDir(dir)
		for _, e := range list {
			if !e.IsDir() && !strings.EqualFold(e.Name(), "desktop.ini") {
				out[e.Name()] = filepath.Join(dir, e.Name())
			}
		}
		return out
	}
	k, err := registry.OpenKey(s.root, s.run, registry.QUERY_VALUE|registry.WOW64_64KEY)
	if err != nil {
		return out
	}
	defer k.Close()
	names, _ := k.ReadValueNames(-1)
	for _, n := range names {
		if v, _, err := k.GetStringValue(n); err == nil && n != "" {
			out[n] = v
		}
	}
	return out
}

func listAutostart() (any, error) {
	items := []autoItem{}
	admin := isAdmin()
	for _, s := range autoSources {
		for n, cmd := range s.entries() {
			items = append(items, autoItem{s.id + ":" + n, strings.TrimSuffix(n, ".lnk"), cmd, s.enabled(n), s.root == registry.LOCAL_MACHINE && !admin})
		}
	}
	return items, nil
}

func setAutostart(id string, on bool) error {
	src, name, _ := strings.Cut(id, ":")
	for _, s := range autoSources {
		if s.id != src {
			continue
		}
		if _, exists := s.entries()[name]; !exists {
			return errors.New("Diesen Eintrag gibt es nicht mehr.")
		}
		k, _, err := registry.CreateKey(s.root, s.approved, registry.SET_VALUE|registry.WOW64_64KEY)
		if err != nil {
			return errors.New("Dafür muss Röntgen als Administrator laufen.")
		}
		defer k.Close()
		b := make([]byte, 12)
		b[0] = 2
		if !on {
			b[0] = 3
		}
		if err := k.SetBinaryValue(name, b); err != nil {
			return errors.New("Dafür muss Röntgen als Administrator laufen.")
		}
		return nil
	}
	return errors.New("Unbekannter Eintrag.")
}
