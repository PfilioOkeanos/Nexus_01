# KL + HW: Recherche zuklappbar · Werkbank im Steuerfenster · EXE aktuell halten – Abschlussbericht (12.12.2026)

## Auftrag (Nutzer)
- „den Editor weiter ausbauen mit den neuen Funktionen“
- „die EXE-Datei updaten“
- „ich arbeite mit Firefox … dort sollte das Ein- und Ausklappen möglich sein, weil die Recherchedaten komplett im Text landen“

## KL – Recherchedaten zuklappbar
**Befund** (echte Chat-Antwort 6469eab7…, Gravanten):
- Die Blöcke „Abgleich deines Auftrags mit dem Dossier“, „Lesebeleg“ und „Belegte Dossierdaten“ waren korrekt in `<details>` verpackt.
- Die Rechercheur-Ausgabe enthält aber tagartigen Text wie `<Behauptung> "…" -> belegt [GRA-SPE-001]`.
- Open WebUI liest `<Behauptung>` als HTML, der Aufklappblock zerbricht, und der ganze Recherchetext (~15.000 Zeichen) steht offen im Chat.

**Behebung** (`Agenten/aporia_team_pipe.py`, Sicherung `.vorKL.bak`):
- Neuer einziger Helfer `_klappblock(titel, inhalt)`: entschärft tagartige Stellen `<Wort…>` zu `‹Wort…›`. Das bleibt lesbar; Pfeile und Vergleiche wie `->` oder `3 < 5` bleiben unverändert.
- Alle 5 direkten `<details>`-Stellen und `_zuklappbar` laufen jetzt darüber (keine doppelte Logik).
- **Grenze:** Bereits gespeicherte alte Antworten bleiben, wie sie sind. Die Behebung gilt für neue Antworten.

## HW – Werkbank-Funktionen im Steuerfenster (`songserie_hud.html`, Sicherung `.vorHW.bak`)
**Reiter „Aufträge“:**
- Chat-Aufträge zeigen ihre Songs als Knöpfe „🎧 Titel“.
- Ein Klick öffnet den Song im Songtext-Reiter mit:
  - Anhören (Player unten)
  - Text bearbeiten und einfügen
  - „Text speichern“
  - „Mit diesem Text neu vertonen“ (mit Fortschritt)
  - Text- und Songnote 1–5 mit Begründung

**Songtext-Reiter (alle Songs):**
- Einfügeleiste (Intro, Strophe, Pre-Chorus, Refrain, Bridge, Breakdown, Outro) an der Cursorstelle.
- Neue **Textnote**, getrennt von der Songnote; Ablage in `bewertungen.jsonl` des Songordners.
- „Anhören“ auch bei fertigen Serien-Songs.

**Server (`songserie_steuerung.py`, Sicherung `.vorHW.bak`):**
- `auftraege()` liefert `werkbank` je Chat-Auftrag.
- Aktion `text_bewerten`.
- `song_lesen` liefert `text_bewertung`.

**`chat_werkbank.py`** (Sicherung `.vorHW.bak`):
- `bewertung_ablegen` (gemeinsame Regeln: Note 1–5, bei 1–2 Grund Pflicht).
- `werkbank_songs`.
- `_bewertungen` liest die Quellen chat und steuerfenster.

**Fix während des Baus:** `chat_werkbank` wurde je Anfrage neu geladen. Dadurch galt die Sperre „eine Neu-Vertonung zur Zeit“ nicht über Anfragen hinweg. Jetzt wird das Modul einmal je Prozess geladen.

**Nachgetragen:** Tokens für die zwei bestehenden Chat-Songs (Aufträge 1637 und 1704), damit sie in der Werkbank erscheinen.

**Hinweis:** Der Chat-Auftrag 1823 (Gravanten) wurde um 18:52 über die Auftragsverwaltung gelöscht. Er liegt im Windows-Papierkorb und ist wiederherstellbar.

