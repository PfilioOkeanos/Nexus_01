# Abschlussbericht T1d – Regelvorschläge

Stand 12.12.2026 · Lokal umgesetzt und getestet

- Drei ähnliche negative Gründe aus verschiedenen Nutzerbewertungen zum gleichen Aspekt ergeben einen gemeinsamen Vorschlag. Das lokale Embedding vergleicht sie bei einer Kosinus-Schwelle von mindestens 0,80. Mehrere betroffene Agenten teilen den Vorschlag. Mehrere Markierungen derselben Bewertung zählen zusammen einmal.
- Eine bestätigte Regel wird in regeln.md für die zuständigen Rollen geschrieben, mit bisherigem Zustand als .vorTraining_<zeit>.bak und Eintrag in aenderungen.md. Ablehnungen werden dauerhaft gespeichert. Ähnliche spätere Kritik erzeugt keinen erneuten offenen Vorschlag.
- Bestätigte Regeln erscheinen im Testauftrag unter GELERNTE REGELN (vom Nutzer bestätigt). Produktionsaufträge übernehmen nur Kontexte aus einem abgenommenen Messvergleich. Ohne Embedding wird die Prüfung mit TR04 zum späteren Wiederholen gekennzeichnet.
- Die Anzeige der Vorschläge im Fenster und im Chat folgt in T1g. Es wurden keine Nutzerregeln simuliert oder in die reguläre Serie übernommen.

## Nachweise

- `OpenWebUI/app/.venv/Scripts/python.exe -X utf8 NEXUS/tests/training_t1d_test.py` lief mit 8/8. Geprüft wurden Vorschlag, Bestätigung, dauerhafte Ablehnung, Schwelle, doppelte Zeilen eines Urteils, Embedding-Ausfall, Schlüssel-Muster, ein fremder Pfad und ein absichtlich unterbrochener Schreibvorgang. T1c und T1e erneut jeweils 10/10.
- Regression 281/281. songserie 48/48, songserie_s1b 80/80, songserie_s4 46/46, agentennetz 47/47, komponist_wissen 21/21, nachtbetrieb 14/14, ap0205_team 6/6, genre_bibliothek 19/19.
- Der Vorher-Nachher-Vergleich der Original-Wissensbank in T1d ergab 280 bitgleiche Dateien außerhalb von _gelernt. Seit den früheren Bausteinen kamen außerhalb von T1 weitere Klangbausteine hinzu.
