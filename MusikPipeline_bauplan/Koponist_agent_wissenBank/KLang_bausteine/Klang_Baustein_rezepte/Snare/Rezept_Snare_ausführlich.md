# KLANGREZEPT KR-0116 – SNARE

## 01. Allgemeine Definition

**Klangart:** Snare  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Knallender Backbeat-Schlag, der den Rhythmus gliedert  
**Gegenstück:** Kick  
**Kombinierbare Klangarten:** Kick, Hi-Hat Roll, Trap Drums, Half-Time, Snare Roll, Clap-Layer, Reverb Tail

Die Snare liegt im 4/4-Takt auf 2 und 4 (im Half-Time auf 3). Aus dem Nutzerwunsch: „Punchy Snare“ – kurzer, druckvoller Körper und klarer Knall.

## 02. Musikalische Einsatzgebiete

- Backbeat in Pop, Hip-Hop, Rock, Trap
- Halbtakt-Snare auf der 3 (Trap, Dubstep)
- Einzelschlag als Akzent vor einem Abschnitt

## 03. Grundprinzipien der Klangerzeugung

| Bestandteil | Bereich | Wirkung |
|---|---|---|
| Körper (Ton) | 150–250 Hz | Punch |
| Rauschen (Teppich) | 2–8 kHz | Knall |
| Clap-Layer | 1–3 kHz | Breite |
| Länge | 100–300 ms | Tight bis groß |

## 04. Zeitliche Dimensionierung

| Länge | Einsatz |
|---|---|
| 80–150 ms | Tight, punchy |
| 150–300 ms | Standard |
| mit Hall bis 1 s | Ballade, 80er |

## 05. Verlaufskurven

| Zeit | Körper | Rauschen |
|---|---:|---:|
| 0 ms | 100 % | 100 % |
| 30 ms | 50 % | 80 % |
| 100 ms | 10 % | 40 % |
| 200 ms | 0 % | 5 % |

## 06. Aufbau eines professionellen Mehrschicht-Snares

### Layer 01 – Körper

Kurzer Ton 180–220 Hz mit schnellem Pitch-Fall.

### Layer 02 – Teppich

Rauschen mit Hochpass 1,5 kHz, kurzer Decay.

### Layer 03 – Clap

Clap leicht verzögert (5–15 ms) für Breite.

### Layer 04 – Raum

Kurzer Hall nur auf einem Send.

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Attack | 0 ms |
| Decay | 80–250 ms |
| Sustain | 0 % |
| Hall-Send | 10–25 % |

## 08. Frequenzverteilung

| Bereich | Verhalten |
|---|---|
| 150–250 Hz | Körper |
| 400–800 Hz | Pappe (oft absenken) |
| 2–6 kHz | Knall |
| 8–12 kHz | Glanz |

## 09. Effektbearbeitung

### Equalizer / Filter

- Hochpass 100 Hz, Absenkung 500 Hz, Anhebung 3–5 kHz

### Reverb

- Kurzer Raum, bei Balladen länger

### Saturation / Distortion

- Leicht für „punchy“

### Limiter

- Snare etwas leiser als die Kick

## 10. Emotionale Klangrezepte

### Variante A – Punchy Snare

- Kurz, Körper betont, leicht gesättigt

### Variante B – Trap-Snare

- Trocken mit Clap-Layer, auf der 3

### Variante C – Große Hall-Snare

- Langer Hall, für epische Refrains

### Variante D – Harte Industrial-Snare

- Verzerrt, metallisch

## 11. Endpunkt und Spannungsauflösung

- Nächster Schlag; Snare Roll vor dem Drop; Beat Cut

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Snare und Clap auf eigenem FX-Kanal mit Hall-Send

### Spur 01 – Snare

Instrument: Preset SnareLong, Samples `drums/snare_hiphop01.ogg`, `drums/snare_harsh01.ogg`, `drums/snare_electro01.ogg`

### Spur 02 – Clap

Instrument: Preset Clap oder Sample `drums/clap01.ogg`, 10 ms später

- FX: Equalizer, ReverbSC (Send)

### Andere Programme

**ACE-Step-Tags:** punchy snare, crisp snare, trap snare

- **ACE-Step:** Tags in den Stil.
- **Audacity 4:** Equalizer, Kompressor, Hall.
- **ffmpeg:**
  `ffmpeg -f lavfi -i "anoisesrc=d=0.25:c=white:a=0.6" -af "highpass=f=1500,afade=t=out:st=0:d=0.22" snare_teppich.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Trap oder Half-Time:

- Snare auf der 3, Variante B.

WENN der Nutzer „punchy snare“ schreibt:

- Variante A.

WENN der Song episch oder 80er ist:

- Variante C.

## 14. Qualitätskontrolle

1. Knall klar, aber nicht schrill?
2. Timing exakt auf dem Backbeat?
3. Hall verwischt den Beat nicht?

## 15. Lern- und Speicherregeln

- Rezept-ID, Sample/Preset, Layer, Hall, Position im Takt, Bewertung

## 16. Produktionsziel

Der Agent muss eine passende Snare wählen oder schichten, auf den richtigen Zählzeiten setzen und in LMMS oder ffmpeg erzeugen können.
