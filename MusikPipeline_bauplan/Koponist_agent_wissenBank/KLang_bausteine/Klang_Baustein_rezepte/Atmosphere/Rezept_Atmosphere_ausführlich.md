============================================================
NEXUS – KLANGREZEPTBIBLIOTHEK
============================================================

NAME: Atmosphere
REZEPT-ID: ATM-001 (Vorschlag)
VERSION: 1.0
KATEGORIE: Atmosphärische Klanggestaltung
UNTERKATEGORIE: Dynamische Klanglandschaften
SOFTWARE: LMMS
ERZEUGUNG: Prozedural / Synthese / Layering
VARIATIONSFÄHIG: Ja
AUTOMATIONSFÄHIG: Ja
WIEDERVERWENDBAR: Ja

============================================================
01 – DEFINITION UND ZIEL
============================================================

Eine Atmosphere ist eine mehrdimensionale Klangumgebung,
die beim Zuhörer das Gefühl erzeugt, sich an einem
bestimmten Ort oder in einem bestimmten emotionalen
Zustand zu befinden.

Sie besteht nicht zwingend aus einer Melodie.

Sie kann aus harmonischen Flächen, Geräuschen, Resonanzen,
Schwingungen, räumlichen Reflexionen und langsamen
Klangveränderungen bestehen.

Eine hochwertige Atmosphere soll sich lebendig anfühlen,
auch wenn keine rhythmischen Instrumente vorhanden sind.

Der Zuhörer soll das Gefühl haben, dass hinter dem
eigentlichen Lied eine weitere Welt existiert.

Mögliche Wirkungen:

- Kosmische Weite
- Einsamkeit
- Geborgenheit
- Nostalgie
- Bedrohung
- Geheimnis
- Fremdartigkeit
- Erhabenheit
- Hoffnung
- Luxus
- Melancholie
- Verzweiflung
- Technologische Überlegenheit
- Organisches Leben
- Unterwasserwelt
- Ewigkeit
- Erwartung
- Unbehagen
- Befreiung
- Überwältigung

============================================================
02 – GRUNDARCHITEKTUR
============================================================

Eine komplexe Atmosphere kann aus folgenden Layern bestehen:

L01 – Harmonic Foundation
      Harmonisches Fundament

L02 – Body Layer
      Klangkörper und Wärme

L03 – Air Layer
      Luftigkeit und Transparenz

L04 – Texture Layer
      Oberflächenstruktur und Klangcharakter

L05 – Movement Layer
      Langsame Bewegung

L06 – Detail Layer
      Einzelne akustische Ereignisse

L07 – Resonance Layer
      Charakteristische Schwingungen

L08 – Space Layer
      Räumliche Tiefe

L09 – Sub Layer
      Tiefenfundament und Gewicht

L10 – Emotional Layer
      Emotional prägende Klangfarbe

Nicht jede Atmosphere benötigt alle zehn Layer.

Einfache Atmosphere:
2–3 Layer

Mittlere Atmosphere:
4–6 Layer

Komplexe Atmosphere:
7–10 Layer

Der Agent darf zusätzliche Layer entwickeln, wenn diese
eine eigenständige akustische Funktion erfüllen.

Mehr Layer bedeuten nicht automatisch höhere Qualität.

============================================================
03 – LMMS-INSTRUMENTE
============================================================

PRIMÄRE INSTRUMENTE:

TripleOscillator:
- Synthetische Flächen
- Sinusschwingungen
- Geräuschtexturen
- Drones
- Resonanzen
- Langsame Klangbewegungen

ZynAddSubFX:
- Komplexe Pads
- Organische Klangfarben
- Chorähnliche Flächen
- Sphärische Klanglandschaften
- Warme harmonische Texturen

AudioFileProcessor:
- Naturgeräusche
- Aufgenommene Geräusche
- Industrielle Texturen
- Umgekehrte Samples
- Wind
- Atem
- Metallische Resonanzen

Organic:
- Orgelartige Flächen
- Harmonische Obertöne
- Spirituelle Klangfarben

BitInvader:
- Experimentelle Wellenformen
- Digitale Texturen
- Fremdartige Klangfarben

EFFEKTE:

- ReverbSC
- Equalizer
- Delay
- Chorus, falls verfügbar
- Flanger, falls verfügbar
- Dual Filter
- Amplifier
- Waveshaper

Externe Plugins dürfen nur verwendet werden, wenn ihre
Verfügbarkeit und Kompatibilität bestätigt wurde.

============================================================
04 – BASISPROJEKT ERZEUGEN
============================================================

Projektname:
ATM_001_Base

Tempo:
120 BPM als Testtempo

Taktart:
4/4

Länge:
8 Takte aktiver Klang
+ ausreichend Takte für den Nachhall

Tonart:
D-Moll als Beispiel

Ein Takt bei 120 BPM:
2 Sekunden

8 Takte:
16 Sekunden

Das Tempo der finalen Atmosphere muss später an das
jeweilige Lied angepasst werden.

Mixerstruktur:

FX01 – ATM_FOUNDATION
FX02 – ATM_BODY
FX03 – ATM_AIR
FX04 – ATM_TEXTURE
FX05 – ATM_MOVEMENT
FX06 – ATM_DETAILS
FX07 – ATM_RESONANCE
FX08 – ATM_SPACE
FX09 – ATM_SUB
FX10 – ATM_EMOTION
FX11 – ATM_MASTER

Alle aktiven Atmosphere-Kanäle an ATM_MASTER weiterleiten.

Direkte Verbindungen zum Hauptmaster deaktivieren,
wenn das Signal bereits über ATM_MASTER geleitet wird.

Doppelte Signalwege vermeiden.

============================================================
05 – HARMONIC FOUNDATION
============================================================

