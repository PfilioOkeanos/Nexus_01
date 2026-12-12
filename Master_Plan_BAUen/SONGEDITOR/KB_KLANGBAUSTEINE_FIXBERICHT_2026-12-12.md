# Fixbericht KB – Klangbausteine (12.12.2026)

| Nr. | Befund | Ursache | Behebung | Nachweis |
|---|---|---|---|---|
| F1 | Baustein-Block wurde bei 6000 Zeichen abgeschnitten, letzte Gruppe fehlte | Kurzliste enthielt zusätzlich „→ Endpunkt“ | Endpunkt aus der Kurzliste entfernt (steht in der Datei), Reihenfolge wie in der Liste | Block 5336 Zeichen, W17 alle 111 Namen |
| F2 | Prüflauf meldete KB03 „mandolin_ersatz“ bei Tremolo | Platzhalter ohne Katalogeintrag (LMMS-SoundFont hat keine Mandoline) | durch Bratsche ersetzt | Prüflauf ok, 0 Fehler |
| F3 | 25 Katalog-Instrumente kamen in keinem Baustein vor | Zuordnung zu knapp | je einem passenden Baustein zugeordnet (z. B. Akkordeon → Tremolo, Kathedralorgel → Pedal Tone) | 194 von 194 genutzt |
| F4 | W5 erwartete Gesamtlänge ≤ 9000 | bewusste Änderung: Bausteinblock hängt hinter dem Rezeptteil | W5 prüft den Rezeptteil ≤ 9000, Block getrennt in W17 | 21/21 |
| F5 | Ein Lauf von songserie_s4 mit 45/46, die Wiederholung mit 46/46 | wahrscheinlich gleichzeitige Änderung von Pipe und Serie durch Codex (09:50) | keine Korrektur nötig; nach dem Abschluss von T1a erneut prüfen | offen, beobachten |
