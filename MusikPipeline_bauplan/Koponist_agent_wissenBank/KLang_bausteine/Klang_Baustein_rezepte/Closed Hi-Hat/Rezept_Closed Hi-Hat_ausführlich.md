# KLANGREZEPT KR-0131 – CLOSED HI-HAT

## 01. Allgemeine Definition

**Klangart:** Closed Hi-Hat  
**Kategorie:** Schlagzeug und Grooves  
**Übergeordnete Funktion:** Kurze Unterteilung des Pulses  
**Gegenstück:** Open Hi-Hat  
**Kombinierbare Klangarten:** Kick, Shaker

Höhen kurz schließen. Als Ausgangspunkt dient ein 4/4-Takt.

## 02. Musikalische Einsatzgebiete

Funk, Trap. Kurze Unterteilung des Pulses. Die Figur zunächst ohne Shaker prüfen, dann im Zusammenspiel hören.

## 03. Grundprinzipien der Klangerzeugung

Höhen kurz schließen. Mit Hi-Hat (Kicker HihatClosed) beginnen. Hi-Hat-Sample (AudioFileProcessor drums/hihat_closed01) dient als Alternative oder als leise Ergänzung.

## 04. Zeitliche Dimensionierung

Richtwert für Note oder Figur: 55 ms. Achtel, jede zweite Note 25 % leiser.

## 05. Verlaufskurven

Jeden vierten Schlag leicht vorziehen. Den Verlauf nach der ersten Phrase zurücksetzen.

## 06. Aufbau eines professionellen Mehrschicht-Klangs

Tragende Schicht: Hi-Hat (Kicker HihatClosed). Zweite Farbe: Hi-Hat-Sample (AudioFileProcessor drums/hihat_closed01). Auf einer eigenen Spur bei −12 dB relativ zur ersten beginnen. Bei verwaschenem Anschlag die zweite Lage stummschalten.

## 07. Hüllkurve und Automation

Achtel, jede zweite Note 25 % leiser. Jeden vierten Schlag leicht vorziehen. Am Ende auf nächste achtel achten.

## 08. Frequenzverteilung

Prägender Bereich: 7–12 kHz. Register: Unbestimmt. Beim Abhören zusammen mit Kick auf Maskierung prüfen.

## 09. Effektbearbeitung

Position: Mitte mit seitlicher Stütze. Bei schnellen Silben von Sechzehnteln auf Achtel wechseln. Im Pegel angeglichen mit der trockenen Fassung vergleichen.

## 10. Emotionale Klangrezepte

### Verspielt

Achtel, jede zweite Note 25 % leiser. Jeden vierten Schlag leicht vorziehen.

### Reduzierte Strophe

Höhen kurz schließen. Nur die erste Schicht spielen und Open Hi-Hat aussparen.

## 11. Endpunkt und Spannungsauflösung

Ziel: Nächste Achtel. Den letzten Einsatz einmal im Übergang zum Folgetakt abhören.

## 12. Praktische Umsetzung in LMMS

### Spur 01 – Closed Hi-Hat

Instrument: Hi-Hat (Kicker HihatClosed)

Im Beat/Bassline-Editor anlegen. Achtel, jede zweite Note 25 % leiser. Jeden vierten Schlag leicht vorziehen.

### Spur 02 – Ergänzung

Instrument: Hi-Hat-Sample (AudioFileProcessor drums/hihat_closed01)

Höhen kurz schließen. Die zweite Spur nur an den markierten Akzenten dazuschalten.


### Andere Programme

**ACE-Step-Tags:** tight hi hats, closed hats

- **ACE-Step:** Mit Funk kombinieren und den Einsatz im Arrangement markieren.
- **Audacity 4:** Passage auswählen, Spur duplizieren und den Pegel der Kopie zunächst um 12 dB senken. Jeden vierten Schlag leicht vorziehen. Bei schnellen Silben von Sechzehnteln auf Achtel wechseln.
- **ffmpeg:** Synthetische Hörprobe für die Hüllkurve, kein Ersatz für die Instrumentenspur.

  `ffmpeg -f lavfi -i "aevalsrc=0.45*(2*random(0)-1)*sin(2*PI*8500*t)*exp(-54.545*t):s=44100:d=1.5" closed_hi-hat.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Funk, Trap gefragt ist, höhen kurz schließen. Bei schnellen Silben von Sechzehnteln auf Achtel wechseln.

**Songwriter:** Kurze Silben im Wechsel mit Pausen setzen.

## 14. Qualitätskontrolle

Bleibt kurze unterteilung des pulses auch in Mono hörbar? Ist der Übergang zu Nächste Achtel sauber? Mit und ohne Hi-Hat-Sample (AudioFileProcessor drums/hihat_closed01) vergleichen.

## 15. Lern- und Speicherregeln

Bei einer Bewertung Abschnitt, Tempo, gewählte Variante und Zusammenspiel mit Kick, Shaker festhalten. Nur auf ausdrückliche Rückmeldung als Vorliebe übernehmen.

## 16. Produktionsziel

Kurze Unterteilung des Pulses. Kurze Silben im Wechsel mit Pausen setzen.