FUNKTION:

Erzeugt die harmonische Grundfläche.
Bestimmt die musikalische Identität der Atmosphere.

INSTRUMENT:
TripleOscillator

OSCILLATOR 1:

Waveform: Triangle
Volume: 45 %
Coarse: 0 Halbtöne
Fine Left: -2 Cent
Fine Right: +2 Cent

OSCILLATOR 2:

Waveform: Sine
Volume: 35 %
Coarse: 0 Halbtöne
Fine Left: 0 Cent
Fine Right: 0 Cent

OSCILLATOR 3:

Waveform: Saw
Volume: 12 %
Coarse: +12 Halbtöne
Fine Left: -5 Cent
Fine Right: +5 Cent

OSC-MODULATION:
Mix + Mix

Die Oszillatoren sollen additiv zusammengemischt werden.

VOLUME ENVELOPE – AKUSTISCHE ZIELWERTE:

Delay:    0 Sekunden
Attack:   2 Sekunden
Hold:     0 Sekunden
Decay:    2 Sekunden
Sustain:  80 %
Release:  3 Sekunden
Amount:   vollständig aktiviert

Die tatsächlichen LMMS-Reglerwerte sind anhand der
installierten Version in diese Zielzeiten zu übersetzen.

Sekundenwerte nicht ungeprüft als XML-Reglerwerte setzen.

FILTER:

Typ: Lowpass
Cutoff: 1500 Hz
Resonanz/Q: niedrig beginnen, ca. 0,7–1,0,
sofern das verwendete Filter diese Skala unterstützt.

FILTERAUTOMATION:

Takt 1:  1000 Hz
Takt 3:  1600 Hz
Takt 5:  2200 Hz
Takt 7:  1400 Hz
Takt 9:   900 Hz

Lineare oder sanfte Kurven verwenden.

HARMONIEBEISPIEL:

Takt 1–4:
D3 – A3 – F4 – E4

Takt 5–8:
D3 – A3 – C4 – E4

MIDI-Notennummern:

D3 = 50
A3 = 57
C4 = 60
E4 = 64
F4 = 65

Oktavbezeichnungen der installierten LMMS-Version prüfen.

EQUALIZER:

Highpass: ungefähr 90 Hz
Lowpass: ungefähr 6500 Hz

REVERB:

Wet-Anteil: 30 %
Raumcharakter: mittel bis groß
Hallfarbe: warm

Der Klang soll weich, tief und räumlich wirken.

============================================================
06 – BODY LAYER
============================================================

FUNKTION:

Verleiht der Atmosphere Substanz und Wärme.

INSTRUMENT:
TripleOscillator oder ZynAddSubFX

TRIPLEOSCILLATOR-BASIS:

OSC 1:
Triangle, 45 %, 0 Halbtöne

OSC 2:
Sine, 25 %, 0 Halbtöne

OSC 3:
Saw, 15 %, +12 Halbtöne

Modulation: Mix

Attack: 1,5 Sekunden
Decay: 2 Sekunden
Sustain: 65 %
Release: 3 Sekunden

Lowpass: 2200 Hz

EQUALIZER:

Unterhalb von 100–150 Hz reduzieren.
Bei dumpfem Klang 200–400 Hz leicht absenken.

REVERB:

Wet: 15–25 %

CHORUS:

Dezenter Anteil.
Langsame Modulation.
Keine extremen Tonhöhenschwankungen.

TONMATERIAL:

Grundton und Quinte der aktuellen Harmonie.

Der Body Layer darf keine unabhängige Melodie erzeugen,
wenn dadurch harmonische Konflikte entstehen.

VARIATIONEN:

Triangle + Sine:
Warm und weich.

Saw + Triangle:
Breit und filmisch.

Saw + Saw:
Elektronisch und dominant.

Square + Triangle:
Künstlich und kantig.

ZynAddSubFX-Pad:
Organisch, komplex oder chorähnlich.

============================================================
07 – AIR LAYER
============================================================

FUNKTION:

Erzeugt Luft, Offenheit und das Gefühl von Entfernung.

INSTRUMENT:
TripleOscillator

OSC 1:
White Noise
Volume: 25 %

OSC 2:
Volume: 0 %

OSC 3:
Volume: 0 %

VOLUME ENVELOPE:

Attack: 2 Sekunden
Sustain: 70 %
Release: 4 Sekunden

EQUALIZER:

Highpass: 1800 Hz
Lowpass: 8000 Hz

Startwerte für Bandbegrenzung.
Bei aggressivem Rauschen obere Frequenzen reduzieren.

REVERB:

Wet: 40 %
Hallfarbe: leicht gedämpft

AUTOMATION:

Takt 1: 20 % des kalibrierten Layer-Pegels
Takt 3: 55 %
Takt 5: 35 %
Takt 7: 70 %
Takt 9: 0 %

Der Air Layer darf nicht wie dauerhaftes Störrauschen
klingen.

Er soll den Raum zwischen den Instrumenten füllen.

VARIATIONEN:

Helle Luft:
Band zwischen 2500 und 10000 Hz.

Dunkle Luft:
Band zwischen 500 und 3500 Hz.

Unterwasser:
Stark gedämpfte Höhen.

Kosmische Luft:
Großer Raum, langsame Bewegungen.

Industrielle Luft:
Zusätzliche metallische Samples.

Organische Luft:
Naturgeräusche oder sehr leise Atemtexturen.

============================================================
08 – TEXTURE LAYER
============================================================

FUNKTION:

Erzeugt die Materialeigenschaften der Klanglandschaft.

Eine Atmosphere kann dadurch beispielsweise metallisch,
kristallin, biologisch oder digital wirken.

INSTRUMENT:

