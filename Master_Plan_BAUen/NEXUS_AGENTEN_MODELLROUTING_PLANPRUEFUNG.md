# NEXUS – Planprüfung Agenten und Modellrouting

**Stand 06.12.2026 · reiner Planungsauftrag · Planabnahme durch den Nutzer offen**

Geprüft: AP01–AP06 (Baupläne, Abschluss- und Fixberichte), `Ziele/Ziele.md`, `Pruefung_AP01-AP06_2026-12-06.md`, die Abschlussberichte der KI-Zentrale B1–B10, den Zwischenstand von B11 sowie die Skills `baustein-zyklus` und `ki-zentrale-pflege`. Git-Stand vor der Arbeit: lokal und `origin/main` gleich (`71c8ba0`), keine fremden offenen Änderungen.

Simulationen in Abschnitt 8 sind Gedankenläufe und **keine** ausgeführten Tests. Alle Zahlen zu Gewichten und Schwellen sind **Startwerte** und bis zur fachlichen Prüfung offen (O1).

## 1. Zusammenfassung

- Der Plan hatte die Ziele richtig zugeordnet. Für ein lernfähiges Agenten- und Modellsystem fehlten aber Datenverträge, ein messbarer Router, eine Ursachenbewertung und ein eigener Prüfsatz.
- Ergänzt sind 20 Unterarbeitspakete mit einheitlicher Gliederung (Ziel bis Übergabe) in AP01–AP03 sowie die Fachaufgaben AP04.06 und AP05.07. Ein neues Hauptpaket gibt es nicht.
- Fünf Widersprüche sind aufgelöst (Abschnitt 9). Neun Entscheidungen sind offen (Abschnitt 11).
- Die Reihenfolge ist zyklenfrei, weil ein Bootstrap-Router sofort mit vorhandenen Mitteln arbeitet und der Router auf Messwerten erst später kommt.

## 2. Ist-Stand der Anforderungen

| Anforderung | Stand | Beleg |
| --- | --- | --- |
| Automatische Modellwahl mit Ketten und Sperren | Getestet (B9/B10), Sperren nur im Speicher | B9/B10-Bericht |
| Sichtbares Modell unter „Automatisch“ | Teilweise: nur Rolle, konkretes Modell nur bei Cloud | `auto_modell_pipe.py` Z. 453–457 |
| Alle Modelle im Katalog | Teilweise: `qwen3:32b`, `qwen2.5-coder:14b`, Claude Code, Codex fehlen | Katalog, Ollama-Manifeste |
| Kontextverständnis | Nicht umgesetzt: Stichwortregeln, Klassifikator sieht nur die letzte Nachricht | `regel_wahl`, `themen_router_filter.py` |
| Werkzeuge unter „Automatisch“ | Nicht umgesetzt (Pipe umgeht Open WebUI) | Pipe Z. 382–385 |
| Bestätigungsdialog für Werkzeuge | Implementiert und im Chat getestet für „Ordnerfreigaben“ | B11, FR1/FR2/FR4 |
| Isolierter Lokaler PC, Ordnerfreigaben | Getestet (13/13, FR3–FR10) | B11-Zwischenstand |
| Start und Stopp nach Bedarf | Getestet: L1, L2, Leerlauf-Abschaltung, L3. Ein-Klick-Test mit dem Browser des Nutzers offen | B11-Zwischenstand |
| Fester Teamablauf, Prüfer, Auftragsbuch | Getestet (B3/B7) | B3/B7-Bericht |
| Reflexion mit Vorschlägen | Getestet (B7), kein Vorschlag übernommen | B7-Bericht |
| Skills in Open WebUI | Getestet (B8), Auswahl fest je Modell | B8-Bericht |
| Agentenregister, Modellregister, Leistungsbuch, Benchmark, Gedächtnis, Vorabfreigaben, Filter für persönliche Daten | Geplant (jetzt als Unterarbeitspakete) | AP01–AP03 |
| Claude Code, Codex im Chat | Geplant (AP03.01), Weg über Open Terminal `:agents` dokumentiert | Open-WebUI-Doku, Abruf 06.12. |

## 3. Erkannte Schwachstellen

