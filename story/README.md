# Story-Reels
Setup: `pip install --break-system-packages supertonic faster-whisper num2words cairocffi scipy opencv-python-headless pillow`
Vorschau: `cd story && python3 engine.py stories/<id>.json sheet` -> `stories/<id>_<n>_sheet.png` ansehen
Rendern: `python3 engine.py stories/<id>.json render` -> `stories/<id>_teil<n>.mp4` (danach nach `videos/` kopieren)
Format und Szenentypen: Kopf von engine.py. Eigene Zeichnungen: `stories/<id>_scenes.py`, jede Funktion gibt ein RGB-Bild 1080x1920 zurueck
(Bausteine in lib.py: base, person, hoodie, station, street, glow, rr, lin, rgb ...). Beispiel: 2026-12-25_hoodie.
Nach geaenderten Texten die .plan.json der Story loeschen, damit die Stimme neu aufgenommen wird.
Lange Parts: jeden Part einzeln rendern (`... render 1`, `... render 2`), damit kein Zeitlimit greift. Die Ausgabe nennt die reine Erzaehlzeit je Part.
Videos hochladen: `bash story/push_videos.sh <id>` (Branch "videos", enthaelt immer nur die neueste Geschichte). Keine Videos auf main committen.
Schnell arbeiten (Ziel: 15 Minuten fuer alles): Szenen mit `from kit import *` bauen (Figuren mit Mimik, Tueren, Papier, Uhr, Kalender), nur neue Orte und Gegenstaende selbst zeichnen.
Oben (y 0 bis 230) nichts Wichtiges zeichnen: dort sitzt das Schild "TEIL x/y".

## Feedback von Marcel (geht vor allem anderen, auch vor der Aufgabenbeschreibung)
- KEINE Stadt- oder Drohnenvideos mehr. Jede Zeile bekommt ein gezeichnetes Bild, das zur Geschichte passt. Handy-Szenen: "type":"card". Damit entfaellt auch die Footage-Zeile in der Caption.
- Die Stimme in der Caption immer als KI-generiert nennen.
- Sprechtempo 1.06 gefaellt ihm.