## EXE – aktuell halten (`hud_exe/songserie_fenster.py`, Sicherung `.vorHW.bak`; alte EXE `Launcher/SongserieSteuerung.exe.vorHW.bak`)
**Problem:** Die EXE ist nur das Fenster. Lief noch ein Steuerprogramm mit altem Code, fehlten die neuen Funktionen bis zum Neustart von Hand.

**Neu im Steuerprogramm:**
- `GET /api/version`: geladener Codestand, Dateistand, veraltet, Neu-Vertonung läuft.
- Aktion `neu_laden`:
  - startet einen neuen Prozess, der wartet, bis der Port frei ist;
  - der alte Prozess beendet sich nach der Antwort;
  - nicht während einer Neu-Vertonung (SF10);
  - nur aus dem Steuerfenster selbst; aus dem Chat-Fenster mit Origin null kommt 403.

**Neu in der EXE beim Start:**
- Veralteter Code → neu laden.
- Steuerprogramm von vor diesem Update (kennt `/api/version` nicht) → genau dieses Steuerprogramm (`songserie_steuerung.py serve`) beenden und neu starten.
- Die Serie läuft in einem eigenen Prozess (`songserie.py lauf`) und wird nicht berührt.

**Neu gebaut** mit `hud_exe/bauen.bat` (PyInstaller) → `Launcher/SongserieSteuerung.exe` (19:07).

**Live geprüft:**
- EXE gestartet → altes Steuerprogramm (PIDs 29204/4564) ersetzt (31400/24920); `/api/version` zeigt veraltet=false.
- Datei angefasst → veraltet=true → `neu_laden` → veraltet=false.
- `neu_laden` ohne Origin bzw. mit Origin null → 403.

## Tests
- `cw_werkbank_test.py`: **40/40** (+10 HW-Prüfungen):
  - Textnote positiv
  - Note 2 ohne Grund
  - falsche Note, Art oder Ordner
  - Token-Filter
  - Aufträge mit Werkbank
  - Version
  - neu_laden während einer Vertonung → SF10
  - Modul einmal je Prozess
  - HTTP-Version
  - neu_laden mit Origin null → 403
- `aufklappen_test.py`: **22/22** (+6 KL):
  - `<Behauptung>` entschärft
  - genau ein details-Paar
  - Pfeile und Vergleiche bleiben
  - Titel maskiert
  - leerer Inhalt
  - Komposition über denselben Helfer
- **Regression (alle grün):**

  | Test | Ergebnis |
  |---|---|
  | fenster | 8 |
  | s4c | 43 |
  | s4 | 46 |
  | s1b | 80 |
  | songserie | 48 |
  | musikstart | 6 |
  | kontextschutz | OK |
  | ma1 | 19 |
  | ma3 | 65 |
  | ma4 | 43 |
  | ue1 | 38 |
  | nachtbetrieb | 14 |
  | sk | 90 |
  | chatfolge | 32 |
  | agentennetz | 47 |
  | beat | 29 |
  | b1 | 79 |
- **Im eingebauten Browser:** Chat-Song „Pyrokariden im Licht“ geöffnet. Alle Knöpfe sichtbar, Einfügen funktioniert, Player spielt (240 s). Nichts gespeichert.

## Eingespielt
- Team-Pipe in Open WebUI: DB == Datei (True), vorher kein Lauf aktiv.
- Steuerprogramm läuft mit neuem Code (über die EXE ersetzt).

## Offen / ehrlich
- **Firefox / Open WebUI:** Die Darstellung neuer Antworten hat nur der Nutzer geprüft; Claude meldet sich dort nicht an.
- **Alte Antworten im Chat** bleiben aufgeklappt. Sie wären per DB-Korrektur reparierbar; das ist nicht gemacht, weil es Nutzerdaten ändert.
- **Abgenommen:** offen, die Abnahme macht der Nutzer.
