# KLANGREZEPT KR-0135 – TOM FILL

## 01. Allgemeine Definition

**Klangart:** Tom Fill  
**Kategorie:** Schlagzeug und Grooves  
**Übergeordnete Funktion:** Trommelfolge zum Abschnittswechsel  
**Gegenstück:** Sudden Silence  
**Kombinierbare Klangarten:** Crash, Kick

Trommeln abwärts stimmen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Rock, Pop. Trommelfolge zum Abschnittswechsel. Die Figur zunächst ohne Kick prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Trommeln abwärts stimmen. Mit Melodische Toms (SF2 GeneralUser GS 0:117 Melodic Tom) beginnen. Taiko (SF2 GeneralUser GS 0:116 Taiko Drum) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 250 ms. Letzte vier Achtel vor der Eins, hoch nach tief.

## 05. Verlaufskurven

Jede Note etwas kräftiger spielen. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Melodische Toms (SF2 GeneralUser GS 0:117 Melodic Tom). Zweite Farbe: Taiko (SF2 GeneralUser GS 0:116 Taiko Drum). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Letzte vier Achtel vor der Eins, hoch nach tief. Jede Note etwas kräftiger spielen. Am Ende auf eins im folgetakt achten.

## 08. Frequenzverteilung

Prägender Bereich: 90–240 Hz. Register: Bassregister. Beim Abhören zusammen mit Crash auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Vor leisem Einsatz die letzte Trommel auslassen. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Dramatisch

Letzte vier Achtel vor der Eins, hoch nach tief. Jede Note etwas kräftiger spielen.

### Reduzierte Strophe

Trommeln abwärts stimmen. Nur die erste Schicht spielen und Sudden Silence aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Eins im Folgetakt. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Tom Fill

Instrument: Melodische Toms (SF2 GeneralUser GS 0:117 Melodic Tom)

Im Beat/Bassline-Editor anlegen. Letzte vier Achtel vor der Eins, hoch nach tief. Jede Note etwas kräftiger spielen.

### Spur 02 – Ergänzung

Instrument: Taiko (SF2 GeneralUser GS 0:116 Taiko Drum)

Trommeln abwärts stimmen. Die zweite Spur nur an den markierten Akzenten dazuschalten.


### Andere Programme

**ACE-Step-Tags:** rolling toms, tom drum fill

- **ACE-Step:** Mit Rock kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Jede Note etwas kräftiger spielen. Vor leisem Einsatz die letzte Trommel auslassen.
- **ffmpeg:** Synthetische Hörprobe für die Hüllkurve, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*sin(2*PI*156*t)*exp(-12.000*t):s=44100:d=1.5" tom_fill.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Rock, Pop gefragt ist, trommeln abwärts stimmen. Vor leisem Einsatz die letzte Trommel auslassen.

**Songwriter:** Beende die Zeile zwei Schläge vor dem Refrain.

## 14. Qualitätskontrolle

Bleibt trommelfolge zum abschnittswechsel auch in Mono hörbar? Ist der Übergang zu Eins im Folgetakt sauber? Mit und ohne Taiko (SF2 GeneralUser GS 0:116 Taiko Drum) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Crash, Kick festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Trommelfolge zum Abschnittswechsel. Beende die Zeile zwei Schläge vor dem Refrain.
