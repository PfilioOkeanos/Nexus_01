# Plan SK: Chat-Songaufträge zuverlässig machen (Fehler vom 12.12. + Vorbeugung)

## Context
- **Was passiert ist:** Der Nutzer hat im Chat einen Pyrokariden-HipHop-Song bestellt. Ergebnis:
  - Der Text war allgemein gehalten und nicht aus den Dossierdaten.
  - Der Prüfer meldete „Mängel“, unter anderem wegen einer erfundenen Regel „Feuer/Asche“ und wegen der Stilwünsche des Nutzers.
  - „korrigiere den liedtext“ führte zu „kein Dossier gefunden“.
  - Es entstand kein Songordner, es gab keine Stems, keinen Eintrag im Steuerfenster und keinen sichtbaren Status im Chat.
- **Ziel:** alle Ursachen beheben und so absichern, dass sie nicht wiederkommen.
- **Arbeitsweise:** nach der 16-Schritte-Redline (NEXUSManagerSkill) und dem Baustein-Zyklus.
- **Masterplan V3.2:** Wo möglich, liefert jeder Baustein einen Teilnachweis für die APs, ohne neue Parallelstrukturen.
- **Nutzerentscheidungen:**
  - Jeder Chat-Song wird ein **eigener Musikauftrag**.
  - **Stems** werden **immer automatisch** erzeugt.

## Befunde (im Code und in den Daten nachgewiesen)
| Nr. | Befund | Fundstelle |
|---|---|---|
| B1 | „Feuer/Asche“ steht als **festes Beispiel im Prüferauftrag**. Der Prüfer macht daraus eine Vermeide-Regel, auch wenn der Nutzer keine genannt hat | `Agenten/aporia_team_pipe.py` Prüferauftrag Regel (2) |
| B2 | **Das Dossier wird kaum gelesen.** Der Ordner Pyrokariden hat rund 1 MB (Biologie 60 k, Technologien 88 k, Geschichte 53 k, Kultur 66 k, Politik 69 k …). Die Songkette liest davon höchstens 13.500 Zeichen (`SONG_QUELLE_MAX`) aus 3 Suchen; in der Praxis waren es fast nur `speziesdaten.md` (897 Byte) und die Heimatwelt. Der Rechercheur behauptete außerdem fälschlich „Technologien.md leer“; die Datei hat 88 k. „KREISLAUFSTILLSTAND“ steht in `02_Geschichte`, wurde aber nicht übergeben. Deshalb meldete der Prüfer „nicht belegt“ | `SONG_QUELLE_*`, Rechercheur-Schritt in `_song` |
| B3 | **Stilwünsche wurden als Fakten geprüft.** „Bedrohlich, großstädtisch, monumental“ ist **wörtlich der Name von Rezept KR-033**. HipHop ist mit 43 Rezepten in der Wissensbank definiert (Kategorie 08). Rechercheur und Prüfer werteten die Wörter trotzdem als „nicht belegt“. Prüferregel (1): „… auch wenn sie im Songauftrag steht“ | Prüferauftrag; `komponist_wissen.rezepte()` |
| B4 | **Folgeauftrag nicht erkannt.** `SONG_FOLGE_RE` findet „liedtext“ nicht, und „korrigier…“ fehlt ganz. Die Nachricht lief deshalb als neuer Auftrag ohne Spezies | `Agenten/auto_modell_pipe.py` `song_folgeauftrag` |
| B5 | **Es gibt keinen Korrekturweg.** `_song_fortsetzen` kann nur vertonen | `aporia_team_pipe.py` |
| B6 | **Kein Status im Chat.** „Automatisch“ leitet per HTTP an das Team-Modell weiter, dort kommt kein `__event_emitter__` an. Alle Statusmeldungen gehen verloren, der Chat wirkt minutenlang tot | `auto_modell_pipe._weiterleiten` → `aporia_team_pipe._status` |
| B7 | **Kein Songordner, keine Stems.** Chat-Songs landen als einzelne Datei in `06_Ausgabe\Musik_Loops`. Die Ordnerablage (`songserie.ablegen`) gilt nur für Serien. Eine Demucs-Trennung gibt es schon (`Musik_Pipeline/04_Skripte/applio_song.py` `trennen`, `stems_zuordnen`) | `songserie.py` `ablegen`; `applio_song.py` |
| B8 | **Das Steuerfenster kennt Chat-Aufträge nicht.** Der Chat-Weg legt keinen Musikauftrag an (MA3-Register) und meldet keinen Fortschritt | `Agenten/musikauftraege.py`, `songserie_steuerung.py` |
| B9 | **Den Chatverlauf zu lesen gibt es schon:** `NEXUS/arbeitsgedaechtnis.py` `chat_lesen` (Werkzeug `chatverlauf_lesen`), dazu `letzte_songantwort()` in der Team-Pipe. Beides wird für Korrekturen bisher nicht genutzt | – |

