# Abschlussbericht S4a + S4b – Text, Stimme, Klangvielfalt (12.12.2026)

Grundlage: `Baustein_S4_Produktionsqualitaet_Bauplan.md` (Befunde B1–B9, Entscheidungen E1–E8). Nachweisstufe: **Getestet** (S4-Test 46/46, Regression grün, Fenster im Browser geprüft). **Abnahme offen** (Nutzer). Keine echte Vertonung mit dem neuen Ablauf gelaufen – erster Live-Song steht aus (Serie pausiert).

## 1. Umgesetzt
**S4a Text und Stimme**
- `gesangstext()` (Pipe): entfernt Überschriften/Kopfzeilen, alles in runden Klammern, Sternchen; `(x2)/(x3)` → Zeile wiederholt; `[…]`-Marken bleiben (klein geschrieben); Regie wird in `komposition["regie"]` notiert. Angewendet nach dem Songtext-Prüfer, nach jeder Nachbesserung, vor der Vertonung (SQ01 bei leerem Gesang → keine Vertonung) und bei der Neu-Vertonung aus dem Fenster.
- `_stimme_angleichen()`: Feld `stimme` (maennlich Standard nach D5 / weiblich / mehrstimmig), widersprechende Tags entfernt, passende ergänzt, Stil ≤ 400 Zeichen ohne angeschnittene Tags (SQ04 bei fehlender Angabe). Ausdrücklicher Stimmwunsch des Nutzers im Fenster bestimmt die Stimmart.
- **Songtext-Prüfer** `aporia-textlektor` (qwen3:32b, Denken aus, Temperatur 0.6) in Open WebUI eingerichtet; Pipe-Schritt `2b/5` direkt nach dem Songwriter (`_lektorieren()`), Antwortprüfung `_lektor_text()` (SQ03: kein Text / < 60 % Länge / Abschnitte fehlen → Original), Ausfall SQ02 → Original, Kette läuft weiter. Valve `TEXTLEKTOR` (leer = aus), Katalogrolle `team.textlektor`.
- Prompts: Songwriter Regel 3 (keine Regie, eine Stimmperspektive) + neue Regel 6 Poesie; Komponist Regel 7 (Rezept bestimmt Klang, alle Richtungen) + Pflichtfeld `stimme`.
- Banner `dismissible: false` (vorher einmal weggeklickt = für immer weg).

**S4b Klangvielfalt**
- Wissensbank: `Koponist_agent_wissenBank\Rezepte\<NN Kategorie>\<Stimmung> – KR-xxx NAME.md` – **164 Rezepte in 18 Kategorien**: 62 Nutzer-Rezepte wörtlich übernommen (Quelle vermerkt), **102 neue** (KR-063 … KR-164, Feld `ACE-Tags`, Quelle „von Claude ergänzt“). Die drei Sammeldateien sind **bitgleich** (sha256 vorher/nachher). Bauskript `Agenten\s4_rezepte_bauen.py` + Daten `s4_rezepte_daten.py` (idempotent, überschreibt nichts).
- `komponist_wissen.py`: Einzeldateien, Kategorie/Stimmung/ACE-Tags/Tempo je Rezept, Duplikate einmal (Einzeldatei gewinnt, KW05), `kategorien()`, `serien_vorschlag()` (am wenigsten genutzte Kategorie, darin passendstes ungenutztes Rezept), Prompt-Block nach Kategorien (≤ 9000 Zeichen), gelernte Rezepte speichern ihre ACE-Tags.
- Pipe `_genre_anwenden()`: Rezept bestimmt Stil (ACE-Tags vorn) und Tempo; in der Serie Rezept-Rotation, schon genutztes Rezept wird ersetzt; Rezept als Vorgabe aus dem Fenster hat Vorrang. Die 15 Genres bleiben nur für LMMS-Rollen (`_genre_anwenden_basis`, Verhalten ohne Rezept unverändert).
- Fenster: Musikstil als **aufklappbare Kategorien** mit Suche, Anzeige nur deutsch (Stimmung, Instrumente, Tempo); Vorgabe `rezept`. Eigene Stilwünsche **auf Deutsch** (`stil_englisch()`: Wörterbuch ~90 Musikbegriffe, Rest lokal qwen3:14b, Ausfall → Eingabe bleibt). Song-ändern-Dialog: Klangwünsche auf Deutsch ergänzen den bisherigen Klang statt ihn zu ersetzen.