TripleOscillator
BitInvader
AudioFileProcessor

BASIS – SYNTHETISCHE TEXTUR:

OSC 1:
Triangle, 30 %

OSC 2:
Sine, 10 %, +19 Halbtöne

OSC 3:
Noise, 5 %

Modulation: Mix

Attack: 0,8 Sekunden
Decay: 2 Sekunden
Sustain: 45 %
Release: 2,5 Sekunden

Bandpass-Zentrum: 1400 Hz
Resonanz: moderat

FILTERAUTOMATION:

Takt 1:  900 Hz
Takt 3: 1500 Hz
Takt 5: 1100 Hz
Takt 7: 1800 Hz
Takt 9:  900 Hz

REVERB:

Wet: 25–45 %

TEXTURVARIANTEN:

Metallisch:
FM-Synthese, Resonanzen, metallische Samples.

Kristallin:
Sinuswellen, hohe Obertöne, kurze Echos.

Biologisch:
Weiche unregelmäßige Modulation, Atemgeräusche.

Digital:
Kurze Glitches, digitale Impulse, BitInvader.

Vulkanisch:
Tiefes Grollen, Verzerrung, gefiltertes Rauschen.

Mechanisch:
Repetitive, leicht versetzte Geräuschstrukturen.

Eisig:
Hohe, dünne Resonanzen, wenig tiefe Mitten.

Nostalgisch:
Gedämpfte Höhen, sanfte Tonhöhenschwankungen.

Luxuriös:
Saubere, weiche Obertöne und räumliche Tiefe.

Alien:
Ungewöhnliche Wellenformen und unharmonische
Resonanzen bei kontrollierter Lautstärke.

============================================================
09 – MOVEMENT LAYER
============================================================

FUNKTION:

Verhindert, dass eine Atmosphere statisch klingt.

Die Bewegung soll eher wahrgenommen als bewusst
als rhythmisches Element erkannt werden.

MODULIERBARE PARAMETER:

- Filter Cutoff
- Lautstärke
- Panorama
- Tonhöhe
- Resonanz
- Hallanteil
- Delay-Anteil
- Oszillator-Lautstärke

LANGSAME MODULATION:

Frequenz: 0,02–0,15 Hz

Mittlere Bewegung:
0,15–0,5 Hz

Schnelle Bewegung:
0,5–1,5 Hz

Nicht jede Modulation gleichzeitig einsetzen.

BASISBEISPIEL:

Filter:
Zyklusdauer 13 Sekunden
Modulationstiefe ungefähr 15 %

Lautstärke:
Zyklusdauer 9 Sekunden
Modulationstiefe ungefähr 10 %

Panorama:
Zyklusdauer 17 Sekunden
Bewegung maximal +/-20 % von der Mitte

Tonhöhe:
Zyklusdauer 11 Sekunden
Abweichung maximal +/-3 Cent

Unterschiedliche Zykluslängen erzeugen Bewegungen,
die sich nicht ständig identisch wiederholen.

AUTOMATIONSFORMEN:

Sine:
Weich und organisch.

Triangle:
Regelmäßig und kontrolliert.

Random Smooth:
Unvorhersehbar, aber weich.

Step:
Digital und mechanisch.

Crescendo:
Zunehmende Intensität.

Decrescendo:
Abnehmende Intensität.

Random Smooth bei fehlendem Controller durch
zufällig erzeugte, interpolierte Automationspunkte
im Automation Editor nachbilden.

Zufallswerte dürfen keine abrupten Pegelsprünge
verursachen.

============================================================
10 – DETAIL LAYER
============================================================

FUNKTION:

Erzeugt einzelne Ereignisse innerhalb der Klanglandschaft.

MÖGLICHE EREIGNISSE:

- Entfernte Glocken
- Einzelne Klaviertöne
- Metallische Echos
- Digitale Signale
- Kurze Funksprüche
- Kristallartige Impulse
- Entfernte Donnergeräusche
- Leise Atemgeräusche
- Resonanzen
- Reverse Sounds
- Kurze Arpeggios
- Vereinzelte Chorklänge

DETAILFREQUENZ:

Ruhig:
0–2 Ereignisse innerhalb von 8 Takten.

Normal:
2–4 Ereignisse innerhalb von 8 Takten.

Lebendig:
4–8 Ereignisse innerhalb von 8 Takten.

Komplex:
Situationsabhängig, nicht automatisch dichter.

BASISBEISPIEL:

Instrument:
TripleOscillator

OSC 1:
Sine, 40 %

OSC 2:
Triangle, 15 %, +12 Halbtöne

OSC 3:
Sine, 8 %, +19 Halbtöne

Attack: 0,15 Sekunden
Decay: 1 Sekunde
Sustain: 15 %
Release: 2 Sekunden

Beispielnoten:

Takt 2, Schlag 3: A5
Takt 5, Schlag 2: E5
Takt 7, Schlag 4: D5

Delay:
3/16-Notenlänge oder 375 ms bei 120 BPM.
Feedback: 15–25 %.

Reverb:
Wet: 45 %.

Die Details sollen aus der Entfernung zu kommen scheinen.

Der Agent darf die Positionen, Noten, Länge und Lautstärke
verändern, sofern Harmonie und Stimmung erhalten bleiben.

============================================================
11 – RESONANCE LAYER
============================================================

FUNKTION:

Verleiht der Atmosphere eine charakteristische akustische
Identität.

INSTRUMENT:
TripleOscillator

OSC 1:
Sine, 40 %, Grundton

OSC 2:
Sine, 15 %, +12 Halbtöne

OSC 3:
Sine, 8 %, +19 Halbtöne

Modulation: Mix

Attack: 2 Sekunden
Sustain: 70 %
Release: 4 Sekunden

