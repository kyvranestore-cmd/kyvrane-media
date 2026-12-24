package main

import (
	"bytes"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"testing"
	"time"
)

func write(t *testing.T, p string, b []byte, age time.Duration) string {
	t.Helper()
	os.MkdirAll(filepath.Dir(p), 0o755)
	if err := os.WriteFile(p, b, 0o644); err != nil {
		t.Fatal(err)
	}
	at := time.Now().Add(-age)
	os.Chtimes(p, at, at)
	return p
}

// sandbox legt ein Testverzeichnis im Home an (Temp liegt unter Windows in AppData und ist geschützt).
func sandbox(t *testing.T) string {
	t.Helper()
	home, _ := os.UserHomeDir()
	d, err := os.MkdirTemp(home, "roentgen-test-")
	if err != nil {
		t.Fatal(err)
	}
	configDir = t.TempDir()
	t.Cleanup(func() { os.RemoveAll(d) })
	return d
}

func exists(p string) bool { _, err := os.Lstat(p); return err == nil }

func waitFor(t *testing.T, running func() bool) {
	t.Helper()
	for i := 0; running(); i++ {
		if i > 1000 {
			t.Fatal("hängt")
		}
		time.Sleep(10 * time.Millisecond)
	}
}

func TestScanTreeAndTrash(t *testing.T) {
	d := sandbox(t)
	big := write(t, filepath.Join(d, "a", "b", "groß film.MKV"), make([]byte, 500_000), 400*24*time.Hour)
	write(t, filepath.Join(d, "a", "klein.txt"), make([]byte, 1000), 0)
	write(t, filepath.Join(d, "c.zip"), make([]byte, 20_000), 0)
	if err := startScan(d); err != nil {
		t.Fatal(err)
	}
	waitFor(t, scan.running.Load)
	if scan.root.size != 521_000 || scan.root.files != 3 {
		t.Fatalf("Summe %d, Dateien %d", scan.root.size, scan.root.files)
	}
	if n := lookup(big); n == nil || n.path() != big || n.cat != catVideo {
		t.Fatal("lookup/path passt nicht")
	}
	r, _ := findFiles(query{Text: "FILM groß", OlderDays: 365})
	if rows := r.(map[string]any)["rows"].([]fileRow); len(rows) != 1 || rows[0].Path != big {
		t.Fatalf("Suche: %+v", rows)
	}
	if r, _ := findFiles(query{Under: filepath.Join(d, "a"), Limit: 1}); r.(map[string]any)["hits"].(int64) != 2 {
		t.Fatal("under falsch")
	}
	res := trashPaths([]string{big, filepath.Join(d, "fehlt")})
	if len(res.Done) != 1 || len(res.Failed) != 1 || res.Freed != 500_000 || exists(big) {
		t.Fatalf("%+v", res)
	}
	if scan.root.size != 21_000 || scan.root.files != 2 || lookup(big) != nil {
		t.Fatal("Baum nach Löschen falsch")
	}
}

func TestProtected(t *testing.T) {
	d := sandbox(t)
	home, _ := os.UserHomeDir()
	bad := []string{home, filepath.Dir(home), "relativ.txt", configDir}
	for _, s := range append(systemDirs(), appDataDirs()...) {
		if s != "" {
			bad = append(bad, s, filepath.Dir(s))
		}
	}
	for _, s := range systemDirs() {
		if s != "" {
			bad = append(bad, filepath.Join(s, "x", "y.dll"))
		}
	}
	for _, f := range userFolders() {
		if f[1] != "" {
			bad = append(bad, f[1])
		}
	}
	for _, p := range bad {
		if protected(p) == "" {
			t.Errorf("nicht geschützt: %s", p)
		}
	}
	if why := protected(filepath.Join(d, "x.txt")); why != "" {
		t.Error("zu streng:", why)
	}
}

func TestDupesKeepOne(t *testing.T) {
	d := sandbox(t)
	data := bytes.Repeat([]byte("röntgen"), 60_000)
	other := append([]byte(nil), data...)
	other[len(other)/2] ^= 1 // gleiche Größe, gleicher Anfang und Ende, andere Mitte
	a := write(t, filepath.Join(d, "a.bin"), data, 3*time.Hour)
	b := write(t, filepath.Join(d, "x", "b.bin"), data, 2*time.Hour)
	c := write(t, filepath.Join(d, "x", "c.bin"), data, time.Hour)
	write(t, filepath.Join(d, "anders.bin"), other, 0)
	write(t, filepath.Join(d, "node_modules", "d.bin"), data, 0)
	run := func() {
		if err := startDupes(d, 1); err != nil {
			t.Fatal(err)
		}
		waitFor(t, dupes.running.Load)
	}
	run()
	if len(dupes.groups) != 1 || len(dupes.groups[0].Files) != 3 || dupes.groups[0].Files[0].Path != a {
		t.Fatalf("%+v", dupes.groups)
	}
	trashDupes([]string{a, b, c})
	if !exists(a) || !exists(b) || !exists(c) {
		t.Fatal("alle Kopien durften nicht weg")
	}
	// Die Kopie, die bleiben soll, wurde inzwischen verändert: nichts löschen.
	write(t, c, other, 0)
	trashDupes([]string{a, b})
	if !exists(a) || !exists(b) {
		t.Fatal("einzige echte Kopie gelöscht")
	}
	run()
	r, _ := trashDupes([]string{b})
	if exists(b) || !exists(a) || len(r.(trashResult).Done) != 1 {
		t.Fatalf("%+v", r)
	}
}

