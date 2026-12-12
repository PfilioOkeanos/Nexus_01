# Bauplan S4 – Produktionsqualität: Text, Stimme, Klangvielfalt, Stems, eigene Sounds

Stand 12.12.2026, Grundlage: Abschlussbericht S1b (inkl. Nachträge N1–N6), Bauplan S3 (Hybridproduktion, Entscheidungen D1–D5, Songordner 6b).

## 1. Nutzerbefunde (12.12.2026, nach 9 Songs der Serie)

| Nr. | Befund des Nutzers | Geprüfte Ursache (Fundstelle) |
|---|---|---|
| B1 | Songwriter übernimmt Regieanweisungen in den Gesang („Frauenstimme“, Sounds, Kommentare) | `Assistenten\aporia-songwriter.md` Regel 3 erlaubt „kurze Regieangabe in Klammern“. Echte Texte (z. B. Floranoiden) enthalten `*(leise Streicher)*`, `*(x3)*`, `**…**`, `(Shout)`. Der Text geht unverändert als `lyrics` an ACE-Step (`aporia_team_pipe.py` 694/714) → ACE singt sie. |
| B2 | Stimme im Lied passt nicht (Text männlich, Stil „female“) | Die Genre-Tags der Bibliothek werden fest vor den Stil gesetzt (`genre_bibliothek.stil_text`); `symphonic_metal` enthält z. B. „soaring female vocals“. Es gibt kein Feld für die Stimmart. |
| B3 | Nicht mit eigener Stimme produziert | S3c (Applio für den ganzen Song) ist geplant, nicht in die Serie eingebunden. |
| B4 | Nur ein Lied, keine Stems | Serie erzeugt nur die WAV; `/trennen` (Demucs) existiert in der Musik-API, wird nicht aufgerufen. |
| B5 | Rhythmus klingt fast immer nach Schlagen/Metal | `genre_rezepte.json` hat 15 Genres, alle hart (Metal, Industrial, Rawstyle, Phonk, Dubstep). Klangrezepte des Nutzers sind nur Hinweis; die ACE-Tags kommen immer aus den 15 Genres. Register der 9 Songs: ausschließlich Metal/Industrial-Kombinationen. |
| B6 | Texte einfach, nicht poetisch | Songwriter auf qwen3:14b; der vorhandene Prüfer (`aporia-pruefer-gruendlich`, 32b) prüft nur Fakten, Vermeide-Liste, Abschnitte – keine Textqualität. |
| B7 | Liedtext im Editor anzeigen und Wort für Wort ändern, vor/während/nach der Produktion | Steuerfenster hat „Song ändern“ nur für fertige Songs; kein Halt nach dem Text. |
| B8 | Eigene Sounds (Musik_master, 27 GB) einbauen, Snippets ins Fenster ziehen, über LMMS per Prompt einstellen | `/suche` (CLAP-Index) und LMMS (`studio.py`) existieren; kein Einbau in einen Song. |
| B9 | Kein Hinweis in Open WebUI | Banner ist gespeichert, aber `dismissible: true`: einmal weggeklickt, merkt der Browser die feste ID `songserie` für immer (`dismissedBannerIds`, Navbar). Außerdem nur im neuen, leeren Chat sichtbar. |

## 2. Nutzerentscheidungen (Dialog 12.12.2026)

