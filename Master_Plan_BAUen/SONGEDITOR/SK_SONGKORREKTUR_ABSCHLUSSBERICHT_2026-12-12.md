# SK – Chat-Songaufträge zuverlässig machen · Abschlussbericht (12.12.2026)

**Nachweisstufe:** Implementiert · Getestet (Stub-Modelle, echtes Pyrokariden-Dossier nur gelesen) · Eingespielt.
**Nicht abgenommen.** Die Live-Probe mit echten Modellen und Vertonung im Chat macht der Nutzer.
Bauplan: `SK_SONGKORREKTUR_BAUPLAN_2026-12-12.md`, nach der 16-Schritte-Redline und dem Baustein-Zyklus.

## 1. Anlass (Vorfall 12.12., Pyrokariden-HipHop)
| Befund | Ursache | Baustein |
|---|---|---|
| B1 MÄNGEL wegen „Feuer/Asche“ | festes Beispiel im Prüferauftrag, Regel (2) | SK1 |
| B2 allgemeiner Text, „Technologien.md leer“ | Rechercheur las ~13.500 von ~830.000 Zeichen | SK2 |
| B3 Stilwünsche als „nicht belegt“ | Prüferregel (1) „… auch wenn sie im Songauftrag steht“; KR-033 nicht erkannt | SK1/SK2b |
| B4/B5 „korrigiere den liedtext“ → kein Dossier | Folge-Regex ohne „liedtext/korrigier“; kein Korrekturweg | SK0/SK3 |
| B6 kein Status im Chat | HTTP-Weiterleitung verliert den Emitter der Team-Pipe | SK5 |
| B7/B8 kein Ordner, keine Stems, nicht im Steuerfenster | Chat-Songs flach in `Musik_Loops`, kein Musikauftrag | SK4 |

## 2. Bausteine

### SK0 Kontextsensitivität (AP18)
- `NEXUS/bedeutungen.json`: 9 Felder neu, zusammen 68.
  - Bereiche: rolle/team, song, songtext, korrektur, stil (hiphop, bedrohlich, großstädtisch, monumental, aggressiv).
- `NEXUS/bedeutungen.py`: neu `aehnlich()`. Das ist ein Bedeutungs-Rückfall über das lokale Embedding `bge-m3` (Ollama, keine Cloud).
  - Schwellen: sicher ≥ 0,70, Rückfrage 0,62–0,70.
  - Codes: SK02 Embedding weg, SK03 nichts zu vergleichen bzw. mehrdeutig.
- **Erkennung (Automatisch):**
  - `song_folgeauftrag` prüft den Text, nachdem er über die Bereiche korrektur, songtext und song erweitert wurde.
  - Neu ist die Art `korrektur`. „trotzdem vertonen“ wird erkannt.
  - Im Grenzbereich kommt eine Rückfrage (SK03) statt einer geratenen Antwort.
  - Gegenproben: Fragen („was war am text falsch?“) und „neuer Song“ bleiben beim normalen Weg.
- **Nicht umgesetzt:** Die übrigen Erkennungen (MA3/UE1-Befehle, MA4-Klangbefehle, `MUSIK_AUFTRAG_RE`) prüfen noch nicht den erweiterten Text. Team-Ansprache ging schon vorher über `regel_wahl` + rolle. Lernkandidaten aus bestätigten Rückfragen fehlen ebenfalls → offen, siehe §6.

### SK1 Prüfer kalibriert (AP23)
- Das Feuer-/Asche-Beispiel ist entfernt. Vermeide-Regeln gelten nur, wenn der Auftrag eine Vermeide-Liste enthält („Erfinde keine Vermeide-Regeln“).
- Regel (1) neu: Fakten brauchen `[ID]`-Belege. Stil, Stimmung und Genre sind Richtung und **nie ein Mangel**.
- Der Block „KLANGWÜNSCHE DES NUTZERS (… KEINE Tatsachen …)“ geht an Rechercheur, Songwriter, Prüfer und Komponisten.
- PA01: Der Code prüft „Datei leer/fehlt“-Aussagen gegen den Index (siehe SK2).