Bandpass oder parametrischer EQ:
An die erzeugte Grundfrequenz beziehungsweise
deren Obertöne anpassen.

Beispielbereiche:

100–250 Hz:
Tiefe, Körperlichkeit, Gewicht.

250–600 Hz:
Mineralisch, körperlich, mechanisch.

600–1200 Hz:
Metallisch, fremdartig.

1200–3000 Hz:
Glasartig, digital, schneidend.

3000–6000 Hz:
Kristallin, hell, fragil.

Diese Frequenzbereiche sind Gestaltungshilfen und keine
festen Zuordnungen.

VARIATIONEN:

Harmonische Resonanz:
Obertöne passend zum Grundton.

Unharmonische Resonanz:
Leicht dissonante Frequenzverhältnisse.

Mineralische Resonanz:
Tiefe und mittlere Schwingungen.

Digitale Resonanz:
Präzise, hohe und schmale Frequenzanteile.

WICHTIG:

Hohe Filterresonanz kann unerwartete Pegelspitzen erzeugen.

Der Agent muss die Wirkung nach dem Rendern kontrollieren.

============================================================
12 – SPACE LAYER
============================================================

FUNKTION:

Erzeugt räumliche Tiefe und räumliche Entfernung.

UMSETZUNG:

Eigener FX-Kanal als Hall-Bus.

ReverbSC hinzufügen.

Bei parallelem Hall-Bus:

Reverb-Effekt vollständig Wet.
Originalsignal bleibt auf dem Quellkanal hörbar.
Hallmenge über die Send-Lautstärke regulieren.

Bei direktem Insert-Effekt:

Wet-Anteil ungefähr 15–50 %.

Nicht versehentlich beide Verfahren gleichzeitig mit
voller Stärke einsetzen.

REVERBSC-PARAMETER:

Input:
Neutraler Ausgangspunkt.

Output:
Neutraler Ausgangspunkt.

Size:
Je nach gewünschter Raumgröße einstellen.

Color:
Frequenzcharakter des Halls bestimmen.

Die genauen Size-Werte sind pluginabhängig.
Sie dürfen nicht direkt als Hallzeit interpretiert werden.

AKUSTISCHE ZIELWERTE:

Kleiner Raum:
0,3–0,8 Sekunden Nachhall.

Mittlerer Raum:
0,8–2 Sekunden.

Großer Raum:
2–4 Sekunden.

Kathedrale:
4–7 Sekunden.

Kosmischer Raum:
5–10 Sekunden oder länger.

Hallzeiten durch Hörtest beziehungsweise Analyse
eines gerenderten Impulses überprüfen.

EQUALIZER NACH DEM HALL:

Highpass: 150–250 Hz
Lowpass: 4500–8000 Hz

Damit tiefe Frequenzen nicht unkontrolliert im Hall
anwachsen.

RÄUMLICHE SCHICHTUNG:

Vordergrund:
Mehr Direktsignal, weniger Hall.

Mittlere Entfernung:
Ausgewogenes Direktsignal und Hall.

Hintergrund:
Weniger Direktsignal, mehr Hall, gedämpfte Höhen.

Die räumliche Tiefe muss durch unterschiedliche
Entfernungen entstehen, nicht nur durch maximalen Hall.

============================================================
13 – SUB LAYER
============================================================

FUNKTION:

Erzeugt Gewicht, Monumentalität und körperlich
wahrnehmbare Tiefe.

OPTIONAL.

Bei vorhandener Kick und Bassline häufig deaktivieren.

INSTRUMENT:
TripleOscillator

OSC 1:
Sine, 50 %

OSC 2:
Aus

OSC 3:
Aus

Panorama:
Mitte

Stereo Detuning:
0

Attack: 2 Sekunden
Sustain: 70 %
Release: 3 Sekunden

BEISPIEL:

D2 = MIDI 38
Grundfrequenz ungefähr 73,4 Hz.

Lowpass: 100–150 Hz
Highpass: 25–35 Hz

Hall:
Kein Hall als Standard.

Der Sub Layer muss deutlich unter dem musikalischen
Hauptbass liegen.

QUALITÄTSREGELN:

- Kein Clipping.
- Kein unkontrolliertes Dröhnen.
- Keine unerwarteten Bassspitzen.
- Keine starken Lautstärkeunterschiede zwischen Noten.
- Bei konkurrierendem Bass Pegel reduzieren oder muten.
- Subfrequenzen mono halten.

Ein zu lauter Sub Layer ist kein Qualitätsmerkmal.

============================================================
14 – EMOTIONAL LAYER
============================================================

FUNKTION:

Verbindet die Atmosphere mit dem emotionalen Inhalt
des Liedes.

MÖGLICHE INSTRUMENTE:

- Klavier
- Weiche Streicher
- Chorartige Pads
- Warme Synthesizer
- Glocken
- Orgelartige Klänge
- Analoge Synth-Flächen

Für akustische Instrumente geeignete vorhandene Presets
oder lizenzierte SoundFonts verwenden.

BEISPIEL:

Einzelne, lange Klaviertöne.

Takt 1: D4
Takt 4: A4
Takt 6: F4
Takt 8: E4

Anschlagstärke:
30–55 auf einer MIDI-Skala von 0–127.

Hall:
Wet 25–40 %.

Die Noten müssen mit der aktuellen Songharmonie
abgeglichen werden.

EMOTIONALE HARMONIEN:

Melancholisch:
Moll, Moll7, Add9.

Hoffnungsvoll:
Dur, Maj7, Add9.

Geheimnisvoll:
Sus2, Sus4, offene Quinten.

Bedrohlich:
Kleine Sekunden, Tritonus, dissonante Intervalle.