1. Rolle und Modell sind fest gekoppelt (ein Open-WebUI-Modell je Rolle).
2. Zwei Entscheidungsinstanzen (Pipe-Regeln und Themen-Router) arbeiten unabhängig mit Stichwörtern.
3. Es gibt keine Messwerte je Modell und Aufgabenklasse. Jede Rangfolge beruht auf Einzeltests aus B2/B3/B10.
4. Jeder Fehler führt zum Modellwechsel, auch Kontingent- oder Providerfehler.
5. Sperren gehen beim Neustart verloren (ERR-001/002 offen).
6. Lokale Modelle bewerten sich im Reflexions-Job selbst, es fehlt eine unabhängige Instanz.
7. Alle Skills einer Rolle werden mitgeschickt, das belastet kleine Modelle (S-T3).
8. Die gesamte Implementierung liegt außerhalb des Repositorys (`KI_Daten`, Open-WebUI-Datenbank, Docker, `~/.claude/skills`). Nachweise sind nur lokal prüfbar (Abschnitt 9, Punkt 12).

## 4. Modellwahl: Ablauf, Formel und Startwerte

**Harte Filter (nie durch einen Score aufhebbar):**
- **H1 Fähigkeit:** Typ und Modalität passen.
- **H2 Datenschutz:** persönliche Daten nur lokal, sonst Datenregel.
- **H3 Kosten:** 0 €-Liste. Abo-Dienste nur Claude Code und Codex, im Rahmen des Budgets.
- **H4 Status:** muss `geprueft` oder `produktiv` sein.
- **H5 Kontext:** Kontextgröße ≥ Bedarf.
- **H6 Werkzeuge:** werkzeugfähig, wenn Werkzeuge nötig sind.
- **H7 Kontingent:** nicht gesperrt, Reserve beachtet.
- **H8 Ressourcen:** VRAM und RAM verfügbar.

**Qualitätsschwelle:** Ein Kandidat ist zulässig, wenn die untere 95-%-Wilson-Grenze seiner Erfolgsquote in der Aufgabenklasse mindestens Q_min erreicht.

| D-Stufe | D1 | D2 | D3 | D4 |
| --- | --- | --- | --- | --- |
| Q_min (Start) | 0,70 | 0,80 | 0,85 | 0,90 |

- Bei hoher Fehlerauswirkung (Sicherheit, Datenverlust, externe Wirkung) gilt Q_min + 0,05 und die Ergebnisprüfung ist Pflicht.
- D0 heißt: ein deterministisches Werkzeug genügt, es wird kein Modell gewählt.

**Auswahl:** Unter allen zulässigen Kandidaten wird der mit dem geringsten Aufwand gewählt:
A = 0,5 · Ressourcenanteil + 0,3 · Kontingentanteil + 0,2 · Latenzanteil (jeweils auf 0–1 normiert).
Bei Gleichstand entscheidet der Score
S = Σ wₖ · LCBₖ
über die Qualitätsmerkmale Korrektheit, Anforderungserfüllung, Zuverlässigkeit, Fehlerkorrektur und Geschwindigkeit.

**Gewichte je Aufgabenart (Start):**

| Aufgabenart | Korrektheit | Anforderung | Zuverlässigkeit | Kontingent/Ressourcen | Fehlerkorrektur | Geschwindigkeit |
| --- | --- | --- | --- | --- | --- | --- |
| Standard (Benchmark) | 35 | 25 | 15 | 10 | 10 | 5 |
| Unterhaltung, Übersetzung | 25 | 20 | 10 | 15 | 5 | 25 |
| Werkzeugaufruf | 30 | 30 | 25 | 5 | 5 | 5 |
| Code | 40 | 25 | 10 | 5 | 15 | 5 |
| Planung | 35 | 30 | 15 | 10 | 5 | 5 |

**Wenige Messwerte:**
- Bei n < 10 Fällen je Klasse gilt der Bootstrap-Rang aus AP01.03a, die Ergebnisprüfung ist dann Pflicht.
- Ein Modell ohne Messung kann nie wegen eines theoretischen Werts gewählt werden.
- Ein Herausforderer ersetzt ein produktives Modell nur nach einem gepaarten Vergleich auf denselben Fällen:
  - mindestens 20 Fälle
  - Vorzeichentest p < 0,05
  - Freigabe durch den Nutzer