## Bausteine
**Umsetzung in einem Zug (Nutzerwunsch: möglichst viel auf einmal, die Daten sind da):**
- SK0–SK6 werden in einem Durchgang gebaut, ohne Halt zwischen den Bausteinen. SK0 kommt zuerst, weil alle Erkennungen darauf aufbauen.
- Jede bestehende Datei bekommt einmal eine Sicherung `.vorSK.bak`.
- Je Baustein gibt es einen eigenen Testteil (positiv, negativ, Fehlerinjektion, Grenzwerte). Am Ende folgen die volle Regression, das Einspielen und **ein** Abschlussbericht SK mit einem Kapitel je Baustein.
- Halt nur bei einer echten Architekturfrage oder einem fehlgeschlagenen Test, der eine Entscheidung braucht.

### SK0 Kontextsensitivität: gleiche Bedeutung, gleiche Erkennung – Masterplan AP18 (10.05 Adaptive Modellwahl)
Nutzerwunsch: Aufträge, Stilwünsche und das Ansprechen des APORIA-Teams sollen auch mit anderen Wörtern gleicher Bedeutung erkannt werden.

- **Eine Quelle, keine zweite Erkennung:**
  - Die vorhandene Bedeutungsliste `NEXUS/bedeutungen.json` wird erweitert. Sie hat die Felder bereich, begriff, gleich, saetze, ausloeser; die API ist `NEXUS/bedeutungen.py` mit `erweitern`, `treffer`, `begriffe`, `verwandte`, `entfernen`.
  - Alle Regex-Erkennungen prüfen künftig den **erweiterten** Text, wie es der Masterplan für AP18 vorgibt: `SONG_FOLGE_RE`, Korrektur, `MUSIK_AUFTRAG_RE`, Team-Ansprache, Klangbefehle MA4, Auftragsbefehle MA3/UE1.
- **Neue Bereiche:**
  - `auftrag_song`: Song, Lied, Track, Nummer, Beat, Stück, Hymne …
  - `korrektur`: korrigieren, verbessern, überarbeiten, ausbessern, nachbessern, fixen, glätten, umschreiben, „mach den Text besser“ …
  - `songtext`: Liedtext, Songtext, Lyrics, Text, Strophen, Reime …
  - `team`: APORIA-Team, Team, Agenten, Crew, Mannschaft, „ihr“, Manager, Planer …
  - `stil`: Stimmungs- und Genre-Synonyme, zum Beispiel bedrohlich = düster/unheilvoll/gefährlich, großstädtisch = urban/städtisch/Straße, HipHop = Rap/Hip-Hop/Drill/Trap/Boom Bap. Abgeleitet aus den vorhandenen Rezepttexten (Stimmungsnamen, Genre-Mix), den Genre-Namen und `STIL_WB`.