| Nr. | Entscheidung |
|---|---|
| E1 | Serie **pausieren** bis zu den Verbesserungen (ausgeführt: Pause nach Lithoiden angefordert). |
| E2 | Liedtext wird **vor der Ausgabe von einem geeigneten Songtext-Prüfer gegengeprüft**, mit einem **stärkeren Modell** (Nutzer wörtlich: „ein songwriter prüfer und ein stärkeres modell zu verwenden wäre vllt auch sinnvoll dafür“). |
| E3 | Klangrezepte: **alle gängigen Richtungen** in `Koponist_agent_wissenBank` einbauen, **jedes Rezept als eigene Markdown-Datei**, Dateiname zuerst die **Stimmung**, dann das Rezept, **gleiche Struktur** wie die vorhandenen Rezepte. Neue Rezepte müssen sofort produzierbar sein, der Editor soll mit allen arbeiten. (Damit hebt der Nutzer für diesen Auftrag den Schreibschutz des Ordners für Claude auf; Agenten schreiben weiter nur nach `_gelernt\`.) |
| E5 | (Nachtrag, Nutzer wörtlich) „musik style sollten als klapp fenster mit kategorien eingeordnet sein und nicht frei im layout umherliegen“ · „im editor sollte es auch ein fenster geben der den songtext anzeigt“ · „wichtig ist auch immer eine bewertungs möglichkeit damit ich gezielt trainieren kann die agenten pipe“ → S4b(4): Stilwahl als aufklappbare Kategorien (Stimmungen) mit Rezepten darin; S4c: Songtext-Fenster dauerhaft sichtbar (laufender/gewählter Song), Bewerten-Knopf an jedem Song und am laufenden Song immer erreichbar. Bewertungen bleiben Nutzereingaben (Lernen). |
| E6 | (Nachtrag, Nutzer wörtlich) „weitere möglichkeiten … per prompt noch mehr über lmms einstellen … besonders in richtung einzelne stems bearbeiten oder stimmen nochmal zu überarbeiten gezielt pro lied abschnitt“ → S4d/S4e: LMMS-Prompt-Befehle je Stem (Gesang, Drums, Bass, Rest) und je Abschnitt (aus dem Abschnittsplan): Lautstärke, Effekte (Hall, Delay, Verzerrung, Filter), Stummschalten, Ersetzen durch LMMS-Schicht, Stimme je Abschnitt neu (Applio-Verschiebung, Dopplung, Harmonie) – Projekt `06_LMMS\<Titel>.mmp` bleibt von Hand weiterbearbeitbar. |
| E7 | (Nachtrag) „wichtig ist mir das deutsch erkannt wird bisher stehen bei styl tags noch in klammern englisch“ → S4b(4): Fenster zeigt Stile/Rezepte nur deutsch; eigene Stilwünsche auf Deutsch werden vor dem Generator übersetzt (Wörterbuch Musikbegriffe, Rest lokal per qwen3:14b, Ausfall → Wörterbuch). |
| E8 | (Nachtrag, Nutzer wörtlich) „song editor design in mein eigenes design von aporia … equalizer … ausschläge wie sie im lied vorkommen … die amplitude dazu einen prozent anzeigen wie weit der einzelne song ist … ein paar hintergrund animation ganz günstig … von der website aporia“ → neuer Baustein **S4g Oberfläche**: Farben/Schrift/Formen aus der APORIA-Website, Equalizer aus dem echten Audiosignal (Web Audio AnalyserNode, Frequenzbänder + Amplitude), Fortschritt je Song in Prozent (Produktionsschritt und Abspielposition), Hintergrundanimationen der Website sparsam (eine Canvas-Ebene, pausiert bei verstecktem Fenster und bei „Animationen aus“). |
| E4 | Text-Halt vor der Vertonung als **Einstellung in Open WebUI und im Steuerfenster**: warten / nicht warten. Frühere Vorgabe D5 gilt: nachts keine Eingaben nötig. |

## 3. Bausteine und Reihenfolge

| Baustein | Inhalt | Dateien |
|---|---|---|
| **S4a Text und Stimme** | (1) `gesangstext()`: entfernt alles in runden Klammern, `*`/`**`, Überschriften, „Spezies:“-Zeilen; `(x2)/(x3)` wird zu wiederholten Zeilen; Abschnittsmarken `[…]` bleiben; entfernte Regie wird in `komposition["regie"]` notiert. Angewendet vor jeder Vertonung (Pipe und Neu-Vertonung). (2) Songwriter-Regel 3: Regie nur als Marke in eckigen Klammern, nie im Gesangstext. (3) Stimmart `stimme` (maennlich/weiblich/mehrstimmig) im Komponisten-JSON, Standard männlich (D5); widersprechende Tags werden entfernt, passende ergänzt. (4) **Songtext-Prüfer** `aporia-textlektor` (qwen3:32b, Denken aus) direkt nach dem Songwriter: prüft Bildsprache, Metaphern, Reim, Rhythmus/Silben, Floskeln, Refrain-Haken, Regie im Text, Stimmart; überarbeitet schwache Zeilen ohne neue Fakten; danach prüft der Fakten-Prüfer wie bisher. (5) Banner nicht wegklickbar. | `aporia_team_pipe.py`, `songserie.py`, `songserie_steuerung.py`, `Assistenten\aporia-songwriter.md`, `aporia-komponist.md`, neu `aporia-textlektor.md`, `assistenten_einrichten.py` |
| **S4b Klangvielfalt** | (1) Alle Rezepte einzeln: `Koponist_agent_wissenBank\Rezepte\<Stimmung> – KR-xxx <NAME>.md` – die 62 vorhandenen (Text unverändert übernommen) plus neue für alle gängigen Richtungen, je mit zusätzlichem Feld `**ACE-Tags:**` (englisch, für den Generator). Die drei Sammeldateien bleiben unangetastet; doppelte IDs zählen einmal (Einzeldatei gewinnt). (2) Rezept bestimmt den Klang: ACE-Tags aus dem Rezept (Feld ACE-Tags, sonst Genre-Mix) statt aus den 15 Genres; Tempo aus dem Rezept. Die 15 Genres bleiben nur für LMMS-Rollen. (3) Serie: kein Rezept vom Komponisten → am wenigsten genutzte Stimmung, darin das passendste Rezept; nie dasselbe Rezept zweimal. (4) Steuerfenster: Rezeptwahl (Suche nach Stimmung/Genre) statt nur 15 Genre-Chips. | `komponist_wissen.py`, `aporia_team_pipe.py`, `songserie_steuerung.py`, `songserie_hud.html`, Wissensbank |
| S4c Text-Editor & Halt | Liedtext im Fenster als editierbares Textfeld für den laufenden Song (nach Songwriter+Prüfung), offene und fertige Songs; Einstellung „vor Vertonung auf meine Freigabe warten“ (Fenster + Open-WebUI-Befehl), im Nachtbetrieb kein Warten bzw. Zeitlimit. | `songserie.py`, Steuerung, HUD, Werkzeug `nexus_steuerung` |
| S4d Stems & eigene Stimme | Nach der Vertonung Demucs → `04_Stems\` im Songordner; Gesangsstem durch Applio (eigene Stimme, D5: männlich → eigene Stimme), neu mischen. Entspricht S3c + Teil von S3d. | `songserie.py`, `applio_song.py`/`studio.py` |
| S4e Eigene Sounds | Ablagezone im Fenster (Datei hineinziehen oder Treffer aus `/suche` in Musik_master), Zeitpunkt/Abschnitt und Lautstärke; Einmischen nach der Vertonung (`audio_mix.py`, ehemals S1b-3); LMMS-Schicht per Prompt (vorhandenes `_lmms_bauen`). | Steuerung, HUD, `audio_mix.py` (neu), `studio.py` |
| S4f Hinweis Open WebUI | Banner fest, zusätzlich Statuszeile beim Chat-Befehl „Serienstand“ mit Hinweis aufs Steuerfenster. | Steuerung |

Dieser Durchgang: **S4a und S4b** (sie beheben B1, B2, B5, B6, B9 und sind Voraussetzung für sinnvolle Tests der übrigen). S4c–S4f folgen je mit eigenem Test und Bericht.

## 4. Plan-Prüfung

- **Architektur:** keine neue Laufzeitkomponente; Pipe bleibt eine Datei (Open WebUI installiert sie einzeln) → `gesangstext()` lebt in der Pipe, `songserie.py` nutzt sie über den vorhandenen Pipe-Lader.
- **Datenhoheit:** Rezepttexte der Nutzerdateien werden wörtlich übernommen, nicht umgeschrieben; Originale bleiben. Neue Rezepte sind als von Claude erstellt gekennzeichnet (Zeile „Quelle“).
- **Leistung:** Text-Prüfer 32b kostet je Song ca. 1–3 min. Ollama lädt 32b (20 GB) und entlädt vor ACE-Step (vorhanden).
- **Fehlerfälle:** Textprüfer aus → Text des Songwriters bleibt, Vermerk „ungeprüft (Lektor ausgefallen)“; ungültige Lektor-Antwort (kein Liedtext, Abschnitte fehlen, deutlich kürzer) → Original bleibt (Code SQ03). Rezept unbekannt → bisheriger Genre-Weg.
- **Sicherheit:** Wissensbank: nur neue Dateien in `Rezepte\`; nichts gelöscht/überschrieben. Keine Schlüssel in Dateien.

## 5. Fehlercodes

SQ01 Gesangstext leer nach Säubern · SQ02 Text-Prüfer ausgefallen · SQ03 Antwort des Text-Prüfers unbrauchbar (Original bleibt) · SQ04 Stimmart unbekannt → männlich · KW03 Rezeptdatei ohne Pflichtfelder · KW05 doppelte Rezept-ID (Einzeldatei gewinnt, notiert).

## 6. Tests (S4a/S4b)

| Nr. | Fall | Erwartung |
|---|---|---|
| T1 | echter Floranoiden-Text | keine `(`, `*`, `**` mehr; alle `[…]`-Marken erhalten; `(x3)`-Zeile 3× |
| T2 | nur Regie / leer | SQ01, keine Vertonung mit leerem Text |
| T3 | Abschnittsmarke mit Regie `[chorus] *(laut)*` | Marke bleibt, Regie weg, in `regie` notiert |
| T4 | Stil mit „soaring female vocals“, stimme maennlich | „female“ entfernt, „male vocals“ vorhanden |
| T5 | stimme weiblich | „male vocals“ entfernt, „female vocals“ da; „female“ wird nicht als „male“ verwechselt |
| T6 | stimme unbekannt/fehlt | männlich (SQ04 notiert) |
| T7 | Lektor liefert besseren Text | Text ersetzt, Bericht im Verlauf, Buchzeile „Songtext-Prüfung“ |
| T8 | Lektor ohne Liedtext / Abschnitte fehlen / < 60 % Länge | Original bleibt, SQ03 |
| T9 | Lektor fällt aus | Original bleibt, SQ02, Kette läuft weiter |
| T10 | Rezeptdateien | ≥ 62 + neue, jede mit Genre-Mix, Wirkung, Tempo, ACE-Tags (neue); IDs eindeutig |
| T11 | Duplikat KR-001 in Sammel- und Einzeldatei | einmal gezählt, Einzeldatei gewinnt |
| T12 | Komposition mit Rezept KR-0xx (Jazz) | Stil beginnt mit Rezept-Tags, keine Metal-Tags aus der Genre-Bibliothek; Tempo im Rezeptbereich |
| T13 | Serie ohne Rezept, 10 Songs simuliert | 10 verschiedene Rezepte, ≥ 5 verschiedene Stimmungen |
| T14 | Wissensbank fehlt | bisheriger Genre-Weg, KW01 notiert |
| T15 | Sicherheit | Originaldateien der Wissensbank unverändert (Prüfsumme vorher/nachher) |
| T16 | Banner | `dismissible: false` |
| R | Regression | songserie_test 48/48, songserie_s1b_test 80/80, Pipe-Tests |