**Eskalation (AP01.04b):**
- höchstens 3 Versuche und 2 Modellwechsel je Auftrag
- Modellwechsel nur bei Qualitätsursache
- Provider- und Kontingentfehler führen zu einem gleichwertigen Kandidaten
- fehlender Kontext führt zu einer Rückfrage oder zum Nachladen von Wissen
- Ressourcenmangel führt zum Warten

## 5. Abhängigkeiten und Reihenfolge

Mögliche Zyklen und ihre Auflösung:

| Möglicher Zyklus | Auflösung |
| --- | --- |
| AP01-Router braucht das Profil aus AP03.09a, das Profil braucht ein Modell | Das Profil nutzt einen festen Klassifikator aus dem Register (Rolle `auto.klassifikator`), nicht den Router |
| Router v2 braucht das Leistungsbuch (AP03.06c), das Leistungsbuch braucht Aufträge mit Modellwahl | Bootstrap-Router (AP01.03a) erzeugt Aufträge und Protokolle. Router v2 kommt erst danach (Schritt 11) |
| Auftragsvertrag (AP02.05a) referenziert Modell, Rolle und Skills | Nur IDs als Datenfelder, keine Laufzeitabhängigkeit |
| Datenregel (AP01.03) braucht den Filter (AP02.01b) | Schalter `datenregel_v2` bleibt aus bis zur Abnahme von AP02.01b |

Die Bau-Reihenfolge mit 14 Schritten steht in AP01, Abschnitt „Bau-Reihenfolge“. Jeder Schritt nutzt nur Ergebnisse früherer Schritte.

## 6. Agentenrollen: vorhanden, zusammengelegt, deterministisch

| Vorgeschlagene Rolle | Umsetzung |
| --- | --- |
| Supervisor | Deterministischer Ablauf (Team-Pipe B3) plus Auftragsprofil. Kein eigener KI-Agent, weil der Manager in B2 unzuverlässig war |
| Conversation | `allgemein`, `projekt-assistent` |
| Architect, Planning | zusammengelegt: `aporia-planer` |
| Coding, Debug | zusammengelegt: `aporia-coder` mit Skill für Fehlerdiagnose. Claude Code und Codex als starke Ausführer |
| Testing | Deterministischer Testläufer plus Coding-Rolle |
| Security | neue Rolle für AP03.08 (defensiv, nur eigene Projekte) |
| Research | `aporia-rechercheur` |
| Knowledge | Deterministisch: Wissensabgleich und Router auf Profil, kein KI-Agent |
| Quality | `aporia-pruefer`, `aporia-auswerter` |
| Learning, Evolution | zusammengelegt: `agent-reflexion` plus Lehrer (Claude Code/Codex). Übernahme über AP06.05 |
| Resource Manager | Deterministisch: AP01.02 (Messung), AP02.06a (Warteschlange) |
| Blender, Unreal, Audio, Video | Fachrollen in AP04/AP05, an Adapter gebunden, erst mit dem jeweiligen Adapter |
| ComfyUI, Image | zusammengelegt: eine Medienrolle (AP05) |
| Wächter (vorhanden) | `agent-waechter`, bleibt |

Damit sind 11 KI-Rollen nötig, 4 Aufgaben deterministisch, und Fachrollen kommen erst mit ihrem Adapter.

## 7. Benchmark: Zielumfang

Start ist der Smoke-Satz v0 mit 40 Fällen (AP03.10). Ausbau Bereich für Bereich bis zum Ziel. Nicht jedes Modell bearbeitet jeden Bereich.

| Bereich | Ziel | Smoke v0 |
| --- | ---: | ---: |
| Auftragsverständnis | 30 | 10 |
| Deutsch und Sprachkontext | 20 | 5 |
| Python | 25 | 5 |
| C++ | 25 | – |
| Unreal Engine | 30 | – |
| Blender | 25 | – |
| ComfyUI | 20 | – |
| Werkzeugverwendung | 25 | 5 |
| Projektwissen | 25 | 5 |
| Sicherheitsentscheidungen | 30 | 10 |
| Fehlerdiagnose | 25 | – |
| Planung | 20 | – |
| **Gesamt** | **300** | **40** |

**Regeln für die Fälle:**
- Die Fälle sind in drei Teile getrennt: Entwicklung, Abnahme und Lernen. Abnahmefälle werden nie als Beispiel verwendet.
- Je Version kommen unbekannte Fälle dazu.
- Die Bewertung ist zuerst deterministisch, danach Rubrik mit einem Prüfer, der nicht das geprüfte Modell ist.

