# Abschlussbericht T1f – A/B-Vergleich

Stand 12.12.2026 · Lokal umgesetzt und getestet

- Im Training-Tab erscheinen Aufgaben für Textfassungen aus Ausgangsstand und Messkandidat sowie für aktuelle und zuvor ersetzte Vertonungen. Texte und Audios stehen nebeneinander. Audio wird lokal und erst bei Wiedergabe gelesen. Beim Wechsel pausiert die jeweils andere Fassung.
- Nutzer können A, B oder beide schlecht wählen und einen Grund angeben. NEXUS/training/praeferenzen.jsonl speichert beide Fassungen, die Wahl, den Grund und die Nutzerherkunft. Textfassungen werden mit Text und Lauf-ID gespeichert. Audiofassungen werden mit lokalem Dateipfad und Versionsdaten referenziert. Audiodateien werden nicht kopiert.
- Bereits beantwortete oder geänderte Aufgaben lassen sich nicht erneut speichern. Der Server akzeptiert für Audio nur geprüfte Dateien unterhalb der Serienablage.

## Nachweise

- `OpenWebUI/app/.venv/Scripts/python.exe -X utf8 NEXUS/tests/training_t1f_test.py` lief mit 7/7. F1, beide schlecht, Eingabegrenzen, ungültige Quelle, veraltete Fassung, parallele Entscheidung, Dateifehler, fremder Audiopfad und HTTP-Range wurden geprüft.
- Alle 61 T1-Bausteintests der umgesetzten Stufen sind grün. Pflichtregression 281/281. songserie 48/48, songserie_s1b 80/80, songserie_s4 46/46, agentennetz 47/47, komponist_wissen 21/21, nachtbetrieb 14/14, ap0205_team 6/6, genre_bibliothek 19/19.
- 284 Originaldateien der Wissensbank außerhalb von _gelernt waren vor und nach den T1-Tests bitgleich. Testdateien und Testpräferenzen lagen temporär. Es wurden weder Modelle noch Audiodateien erzeugt.

## Offen

Der A/B-Dialog ist auf Port 8790 erst nach Neustart des noch alten HUD-Dienstes erreichbar. Textpaare aus echten Messläufen stehen nach dem ersten lokalen Vorher/Nachher-Lauf zur Verfügung. Die Audio-Funktion wurde isoliert über den lokalen HTTP-Endpunkt geprüft.