### SK2b Klangwünsche mit ID und Beleg
- `_klangwuensche()` gleicht die Auftragswörter (bedeutungserweitert) gegen die Stimmungswörter aller 164 Rezepte ab.
  - Ein Rezept gilt nur bei Treffern (mindestens 2, höchstens eines fehlt); Rückfall ist das Embedding.
  - Vorfall: **KR-033 NEW YORK DRILL CINEMA – „Stimmungswörter: aggressiv, bedrohlich, grossstädtisch, monumental“**.
- Das Rezept wird feste Vorgabe wie in MA4, nur wenn der Nutzer keins gesetzt hat. Die MA4-Prüfung (KV03) kontrolliert es.
- Im Chat erscheint die Zeile „🎚️ Klangwunsch erkannt: KR-033 … – fest gesetzt“.

### SK2 Abschnitts-IDs, Leseschleife, Lesebeleg (AP21/AP23)
- **Neu: `NEXUS/dossier_beleg.py`.**
  - Index je Spezies: Abschnitte an den Überschriften, höchstens 4.000 Zeichen.
  - ID `PYR-TEC-012`; dazu gespeichert: Pfad, Bereich, SHA-256.
  - Je Datei-SHA zwischengespeichert. Ändert sich eine Datei, wird sie neu geteilt (SK20).
- **Pyrokariden:** 2.145 Abschnitte, 829.787 Zeichen, 67 Durchgänge à ≤ 13.000 Zeichen.
- **Leseschleife (`_dossier_lesen`):**
  - Je Durchgang antwortet der Rechercheur mit `ID | Tatsache | wörtliches Zitat`.
  - Der Code prüft jedes Zitat (normalisiert) im Abschnitt dieser ID. Nicht bestätigte Zitate werden verworfen (PA02).
  - Kerndateien kommen zuerst, das Fragenprotokoll zuletzt.
- **Belegspeicher:** Bestätigte Fakten liegen je Abschnitts-SHA unter `ArbeitsGedächnis\Dossierbelege`. Der nächste Song liest nur Ungelesenes weiter.
  - Valve `DOSSIER_DURCHGAENGE` = 6 je Song, also rund 78.000 Zeichen.
  - **Rechnung:** Für das ganze Pyrokariden-Dossier braucht es etwa 12 Songs bzw. Läufe. Bei Geschwindigkeit und Vollständigkeit ehrlich abgewogen (siehe Einschränkungen).
- **Abdeckungsbericht** im Chat (aufklappbar) und im Auftragsbuch: gelesene IDs von allen IDs, Zeichen, Fakten mit Lesebeleg, verworfene Fakten, SK22 mit den ungelesenen IDs, PA01.
- Songwriter und Prüfer sehen **dieselbe** Faktenliste mit IDs.
  - Der Songwriter belegt Zeilen unter „### Belege“.
  - Der Code meldet jede zitierte ID ohne Lesebeleg als MÄNGEL („Code-Prüfung: Vermeide-Liste/Lesebelege“).
- **Rückfall:** Liefert die Schleife keinen bestätigten Fakt (Modell hält das Format nicht ein, Index fehlt), läuft die bisherige Suche weiter.

### SK3 Korrektur-Folgeauftrag (AP16/AP17, AP20)
- **Neuer Weg `song_korrigieren`:**
  - Er nimmt den ursprünglichen Auftrag. Bevorzugt kommt er aus dem Musikauftrag; sonst die Nutzernachricht vor der Song-Antwort, wobei Folgenachrichten übersprungen werden.
  - Dazu kommen Liedtext und Mängel aus „## Prüfbericht Liedtext“.
  - Die Spezies wird wie beim ersten Lauf bestimmt, deshalb kommt **kein „kein Dossier gefunden“** mehr.
- Der Songwriter bessert nach. Mängel, die nur Klangwünsche oder erfundene Vermeide-Regeln betreffen, gelten als ungültig.
- Danach laufen Prüfer und Komponist wie gewohnt. Vertont wird bei BESTANDEN oder bei „trotzdem“.
- **Codes:** SK30 kein Song im Chat · SK31 Originalauftrag fehlt · SK32 weiter Mängel (Hinweis „korrigiere …“ / „trotzdem vertonen“).

