# Baustein S1b-1 – Steuerfenster der APORIA-Songserie (Abschlussbericht, 12.12.2026)

Bauplan: `Agenten\Baustein_S1b_Steuerfenster_Bauplan.md`. Nachweisstufe: **Getestet** (automatisch 54/54, Regression
48/48, Live-Anzeige gegen die laufende Serie). **Abgenommen: offen** – nur durch den Nutzer.

## 1. Auftrag und Änderung des Auftrags während der Arbeit

- Ursprünglich: kleines Fortschrittsfenster mit Pause/Fortsetzen, direkten Eingriffen und Autostart-Schalter.
- Antworten des Nutzers (Rückfrage): eingreifen mit Regeln, Vorlieben für den nächsten Song, Länge, Texte bearbeiten,
  Musikstil, Sound einbauen; Pause nach Song **und** Sofort-Abbruch; eigenes Fenster an der Taskleiste unabhängig von
  Open WebUI; Status zusätzlich in Open WebUI; Autostart mit eigenem, sparsamem Fenster.
- Während der Umsetzung (Nutzernachricht): „hübsche UI ähnlich wie bei Jarvis mit schönen Animationen und Settings
  zum Drehen“ → statt WinForms eine animierte HUD-Oberfläche als **eigenes App-Fenster** (Edge `--app`, eigenes Profil,
  eigenes Taskleistensymbol). Grund für Web statt WinForms: Animationen; tkinter fehlt in beiden Pythons (geprüft).

## 2. Geänderte und neue Dateien

| Datei | Art | Sicherung |
|---|---|---|
| `Agenten\songserie.py` | geändert: Änderungs-Eingang (`aenderung_anwenden`, `aenderung_einreichen`, `_eingang_anwenden`, in `speichern()`), Regeln/Vorlieben im Kontext, `feste_vorgaben`, `_naechste` (Vorrang), verwaiste `in_arbeit` → offen beim Laufstart, `vorgaben_naechster` → `s["vorgaben"]`, `s["begonnen"]`, Banner-Aufruf, `_pid_lebt` liest deutsche tasklist-Ausgabe sicher | `songserie.py.vorSteuerfenster.bak` |
| `Agenten\aporia_team_pipe.py` | geändert: `_vorgaben_anwenden` (Stil/Länge 60–240 s/BPM 40–220 nach dem Komponisten), nur wenn `serie["vorgaben"]` gesetzt | `aporia_team_pipe.py.vorSteuerfenster.bak` |
| `Agenten\songserie_steuerung.py` | neu: CLI + lokaler Server (127.0.0.1:8790), Pause, Abbruch, Fortsetzen, Ändern, Öffnen, Autostart, Banner, `neustart_nach_song` | – |
| `Agenten\songserie_hud.html` | neu: HUD-Oberfläche | – |
| `Agenten\songserie_anzeige.py` | neu (früher am Tag): Text-Statusanzeige | – |
| `Launcher\SONGSERIE_HUD.bat` | neu: Steuerprogramm unsichtbar starten + App-Fenster öffnen | – |
| `Launcher\SONGSERIE_AUTOSTART.bat` | neu: schlanker Start (Ollama mit SAFE-Einstellungen, FreeLLMAPI, Open WebUI ohne Browser/Docker, Musik-API), Fenster, `autostart_lauf` | – |
| `Launcher\SONGSERIE_STATUS.bat` | neu (früher am Tag): Text-Statusfenster | – |
| `NEXUS\tests\songserie_s1b_test.py` | neu: 54 Prüfungen | – |
| `Musik_Pipeline\FORTSETZUNG.md` | Abschnitt 1d ergänzt | `FORTSETZUNG.md.vorSerienNeustart.bak` |

Die Open-WebUI-Kopie der Team-Pipe wurde **nicht** neu eingespielt (`pipe_installieren.py` nicht ausgeführt): Die
Serie lädt die Datei direkt; im Chat ändert sich ohne `serie["vorgaben"]` nichts. Beim nächsten Einspielen geht die
Änderung mit, sie ist abwärtsverträglich.

## 3. Oberfläche (songserie_hud.html)

- Reaktor-Ring: ein Segment je Spezies, Farbe nach Status (fertig Jade, Mängel Bernstein, in Arbeit Cyan pulsierend,
  Fehler Rot, übersprungen grau). Klick auf ein Segment öffnet die Spezies in der Liste. Innere Ringe drehen sich nur,
  solange produziert wird; pausiert = Bernstein. Mitte: aktuelle Spezies, Laufzeit, „x von 68 Songs fertig“.