Erhaben:
Offene Quinten, Oktaven, weite Akkordlagen.

Nostalgisch:
Maj7, Moll7, sanfte Akkordwechsel.

Futuristisch:
Erweiterte Akkorde und schwebende Obertöne.

Keine Harmonie garantiert eine bestimmte Emotion.

Arrangement, Klangfarbe und Dynamik bestimmen
die tatsächliche emotionale Wirkung mit.

============================================================
15 – MIXING UND PEGELSTRUKTUR
============================================================

Empfohlene relative Layer-Pegel als Ausgangspunkt:

Foundation:   0 dB Referenz
Body:        -5 dB
Air:        -16 dB
Texture:    -13 dB
Movement:   -13 dB
Details:    -12 dB
Resonance:  -16 dB
Sub:        -18 dB
Emotion:     -9 dB

Space:
Über Hall-Send nach Bedarf.

Diese Werte sind relative Ausgangspunkte.

Sie dürfen nicht blind auf Instrumente mit
unterschiedlicher Ausgangslautstärke angewendet werden.

Jeden Layer zunächst einzeln kalibrieren.

Danach Gesamtmischung überprüfen.

FREQUENZAUFTEILUNG:

20–100 Hz:
Sub und tiefe Fundamentanteile.

100–300 Hz:
Wärme und Körper.

300–1000 Hz:
Harmonisches Fundament.

1000–3000 Hz:
Charakter und Details.

3000–8000 Hz:
Textur, Luft und Präsenz.

8000–14000 Hz:
Glanz und Offenheit.

Die Bereiche dürfen sich überschneiden.

Der Agent muss problematische Überlagerungen erkennen.

Bei Gesang:

Atmosphere im Präsenzbereich der Stimme reduzieren.
Insbesondere zwischen ungefähr 1000 und 4000 Hz prüfen.

Keine pauschale starke Absenkung ohne Hörvergleich.

Ausreichend Headroom für das restliche Lied lassen.

============================================================
16 – VARIATIONSBIBLIOTHEK
============================================================

VARIATION 01 – DARK ATMOSPHERE

Tonmaterial: Moll
Filter: dunkel
Resonanz: tief
Bewegung: langsam
Sub: mittel
Hall: groß
Textur: metallisch oder rau

Wirkung:
Bedrohlich, geheimnisvoll, schwer.

------------------------------------------------------------

VARIATION 02 – COSMIC ATMOSPHERE

Tonmaterial: Add9, Maj7, offene Quinten
Filter: weich
Stereo: breit
Bewegung: sehr langsam
Hall: sehr groß
Details: kristallin

Wirkung:
Unendlichkeit, Freiheit, kosmische Weite.

------------------------------------------------------------

VARIATION 03 – NOSTALGIC ATMOSPHERE

Tonmaterial: Maj7, Moll7
Filter: warme, gedämpfte Höhen
Detuning: gering
Instrumente: Klavier, weiche Pads
Textur: optional sehr leises Vinyl
Bewegung: unregelmäßig und sanft

Wirkung:
Erinnerungen, Sehnsucht, Vergänglichkeit.

------------------------------------------------------------

VARIATION 04 – CYBERPUNK ATMOSPHERE

Tonmaterial: Moll, Sus2, erweiterte Akkorde
Textur: digital
Resonanz: metallisch
Bewegung: mittlere Geschwindigkeit
Details: Glitches und elektronische Signale
Bass: kontrolliert, tief

Wirkung:
Neonmetropole, Technologie, künstliche Intelligenz.

------------------------------------------------------------

VARIATION 05 – LUXURY ATMOSPHERE

Tonmaterial: Maj7, Add9
Textur: sauber
Obertöne: weich
Bass: warm und zurückhaltend
Details: elegante Klavier- und Glockentöne
Hall: hochwertig wirkender, kontrollierter Raum

Wirkung:
Eleganz, Exklusivität, Selbstbewusstsein.

------------------------------------------------------------

VARIATION 06 – ALIEN ATMOSPHERE

Tonmaterial: ungewöhnliche Intervalle
Textur: experimentell
Resonanz: unharmonisch
Bewegung: unvorhersehbar
Details: unbekannte Signale

Wirkung:
Fremdartigkeit, Neugier, unbekanntes Leben.

------------------------------------------------------------

VARIATION 07 – ORGANIC ATMOSPHERE

Instrumente: weiche Pads und Naturgeräusche
Bewegung: unregelmäßig
Filter: warm
Textur: atmend, lebendig
Details: Wasser, Blätter oder biologische Geräusche

Wirkung:
Natur, Wachstum, Verbundenheit.

------------------------------------------------------------

VARIATION 08 – INDUSTRIAL ATMOSPHERE

Textur: Metall, Maschinen
Resonanz: tief bis mittig
Bewegung: mechanisch
Filter: wechselnd
Verzerrung: kontrolliert
Hall: große Industriehalle

Wirkung:
Macht, Produktion, Technologie.

------------------------------------------------------------

VARIATION 09 – DIVINE ATMOSPHERE

Instrumente: chorartige Pads, Glocken, Streicher
Tonmaterial: offene Quinten, Dur, Sus-Akkorde
Stereo: breit
Hall: kathedralenartig
Bewegung: sehr langsam

Wirkung:
Erhabenheit, Spiritualität, Ehrfurcht.

------------------------------------------------------------

VARIATION 10 – HORROR ATMOSPHERE

Tonmaterial: Dissonanzen
Resonanz: unharmonisch
Details: vereinzelt und unerwartet
Bewegung: unregelmäßig
Sub: vorsichtig eingesetzt
Textur: rau, instabil

Wirkung:
Unbehagen, Unsicherheit, Angst.

------------------------------------------------------------

