# KLANGREZEPT KR-0145 – BRASS STAB

## 01. Allgemeine Definition

**Klangart:** Brass Stab  
**Kategorie:** Bläser, Stimmen und Raum  
**Übergeordnete Funktion:** Kurzer Bläserakkord als Antwort  
**Gegenstück:** String Ensemble  
**Kombinierbare Klangarten:** Electric Bass, Clap

Bläser gemeinsam ansetzen und lösen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Funk, Orchester. Kurzer Bläserakkord als Antwort. Die Figur zunächst ohne Clap prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Bläser gemeinsam ansetzen und lösen. Mit Blechbläser-Satz (SF2 GeneralUser GS 0:61 Brass Section) beginnen. Trompete (SF2 GeneralUser GS 0:56 Trumpet) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 160 ms. Akzente auf 2-und und 4, sofort gemeinsam lösen.

## 05. Verlaufskurven

Zweiten Akzent um 3 dB anheben. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Blechbläser-Satz (SF2 GeneralUser GS 0:61 Brass Section). Zweite Farbe: Trompete (SF2 GeneralUser GS 0:56 Trumpet). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Akzente auf 2-und und 4, sofort gemeinsam lösen. Zweiten Akzent um 3 dB anheben. Am Ende auf gemeinsamer schluss achten.

## 08. Frequenzverteilung

Prägender Bereich: 200 Hz–4 kHz. Register: An die Tonart anpassen. Beim Abhören zusammen mit Electric Bass auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Bei dominanter Hauptstimme erst nach dem Schlusswort einsetzen. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Heroisch

Akzente auf 2-und und 4, sofort gemeinsam lösen. Zweiten Akzent um 3 dB anheben.

### Reduzierte Strophe

Bläser gemeinsam ansetzen und lösen. Nur die erste Schicht spielen und String Ensemble aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Gemeinsamer Schluss. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Brass Stab

Instrument: Blechbläser-Satz (SF2 GeneralUser GS 0:61 Brass Section)

Im Piano-Roll anlegen. Akzente auf 2-und und 4, sofort gemeinsam lösen. Zweiten Akzent um 3 dB anheben.

### Spur 02 – Ergänzung

Instrument: Trompete (SF2 GeneralUser GS 0:56 Trumpet)

Bläser gemeinsam ansetzen und lösen. Die zweite Spur nur an den markierten Akzenten dazuschalten.


### Andere Programme

**ACE-Step-Tags:** brass hits, punchy horns

- **ACE-Step:** Mit Funk kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Zweiten Akzent um 3 dB anheben. Bei dominanter Hauptstimme erst nach dem Schlusswort einsetzen.
- **ffmpeg:** Synthetische Hörprobe für die Tonlage und den Ausklang, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(sin(2*PI*233*t)+sin(2*PI*233*1.26*t)+sin(2*PI*233*1.5*t))/3*exp(-18.750*t):s=44100:d=1.5" brass_stab.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Funk, Orchester gefragt ist, bläser gemeinsam ansetzen und lösen. Bei dominanter Hauptstimme erst nach dem Schlusswort einsetzen.

**Songwriter:** Beende den Ruf vor der Bläserantwort.

## 14. Qualitätskontrolle

Bleibt kurzer bläserakkord als antwort auch in Mono hörbar? Ist der Übergang zu Gemeinsamer Schluss sauber? Mit und ohne Trompete (SF2 GeneralUser GS 0:56 Trumpet) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Electric Bass, Clap festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Kurzer Bläserakkord als Antwort. Beende den Ruf vor der Bläserantwort.
