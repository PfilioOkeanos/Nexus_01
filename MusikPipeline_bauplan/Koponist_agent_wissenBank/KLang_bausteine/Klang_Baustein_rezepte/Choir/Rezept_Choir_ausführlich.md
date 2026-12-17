# KLANGREZEPT KR-0146 – CHOIR

## 01. Allgemeine Definition

**Klangart:** Choir  
**Kategorie:** Bläser, Stimmen und Raum  
**Übergeordnete Funktion:** Mehrstimmige Chorfläche  
**Gegenstück:** Whisper  
**Kombinierbare Klangarten:** Piano, String Ensemble

Vokale mehrerer Register angleichen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Gospel, Filmmusik. Mehrstimmige Chorfläche. Die Figur zunächst ohne String Ensemble prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Vokale mehrerer Register angleichen. Mit Chor (SF2 GeneralUser GS 0:52 Concert Choir) beginnen. Chor Oohs (SF2 GeneralUser GS 0:53 Voice Oohs) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 4 Takte. Grundton und Quinte halten, Terz ab dem zweiten Takt ergänzen.

## 05. Verlaufskurven

Vom leisen O zum offenen A im Refrain überblenden. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Chor (SF2 GeneralUser GS 0:52 Concert Choir). Zweite Farbe: Chor Oohs (SF2 GeneralUser GS 0:53 Voice Oohs). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Grundton und Quinte halten, Terz ab dem zweiten Takt ergänzen. Vom leisen O zum offenen A im Refrain überblenden. Am Ende auf vokalausklang achten.

## 08. Frequenzverteilung

Prägender Bereich: 180 Hz–6 kHz. Register: An die Tonart anpassen. Beim Abhören zusammen mit Piano auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Bei solistischer Strophe erst zum Refrain einsetzen. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Erhaben

Grundton und Quinte halten, Terz ab dem zweiten Takt ergänzen. Vom leisen O zum offenen A im Refrain überblenden.

### Reduzierte Strophe

Vokale mehrerer Register angleichen. Nur die erste Schicht spielen und Whisper aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Vokalausklang. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Choir

Instrument: Chor (SF2 GeneralUser GS 0:52 Concert Choir)

Im Piano-Roll anlegen. Grundton und Quinte halten, Terz ab dem zweiten Takt ergänzen. Vom leisen O zum offenen A im Refrain überblenden.

### Spur 02 – Ergänzung

Instrument: Chor Oohs (SF2 GeneralUser GS 0:53 Voice Oohs)

Vokale mehrerer Register angleichen. Für echten Gesang eigene Takes als Audiospuren importieren. Die Instrumente dienen als Platzhalter.


### Andere Programme

**ACE-Step-Tags:** choir vocals, layered choir

- **ACE-Step:** Mit Gospel kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Vom leisen O zum offenen A im Refrain überblenden. Bei solistischer Strophe erst zum Refrain einsetzen.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(sin(2*PI*262*t)+sin(2*PI*262*1.26*t)+sin(2*PI*262*1.5*t))/3*exp(-3.000*t):s=44100:d=1.5" choir.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Gospel, Filmmusik gefragt ist, vokale mehrerer Register angleichen. Bei solistischer Strophe erst zum Refrain einsetzen.

**Songwriter:** Schreibe einen kurzen gemeinsamen Ruf mit offenem Vokal.

## 14. Qualitätskontrolle

Bleibt mehrstimmige chorfläche auch in Mono hörbar? Ist der Übergang zu Vokalausklang sauber? Mit und ohne Chor Oohs (SF2 GeneralUser GS 0:53 Voice Oohs) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Piano, String Ensemble festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Mehrstimmige Chorfläche. Schreibe einen kurzen gemeinsamen Ruf mit offenem Vokal.
