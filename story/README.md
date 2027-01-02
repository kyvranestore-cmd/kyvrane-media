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
- Stimme M1: den Namen "Ida" spricht sie wie "wieder" aus, "Hilde" klingt klar. Nie zwei audio-Laeufe gleichzeitig starten, solange das Stimmmodell noch nicht geladen ist (erster Download).
Oben (y 0 bis 230) nichts Wichtiges zeichnen: dort sitzt das Schild "TEIL x/y".

## Feedback von Marcel (geht vor allem anderen, auch vor der Aufgabenbeschreibung)
- KEINE Stadt- oder Drohnenvideos mehr. Jede Zeile bekommt ein gezeichnetes Bild, das zur Geschichte passt. Handy-Szenen: "type":"card". Damit entfaellt auch die Footage-Zeile in der Caption.
- Die Stimme in der Caption immer als KI-generiert nennen.
- Sprechtempo 1.06 gefaellt ihm.
- STIMME: gilt immer aus der Datei story/VOICE (nicht aus JSON oder Aufgabenbeschreibung). M3 klang ihm zu weich ("wie ein Opfer"). Er mag die typische Shorts-Erzaehlstimme: klar, trocken, fast ohne Melodie, etwa 120 Hz, 3 Woerter pro Sekunde, sehr kurze Pausen.
- SPANNUNG: die Storys sollen cooler und spannender sein. Vorbild ist das Prinzip der Shorts, die er mag (Prinzip nutzen, nie Figuren, Handlung oder Texte uebernehmen):
  - Erster Satz = verrueckte Situation mit konkreter Zahl oder Uhrzeit, sofort mitten in der Action. Keine Vorgeschichte.
  - Es gibt ein klares Ziel, einen Gegner und eine tickende Uhr. Wer gewinnt, bleibt bis zum letzten Part offen.
  - Alle 2 bis 3 Saetze passiert etwas Neues: Hindernis, Ueberraschung oder Trick. Saetze oft nur 3 bis 8 Woerter.
  - Trockener Humor und eine coole, unerwartete Hauptfigur. Der Trick, der am Ende gewinnt, wird frueh nebenbei gezeigt.
  - Gern Verfolgung, Wette, Duell, Coup, Flucht, Rennen, Autos, Technik, verrueckte Alltagslagen. Weniger Weinen und Ruehrung.
  - Bilder: hellere, kraeftige Farben, wechselnde Blickwinkel (nah, weit, von hinten), auch Tagszenen. Keine echten Automarken oder Logos zeichnen oder nennen.
  - "hud" in einer Zeile zeigt oben links einen Spielstand: {"hud":{"titel":"NOCH 8 MINUTEN","stand":0.6,"text":"VORSPRUNG 25 M"}} (stand 0 bis 1 = Balken). In spannenden Szenen nutzen.
- Mit "hud" muss auch y 262 bis 420 frei bleiben.
- STIMME: Marcel will genau die klassische KI-Stimme aus seinem Video. Das ist Liam von ElevenLabs. Die Engine nimmt ihn von selbst, sobald ELEVENLABS_API_KEY in der Umgebung liegt (Schluessel nie ins Repo schreiben oder ausgeben, das Repo ist oeffentlich). Ohne Schluessel spricht die Ersatzstimme M4. Meldet die Engine 'ELEVENLABS FEHLER' (z. B. Guthaben leer): alle .plan.json der Story loeschen und ALLE Parts mit STIMME=M4 davor neu aufnehmen, nie Stimmen mischen, und Marcel einmal kurz Bescheid sagen.
- Marcel will seit 02.01.2027, dass sich der Account selbst verbessert, ohne dass er etwas tun muss: Zahlen pruefen, Schwaches weglassen, mehr vom Guten (story/zahlen.md). Probleme selbst loesen; nur melden, was wirklich nur er beheben kann.
- SPANNENDER (Marcel, 02.01.2027; geht vor den Umfang-Angaben der Aufgabe). Im Schnitt schaut man nur rund 18 Sekunden, darum:
  - KURZ (Marcel, 02.01.2027, ersetzt jede aeltere Laengenangabe): 3 Parts mit je 40 bis 50 Sekunden. Kein Mindestumfang von 5 Minuten mehr. Grund: unter 50 s wurden 37 % geschaut, ueber 90 s nur 16 %.
  - In den ersten 10 Sekunden jedes Parts klar: Wer ist in Schwierigkeiten, was verliert er, wie viel Zeit bleibt. Keine Vorstellung ("Ich heisse ..."), der Name faellt nebenbei.
  - Der Gegner ist in jedem Part da und handelt zuerst. Die Hauptfigur scheitert mindestens zweimal richtig, bevor sie gewinnt.
  - Alle zwei bis drei Zeilen kippt die Lage: Plan geplatzt, Verrat, neue Gefahr, falsche Hoffnung. Erklaeren hoechstens zwei Saetze am Stueck.
  - Cliffhanger mitten in der Aktion, im schlimmsten Moment, nicht als blosse Information. Der naechste Part geht genau dort weiter.
  - Hoechstens drei wichtige Figuren, ein klarer Ort je Part, hoechstens ein Witz je Part.
  - Vor dem Ton-Start jede Zeile pruefen: Aendert sie nichts an der Lage, streichen oder ersetzen.
- ANIMATION (Marcel, 02.01.2027): Storys muessen teilweise animiert sein und insgesamt hochwertiger werden. In jeder Szenendatei `ANIM=True` setzen; dann zeichnet die Engine jede Szene 15x pro Sekunde neu und `Z.t` ist die Zeit seit Szenenbeginn.
  - Helfer in kit.py: kl(a,b) laeuft von 0 auf 1 zwischen Sekunde a und b, wob(hz,ausschlag) schaukelt. Blinzeln und Mundbewegung macht bust von selbst. Beim eigenen bust-Wrapper Atmen dazu: y+=wob(.45,7*s).
  - Mindestens zwei Drittel der Szenen brauchen echte, zur Handlung passende Bewegung (Autos fahren, Dinge fallen, fliegen, drehen, Arme gehen hoch, Schilder tauschen). Starke Momente immer animieren. Vorlage mit vielen Beispielen: stories/2027-01-02_freibad_scenes.py.
  - Zur Kontrolle jede Szene bei Z.t = 0.13, 0.5 und 1.4 nebeneinander ansehen. Rendern dauert rund 90 Sekunden je Part. Szenen mit Schrift: zoom hoechstens 0.012, cy auf Hoehe der Schrift.
- `python3 sneak.py stories/<id>.json "18 UHR"` baut aus dem fertigen Part 1 einen 10-Sekunden-Sneak-Peek. Nur ein Werkzeug; posten nur, wenn die Aufgabe es ausdruecklich sagt.
- SCHLAGZEILE: Marcel ueberlaesst das Marketing ganz der Aufgabe (02.01.2027). Die erste Zeile jedes Parts bekommt in der Szene "tag":"..." mit hoechstens 18 Zeichen, die sofort neugierig macht (z. B. "TRESOR LEER!"). Das Bild darunter laesst y 262 bis 420 frei, kein hud in dieser Zeile. thumb_offset auf diese Zeile setzen, dann hat jedes Titelbild im Profil eine lesbare Schlagzeile.
