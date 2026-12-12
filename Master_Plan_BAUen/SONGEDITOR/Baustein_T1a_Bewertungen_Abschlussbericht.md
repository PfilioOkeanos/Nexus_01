# Abschlussbericht T1a – Songbewertungen

Stand 12.12.2026 · Lokal umgesetzt und getestet

## Umsetzung

- Das HUD erfasst Gesamtnote, sechs optionale Aspektnoten, Freitext sowie gut/schlecht mit Begründung je ausgewählter Liedzeile. Der Server liest die Liedzeile aus der aktuellen Fassung und prüft die Versionskennung.
- Für Open WebUI ist im Werkzeug NEXUS-Steuerung der strukturierte Chatweg eingerichtet. Beispiel für eine Nutzernachricht:

  ```text
  Songbewertung: {"name":"Aeromorphen","aspekte":{"text":4,"klang":2},"freitext":"Der Übergang setzt zu abrupt ein."}
  ```

- Beide Wege schreiben denselben JSONL-Datensatz in den Songordner und in NEXUS/training/bewertungen.jsonl. Der zusätzliche Serienknopf hält Lernbuch und Neuproduktion als ausdrückliche Aktion verfügbar. Der bisherige unstrukturierte Chatweg behält sein Verhalten.
- Neue Seriensongs erfassen je Agent die Modellkennung und SHA-256 des letzten erfolgreich verarbeiteten Agentenauftrags. Historische Herkunft bleibt null, wenn kein Nachweis vorliegt. Eine neu vertonte Nutzerbearbeitung behält die Herkunft der Vorlage und wird gekennzeichnet.
- TR01 meldet ungültige Daten, TR02 einen fehlenden oder geänderten Song, TR03 einen Schreibfehler. Beide Anhänge werden bei einem Fehler zurückgenommen. Ein lokales Journal erlaubt die Wiederherstellung beim nächsten Schreibversuch nach einem Prozessabbruch.

## Nachweise

- `OpenWebUI/app/.venv/Scripts/python.exe -X utf8 NEXUS/tests/training_t1a_test.py` lief mit 12/12. Unter anderem geprüft wurden beide Dateikopien, vorgetäuschte Herkunft, kanonische Zeilen, 1000/1001 Zeichen, Noten 0/6, gleichzeitige Einträge, unzulässige Pfade, eine unterbrochene Transaktion und fremde HTTP-Herkunft.
- Regression 276/276. songserie 48/48, songserie_s1b 80/80, songserie_s4 46/46, agentennetz 47/47, komponist_wissen 16/16, nachtbetrieb 14/14, ap0205_team 6/6, genre_bibliothek 19/19 in der vorhandenen Werkzeuge-Umgebung.
- Über SHA-256 wurden 167 Dateien der Original-Wissensbank ohne Abweichung verglichen. Schlüsselmuster wurden mit synthetischen Testdaten abgefangen. Bewertungstests liefen in temporärer Ablage. Keine echten Nutzerbewertungen erzeugt und keine Modelle geladen.
- Python und JavaScript auf Syntax geprüft. HTTP und Chatlogik mit isoliertem Seriensong getestet. Der lokale Leser öffnete einen vorhandenen Seriensong. Die Werkzeugänderung in Open WebUI wurde per Rücklesen verifiziert.

## Offen

Der laufende HUD-Dienst auf Port 8790 verwendet noch den vorherigen Python-Prozess. Die automatische Ausführungsprüfung blockierte das Beenden dieses Prozesses. Die neue Bewertungsseite braucht einen Neustart des HUD-Dienstes. Der Endpunkt wurde in einem isolierten lokalen HTTP-Test geprüft. Ein durch den Benutzer ausgelöster Live-Chat-Test mit echter Bewertung steht aus.