VARIATION 11 – GOA ATMOSPHERE

Instrumente: Synth-Pads
Filterbewegung: fließend
Details: psychedelische Sequenzen
Delay: temposynchron
Resonanz: moderat
Stereo: räumlich und beweglich

Wirkung:
Hypnose, Ekstase, Bewusstseinserweiterung.

------------------------------------------------------------

VARIATION 12 – WARRIOR ATMOSPHERE

Instrumente: tiefe Streicher, Synth-Flächen, Chor
Tonmaterial: Moll, Quinten, Oktaven
Resonanz: metallisch
Sub: kontrolliert
Bewegung: zunehmend
Details: entfernte Impacts

Wirkung:
Disziplin, Stärke, Überlegenheit, Kampfbereitschaft.

------------------------------------------------------------

VARIATION 13 – UNDERWATER ATMOSPHERE

Filter: stark gedämpfte Höhen
Bewegung: wellenförmig
Details: entfernte Blasen und Resonanzen
Hall: diffus
Textur: weich

Wirkung:
Tiefe, Isolation, Unterwasserwelt.

------------------------------------------------------------

VARIATION 14 – DESERT ATMOSPHERE

Textur: gefilterter Wind
Instrumente: offene, dünne Synth-Flächen
Bewegung: unregelmäßig
Resonanz: mittig
Details: selten

Wirkung:
Weite, Hitze, Einsamkeit, Vergangenheit.

------------------------------------------------------------

VARIATION 15 – FROZEN ATMOSPHERE

Tonmaterial: offene Intervalle
Textur: kristallin
Details: hohe Sinusresonanzen
Filter: wenig tiefe Mitten
Hall: groß
Bewegung: sehr langsam

Wirkung:
Kälte, Stille, Einsamkeit, Schönheit.

------------------------------------------------------------

VARIATION 16 – APOCALYPTIC ATMOSPHERE

Tonmaterial: Moll und kontrollierte Dissonanz
Textur: Wind, Grollen, Verzerrung
Sub: tief
Details: entfernte Ereignisse
Dynamik: langsam ansteigend

Wirkung:
Untergang, Größe, Hoffnungslosigkeit.

------------------------------------------------------------

VARIATION 17 – DREAM ATMOSPHERE

Tonmaterial: Add9, Sus2, Maj7
Textur: weich
Tonhöhenbewegung: minimal
Hall: groß
Details: schwebend
Attack: langsam

Wirkung:
Traum, Fantasie, Schwerelosigkeit.

------------------------------------------------------------

VARIATION 18 – ANCIENT ATMOSPHERE

Instrumente: Drones, tiefe Flächen, Glocken
Tonmaterial: offene Quinten
Resonanz: mineralisch
Details: seltene Impulse
Hall: steinern und tief

Wirkung:
Vergessene Zivilisationen, Geschichte, Ewigkeit.

============================================================
17 – INTELLIGENTE VARIATIONSSTEUERUNG
============================================================

Der Agent muss neue Atmospheres selbstständig entwickeln.

Dazu werden semantische Steuerparameter verwendet.

Alle folgenden Werte besitzen einen Bereich von 0–100.

brightness
warmth
darkness
tension
movement
organic_character
digital_character
metallic_character
spatial_depth
stereo_width
emotional_intensity
harmonic_complexity
texture_density
detail_density
sub_energy
unpredictability
nostalgia
aggression
evolution_over_time

Diese Werte sind abstrakte Steuerparameter.

Sie sind keine direkten LMMS-Reglerwerte.

Der Agent muss daraus konkrete Instrumente, Filter,
Harmonien, Automationen und Layer-Pegel ableiten.

BEISPIEL:

brightness erhöhen:

- Filter weiter öffnen.
- Helle Obertöne hinzufügen.
- Air Layer vorsichtig verstärken.
- Hallfarbe heller einstellen.

darkness erhöhen:

- Höhen reduzieren.
- Tiefere Noten verwenden.
- Dunklere Texturen auswählen.
- Helle Details reduzieren.

movement erhöhen:

- Automationen intensivieren.
- Modulationsperioden verkürzen.
- Unterschiedliche Filterbewegungen hinzufügen.

nostalgia erhöhen:

- Warme Harmonien auswählen.
- Höhen sanft dämpfen.
- Dezente Tonhöhenschwankungen.
- Klavier oder analoge Pads ergänzen.

aggression erhöhen:

- Stärkere Obertöne.
- Rauere Wellenformen.
- Kontrollierte Verzerrung.
- Schnellere Klangbewegungen.

spatial_depth erhöhen:

- Vordergrund und Hintergrund deutlicher trennen.
- Unterschiedliche Hallräume verwenden.
- Entfernte Details ergänzen.

WICHTIG:

Die Parameter dürfen nicht unabhängig voneinander
blind randomisiert werden.

Eine extrem helle, dunkle, dichte und aggressive
Atmosphere kann widersprüchlich sein.

Der Agent muss zuerst die gewünschte Wirkung verstehen
und daraus kompatible Parameterkombinationen ableiten.

============================================================
18 – RANDOMISIERUNG UND MUTATION
============================================================

Jede erzeugte Atmosphere erhält einen Random Seed.

Beispiel:
Seed: 582741

Damit muss dieselbe Parameterkombination erneut
erzeugbar sein.

Die klangliche Ausgabe kann bei stochastischen
Synthesizern dennoch geringfügig abweichen.

VARIATIONSSTUFEN:

STUFE 01 – MICRO:

- Parameteränderungen bis ungefähr 5 %.
- Kleine Detuning-Änderungen.
- Minimale Filterbewegungen.
- Leichte Pegeländerungen.

STUFE 02 – LIGHT:

