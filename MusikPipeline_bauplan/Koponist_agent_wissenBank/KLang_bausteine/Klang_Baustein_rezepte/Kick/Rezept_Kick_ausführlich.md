# KLANGREZEPT KR-0115 – KICK

## 01. Allgemeine Definition

**Klangart:** Kick  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Tiefer, druckvoller Grundschlag der Bassdrum  
**Gegenstück:** Snare (Backbeat), Hi-Hat (Höhen)  
**Kombinierbare Klangarten:** Snare, Hi-Hat Roll, 808 Bass, Sub Bass, Trap Drums, Half-Time, Sidechain Pump, Punch

Die Kick trägt den Puls. Aus dem Nutzerwunsch: „Hard-Hitting Kick“ – kurz, laut, mit deutlichem Klick und schnellem Tonhöhenfall.

## 02. Musikalische Einsatzgebiete

- Jede Beat-basierte Musik (Pop, Hip-Hop, Trap, Electro, Rock)
- Four-on-the-floor (EDM), Halbtakt (Trap), Breakbeat
- Einzelne Kick als Akzent im cineastischen Kontext

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Körper | Sinus 45–60 Hz | Druck |
| Pitch-Hüllkurve | 150–250 Hz → 50 Hz in 30–80 ms | „Punch“ |
| Klick | 2–5 kHz, 2–10 ms | Durchsetzung |
| Länge | 150–400 ms | Tight bis boomig |
| Sättigung | 0–30 % | Hard-Hitting |

## 04. Zeitliche Dimensionierung

| Länge | Einsatz |
|---|---|
| 100–200 ms | Tight (Drill, Techno) |
| 200–400 ms | Standard Hip-Hop / Pop |
| über 400 ms | Boom-Kick (nur ohne 808) |

## 05. Verlaufskurven

| Zeit | Tonhöhe | Lautstärke |
|---|---:|---:|
| 0 ms | 200 Hz | 100 % |
| 20 ms | 90 Hz | 95 % |
| 60 ms | 55 Hz | 70 % |
| 200 ms | 50 Hz | 20 % |
| 300 ms | 50 Hz | 0 % |

## 06. Aufbau eines professionellen Mehrschicht-Kicks

### Layer 01 – Körper

Sinus mit Pitch-Hüllkurve.

### Layer 02 – Klick

Kurzer Transient (Transient KR) oder Sample-Anschlag.

### Layer 03 – Sättigung

Leicht verzerrte Kopie für Hard-Hitting-Charakter.

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Attack | 0 ms |
| Decay | 150–400 ms |
| Sustain | 0 % |
| Pitch-Decay | 30–80 ms |

## 08. Frequenzverteilung

| Bereich | Verhalten |
|---|---|
| 40–70 Hz | Körper |
| 100–250 Hz | Wärme / Mulm (oft absenken) |
| 2–5 kHz | Klick |

## 09. Effektbearbeitung

### Equalizer / Filter

- Absenkung bei 250–400 Hz, Anhebung Klick bei 3 kHz

### Saturation / Distortion

- Waveshaper leicht für „hard-hitting“

### Sidechain

- Kick ist Auslöser für Sidechain auf Bass und Pads

### Limiter

- Kick ist meist das lauteste Element des Beats

## 10. Emotionale Klangrezepte

### Variante A – Hard-Hitting Kick

- Kurz, Klick betont, gesättigt

### Variante B – Trap-Kick

- Kurz und trocken, damit die 808 Platz hat

### Variante C – Boom-Kick

- Lang, tief, ohne 808 (Boom-Bap)

### Variante D – Industrielle Kick

- Verzerrt, metallischer Klick, Hall-Anteil

## 11. Endpunkt und Spannungsauflösung

- Nächster Schlag; vor Drops oft entfernt (Beat Cut)

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Beat/Bassline-Editor oder Piano-Roll, Kick auf eigenem FX-Kanal

### Spur 01 – Kick

Instrument: Kicker (Preset KickPower), Preset TrapKick oder Preset Drums_HardKick; Samples `drums/kick_hard01.ogg`, `drums/kick_hiphop01.ogg`, `drums/kick_distorted01.ogg`

- FX: Equalizer, Waveshaper; Peak Controller als Sidechain-Quelle

### Andere Programme

**ACE-Step-Tags:** hard-hitting kick, punchy kick, heavy kick drum

- **ACE-Step:** Tags in den Stil.
- **Audacity 4:** Kompressor, Equalizer (Klick betonen).
- **ffmpeg:**
  `ffmpeg -f lavfi -i "aevalsrc=sin(2*PI*(50*t+(150/40)*(1-exp(-40*t))))*exp(-12*t):s=44100:d=0.4" -af "asoftclip" kick.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN ein 808 Bass spielt:

- Variante B (kurz).

WENN der Nutzer „hard-hitting“, „punchy“ oder „heavy kick“ schreibt:

- Variante A.

WENN Genre Industrial oder Dark Electro:

- Variante D.

## 14. Qualitätskontrolle

1. Setzt sich die Kick im Mix durch (Klick hörbar)?
2. Kein Konflikt mit 808 / Sub?
3. Phasenstabil und mono?
4. Kein Clipping beim Layering?

## 15. Lern- und Speicherregeln

- Rezept-ID, Tonhöhe, Länge, Pitch-Decay, Sample/Preset, Effekte, Bewertung

## 16. Produktionsziel

Der Agent muss die Kick passend zu Bass und Genre wählen oder synthetisieren, mit Sidechain einbinden und in LMMS oder ffmpeg erzeugen können.
