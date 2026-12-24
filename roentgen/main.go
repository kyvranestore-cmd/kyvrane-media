// Röntgen – durchleuchtet den PC: Speicher, Last, Doppelte, Datenmüll, Autostart.
// Läuft komplett lokal; die Oberfläche kommt aus einem Server auf 127.0.0.1.
package main

import (
	"crypto/rand"
	"encoding/hex"
	"flag"
	"fmt"
	"log"
	"net"
	"net/http"
	"os"
	"path/filepath"
	"sync/atomic"
	"time"
)

const version = "1.0.0"

var (
	configDir string
	// busy zählt laufende Aktionen, die Dateien verändern: solange > 0 wird nicht beendet.
	busy atomic.Int32
)

func main() {
	port := flag.Int("port", 0, "fester Port (0 = zufällig)")
	noOpen := flag.Bool("no-open", false, "kein Fenster öffnen und nicht automatisch beenden")
	flag.Parse()

	base, err := os.UserConfigDir()
	if err != nil {
		base = os.TempDir()
	}
	configDir = filepath.Join(base, "Roentgen")
	if err := os.MkdirAll(configDir, 0o700); err != nil {
		fatal("Einstellungsordner lässt sich nicht anlegen: " + err.Error())
	}
	if f, err := os.Create(filepath.Join(configDir, "roentgen.log")); err == nil {
		log.SetOutput(f)
	}

	ln, err := net.Listen("tcp", fmt.Sprintf("127.0.0.1:%d", *port))
	if err != nil {
		fatal("Lokaler Port lässt sich nicht öffnen: " + err.Error())
	}
	buf := make([]byte, 24)
	rand.Read(buf)
	token := hex.EncodeToString(buf)
	srv := newServer(ln.Addr().String(), token)
	url := fmt.Sprintf("http://%s/#k=%s", ln.Addr(), token)

	go sampleLoop()
	if *noOpen {
		fmt.Println(url)
	} else {
		if err := openWindow(url); err != nil {
			fatal("Es wurde kein Browser gefunden, der das Fenster anzeigen kann: " + err.Error())
		}
		go exitWhenAbandoned()
	}
	log.Fatal((&http.Server{Handler: srv, ReadHeaderTimeout: 10 * time.Second}).Serve(ln))
}

// exitWhenAbandoned beendet das Programm, sobald das Fenster zu ist.
func exitWhenAbandoned() {
	start, last, seen := time.Now(), time.Now(), false
	for range time.Tick(time.Second) {
		if clients.Load() > 0 || busy.Load() > 0 {
			seen = seen || clients.Load() > 0
			last = time.Now()
			continue
		}
		if (seen && time.Since(last) > 12*time.Second) || (!seen && time.Since(start) > 3*time.Minute) {
			os.Exit(0)
		}
	}
}

func fatal(msg string) {
	log.Print(msg)
	showError(msg)
	os.Exit(1)
}
