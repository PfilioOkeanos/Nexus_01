# KLANGREZEPT KR-0123 – VOCAL CHOP

## 01. Allgemeine Definition

**Klangart:** Vocal Chop  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Zerschnittene, neu angeordnete Gesangsfetzen als Melodie oder Rhythmus  
**Gegenstück:** Durchgehende Gesangslinie  
**Kombinierbare Klangarten:** Drop, Stutter, Glitch, Trap Drums, Hook, Beat Cut, Build-up

Vocal Chops entstehen, indem Silben oder kurze Phrasen aus einer Gesangsaufnahme geschnitten, in der Tonhöhe verändert und rhythmisch neu gesetzt werden. Sie ersetzen im Drop oft die Melodie.

## 02. Musikalische Einsatzgebiete

- Drop in Pop, Future Bass, Trap, EDM
- Rhythmische Akzente im Hip-Hop
- Build-up mit immer kürzeren Fetzen

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Fetzenlänge | 1/16–1/4 | Rhythmus |
| Tonhöhe | Auf Skalentöne verschoben | Melodie |
| Formant | Erhalten oder verschoben | Natürlich / fremd |
| Hüllkurve | Kurz, mit Fades | Kein Knacksen |

## 04. Zeitliche Dimensionierung

- Muster über 1–2 Takte, Wiederholung im Drop (8–16 Takte)

## 05. Verlaufskurven

- Build-up: Fetzen werden kürzer (1/4 → 1/8 → 1/16 → 1/32)

## 06. Aufbau eines professionellen Mehrschicht-Vocal-Chops

### Layer 01 – Geschnittene Silben (Sampler)

### Layer 02 – Oktav-Dopplung

### Layer 03 – Hall und Delay auf einem Send

### Layer 04 – Stutter-Wiederholungen an Phrasenenden

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Attack | 2–5 ms |
| Release | 10–30 ms |
| Pitch | Je Note gesetzt |
| Filter | Optional öffnend im Build-up |

## 08. Frequenzverteilung

- Hochpass 200 Hz, Präsenz 2–5 kHz, Hauptgesang nicht überdecken

## 09. Effektbearbeitung

### Equalizer / Filter

- Hochpass 200 Hz

### Delay

- 1/8 punktiert

### Reverb

- Kurz, damit die Chops rhythmisch bleiben

## 10. Emotionale Klangrezepte

### Variante A – Melodischer Drop-Chop

- Silben als Lead-Melodie im Drop

### Variante B – Rhythmischer Chop

- Kurze Fetzen auf Off-Beats

### Variante C – Fremdartiger Chop

- Formant verschoben, mit Glitch

## 11. Endpunkt und Spannungsauflösung

- Drop-Melodie, Hook, Stutter-Ende

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Gesangs-Stem als Sample in AudioFileProcessor (Start/Ende je Fetzen)

### Spuren

- Mehrere AudioFileProcessor-Instanzen je Silbe, Noten im Piano-Roll
- Ersatz ohne Stem: SF2-Player GeneralUser GS 0:85 Solo Vox, SF2-Player GeneralUser GS 0:54 Synth Voice

### Andere Programme

**ACE-Step-Tags:** vocal chops, chopped vocals, vocal samples

- **ACE-Step:** Tags in den Stil, „vocal chops in the drop“ im Arrangement.
- **Audacity 4:** Silben ausschneiden, Tonhöhe ändern, neu anordnen.
- **ffmpeg (zwei Fetzen, einer hochgesetzt, aneinandergereiht):**
  `ffmpeg -i vocal.wav -filter_complex "[0]atrim=12.0:12.25,asetpts=N/SR/TB[a];[0]atrim=13.1:13.35,asetpts=N/SR/TB,rubberband=pitch=1.335[b];[a][b]concat=n=2:v=0:a=1" chop.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN Pop, Future Bass, Trap-Drop:

- Variante A oder B im Drop.

WENN der Nutzer „vocal chops“ schreibt:

- Im Drop setzen.

WENN der Hauptgesang gleichzeitig läuft:

- Chops nur in Pausen.

## 14. Qualitätskontrolle

1. Fetzen ohne Knackser?
2. Tonhöhen in der Skala?
3. Hauptgesang bleibt verständlich?

## 15. Lern- und Speicherregeln

- Rezept-ID, Quelle, Schnittpunkte, Tonhöhen, Muster, Bewertung

## 16. Produktionsziel

Der Agent muss aus einer Gesangsspur Chops schneiden, musikalisch anordnen und in LMMS oder mit ffmpeg erzeugen können.
