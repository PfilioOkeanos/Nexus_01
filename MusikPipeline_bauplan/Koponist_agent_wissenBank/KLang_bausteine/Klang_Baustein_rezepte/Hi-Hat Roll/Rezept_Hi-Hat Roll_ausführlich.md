# KLANGREZEPT KR-0117 – HI-HAT ROLL

## 01. Allgemeine Definition

**Klangart:** Hi-Hat Roll  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Schnelle, wechselnde Hi-Hat-Wirbel als rhythmischer Antrieb  
**Gegenstück:** Gerade Achtel-Hi-Hat  
**Kombinierbare Klangarten:** Trap Drums, 808 Bass, Kick, Snare, Half-Time, Build-up, Stutter

Hi-Hat Rolls sind das Markenzeichen von Trap: Grundmuster in Achteln oder Sechzehnteln, unterbrochen von Triolen, 1/32-Wirbeln und Tonhöhen-Rampen. Aus dem Nutzerwunsch: „Rapid Hi-Hats“.

## 02. Musikalische Einsatzgebiete

- Trap, Drill, moderner Hip-Hop und Pop
- Taktende als Überleitung
- Build-up vor dem Refrain

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Raster | 1/8, 1/16, 1/16-Triole, 1/32 | Tempo-Gefühl |
| Velocity | Wechselnd 60–127 | Groove |
| Tonhöhe | Rampe +0 bis +12 HT | Steigerung |
| Offene Hi-Hat | Gelegentlich | Luft |

## 04. Zeitliche Dimensionierung

| Länge | Einsatz |
|---|---|
| 1 Schlag | Fill am Taktende |
| 1/2 Takt | Übergang |
| 1–2 Takte | Build-up |

## 05. Verlaufskurven

| Abschnitt des Takts | Raster | Velocity |
|---|---|---:|
| Schlag 1–2 | 1/8 | 90 |
| Schlag 3 | 1/16 | 80–100 |
| Schlag 4, 1. Hälfte | 1/16-Triole | 70–110 |
| Schlag 4, 2. Hälfte | 1/32 | 60 → 127 |

## 06. Aufbau eines professionellen Mehrschicht-Hi-Hat-Rolls

### Layer 01 – Geschlossene Hi-Hat

Grundmuster.

### Layer 02 – Rolls

Triolen und 1/32 an Taktenden.

### Layer 03 – Offene Hi-Hat

Auf der „und“ vor wichtigen Schlägen.

### Layer 04 – Pitch-Rampe

Tonhöhe der Rolls steigend.

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Decay geschlossen | 30–60 ms |
| Decay offen | 150–400 ms |
| Pitch-Automation | +12 HT über einen Roll |
| Panorama | Leichte Bewegung links/rechts |

## 08. Frequenzverteilung

| Bereich | Verhalten |
|---|---|
| unter 5 kHz | Hochpass |
| 7–12 kHz | Hauptenergie |
| über 14 kHz | Glanz, nicht scharf |

## 09. Effektbearbeitung

### Equalizer / Filter

- Hochpass 5 kHz, Absenkung scharfer Spitzen bei 8–10 kHz

### Delay

- Optional 1/16 auf Rolls

### Limiter

- Hi-Hats deutlich leiser als Kick und Snare

## 10. Emotionale Klangrezepte

### Variante A – Klassische Trap-Rolls

- 1/16-Grundmuster, Triolen und 1/32 jeden zweiten Takt

### Variante B – Rapid Hi-Hats (Drill)

- Dichte 1/32-Passagen mit Pitch-Rampen

### Variante C – Zurückhaltend (Melancholisch)

- 1/8-Grundmuster, nur seltene Rolls, weich

## 11. Endpunkt und Spannungsauflösung

- Nächste Zählzeit, Snare oder Drop

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Piano-Roll mit Raster 1/32 und Triolen, Hi-Hats auf eigenem FX-Kanal

### Spur 01 – Hi-Hats

Instrument: Preset HihatClosed, Preset HihatOpen, Sample `drums/hihat_closed01.ogg`, SF2-Player GeneralUser GS 128:25 808/909

- Velocity im Piano-Roll variieren, Pitch-Automation AUTO_HAT_PITCH

### Andere Programme

**ACE-Step-Tags:** rapid hi-hats, trap hi-hat rolls, fast hi-hats

- **ACE-Step:** Tags in den Stil.
- **Audacity 4:** Clips duplizieren, Tonhöhe ändern für Rampen.
- **ffmpeg:**
  `ffmpeg -f lavfi -i "anoisesrc=d=0.05:c=white" -af "highpass=f=7000,afade=t=out:st=0:d=0.05" hat.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Genre Trap oder Drill:

- Hi-Hat Rolls in Strophe und Refrain.

WENN der Nutzer „rapid hi-hats“ schreibt:

- Variante B.

WENN der Song intim oder melancholisch ist:

- Variante C, Gesang hat Vorrang.

## 14. Qualitätskontrolle

1. Rolls rhythmisch sauber (Triolen exakt)?
2. Nicht schrill oder ermüdend?
3. Velocity lebendig statt maschinell?

## 15. Lern- und Speicherregeln

- Rezept-ID, Muster je Takt, Raster, Velocity-Verlauf, Samples, Bewertung

## 16. Produktionsziel

Der Agent muss Hi-Hat-Muster mit Rolls im Genre-Stil schreiben, dynamisch gestalten und in LMMS oder ffmpeg umsetzen können.
