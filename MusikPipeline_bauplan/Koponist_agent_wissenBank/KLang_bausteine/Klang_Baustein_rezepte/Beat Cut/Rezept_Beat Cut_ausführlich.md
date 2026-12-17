# KLANGREZEPT KR-0120 – BEAT CUT

## 01. Allgemeine Definition

**Klangart:** Beat Cut  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Plötzliches Wegschneiden des Beats, um Spannung vor einem Einsatz zu erzeugen  
**Gegenstück:** Beat Switch, Drop  
**Kombinierbare Klangarten:** Drop, Sub Drop, Reverse Reverb, Sudden Silence, Vocal Chop, Riser, Impact

Beim Beat Cut fallen Schlagzeug und Bass schlagartig weg; übrig bleiben Gesang, eine Fläche oder Stille. Der folgende Einsatz wirkt dadurch doppelt so stark.

## 02. Musikalische Einsatzgebiete

- Letzter Takt vor dem Drop oder Refrain
- Pointe im Text (Gesang allein)
- Breakdown-Beginn

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Schnitt | Exakt auf einer Zählzeit | Überraschung |
| Was bleibt | Gesang, Pad, Hall-Fahne | Fokus |
| Was fällt | Kick, Snare, Hi-Hats, Bass | Leere |
| Rückkehr | Auf der Eins | Wucht |

## 04. Zeitliche Dimensionierung

| Länge | Einsatz |
|---|---|
| 1 Schlag | Mini-Cut, Akzent |
| 2 Schläge | Vor dem Drop |
| 1–2 Takte | Starke Pointe |

## 05. Verlaufskurven

- Kein Verlauf: harter Schnitt (0 ms). Optional 5–10 ms Fade gegen Knackser.

## 06. Aufbau eines professionellen Mehrschicht-Beat-Cuts

### Layer 01 – Stummschaltung Drum-Bus und Bass

### Layer 02 – Was bleibt

Gesang trocken oder mit Hall-Fahne, Pad leise.

### Layer 03 – Übergangsklang (optional)

Reverse Reverb oder Riser in die Rückkehr.

## 07. Hüllkurve und Automation

| Automation | Wert |
|---|---|
| Drum-Bus-Lautstärke | 100 % → 0 % in 0–10 ms |
| Rückkehr | 0 % → 100 % auf der Eins |

## 08. Frequenzverteilung

- Während des Cuts kein Bass unter 150 Hz – der Einsatz holt ihn zurück.

## 09. Effektbearbeitung

### Reverb

- Hall-Fahne der letzten Note stehen lassen

### Delay

- Echo der letzten Gesangsphrase

### Limiter

- Rückkehr nicht lauter als der übrige Drop

## 10. Emotionale Klangrezepte

### Variante A – Klassischer Pre-Drop-Cut

- 2 Schläge, Gesang allein, dann Drop + Sub Drop

### Variante B – Pointen-Cut

- 1 Takt, letzte Zeile a cappella

### Variante C – Cineastischer Cut

- Alles aus, nur Hall-Fahne, dann Braam

## 11. Endpunkt und Spannungsauflösung

- Drop, Refrain, Beat Switch, Impact

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Drum- und Bass-Spuren auf gemeinsamem FX-Kanal „DrumBus“

### Umsetzung

- Automationsspur AUTO_BEATCUT_DRUMBUS (Lautstärke 100 → 0 → 100)
- Alternativ Muster im Song-Editor für die Cut-Takte entfernen
- Optionaler Übergang: Sample `effects/stop01.ogg` (Bandstopp) oder SF2-Player GeneralUser GS 0:119 Reverse Cymbal

### Andere Programme

**ACE-Step-Tags:** beat cut, beat drop out, a cappella break

- **ACE-Step:** Im Arrangement „beat cuts out, vocals only“ vor dem Drop.
- **Audacity 4:** Bereich im Drum-Stem markieren → Stille erzeugen.
- **ffmpeg (Drum-Stem 32–34 s stumm):**
  `ffmpeg -i drums.wav -af "volume=enable='between(t,32,34)':volume=0" drums_cut.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN ein Drop oder großer Refrain folgt:

- Beat Cut 1–2 Schläge davor.

WENN der Text eine Pointe hat:

- Variante B auf diese Zeile.

WENN der Nutzer „beat cut“ schreibt:

- An den genannten Abschnitt, sonst vor den Drop.

## 14. Qualitätskontrolle

1. Schnitt exakt im Raster, keine Knackser?
2. Bleibt etwas Hörbares (außer bei Absicht)?
3. Rückkehr auf der Eins?

## 15. Lern- und Speicherregeln

- Rezept-ID, Position, Länge, was blieb, Rückkehr-Element, Bewertung

## 16. Produktionsziel

Der Agent muss einen Beat Cut an der richtigen Stelle setzen, das Verbleibende wählen und in LMMS per Automation oder mit ffmpeg auf Stems umsetzen können.