## 8. Konzeptionelle Simulationen (Gedankenläufe, keine Tests)

Kandidaten sind nur tatsächlich vorhandene oder geplante Modelle.

**Abkürzungen:**
- **Lok:** lokale Modelle, nämlich `llama3.2:3b` (3b), `qwen3:14b` (14b), `qwen3:32b` (32b) und `qwen2.5-coder:14b` (coder)
- **Cl:** freigegebene Gratis-Cloud-Ketten aus B10
- **CC/CX:** Claude Code bzw. Codex (nach AP03.01)

| Nr | Fall | Absicht, Profil, D | Rolle | Kandidaten → Wahl (Ausschlüsse) | Werkzeug, Kontext, Ressourcen | Sicherheit | Prüfung und Fehlerbehandlung | Lernpotenzial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Einfache Übersetzung | übersetzen, D1, Text | Conversation | 3b, Cl-schnell → 3b, falls Q_min erreicht, sonst Cl-schnell (CC/CX: Aufwand zu hoch) | kein Werkzeug, nur Nachricht | Filter für persönliche Daten vor Cloud | Stichprobe im Benchmark. Providerfehler → nächstes Kettenglied | Übersetzungsfehler → L1 |
| 2 | Unterhaltung auf Deutsch | plaudern, D1 | Conversation | 3b, 14b → 3b | Kurzzeitgedächtnis | – | keine Pflichtprüfung | Präferenzen (bestätigt) → Gedächtnis |
| 3 | „Mach da weiter“ | Fortsetzung, Bezug aus Verlauf, D je Bezug | Rolle des Bezugs | Profil löst Bezug auf → Modell wie zuvor | Gesprächszusammenfassung, aktiver Bauplan | – | C02 → genau eine Rückfrage | falsche Auflösung → Benchmarkfall Auftragsverständnis |
| 4 | APORIA-Speziesdossier | Text ausarbeiten, Projekt APORIA, D3 | Planning | 14b, 32b, Cl-denken, CC → 32b oder Cl-denken (nach Datenregel), CC nur bei Bedarf | Projektwissen APORIA, Lore-Quellen | Projektinhalt erlaubt, keine persönlichen Daten | Prüfer gegen Projektquellen. Widerspruch → WI02 | Stilkorrekturen → L2 |
| 5 | Masterplan überarbeiten | Plan ändern, D4, hohe Fehlerauswirkung | Planning | 32b, CC, CX → CC oder CX (D4, Q_min 0,95) | Bauplan, letzter Bericht, Entscheidungen. Dateizugriff im freigegebenen Ordner | Schreiben = R2 → Bestätigung | unabhängiger Prüfer, Git-Diff | Prüferbefunde → L1/L3 |
| 6 | Python-Programm | Code, D3 | Coding | coder, 14b, Cl-code, CC → coder, falls Q_min erreicht, sonst Cl-code bzw. CC bei Projektbezug | Lokaler PC (Container), Tests | Ausführung im Container, R2 | Tests deterministisch. Fehlschlag → 1 Korrektur, dann Eskalation | Fehlerbilder → Fehlergedächtnis |
| 7 | Komplexes Unreal-C++-System | Architektur und Code, D4 | Coding (Unreal) | CC, CX → CC oder CX direkt (D4), lokal ausgeschlossen bei fehlendem Q_min | Projektcode, Architekturregeln, Build | Arbeitskopie, Build nur nach Freigabe | Build und Automation Tests (AP04.06). Höchstens 3 Versuche | Regressionstest aus dem Lehrer → L1 |
| 8 | Hochhaus in Blender | 3D-Asset, D3, Werkzeug Blender | Blender | coder, CC → coder für das Vorlagenskript, CC bei Fehlschlag | Blender-Hintergrundlauf, GPU frei? | Ausgabe nur im Projektordner | Topologie, Maßstab, Wiederimport (AP04.06) | Vorlagenverbesserung → L3 |
| 9 | Blender → Unreal mit Türen und Fenstern | Kette aus 3 Aufträgen, DAG | Blender → Unreal → Coding | je Teilauftrag eigene Wahl | DAG in AP02.06a, Schreibsperren | Testkopie des Projekts | Pivot, Kollision, Interaktion nach erneutem Laden | Importfehler → Fehlergedächtnis |
| 10 | ComfyUI-Workflow erzeugen | Graph erstellen, D3 | Medien | coder, CC → coder mit Node-Liste | Dry-Run (AP02.04), Node-Register | nur freigegebene Nodes | Graphprüfung vor Start (AP05.07) | Workflow-Vorlagen → L2 |
| 11 | Fehlerhaften Node korrigieren | Diagnose, D3 | Medien plus Debug-Skill | coder, CC | Fehlermeldung, Graph | – | Dry-Run grün, Seed-Vergleich | Fehlerfall → Benchmark ComfyUI |
| 12 | Video mit Alpha-Kanal | Generierung, Modalität Video | Medien | Medienmodell (Wan/LTX), kein Sprachmodell nötig außer zur Steuerung | exklusiver GPU-Platz | – | ffprobe: Alpha, Frames (AP05.07). Fehlender Alpha → Fehler, kein Erfolg | Formatwissen → Werkzeugprofil |
| 13 | Musik und Sounds | Audioerzeugung | Audio | Musik-API (lokal) | GPU-Platz, Status vorher | – | Dauer, Pegel, Format (AP04.06) | – |
| 14 | Automatischer Videoschnitt | Schnitt, D2 | Video | D0: FFmpeg-Werkzeug, Modell nur für Schnittplan (14b) | Artefakt-IDs | – | ffprobe | – |
| 15 | Webseite erstellen und prüfen | Code, D3 | Coding | coder, CC, CX | Repository, Vorschau | Push nur nach Freigabe | Build und Test (AP03-T06) | Komponentenwahl → L2 |
| 16 | Kontingent erschöpft | Providerfehler | – | gleichwertiger Kandidat, kein Aufstieg | Sperrbuch persistent | – | K02, Wartezeit sichtbar | Limits → Kontingentbuch |
| 17 | GPU-Auslastung beim Rendern | Ressourcenmangel | Resource Manager (deterministisch) | lokale große Modelle ausgeschlossen (H8) → kleines Modell oder Cloud | Reservierung AP02.06a | – | J06 Warten mit Grund | Lastprofil → Messwerte |
| 18 | Zwei Coding-Agenten gleichzeitig | parallele Aufträge | Coding ×2 | CC und CX | getrennte Arbeitsbereiche, Schreibsperren | – | getrennte Diffs (AP03-T01) | – |
| 19 | Bekannter Agentenfehler wiederholt sich | Lernfall | Learning | – | Fehlergedächtnis | – | Leistungsbuch: wiederholter Fehler → Diagnose, dann Herausforderer | Auslese AP03.06c |
| 20 | Unterbrochener Auftrag | Wiederaufnahme | – | – | Checkpoint, externe ID | – | Abgleich vor neuem Versuch (AP02-T11) | – |
| 21 | Persönliche Testdaten | Datenklasse persönlich | jede | Cloud ausgeschlossen (H2) → lokal | – | P01/P02 | Protokoll nur mit Trefferart | Falsch-positiv → Filterkorpus |
| 22 | Gefährlicher Seiteneffekt | R3+ | jede | unverändert | – | Einzelbestätigung, keine Vorabfreigabe, R5 gesperrt | Ablehnung → keine Wirkung | – |
| 23 | Neues ungeprüftes Modell | Register | – | Status `kandidat` → nie produktiv (H4) | – | – | M11 | Benchmarklauf → ggf. `geprueft` |
| 24 | Werkzeug fällt aus | Werkzeugfehler | jede | kein Modellwechsel | – | – | AP01-T02: Werkzeug als unverfügbar melden | Ursache „Werkzeug“, nicht Modell |
| 25 | Widersprüchliche Projektinformationen | Kontextkonflikt | Knowledge (deterministisch) | – | Originalquelle vor Zusammenfassung | – | WI02 bzw. C01 → beide Quellen nennen, Rückfrage | veraltete Quelle → bereinigen |

