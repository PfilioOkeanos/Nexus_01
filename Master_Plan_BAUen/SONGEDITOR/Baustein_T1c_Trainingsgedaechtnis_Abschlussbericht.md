# Abschlussbericht T1c – Trainingsgedächtnis

Stand 12.12.2026 · Lokal umgesetzt und getestet

## Umsetzung

- Die zentrale JSONL-Bewertung bleibt die Quelle. Bei einer neuen Bewertung werden die Dateien gold.jsonl und fehler.jsonl je Zuständigkeit daraus erneuert. Die bewerteten Ausschnitte stammen aus der gespeicherten Fassung. Nach einem Schreibabbruch wird ein unvollständiges Trainingsgedächtnis zurückgewiesen und kann aus den Bewertungen erneut aufgebaut werden.
- Note 4 oder 5 und gute Zeilen liefern Goldbeispiele. Note 1 oder 2 und schlechte Zeilen liefern Fehlerbeispiele. Unbewertete und automatische Aussagen bleiben außerhalb dieser Dateien. Die Freitext-Zuordnung bleibt für spätere Auswertung verfügbar.
- Kategorie, Stimmung und Spezies-Gruppe bestimmen die Vorauswahl. Lokale bge-m3-Vektoren oder bei TR04 Wortstämme bestimmen die Ähnlichkeit innerhalb dieser Vorauswahl. Ein Agentenauftrag enthält maximal drei Gold- und fünf Fehlerbeispiele in höchstens 2500 Zeichen.
- Gemäß Nutzerentscheidung sind Beispiele nur bei ausdrücklich intern gestarteten Testläufen ohne Vertonung verwendbar. Die reguläre Serie erhält Beispiele erst nach Messvergleich und Nutzerabnahme. Regeln folgen in T1d. Das bestehende Lernbuch bleibt im Serienkontext.

## Nachweise

- `OpenWebUI/app/.venv/Scripts/python.exe -X utf8 NEXUS/tests/training_t1c_test.py` lief mit 10/10. Getestet wurden A1, A3, C1, C2, die Fassungssicherung, Eingabe- und Speichergrenzen, ungültige Embeddings, Wiederaufbau nach Teilfehler sowie die Agentenkette mit Testantworten und ohne Vertonung.
- T1a 12/12, T1b 7/7. Die Pflichtregression lief mit 276/276. songserie 48/48, songserie_s1b 80/80, songserie_s4 46/46, agentennetz 47/47, komponist_wissen 16/16, nachtbetrieb 14/14, ap0205_team 6/6 und genre_bibliothek 19/19.
- SHA-256 bestätigte 169 bitgleiche Originaldateien der Wissensbank außerhalb von _gelernt. Ein synthetisches Schlüsselmuster gelangte nicht in die Beispiel-Dateien.
- Im lokalen Live-Test erzeugte das vorhandene bge-m3 für zwei harmlose Testphrasen je einen Vektor mit 1024 Werten. Gemessene freie RAM-/Speicherzusage-Reserve vor dem Test 13,9 GiB. Danach bestätigte die Modellabfrage, dass kein Modell geladen war. Es gab keinen Download und keine Vertonung.

## Offen

Ein Vorher/Nachher-Nachweis zur Songqualität gehört zu T1e. Es wurden noch keine echten Trainingsbewertungen oder Qualitätsmessläufe erzeugt.
