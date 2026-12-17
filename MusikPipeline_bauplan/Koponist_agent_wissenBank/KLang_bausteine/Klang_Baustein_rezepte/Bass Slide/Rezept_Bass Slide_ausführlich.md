# KLANGREZEPT KR-0125 – BASS SLIDE

## 01. Allgemeine Definition

**Klangart:** Bass Slide  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Gleitende Tonhöhenänderung des Basses zwischen zwei Noten (808-Glide)  
**Gegenstück:** Feste Bassnoten  
**Kombinierbare Klangarten:** 808 Bass, Sub Bass, Trap Drums, Portamento, Pitch Fall, Hi-Hat Roll

Aus dem Nutzerwunsch: „Bass Slides“. Die 808 gleitet hörbar von einer Note zur nächsten – meist eine Quinte oder Oktave, am Ende eines Takts.

## 02. Musikalische Einsatzgebiete

- Trap, Drill, Phonk
- Taktende als Fill
- Übergang in den Refrain

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Intervall | Quinte, Oktave, kleine Terz | Spannung |
| Glide-Zeit | 50–300 ms | Weich bis deutlich |
| Richtung | Hoch oder tief | Energie / Absturz |
| Kurve | Linear oder exponentiell | Mechanisch / natürlich |

## 04. Zeitliche Dimensionierung

- 1–2 Slides pro 2 Takte, meist auf der letzten Zählzeit

## 05. Verlaufskurven

| Zeit | Tonhöhe (Oktave aufwärts) |
|---|---:|
| 0 ms | 0 HT |
| 50 ms | +6 HT |
| 100 ms | +12 HT |

## 06. Aufbau eines professionellen Mehrschicht-Bass-Slides

### Layer 01 – 808 mit Portamento

### Layer 02 – Sättigung mitgleitend (gleiche Automation)

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Portamento | 50–300 ms |
| Überlappende Noten | Nötig, damit geglitten wird |

## 08. Frequenzverteilung

- Bleibt im Tiefbass; Obertöne der Sättigung machen den Slide hörbar.

## 09. Effektbearbeitung

### Saturation / Distortion

- Leichte Sättigung für Hörbarkeit

### Limiter

- Slides nach oben nicht lauter als der Rest

## 10. Emotionale Klangrezepte

### Variante A – Oktav-Slide aufwärts (Energie)

### Variante B – Slide abwärts (Schwere, Absturz)

### Variante C – Drill-Slides (viele kurze Glides)

## 11. Endpunkt und Spannungsauflösung

- Zielnote auf der nächsten Eins

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- 808-Spur mit aktivierter Portamento-Funktion (Glide) bzw. überlappenden Noten

### Spuren

- SF2-Player GeneralUser GS 8:80 Sine Wave mit Pitch-Automation AUTO_808_GLIDE
- Alternativ Preset DistortedPMBass

### Andere Programme

**ACE-Step-Tags:** 808 slides, bass slides, gliding 808

- **ACE-Step:** Tags in den Stil.
- **Audacity 4:** Tonhöhe gleitend ändern (Sliding Stretch).
- **ffmpeg (Oktav-Slide 49 → 98 Hz in 0,1 s):**
  `ffmpeg -f lavfi -i "aevalsrc=0.9*sin(2*PI*if(lt(t\,0.1)\,49*t+245*t*t\,7.35+98*(t-0.1)))*exp(-1.5*t):s=44100:d=1" bass_slide.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN 808 Bass vorhanden und Genre Trap/Drill:

- Slides am Taktende.

WENN der Nutzer „bass slides“ schreibt:

- Variante A und B abwechselnd.

WENN der Song ruhig ist:

- Höchstens ein Slide pro 4 Takte.

## 14. Qualitätskontrolle

1. Zielnote stimmt?
2. Glide rhythmisch sauber?
3. Kein Konflikt mit dem Gesang?

## 15. Lern- und Speicherregeln

- Rezept-ID, Intervalle, Glide-Zeit, Positionen, Bewertung

## 16. Produktionsziel

Der Agent muss Bass Slides musikalisch setzen und in LMMS oder ffmpeg umsetzen können.