- Knöpfe: Pause nach diesem Song · Song sofort abbrechen (mit Rückfrage, danach Sprung zu „Eingreifen“) · Fortsetzen.
- Reiter Eingreifen: nur nächster Song / alle folgenden; Vorlieben (Text), Musikstil (15 Genres aus der
  Genre-Bibliothek als Auswahl oder eigene Tags), Drehregler Länge (60–240 s) und Tempo (40–220 BPM), je „frei“.
- Reiter Regeln (dauerhaft, max. 30 à 500 Zeichen), Spezies (Suche, Anhören, Ordner, Als Nächstes, Neu machen,
  Überspringen, Wieder aufnehmen), Einstellungen (Autostart, Nachtbetrieb, Animationen voll/sparsam/aus, Banner senden,
  Dienste-Ampel).
- Bausteine: GSAP 3.12.5 (cdnjs, feste Version) für Startsequenz und Regler. React Bits nicht verwendet: die Seite ist
  ohne Build/React, und für einen Status-Ring mit Daten je Spezies gibt es dort keinen passenden Baustein; Ring, Regler
  und Layout selbst gebaut (SVG/CSS). Canva nicht nötig (reine Vektorgrafik). Schrift Bahnschrift (in Windows enthalten,
  kein Download). Ohne Internet fehlt nur GSAP; die Seite funktioniert, Ring-Drehung läuft per CSS weiter.

## 4. Tests

`songserie_s1b_test.py` (Python aus OpenWebUI\app\.venv): **54/54**. Abgedeckt:
- Positiv: T1 Änderung ruhend sofort; T2 Änderung während gehaltenem Zustand bleibt erhalten (der zentrale Befund, s. 5);
  T3 Vorgaben nur für den nächsten Song (zweiter Song ohne Vorlieben, nur BPM für alle); T4 Regeln in allen 4 Kontexten;
  T5 Pipe-Grenzen (300→240 s, 10→60 s, 500→220 BPM, Original unverändert); T6/T7 Spezies-Aktionen; T8 verwaistes
  in_arbeit wird wieder produziert; T9 Pause; T10 Sofort-Abbruch eines echten Prozesses (Befehlszeile `songserie.py lauf`).
- Negativ: SF01 (Art, kein Objekt, CLI-JSON), SF02 (Länge 0,5/−5/abc/241/59, BPM 500, leere Regel), SF03, SF04
  (ohne Lauf, fremde PID – Prozess lebt weiter).
- Fehlerinjektion: kaputte Änderungsdatei → `_kaputt`, SF07 im Protokoll, Rest angewendet; Open WebUI aus → SF06;
  Autostart-Ordner nicht beschreibbar → SF05.
- Grenzwerte: Regel 500 angenommen/501 abgelehnt; Länge 0 = frei; leerer Eingang ändert nichts.
- Sicherheit: Pfadzeichen im Spezies-Namen; Öffnen außerhalb der Ablage (SF08); Server: POST ohne/fremde Origin 403,
  fremder Host-Header (DNS-Rebinding) 403; Banner in Testablagen gesperrt (sonst hätten Tests das echte Open WebUI beschrieben).
- Regression `songserie_test.py`: **48/48**.
- Live: Server gegen die echte Serie: Stand (Humanoide in Arbeit, 6 fertig, Dienste grün), Reiter Eingreifen/Spezies/
  Einstellungen per Bildschirmfoto geprüft; Banner in Open WebUI gesetzt (Antwort ok, Text siehe 6).

## 5. Fehler während der Arbeit und Behebung

1. **Befund (Planung):** `lauf()` hält den Zustand 6–12 Min. und hätte Änderungen von außen überschrieben → Änderungs-Eingang, angewendet in `speichern()` (T2).
2. **Befund (Planung):** nach PC-Aus blieb `in_arbeit` hängen und wurde nie wieder gewählt (heute Nacht von Hand behoben) → Laufstart räumt auf (T8).
3. Testläufe hätten über `_banner()` den Teststand ins echte Open WebUI geschrieben → Sperre bei eigener Ablage (B1).
4. `pythonw` hat kein `sys.stdout` → Steuerprogramm startete unsichtbar nicht → Ausgabe nach `Logs\Songserie_HUD.log`.
5. Prozessprüfungen lasen deutsche Windows-Ausgaben (Umlaute) als UTF-8 → Lesefehler im Hintergrund; jetzt UTF-8 erzwungen bzw. `mbcs`. Betraf auch die bestehende `_pid_lebt` (Ergebnis war zufällig trotzdem richtig).
6. Abgeschnittener Knopf „Aus“ in den Einstellungen → Zeilen umbrechen.

