# KLANGREZEPT KR-0113 – 808 BASS

## 01. Allgemeine Definition

**Klangart:** 808 Bass  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Tonaler, lang ausklingender Bass-Kick, der Bassdrum und Bassline zugleich ist  
**Gegenstück:** Akustischer Bass, Walking Bass  
**Kombinierbare Klangarten:** Trap Drums, Hi-Hat Roll, Bass Slide, Sub Drop, Kick, Snare, Half-Time, Vocal Chop

Der 808 Bass stammt von der Bassdrum der Roland TR-808: ein Sinus mit kurzer Tonhöhen-Hüllkurve und langem Ausklang. Im modernen Hip-Hop und Trap wird er melodisch gespielt (Grundton, Quinte, Oktave) und oft gesättigt, damit er auch auf kleinen Lautsprechern hörbar ist („Massive 808“).

## 02. Musikalische Einsatzgebiete

- Trap, Drill, moderner Hip-Hop, Pop mit Trap-Einflüssen
- Refrain und Drop als Hauptbass
- Halbtaktige Strophen (Half-Time)
- Dunkle Electro- und Phonk-Produktionen
- Cineastischer Hip-Hop

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Wellenform | Sinus, optional Dreieck-Anteil | Runder Druck |
| Tonhöhen-Hüllkurve | +12 bis +24 HT → Grundton in 20–60 ms | Kick-Anschlag |
| Ausklang | 0,5–4 s | Bassline-Charakter |
| Sättigung | 10–40 % | „Massive“, hörbar auf Handys |
| Glide | 50–200 ms zwischen Noten | Bass Slide (KR-0125) |
| Stereo | Mono | Fundament |

Kernregel: **Die 808 ist tonal.** Jede Note muss zur Harmonie passen; Kick und 808 nie gegeneinander verstimmt.

## 04. Zeitliche Dimensionierung

| Notenlänge | Einsatz |
|---|---|
| 1/8–1/4 | Hüpfende Drill-808 |
| 1/2 | Standard-Trap |
| 1–2 Takte | Lange Halbtakt-808 in der Strophe |

Tempo-Bereich: 60–80 BPM halbtaktig bzw. 120–160 BPM gezählt.

## 05. Verlaufskurven

| Zeit | Tonhöhe | Lautstärke |
|---|---:|---:|
| 0 ms | Grundton +24 HT | 100 % |
| 30 ms | Grundton | 100 % |
| 500 ms | Grundton | 70 % |
| 1,5 s | Grundton | 30 % |
| Ende | Grundton (oder Glide) | 0 % |

## 06. Aufbau eines professionellen Mehrschicht-808

### Layer 01 – Sinus-Kern

Grundton, mono, Tiefpass 150 Hz.

### Layer 02 – Sättigung (Massive 808)

Gesättigte Kopie, Hochpass 100 Hz, macht Obertöne bei 200–800 Hz hörbar.

### Layer 03 – Klick

Kurzer Kick-Transient für den Anschlag (Kick KR-0115).

### Layer 04 – Glide

Portamento zwischen zwei 808-Noten (Bass Slide).

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Attack | 0–2 ms |
| Decay | 0,5–4 s |
| Sustain | 0–40 % |
| Release | 50–200 ms |
| Pitch-Hüllkurve | +24 HT → 0 in 30 ms |

## 08. Frequenzverteilung

| Bereich | Verhalten |
|---|---|
| 30–60 Hz | Grundton (Druck) |
| 60–120 Hz | Hauptenergie |
| 200–800 Hz | Obertöne aus der Sättigung |
| über 1 kHz | Nur Klick |

Regeln: Kein zweiter Bass gleichzeitig; Kick und 808 auf derselben Tonhöhe oder Kick per Sidechain vorlassen.

## 09. Effektbearbeitung

### Equalizer / Filter

- Hochpass 25 Hz, Tiefpass auf Layer 01

### Saturation / Distortion

- Waveshaper oder Bitcrush leicht auf Layer 02

### Sidechain

- Kick duckt die 808 für 20–40 ms

### Limiter

- 808 darf nicht über dem Kick-Pegel liegen

## 10. Emotionale Klangrezepte

### Variante A – Klassische Trap-808

- Lang ausklingend, leicht gesättigt, Glides am Taktende

### Variante B – Massive 808 (verzerrt)

- Starke Sättigung, kurz, aggressiv – für dunkle Drops

### Variante C – Drill-808

- Kurze, hüpfende Noten mit vielen Slides

### Variante D – Melancholische 808

- Weich, wenig Sättigung, lange Noten unter Pads und Gesang

## 11. Endpunkt und Spannungsauflösung

- Nächster 808-Schlag
- Beat Cut (808 aus) vor dem Drop
- Sub Drop im Outro

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- 140 BPM (halbtaktig gefühlt), Spur „808“ mono auf eigenem FX-Kanal

### Spur 01 – 808

Instrument: SF2-Player GeneralUser GS 8:80 Sine Wave mit kurzer Pitch-Hüllkurve, alternativ SF2-Player GeneralUser GS 8:118 808 Tom oder Preset DistortedPMBass

- Noten im Piano-Roll (Grundton/Quinte), Portamento für Slides
- FX: Waveshaper (Sättigung), Equalizer

### Spur 02 – Sättigungs-Layer

Instrument: Preset HugeGrittyBass, gleiche Noten, −10 dB

### Spur 03 – Klick

Sample `drums/kick_hiphop01.ogg`

### Andere Programme

**ACE-Step-Tags:** 808 bass, heavy 808, distorted 808, trap bass

- **ACE-Step (Erzeugung):** Tags in den Stil, „massive 808“ für die verzerrte Variante.
- **Audacity 4:** Tonhöhe ändern auf die Tonart, Effekt → Verzerrung (weich) für Massive 808.
- **ffmpeg:**
  `ffmpeg -f lavfi -i "aevalsrc=0.9*sin(2*PI*(49*t+2*(1-exp(-30*t))))*exp(-1.2*t):s=44100:d=2" -af "asoftclip=type=tanh,lowpass=f=900" 808.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Genre Trap, Hip-Hop, Drill oder Phonk:

- 808 Bass als Hauptbass, keine zweite Bassline.

WENN der Nutzer „massive“, „heavy“ oder „distorted 808“ schreibt:

- Variante B mit starker Sättigung.

WENN der Song melancholisch oder intim ist:

- Variante D, weniger Sättigung.

WENN Gesang dicht ist:

- 808-Noten kürzer, Obertöne unter 800 Hz halten.

## 14. Qualitätskontrolle

1. Passt jede 808-Note zur Harmonie?
2. Hörbar auf Handy-Lautsprechern?
3. Kein Konflikt mit der Kick?
4. Glides sauber im Timing?
5. Mono-kompatibel, kein Clipping?

## 15. Lern- und Speicherregeln

- Rezept-ID, Tonart, Notenfolge, Längen, Glides
- Sättigungsgrad, Preset, SF2-Patch, Effekte
- Bewertung und Verbesserungen

## 16. Produktionsziel

Der Agent muss eine tonale 808-Bassline zur Harmonie schreiben, Sättigung und Länge an Stimmung und Genre anpassen, sie als LMMS-Spur mit Slides bauen und mit ffmpeg erzeugen oder bearbeiten können.
