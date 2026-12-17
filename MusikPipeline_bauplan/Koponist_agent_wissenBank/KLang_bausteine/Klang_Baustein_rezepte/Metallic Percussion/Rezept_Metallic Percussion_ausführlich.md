# KLANGREZEPT KR-0129 – METALLIC PERCUSSION

## 01. Allgemeine Definition

**Klangart:** Metallic Percussion  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Metallische, industrielle Schläge als Rhythmus oder Akzent  
**Gegenstück:** Hölzerne, organische Percussion  
**Kombinierbare Klangarten:** Trap Drums, Impact, Slam, Resonance, Metallic Atmosphere, Industrial-Bässe, Glitch

Aus dem Nutzerwunsch: „Metallic Percussion“, „Industrial Impacts“, „Metallic Impacts“, „Metallic Resonance“. Schläge auf Blech, Rohre, Ambosse oder synthetische Metallklänge mit unharmonischen Obertönen.

## 02. Musikalische Einsatzgebiete

- Industrial, Dark Electro, Dark Trap
- Science-Fiction, Werkstatt, Raumschiff
- Breakdown mit mechanischer Bedrohung

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Obertöne | Unharmonisch | Metall |
| Anschlag | Sehr hart | Industrie |
| Nachklang | 0,2–3 s | Klein bis groß |
| Ringmodulation | Optional | Synthetisches Metall |

## 04. Zeitliche Dimensionierung

- Einzelschläge als Akzent; Muster über 1–2 Takte als Groove

## 05. Verlaufskurven

- Kurzer Anschlag, exponentieller Nachklang; bei Resonance lang ausklingend

## 06. Aufbau eines professionellen Mehrschicht-Metallic-Percussion

### Layer 01 – Metallschlag (Sample oder Synthese)

### Layer 02 – Tiefer Körper (Taiko, Kick) für Gewicht

### Layer 03 – Resonanz/Hall (Metallic Resonance)

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Attack | 0 ms |
| Decay | 200 ms–3 s |
| Hall-Send | 15–40 % |

## 08. Frequenzverteilung

| Bereich | Verhalten |
|---|---|
| 80–200 Hz | Körper-Layer |
| 1–5 kHz | Metall-Charakter |
| 6–10 kHz | Klirren (dosieren) |

## 09. Effektbearbeitung

### Equalizer / Filter

- Resonanzspitze bei 2–4 kHz betonen

### Reverb

- Industriehalle, metallischer Raum

### Saturation / Distortion

- Für Industrial Impacts

## 10. Emotionale Klangrezepte

### Variante A – Industrial Impacts

- Harte Schläge mit Körper-Layer auf 1 und 3

### Variante B – Metallic Groove

- Kleine Metallklänge als Hi-Hat-Ersatz

### Variante C – Metallic Resonance

- Einzelschlag mit langem Nachklang im Outro

## 11. Endpunkt und Spannungsauflösung

- Nächster Schlag, Nachklang ins Leere

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Eigener FX-Kanal mit Equalizer und ReverbSC

### Spuren

- Samples `misc/metalish_dong01.ogg`, `misc/dong01.ogg`, `misc/hit01.ogg`
- Synthese: Mallets-Plugin, ZynAddSubFX Noises/Metal Sound 1
- Körper: SF2-Player GeneralUser GS 0:116 Taiko Drum

### Andere Programme

**ACE-Step-Tags:** metallic percussion, industrial impacts, metal hits

- **ACE-Step:** Tags in den Stil.
- **Audacity 4:** Tonhöhe ändern, Hall (große Halle).
- **ffmpeg (metallischer Charakter durch Frequenzverschiebung + Echo):**
  `ffmpeg -i schlag.wav -af "afreqshift=shift=180,aecho=0.8:0.6:23|37:0.4|0.3,equalizer=f=3000:t=q:w=2:g=6" metall.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Industrial, Dark Electro, Science-Fiction oder Werkstatt im Text:

- Metallic Percussion als Akzent oder Groove.

WENN der Nutzer „industrial/metallic impacts“ schreibt:

- Variante A.

WENN „metallic resonance“ genannt wird:

- Variante C im genannten Abschnitt.

## 14. Qualitätskontrolle

1. Metallcharakter klar, aber nicht schmerzhaft?
2. Gewicht durch Körper-Layer?
3. Groove sitzt im Beat?

## 15. Lern- und Speicherregeln

- Rezept-ID, Quellen, Layer, Nachklang, Positionen, Bewertung

## 16. Produktionsziel

Der Agent muss metallische Percussion passend zum Thema auswählen, schichten und in LMMS oder ffmpeg erzeugen können.
