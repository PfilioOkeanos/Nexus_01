# KLANGREZEPT KR-0119 – HALF-TIME

## 01. Allgemeine Definition

**Klangart:** Half-Time  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Gefühlt halbiertes Tempo bei gleichem BPM  
**Gegenstück:** Double-Time  
**Kombinierbare Klangarten:** Trap Drums, 808 Bass, Snare, Breakdown-Elemente, Beat Switch, Drop, Sub Bass

Bei Half-Time bleibt das Tempo gleich, aber die Snare wandert von 2 und 4 auf die 3. Der Groove wirkt doppelt so langsam, schwer und groß. Aus dem Nutzerwunsch: „Half-Time Drums“ im Breakdown.

## 02. Musikalische Einsatzgebiete

- Breakdown, Bridge, Intro eines Drops
- Dubstep- und Trap-Drops
- Emotionaler Ruhepunkt mit Schwere

## 03. Grundprinzipien der Klangerzeugung

| Element | Normal (4/4) | Half-Time |
|---|---|---|
| Snare | 2 und 4 | 3 |
| Kick | 1 und 3 | 1 (+ Synkopen) |
| Hi-Hat | 1/8 | 1/4 oder 1/8 |
| Bass | Achtel | Lange Noten |

## 04. Zeitliche Dimensionierung

- 4–8 Takte als Abschnitt; 2 Takte als kurzer „Bremseffekt“

## 05. Verlaufskurven

| Takt | Wirkung |
|---|---|
| Einstieg | Sofortiger Wechsel auf der Eins |
| Mitte | Konstant |
| Ende | Fill oder Riser zurück ins volle Tempo |

## 06. Aufbau eines professionellen Mehrschicht-Half-Time-Beats

### Layer 01 – Kick auf der 1

### Layer 02 – Snare auf der 3 mit mehr Hall

### Layer 03 – Reduzierte Hi-Hats

### Layer 04 – Lange Bass- oder 808-Noten

## 07. Hüllkurve und Automation

| Automation | Einsatz |
|---|---|
| Hall-Send Snare | Höher als im normalen Teil |
| Hochpass Drum-Bus | Leicht für Distanz |

## 08. Frequenzverteilung

| Bereich | Verhalten |
|---|---|
| Tiefen | Lange, schwere Noten |
| Mitten | Platz für Gesang |
| Höhen | Weniger Hi-Hat-Dichte |

## 09. Effektbearbeitung

### Reverb

- Größerer Raum auf der Snare

### Equalizer / Filter

- Optional Tiefpass auf Musik-Bus für Breakdown-Gefühl

### Limiter

- Pegel unter dem Drop

## 10. Emotionale Klangrezepte

### Variante A – Schwerer Breakdown

- Snare auf 3 mit langem Hall, Sub Bass Drone

### Variante B – Half-Time-Drop (Dubstep)

- Volle Energie, aber halbtaktig

### Variante C – Melancholischer Ruhepunkt

- Nur Kick, Snare auf 3, Pads, intimer Gesang

## 11. Endpunkt und Spannungsauflösung

- Riser oder Snare Roll zurück ins volle Tempo, Beat Switch, Drop

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Gleiches Tempo, neues Muster im Beat/Bassline-Editor

### Spuren

- Kick: Preset KickPower auf der 1
- Snare: Preset SnareLong auf der 3, FX ReverbSC
- Kit: SF2-Player GeneralUser GS 128:16 Power

### Andere Programme

**ACE-Step-Tags:** half-time drums, half-time groove, heavy breakdown

- **ACE-Step:** Tags im Arrangement für Breakdown/Bridge.
- **Audacity 4:** Tempo ändern (−50 %) nur für Effekt-Loops, nicht für den Song.
- **ffmpeg (Half-Speed-Effekt auf einem Loop, Tonhöhe bleibt):**
  `ffmpeg -i drumloop.wav -af "atempo=0.5" drumloop_halftime.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Breakdown oder Bridge mit Schwere gewünscht:

- Half-Time-Muster.

WENN der Nutzer „half-time“ schreibt:

- An den genannten Abschnitt, sonst Breakdown.

WENN der Song bereits halbtaktig ist (Trap):

- Half-Time durch Reduktion statt durch Verschieben.

## 14. Qualitätskontrolle

1. Snare eindeutig auf der 3?
2. Wechsel ohne Stolpern?
3. Rückkehr ins volle Tempo vorbereitet?

## 15. Lern- und Speicherregeln

- Rezept-ID, Abschnitt, Muster, Länge, Übergänge, Bewertung

## 16. Produktionsziel

Der Agent muss Half-Time als Abschnittswechsel planen, das Muster korrekt verschieben und in LMMS umsetzen können.