- **Bedeutungs-Rückfall (Fehlertoleranz):** Findet die Wortliste nichts, vergleicht das **lokale** Embedding `bge-m3` (in Ollama bereits vorhanden, keine Cloud) den Satz mit Mustersätzen je Bereich und den Stimmungsnamen der Rezepte.
  - Über der Schwelle gilt der Satz als erkannt.
  - Im Grenzbereich wird nachgefragt („Meinst du: Liedtext korrigieren?“).
  - Die Schwellen werden am Testkorpus gemessen und festgehalten.
- **Lernen:** Wird eine Rückfrage vom Nutzer bestätigt, entsteht ein **Kandidat** für `bedeutungen.json`. Übernommen wird er erst nach der Freigabe durch den Nutzer (AP22-Kandidatenpfad, keine stille Änderung).
- **Tests:** Synonym-Korpus je Bereich mit mindestens 10 Positiv- und 10 Gegenproben. Gegenproben sind zum Beispiel „was ist ein Song?“ oder „Lied hören“. Dazu ein Ausfalltest „Embedding nicht erreichbar“: dann gilt nur die Wortliste, mit Code.
- **Fehlercodes:** SK01 Bedeutungsliste nicht lesbar (Rückfall auf die bisherigen Regeln) · SK02 Embedding nicht erreichbar · SK03 mehrdeutig (Rückfrage).

### SK1 Prüfer und Rechercheur kalibrieren (B1, B3) – Masterplan AP23
- Das Beispiel „Feuer-/Asche-Metaphern“ wird aus Regel (2) entfernt. Vermeide-Regeln gelten nur noch, wenn sie **im Auftrag stehen** (`_vermeide_staemme` bleibt als deterministische Prüfung).
- **Klangwünsche erkennen:**
  - Die Wörter des Auftrags werden gegen die Stimmungsnamen der Rezepte und die Genres/Stilwörter abgeglichen (`komponist_wissen.rezepte()`, `STIL_WB`, Genre-Bibliothek).
  - Wird ein Rezeptname wie KR-033 getroffen, setzt der Code das Rezept fest. Das ist dieselbe Vorgabe wie in MA4, die `_klang_vorgaben_pruefen` dann kontrolliert.
  - Rechercheur, Songwriter und Prüfer bekommen einen Block „KLANGWÜNSCHE (musikalische Richtung, kein Fakt, nicht prüfen)“.
- Prüferregel (1) wird neu gefasst: Fakten über Spezies und Welt brauchen einen Beleg; Stimmung, Stil und Genre sind Richtung.
- **Prüfung der Prüfer (Skill §5/§6):** Behauptet der Rechercheur „Datei leer/fehlt“, prüft der Code das am Dateisystem. Ist die Behauptung falsch, wird PA01 gemeldet und die Datei nachgereicht.
- **Fehlercodes:** SK10 Wunsch als Mangel gewertet (Testfall), PA01 falsche Dateiaussage.

### SK2 Abschnitts-IDs, Leseschleife und Lesebeleg (B2) – Masterplan AP21/AP23
Nutzerwunsch: Jede APORIA-Info hat eine ID, und es ist beweisbar, dass der Rechercheur den Text gelesen hat. Bei 13.000 Zeichen je Durchgang wiederholt er den Vorgang, bis alles gelesen ist.

- **Abschnitts-IDs:** Jede Dossierdatei wird an ihren Überschriften in Abschnitte geteilt (längere Abschnitte in Teile von ≤ 4.000 Zeichen).
  - ID-Form `PYR-BIO-007` = Spezieskürzel, Dateikürzel, laufende Nummer.
  - Zu jeder ID werden gespeichert: Pfad, Überschrift, Zeichenbereich, SHA-256.
  - Der Index liegt neben dem vorhandenen Namensindex (`NEXUS/diagnose.py` `aporia_index`, gleiche Wurzel, gleiche Sperrlisten). Er wird für eine Datei neu gebaut, wenn sich ihr SHA ändert; alte IDs gelten dann als veraltet (Wissenslebenszyklus AP21).