### SK4 Musikauftrag, Songordner, Stems (AP27)
- **Musikauftrag:** Jeder Chat-Song ist ein eigener Musikauftrag `Chat <Datum Zeit> <Auftragsanfang>` (`musikauftraege.chat_auftrag`).
  - Er wird **nie von selbst aktiv**, die Serienablage bleibt unberührt.
  - Eine Korrektur oder Vertonung nutzt denselben Auftrag; die Antwort nennt `**Musikauftrag:** `…``.
- **Songordner:** Die Ablage geht über `songserie.ablegen` (wie die Serie) unter `<Auftrag>\Songs\<Spezies> – <Titel>`, mit liedtext.md, musikprompt_de.md, komposition.json, Prüfbericht, dossier.md, agentenkette.md und WAV.
- **Stems:** Nach jeder Vertonung (auch nach „vertone den Song“) trennt die Musik-API automatisch (`/trennen`, htdemucs_ft) nach `04_Stems`.
  - Vor ACE-Step werden die Ollama-Modelle entladen, jetzt auch im Chat.
  - SK41: Trennung fehlgeschlagen → der Song bleibt, mit Hinweis. SK40: kein Ordner.

### SK5 Laufstatus (AP16 Manager-Rückmeldung, UE1)
- `_status` schreibt zusätzlich `KI_Daten\Logs\laufstatus\<schlüssel>.json` (atomar, mit Verlauf).
- „Automatisch“ gibt den Schlüssel mit, liest die Datei alle 2 s und zeigt jede Stufe als Chat-Status bis „Fertig“, zum Beispiel „1/5 … Durchgang 2/6 (120/2145 Abschnitte gelesen)“ oder „Stems werden getrennt …“.
- Im Steuerfenster zeigt der Reiter „Aufträge“ Chat-Aufträge mit Zustand und Schritt; er aktualisiert sich im Takt, solange er offen ist. Die Auftragsübersicht (UE1) zeigt den Schritt ebenfalls.
- **Codes:** SK50 Statusdatei nicht schreibbar (der Lauf geht weiter) · SK51 „hängt?“ nach mehr als 10 min ohne neuen Schritt.

### SK6 Vorfall ins Lernen (AP08/AP22, Teilnachweis)
- `NEXUS/sk6_vorfall.py`: 6 Fehlerbuch-Einträge (IDs 24–29, Schlüssel `sk6-*`), Ursachen nach AP03.06a.
  - Keiner wird gegen ein Modell gewertet (Systemtext, Kontext, Klassifizierung, Programm).
- **Lernkandidat L1 Nr. 12** (Status vorgeschlagen). **Er wird erst nach deiner Freigabe übernommen.**
- Regressionstest aus genau diesem Chat: Teil V im SK-Test.

## 3. Geänderte Dateien und Sicherungen
| Datei | Änderung | Sicherung |
|---|---|---|
| `KI_Daten/Agenten/aporia_team_pipe.py` | SK1–SK5 | `.vorSK.bak` |
| `KI_Daten/Agenten/auto_modell_pipe.py` | SK0/SK3 Erkennung, SK5 Status | `.vorSK.bak` |
| `KI_Daten/Agenten/musikauftraege.py` | Chat-Aufträge, Laufstatus, nie selbst aktiv | `.vorSK.bak` |
| `KI_Daten/Agenten/songserie_hud.html` | Chat-Schritt, Live-Takt im Reiter Aufträge | `.vorSK.bak` |
| `KI_Daten/NEXUS/auftragsuebersicht.py` | Schritt + „aus dem Chat“ | `.vorSK.bak` |
| `KI_Daten/NEXUS/bedeutungen.json` / `.py` | SK0 | `.vorSK.bak` |
| `KI_Daten/NEXUS/dossier_beleg.py` | **neu** | – |
| `KI_Daten/NEXUS/sk6_vorfall.py` | **neu** | – |
| `KI_Daten/NEXUS/tests/sk_songkorrektur_test.py` | **neu** | – |

Eine Sicherung ohne Änderung besteht für `songserie.py`, `songserie_steuerung.py`, `diagnose.py` und `arbeitsgedaechtnis.py`; diese Dateien wurden nicht geändert.

