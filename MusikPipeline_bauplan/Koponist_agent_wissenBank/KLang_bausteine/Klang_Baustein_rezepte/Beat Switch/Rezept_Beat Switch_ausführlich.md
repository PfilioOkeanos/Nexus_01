# KLANGREZEPT KR-0121 – BEAT SWITCH

## 01. Allgemeine Definition

**Klangart:** Beat Switch  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Wechsel zu einem neuen Beat oder Rhythmus mitten im Song  
**Gegenstück:** Durchgehender Beat  
**Kombinierbare Klangarten:** Beat Cut, Sub Drop, Impact, Trap Drums, Half-Time, Reverse Reverb, Stinger

Ein Beat Switch tauscht Schlagzeug, Bass und oft Tempo-Gefühl oder Genre aus – etwa von einer ruhigen Strophe in einen harten Trap-Teil. Aus dem Nutzerwunsch: „Explosive Beat Switch“.

## 02. Musikalische Einsatzgebiete

- Hip-Hop-Songs mit zwei Teilen
- Übergang Strophe → Drop
- Zweite Hälfte eines Songs (neue Energie)

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Vorher | Nachher |
|---|---|---|
| Schlagzeug | Muster A | Muster B |
| Bass | Weich | 808 / Distorted |
| Dichte | Gering | Hoch (explosiv) |
| Übergang | Beat Cut / Impact | Auf der Eins |

## 04. Zeitliche Dimensionierung

- Übergang 1 Schlag bis 1 Takt; neuer Beat mindestens 8 Takte

## 05. Verlaufskurven

- Sprungfunktion: 0 → 100 % auf der Eins; davor optional Beat Cut.

## 06. Aufbau eines professionellen Mehrschicht-Beat-Switch

### Layer 01 – Ende Beat A (Beat Cut oder Beat Decay)

### Layer 02 – Übergang (Reverse Reverb, Riser, Stille)

### Layer 03 – Einschlag (Impact, Sub Drop, Crash)

### Layer 04 – Beat B (z. B. Trap Drums)

## 07. Hüllkurve und Automation

| Automation | Einsatz |
|---|---|
| Lautstärke Beat A | Aus vor dem Switch |
| Lautstärke Beat B | Ein auf der Eins |
| Filter | Optional Tiefpass öffnet in Beat B |

## 08. Frequenzverteilung

- Beat B bringt neue Tiefen (808, Sub) – Kontrast zum dünneren Beat A.

## 09. Effektbearbeitung

### Reverb

- Hall-Fahne von Beat A in den Switch

### Saturation / Distortion

- Explosiv: Sättigung auf dem Einschlag

### Limiter

- Einschlag darf kurz der lauteste Moment sein

## 10. Emotionale Klangrezepte

### Variante A – Explosive Beat Switch

- Beat Cut, Stille, Impact + Sub Drop, Heavy Trap Drums

### Variante B – Gleitender Switch

- Filter-Übergang, Beat B blendet ein

### Variante C – Genre-Switch

- Von Pop/Elektro zu Hip-Hop (oder umgekehrt) mit neuem Tempo-Gefühl

## 11. Endpunkt und Spannungsauflösung

- Neuer Abschnitt mit Beat B

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Zwei Muster (Beat A, Beat B) im Beat/Bassline-Editor, Song-Editor wechselt auf der Eins

### Spuren

- Einschlag: SF2-Player GeneralUser GS 0:55 Orchestra Hit, Sample `misc/hit01.ogg`, Sample `drums/crash01.ogg`
- Beat B: SF2-Player GeneralUser GS 128:25 808/909, Preset TrapKick

### Andere Programme

**ACE-Step-Tags:** beat switch, explosive beat switch, tempo change

- **ACE-Step:** Im Arrangement „explosive beat switch into trap“ am gewünschten Abschnitt.
- **Audacity 4:** Zwei Spuren, harter Schnitt, Impact darüber.
- **ffmpeg (harter Übergang zweier Beats mit 50 ms Überblendung):**
  `ffmpeg -i beat_a.wav -i beat_b.wav -filter_complex "acrossfade=d=0.05" beat_switch.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN der Nutzer „beat switch“ oder „explosive“ schreibt:

- Variante A am genannten Abschnitt (sonst nach der Bridge oder zum Drop).

WENN zwei Genres gemischt werden:

- Variante C, um die Genres zu trennen.

## 14. Qualitätskontrolle

1. Übergang exakt auf der Eins?
2. Ist Beat B deutlich anders (Kontrast)?
3. Kein Pegelsprung, der verzerrt?

## 15. Lern- und Speicherregeln

- Rezept-ID, Position, Beat A/B, Übergangsklänge, Bewertung

## 16. Produktionsziel

Der Agent muss einen Beat Switch dramaturgisch platzieren, Beat A und B kontrastreich gestalten und in LMMS oder mit ffmpeg umsetzen können.