## 6. Live-Umstellung

Der laufende Serienprozess (seit 07:29) hatte den alten Code. `songserie_steuerung.py neustart_nach_song` wurde
gestartet: Pause nach Humanoide, danach automatisch Fortsetzen mit dem neuen Code. Banner-Text:
„APORIA-Songserie arbeitet an Humanoide (seit 08:16) · 6 von 68 Songs fertig · Pause nach diesem Song angefordert …“.

## 7. Ehrliche Einschränkungen

- Sofort-Abbruch beendet den Serienprozess; ein schon an ACE-Step übergebener Auftrag rechnet in der Musik-API zu Ende
  (Ergebnis verworfen, GPU noch kurz belegt).
- Änderungen während eines Songs wirken erst am nächsten Speicherpunkt (Anzeige „x Änderungen warten“).
- Den echten Windows-Autostart-Ordner kann Claude nicht prüfen (App-eigene Kopie von %APPDATA%); getestet mit
  Testordner. Der echte Schalter wird vom Nutzer im Fenster umgelegt – Abnahme durch einen Neustart des PCs offen.
- `SONGSERIE_AUTOSTART.bat` wurde nicht als Ganzes ausgeführt (würde Dienste doppelt prüfen/öffnen, während alles
  läuft); die Teile sind die bekannten Startwege (kiz_dienste.py, _start_*.bat, start_musik_api.bat).
- Das App-Fenster braucht Microsoft Edge (Rückfall: Standardbrowser). Edge belegt etwa so viel Speicher wie ein Browser-Tab.
- Das Banner aktualisiert sich jede Minute nur, solange das Steuerprogramm läuft (es startet mit dem Fenster und
  läuft nach dem Schließen des Fensters weiter), außerdem bei Songbeginn/-ende durch die Serie selbst.

## 8. Nächster Baustein (Entscheidung beim Nutzer)

- **S1b-2 Texte bearbeiten:** Liedtext eines fertigen oder abgebrochenen Songs im Fenster ändern → „Text behalten, nur
  Musik neu“ (vorhandener Pfad `song_fortsetzen` der Team-Pipe, Stil/Länge aus dem Fenster).
- **S1b-3 Sound einbauen:** eigene WAV oder Bibliothekstreffer (`/suche`) an Stelle X in den Song mischen (`audio_mix.py`).
- Danach Wissen „KI-Zentrale“ abgleichen und LIESMICH-Abschnitt ergänzen (für S1b-1 noch offen, siehe unten).

---

# Nachtrag 12.12.2026 ca. 08:35 – Windows-Programm, Player, Bewerten, Song ändern

Nutzerwünsche während der Abnahme: „Bewertung zum Lernen“, „Songs immer hören“, „Songs ändern“, „kein Banner zu sehen“,
„das Fenster soll eine exe für Windows werden, kein Browserfenster“. Nachweisstufe: **Getestet** (80/80, Regression
48/48, exe-Fenster live geöffnet). Abnahme offen.

## N1. Banner-Befund
Banner ist in Open WebUI gespeichert (per API gelesen). Open WebUI zeigt Banner **nur in einem neuen, leeren Chat**
(Navbar.svelte: `!history.currentId && !$chatId`) und lädt sie beim Seitenaufbau → „Neuer Chat“ und Seite neu laden (F5).
Kein Fehler im Baustein; nicht an Open WebUI geändert.

## N2. SongserieSteuerung.exe
- `Agenten\hud_exe\songserie_fenster.py` (pywebview, WebView2/edgechromium), gebaut mit PyInstaller 6.22.3
  (`hud_exe\bauen.bat`, eigene Umgebung `hud_exe\.venv`, Pakete nach Nutzerfreigabe von PyPI). Ergebnis:
  `Launcher\SongserieSteuerung.exe` (12,7 MB, onefile) + `Launcher\songserie.ico` (selbst erzeugt, `icon_bauen.py`).
- Die exe enthält nur das Fenster; sie startet bei Bedarf das Steuerprogramm (pythonw, Port 8790), das nach dem
  Schließen weiterläuft. Logik/Oberfläche liegen außerhalb → Änderungen ohne Neubau. `SONGSERIE_HUD.bat` und der
  Autostart starten jetzt die exe (Edge nur Rückfall). Live: Fenster „APORIA Songserie“ geöffnet, WebView2-Prozesse da.

