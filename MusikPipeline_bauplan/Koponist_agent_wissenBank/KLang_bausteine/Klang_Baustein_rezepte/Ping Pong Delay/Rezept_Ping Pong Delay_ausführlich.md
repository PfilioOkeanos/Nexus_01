# KLANGREZEPT KR-0149 – PING PONG DELAY

## 01. Allgemeine Definition

**Klangart:** Ping Pong Delay  
**Kategorie:** Bläser, Stimmen und Raum  
**Übergeordnete Funktion:** Wechselnde Echos im Stereobild  
**Gegenstück:** Sudden Silence  
**Kombinierbare Klangarten:** Vocal Chop, Pluck

Wiederholungen abwechselnd links und rechts setzen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Dub, Electro. Wechselnde Echos im Stereobild. Die Figur zunächst ohne Pluck prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Wiederholungen abwechselnd links und rechts setzen. Mit Echo-Synth (ZynAddSubFX Fantasy/Fade Down Echo) beginnen. E-Gitarre clean (SF2 GeneralUser GS 0:27 Clean Guitar) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 2 Takte. Bei 120 BPM links nach 375 ms, rechts nach 750 ms antworten.

## 05. Verlaufskurven

Jede Wiederholung um 6 dB absenken. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Echo-Synth (ZynAddSubFX Fantasy/Fade Down Echo). Zweite Farbe: E-Gitarre clean (SF2 GeneralUser GS 0:27 Clean Guitar). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Bei 120 BPM links nach 375 ms, rechts nach 750 ms antworten. Jede Wiederholung um 6 dB absenken. Am Ende auf verklingendes echo achten.

## 08. Frequenzverteilung

Prägender Bereich: 350 Hz–5 kHz. Register: An die Tonart anpassen. Beim Abhören zusammen mit Vocal Chop auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Links und rechts im Wechsel. Vor der nächsten Gesangszeile den Effekt ausblenden. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Geheimnisvoll

Bei 120 BPM links nach 375 ms, rechts nach 750 ms antworten. Jede Wiederholung um 6 dB absenken.

### Reduzierte Strophe

Wiederholungen abwechselnd links und rechts setzen. Nur die erste Schicht spielen und Sudden Silence aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Verklingendes Echo. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Ping Pong Delay

Instrument: Echo-Synth (ZynAddSubFX Fantasy/Fade Down Echo)

Im Piano-Roll anlegen. Bei 120 BPM links nach 375 ms, rechts nach 750 ms antworten. Jede Wiederholung um 6 dB absenken.

### Spur 02 – Ergänzung

Instrument: E-Gitarre clean (SF2 GeneralUser GS 0:27 Clean Guitar)

Wiederholungen abwechselnd links und rechts setzen. Die zweite Spur nur an den markierten Akzenten dazuschalten.
Für das Echo die Quelle kopieren, um 375 bzw. 750 ms verschieben und die Kopien getrennt nach links und rechts legen.

### Andere Programme

**ACE-Step-Tags:** stereo delay, alternating echoes

- **ACE-Step:** Mit Dub kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Jede Wiederholung um 6 dB absenken. Vor der nächsten Gesangszeile den Effekt ausblenden.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*sin(2*PI*440*t)*exp(-3.000*t)|0.24*sin(2*PI*440*t)*exp(-9*abs(t-0.375)):s=44100:d=1.5" ping_pong_delay.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Dub, Electro gefragt ist, wiederholungen abwechselnd links und rechts setzen. Vor der nächsten Gesangszeile den Effekt ausblenden.

**Songwriter:** Lass nach dem Schlüsselwort Platz für zwei Echos.

## 14. Qualitätskontrolle

Bleibt wechselnde echos im stereobild auch in Mono hörbar? Ist der Übergang zu Verklingendes Echo sauber? Mit und ohne E-Gitarre clean (SF2 GeneralUser GS 0:27 Clean Guitar) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Vocal Chop, Pluck festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Wechselnde Echos im Stereobild. Lass nach dem Schlüsselwort Platz für zwei Echos.
