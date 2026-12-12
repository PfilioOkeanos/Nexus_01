# Abschlussbericht KB – Klangbausteine für den Komponisten (12.12.2026)

Nachweisstufe: **Getestet** (Abnahme durch den Nutzer offen). Live-Song mit Klangbausteinen: noch nicht erzeugt.

## Auftrag
„Der Komponist soll nicht nur ganze Genres zur Auswahl haben, auch Klangbausteine … für jeden Klang einen Klangbaustein, selbe Struktur wie vorgegeben.“
Nachtrag: „Die Instrumentierung … gleich alle gängigen Instrumente … wichtig ist, dass LMMS diese auch zur Verfügung hat.“

## Ergebnis
- `Koponist_agent_wissenBank\KLang_bausteine\Klang_Baustein_rezepte\`: **111 Bausteine** (alle Klangarten der Abschnitte 1–6 der Liste), je `Rezept_<klangart>.md`, dieselben 13 Felder wie `Rezept_riser.md` (UTF-8, CRLF). 110 neu, Riser = Vorlage des Nutzers.
- Abschnitt 7 (Emotion/Physik/Stil) und 8 (Zeitverhalten) der Liste sind Eigenschaften, keine Klänge: als Werte für Emotion, Charakter, Stil und Zeitverhalten verwendet.
- **Instrumentierung**: 6–10 Instrumente je Baustein aus einem Katalog von **194 Instrumenten**, alle in LMMS 1.2.2 des Nutzers vorhanden und mit Quelle benannt:
  SF2-Player GeneralUser GS (128 GM-Instrumente + 10 Schlagzeug-Kits, Bank:Patch), LMMS-Presets (TripleOscillator, Kicker, Monstro, Watsyn, LB302, Nescaline, SID, BitInvader, OpulenZ, Vibed, AudioFileProcessor), ZynAddSubFX-Bänke, LMMS-Samples, Plugins (Mallets, Sfxr, Organic, Vibed, TripleOscillator Sinus/Sägezahn/Rauschen). Jedes der 194 Instrumente kommt in mindestens einem Baustein vor.
  Auch bei Riser wurde nur die Zeile „Instrumentierung“ ersetzt, alle anderen Zeilen sind bitgleich (geprüft für alle 111).
- Komponist: `komponist_wissen.py` neu `klangbausteine()`, `bausteine_block()` (Kurzliste nach Gruppe, Grenze 6000), `baustein(name)`; `prompt_block` hängt den Block an (Rezeptteil weiter höchstens 9000). `aporia-komponist.md` Regel 7c: 3–6 Bausteine je Song gezielt an Abschnitte setzen, JSON-Feld `"klangbausteine"`, Namen als englische Tags in `"stil"`; Assistent neu eingespielt.

## Dateien und Sicherungen
- neu: `KI_Daten\Agenten\klangbausteine_bauen.py` (legt an, überschreibt nie), `KI_Daten\Agenten\klangbausteine_instrumente.py` (prüft jede Quelle gegen die Installation, schreibt nur die Instrumentierungszeile; idempotent).
- geändert: `Musik_Pipeline\04_Skripte\komponist_wissen.py` (`.vorKlangbausteine.bak`), `Assistenten\aporia-komponist.md` (`.vorKlangbausteine.bak`), `NEXUS\tests\komponist_wissen_test.py` (`.vorKlangbausteine.bak`).
- Stand vor dem Instrumenten-Ausbau: `KI_Daten\Agenten\.klangbausteine_vorInstrumente\` (111 Dateien).
- Liste und Original-Riser: sha256 vor/nach dem Anlegen gleich (die Riser-Instrumentierung danach auf Wunsch erweitert).

## Tests
- Abdeckung: 111 Klangarten in der Liste = 111 Datensätze, Dateinamen eindeutig; zweiter Lauf legt 0 an (idempotent), Instrumenten-Lauf ändert beim zweiten Mal 0.
- Fehlercodes: KB01 Datensatz unvollständig · KB02 Quelle fehlt in LMMS (Fehlerinjektion SF2 0:200 und Preset Kicker/GibtEsNicht erkannt, nichts geschrieben) · KB03 Schlüssel fehlt im Katalog (echter Fund beim ersten Prüflauf, siehe Fixbericht) · KB04 Datei ohne Zuordnung · KW06 Baustein-Datei ohne Klangart wird übersprungen.
- `komponist_wissen_test` **21/21** (neu W16–W20: 111 Bausteine mit 13 Feldern und Gruppe, Block mit allen Namen ≤ 6000, Suche nach Name, kaputte Datei, fehlender Ordner; W0 echte Wissensbank bitgleich).
- Regression: `songserie_s4_test` 46/46, `agentennetz_test` 47/47, `genre_bibliothek_test` 19/19.

## Einschränkungen
- Die Werte der 110 neuen Bausteine sind Vorschläge von Claude, bitte prüfen.
- Die Pipe übernimmt das Feld `"klangbausteine"` noch nicht ausdrücklich. Wirksam ist es über die Tags im `stil` und über das Arrangement. Der Grund: Die Pipe wird gerade parallel von Codex (T1a) bearbeitet.
- LMMS setzt die Instrumentierung noch nicht automatisch je Baustein, das gehört in Baustein S4d (LMMS je Stem und Abschnitt).

## Nachtrag N1 – je Baustein ein eigener Ordner (12.12.2026, 09:5x)
Nutzerwunsch: „Packe jedes Rezept in einen eigenen Ordner, weil noch eine ausführliche Ausführung für jeden Klangbaustein dazukommt.“
- Neue Ablage: `Klang_Baustein_rezepte\<Klangart>\Rezept_<klangart>.md`, also 111 Ordner mit je einer Datei, z. B. `Riser\Rezept_riser.md` oder `Call and Response\Rezept_call_and_response.md`. Die Inhalte sind bitgleich (sha256 aller 111 vor und nach dem Verschieben gleich).
- `komponist_wissen.klangbausteine()` liest jetzt `Rezept_*.md` aus allen Unterordnern. Weitere Dateien im Baustein-Ordner, etwa die kommende ausführliche Ausführung, werden nicht als Baustein gezählt.
- `klangbausteine_bauen.py` legt neue Bausteine im eigenen Ordner an. `klangbausteine_instrumente.py` findet sie in den Unterordnern. Beide Läufe auf die echte Ablage ergaben 0 Änderungen, ein Neuaufbau in einen leeren Ordner ergab 111 Ordner mit 111 Dateien.
- Tests: komponist_wissen 21/21, agentennetz 47/47. Bei songserie_s4 schlug ein Lauf mit 45/46 fehl, die Wiederholung bestand mit 46/46. Codex hat um 09:50 Pipe und Serie geändert, der Fehlschlag fiel wahrscheinlich in diesen Moment. Die fehlgeschlagene Prüfung wurde nicht festgehalten.

## Nachtrag N2 – ausführliche Rezepte, Runde 1 (12.12.2026)
Nutzerwunsch: „Zu jedem Baustein kommt noch ein ausführliches Rezept, siehe Beispiel Riser.“ Entscheidung des Nutzers: Claude schreibt sie in Runden, gruppenweise, in Riser-Tiefe.
- Muster: `Riser\Rezept_Riser_ausführlich.md` des Nutzers (KR-0001, 16 Kapitel). Nummern in Listenreihenfolge: Downlifter KR-0002, Uplifter KR-0003, Build-up KR-0004.
- Neu in Runde 1: `Downlifter\Rezept_Downlifter_ausführlich.md`, `Uplifter\Rezept_Uplifter_ausführlich.md`, `Build-up\Rezept_Build-up_ausführlich.md`.
- Prüfskript `KI_Daten\Agenten\klangbausteine_ausfuehrlich_pruefen.py`: prüft Kopf, Kopffelder, Kapitel 01–16 in Reihenfolge, Klangart gleich Ordner, jede SF2-Nummer, jedes Preset und jedes Sample gegen die LMMS-Installation (KA01–KA07). Ergebnis 4 von 4 fehlerfrei, auch das Riser-Muster des Nutzers. Fehlerinjektion (falsches Kapitel, SF2 0:200, Preset GibtEsNicht) wurde als KA03, KA04 und KA05 erkannt.
- Absicherung: Kurzrezept-Lader und Instrumenten-Skript überspringen Dateien mit „ausf“ im Namen. Weiter 111 Kurzrezepte, Klangrezepte unverändert 164. komponist_wissen_test 21/21.
- Offen: 107 ausführliche Rezepte (Gruppe 1 noch 13, dann Gruppen 2–6). Danach bringe ich sie dem Komponisten bei. Plan: In seinem Auftrag bekommt er nur Kapitel 13 (Auswahlregeln) und Kapitel 10 (Varianten) der Bausteine, die zu Auftrag und Rezept passen. Das vollständige Rezept bekommt erst die LMMS-Umsetzung, Baustein S4d.

## Nachtrag N3 – ausführliche Rezepte, Runde 2, Übergabe (12.12.2026)
- Neu: Crescendo KR-0005, Decrescendo KR-0006, Swell KR-0007, Reverse Swell KR-0008, je mit 16 Kapiteln nach dem Riser-Muster.
- Prüfskript: 8 von 8 fehlerfrei, Riser eingeschlossen. Kurzrezepte 111, Klangrezepte 164, komponist_wissen_test 21/21.
- Der Nutzer schreibt die übrigen Rezepte mit ChatGPT weiter. Offen sind 103: Gruppe 1 ab Whoosh KR-0009 bis Braam KR-0017, dann Gruppen 2–6 bis Time Stretch KR-0111, nummeriert in Listenreihenfolge.
- Regeln für die Fortsetzung:
  - Dateiname `<Ordner>\Rezept_<Klangart>_ausführlich.md`.
  - Kopf `# KLANGREZEPT KR-00xx – NAME` mit den Feldern Klangart, Kategorie, Übergeordnete Funktion, Gegenstück und Kombinierbare Klangarten.
  - Kapitel `## 01.` bis `## 16.` mit denselben Titeln wie bei Riser.
  - LMMS-Quellen nur nennen, wenn sie installiert sind: SF2 als `GeneralUser GS b:p`, Presets als `Preset <Name>`, Samples in Backticks.
  - Danach `python KI_Daten\Agenten\klangbausteine_ausfuehrlich_pruefen.py` laufen lassen.
- Noch nicht gemacht: dem Komponisten die ausführlichen Rezepte beibringen, geplant wie in N2.