- Parameteränderungen bis ungefähr 15 %.
- Andere Automationskurven.
- Veränderte Detailpositionen.
- Leichte Hallvariationen.

STUFE 03 – MEDIUM:

- Parameteränderungen bis ungefähr 30 %.
- Austausch einzelner Layer.
- Andere Wellenformen.
- Neue Akkordlagen.

STUFE 04 – STRONG:

- Deutlich andere Klangarchitektur.
- Austausch mehrerer Instrumente.
- Neue Texturen.
- Veränderte Dynamik.
- Neue Kombinationen von Layern.

STUFE 05 – EXPERIMENTAL:

- Eigenständige Klangarchitektur.
- Neue Syntheseverfahren.
- Ungewöhnliche Modulationen.
- Kombination mehrerer Atmosphere-Typen.

Prozentuale Änderungen beziehen sich auf den erlaubten
Wertebereich des jeweiligen Parameters.

Musikalische Noten, Tonarten und Zeitpositionen
müssen getrennt behandelt werden.

HARTE GRENZEN:

- Keine ungültigen Plugin-Parameter.
- Keine unkontrollierte Resonanz.
- Kein Clipping.
- Keine abrupten Lautstärkesprünge.
- Keine versehentlich disharmonischen Noten.
- Keine Überschreitung des Ressourcenbudgets.

============================================================
19 – AUTOMATION IN LMMS
============================================================

Für jeden dynamisch veränderlichen Parameter:

1. Automation Track im Song Editor erzeugen.
2. Automation Pattern erstellen.
3. Gewünschten Parameter verbinden.
4. Zeitpunkte und Werte festlegen.
5. Interpolationsart auswählen.
6. Start- und Endwerte definieren.
7. Ergebnis kontrollieren.

Manuelle Verbindung:

STRG gedrückt halten.
Gewünschten LMMS-Regler auf das Automation Pattern ziehen.

Bei automatisierter Projekterzeugung:

Vorhandenen LMMS-Adapter verwenden.

Parameterbezeichnungen und Wertebereiche müssen aus
der tatsächlichen Plugin- beziehungsweise
Projektstruktur übernommen werden.

Keine erfundenen XML-Attribute verwenden.

Jede Automation muss mit einem gültigen Zielparameter
verbunden sein.

AUTOMATIONSTYPEN:

Volume Automation
Filter Automation
Pan Automation
Reverb Automation
Resonance Automation
Pitch Automation
Layer Transition Automation

Alle Startwerte explizit definieren.

Widersprüchliche Automationen auf demselben Parameter
vermeiden.

============================================================
20 – KONTEXTABHÄNGIGE SONGINTEGRATION
============================================================

INTRO:

Atmosphere sichtbar im Vordergrund.
Langsame Entwicklung.
Details führen in den Song.

VERSE:

Weniger Dichte.
Platz für Gesang.
Reduzierte Höhen und Mitten bei Bedarf.

PRE-CHORUS:

Filter öffnen.
Bewegung intensivieren.
Emotionale Layer verstärken.

CHORUS:

Breitere Klanglandschaft.
Stärkere harmonische Fläche.
Mehr Energie.

BREAKDOWN:

Rhythmische Layer entfernen.
Räumliche und emotionale Layer hervorheben.

BUILD-UP:

Filteröffnung.
Zunehmende Dichte.
Langsame Verstärkung.
Optional mit Riser kombinieren.

DROP:

Atmosphere nicht gegen Bass und Drums arbeiten lassen.
Sub Layer gegebenenfalls deaktivieren.
Air und Texture erhalten.

BRIDGE:

Neue emotionale Klangfarbe.
Andere räumliche Wahrnehmung.
Reduzierte Dichte.

OUTRO:

Layer schrittweise entfernen.
Filter langsam schließen.
Nachhall vollständig ausklingen lassen.

============================================================
21 – AUTOMATISCHE QUALITÄTSPRÜFUNG
============================================================

Der Agent muss die erzeugte Atmosphere rendern.

Danach technische Analyse durchführen.

PRÜFUNGEN:

- Existiert die Audiodatei?
- Ist die Länge korrekt?
- Ist das Signal hörbar?
- Sind alle geplanten Layer enthalten?
- Liegt digitales Clipping vor?
- Gibt es ungewöhnliche Bassspitzen?
- Gibt es ungewollte Stille?
- Gibt es plötzliche Pegelsprünge?
- Ist der Nachhall abgeschnitten?
- Sind Stereo- und Monowiedergabe verwendbar?
- Ist der Frequenzbereich plausibel?

TECHNISCHE STARTZIELE:

Solo-Atmosphere:
Peak möglichst unter -6 dBFS.

Atmosphere im Gesamtmix:
Pegel entsprechend dem musikalischen Kontext.

Keine automatische Normalisierung auf 0 dBFS.

Tieffrequente Energie:
Mit vorhandener Kick und Bassline abgleichen.

MONOKOMPATIBILITÄT:

Stereo-Signal zusätzlich zu Mono zusammenführen.

Bei starkem Verlust wichtiger Klanganteile:

- Detuning reduzieren.
- Stereo-Phasenverschiebung reduzieren.
- Layer-Panorama kontrollieren.
- Räumliche Effekte korrigieren.

Die technische Prüfung ersetzt keinen Hörtest.

Eine technisch saubere Atmosphere kann musikalisch
langweilig sein.

============================================================
22 – BEWERTUNGS- UND LERNSYSTEM
============================================================

Jede Variante erhält ein eigenes Bewertungsprofil.

BEWERTUNGSKATEGORIEN:

Emotionale Wirkung:       0–10
Klangqualität:            0–10
Räumlichkeit:             0–10
Originalität:             0–10
Musikalische Integration: 0–10
Bewegung:                 0–10
Sauberkeit:               0–10
Wiedererkennungswert:     0–10
Nutzerbewertung:          0–10

