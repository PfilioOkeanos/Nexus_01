# KLANGREZEPT KR-0114 – SUB BASS

## 01. Allgemeine Definition

**Klangart:** Sub Bass  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Reines Tiefbassfundament unter 80 Hz  
**Gegenstück:** Hochfrequente Fläche, Sparkle  
**Kombinierbare Klangarten:** 808 Bass, Kick, Drone, Rumble, Sub Drop, Sidechain Pump, Tension Drone

Ein Sub Bass ist eine sehr tiefe, meist sinusförmige Basslinie, die den Raum unter allen anderen Instrumenten füllt. Varianten aus dem Nutzerwunsch: „Distorted Sub Bass“ (gesättigt), „Sub Bass Drone“ (gehaltener Ton), „Deep Sub Bass Fade“ (langsames Ausblenden im Outro).

## 02. Musikalische Einsatzgebiete

- Dubstep, Drum & Bass, Trap, Dark Electro
- Fundament unter Synth-Bässen (Layering)
- Gehaltener Sub-Drone im Breakdown
- Ausblenden im Outro

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Wellenform | Sinus (rein) oder Dreieck | Druck ohne Härte |
| Tonbereich | 30–80 Hz | Körperlich spürbar |
| Sättigung | 0 % (rein) bis 30 % (Distorted) | Hörbarkeit |
| Stereo | Mono | Stabilität |
| Bewegung | Keine bis langsamer LFO | Ruhe oder Unruhe |

## 04. Zeitliche Dimensionierung

| Länge | Einsatz |
|---|---|
| 1/4–1/2 | Rhythmischer Sub |
| 1–4 Takte | Gehaltener Sub-Drone |
| 4–16 Takte | Deep Sub Bass Fade im Outro |

## 05. Verlaufskurven

| Fortschritt | Halten | Fade (Outro) |
|---|---:|---:|
| 0 % | 100 % | 100 % |
| 50 % | 100 % | 60 % |
| 100 % | 100 % | 0 % |

Ausblenden immer logarithmisch, sonst „bricht“ der Bass hörbar ab.

## 06. Aufbau eines professionellen Mehrschicht-Sub-Basses

### Layer 01 – Sinus

Grundton, mono, Tiefpass 90 Hz.

### Layer 02 – Distorted Sub (optional)

Gesättigte Kopie, Hochpass 90 Hz, −12 dB.

### Layer 03 – Drone-Bewegung (optional)

Sehr langsamer LFO auf Lautstärke oder Filter (0,1–0,3 Hz).

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Attack | 5–20 ms (kein Klicken) |
| Sustain | 100 % |
| Release | 50–300 ms |
| Automation Fade | Lautstärke über 4–16 Takte auf −∞ |

## 08. Frequenzverteilung

| Bereich | Verhalten |
|---|---|
| 20–30 Hz | Hochpass, nur Grollen |
| 30–80 Hz | Hauptenergie |
| 80–250 Hz | Nur bei Distorted Sub |

## 09. Effektbearbeitung

### Equalizer / Filter

- Hochpass 25 Hz, Tiefpass 90 Hz

### Saturation / Distortion

- Waveshaper für „Distorted Sub Bass“

### Sidechain

- Kick duckt den Sub (Peak Controller in LMMS)

### Limiter

- Nie über dem Kick-Pegel

## 10. Emotionale Klangrezepte

### Variante A – Reiner Sub unter Synths

- Sinus, Grundton, mono

### Variante B – Distorted Sub Bass

- 20–30 % Sättigung, aggressiv, für Drops

### Variante C – Sub Bass Drone

- Gehaltener Grundton über den Breakdown, langsamer LFO

### Variante D – Deep Sub Bass Fade

- Outro: logarithmisches Ausblenden über 8 Takte

## 11. Endpunkt und Spannungsauflösung

- Abschnittswechsel, Beat Cut, Sudden Silence, Ausblenden

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Spur „SubBass“ mono, eigener FX-Kanal mit Equalizer

### Spur 01 – Sub

Instrument: Triple Oscillator (Sinus) oder SF2-Player GeneralUser GS 8:80 Sine Wave, alternativ Preset SpaceBass

- Automationsspur AUTO_SUB_VOLUME für den Fade
- FX: Equalizer (Tiefpass 90 Hz), Waveshaper für Variante B

### Andere Programme

**ACE-Step-Tags:** sub bass, deep sub, distorted sub bass

- **ACE-Step:** Tags in den Stil; für Outro „deep sub bass fade out“.
- **Audacity 4:** Effekt → Filter (Tiefpass 90 Hz), Ausblenden.
- **ffmpeg:**
  `ffmpeg -f lavfi -i "sine=frequency=41:duration=8" -af "lowpass=f=90,afade=t=out:st=2:d=6:curve=log" sub_bass_fade.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN ein 808 Bass vorhanden ist:

- Keinen zweiten Sub Bass, höchstens als Drone im Breakdown.

WENN der Nutzer „distorted sub“ schreibt:

- Variante B.

WENN „sub bass drone“ oder „deep sub bass fade“ genannt wird:

- Variante C bzw. D an Breakdown bzw. Outro setzen.

## 14. Qualitätskontrolle

1. Mono und phasenstabil?
2. Kein Klicken am Notenanfang?
3. Fade logarithmisch und ohne Abbruch?
4. Kein Konflikt mit Kick und 808?

## 15. Lern- und Speicherregeln

- Rezept-ID, Tonhöhe, Variante, Fade-Länge, Sättigung, Preset, Bewertung

## 16. Produktionsziel

Der Agent muss ein Tiefbassfundament passend zu Kick und Harmonie setzen, die Varianten rein, verzerrt, Drone und Fade unterscheiden und als LMMS-Spur oder ffmpeg-Datei erzeugen können.
