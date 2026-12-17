# KLANGREZEPT KR-0122 – BEAT DECAY

## 01. Allgemeine Definition

**Klangart:** Beat Decay  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Zerfallender, langsam auslaufender Beat  
**Gegenstück:** Build-up  
**Kombinierbare Klangarten:** Sudden Silence, Pitch Fall, Radio Transmission, Reverb Tail, Sub Bass, Shepard Tone

Beim Beat Decay zerfällt der Beat hörbar: er wird dumpfer, gröber (Bitcrush), langsamer (Tape-Stop) und leiser. Aus dem Nutzerwunsch: „Der Beat zerbricht“ im Outro.

## 02. Musikalische Einsatzgebiete

- Outro, Songende
- Übergang in eine gesprochene Szene
- Dramatischer Zusammenbruch (Systemausfall, Tod, Signalverlust)

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Verlauf | Wirkung |
|---|---|---|
| Tiefpass | 20 kHz → 400 Hz | Dumpf, entfernt |
| Bitcrush | 16 → 6 Bit | Zerfall |
| Tempo/Tonhöhe | Tape-Stop (−12 HT) | Stillstand |
| Lautstärke | Abnehmend | Ende |

## 04. Zeitliche Dimensionierung

| Länge | Einsatz |
|---|---|
| 1 Takt | Schneller Tape-Stop |
| 2–4 Takte | Typisches Outro |
| 8 Takte | Langer Zerfall |

## 05. Verlaufskurven

| Fortschritt | Tiefpass | Bits | Lautstärke |
|---|---:|---:|---:|
| 0 % | 20 kHz | 16 | 100 % |
| 50 % | 3 kHz | 10 | 70 % |
| 80 % | 800 Hz | 7 | 40 % |
| 100 % | 400 Hz | 6 | 0 % |

## 06. Aufbau eines professionellen Mehrschicht-Beat-Decays

### Layer 01 – Drum-Bus mit Filter- und Bitcrush-Automation

### Layer 02 – Tape-Stop am Ende

### Layer 03 – Störgeräusche (Radio Transmission, Glitch)

### Layer 04 – Nachhall oder Drone darunter

## 07. Hüllkurve und Automation

| Automation | Verlauf |
|---|---|
| Dual Filter Cutoff | Fallend |
| Bitcrush-Tiefe | Steigend |
| Lautstärke | Fallend |
| Tonhöhe | Letzter Takt −12 HT |

## 08. Frequenzverteilung

- Höhen verschwinden zuerst, zuletzt bleibt nur dumpfer Tiefbass.

## 09. Effektbearbeitung

### Equalizer / Filter

- Tiefpass-Automation (Dual Filter)

### Saturation / Distortion

- Bitcrush zunehmend

### Reverb

- Hall wächst, während der Beat zerfällt

## 10. Emotionale Klangrezepte

### Variante A – Systemausfall

- Bitcrush + Tape-Stop + Funkstörung

### Variante B – Melancholisches Auslaufen

- Nur Tiefpass und Ausblenden, viel Hall

### Variante C – Zerbrechen

- Stutter, Glitch, dann Sudden Silence

## 11. Endpunkt und Spannungsauflösung

- Stille, Sprachpassage, Drone, Sub Drop

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Alle Drums auf FX-Kanal „DrumBus“ mit Dual Filter und Bitcrush

### Umsetzung

- Automationsspuren AUTO_DECAY_CUTOFF, AUTO_DECAY_BITS, AUTO_DECAY_VOL
- Tape-Stop-Sample `effects/stop01.ogg`
- Störung: SF2-Player GeneralUser GS 11:127 Interference

### Andere Programme

**ACE-Step-Tags:** beat decay, beat breaks down, tape stop

- **ACE-Step:** Im Outro „the beat decays and breaks apart“.
- **Audacity 4:** Effekt → Filter, Bitcrusher (Plugin), Ausblenden, Tempo ändern.
- **ffmpeg:**
  `ffmpeg -i outro_drums.wav -af "acrusher=bits=6:mode=log:aa=1,lowpass=f=800,afade=t=out:st=4:d=4" beat_decay.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Outro und der Text von Ende, Ausfall, Signal oder Zerbrechen spricht:

- Variante A oder C.

WENN der Song ruhig endet:

- Variante B.

WENN der Nutzer „beat decay“ oder „der Beat zerbricht“ schreibt:

- An den genannten Abschnitt, sonst Outro.

## 14. Qualitätskontrolle

1. Zerfall hörbar stufenlos?
2. Ende ohne Knackser?
3. Text bleibt verständlich, solange er läuft?

## 15. Lern- und Speicherregeln

- Rezept-ID, Länge, Kurven, Effekte, Endpunkt, Bewertung

## 16. Produktionsziel

Der Agent muss einen Beat dramaturgisch zerfallen lassen, die Automationen planen und in LMMS oder ffmpeg umsetzen können.
