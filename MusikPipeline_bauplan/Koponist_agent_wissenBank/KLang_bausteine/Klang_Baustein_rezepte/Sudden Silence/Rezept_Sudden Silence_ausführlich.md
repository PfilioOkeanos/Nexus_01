# KLANGREZEPT KR-0128 – SUDDEN SILENCE

## 01. Allgemeine Definition

**Klangart:** Sudden Silence  
**Kategorie:** Beat, Bass und Vocal-Effekte (Trap, Hip-Hop, Electro)  
**Übergeordnete Funktion:** Abrupte vollständige Stille als dramatischer Effekt  
**Gegenstück:** Climax, Wall of Sound  
**Kombinierbare Klangarten:** Beat Cut, Impact, Sub Drop, Braam, Stinger, Reverse Reverb, Beat Decay

Sudden Silence ist das bewusste Weglassen aller Klänge. Sie wirkt nur durch Kontrast zum Lauten davor und zum Einsatz danach. Aus dem Nutzerwunsch: „(Stille.)“ und „Sudden Silence“ im Outro.

## 02. Musikalische Einsatzgebiete

- Vor dem letzten Einschlag (Outro)
- Fake Drop (Stille statt Drop)
- Pointe im Text
- Schock, Tod, Ende einer Verbindung

## 03. Grundprinzipien der Klangerzeugung

| Parameter | Wert | Wirkung |
|---|---|---|
| Schnitt | 0–5 ms | Schock |
| Länge | 0,5–2 s | Spannung |
| Hall-Fahne | Bewusst abgeschnitten oder stehen gelassen | Hart / weich |
| Danach | Einschlag oder neuer Abschnitt | Auflösung |

## 04. Zeitliche Dimensionierung

| Länge | Wirkung |
|---|---|
| 1 Schlag | Atemholen |
| 1 Takt | Spannung |
| 2+ Sekunden | Schock, Ende |

## 05. Verlaufskurven

- Sprungfunktion 100 % → 0 %; Rückkehr ebenfalls als Sprung.

## 06. Aufbau eines professionellen Mehrschicht-Sudden-Silence

### Layer 01 – Alle Spuren stumm (Master-Automation)

### Layer 02 – Optional Hall-Fahne einer letzten Note

### Layer 03 – Einschlag danach (Impact, Sub Drop, Braam)

## 07. Hüllkurve und Automation

| Automation | Wert |
|---|---|
| Master-Lautstärke | 100 % → 0 % in 0–5 ms |
| Rückkehr | Auf der Zählzeit |

## 08. Frequenzverteilung

- Keine. Wichtig: keine Restgeräusche (Rauschen, Hall), sonst ist es keine Stille.

## 09. Effektbearbeitung

### Reverb

- Hall-Sends ebenfalls stumm schalten

### Limiter

- Einschlag danach nicht übersteuern

## 10. Emotionale Klangrezepte

### Variante A – Schock-Stille vor dem Einschlag

- 1–2 s Stille, dann Sub Drop + Impact

### Variante B – Fake Drop

- Build-up → Stille → leiser Abschnitt

### Variante C – Endgültiges Ende

- Stille als letzter Klang des Songs

## 11. Endpunkt und Spannungsauflösung

- Einschlag, neuer Abschnitt oder Songende

## 12. Praktische Umsetzung in LMMS

### Projektparameter

- Master-Kanal mit Lautstärke-Automation

### Umsetzung

- Automationsspur AUTO_SILENCE_MASTER (Sprung auf 0)
- Alternativ alle Muster im Song-Editor an dieser Stelle entfernen
- Einschlag danach: SF2-Player GeneralUser GS 0:55 Orchestra Hit, Sample `misc/hit01.ogg`

### Andere Programme

**ACE-Step-Tags:** sudden silence, dramatic pause, silence before impact

- **ACE-Step:** Im Arrangement „sudden silence“ vor dem letzten Einschlag.
- **Audacity 4:** Bereich markieren → Erzeugen → Stille.
- **ffmpeg (90,0–91,5 s stumm):**
  `ffmpeg -i song.wav -af "volume=enable='between(t,90,91.5)':volume=0" song_stille.wav`

## 13. Intelligente Auswahlregeln für den Agenten

WENN der Liedtext „(Stille)“ oder „Sudden Silence“ enthält:

- Genau dort Stille, 1–2 s.

WENN ein letzter großer Einschlag folgt:

- Variante A.

WENN der Song sanft ist:

- Stille nur als Songende (Variante C).

## 14. Qualitätskontrolle

1. Ist es wirklich still (keine Hall- oder Rauschreste)?
2. Schnitt ohne Knackser?
3. Einsatz danach exakt?

## 15. Lern- und Speicherregeln

- Rezept-ID, Position, Länge, Einschlag danach, Bewertung

## 16. Produktionsziel

Der Agent muss Stille als Gestaltungsmittel gezielt platzieren und in LMMS oder ffmpeg sauber umsetzen können.