**Ergebnis der Simulationen:** Die Fälle 4, 5 und 6 sind nur sinnvoll lösbar, wenn die neue Datenregel scharf geschaltet ist. Bis dahin gehen sie lokal an 14b oder 32b. Fall 3 ist ohne AP03.09a nicht lösbar, Fälle 17 und 18 nicht ohne AP02.06a. Das bestätigt die Bau-Reihenfolge.

## 9. Widersprüche und technische Schulden

| Nr | Punkt | Ergebnis |
| --- | --- | --- |
| 1 | AP01-T04 verlangte einen lokalen Projektprompt | Behoben: neue Datenregel im Test, Fixbericht AP01 |
| 2 | Persönliche Daten aus Cloud-Aufrufen ausschließen | AP02.01b (Filter), harter Filter H2 |
| 3 | Werkzeuge unter „Automatisch“ | AP01.03d mit Prototyp für die Wege a/b/c. Bestätigung darf nie verloren gehen |
| 4 | Stichwort-Router und Kontextanalyse konkurrieren | Behoben: eine Instanz (AP03.09a), Fixbericht AP03 |
| 5 | Bestätigung ab R2 gegen Nachtbetrieb | Behoben: auftragsgebundene Vorabfreigabe (AP02.03b), Fixbericht AP02 |
| 6 | Open-Terminal-Agentenanbindung wiederverwenden | AP03.01: Modellwahl-Präfixe, Datei-Schritte und Freigaben im Chat laut Doku. Ob die Freigabe jede Wirkung abfragt, prüft der Prototyp |
| 7 | Doppelte Register, Reflexion, Skills, Wissen | Vertragsverzeichnis in AP01. Reflexion, Skills und Wissen werden erweitert, nicht neu gebaut |
| 8 | Zyklen AP01/AP02/AP03 | Abschnitt 5 |
| 9 | Minimaler Router vor dem lernfähigen | AP01.03a |
| 10 | Ungeprüftes Modell mit höherem Score | Harter Filter H4, Test AP01-T04/T09 |
| 11 | Selbstbewertung | AP03.06b, AP03.10: Prüfer ≠ geprüftes Modell |
| 12 | Implementierungen außerhalb von GitHub | Alles unter `KI_Daten` (Pipes, Launcher, Katalog, Freigaben), die Open-WebUI-Datenbank (Modelle, `toolIds`, Wissen), Docker-Container und Volume, `.wslconfig`, `~/.claude/skills`. Nachweise nur über lokale Protokolle und Berichte. Entscheidung O9 |