- **Leseschleife:** Der Rechercheur liest **alle** Abschnitte der Spezies in Durchgängen zu je ≤ 13.000 Zeichen und wiederholt das, bis jede ID gelesen ist. Abschnitte, die zu den Inhaltswünschen passen, kommen zuerst. Jeder Durchgang liefert Fakten im Format `ID | Fakt | wörtliches Zitat`.
- **Lesebeleg (Beweis):** Der Code prüft jedes Zitat wörtlich im Abschnitt mit dieser ID (normalisiert: Leerzeichen, Groß/Klein, Anführungszeichen).
  - Nur bestätigte Fakten gehen weiter.
  - Ein nicht bestätigter Fakt wird verworfen und als PA02 gemeldet.
  - **Abdeckungsbericht:** gelesene IDs / alle IDs, Fakten je ID, verworfene Fakten. Er steht im Auftragsbuch, im Arbeitsgedächtnis und im Chat (aufklappbar).
- **Wiederverwenden:** Bestätigte Fakten werden je Abschnitts-SHA zwischengespeichert. Ein zweiter Song zur selben Spezies liest nur geänderte Abschnitte neu (Arbeitsgedächtnis-Ablage, `veraltet()`-Muster, keine zweite Wissensverwaltung).
- **Belege im Text:**
  - Der Songwriter bekommt die bestätigten Fakten mit ID und belegt im „Abgleich mit dem Dossier“ jede Tatsachenzeile mit `[PYR-GES-012]`.
  - Der Prüfer prüft **deterministisch**: Gibt es die ID, ist der Fakt bestätigt, passt die Zeile dazu? Danach folgt das Modell nur noch für Stil und Erfindungen.
  - Der Prüfer sieht dieselbe Faktenliste wie der Songwriter.
- **Fehlercodes:** SK20 Index veraltet, wurde neu gebaut · SK21 Datei nicht lesbar · SK22 Abdeckung unvollständig (Zeitlimit; welche IDs fehlen) · PA02 Zitat nicht im Abschnitt.

### SK2b Klangwünsche mit IDs und Beleg (B3) – zusammen mit SK1
- Für Stilrichtungen gilt dasselbe Prinzip, mit vorhandenen IDs: Rezepte `KR-xxx` (164, davon 43 Hip-Hop), Klangbausteine (Klangart, 111), Genres (15 IDs).
- Ein Wunsch wird nur dann zu einer ID, wenn der Code das Treffwort im Rezept-, Baustein- oder Genretext nachweist. Beispiel: „bedrohlich, großstädtisch, monumental“ ist der Stimmungsname von KR-033.
- Dieser Beleg erscheint im Chat und in `komposition.json`; die Vorgabe wird fest und über die MA4-Prüfung (KV03) kontrolliert.

### SK3 Korrektur-Folgeauftrag aus dem Chat (B4, B5, B9) – Masterplan AP16/AP17, AP20
- **Erkennung:** korrigier/überarbeite/verbessere/behebe/nachbessern zusammen mit liedtext/songtext/text/song/mängel/prüfung, und „liedtext“ in `SONG_FOLGE_RE`. Gegenproben: neuer Song, Fragen nach Mängeln.
- **Neuer Weg `song_korrigieren`:**
  - `letzte_songantwort()` bzw. `arbeitsgedaechtnis.chat_lesen` liefern Liedtext, Mängelliste, Komposition und Spezies (aus den Dossierpfaden bzw. aus dem Musikauftrag).
  - Mit demselben Steckbrief folgen Songwriter-Nachbesserung, Prüfer und bei BESTANDEN die Vertonung.
  - Im Auftragskern ist das ein **Teilauftrag zum vorigen Auftrag**, keine neue Auftragswahrheit.
