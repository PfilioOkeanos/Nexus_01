# Fixbericht Songserie S1b + S4 (12.12.2026)

Nur tatsächliche Korrekturen, chronologisch. Neue Einträge werden unten angehängt; alte bleiben unverändert.

## F1 – Konsolenfenster blinkt alle 3 s (Nutzerbefund „plopt immer kurz ein fenster auf“)
- Ursache: `songserie._pid_lebt()` startete `tasklist`; aus dem unsichtbaren Steuerprogramm (pythonw) bekam jeder Aufruf ein eigenes Konsolenfenster. Zweite Ursache: Hintergrundlauf mit `DETACHED_PROCESS` bekam über den venv-Starter ein sichtbares Konsolenfenster.
- Behebung: Prozessprüfung über Windows-API (OpenProcess/GetExitCodeProcess); Lauf mit `CREATE_NO_WINDOW`. Sicherung `songserie.py.vorFensterBlinken.bak`.
- Nachweis: 20 s / 60 Abfragen ohne Konsolenprozess aus Serie/Steuerung; 1000 Prüfungen 0,013 s; s1b 80/80, Regression 48/48.

## F2 – Banner in Open WebUI nicht sichtbar
- Ursache 1: Open WebUI zeigt Banner nur im neuen, leeren Chat (Navbar-Bedingung). Ursache 2: `dismissible: true` – einmal weggeklickt, merkt der Browser die feste ID `songserie` dauerhaft (`localStorage.dismissedBannerIds`).
- Behebung: `dismissible: false` (S4a). Text verweist auf `Launcher\SongserieSteuerung.exe`. Sicherung `songserie_steuerung.py.vorS4.bak`.

## F3 – Doppelter Neustart-Helfer
- Befund: zwei `neustart_nach_song`-Helfer liefen (erste Abfrage hatte den ersten nicht gezeigt). Behebung: den doppelten (PID 4388) beendet; Neustart lief einmal sauber (Protokoll „gestartet (bestaetigt Nutzer im Steuerfenster 08:34:06)“, neue PID 16000).

## F4 – SE-Fehlercodes wurden zu SF01 umgeschrieben / ersetzter Song galt als vorhanden (S1b-Tests BW3/BW4, SA3)
- Behebung: SF/SE-Codes werden durchgereicht; „Song vorhanden“ verlangt `os.path.isdir`. Danach 80/80.

## F5 – Regie im Gesang, Stimme widersprüchlich, Klang monoton (Nutzerbefunde B1/B2/B5)
- Ursachen und Behebung siehe `Baustein_S4ab_Abschlussbericht.md` (gesangstext, _stimme_angleichen, Rezept bestimmt Klang).

## F6 – Fehlercode-Kollision KW04 (S4b)
- KW04 war in `komponist_wissen.lernen()` schon für Schreibfehler vergeben. Duplikat-Hinweis auf **KW05** umgestellt (Code + Bauplan).

## F7 – Rezept-Reihenfolge und Suchfeld (S4b)
- Kategorien kamen in Sammeldatei-Reihenfolge (Hip-Hop zuerst) → Sortierung nach Kategorie-Ordner. Suchfeld im Fenster weiß (Browserstandard) → gleicher Stil wie Textfelder.

## F8 – Regressionstests nach gewollten Änderungen angepasst (S4)
- s1b T3a (`stil_nutzer` mitgegeben), SA6/SA8 (Klangwunsch vor altem Klang), komponist_wissen W5 (Grenze 9000), agentennetz S01/S09/S10/S23 (Songtext-Prüfer dort aus, eigener Test), genre P6 (Begriff GENRE-BIBLIOTHEK im Komponisten-Prompt wieder genannt). Sicherungen `.vorS4.bak`. Danach alle grün.
