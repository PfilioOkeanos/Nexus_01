# KLANGREZEPT KR-0144 – STRING ENSEMBLE

## 01. Allgemeine Definition

**Klangart:** String Ensemble  
**Kategorie:** Bass und Begleitung  
**Übergeordnete Funktion:** Gehaltene mehrstimmige Streicher  
**Gegenstück:** Spiccato  
**Kombinierbare Klangarten:** Piano, Choir

Stimmen mit kurzen Überlappungen verbinden. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Filmmusik, Pop. Gehaltene mehrstimmige Streicher. Die Figur zunächst ohne Choir prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Stimmen mit kurzen Überlappungen verbinden. Mit Streicher getragen (SF2 GeneralUser GS 0:49 Slow Strings) beginnen. Cello (SF2 GeneralUser GS 0:42 Cello) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 4 Takte. Cello hält den Grundton, Oberstimmen wechseln in kleinen Schritten.

## 05. Verlaufskurven

Über zwei Takte anschwellen und vor der nächsten Zeile absenken. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Streicher getragen (SF2 GeneralUser GS 0:49 Slow Strings). Zweite Farbe: Cello (SF2 GeneralUser GS 0:42 Cello). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Cello hält den Grundton, Oberstimmen wechseln in kleinen Schritten. Über zwei Takte anschwellen und vor der nächsten Zeile absenken. Am Ende auf auflösung in den zielakkord achten.

## 08. Frequenzverteilung

Prägender Bereich: 130 Hz–8 kHz. Register: An die Tonart anpassen. Beim Abhören zusammen mit Piano auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Bei dichter Mitte auf offene Quinten ausweichen. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Erhaben

Cello hält den Grundton, Oberstimmen wechseln in kleinen Schritten. Über zwei Takte anschwellen und vor der nächsten Zeile absenken.

### Reduzierte Strophe

Stimmen mit kurzen Überlappungen verbinden. Nur die erste Schicht spielen und Spiccato aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Auflösung in den Zielakkord. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – String Ensemble

Instrument: Streicher getragen (SF2 GeneralUser GS 0:49 Slow Strings)

Im Piano-Roll anlegen. Cello hält den Grundton, Oberstimmen wechseln in kleinen Schritten. Über zwei Takte anschwellen und vor der nächsten Zeile absenken.

### Spur 02 – Ergänzung

Instrument: Cello (SF2 GeneralUser GS 0:42 Cello)

Stimmen mit kurzen Überlappungen verbinden. Die zweite Spur nur an den markierten Akzenten dazuschalten.


### Andere Programme

**ACE-Step-Tags:** orchestral strings, lush strings

- **ACE-Step:** Mit Filmmusik kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Über zwei Takte anschwellen und vor der nächsten Zeile absenken. Bei dichter Mitte auf offene Quinten ausweichen.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(sin(2*PI*294*t)+sin(2*PI*294*1.26*t)+sin(2*PI*294*1.5*t))/3*exp(-3.000*t):s=44100:d=1.5" string_ensemble.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Filmmusik, Pop gefragt ist, stimmen mit kurzen Überlappungen verbinden. Bei dichter Mitte auf offene Quinten ausweichen.

**Songwriter:** Ziehe den letzten Vokal einer Refrainzeile über zwei Schläge.

## 14. Qualitätskontrolle

Bleibt gehaltene mehrstimmige streicher auch in Mono hörbar? Ist der Übergang zu Auflösung in den Zielakkord sauber? Mit und ohne Cello (SF2 GeneralUser GS 0:42 Cello) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Piano, Choir festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Gehaltene mehrstimmige Streicher. Ziehe den letzten Vokal einer Refrainzeile über zwei Schläge.
