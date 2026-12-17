# KLANGREZEPT KR-0127 – RADIO TRANSMISSION

## 01. Allgemeine Definition

**Klangart:** Radio Transmission  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Gestörte Funk- oder Radioübertragung als Stimme oder Atmosphäre  
**Gegenstück:** Klare, nahe Stimme  
**Kombinierbare Klangarten:** Glitch, Noise Bed, Vocal Distortion, Beat Decay, Shepard Tone, Sudden Silence, Echo

Aus dem Nutzerwunsch: „Distorted Radio Transmission“, „Funkstörungen“, KI-Stimme: „Signal erneut empfangen“. Die Stimme klingt bandbegrenzt, verrauscht und setzt aus.

## 02. Musikalische Einsatzgebiete

- Intro und Outro mit Sprechpassagen
- Science-Fiction, Raumfahrt, Signal-Geschichten
- Übergänge (Senderwechsel)

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Bandpass | 300–3.000 Hz | Funkgerät |
| Rauschen | −25 bis −15 dB | Entfernung |
| Aussetzer | Zufällige Stummschaltungen 20–200 ms | Störung |
| Bitcrush | 8–12 Bit | Digitalfunk |
| Tremolo | 5–12 Hz | Schwankender Empfang |

## 04. Zeitliche Dimensionierung

- Einzelne Sätze (2–8 s) oder Störungsfläche über einen Abschnitt

## 05. Verlaufskurven

| Ereignis | Verlauf |
|---|---|
| Empfang baut sich auf | Rauschen ↓, Stimme ↑ |
| Störung | Aussetzer, Rauschspitzen |
| Abbruch | Stimme bricht weg, Rauschen bleibt, dann Stille |

## 06. Aufbau eines professionellen Mehrschicht-Radio-Transmission

### Layer 01 – Stimme bandbegrenzt

### Layer 02 – Rauschteppich

### Layer 03 – Störgeräusche (Interference, Klicks)

### Layer 04 – Kurzes Echo (Raumgefühl der Gegenstelle)

## 07. Hüllkurve und Automation

| Automation | Einsatz |
|---|---|
| Lautstärke Stimme | Aussetzer |
| Rauschpegel | Empfangsqualität |
| Bitcrush-Tiefe | Störungsgrad |

## 08. Frequenzverteilung

- Nichts unter 300 Hz und über 3,5 kHz bei der Stimme; Rauschen breitbandig, leise

## 09. Effektbearbeitung

### Equalizer / Filter

- Bandpass (Dual Filter)

### Saturation / Distortion

- Bitcrush, leichte Verzerrung

### Delay

- Kurzes Echo 80–150 ms

## 10. Emotionale Klangrezepte

### Variante A – Klarer Funkspruch (KI meldet sich)

- Bandpass, wenig Rauschen

### Variante B – Gestörter Empfang

- Aussetzer, Rauschen, Bitcrush

### Variante C – Signal aus dem All

- Starke Störung, Tremolo, Shepard Tone darunter

## 11. Endpunkt und Spannungsauflösung

- Abbruch der Verbindung, Sudden Silence, Sub Drop

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Sprach-Stem in AudioFileProcessor, FX-Kanal „Funk“

### Spuren

- FX: Dual Filter (Bandpass) → Bitcrush → Delay
- Störung: SF2-Player GeneralUser GS 11:127 Interference, SF2-Player GeneralUser GS 0:124 Telephone 1
- Rauschen: Triple Oscillator (Rauschen), leise

### Andere Programme

**ACE-Step-Tags:** radio transmission, distorted radio, static noise

- **ACE-Step:** Im Arrangement „distorted radio transmission, spoken words“ im Intro/Outro.
- **Audacity 4:** Effekt → Telefon-Filter (Equalizer), Rauschen erzeugen, mischen.
- **ffmpeg:**
  `ffmpeg -i stimme.wav -f lavfi -i "anoisesrc=c=pink:a=0.05" -filter_complex "[0]highpass=f=300,lowpass=f=3000,acrusher=bits=10:mode=log,tremolo=f=7:d=0.3[v];[v][1]amix=inputs=2:duration=first:normalize=0" funk.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN der Text Sprecher wie „KI:“ oder Funk, Signal, Empfang enthält:

- Diese Zeilen als Radio Transmission.

WENN der Nutzer „radio transmission“ oder „Funkstörungen“ schreibt:

- An den genannten Abschnitt (meist Outro).

WENN Science-Fiction-Thema:

- Variante C für das Ende.

## 14. Qualitätskontrolle

1. Stimme verständlich trotz Störung?
2. Störungen glaubwürdig, nicht zufällig laut?
3. Ende sauber (kein Restrauschen ohne Absicht)?

## 15. Lern- und Speicherregeln

- Rezept-ID, Bandbreite, Rauschpegel, Aussetzer, Abschnitt, Bewertung

## 16. Produktionsziel

Der Agent muss Sprechpassagen als glaubwürdige Funkübertragung gestalten und in LMMS oder ffmpeg erzeugen können.
