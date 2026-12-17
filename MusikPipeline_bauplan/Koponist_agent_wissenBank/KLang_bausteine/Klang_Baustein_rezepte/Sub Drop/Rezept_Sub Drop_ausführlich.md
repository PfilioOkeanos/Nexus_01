# KLANGREZEPT KR-0112 – SUB DROP

## 01. Allgemeine Definition

**Klangart:** Sub Drop  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Tief abfallender Sinus-Bass, der einen Einsatz körperlich spürbar macht  
**Gegenstück:** Pitch Rise, Riser  
**Kombinierbare Klangarten:** Drop, Impact, Sub Impact, Boom, Beat Switch, 808 Bass, Reverse Reverb, Sudden Silence

Ein Sub Drop ist ein reiner oder leicht gesättigter Sinuston, dessen Tonhöhe nach einem Einschlag schnell nach unten fällt (typisch 60 Hz → 25 Hz). Er wird weniger gehört als gefühlt. Er markiert den Moment, in dem ein Drop, Refrain oder Beat Switch einsetzt, und füllt die Lücke unter dem Impact.

## 02. Musikalische Einsatzgebiete

- Erste Zählzeit eines Drops (Trap, Dubstep, EDM)
- Nach einem Beat Cut oder einer Sudden Silence
- Unter einem cineastischen Impact oder Braam
- Szenenwechsel in Trailern
- Beat Switch im Hip-Hop
- Ende eines Outros („Bass fällt ins Nichts“)

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Verlauf | Wirkung |
|---|---|---|
| Wellenform | Sinus (optional 5–10 % Sättigung) | Reiner Druck ohne Mulm |
| Starttonhöhe | 50–80 Hz | Hörbarer Anfang |
| Endtonhöhe | 20–30 Hz | Gefühlter Absturz |
| Pitch-Kurve | Exponentiell fallend | Natürliches „Fallen“ |
| Lautstärke | Sofort voll, dann langsames Abklingen | Gewicht |
| Stereo | Mono | Club- und Handy-tauglich |

Kernregel: **Der Sub Drop muss in der Tonart sitzen.** Der Startton ist der Grundton oder die Quinte des Songs.

## 04. Zeitliche Dimensionierung

| Dauer | Einsatz |
|---|---|
| 0,5–1 s | Kurzer Akzent im Hip-Hop |
| 1–2 s | Standard-Drop |
| 2–4 s | Cineastischer Einschlag |
| 4–8 s | Outro, Szenenende |

## 05. Verlaufskurven

| Zeit | Tonhöhe (exponentiell) | Lautstärke |
|---|---:|---:|
| 0 % | 60 Hz | 100 % |
| 25 % | 42 Hz | 90 % |
| 50 % | 33 Hz | 70 % |
| 75 % | 27 Hz | 40 % |
| 100 % | 24 Hz | 0 % |

### Weitere Kurven

- Linear: härter, technischer
- Stufenförmig: Glitch-Drop
- Mit kurzem Halteplateau (50 ms) vor dem Fall: mehr Punch

## 06. Aufbau eines professionellen Mehrschicht-Sub-Drops

### Layer 01 – Sinus-Kern

Sinus mit Pitch-Hüllkurve, mono, Tiefpass 120 Hz.

### Layer 02 – Obertöne für kleine Lautsprecher

Gleiche Kurve, leicht gesättigt, Hochpass 80 Hz, −12 dB. Macht den Drop auf Handys hörbar.

### Layer 03 – Transiente

Kurzer Kick oder Klick auf der Eins (Siehe KR-0115 Kick).

### Layer 04 – Raum

Kein Hall auf dem Sub. Hall nur auf dem Transienten-Layer.

## 07. Hüllkurve und Automation

| Parameter | Wert |
|---|---|
| Attack | 0–5 ms |
| Hold | 0–50 ms |
| Decay | 1–2 s |
| Sustain | 0 % |
| Release | 100–300 ms |
| Pitch-Hüllkurve | −24 bis −36 Halbtöne über 1–2 s |

## 08. Frequenzverteilung

| Bereich | Verhalten |
|---|---|
| 20–40 Hz | Ziel des Falls, gefühlt |
| 40–80 Hz | Hauptenergie zu Beginn |
| 80–200 Hz | Nur Obertöne (Layer 02) |
| über 200 Hz | Leer |

