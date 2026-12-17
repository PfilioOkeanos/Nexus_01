# KLANGREZEPT KR-0118 – TRAP DRUMS

## 01. Allgemeine Definition

**Klangart:** Trap Drums  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Halbtaktiges Trap-Schlagzeug aus 808, Kick, Snare und Hi-Hat-Rolls  
**Gegenstück:** Four-on-the-floor, Rock-Schlagzeug  
**Kombinierbare Klangarten:** 808 Bass, Kick, Snare, Hi-Hat Roll, Half-Time, Vocal Chop, Beat Switch, Sub Drop

Trap Drums sind ein vollständiges Schlagzeugmuster: Tempo 130–160 BPM, Snare auf der 3 (halbtaktig), sparsame Kick, durchgehende Hi-Hats mit Rolls und eine tonale 808. Aus dem Nutzerwunsch: „Heavy Trap Drums“.

## 02. Musikalische Einsatzgebiete

- Trap, Hip-Hop, Pop-Trap, Phonk, Dark Trap
- Refrain/Drop eines elektronischen Songs
- Beat Switch in einen härteren Abschnitt

## 03. Grundprinzipien der Klangerzeugung

| Element | Muster (1 Takt, 16tel) | Wirkung |
|---|---|---|
| Kick | 1, (3+), 11 | Puls, Raum für 808 |
| Snare/Clap | 9 (Schlag 3) | Halbtakt |
| Hi-Hat | alle 16tel + Rolls | Antrieb |
| 808 | mit oder nach der Kick | Bass |
| Offene Hi-Hat | 7 oder 15 | Luft |

## 04. Zeitliche Dimensionierung

- Muster über 1–2 Takte, Variation alle 4 oder 8 Takte (Rolls, Kick-Verschiebung)

## 05. Verlaufskurven

| Abschnitt | Dichte |
|---|---|
| Intro | Nur Hi-Hats oder 808 |
| Strophe | Vollständig, zurückhaltend |
| Pre-Chorus | Hi-Hat-Rolls, Snare-Fill |
| Refrain/Drop | Maximal, Heavy 808 |
| Bridge | Half-Time oder Beat Cut |

## 06. Aufbau eines professionellen Mehrschicht-Trap-Beats

### Layer 01 – Kick (KR-0115, Variante B)

### Layer 02 – Snare + Clap (KR-0116, Variante B)

### Layer 03 – Hi-Hat Rolls (KR-0117)

### Layer 04 – 808 Bass (KR-0113)

### Layer 05 – Percussion

Rimshot, Shaker, metallische Akzente (Metallic Percussion KR-0129).

## 07. Hüllkurve und Automation

| Automation | Einsatz |
|---|---|
| Hochpass auf Drum-Bus | Intro, Übergänge |
| Lautstärke 808 | Beat Cut |
| Hi-Hat-Pitch | Rolls |

## 08. Frequenzverteilung

| Bereich | Element |
|---|---|
| 30–120 Hz | 808, Kick |
| 150–300 Hz | Snare-Körper |
| 2–6 kHz | Snare-Knall, Clap |
| 7–14 kHz | Hi-Hats |

## 09. Effektbearbeitung

### Equalizer / Filter

- Drum-Bus Hochpass 25 Hz

### Saturation / Distortion

- „Heavy“: Sättigung auf 808 und Drum-Bus

### Sidechain

- Kick duckt 808 kurz

### Limiter

- Drum-Bus mit Reserve für den Gesang

## 10. Emotionale Klangrezepte

### Variante A – Heavy Trap Drums

- Verzerrte 808, harte Snare, dichte Rolls

### Variante B – Melancholische Trap

- Weiche 808, wenige Rolls, viel Raum für Gesang

### Variante C – Dark Trap

- Metallische Percussion, tiefer gestimmte Snare, Glitch

## 11. Endpunkt und Spannungsauflösung

- Beat Switch, Beat Cut, Half-Time, Beat Decay im Outro

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- 140 BPM, Beat/Bassline-Editor für Drums, Piano-Roll für 808

### Spuren

- Kick: Preset TrapKick
- Snare/Clap: Sample `drums/snare_hiphop01.ogg`, Preset Clap
- Hi-Hats: Preset HihatClosed, Preset HihatOpen
- 808: SF2-Player GeneralUser GS 8:80 Sine Wave oder SF2-Player GeneralUser GS 8:118 808 Tom
- Kit-Alternative: SF2-Player GeneralUser GS 128:25 808/909

### Andere Programme

**ACE-Step-Tags:** heavy trap drums, trap beat, 808, hi-hat rolls

- **ACE-Step:** Tags in den Stil, Tempo 140 BPM.
- **Audacity 4:** Stems mischen, Kompressor auf dem Drum-Bus.
- **ffmpeg (Stems mischen):**
  `ffmpeg -i kick.wav -i snare.wav -i hats.wav -i 808.wav -filter_complex "amix=inputs=4:normalize=0" trap_drums.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Genre Trap, Hip-Hop-Mix oder „trap drums“ genannt:

- Vollständiges Muster mit 808.

WENN der Nutzer „heavy“ schreibt:

- Variante A.

WENN Stimmung melancholisch, sehnsüchtig, intim:

- Variante B in der Strophe, Variante A erst im Refrain.

## 14. Qualitätskontrolle

1. Halbtakt-Gefühl eindeutig (Snare auf 3)?
2. 808 und Kick ohne Konflikt?
3. Rolls variieren, ohne zu ermüden?
4. Gesang bleibt verständlich?

## 15. Lern- und Speicherregeln

- Rezept-ID, Tempo, Muster je Element, Variationen, Samples/Presets, Bewertung

## 16. Produktionsziel

Der Agent muss einen vollständigen Trap-Beat abschnittsgerecht planen, mit 808 abstimmen und in LMMS bauen oder aus Stems mit ffmpeg mischen können.