## 2. Dateien und Sicherungen
| Datei | Sicherung |
|---|---|
| Agenten\aporia_team_pipe.py | .vorS4.bak |
| Agenten\songserie.py | .vorS4.bak |
| Agenten\songserie_steuerung.py | .vorS4.bak |
| Agenten\songserie_hud.html | .vorS4.bak |
| Assistenten\aporia-songwriter.md, aporia-komponist.md, assistenten_einrichten.py (Filter-Argument, neuer Agent) | .vorS4.bak |
| Musik_Pipeline\04_Skripte\komponist_wissen.py | .vorS4.bak |
| NEXUS\tests\songserie_s1b_test.py, komponist_wissen_test.py, agentennetz_test.py (gewollte Änderungen) | .vorS4.bak |
| neu: Assistenten\aporia-textlektor.md, Agenten\s4_rezepte_*.py, NEXUS\tests\songserie_s4_test.py, Wissensbank\Rezepte\ (164 Dateien), Baustein_T1_Agententraining_Plan.md | – |

## 3. Tests
- `songserie_s4_test.py` **46/46**: T1–T3 Gesangstext (echter Floranoiden-Text: keine Klammern/Sternchen, alle 12 Marken, x3 ausgeschrieben), T4–T6d Stimmart, T7–T9 Songtext-Prüfer (Ersetzen, SQ02, SQ03 ×3), T10–T14b Rezepte (164, 18 Kategorien, wörtliche Übernahme, Klang aus Rezept: Bossa Nova ohne Metal, 10 Seriensongs = 10 Rezepte in ≥ 8 Stimmungen, Wissensbank fehlt → alter Weg), E7 deutsch (Wörterbuch, Modell aus, SF02 bei falscher Rezept-ID), E5 Rezepte-API, T16 Banner, P1–P3 Prompts, T15 Wissensbank bitgleich.
- Regression: songserie_test 48/48 · songserie_s1b_test 80/80 · agentennetz_test 47/47 · komponist_wissen_test 16/16 · genre_bibliothek_test 19/19 (Umgebung `03_Umgebungen\werkzeuge`, braucht mido) · ap0205_team_test 6/6 · chatfolge_test 32/32 · nachtbetrieb_test 14/14.
- Gewollte Testanpassungen: s1b T3a (Original-Stilwunsch `stil_nutzer` wird mitgegeben), SA6/SA8 (Klangwunsch vor altem Klang), W5 (Grenze 9000), agentennetz S01/S09/S10/S23 (Songtext-Prüfer dort aus, eigener Test T7–T9), P6 (Wort GENRE-BIBLIOTHEK im Komponisten-Prompt wieder genannt).
- Fenster live: 18 Kategorien klappen auf, Suche „Trommeln“ filtert, Anzeige deutsch.

## 4. Fehler während der Arbeit
- Fehlercode KW04 war schon belegt (lernen: Schreibfehler) → Duplikat-Code KW05.
- Rezept-Reihenfolge folgte der Sammeldatei (Hip-Hop zuerst) → Sortierung nach Kategorie-Ordner.
- Suchfeld weiß (Browser-Standard) → Stil wie Textfelder.

## 5. Ehrliche Einschränkungen
- Der neue Ablauf hat **noch keinen echten Song** erzeugt; Wirkung von Lektor/Rezepten auf den Klang muss der Nutzer hören. Lektor kostet je Song ca. 1–3 min (32b).
- Pipe in Open WebUI (Chat-Weg) ist **nicht neu installiert** (`pipe_installieren.py` nicht ausgeführt); die Serie lädt die Datei direkt und nutzt den neuen Stand.
- Die 102 neuen Rezepte sind Vorschläge von Claude, nicht vom Nutzer geprüft.
- Noch offen aus den Nutzerwünschen: S4c Text-Editor/Halt, S4d Stems + eigene Stimme + LMMS pro Stem/Abschnitt, S4e eigene Sounds, S4f Open-WebUI-Hinweis (Banner jetzt fest), S4g APORIA-Design mit echtem Equalizer und Prozentanzeige, T1 Training.

## 6. Nächster Baustein (Empfehlung)
**S4c Text-Editor & Halt + Bewertung immer erreichbar** (Grundlage für T1a), danach S4d Stems/eigene Stimme. Entscheidung beim Nutzer.