## N3. Player, Bewerten, Song ändern
- Player-Leiste im Fenster (`/api/audio`, mit Range = Spulen), „Anhören“ spielt im Fenster statt extern.
- Bewerten (Dialog, Note 1–5 + Text) → `songserie._bewerten_auf` über den Änderungs-Eingang (Lernbuch, Komponisten-Wissen,
  bei Note 1–2 Neu-Produktion mit Hinweisen wie im Chat). Die Nachricht für die Annahmeprüfung wird aus der im Fenster
  gewählten Spezies, dem Text des Nutzers und der gewählten Note gebildet („<Spezies>: <Text> Note n“) – die Wahl trifft
  der Nutzer selbst; ein Modell ist nicht beteiligt.
- `bewerten()` umgebaut in `bewerten()` + `_bewerten_auf(z, …, nur_pruefen)`; Verhalten im Chat unverändert (48/48).
- Song ändern (Dialog: Liedtext, Stil, Länge, Tempo) → Status `neu_vertonen`, Vorrang; `lauf()` vertont nur neu
  (`neu_vertonen()` → Musik-API `/musik`, Ollama vorher entladen), alte Fassung nach `_ersetzt`, neuer Ordner mit
  Text/Komposition, Dossier/Prüfbericht übernommen. Abbruch/verwaist/Fehler-Wiederholung bleiben Neu-Vertonung. Neuer
  Fehlercode **SE10** (Neu-Vertonung fehlgeschlagen, Änderung bleibt erhalten).

## N4. Tests (zusätzlich 26, gesamt 80/80)
P0–P6 Player (ganz, Range 206, 416, unbekannt, außerhalb der Ablage, Liedtext lesen); BW1–BW7 Bewerten (sofort gelernt,
Note 0/6/x, schlecht ohne Text, unbekannt, zu lang, während Lauf ohne Nebenwirkung vorgemerkt, danach ersetzt +
Hinweise); SA1–SA8 Song ändern (leer, 6001 Zeichen, ohne Song, Länge 500, angenommen, nur neu vertont mit genau den
Werten, neuer Ordner/_ersetzt, Text danach lesbar); F4 Musik-API aus → SE10; F5 verwaiste Neu-Vertonung; H9/H10 über
den Server. Gefundene eigene Fehler: SE-Codes wurden zu SF01 umgeschrieben; ein ersetzter Song galt noch als vorhanden
→ beide behoben, danach 80/80.

## N5. Einschränkungen (zusätzlich)
- Player: WAV-Dateien sind ca. 90 MB; Spulen funktioniert über Range.
- Neu-Vertonung nutzt denselben Gesang (ACE-Step) wie die Serie; die eigene Stimme (Applio, S3c) ist nicht eingebunden.
- Bewertungen während eines laufenden Songs werden erst nach dem Song übernommen (Fenster zeigt das an).
- Der laufende Serienprozess hat noch den alten Code; `neustart_nach_song` (PID 14976) setzt nach Humanoide mit dem
  neuen Code fort. Erst danach wirken Vorgaben/Bewertungen/Änderungen aus dem Fenster während eines Laufs.

## N6. Fix 12.12.2026 ca. 08:45 – „Fenster blinkt kurz auf“ (Nutzerbefund)
- Ursache: `songserie._pid_lebt` rief `tasklist` auf. Aus dem unsichtbaren Steuerprogramm (pythonw) bekam jeder Aufruf
  ein eigenes Konsolenfenster; das Fenster fragt alle 3 s den Stand ab (+ Banner jede Minute) → Aufblinken.
- Behebung (`songserie.py`, Sicherung `.vorFensterBlinken.bak`): Prozessprüfung direkt über die Windows-API
  (OpenProcess/GetExitCodeProcess), kein Hilfsprogramm. Hintergrundlauf startet mit CREATE_NO_WINDOW statt
  DETACHED_PROCESS (vorher bekam der Serienprozess über den venv-Starter ein eigenes, sichtbares Konsolenfenster).
- Tests: eigener/Kind-/beendeter/erfundener Prozess richtig erkannt, echter Serienprozess erkannt, 1000 Abfragen 0,013 s;
  s1b 80/80, Regression 48/48. Live: 20 s mit 60 Abfragen – kein Konsolenprozess aus Steuerprogramm oder Serie
  (die gezählten 5 stammten von Claudes eigenen Messbefehlen). Konsolenfenster des laufenden Serienprozesses (alter
  Startweg) ausgeblendet, Prozess unverändert weiter; ab dem nächsten Start entsteht es nicht mehr.
- Abnahme durch den Nutzer: offen (bitte melden, ob noch etwas aufblinkt).