func TestSortAndUndo(t *testing.T) {
	d := sandbox(t)
	pdf := write(t, filepath.Join(d, "brief.pdf"), []byte("neu"), time.Hour)
	write(t, filepath.Join(d, "Dokumente", "brief.pdf"), []byte("alt"), time.Hour)
	img := write(t, filepath.Join(d, "foto.jpg"), []byte("x"), time.Hour)
	keep := write(t, filepath.Join(d, "bleibt.zip"), []byte("x"), time.Hour)
	fresh := write(t, filepath.Join(d, "läuft.mp4"), []byte("x"), 0)
	part := write(t, filepath.Join(d, "film.mkv.crdownload"), []byte("x"), time.Hour)
	if _, err := sortApply(d, []string{"bleibt.zip"}); err != nil {
		t.Fatal(err)
	}
	if exists(pdf) || exists(img) || !exists(keep) || !exists(fresh) || !exists(part) {
		t.Fatal("falsche Auswahl verschoben")
	}
	old, _ := os.ReadFile(filepath.Join(d, "Dokumente", "brief.pdf"))
	neu, _ := os.ReadFile(filepath.Join(d, "Dokumente", "brief (2).pdf"))
	if string(old) != "alt" || string(neu) != "neu" {
		t.Fatal("überschrieben")
	}
	if _, err := sortUndo(); err != nil {
		t.Fatal(err)
	}
	if b, _ := os.ReadFile(pdf); string(b) != "neu" || !exists(img) || exists(filepath.Join(d, "Bilder")) {
		t.Fatal("Rückgängig unvollständig")
	}
	home, _ := os.UserHomeDir()
	if _, err := planRows(home); err == nil {
		t.Fatal("Home darf nicht sortiert werden")
	}
}

func TestJunkAgeAndLinks(t *testing.T) {
	d := sandbox(t)
	old := write(t, filepath.Join(d, "tmp", "sub", "alt.log"), []byte("123"), 100*time.Hour)
	neu := write(t, filepath.Join(d, "tmp", "neu.log"), []byte("1"), 0)
	safe := write(t, filepath.Join(d, "wichtig", "foto.jpg"), []byte("1"), 100*time.Hour)
	os.Symlink(filepath.Join(d, "wichtig"), filepath.Join(d, "tmp", "link"))
	r := junkRule{Globs: []string{filepath.Join(d, "tmp"), "", "relativ"}, MinAge: 72 * time.Hour}
	eachJunk(r, func(p string, _ int64) { os.Remove(p) }, func(p string) { os.Remove(p) })
	if exists(old) || !exists(neu) || !exists(safe) {
		t.Fatal("falsche Dateien gelöscht")
	}
}

func TestDiffDirsNamesDeepest(t *testing.T) {
	s := string(filepath.Separator)
	const mb = 1 << 20
	r := diffDirs(map[string]int64{s: 1000 * mb, s + "a": 500 * mb, s + "weg": 90 * mb},
		map[string]int64{s: 1310 * mb, s + "a": 900 * mb, s + "a" + s + "b": 400 * mb})
	if len(r) != 2 || r[0].Path != s+"a"+s+"b" || r[0].Delta != 400*mb || r[1].Delta != -90*mb {
		t.Fatalf("%+v", r)
	}
}

func TestServerRefusesStrangers(t *testing.T) {
	srv := newServer("127.0.0.1:1", "geheim")
	try := func(host, key string) int {
		r := httptest.NewRequest(http.MethodGet, "/api/scan", nil)
		r.Host = host
		r.Header.Set("X-Roentgen", key)
		w := httptest.NewRecorder()
		srv.ServeHTTP(w, r)
		return w.Code
	}
	if try("127.0.0.1:1", "geheim") != 200 || try("127.0.0.1:1", "") != 403 || try("evil.example", "geheim") != 403 {
		t.Fatal("Zugriffsschutz greift nicht")
	}
}
