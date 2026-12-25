# Story-Reels
Setup: `pip install --break-system-packages supertonic faster-whisper cairocffi scipy opencv-python-headless pillow`
Vorschau: `cd story && python3 engine.py stories/<id>.json sheet` -> `stories/<id>_<n>_sheet.png` ansehen
Rendern: `python3 engine.py stories/<id>.json render` -> `stories/<id>_teil<n>.mp4` (danach nach `videos/` kopieren)
Format und Szenentypen: Kopf von engine.py. Eigene Zeichnungen: `stories/<id>_scenes.py`, jede Funktion gibt ein RGB-Bild 1080x1920 zurueck
(Bausteine in lib.py: base, person, hoodie, station, street, glow, rr, lin, rgb ...). Beispiel: 2026-12-25_hoodie.
Nach geaenderten Texten die .plan.json der Story loeschen, damit die Stimme neu aufgenommen wird.
Footage in ../footage braucht die Credit-Zeile aus footage/CREDITS.md in der Caption. Die Stimme (Supertonic 3, OpenRAIL-M) muss in der Caption als KI-generiert genannt werden.