Regeln: Kick und Sub Drop dürfen nicht gleichzeitig dieselbe Frequenz belegen; Kick über Sidechain kurz vorlassen.

## 09. Effektbearbeitung

### Equalizer / Filter

- Tiefpass 120 Hz auf Layer 01, Hochpass 20 Hz gegen Gleichspannung

### Saturation / Distortion

- Leichte Sättigung (Waveshaper) für Layer 02

### Sidechain

- Kick duckt den Sub Drop 30–60 ms

### Limiter

- Spitzen begrenzen, der Sub Drop darf den Mix nicht zum Clippen bringen

## 10. Emotionale Klangrezepte

### Variante A – Trap-Drop

- 60 → 25 Hz in 1,5 s, Kick obendrauf, danach 808 Bass

### Variante B – Cineastischer Einschlag

- 50 → 20 Hz in 4 s unter Braam und Boom

### Variante C – Dunkles Outro

- 40 → 18 Hz in 6 s, danach Sudden Silence

### Variante D – Glitch-Drop

- Stufenförmiger Fall in 1/16-Schritten, Bitcrush auf Layer 02

## 11. Endpunkt und Spannungsauflösung

- Drop mit vollem Beat
- 808-Bassline übernimmt
- Stille (Outro)
- Nachhall des Impacts

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Tempo des Songs, Spur „SubDrop“ mono auf eigenem FX-Kanal

### Spur 01 – Sinus-Kern

Instrument: Triple Oscillator (Oszillator 1 Sinus) oder SF2-Player GeneralUser GS 8:80 Sine Wave

- Eine Note (Grundton, Oktave 1) auf der Eins des Drops
- Pitch-Automation −24 Halbtöne über 1,5 s (Automationsspur AUTO_SUBDROP_PITCH)
- FX: Equalizer Tiefpass 120 Hz

### Spur 02 – Obertöne

Instrument: Preset HugeGrittyBass, gleiche Note und Automation, Lautstärke −12 dB, FX Waveshaper

### Spur 03 – Transiente

Instrument: Preset KickPower oder Sample `drums/kick_hard01.ogg`

### Andere Programme

**ACE-Step-Tags:** sub drop, sub bass drop, deep bass impact

- **ACE-Step (Erzeugung):** Tags oben in den Stil; im Arrangement „sub drop on the first beat of the drop“.
- **Audacity 4:** Erzeugen → Chirp (Sinus, 60 → 24 Hz, 1,5 s), danach Effekt → Ausblenden.
- **ffmpeg (Bearbeitung/Erzeugung):**
  `ffmpeg -f lavfi -i "aevalsrc=0.8*sin(2*PI*(60*t-9*t*t)):s=44100:d=2" -af "lowpass=f=120,afade=t=out:st=1.2:d=0.8" sub_drop.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN ein Drop, Beat Switch oder Refrain mit Bass einsetzt:

- Sub Drop auf die Eins, Startton = Grundton.

WENN der Song bereits einen 808 Bass hat:

- Sub Drop kurz (≤ 1 s), damit die 808 nicht verdeckt wird.

WENN der Song ruhig oder akustisch ist:

- Keinen Sub Drop, höchstens einen weichen Boom.

WENN der Nutzer „sub drop“, „bass fällt“ oder „drop“ mit Bass nennt:

- Sub Drop setzen.

## 14. Qualitätskontrolle

1. Ist der Fall auf Kopfhörern spürbar und auf Handy-Lautsprechern hörbar (Layer 02)?
2. Sitzt der Startton in der Tonart?
3. Kein Clipping, keine Gleichspannung?
4. Kollidiert der Sub Drop mit der Kick?
5. Mono-kompatibel?

## 15. Lern- und Speicherregeln

- Rezept-ID, Start- und Endtonhöhe, Dauer, Kurvenform
- Tonart, Tempo, Zielabschnitt
- Instrument, Preset, Effekte, Automationen
- Bewertung des Nutzers und Verbesserungen

## 16. Produktionsziel

Der Agent muss einen Sub Drop in Tonart, Länge und Kurve passend zum Einsatz planen, als LMMS-Spur mit Automation bauen, mit ffmpeg erzeugen oder nachbearbeiten und seine Wirkung auf verschiedenen Lautsprechern prüfen können.
