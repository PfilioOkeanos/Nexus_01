# NEXUS – APORIA-Prüfer arbeitsfähig (Kontext, Arbeitsgedächtnis, KV-Cache) – Abschlussbericht 11.12.2026

Nachweisstufe: **Getestet** (Werkzeuge, Offline- und Live-Tests). **Abgenommen** ist noch nichts. Das vergibt nur der Nutzer.
Arbeitsweise: ArbeitsweiseA1Skill (Planen → Prüfen → Umsetzen → Testen → Bericht).
Grundlage: Skill-Bereinigung 11.12. (`SKILL_BEREINIGUNG_BERICHT_2026-12-11.md`). Dort war offen, dass der 32b-Prüfer ohne Skills arbeitet.

## 1. Ergebnis in Kürze

| Ziel | Stand | Beleg |
|---|---|---|
| Skills kommen beim 32b-Prüfer vollständig an | **erfüllt** | OWUI-Livetest: Prompt 10 374 Token < 14 336, beide Versionen, letzter Satz des Gesamt-Skillblocks wörtlich (5/6, s. 6.4) |
| Größerer Kontext | **8K → 16K**, ganz im VRAM | Messung 5.1 |
| KV-Optimierung | **Flash Attention + KV q8_0** (dauerhaft im Launcher) | Messung 5.1, Vergleich 5.2 |
| Arbeitskontext auf der SSD | `KI_Projekte\ArbeitsGedächnis` (Ordner des Nutzers) | 3 |
| Zusammenfassungen nachvollziehbar, Originale nachladbar | Fundstelle `[Qnn:Zeile]`, Kopien mit SHA-256 | Tests AG-T03/06/07 |
| Lange Prüfung fortsetzbar | **live nachgewiesen** nach hartem `taskkill` | 6.2 |
| Prüfer erkennt eingebaute Fehler mit Beleg | q8_0/16K: **8/9** in 3 Läufen, 1 Fehlalarm | 6.3 |
| Kein stilles Kürzen | AG01 (Skills passen nicht), AG10 (zu viele Durchläufe), Befundliste ohne Abschneiden | AG-T14d/18–20/29 |
| Ordner für lokale Modelle (Nutzerwunsch) | `E:\AI Programms` lesbar, Geheimnisse gesperrt | 4 |
| Ordner-/Dateiwerkzeuge (Nutzerwunsch) | `ordner_anzeigen`, `ordner_oeffnen`, `ordner_erstellen`, `datei_bearbeiten` | 4 |

Es gibt keinen neuen Prüfer, keine neue Agentenverwaltung und keine zweite Wissensdatenbank. Erweitert wurden nur vorhandene Bausteine: der Eintrag `aporia-pruefer-gruendlich`, `nexus_steuerung_tool`, `diagnose.py`, `richtlinie` (Bestätigung/Vorabfreigabe) und der Launcher.

## 2. Ausgangslage (Ist-Stand vor dem Auftrag)

- `aporia-pruefer-gruendlich` lief auf qwen3:32b mit `num_ctx` 8192 und `num_predict` 4096. Ollama kürzt den Prompt dann bei rund 4 100 Token. Die Skills hätten allein etwa 8 400 Token gebraucht und kamen deshalb nicht an (der Eintrag lief ohne Skills).
- Ollama 0.31.1 lief mit Standard-KV f16. Flash Attention ist laut Ollama-Dokumentation (Context7) automatisch, wo das Backend es unterstützt. `OLLAMA_KV_CACHE_TYPE` gilt global für alle Modelle.
- Modell qwen3:32b Q4_K_M: 64 Schichten, 8 KV-Köpfe zu je 128, Trainingskontext 40 960. Die Gewichte belegen rund 20 GB der RTX 4090 (24 GB). Arbeitsspeicher 31 GB.
- Lokale Modelle sahen nur `/projekte`. Ein Werkzeug zum Auflisten fehlt. `datei_lesen` verwies sogar auf eine nicht vorhandene Funktion `dateien_anzeigen`.

## 3. Arbeitsgedächtnis (`KI_Daten\NEXUS\arbeitsgedaechtnis.py`, neu)

