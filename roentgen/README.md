# Röntgen

Durchleuchtet einen Windows-PC: Was frisst Speicher, was bremst, was ist doppelt, was kann weg.
Eine einzelne EXE, keine Installation, kein Konto, keine Verbindung nach draußen.

| Bereich | Was er macht |
|---|---|
| Befund | Live-Röntgenbild des PCs und eine Liste der Auffälligkeiten |
| Live | CPU, RAM, Netz, Datenträger, Programme beenden |
| Speicher | Karte aller Ordner, größte und älteste Dateien, Vergleich mit dem letzten Scan |
| Suche | Dateisuche im letzten Scan, sofort beim Tippen (Strg+F) |
| Doppelte | Findet gleiche Inhalte per SHA-256 |
| Datenmüll | Caches, Temp, Absturzberichte, Papierkorb |
| Sortieren | Räumt Downloads oder Desktop in Unterordner, mit Rückgängig |
| Autostart | Derselbe Schalter wie im Task-Manager |

## Sicherheitsnetz

- Dateien wandern in den Papierkorb. Direkt gelöscht wird nur unter „Datenmüll“, nach Rückfrage.
- Windows, Programme, AppData und die Benutzerordner selbst sind gesperrt.
- Bei Duplikaten bleibt immer eine unveränderte Kopie; das wird direkt vor dem Löschen geprüft.
- Reine Cloud-Dateien (OneDrive) werden nie gelesen, also auch nicht heruntergeladen.
- Der Server hört nur auf 127.0.0.1 und verlangt ein zufälliges Token pro Start.

## Bauen und testen

    ./build.sh        # erzeugt dist/Roentgen.exe, braucht nur Go
    go test ./...
    go run . -no-open # gibt die Adresse aus, statt ein Fenster zu öffnen

Einstellungen und Protokoll liegen in `%APPDATA%\Roentgen`. Schrift: Archivo (OFL, siehe `web/archivo-LICENSE.txt`).
