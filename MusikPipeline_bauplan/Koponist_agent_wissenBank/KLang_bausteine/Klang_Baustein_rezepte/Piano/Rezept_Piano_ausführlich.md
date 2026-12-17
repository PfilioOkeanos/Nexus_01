# KLANGREZEPT KR-0143 – PIANO

## 01. Allgemeine Definition

**Klangart:** Piano  
**Kategorie:** Bass und Begleitung  
**Übergeordnete Funktion:** Klavierakkorde als harmonischer Anker  
**Gegenstück:** Pad  
**Kombinierbare Klangarten:** String Ensemble, Choir

Anschlagstärke je Hand getrennt formen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Ballade, Pop. Klavierakkorde als harmonischer Anker. Die Figur zunächst ohne Choir prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Anschlagstärke je Hand getrennt formen. Mit Konzertflügel (SF2 GeneralUser GS 0:0 Grand Piano) beginnen. E-Piano (SF2 GeneralUser GS 0:4 Tine Electric Piano) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 2 Takte. Linke Hand Grundton auf 1, rechte Hand Terz und Quinte auf 2 und 4.

## 05. Verlaufskurven

Pedal bei jedem Harmoniewechsel lösen. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Konzertflügel (SF2 GeneralUser GS 0:0 Grand Piano). Zweite Farbe: E-Piano (SF2 GeneralUser GS 0:4 Tine Electric Piano). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Linke Hand Grundton auf 1, rechte Hand Terz und Quinte auf 2 und 4. Pedal bei jedem Harmoniewechsel lösen. Am Ende auf pedalwechsel achten.

## 08. Frequenzverteilung

Prägender Bereich: 110 Hz–6 kHz. Register: An die Tonart anpassen. Beim Abhören zusammen mit String Ensemble auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Bei leiser Stimme die Oberstimme unter die Gesangsmelodie legen. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Melancholisch

Linke Hand Grundton auf 1, rechte Hand Terz und Quinte auf 2 und 4. Pedal bei jedem Harmoniewechsel lösen.

### Reduzierte Strophe

Anschlagstärke je Hand getrennt formen. Nur die erste Schicht spielen und Pad aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Pedalwechsel. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Piano

Instrument: Konzertflügel (SF2 GeneralUser GS 0:0 Grand Piano)

Im Piano-Roll anlegen. Linke Hand Grundton auf 1, rechte Hand Terz und Quinte auf 2 und 4. Pedal bei jedem Harmoniewechsel lösen.

### Spur 02 – Ergänzung

Instrument: E-Piano (SF2 GeneralUser GS 0:4 Tine Electric Piano)

Anschlagstärke je Hand getrennt formen. Die zweite Spur nur an den markierten Akzenten dazuschalten.


### Andere Programme

**ACE-Step-Tags:** grand piano, gentle piano chords

- **ACE-Step:** Mit Ballade kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Pedal bei jedem Harmoniewechsel lösen. Bei leiser Stimme die Oberstimme unter die Gesangsmelodie legen.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(sin(2*PI*220*t)+sin(2*PI*220*1.26*t)+sin(2*PI*220*1.5*t))/3*exp(-3.000*t):s=44100:d=1.5" piano.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Ballade, Pop gefragt ist, anschlagstärke je Hand getrennt formen. Bei leiser Stimme die Oberstimme unter die Gesangsmelodie legen.

**Songwriter:** Lass die letzte Silbe über dem Akkordwechsel stehen.

## 14. Qualitätskontrolle

Bleibt klavierakkorde als harmonischer anker auch in Mono hörbar? Ist der Übergang zu Pedalwechsel sauber? Mit und ohne E-Piano (SF2 GeneralUser GS 0:4 Tine Electric Piano) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit String Ensemble, Choir festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Klavierakkorde als harmonischer Anker. Lass die letzte Silbe über dem Akkordwechsel stehen.
