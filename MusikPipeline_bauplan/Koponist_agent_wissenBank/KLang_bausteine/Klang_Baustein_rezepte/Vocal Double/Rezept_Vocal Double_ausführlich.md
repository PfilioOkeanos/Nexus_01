# KLANGREZEPT KR-0148 – VOCAL DOUBLE

## 01. Allgemeine Definition

**Klangart:** Vocal Double  
**Kategorie:** Bläser, Stimmen und Raum  
**Übergeordnete Funktion:** Zweite Aufnahme für eine kräftige Hauptstimme  
**Gegenstück:** Backing Vocals  
**Kombinierbare Klangarten:** Clap, 808 Bass

Zwei eigenständige Takes synchronisieren. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Rap, Pop. Zweite Aufnahme für eine kräftige Hauptstimme. Die Figur zunächst ohne 808 Bass prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Zwei eigenständige Takes synchronisieren. Mit Solo-Vox (SF2 GeneralUser GS 0:85 Solo Vox) beginnen. Synth-Stimme (SF2 GeneralUser GS 0:54 Synth Voice) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 2 Takte. Nur die betonten Wörter der Hook zweimal einsingen.

## 05. Verlaufskurven

Zweite Aufnahme 8 dB tiefer mischen, Konsonanten angleichen. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Solo-Vox (SF2 GeneralUser GS 0:85 Solo Vox). Zweite Farbe: Synth-Stimme (SF2 GeneralUser GS 0:54 Synth Voice). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Nur die betonten Wörter der Hook zweimal einsingen. Zweite Aufnahme 8 dB tiefer mischen, Konsonanten angleichen. Am Ende auf gemeinsamer konsonant achten.

## 08. Frequenzverteilung

Prägender Bereich: 150 Hz–8 kHz. Register: An die Tonart anpassen. Beim Abhören zusammen mit Clap auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte. Falls die Konsonanten doppelt hörbar sind, die zweite Spur dort absenken. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Euphorisch

Nur die betonten Wörter der Hook zweimal einsingen. Zweite Aufnahme 8 dB tiefer mischen, Konsonanten angleichen.

### Reduzierte Strophe

Zwei eigenständige Takes synchronisieren. Nur die erste Schicht spielen und Backing Vocals aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Gemeinsamer Konsonant. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Vocal Double

Instrument: Solo-Vox (SF2 GeneralUser GS 0:85 Solo Vox)

Im Piano-Roll anlegen. Nur die betonten Wörter der Hook zweimal einsingen. Zweite Aufnahme 8 dB tiefer mischen, Konsonanten angleichen.

### Spur 02 – Ergänzung

Instrument: Synth-Stimme (SF2 GeneralUser GS 0:54 Synth Voice)

Zwei eigenständige Takes synchronisieren. Für echten Gesang eigene Takes als Audiospuren importieren. Die Instrumente dienen als Platzhalter.


### Andere Programme

**ACE-Step-Tags:** double tracked vocals, vocal doubling

- **ACE-Step:** Mit Rap kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Zweite Aufnahme 8 dB tiefer mischen, Konsonanten angleichen. Falls die Konsonanten doppelt hörbar sind, die zweite Spur dort absenken.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(sin(2*PI*247*t)+sin(2*PI*247*1.007*t))/2*exp(-3.000*t):s=44100:d=1.5" vocal_double.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Rap, Pop gefragt ist, zwei eigenständige Takes synchronisieren. Falls die Konsonanten doppelt hörbar sind, die zweite Spur dort absenken.

**Songwriter:** Halte die Hook rhythmisch klar und wiederhole dieselben Wörter.

## 14. Qualitätskontrolle

Bleibt zweite aufnahme für eine kräftige hauptstimme auch in Mono hörbar? Ist der Übergang zu Gemeinsamer Konsonant sauber? Mit und ohne Synth-Stimme (SF2 GeneralUser GS 0:54 Synth Voice) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Clap, 808 Bass festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Zweite Aufnahme für eine kräftige Hauptstimme. Halte die Hook rhythmisch klar und wiederhole dieselben Wörter.
