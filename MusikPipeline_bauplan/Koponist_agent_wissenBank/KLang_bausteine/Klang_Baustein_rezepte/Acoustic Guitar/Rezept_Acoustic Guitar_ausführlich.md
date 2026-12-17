# KLANGREZEPT KR-0141 – ACOUSTIC GUITAR

## 01. Allgemeine Definition

**Klangart:** Acoustic Guitar  
**Kategorie:** Bass und Begleitung  
**Übergeordnete Funktion:** Offene Akkorde im Anschlag  
**Gegenstück:** Electric Guitar  
**Kombinierbare Klangarten:** Shaker, Electric Bass

Saiten eines Akkords nacheinander anschlagen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Folk, Pop. Offene Akkorde im Anschlag. Die Figur zunächst ohne Electric Bass prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Saiten eines Akkords nacheinander anschlagen. Mit Westerngitarre (SF2 GeneralUser GS 0:25 Steel Guitar) beginnen. Konzertgitarre (SF2 GeneralUser GS 0:24 Nylon Guitar) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 2 Takte. Abschlag auf 1 und 3, Aufschlag auf 2-und und 4-und.

## 05. Verlaufskurven

Akkordtöne je 12 ms versetzen, Aufschlag in Gegenrichtung. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Westerngitarre (SF2 GeneralUser GS 0:25 Steel Guitar). Zweite Farbe: Konzertgitarre (SF2 GeneralUser GS 0:24 Nylon Guitar). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Abschlag auf 1 und 3, Aufschlag auf 2-und und 4-und. Akkordtöne je 12 ms versetzen, Aufschlag in Gegenrichtung. Am Ende auf gedämpfte saiten achten.

## 08. Frequenzverteilung

Prägender Bereich: 150 Hz–8 kHz. Register: An die Tonart anpassen. Beim Abhören zusammen mit Shaker auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Bei erzählender Strophe Aufschläge nur in den Atempausen setzen. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Nostalgisch

Abschlag auf 1 und 3, Aufschlag auf 2-und und 4-und. Akkordtöne je 12 ms versetzen, Aufschlag in Gegenrichtung.

### Reduzierte Strophe

Saiten eines Akkords nacheinander anschlagen. Nur die erste Schicht spielen und Electric Guitar aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Gedämpfte Saiten. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Acoustic Guitar

Instrument: Westerngitarre (SF2 GeneralUser GS 0:25 Steel Guitar)

Im Piano-Roll anlegen. Abschlag auf 1 und 3, Aufschlag auf 2-und und 4-und. Akkordtöne je 12 ms versetzen, Aufschlag in Gegenrichtung.

### Spur 02 – Ergänzung

Instrument: Konzertgitarre (SF2 GeneralUser GS 0:24 Nylon Guitar)

Saiten eines Akkords nacheinander anschlagen. Die zweite Spur nur an den markierten Akzenten dazuschalten.


### Andere Programme

**ACE-Step-Tags:** acoustic strumming, warm acoustic guitar

- **ACE-Step:** Mit Folk kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Akkordtöne je 12 ms versetzen, Aufschlag in Gegenrichtung. Bei erzählender Strophe Aufschläge nur in den Atempausen setzen.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(sin(2*PI*196*t)+sin(2*PI*196*1.26*t)+sin(2*PI*196*1.5*t))/3*exp(-3.000*t):s=44100:d=1.5" acoustic_guitar.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Folk, Pop gefragt ist, saiten eines Akkords nacheinander anschlagen. Bei erzählender Strophe Aufschläge nur in den Atempausen setzen.

**Songwriter:** Wechsle erzählende Zeilen mit einer kurzen Antwort.

## 14. Qualitätskontrolle

Bleibt offene akkorde im anschlag auch in Mono hörbar? Ist der Übergang zu Gedämpfte Saiten sauber? Mit und ohne Konzertgitarre (SF2 GeneralUser GS 0:24 Nylon Guitar) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Shaker, Electric Bass festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Offene Akkorde im Anschlag. Wechsle erzählende Zeilen mit einer kurzen Antwort.
