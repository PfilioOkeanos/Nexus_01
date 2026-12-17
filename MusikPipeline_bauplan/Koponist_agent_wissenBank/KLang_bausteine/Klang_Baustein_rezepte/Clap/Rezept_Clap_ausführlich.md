# KLANGREZEPT KR-0130 – CLAP

## 01. Allgemeine Definition

**Klangart:** Clap  
**Kategorie:** Schlagzeug und Grooves  
**Übergeordnete Funktion:** Backbeat aus gestaffeltem Klatschen  
**Gegenstück:** Rimshot  
**Kombinierbare Klangarten:** Kick, Snare

Trockenes Klatschen mittig setzen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Pop, House. Backbeat aus gestaffeltem Klatschen. Die Figur zunächst ohne Snare prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Trockenes Klatschen mittig setzen. Mit Clap (Kicker Clap) beginnen. Snare (Kicker SnareLong) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 85 ms. 2 und 4, zweite Lage 14 ms später.

## 05. Verlaufskurven

Hall erst im Refrain öffnen. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Clap (Kicker Clap). Zweite Farbe: Snare (Kicker SnareLong). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

2 und 4, zweite Lage 14 ms später. Hall erst im Refrain öffnen. Am Ende auf nächster backbeat achten.

## 08. Frequenzverteilung

Prägender Bereich: 2–5 kHz. Register: Unbestimmt. Beim Abhören zusammen mit Kick auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Bei dichter Snare nur den hellen Anteil zumischen. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Euphorisch

2 und 4, zweite Lage 14 ms später. Hall erst im Refrain öffnen.

### Reduzierte Strophe

Trockenes Klatschen mittig setzen. Nur die erste Schicht spielen und Rimshot aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Nächster Backbeat. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Clap

Instrument: Clap (Kicker Clap)

Im Beat/Bassline-Editor anlegen. 2 und 4, zweite Lage 14 ms später. Hall erst im Refrain öffnen.

### Spur 02 – Ergänzung

Instrument: Snare (Kicker SnareLong)

Trockenes Klatschen mittig setzen. Die zweite Spur nur an den markierten Akzenten dazuschalten.


### Andere Programme

**ACE-Step-Tags:** hand claps, layered claps

- **ACE-Step:** Mit Pop kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Hall erst im Refrain öffnen. Bei dichter Snare nur den hellen Anteil zumischen.
- **ffmpeg:** Synthetische Hörprobe für die Hüllkurve, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(2*random(0)-1)*sin(2*PI*2500*t)*exp(-35.294*t):s=44100:d=1.5" clap.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Pop, House gefragt ist, trockenes Klatschen mittig setzen. Bei dichter Snare nur den hellen Anteil zumischen.

**Songwriter:** Betone das letzte Wort vor dem Klatschen.

## 14. Qualitätskontrolle

Bleibt backbeat aus gestaffeltem klatschen auch in Mono hörbar? Ist der Übergang zu Nächster Backbeat sauber? Mit und ohne Snare (Kicker SnareLong) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Kick, Snare festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Backbeat aus gestaffeltem Klatschen. Betone das letzte Wort vor dem Klatschen.