- **Nach N Runden weiter Mängel:** Die Liste wird angezeigt, dazu „trotzdem vertonen“.
- **Fehlercodes:** SK30 kein Song in diesem Chat, SK31 Spezies nicht bestimmbar, SK32 Mängel nach N Runden.

### SK4 Jeder Chat-Song ist ein Musikauftrag mit Ordner und Stems (B7, B8) – Masterplan AP27
- **Musikauftrag:** Eine Chat-Bestellung legt über `musikauftraege.anlegen()` einen eigenen Auftrag an (Name aus Spezies und Titel, Art aporia/frei). Korrekturen landen im selben Auftrag.
- **Songordner:** Die Ablage nutzt dieselbe Funktion wie die Serie (`songserie.ablegen`): `liedtext.md`, `musikprompt_de.md`, `komposition.json`, Audio, Prüfbericht.
- **Stems:** Nach jeder Vertonung trennt Demucs automatisch in `04_Stems` (Gesang, Drums, Bass, Rest), über `applio_song.trennen`/`stems_zuordnen`. Das läuft erst nach der Vertonung, mit dem bestehenden VRAM-Schutz (`_ollama_entladen`).
- **Fehlercodes:** SK40 Ordner nicht anlegbar, SK41 Stems fehlgeschlagen (Song bleibt, Hinweis + „Stems erneut erstellen“).

### SK5 Laufstatus für Chat und Steuerfenster (B6, B8) – Masterplan AP16 (Manager-Rückmeldung), UE1
- **Eine Statusquelle:** `_status` der Team-Pipe schreibt zusätzlich `Logs/laufstatus/<auftrag>.json` (Schritt x/5, Agent, seit, fertig). Das Schreiben ist atomar, wie beim Entwurf in S4c.
- **„Automatisch“:** liest die Datei während des Wartens auf die Team-Antwort (Takt 2 s) und zeigt den Schritt als Status im Chat. Am Ende kommt „fertig“ mit Ordner und Player.
- **Steuerfenster:** Der Reiter „Aufträge“ zeigt laufende Chat-Aufträge mit Schritt und Fortschritt, gelesen aus derselben Datei.
- **Übersicht:** `auftragsuebersicht.melde_musik` meldet Chat-Aufträge als „aktiv“ mit Schritt.
- **Fehlercodes:** SK50 Statusdatei nicht schreibbar (Lauf geht weiter), SK51 veraltet (über 10 min ohne Schritt = „hängt?“).

### SK6 Vorfall ins Lernen (Fehlergedächtnis) – Masterplan AP08/AP22 (Teilnachweis)
- Diesen Vorfall als **echten Fehlerfall** in das bestehende Fehlerbuch bzw. die AP08-Kandidatenstrecke eintragen: Ursache B1–B9, geprüfte Korrektur, Testnachweis.
- Der Prüfer validiert den Eintrag unabhängig. Bei einer neuen Aufgabe wird geprüft, ob er genutzt wird (Korrekturkreislauf Skill §7, Schritt 10).
- **Regressionstest aus genau diesem Chat:** zwei Nachrichten. Erwartung: Dossierfakten im Text, keine Feuer/Asche-Mängel, Korrektur ohne „kein Dossier“, Ordner, Stems und Status vorhanden.

## Bezug zur 16-Schritte-Redline
| Redline | Umsetzung |
|---|---|
| A (01–04) Ziel, Ablauf, kleinster Versuch, Vorhandenes | Befunde B1–B9; Wiederverwendung von Arbeitsgedächtnis, MA3-Register, `ablegen`, Demucs, MA4-Prüfung |
| B (05–09) Zustände und Identitäten | Auftrag ↔ Teilauftrag ↔ Musikauftrag ↔ Laufstatus |
| B Autorität | Prüfer und Prüfung der Prüfer |
| B Lebenszyklus | Steckbrief veraltet; Status hängt |
| B Budgets | Dossiertokens, VRAM für Demucs |
| C (10–13) | je Baustein ein kleinster vollständiger Durchlauf; Bedienung: Status im Chat und im Fenster |
| D (14–16) | Sicherungen, Tests, Bericht, Lernkreislauf SK6 |