Zusätzlich speichern:

- Genre
- Songabschnitt
- Gewünschte Stimmung
- Spezies
- Random Seed
- Instrumentenkonfiguration
- Layer-Konfiguration
- Automationen
- Effektparameter
- Elternvariante
- Durchgeführte Mutationen

BEISPIEL FÜR LERNEN:

Der Nutzer bewertet eine kosmische Atmosphere mit 9/10.

Eigenschaften:

Hohe räumliche Tiefe.
Wenig Geräuschtextur.
Langsame Filterbewegung.
Weiche Add9-Harmonien.
Warme Pads.

Diese Kombination wird für ähnliche Aufgaben bevorzugt.

Sie darf jedoch nicht zur einzigen verwendeten
Klangkombination werden.

EMPFOHLENE AUSWAHLVERTEILUNG:

60 %:
Variationen bereits positiv bewerteter Kombinationen.

25 %:
Neue Kombinationen bekannter Klangbausteine.

15 %:
Experimentelle Klangvariationen.

Diese Verteilung ist konfigurierbar.

Eine niedrige Songbewertung darf nicht automatisch
allen enthaltenen Klangbausteinen zugerechnet werden.

Klangbausteine möglichst zusätzlich einzeln bewerten.

Neue Erkenntnisse zunächst als Lernkandidaten speichern.

Erst nach Prüfung als dauerhaftes Rezeptwissen übernehmen.

============================================================
23 – APORIA-SPEZIESVARIATIONEN
============================================================

DIGITALIDEN:

Nostalgic + Cyberpunk + Cosmic

Beginn:
Warme historische Erinnerung.

Entwicklung:
Digitale Texturen und elektronische Signale.

Finale:
Kosmische Intelligenz und technologische Weite.

------------------------------------------------------------

TECHNOIDEN:

Industrial + Ancient + Alien

Mineralische Resonanz.
Tektonische Tiefe.
Lebendige metallische Schwingungen.

------------------------------------------------------------

CHITINNOIDEN:

Organic + Warrior + Industrial

Biologische Texturen.
Gepanzerte Resonanzen.
Langsame monumentale Entwicklung.
Disziplinierte Klangbewegungen.

------------------------------------------------------------

FLORANOIDEN:

Organic + Divine + Dream

Lebendige Bewegung.
Weiche Schwingungen.
Organische Schönheit.

------------------------------------------------------------

PYROKARIDEN:

Apocalyptic + Warrior + Industrial

Vulkanisches Grollen.
Kontrollierte Verzerrung.
Tiefe Resonanzen.
Zunehmende Intensität.

------------------------------------------------------------

KRYOTHAREN:

Frozen + Ancient + Cosmic

Kristalline Resonanzen.
Gigantische räumliche Tiefe.
Kälte und monumentale Stille.

------------------------------------------------------------

AEROTHANEN:

Cosmic + Divine + Dream

Schwerelosigkeit.
Weite Klangflächen.
Langsame, majestätische Bewegung.

============================================================
24 – EXPORT UND WIEDERVERWENDUNG
============================================================

Zu jeder akzeptierten Atmosphere speichern:

01 – Editierbares LMMS-Projekt (.mmp)
02 – Instrumenten-Presets (.xpf), sofern unterstützt
03 – Vollständiger Atmosphere-Mix (.wav)
04 – Einzelne Layer als WAV
05 – Parameterprofil (.json)
06 – Automationsprofil
07 – Technischer Qualitätsbericht
08 – Bewertungsprofil
09 – Random Seed
10 – Rezeptversion

EXPORT:

Format: WAV
Sample Rate: vorzugsweise 48000 Hz
Bit-Tiefe: 24 Bit oder 32 Bit Float,
sofern installierte Exportversion unterstützt.

Andernfalls höchstwertiges verfügbares WAV-Format.

Keine unnötige verlustbehaftete Zwischenkompression.

Alle Stems müssen am gleichen Zeitpunkt beginnen
und dieselbe Arrangement-Länge besitzen.

Nachhall vollständig erhalten.

Einzelne Layer durch vorhandene Stem-Exportfunktion
oder kontrolliertes Solo-Rendering erzeugen.

Automation und benötigte FX-Busse beim Stem-Rendering
aktiv lassen.

============================================================
25 – ARBEITSABLAUF DES AGENTEN
============================================================

01. Musikalischen Auftrag verstehen.
02. Gewünschte emotionale Wirkung bestimmen.
03. Genre und Songabschnitt identifizieren.
04. Vorhandene Atmosphere-Rezepte durchsuchen.
05. Passende Layer auswählen.
06. Harmonisches Fundament festlegen.
07. Instrumente konfigurieren.
08. Effektketten erzeugen.
09. Automationen entwickeln.
10. Mehrere Varianten erzeugen.
11. Varianten rendern.
12. Technische Qualität prüfen.
13. Musikalische Eignung bewerten.
14. Beste Varianten bereitstellen.
15. Nutzerbewertung erfassen.
16. Geprüfte Erkenntnisse für weitere Generationen nutzen.

============================================================
26 – OBERSTES QUALITÄTSPRINZIP
============================================================

Eine Atmosphere darf niemals ausschließlich deshalb
als hochwertig eingestuft werden, weil sie viele
Instrumente, Effekte oder Automationen verwendet.

Ein einzelner perfekt gestalteter Klang kann
wirkungsvoller sein als zehn schlecht kombinierte Layer.

Der Agent soll nicht möglichst viel Klang erzeugen.

Er soll eine Welt hörbar machen.

============================================================
ENDE DES KLANGREZEPTS
============================================================