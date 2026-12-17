# KLANGREZEPT KR-0147 – BACKING VOCALS

## 01. Allgemeine Definition

**Klangart:** Backing Vocals  
**Kategorie:** Bläser, Stimmen und Raum  
**Übergeordnete Funktion:** Gesungene Antwort hinter der Hauptstimme  
**Gegenstück:** Vocal Double  
**Kombinierbare Klangarten:** Choir, Piano

Antworten hinter der Hauptstimme staffeln. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Pop, Soul. Gesungene Antwort hinter der Hauptstimme. Die Figur zunächst ohne Piano prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Antworten hinter der Hauptstimme staffeln. Mit Chor Oohs (SF2 GeneralUser GS 0:53 Voice Oohs) beginnen. Solo-Vox (SF2 GeneralUser GS 0:85 Solo Vox) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 1 Takt. Letzte zwei Wörter im zweiten Durchgang eine Terz höher beantworten.

## 05. Verlaufskurven

Antwort 6 dB leiser als die Hauptstimme beginnen. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Chor Oohs (SF2 GeneralUser GS 0:53 Voice Oohs). Zweite Farbe: Solo-Vox (SF2 GeneralUser GS 0:85 Solo Vox). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Letzte zwei Wörter im zweiten Durchgang eine Terz höher beantworten. Antwort 6 dB leiser als die Hauptstimme beginnen. Am Ende auf einsatz der hauptstimme achten.

## 08. Frequenzverteilung

Prägender Bereich: 220 Hz–7 kHz. Register: An die Tonart anpassen. Beim Abhören zusammen mit Choir auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Wenn der Text undeutlich wird, nur das Schlusswort wiederholen. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Hoffnungsvoll

Letzte zwei Wörter im zweiten Durchgang eine Terz höher beantworten. Antwort 6 dB leiser als die Hauptstimme beginnen.

### Reduzierte Strophe

Antworten hinter der Hauptstimme staffeln. Nur die erste Schicht spielen und Vocal Double aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Einsatz der Hauptstimme. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Backing Vocals

Instrument: Chor Oohs (SF2 GeneralUser GS 0:53 Voice Oohs)

Im Piano-Roll anlegen. Letzte zwei Wörter im zweiten Durchgang eine Terz höher beantworten. Antwort 6 dB leiser als die Hauptstimme beginnen.

### Spur 02 – Ergänzung

Instrument: Solo-Vox (SF2 GeneralUser GS 0:85 Solo Vox)

Antworten hinter der Hauptstimme staffeln. Für echten Gesang eigene Takes als Audiospuren importieren. Die Instrumente dienen als Platzhalter.


### Andere Programme

**ACE-Step-Tags:** vocal harmonies, background vocals

- **ACE-Step:** Mit Pop kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Antwort 6 dB leiser als die Hauptstimme beginnen. Wenn der Text undeutlich wird, nur das Schlusswort wiederholen.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(sin(2*PI*330*t)+sin(2*PI*330*1.007*t))/2*exp(-3.000*t):s=44100:d=1.5" backing_vocals.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Pop, Soul gefragt ist, antworten hinter der Hauptstimme staffeln. Wenn der Text undeutlich wird, nur das Schlusswort wiederholen.

**Songwriter:** Wähle ein leicht wiederholbares Schlusswort.

## 14. Qualitätskontrolle

Bleibt gesungene antwort hinter der hauptstimme auch in Mono hörbar? Ist der Übergang zu Einsatz der Hauptstimme sauber? Mit und ohne Solo-Vox (SF2 GeneralUser GS 0:85 Solo Vox) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Choir, Piano festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Gesungene Antwort hinter der Hauptstimme. Wähle ein leicht wiederholbares Schlusswort.
