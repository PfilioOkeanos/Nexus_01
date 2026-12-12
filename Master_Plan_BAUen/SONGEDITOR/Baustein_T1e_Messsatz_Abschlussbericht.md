# Abschlussbericht T1e – Messsatz und Vergleich

Stand 12.12.2026 · Lokal umgesetzt und mit Testagenten geprüft

- Der feste Messsatz enthält zehn Aufträge aus fünf Spezies-Gruppen mit verschiedenen Klangrichtungen. Der Lauf erzeugt Text und Komposition nacheinander. Er startet keine Vertonung und schreibt nichts in Serienablage oder Auftragsbuch.
- Die Messung erfasst Gesangsregie, Stimm-Tag-Konflikte, Floskeln, Reimdichte je Abschnitt, Silbenstreuung, Wiederkehr der Hook, Ähnlichkeit zu früheren Songs, Klangrezept- und Stimmungsvielfalt, Textprüfer-Urteil und Faktenmängel. Reim und Hook werden wie vom Nutzer gewählt als Abstand zu Zielbereichen je Songtyp gewertet. Reime und Silben sind regelbasierte Näherungen für deutsche Liedtexte.
- Ausgangsstand und Kandidat werden in training/laeufe abgelegt. Der Vergleich benutzt den zuletzt vom Nutzer abgenommenen Stand, dieselbe Messkonfiguration und dieselben Songreferenzen. TR07 weist verschlechterte Kandidaten zurück und stellt eine gesicherte Teständerung wieder her. Ein unverändert passender Kandidat wird erst durch ausdrückliche Nutzerabnahme für die Serie verwendbar. Die Serie verwendet dann gemessene Beispielblöcke aus dem passendsten Profil.
- Eine laufende oder noch nicht aus dem Prozess beendete pausierte Serie ergibt TR08. TR06 stoppt bei fehlenden Agenten, belegter Modell-Engine oder fehlender RAM-Reserve. Der konservative Vorabcheck reserviert 6 GiB zusätzlich zur Größe des größten vorhandenen Modells.

## Nachweise

- `OpenWebUI/app/.venv/Scripts/python.exe -X utf8 NEXUS/tests/training_t1e_test.py` lief mit 10/10. Kennzahlen wurden für bekannte Text- und Kompositionsantworten nachgerechnet. Getestet wurden Rollback, fehlende Abnahme, Verfälschung eines abgenommenen Laufs, aktive Serie, fehlender Agent und RAM-Stopp. T1c lief erneut mit 10/10.
- Die vorgegebene Regression ist nach gezielter Wiederholung des inzwischen erweiterten Rezeptwissens-Tests grün. songserie 48/48, songserie_s1b 80/80, songserie_s4 46/46, agentennetz 47/47, komponist_wissen 21/21, nachtbetrieb 14/14, ap0205_team 6/6, genre_bibliothek 19/19.
- Der Rezeptwissen-Test bestätigte den unveränderten Inhalt der Original-Wissensbank während des Laufs. Parallel wurden die Klangbausteine und ihre eigenen Tests außerhalb von T1e weiterentwickelt. T1e hat keine Wissensbankdatei verändert.

## Live-Status und Befehle

- Prüfung `OpenWebUI/app/.venv/Scripts/python.exe -X utf8 NEXUS/training/messlauf.py pruefen`. TR06 meldete 13,9 GiB freie Reserve bei einer konservativen Grenze von 24,8 GiB. Dabei wurde kein Modell geladen.
- `messlauf.py basis` erfasst den Ausgangsstand bei ausreichendem Speicher. Erst nach Nutzerabnahme dieses Stands wird `messlauf.py vergleich` verwendet. Es existieren noch keine echten Messergebnisse und keine Freigabe für reguläre Songs.