## 4. Tests
**Neuer Test** `NEXUS/tests/sk_songkorrektur_test.py`: **89/89**

| Teil | Prüft | Fälle |
|---|---|---|
| B | Bedeutungen und Embedding-Ausfall | |
| P | Prüferauftrag, KR-033, Gegenproben, Rezeptwissen weg | |
| D | Index, SK20, Durchgänge, PA02/PA01, Belegspeicher, SK22, echtes Pyrokariden-Dossier | |
| L | ehrlicher bzw. lügender Rechercheur, 0 Durchgänge | |
| K | Erkennung | 8 Synonyme, 4 Gegenproben, Rückfrage, Embedding weg |
| K | Chat-Auswertung, SK30 | |
| M/S | Musikauftrag, Laufstatus, SK50/SK51, Status im Chat | |
| G | Chat-Kennung nur aus „Automatisch“ | |
| **V** | **Vorfall als Regression** über die ganze Kette, echtes Dossier, Stub-Modelle | |
| F | Fehlerbuch | |

Teil V im Einzelnen:
- Leseschleife.
- IDs bei Songwriter und Prüfer.
- KR-033.
- BESTANDEN.
- Musikauftrag mit Ordner und 04_Stems.
- Status bis „Fertig“.
- Korrektur ohne „kein Dossier“, im selben Auftrag, mit Belegspeicher.

**Regression (nach dem letzten Stand):**

| Test | Ergebnis |
|---|---|
| ma4 | 43/43 |
| ue1 | 38/38 |
| ma1 | 19/19 |
| ma2 | 20/20 |
| ma3 | 65/65 |
| agentennetz | 47/47 |
| ap0103a / b / c | 26 / 21 / 26 |
| ap0104a / b | 23 / 11 |
| ap0201b | 22 |
| ap0309a / b | 11 / 4 |
| b1 | 79/79 |
| chatfolge | 32/32 |
| songserie_fenster | 8 |
| universum_route | 0 Fehler |
| songserie | 48 |
| s1b | 80 |
| s4 | 46 |
| s4c | 43 |
| ersatzmodelle | 19 |
| musikstart | 6 |
| nachtbetrieb | 14 |
| komponist_wissen | 21 |
| arbeitsgedaechtnis | 32 |
| wissen_hinzufuegen | 14 |
| ap0205_0206 | 32 |
| ap0304c | 21/21 |
| training t1a / t1c / t1d | OK |
| bedeutungen | 21 |
| chat_arbeitsgedaechtnis | 24 |
| universum_zugriff | 32 |
| v0a_ram_schutz | 6/6 |

**Angepasst:**
- `chatfolge_test.py`: Die Rückgabe hat jetzt zusätzlich `art`/`trotzdem`. Der Vergleich gilt nur noch den geprüften Schlüsseln. Sicherung `.vorSK.bak`.

**Nicht gelaufen, unabhängig von SK:**
- `diagnose_test` und `v0a_entwicklungsuebergabe_test` erwarten ein Pfadargument.
- `genre_bibliothek_test` braucht `mido` aus der Musik-Umgebung.

**Eingespielt:**
- Team-Pipe (`pipe_installieren.py`) und Automatisch (`auto_einrichten.py --kein-standard`).
- Das Steuerfenster liest die HTML-Datei je Abruf neu; ein Neustart war nicht nötig.

