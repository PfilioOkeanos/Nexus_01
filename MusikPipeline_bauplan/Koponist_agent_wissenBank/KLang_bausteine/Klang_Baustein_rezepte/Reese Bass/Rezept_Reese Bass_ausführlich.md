# KLANGREZEPT KR-0138 – REESE BASS

## 01. Allgemeine Definition

**Klangart:** Reese Bass  
**Kategorie:** Bass und Begleitung  
**Übergeordnete Funktion:** Schwebender breiter Bass  
**Gegenstück:** Sub Bass  
**Kombinierbare Klangarten:** Breakbeat, Filter Sweep

Schwebung oberhalb des Subbasses aufbauen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Drum and Bass, Dubstep. Schwebender breiter Bass. Die Figur zunächst ohne Filter Sweep prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Schwebung oberhalb des Subbasses aufbauen. Mit Reese-Bass (TripleOscillator DirtyReece) beginnen. Sinus-Sub-Bass (TripleOscillator Sinus) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 1 Takt. Grundton zwei Schläge halten, danach eine Quinte tiefer.

## 05. Verlaufskurven

Zwei Sägezähne um je 6 Cent gegeneinander verstimmen. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Reese-Bass (TripleOscillator DirtyReece). Zweite Farbe: Sinus-Sub-Bass (TripleOscillator Sinus). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Grundton zwei Schläge halten, danach eine Quinte tiefer. Zwei Sägezähne um je 6 Cent gegeneinander verstimmen. Am Ende auf grundton achten.

## 08. Frequenzverteilung

Prägender Bereich: 55–350 Hz. Register: Bassregister. Beim Abhören zusammen mit Breakbeat auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte. Unter 100 Hz eine einzelne zentrierte Stimme verwenden. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Bedrohlich

Grundton zwei Schläge halten, danach eine Quinte tiefer. Zwei Sägezähne um je 6 Cent gegeneinander verstimmen.

### Reduzierte Strophe

Schwebung oberhalb des Subbasses aufbauen. Nur die erste Schicht spielen und Sub Bass aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Grundton. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Reese Bass

Instrument: Reese-Bass (TripleOscillator DirtyReece)

Im Piano-Roll anlegen. Grundton zwei Schläge halten, danach eine Quinte tiefer. Zwei Sägezähne um je 6 Cent gegeneinander verstimmen.

### Spur 02 – Ergänzung

Instrument: Sinus-Sub-Bass (TripleOscillator Sinus)

Schwebung oberhalb des Subbasses aufbauen. Die zweite Spur nur an den markierten Akzenten dazuschalten.


### Andere Programme

**ACE-Step-Tags:** detuned bass, rolling reese

- **ACE-Step:** Mit Drum and Bass kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Zwei Sägezähne um je 6 Cent gegeneinander verstimmen. Unter 100 Hz eine einzelne zentrierte Stimme verwenden.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(sin(2*PI*73*t)+sin(2*PI*73*1.007*t))/2*exp(-3.000*t):s=44100:d=1.5" reese_bass.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Drum and Bass, Dubstep gefragt ist, schwebung oberhalb des Subbasses aufbauen. Unter 100 Hz eine einzelne zentrierte Stimme verwenden.

**Songwriter:** Setze lange dunkle Vokale über die gehaltenen Töne.

## 14. Qualitätskontrolle

Bleibt schwebender breiter bass auch in Mono hörbar? Ist der Übergang zu Grundton sauber? Mit und ohne Sinus-Sub-Bass (TripleOscillator Sinus) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Breakbeat, Filter Sweep festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Schwebender breiter Bass. Setze lange dunkle Vokale über die gehaltenen Töne.