## 10. Kontingentsparende Arbeitsweise

**Regeln für Agentensitzungen:**
- Nur das aktive Unterarbeitspaket laden, dazu die Verträge, auf die es verweist.
- Bestandene Tests referenzieren statt sie zu wiederholen. Nur betroffene Regressionen laufen lassen.
- Technische Prüfungen per Skript, nicht per Modell.
- Je Unterarbeitspaket gibt es einen ausführenden Agenten und gezielt einen unabhängigen Prüfer.
- Keine parallelen Schreibzugriffe auf dieselbe Datei.
- Abschlussberichte kurz halten.

**Standardkontext für neue Agentensitzungen (höchstens etwa eine Seite):**
1. Projektstatus (eine Zeile je AP aus dem AP01-Abschlussbericht)
2. Aktive Aufgabe (ID des Unterarbeitspakets)
3. Der Block des Unterarbeitspakets aus dem Bauplan
4. Letzter Abschlussbericht des betroffenen Bausteins
5. Benötigte Verträge (Zeilen aus dem Vertragsverzeichnis)
6. Betroffene Dateien
7. Offene Entscheidungen aus Abschnitt 11

Weiteres wird nur bei Bedarf nachgeladen.

## 11. Offene Entscheidungen

| Nr | Frage | Empfehlung |
| --- | --- | --- |
| O1 | Gewichte, Q_min und Aufwandsformel (Abschnitt 4) | Als Startwerte übernehmen, nach der Baseline (AP03.10) anpassen |
| O2 | Tagesbudget für Claude Code und Codex (Abo-Limits nicht abfragbar) | Konservatives Budget, Reserve für D4, Limitmeldung als Sperre |
| O3 | Werkzeugweg unter „Automatisch“ (a/b/c) | Prototyp entscheidet |
| O4 | Welche Auftragstypen dürfen nachts vorab freigegeben werden | Zuerst nur Lesen, Berichte und Tests (R0–R1), R2 erst nach Erfahrung |
| O5 | Feintuning (L5) überhaupt | Erst evaluieren, wenn L0–L4 nachweislich nicht reichen |
| O6 | Eine gemeinsame `nexus.db` oder getrennte Dateien | Eine SQLite-Datei mit Tabellen je Eigentümer |
| O7 | Zusammenlegung der Rollen (Abschnitt 6) | Wie vorgeschlagen |
| O8 | Auftragsprofil als Filter vor dem Themen-Router oder in der Pipe | Filter, damit auch direkt gewählte Modelle das Profil bekommen. Reihenfolge im Prototyp prüfen |
| O9 | Implementierungscode (ohne Schlüssel) ins Repository spiegeln | Nutzer entscheidet. Das Repository ist öffentlich |