## 5. Fehler während des Baus (Fixbericht)
| Fehler | Behebung |
|---|---|
| MA1-K1 hätte gemeldet „Dossier gelesen“, weil die Klangwunsch-Erkennung über `_nexus_mod` lud | Eigener Lader `_bedeutungen_mod()`, kein Dossierzugriff |
| M1: Ein Chat-Auftrag wurde aktiv, wenn es keinen anderen Auftrag gab (`laden()` macht den ersten aktiv) | Registereintrag `chat: true`; `laden()` wählt nur Aufträge ohne Chat-Kennung |
| Korrektur der Korrektur hätte „korrigiere …“ als Originalauftrag genommen | Folgenachrichten werden übersprungen; bevorzugt gilt der Auftragstext aus dem Musikauftrag |
| **Testreste im echten Register:** `agentennetz_test` ruft `_netz` mit „song“ direkt auf. Mein Chat-Zweig hat dadurch 13 Test-Aufträge in `06_Ausgabe\Musikauftraege` angelegt (15:44–15:45). Die Musik-API lehnte die Temp-WAV mit 403 ab; es wurde nichts getrennt | Chat-Kennung kommt nur noch ausdrücklich von „Automatisch“ (`netz.chat`). Test G1–G3 sichert das. Die 13 Ordner und eine Kopie des Registers liegen in `KI_Daten\Logs\SK_testreste_20261212` (verschoben, nicht gelöscht). Das Register ist wieder leer wie vorher; kein früherer Auftrag mit bestehendem Ordner war betroffen |
| Test-Erwartungen D8/D10/M6 (Textlänge, Unicode-Dateiname) | Test korrigiert, Verhalten unverändert |

## 6. Einschränkungen und offene Punkte
- **Leseschleife und Dauer:** Je Song höchstens 6 Durchgänge mit dem lokalen Rechercheur (geschätzt 1–2 min je Durchgang). Das ganze Dossier ist erst nach mehreren Läufen vollständig gelesen; der Abdeckungsbericht sagt das ehrlich (SK22). Der Valve `DOSSIER_DURCHGAENGE` lässt sich erhöhen.
- **Lesebeleg:** Er beweist, dass das Modell den Abschnitt in der Eingabe hatte und daraus wörtlich zitiert. Ob der „Fakt“ das Zitat richtig zusammenfasst, prüft weiterhin nur der Prüfer (Modell).
- **SK0 nur teilweise:**
  - MA3/UE1/MA4-Befehle und `MUSIK_AUFTRAG_RE` laufen noch ohne Bedeutungserweiterung.
  - Lernkandidaten aus bestätigten Rückfragen sind nicht gebaut.
  - → Vorschlag: eigener Baustein SK0b.
- **Nur über „Automatisch“:** Ruft jemand das Team-Modell direkt auf, entstehen kein Musikauftrag, Ordner und Stems (Absicht, siehe Fixbericht).
- **Teilauftrag im Auftragskern:** Die Korrektur verknüpft sich über den Musikauftrag. Im NEXUS-Auftragskern ist sie ein eigener Auftrag ohne Elternverweis.
- **Laufstatus:** Gilt je Pipe-Instanz. Zwei gleichzeitige Chat-Songs würden sich den Schlüssel teilen (selten, nicht getestet).
- **Stems und Vertonung live:** Im Test laufen beide über Stubs. Die echte Trennung (`/trennen`) ist eine vorhandene, früher geprüfte Funktion, hier aber nicht live aufgerufen.

## 7. Masterplan – Teilnachweise (Abnahme durch den Nutzer)
| AP | Beitrag | Stand |
|---|---|---|
| AP18 | Bedeutungsliste + lokaler Bedeutungsrückfall, Korrektur/Song/Songtext/Stil | teilweise (SK0b offen) |
| AP16/17 | Korrektur als Folgeauftrag, Manager-Rückmeldung live | Getestet |
| AP20 | Chat → Team → Musikauftrag → Ordner/Stems → Steuerfenster | Getestet (Stubs) |
| AP21 | Abschnitts-IDs mit SHA, neu geteilt bei Änderung, Belegspeicher je SHA | Getestet |
| AP22 | Vorfall im Fehlerbuch, Lernkandidat zur Freigabe | Implementiert |
| AP23 | Prüfer kalibriert, Prüfung der Prüfer (PA01/PA02, ID-Prüfung) | Getestet |
| AP27 | Fachausgabe Songordner + Stems | Getestet (Stubs) |
| AP08 | echter Fehlerfall | Teilnachweis; volle Abnahme offen |

## 8. Nächster Schritt
1. Live-Probe im Chat (Automatisch): derselbe Pyrokariden-Auftrag, danach „korrigiere den liedtext …“.
2. Erwartung:
   - Status sichtbar im Chat.
   - Lesebeleg aufklappbar.
   - KR-033 gesetzt.
   - Musikauftrag im Steuerfenster.
   - Ordner mit `04_Stems`.