Ablage je Prüfauftrag: `KI_Projekte\ArbeitsGedächnis\pa_<zeit>_<thema>\`

| Datei | Inhalt |
|---|---|
| `manifest.json` | Auftrag, Modell, num_ctx, Budget, Quellenindex (Pfad, SHA-256, Bytes, Zeilen, Git-Revision mit `+geaendert`), Durchlaufplan, Status, Messwerte je Durchlauf, Fehler |
| `originale\Qnn_*` | unveränderte Kopie jeder Quelle zum Auftragszeitpunkt |
| `kontext\grundlage.md` | Systemtext des Prüfers + Skills im Volltext, so wie Open WebUI sie führt (aus `/api/v1/skills`), A1 zuerst; SHA im Manifest |
| `zusammenfassung.md` | kompakte Übersicht ohne Modell erzeugt: Überschriften, Code-Köpfe und Regelzeilen, jede mit `[Qnn:Zeile]` |
| `durchlauf_NN.json` | Befunde je Durchlauf (Zwischenstand) |
| `ergebnis.md` | Schlussurteil (URTEIL / MÄNGEL / HINWEISE) mit Fundstellen |

**Kontextpriorität:**
1. Systemtext
2. A1 im Volltext
3. Manager-Skill und Prüferrolle
4. Auftrag
5. Übersicht
6. Volltext-Abschnitt
7. Nachladen

Passen die Punkte 1–4 nicht ins Budget, kommt AG01: Nichts startet, und nichts wird gekürzt.

**Durchläufe:**
- Kleine Dateien kommen ganz und gemeinsam in einen Durchlauf, große werden in eigene Durchläufe geteilt.
- Jede Zeile jeder Quelle wird genau einmal geplant (AG-T05).
- Ein Schlussdurchlauf fasst die Befunde zusammen.
- Der feste Prompt-Anfang (Grundlage) ist in jedem Durchlauf gleich, damit Ollama den KV-Cache wiederverwenden kann. Gemessen: Prompt-Auswertung in D2/D3 mit 43 000–155 000 tok/s statt rund 2 300.

**Wiederaufnahme und Sicherheit:**
- Fertige Durchläufe werden übersprungen.
- Eine Sperrdatei mit Prozessprüfung (Windows `OpenProcess`) verhindert Doppelstarts (AG07); eine verwaiste Sperre wird übernommen.
- Alle Dateien werden atomar geschrieben (tmp + replace).
- Modellwechsel ist möglich (`--modell`); er wird im Manifest protokolliert.

**Nachladen:** `Qnn:von-bis` liefert Originalzeilen mit Fundstellen. Vorher wird der SHA der Kopie geprüft; wurde sie verändert, kommt AG05. Das Modell kann Stellen anfordern (`"nachladen"`); sie werden im nächsten Durchlauf mitgeliefert.

**Veraltet (AG06):** Ändert sich ein Original nach dem Auftrag, meldet die Statusabfrage das je Quelle.

**Belegprüfung AG09 (ohne Modell):**
- Ein FEHLER, WIDERSPRUCH oder WIDERLEGT zählt nur mit einem wörtlichen Zitat, das in einer **in diesem Durchlauf gezeigten** Originalzeile steht (±2 Zeilen). Sonst wird er zum HINWEIS mit Vermerk.
- Ein falsches zeilengebundenes Zitat (`Qnn:Zeile: …`) macht den Befund ungültig.
- Teilstücke eines längeren Zitats zählen nicht einzeln.
- Damit bestätigt sich das Modell nicht selbst (Regel des Nutzers).
- Live hat AG09 ein erfundenes Zitat (`except Exception: pass`, im Code steht `return None`) herabgestuft.

**Zusammenführung:**
- Ein belegter Befund bleibt bestehen, bis er belegt WIDERLEGT wird. Schwächere Wiederholungen fallen weg.
- Belegte Befunde werden nie abgeschnitten. Nur Hinweise werden bei Platzmangel weggelassen, und zwar **gezählt**, mit Verweis auf die Dateien.

**Fehlercodes:**

| Code | Bedeutung |
|---|---|
| AG01 | Grundlage passt nicht ins Budget |
| AG02 | Quelle unzulässig oder geheim (übersprungen, protokolliert) |
| AG03 | Modell oder Open WebUI nicht erreichbar |
| AG04 | Antwort ist kein JSON (2. Versuch, danach Rohtext gesichert) |
| AG05 | Kopie oder Grundlage verändert, Fundstelle ungültig |
| AG06 | Original geändert |
| AG07 | Prüfung läuft bereits |
| AG08 | Auftrag unbekannt |
| AG09 | Beleg fehlt |
| AG10 | zu viele Durchläufe |

Quellen laufen durch den Lesebereich und die Geheimnissperre von `diagnose.py`. Dateien mit Geheimnissen werden nicht kopiert (AG-T02).

**Bedienung:**
- Kommandozeile: `python NEXUS\arbeitsgedaechtnis.py anlegen --auftrag … --quelle … [--hintergrund]`, außerdem `fortsetzen <id> [--bis N] [--modell M]`, `status`, `liste`, `nachladen <id> Q01:10-40`, `veraltet <id>` und `hintergrund <id>`.
- In Open WebUI über das vorhandene Werkzeug „NEXUS-Steuerung“ 1.6.0: `pruefauftrag_starten` (R2, Bestätigung im Browser oder Vorabfreigabe), `pruefauftrag_status` (mit Ergebnis und AG06), `pruefauftrag_fortsetzen` und `pruefauftrag_nachladen`.
- Nur Admins und nur lokale Modelle dürfen sie nutzen (`diagnose.modell_freigabe`).
- Die Prüfung läuft als eigener Prozess und übersteht einen Neustart von Open WebUI.

## 4. Nutzerwünsche während des Auftrags

**Ordner für lokale Modelle** (`diagnose.py`, Sicherung `.vorOrdnerAnzeigen.bak`):
- `E:\AI Programms` ist jetzt Lesequelle.
- Gesperrt sind zusätzlich:
  - Dateien: `auth.json*`, `*cookie*`, `key4.db`, `logins.json`, `sessionstore*`, `*.materialization-key` und `.webui_secret_key`.
  - Ordner: `KI_Konfig`, `_Umzug_Sicherung`, `.claude`, `.codex`, `.gemini`, `.config`, `AppData`, `profiles`, `sessions` und `mcp-oauth-locks`.
- Begründung: Unter `KI_Konfig` liegen Anmeldedaten von Claude und Codex sowie Firefox-Profilsicherungen.
- **Entscheidung des Nutzers möglich:** KI_Konfig bleibt bisher gesperrt.
- Containerpfade `/projekte/<name>/…` werden auf den Freigabepfad abgebildet.

**Werkzeuge:**
- **`ordner_anzeigen`** (Ordnerfreigaben 1.5.0): listet die Wurzeln oder einen Ordner (Tiefe ≤ 3, ≤ 400 Einträge). Gesperrte Einträge werden gezählt, aber nicht gezeigt. Die Route „Automatisch“ (Diagnose) kennt das Werkzeug; im Hinweis steht, „erst anzeigen, dann ‚fehlt‘ sagen“.
- **NEXUS-Steuerung 1.5.0 → 1.6.0:**
  - **`ordner_oeffnen`** öffnet einen Ordner im Explorer (R1, nur in Freigaben).
  - **`ordner_erstellen`** legt einen Ordner an (R2, nur in rw-Freigaben).
  - **`datei_bearbeiten`** ersetzt eine Textstelle, die genau einmal vorkommt. Es legt vorher eine `.bak` an, zeigt eine Vorschau ALT/NEU zur Bestätigung und lehnt Binärdateien und Nicht-UTF-8 ab.
  - Schreibende Aktionen fragen im Browser nach (`richtlinie.frage_nutzer`). Ohne Dialog gibt es keine Zustimmung, die Zustimmung wird also nicht simuliert.
  - Eine Vorabfreigabe gilt jetzt für `datei_schreiben`, `datei_bearbeiten` und `ordner_erstellen` gemeinsam.

## 5. Messungen

### 5.1 Kontext × KV-Typ (qwen3:32b, Nadel am Anfang, 85 % Füllung) – `Logs\kontext_messung.jsonl`

| KV | num_ctx | Größe (MiB) | ausgelagert (MiB) | Prompt tok/s | Antwort tok/s | Nadel |
|---|---|---|---|---|---|---|
| f16 (Standard) | 8 192 | 21 084 | 0 | 2 176 | 25,9 | ✓ |
| f16 | 16 384 | 23 660 | 1 913 | 1 685 | 14,1 | ✓ |
| f16 | 24 576 | 25 706 | 4 002 | 1 237 | 7,8 | ✓ |
| f16 | 32 768 | 27 802 | 5 918 | 938 | 4,4 | ✓ |
| q8_0 | 8 192 | 20 124 | 0 | 2 240 | 29,6 | ✓ |
| **q8_0** | **16 384** | **21 220** | **0** | **2 078** | **27,2** | ✓ |
| q8_0 | 24 576 | 22 865 | 1 165 | 1 704 | 15,2 | ✓ |
| q8_0 | 32 768 | 23 994 | 2 315 | 1 319 | 8,0 | ✓ |
| q8_0 | 40 960 | 25 155 | 3 180 | 1 209 | 5,5 | ✓ |
| q4_0 | 16 384 | 20 196 | 0 | 2 091 | 26,8 | ✓ |
| q4_0 | 32 768 | 21 364 | 0 | 1 743 | 23,1 | ✓ |
| q4_0 | 40 960 | 21 974 | 0 | 1 717 | 22,8 | ✓ |

- Der GPU-Speicher lag geladen bei 22,9–23,7 GB.
- 64K wurde nicht gemessen, weil der Trainingskontext des Modells bei 40 960 liegt.
- Die Spalte „f16 explizit + FA=1“ ist identisch mit dem Standard: Flash Attention war bereits aktiv.

### 5.2 Prüfqualität q8_0/16K gegen q4_0/32K – `Logs\pruefer_live_test.jsonl` (Endstand v3, je 3 Läufe)

| Einstellung | Durchläufe | gefunden (von 3) | Fehlalarme | Antwort tok/s | Dauer |
|---|---|---|---|---|---|
| **q8_0, 16K** | 4 | 2 / 3 / 3 = **8/9** | 1 / 0 / 0 | 33–36 | 36–51 s |
| q4_0, 32K | 2 | 2 / 2 / 2 = 6/9 (R5 nie) | 1 / 0 / 0 | 32–37 | 24–32 s |

Entscheidung: **q8_0 mit 16K.** q4_0 bietet mehr Kontext, prüft aber messbar schlechter. Das deckt sich mit der Ollama-Dokumentation: Bei Modellen mit hoher GQA-Zahl wie Qwen kann q4_0 die Genauigkeit spürbar senken.

Längere Prüfungen erledigt das Arbeitsgedächtnis über mehrere Durchläufe statt über einen größeren Kontext.

## 6. Tests

| Test | Ergebnis |
|---|---|
| `NEXUS\tests\arbeitsgedaechtnis_test.py` (ohne Modell: Plan, Skills voll, AG01–AG10, Wiederaufnahme mit simuliertem Ausfall, Nachladen, veraltet, Manipulation, Sperre, Zusammenführung) | **32/32** |
| `NEXUS\tests\dateiwerkzeuge_test.py` (ordner_erstellen/datei_bearbeiten/ordner_oeffnen, Ablehnung, kein Dialog, ro/außerhalb/`..`, kein Admin, Binär, mehrdeutig, Vorabfreigabe 3× und aufgebraucht) | **19/19** |
| `diagnose_test.py` (Regression) | **58/58** |
| `b1_diagnoseweg_test.py` (Regression Pipe „Automatisch“) | **79/79** |
| Live: Kontextmessung | 15 Läufe, Nadel 15/15 |
| Live: Prüfprobe | siehe 6.1–6.3 |
| Live: Skills über Open WebUI | **5/6**, siehe 6.4 |
| Ollama-Regression unter q8_0 | qwen3:14b antwortet richtig (17·3 = 51), bge-m3 liefert Embeddings |

### 6.1 Prüfprobe

Die Probe liegt in `KI_Projekte\ArbeitsGedächnis\_pruefprobe\`. Darin sind `speicherplan.md` (Regeln R1–R6) und `speicherdienst.py` mit drei eingebauten Fehlern:
- md5 statt SHA-256 (R2),
- `MAX_SICHERUNGEN` 5 statt 3 (R3),
- `except: return None` (R5).

Zwei Stellen sind korrekt (R1 atomar, R6 Version) und dürfen nicht gemeldet werden. Die Lösung liegt in einer eigenen Datei, die dem Prüfer nicht übergeben wird. Die Bewertung erfolgt ohne Modell über Stichwörter im MÄNGEL-Teil. Für mehrere Durchläufe kam `NEXUS\richtlinie.py` als großer Hintergrund hinzu.

### 6.2 Wiederaufnahme live

1. Der Auftrag lief im Hintergrund. Nach D1 habe ich den Prozess mit `taskkill /F` beendet. Der Status stand danach auf `1/3`, die Sperrdatei blieb verwaist zurück.
2. `fortsetzen` hat die Sperre übernommen, D1 übersprungen und D2 und D3 nachgeholt.
3. Ein zweiter Lauf (32K) wurde mit `--bis 1` angehalten und anschließend fortgesetzt.

### 6.3 Funde unterwegs (selbst gefunden und behoben, ehrlich)

1. **Erster Mehrdurchlauf (vor der Korrektur):** Das Modell meldete in D1 Fehler über eine Datei, die es nur aus der Übersicht kannte. Daraus entstand der Fehlalarm R1 und R3 wurde übersehen. Behoben durch drei Maßnahmen:
   - kleine Dateien ganz in einen Durchlauf,
   - die Regel „FEHLER nur über gezeigten Volltext“,
   - AG09.
2. **Wiederholungen verdrängen Belege:** Spätere Durchläufe wiederholten Befunde mit schlechteren Zitaten, und diese verdrängten den belegten R5-Befund. Behoben durch die Zusammenführung („belegt bleibt“) und die Anweisung „nicht wiederholen“.
3. **AG09 zu streng, dann zu locker:**
   - Zuerst wurden richtige Zitate im Format `Qnn:Zeile: text` ohne Anführungszeichen herabgestuft (q4-Lauf v2: 0/9).
   - Dann ließ das Teilstück `'stand.sav'` ein erfundenes Zitat durch.
   - Beides ist behoben, und beide Fälle sind als Tests aufgenommen (AG-T27/28).
4. **Stilles Kürzen im eigenen Entwurf:** `plan[:MAX_DURCHLAEUFE]` und `t[-max_zeichen:]` hätten Inhalte weggelassen. Ersetzt durch AG10 und die gezählte Auslassung.
5. **Prozessprüfung über `tasklist`:** lieferte unzuverlässige Ausgabe (stdout `None`). Ersetzt durch `OpenProcess`.

Verbleibende Schwäche: 1 Fehlalarm in 3 Läufen (R1 „nicht atomar“) bei beiden Einstellungen. Das Schlussurteil stammt weiter vom Modell. AG09 prüft nur, ob der Beleg echt ist, nicht ob die Schlussfolgerung stimmt.

### 6.4 Skills im Open-WebUI-Weg (`NEXUS\tests\pruefer_skills_owui_test.py`)

- Der Prompt hat 10 374 Token, also mehr als 8 000 (Skills voll) und weniger als 14 336 (nicht gekürzt).
- A1 1.1.0 und Manager 1.0.0 werden richtig genannt.
- Der letzte Satz des Manager-Skills, also das Ende des gesamten Skillblocks, wird wörtlich zitiert.
- **FEHL:** Als „letzte Zeile von A1“ zitiert das Modell die drittletzte Zeile („Keine weiteren Architekturblöcke beginnen.“). Der Text dahinter ist angekommen, weil der Manager-Skill danach folgt. Es ist also eine Ungenauigkeit des Modells, kein Abschneiden. Das Prüfkriterium wurde nicht gelockert.

## 7. Geänderte Dateien und Sicherungen (Rückweg)

| Datei | Änderung | Sicherung / Rückweg |
|---|---|---|
| `Launcher\START_KI_ZENTRALE_SAFE.bat` | `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0` | `.vorKVCache.bak`; beide Zeilen löschen und Ollama neu starten |
| OWUI-Eintrag `aporia-pruefer-gruendlich` | num_ctx 16384, num_predict 2048, skillIds A1 + Manager | `Assistenten\aporia-pruefer-gruendlich_vorKontext_20261211_133131.json` (Original); `python NEXUS\pruefer_kontext.py zurueck <json>` – **Hin- und Rückweg live geprüft** (8192/4096/[] ↔ 16384/2048/[A1,M]) |
| `Assistenten\assistenten_einrichten.py` | Eintrag ctx 16384, max_token 2048, skills [A1, M] (damit ein erneuter Lauf nicht zurücksetzt) | `.vorPrueferKontext.bak` |
| `NEXUS\pruefer_kontext.py` | neu: ändert nur diesen einen Eintrag | löschen |
| `NEXUS\arbeitsgedaechtnis.py` | neu | löschen; Zwischenstand `.vorBelegpruefung.bak` |
| `Agenten\nexus_steuerung_tool.py` | 1.4.0 → 1.6.0 | `.vorDateiwerkzeuge.bak` (1.4.0), `.vorArbeitsgedaechtnis.bak` (1.5.0); danach `nexus_steuerung_installieren.py` (Funktionsliste in dessen `.vorDateiwerkzeuge.bak`) |
| `Agenten\auto_modell_pipe.py` | Gruppe „nexus“ + neue Funktionen, Diagnose + `ordner_anzeigen` | `.vorOrdnerAnzeigen.bak` (vor beiden Änderungen); `.vorArbeitsgedaechtnis.bak` enthält schon die Datei-Werkzeuge; `auto_einrichten.py --kein-standard` |
| `NEXUS\diagnose.py`, `Agenten\ordnerfreigaben_tool.py`, `ordnerfreigaben_installieren.py`, `modellkatalog.json` | Ordnerzugriff, `ordner_anzeigen` | jeweils `.vorOrdnerAnzeigen.bak` |
| neue Tests | `arbeitsgedaechtnis_test.py`, `dateiwerkzeuge_test.py`, `kontext_messung.py`, `pruefer_live_test.py`, `pruefer_skills_owui_test.py` | – |

Ollama läuft gerade mit denselben Werten, wie sie im Launcher stehen. Gestartet wurde es aber aus einem eigenen Fenster „Ollama Server“ statt über den Launcher. Ollama wurde nicht aktualisiert.

## 8. Offene Punkte und Entscheidungen des Nutzers

1. **Browserprüfung:**
   - ein Prüfauftrag über `pruefauftrag_starten` mit deiner Bestätigung,
   - `datei_bearbeiten` / `ordner_erstellen` mit Bestätigung (positiver Schreibweg; eine simulierte Zustimmung gibt es nicht),
   - die Antwort der Route „Automatisch“ nach `ordner_anzeigen`.
2. **KI_Konfig** bleibt für Modelle gesperrt (Anmeldedaten). Freigabe nur auf deinen Wunsch.
3. **q8_0 gilt global.** Alle Modelle haben jetzt einen halb so großen KV-Cache. Regression 14b und bge-m3 bestanden; ein Verhaltenstest der übrigen Assistenten steht aus.
4. **Fehlalarmrate 1/3** bei der R1-Probe. Möglicher nächster Schritt: Prüfung der Prüfer nach NEXUSManagerSkill, also ein zweites Modell (z. B. qwen3:14b), das nur MÄNGEL gegen die Originale gegenprüft.
5. Aus der Skill-Bereinigung weiter offen: die Verhaltensschwäche V6/V7 (zu vorsichtig).

Nächster Baustein (Empfehlung): Prüfung der Prüfer für die MÄNGEL des Schlussurteils (Punkt 4) und Browserabnahme (Punkt 1).