## 12. Verbleibende Risiken

- qwen3:14b als Klassifikator kann das Auftragsprofil zu ungenau erstellen (AP03-T09 misst das).
- Gratis-Anbieter ändern Modelle und Limits ohne Ankündigung. Das Register muss Ausfälle erkennen.
- Abo-Limits von Claude Code und Codex sind nur geschätzt.
- Ein Update von Open WebUI kann Pipes, Filter oder Werkzeuge brechen. Gegenmittel: Regression B9–B11 vor jedem Update.
- Der Filter für persönliche Daten erkennt nicht jede Form. Unklare Fälle bleiben deshalb lokal.
- Das Repository ist öffentlich. Pläne enthalten Pfade und Programmlisten (Nutzerentscheidung 06.12.).

## 13. Geänderte Dateien

- `AP01/Bauplan.md`: Bau-Reihenfolge, Vertragsverzeichnis, D0–D4, AP01-T04, AP01.03a–e, AP01.04a–b, AP01-T09
- `AP02/Bauplan.md`: AP02.01b, AP02.03b, AP02.05a, AP02.06a, AP02-T10/T11
- `AP03/Bauplan.md`: AP03.01b, AP03.03b, AP03.04b, AP03.06a–c, AP03.09a–b, AP03.10, AP03-T10 bis T12
- `AP04/Bauplan.md` (AP04.06, T07), `AP05/Bauplan.md` (AP05.07, T08), `AP06/Bauplan.md` (AP06.04/05, T12)
- Fixberichte AP01, AP02, AP03 und AP06 (Abschnitt „Planänderungen 06.12.2026“)
- Abschlussberichte AP01–AP06 (Planungsstand, keine Abnahme)
- diese Datei

## 14. Abschlussprüfung

| Frage | Ergebnis |
| --- | --- |
| Alle zwölf Projektziele weiter berücksichtigt? | Ja. Die Zieltabelle in AP01 ist unverändert gültig, Ziel 7 (Lernen) ist erweitert |
| Neue Anforderungen integriert? | Ja, Abschnitte 4–13 des Auftrags in AP01–AP06 und hier |
| Rollen von Modellen getrennt? | Ja (AP03.01b, Vertragsverzeichnis) |
| Modellwahl nachvollziehbar? | Ja (Abschnitt 4, Entscheidungsprotokoll AP01.03e) |
| Leistung gemessen statt angenommen? | Geplant (AP03.10). Heute gibt es keine Messwerte, deshalb Bootstrap |
| Lernen kontrolliert? | Ja (L0–L5, Freigabe, Rückweg) |
| Kontingente geschont? | Ja (geringster ausreichender Aufwand, Reserve, Bündelung der Lehreraufrufe, Standardkontext) |
| Sicherheitsgrenzen verbindlich? | Ja (harte Filter, Gateway, Vorabfreigabe nur bis R2) |
| Abhängigkeiten widerspruchsfrei? | Ja (Abschnitt 5) |
| Bestehende Komponenten berücksichtigt? | Ja (Wiederverwendungszeile in jedem Unterarbeitspaket) |
| Abnahmekriterien messbar? | Ja, die Startschwellen sind als offen markiert (O1) |
| Planfreigabe und technische Abnahme getrennt? | Ja. Abschlussberichte nennen nur Planungsstand |
| Unterarbeitspakete einzeln bearbeitbar? | Ja, jeder Block ist eigenständig, mit Standardkontext (Abschnitt 10) |

## 15. Empfehlung für den nächsten Bauschritt

1. B11 abschließen: Ein-Klick-Test mit dem Browser des Nutzers, danach der Abschlussbericht.
2. Danach **AP01.02 Rest** (HTTP-Bereitschaft, Doppelstart) und **AP02.01b** (Filter für persönliche Daten). Der Filter ist die Voraussetzung dafür, dass Projektaufgaben an stärkere Modelle gehen dürfen.