3. Danach Freigabe oder Ablehnung von Lernkandidat 12 und die Entscheidung über SK0b.

## 9. Nachtrag Live-Probe (12.12.2026, ab 15:54)
| Schritt | Ergebnis |
|---|---|
| Probe 1+2 (15:54, 15:57, 16:00) | Universumsweg „zusammenfassung“ statt Song. **Ursache (Diagnose im Laufstatus):** Die letzte Nachricht an „Automatisch“ war ein Werkzeug-Ergebnis (`role: tool`, 10.187 Zeichen Suchtext mit „Übersicht/vollständig“), daraus wurde die Antwortform bestimmt. **Fix:** Antwortform nur aus der letzten Nutzernachricht. Test W1, SK-Test 90/90, agentennetz 47, ma1 19, chatfolge 32. Neu eingespielt |
| SK5 live | Status im Chat und Laufstatus-Datei funktionieren (alle drei Proben) |
| Probe 3 (16:02) | „song“ erkannt; Musikauftrag „Chat 2026-12-12 1602 erstelle mir ein song text“ angelegt; Leseschleife läuft (Durchgang 3/6 nach ~2 min, 47/2145 Abschnitte gelesen); **Lesebeleg mit echtem Modell bestätigt** (47 Abschnitte mit wörtlichen Zitaten im Belegspeicher) |
| Befund | Der Lesebeleg prüft nur, ob ein Zitat wörtlich im Abschnitt steht, nicht, zu welcher Spezies die Aussage gehört (Beispiel: Vergleichssatz über Pyronoiden aus `allgemein.md` bestätigt). Vorschlag: Songwriter- und Prüferhinweis „Vergleichsaussagen über andere Spezies sind keine Fakten der Spezies“ |
| Offen | Ergebnis von Probe 3 (Liedtext, Prüfurteil, KR-033, Ordner, `04_Stems`) und Korrektur-Probe „korrigiere den liedtext …“ |

Laufstatus: `KI_Daten\Logs\laufstatus\chat_c94758cc7f54b3ca.json`.

### 9b. Nachtrag 16:40
| Schritt | Ergebnis |
|---|---|
| Probe 3 abgebrochen | „Automatisch“ wartete nur 900 s (M04) und wich auf qwen3:14b aus (allgemeiner Text „Asche der Ewigkeit“). Die Songkette wurde während Nachbesserung 1 abgebrochen; der Musikauftrag 1602 blieb ohne Ergebnis |
| Codex-Eingriff | Codex hat in `auto_modell_pipe.py` ergänzt: `SONG_ZEITLIMIT_SEKUNDEN` 5400, Songlauf nur über die lokale Team-Pipe ohne Ausweichen, strengere Neu-/Folge-/Gesprächserkennung (Fragen, Ablehnungen, „nur Text“). Die Arbeit blieb wegen des Limits unvollendet und war nicht eingespielt |
| Prüfung durch Claude | Diff gegen die Live-Fassung gelesen, kompiliert; Tests: SK 90/90, chatfolge 32, ma1 19, ma3 65, ma4 43, ue1 38, agentennetz 47, ap0103b 21, ap0103c 26, ap0104a 23, ap0104b 11, ap0201b 22, ap0309b 4, b1 79, universum_route 0 Fehler, bedeutungen 21, s4c 43, ersatzmodelle 19, ap0205_0206 32. **Eingespielt.** Sicherung der vorigen Live-Fassung: `auto_modell_pipe.py.vorCodexSK.live.bak` |
| SK4 live bestätigt | Freier Chat-Song („erstelle jetzt das lied dazu …“): Musikauftrag „Chat 2026-12-12 1626 …“, Ordner `Songs\Song – Streetlight Dreams` mit WAV, Liedtext, Komposition, Prüfbericht und **`04_Stems` mit 4 Spuren** (Bass, Drums, Other, Vocals; htdemucs_ft). Status bis „Fertig“ |
| Offen | Pyrokariden-Probe mit der neuen Fassung wiederholen (der Belegspeicher hat schon 152 Abschnitte) und danach die Korrektur-Probe |
