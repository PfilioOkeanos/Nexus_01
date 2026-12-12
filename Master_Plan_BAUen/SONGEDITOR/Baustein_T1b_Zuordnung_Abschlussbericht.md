# Abschlussbericht T1b – Zuordnung zum zuständigen Agenten

Stand 12.12.2026 · Lokal umgesetzt und getestet

- Text, Refrain und markierte Zeilen gehen an Songwriter und Songtext-Prüfer. Stimme geht an das Kompositionsfeld Stimme, Klang an Komponist und Rezept, Übergänge an das Arrangement. Fakten gehen an den Fakten-Prüfer und Verständlichkeit an die Vertonung.
- Fehlen explizite Aspektnoten, nutzt die Zuordnung die vorhandene Freitext-Erkennung. Erkannte Urteile behalten ihre Richtung ohne eine erfundene Einzelzahl. Eine alleinige Gesamtnote bleibt beim Song. Automatische Urteile ergeben keine Trainingszuordnung.
- Die Zuordnung arbeitet ohne Modell und ohne Schreibzugriff. Das Ablegen von Gold- und Fehlerbeispielen in eigenen Agentendateien folgt in T1c.

## Nachweise

- `OpenWebUI/app/.venv/Scripts/python.exe -X utf8 NEXUS/tests/training_t1b_test.py` lief mit 7/7. Geprüft wurden Tabelle, Grenzwerte, Freitext-Rückfall, Parserausfall bei strukturierten Daten, Altformate und Ausschluss automatischer Urteile. T1a erneut mit 12/12.
- Regression 276/276. songserie 48/48, songserie_s1b 80/80, songserie_s4 46/46, agentennetz 47/47, komponist_wissen 16/16, nachtbetrieb 14/14, ap0205_team 6/6, genre_bibliothek 19/19.
- Der T1b-Test ließ 169 Dateien der Wissensbank außerhalb von _gelernt bitgleich. Gegenüber dem T1a-Vergleichspunkt erschienen zwischenzeitlich zwei neue Dateien unter KLang_bausteine. Die früheren 167 Dateien blieben bitgleich. Der T1b-Code hat ausschließlich lesende Zugriffe auf Bewertungsdaten.
