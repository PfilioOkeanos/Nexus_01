# KLANGREZEPT KR-0126 – REVERSE REVERB

## 01. Allgemeine Definition

**Klangart:** Reverse Reverb  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Rückwärts anschwellender Hall, der in einen Einsatz hineinsaugt  
**Gegenstück:** Reverb Tail  
**Kombinierbare Klangarten:** Reverse Swell, Beat Cut, Drop, Vocal Chop, Whisper, Beat Switch, Impact

Der Hall eines Klangs wird erzeugt, umgedreht und vor den Originalklang gelegt. Es entsteht ein geisterhaftes Ansaugen. Aus dem Nutzerwunsch: „Reverse Reverb“ im Outro.

## 02. Musikalische Einsatzgebiete

- Vor dem ersten Wort einer Strophe
- Vor einem Drop oder Beat Switch
- Horror, Geister, Erinnerungen
- Outro mit verkehrter Stimmung

## 03. Grundprinzipien der Klangerzeugung

| Schritt | Vorgang |
|---|---|
| 1 | Quellklang (Wort, Schlag) umdrehen |
| 2 | Langen Hall (100 % Wet) darauf rendern |
| 3 | Ergebnis wieder umdrehen |
| 4 | So legen, dass das Ende exakt auf den Originaleinsatz fällt |

## 04. Zeitliche Dimensionierung

| Länge | Einsatz |
|---|---|
| 1/4–1/2 Takt | Vor Gesang |
| 1 Takt | Vor Drop |
| 2 Takte | Cineastisch |

## 05. Verlaufskurven

- Lautstärke steigt exponentiell bis zum Einsatz, dann harter Stopp.

## 06. Aufbau eines professionellen Mehrschicht-Reverse-Reverbs

### Layer 01 – Reverse-Hall des ersten Worts

### Layer 02 – Reverse-Becken darunter

### Layer 03 – Originalklang trocken auf der Eins

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Hall-Länge | 2–6 s |
| Wet | 100 % |
| Ende | Exakt auf dem Einsatz |

## 08. Frequenzverteilung

- Hochpass 300 Hz auf dem Reverse-Hall, damit er luftig bleibt

## 09. Effektbearbeitung

### Reverb

- Langer, dichter Hall (ReverbSC hohe Feedback-Werte)

### Equalizer / Filter

- Hochpass 300 Hz

## 10. Emotionale Klangrezepte

### Variante A – Geisterhafter Gesangseinstieg

### Variante B – Ansaugen in den Drop

### Variante C – Verkehrtes Outro

- Mehrere Reverse-Hallfahnen, Distant Whispered Vocals

## 11. Endpunkt und Spannungsauflösung

- Einsatz auf der Eins (Wort, Schlag, Drop)

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Reverse-Hall vorab gerendert (Audacity oder ffmpeg), dann als Sample in AudioFileProcessor

### Spuren

- AudioFileProcessor mit „Reverse“-Option auf gerendertem Hall
- Ergänzend SF2-Player GeneralUser GS 0:119 Reverse Cymbal

### Andere Programme

**ACE-Step-Tags:** reverse reverb, reversed vocals, ghostly swell

- **ACE-Step:** Im Arrangement „reverse reverb into the vocal“.
- **Audacity 4:** Umkehren → Hall (100 % Wet) → Umkehren.
- **ffmpeg:**
  `ffmpeg -i wort.wav -af "areverse,apad=pad_dur=3,aecho=0.8:0.9:80|160|320|640:0.6|0.5|0.4|0.3,areverse,highpass=f=300" reverse_reverb.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN ein wichtiger Einsatz nach Stille kommt:

- Reverse Reverb davor.

WENN der Nutzer „reverse reverb“ schreibt:

- An den genannten Abschnitt.

WENN Geister, Erinnerung, Traum im Text:

- Variante A oder C.

## 14. Qualitätskontrolle

1. Endet exakt auf dem Einsatz?
2. Kein Knacksen beim Stopp?
3. Nicht zu laut gegenüber dem Original?

## 15. Lern- und Speicherregeln

- Rezept-ID, Quelle, Hall-Länge, Position, Bewertung

## 16. Produktionsziel

Der Agent muss Reverse Reverb rendern, exakt platzieren und in LMMS einbinden können.