## Masterplan: was gleichzeitig vorankommt (ehrlich: Teilnachweise, Abnahme durch den Nutzer)
| AP | Beitrag |
|---|---|
| AP18 | Bedeutungsliste ausgebaut, alle Auslöser kontextsensitiv, lokaler Bedeutungs-Rückfall |
| AP16/AP17 | Teilauftrag Korrektur, Manager-Rückmeldung mit Live-Status |
| AP20 | durchgehende Ausführung Chat → Team → Musikauftrag → Fenster |
| AP21 | Steckbrief mit Gültigkeit und Veralten (Wissenslebenszyklus) |
| AP22 | Fehlergedächtnis mit geprüfter Korrektur |
| AP23 | Prüfer-Kalibrierung, Prüfung der Prüfer |
| AP27 | Fachausgabe Songordner und Stems |
| AP08 | echter Fehlerfall für den Lernkreis. Die volle Abnahme (T103/T105/T106, Wiederverwendung nach Neustart) bleibt ein eigener Schritt |

**Grenze:** keine neuen Orchestratoren, kein eigener Lernspeicher, alles in den vorhandenen Komponenten.

## Kritische Dateien
- `KI_Daten/Agenten/aporia_team_pipe.py`: Prüferauftrag, `_song`, `_song_fortsetzen`, `_status`, Budgets.
- `KI_Daten/Agenten/auto_modell_pipe.py`: `song_folgeauftrag`, `SONG_FOLGE_RE`, `_weiterleiten` (Status lesen).
- `KI_Daten/NEXUS/diagnose.py`: Abschnittsindex mit IDs neben `aporia_index`; Leseschleife und Zitatprüfung in einem kleinen neuen Modul `NEXUS/dossier_beleg.py`, das die Funktionen von `diagnose` nutzt.
- `KI_Daten/NEXUS/arbeitsgedaechtnis.py`: Ablage der bestätigten Fakten je Abschnitts-SHA, nur erweitern.
- `KI_Daten/Agenten/musikauftraege.py`, `songserie.py` (`ablegen`), `songserie_steuerung.py`, `songserie_hud.html`, `NEXUS/auftragsuebersicht.py`.
- `Musik_Pipeline/04_Skripte/applio_song.py` (Demucs) und `komponist_wissen.py`; beide nur aufrufen.

## Verifikation
- **Je Baustein ein Test** in `NEXUS/tests/sk<n>_*_test.py`.
- **Danach die volle Regression:** ma1–ma4, ue1, agentennetz, songserie*, s1b/s4/s4c, b1, chatfolge, training und die übrigen Tests aus der MA4-Liste.
- **Live-Probe, Schritt für Schritt mit dem Nutzer:**
  1. Der Pyrokariden-Auftrag von heute.
     - Der Abdeckungsbericht zeigt alle Abschnitts-IDs als gelesen; jede Tatsachenzeile hat eine bestätigte ID.
     - Keine Feuer/Asche-Mängel.
     - KR-033 ist mit Treffbeleg fest gesetzt.
     - Testfall Lesebeleg: Ein gefälschtes Zitat wird verworfen (PA02).
  2. „korrigiere den liedtext“ startet die Korrektur mit der Spezies.
  3. Der Chat zeigt die Schritte live.
  4. Das Steuerfenster zeigt den Auftrag.
  5. Der Ordner enthält `04_Stems`.
- **Berichte:** pro Baustein ein Abschlussbericht in SONGEDITOR, Commit und Push nur der eigenen Dateien. Den Bauplan `SK_SONGKORREKTUR_BAUPLAN_2026-12-12.md` durch diesen Plan ersetzen.
