# KLANGREZEPT KR-0124 – VOCAL DISTORTION

## 01. Allgemeine Definition

**Klangart:** Vocal Distortion  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Verzerrte, gesättigte Stimme für Härte, Fremdheit oder Bedrohung  
**Gegenstück:** Whisper, saubere Stimme  
**Kombinierbare Klangarten:** Growl, Screech, Glitch, Bitcrush, Radio Transmission, Industrial-Elemente

Aus dem Nutzerwunsch: „Distorted Vocals“. Die Stimme wird gesättigt, verzerrt oder digital zerstört – von warmer Röhrensättigung bis zum kaputten Funkspruch.

## 02. Musikalische Einsatzgebiete

- Industrial, Dark Electro, Trap, Metal-Crossover
- Breakdown mit bedrohlicher Stimme
- Stimme einer KI, eines Monsters oder eines Funkspruchs

## 03. Grundprinzipien der Klangerzeugung

| Art | Werkzeug | Wirkung |
|---|---|---|
| Sättigung | Waveshaper leicht | Wärme, Präsenz |
| Verzerrung | Waveshaper stark | Aggression |
| Bitcrush | Bitcrush 6–10 Bit | Digital, kaputt |
| Bandbegrenzung | Bandpass 300–3.000 Hz | Megafon |

## 04. Zeitliche Dimensionierung

- Einzelne Zeilen, ganzer Abschnitt oder nur Ad-libs

## 05. Verlaufskurven

- Konstant; im Breakdown optional zunehmende Verzerrung (0 → 60 %)

## 06. Aufbau eines professionellen Mehrschicht-Vocal-Distortion

### Layer 01 – Saubere Stimme (Verständlichkeit)

### Layer 02 – Verzerrte Kopie (parallel, 30–70 %)

### Layer 03 – Bandbegrenzung oder Bitcrush

## 07. Hüllkurve und Automation

| Automation | Einsatz |
|---|---|
| Verzerrungsgrad | Steigend im Breakdown |
| Mischverhältnis | Parallel 30–70 % |

## 08. Frequenzverteilung

- Hochpass 150 Hz vor der Verzerrung, Tiefpass 8 kHz danach gegen Schärfe

## 09. Effektbearbeitung

### Saturation / Distortion

- Waveshaper, Bitcrush

### Equalizer / Filter

- Bandpass für Megafon

### Delay

- Kurzes Slapback für Härte

## 10. Emotionale Klangrezepte

### Variante A – Aggressive Rap-Verzerrung

- Parallel 40 %, Waveshaper

### Variante B – KI-/Maschinenstimme

- Bitcrush 8 Bit, Bandpass

### Variante C – Flüstern + Verzerrung (Distorted Whisper)

- Leise Stimme stark verzerrt

## 11. Endpunkt und Spannungsauflösung

- Rückkehr zur sauberen Stimme im nächsten Abschnitt

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Gesangs-Stem in AudioFileProcessor, eigener FX-Kanal

### Umsetzung

- FX-Kette: Equalizer (Hochpass) → Waveshaper → Bitcrush → Equalizer (Tiefpass)
- Ersatz ohne Stem: SF2-Player GeneralUser GS 0:54 Synth Voice

### Andere Programme

**ACE-Step-Tags:** distorted vocals, gritty vocals, industrial vocals

- **ACE-Step:** Tags in den Stil oder nur im Arrangement für Breakdown.
- **Audacity 4:** Effekt → Verzerrung, Equalizer.
- **ffmpeg:**
  `ffmpeg -i vocal.wav -af "highpass=f=150,acrusher=bits=8:mode=log:aa=1,asoftclip=type=hard,lowpass=f=8000" vocal_distorted.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN der Nutzer „distorted vocals“ schreibt:

- An den genannten Abschnitt (sonst Breakdown), parallel gemischt.

WENN die Stimme eine KI oder Maschine darstellt:

- Variante B.

WENN der Text verständlich bleiben muss:

- Nur parallel, nie 100 %.

## 14. Qualitätskontrolle

1. Text verständlich?
2. Keine schmerzhafte Schärfe?
3. Pegel kontrolliert?

## 15. Lern- und Speicherregeln

- Rezept-ID, Art, Grad, Mischverhältnis, Abschnitt, Bewertung

## 16. Produktionsziel

Der Agent muss Stimmverzerrung gezielt dosieren, die Art zum Ausdruck wählen und in LMMS oder ffmpeg umsetzen können.
