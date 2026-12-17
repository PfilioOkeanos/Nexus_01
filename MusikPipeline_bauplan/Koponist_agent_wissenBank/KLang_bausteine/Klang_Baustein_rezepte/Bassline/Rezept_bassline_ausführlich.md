============================================================
NEXUS – KLANGREZEPTBIBLIOTHEK
============================================================

NAME: Bassline
REZEPT-ID: BASS-002 (Vorschlag)
VERSION: 1.0
KATEGORIE: Bass / Rhythmus / Harmonie
SOFTWARE: LMMS
ERZEUGUNG: Prozedurale Synthese und Komposition
VARIATIONSFÄHIG: Ja
AUTOMATIONSFÄHIG: Ja
MELODIEFÄHIG: Ja
GENREÜBERGREIFEND: Ja
BEWERTUNGSFÄHIG: Ja
SAMPLEUNABHÄNGIG: Ja

============================================================
01 – DEFINITION UND ZIEL
============================================================

Eine Bassline ist eine rhythmisch und harmonisch
organisierte Folge tiefer oder tiefer-mittlerer Töne.

Sie bildet die Verbindung zwischen:

- Schlagzeug
- Akkorden
- Melodie
- Gesang
- Musikalischer Dynamik
- Emotionaler Wirkung
- Groove
- Songstruktur

Eine hochwertige Bassline besitzt eine eigene Identität,
ohne den übrigen Instrumenten ihre Funktion zu nehmen.

Sie kann minimalistisch, melodisch, aggressiv,
hypnotisch, verspielt oder hochkomplex sein.

MÖGLICHE WIRKUNGEN:

- Coolness
- Dominanz
- Eleganz
- Aggressivität
- Hypnose
- Euphorie
- Melancholie
- Nostalgie
- Bedrohung
- Spannung
- Bewegung
- Schwerelosigkeit
- Futurismus
- Sexyness
- Luxus
- Rebellion
- Geheimnis
- Verspieltheit
- Monumentalität
- Geschwindigkeit
- Selbstbewusstsein
- Emotionale Tiefe

OBERSTES ZIEL:

Eine Bassline soll nicht lediglich die Grundtöne
der Akkorde wiederholen.

Sie soll dem Lied eine musikalische Persönlichkeit geben.

============================================================
02 – GRUNDARCHITEKTUR
============================================================

Eine Bassline besteht aus zwei miteinander verbundenen
Systemen:

SYSTEM A – SOUND DESIGN

Bestimmt, wie die Bassline klingt.

SYSTEM B – KOMPOSITION

Bestimmt, welche Noten wann und wie gespielt werden.

Der Agent muss beide Systeme getrennt verändern können.

Ein guter Bassklang kann eine schlechte Notenfolge
nicht vollständig ausgleichen.

Eine gute Notenfolge kann durch einen ungeeigneten
Bassklang ihre Wirkung verlieren.

FUNKTIONALE KLANGLAYER:

L01 – SUB CORE
      Tiefes Frequenzfundament.

L02 – BASS BODY
      Hörbarer Klangkörper.

L03 – HARMONIC LAYER
      Obertöne und Wiedererkennungswert.

L04 – ATTACK LAYER
      Anschlag und rhythmische Präzision.

L05 – DISTORTION LAYER
      Rauheit und zusätzliche Energie.

L06 – MOVEMENT LAYER
      Filter-, Lautstärke- und Tonhöhenbewegung.

L07 – TEXTURE LAYER
      Digitale, metallische oder organische Identität.

L08 – STEREO LAYER
      Räumliche Ausdehnung oberer Frequenzen.

L09 – ARTICULATION LAYER
      Slides, Ghost Notes und besondere Anschläge.

Einfache Bassline:
1–2 Layer.

Mehrschichtige Bassline:
3–5 Layer.

Experimentelle Bassline:
5–9 Layer.

Die Anzahl der Layer ist kein Qualitätsmerkmal.

============================================================
03 – LMMS-INSTRUMENTENBIBLIOTHEK
============================================================

TRIPLEOSCILLATOR:

- Sub Bass
- Synth Bass
- Analog Bass
- Goa Bass
- Techno Bass
- Reese Bass
- Wobble Bass
- FM Bass
- 808 Bass
- Acid-artige Bassklänge

MONSTRO:

Sofern installiert:

- Komplexe Oszillatorverbindungen
- Modulationsmatrizen
- FM-Synthese
- Experimentelle Bassklänge
- Mehrdimensionale Klangbewegungen

LB302:

Sofern installiert:

- Acid Bassline
- Resonante elektronische Basssequenzen
- Oldschool Techno
- Acid House
- Goa Trance

ZYNADDSUBFX:

- Organische Bassklänge
- Warme Synthesizer
- Komplexe Obertöne
- Atmosphärische Bassflächen

BITINVADER:

- Digitale Bassklänge
- Experimentelle Wellenformen
- Retro-Electronic
- Glitch Bass

SF2 PLAYER:

- E-Bass
- Kontrabass
- Slap Bass
- Akustische Bassinstrumente

Vorhandene lizenzierte SoundFonts verwenden,
beispielsweise GeneralUser GS.

AUDIOFILEPROCESSOR:

- Bass-Samples
- Aufgenommene Instrumente
- Gesampelte 808s
- Metallische Bassimpulse
- Organische Klangtexturen

KICKER:

- Perkussive Bassimpulse
- Kick-Bass-Hybride
- Kurze Sub-Akzente

Der Agent soll vorhandene Instrumente bevorzugen.

Externe Plugins nur ergänzen, wenn die vorhandenen
Instrumente die gewünschte Funktion nicht erfüllen.

============================================================
04 – BASISPROJEKT
============================================================

Projektname:
BASS_002_Base

Tempo:
120 BPM

Taktart:
4/4

Testtonart:
D-Moll

Testlänge:
8 Takte

FX-MIXER:

FX01 – BASS_SUB
FX02 – BASS_BODY
FX03 – BASS_HARMONICS
FX04 – BASS_ATTACK
FX05 – BASS_DISTORTION
FX06 – BASS_TEXTURE
FX07 – BASS_STEREO
FX08 – BASS_MASTER

Alle Basslayer an BASS_MASTER leiten.

Doppelte Signalwege zum Hauptmaster vermeiden.

Song Editor:

- Instrument Track für jeden benötigten Basslayer
- Piano-Roll-Patterns
- Automation Tracks
- Referenz-Kick
- Referenz-Akkordspur

Die Referenz-Akkordspur dient ausschließlich
zur harmonischen und klanglichen Prüfung.

Sie gehört nicht zwingend zum finalen Bass-Stem.

============================================================
05 – SUB CORE
============================================================

INSTRUMENT:

TripleOscillator

OSC 1:

Waveform: Sine
Volume: 60 %
Coarse: 0 Halbtöne
Fine Left: 0 Cent
Fine Right: 0 Cent
Pan: Mitte
Phase Offset: 0
Stereo Phase Offset: 0

OSC 2:
Volume: 0 %

OSC 3:
Volume: 0 %

Modulation:
Mix

VOLUME ENVELOPE – AKUSTISCHE ZIELWERTE:

Attack: 5 ms
Hold: 0 ms
Decay: 100 ms
Sustain: 80 %
Release: 40 ms
Amount: vollständig aktiviert

Die tatsächlichen LMMS-Reglerwerte müssen über
den vorhandenen Adapter kalibriert werden.

Die Zeitangaben sind keine direkten XML-Werte.

FILTER:

Highpass: ungefähr 20–25 Hz, falls erforderlich.
Lowpass: ungefähr 100–150 Hz.

Bei einem reinen Sinus und passender Grundfrequenz
ist zusätzliche Filterung häufig nicht notwendig.

STEREO:

Zentriert und monokompatibel.

REVERB:

Deaktiviert.

CHORUS:

Deaktiviert.

BEISPIELFREQUENZEN:

C1 = MIDI 24 = 32,70 Hz
D1 = MIDI 26 = 36,71 Hz
E1 = MIDI 28 = 41,20 Hz
F1 = MIDI 29 = 43,65 Hz
G1 = MIDI 31 = 49,00 Hz
A1 = MIDI 33 = 55,00 Hz
B1 = MIDI 35 = 61,74 Hz
C2 = MIDI 36 = 65,41 Hz
D2 = MIDI 38 = 73,42 Hz
E2 = MIDI 40 = 82,41 Hz

Die Oktavbezeichnungen in LMMS können von anderen
MIDI-Systemen abweichen.

Der Adapter muss die tatsächliche Frequenz überprüfen.

FREQUENZFORMEL:

f = 440 × 2^((MIDI_NOTE - 69) / 12)

============================================================
06 – BASS BODY
============================================================

FUNKTION:

Erzeugt den hörbaren Charakter der Bassline.

INSTRUMENT:

TripleOscillator

OSC 1:

Triangle
Volume: 45 %
Coarse: 0

OSC 2:

Saw
Volume: 25 %
Coarse: 0

OSC 3:

Sine
Volume: 15 %
Coarse: +12 Halbtöne

Modulation:

Mix + Mix

VOLUME ENVELOPE:

Attack: 3–10 ms
Decay: 80–180 ms
Sustain: 45–70 %
Release: 30–80 ms

FILTER:

Lowpass: 700–1200 Hz
Resonanz: niedrig bis moderat

Optionaler Highpass:

70–120 Hz, sofern der Sub Core separat existiert.

Der Highpass muss anhand der Grundnote und
der tatsächlichen Frequenzverteilung angepasst werden.

FILTER ENVELOPE:

Kurzer heller Anschlag.
Anschließend weichere, dunklere Klangfarbe.

Attack: 0–10 ms
Decay: 80–180 ms
Sustain: niedrig bis mittel
Release: 30–80 ms

FILTERVERLAUF – BEISPIEL:

Notenbeginn: 1600 Hz
Nach 60 ms: 1000 Hz
Nach 150 ms: 450 Hz

Diese Frequenzen sind akustische Ziele.

LMMS-Cutoff-Envelope entsprechend kalibrieren.

WELLENFORMVARIATIONEN:

Sine + Triangle:
Warm, weich, luxuriös.

Triangle + Saw:
Modern, musikalisch, präsent.

Saw + Square:
Aggressiv, elektronisch, dominant.

Saw + Saw:
Dicht, breit, Reese-artig.

Sine + FM:
Digital, metallisch, experimentell.

Square + Lowpass:
Retro, kantig, elektronisch.

============================================================
07 – HARMONIC LAYER
============================================================

FUNKTION:

Verbessert den Wiedererkennungswert und die
Wahrnehmbarkeit auf kleinen Lautsprechern.

INSTRUMENT:

TripleOscillator

OSC 1:
Triangle, 40 %, +12 Halbtöne.

OSC 2:
Sine, 20 %, +19 Halbtöne.

OSC 3:
Saw, 8 %, +24 Halbtöne.

Modulation:
Mix.

FILTER:

Highpass: 150–250 Hz
Lowpass: 1500–3500 Hz

VOLUME ENVELOPE:

Attack: 5–15 ms
Decay: 80–200 ms
Sustain: 30–60 %
Release: 40–100 ms

STARTPEGEL:

Ungefähr -10 bis -18 dB relativ zum
kalibrierten Hauptbass.

VARIATIONEN:

Weiche Obertöne:
Luxus und Wärme.

Harte Obertöne:
Aggression und Durchsetzungskraft.

Metallische Obertöne:
Industrial und Cyberpunk.

Kristalline Obertöne:
Kosmisch und futuristisch.

Organische Obertöne:
Lebendig und instrumental.

Unharmonische Obertöne:
Fremdartigkeit und Spannung.

============================================================
08 – ATTACK UND ARTIKULATION
============================================================

Der Anschlag bestimmt, wie deutlich sich einzelne
Bassnoten voneinander unterscheiden.

WEICHER ANSCHLAG:

Attack: 15–50 ms.

Geeignet für:

- Ambient
- Emotionale Musik
- Cinematic
- Atmosphärische Bassflächen

PRÄZISER ANSCHLAG:

Attack: 3–10 ms.

Geeignet für:

- Techno
- Goa
- Psytrance
- Funk
- House

AGGRESSIVER ANSCHLAG:

Attack: 1–5 ms.
Zusätzlicher kurzer Obertonimpuls.

Geeignet für:

- Industrial
- Dubstep
- Metal-Hybrid
- Hardstyle

ATTACK LAYER:

TripleOscillator:

Triangle: 35 %
White Noise: 5–15 %

Attack: 2–5 ms
Decay: 20–50 ms
Sustain: 0 %
Release: 10–30 ms

Highpass: 200 Hz
Lowpass: 2000–4500 Hz

Nur bei Bedarf einsetzen.

ARTIKULATIONEN:

Legato:
Fließende Notenübergänge.

Staccato:
Kurze, voneinander getrennte Noten.

Marcato:
Gezielt betonte Noten.

Ghost Note:
Sehr kurze und leise Zwischennote.

Slide:
Gleitender Tonhöhenübergang.

Accent:
Betonung durch Lautstärke, Filteröffnung
oder veränderten Anschlag.

Muted Note:
Gedämpfte, kurze Bassnote.

Sustain Note:
Lange, gehaltene Bassnote.

Der Agent soll Artikulationen kombinieren können.

Eine Bassline mit ausschließlich identischen Anschlägen
klingt häufig steril.

============================================================
09 – NOTENLÄNGE UND GATE
============================================================

Das Gate bestimmt, wie viel eines rhythmischen
Zeitabschnitts tatsächlich mit Klang gefüllt wird.

FORMEL:

Notenlänge = Rasterdauer × Gate-Faktor

Bei 120 BPM:

1/4 Note = 500 ms
1/8 Note = 250 ms
1/16 Note = 125 ms
1/32 Note = 62,5 ms

BEISPIEL:

1/16 Note mit 70 % Gate:

125 ms × 0,7 = 87,5 ms Notenlänge.

GATE-VARIATIONEN:

20–40 %:
Sehr kurz, perkussiv.

40–60 %:
Trocken, rhythmisch, präzise.

60–85 %:
Treibend, kontrolliert.

85–100 %:
Fließend, dicht.

Überlappende Noten:
Nur bewusst für Legato oder Glide verwenden.

Release-Zeit zusätzlich berücksichtigen.

Bei monophon gewünschtem Bass dürfen überlappende
Noten nicht versehentlich Polyphonie erzeugen.

Der Agent muss die Notenlänge an das Tempo anpassen.

Eine bei 90 BPM gut klingende Bass-Hüllkurve
kann bei 150 BPM bereits zu lang sein.

============================================================
10 – RHYTHMISCHE GRUNDARCHITEKTUR
============================================================

Der Agent soll zunächst ein rhythmisches Grundmotiv
erzeugen.

Anschließend wird dieses Motiv musikalisch variiert.

16-STEP-RASTER:

Takt:

01 02 03 04 | 05 06 07 08 |
09 10 11 12 | 13 14 15 16

Jeder Step entspricht einer Sechzehntelnote.

Bei einem klassischen Four-on-the-Floor-Beat
befindet sich die Kick auf:

01, 05, 09, 13

LEGENDE:

X = Bassnote beginnt
- = kein neuer Notenbeginn
G = Ghost Note
A = betonte Bassnote
S = Slide oder Übergangsnote

Die Notenlänge wird separat definiert.

PATTERN 01 – OFFBEAT

- - X - | - - X - |
- - X - | - - X -

Wirkung:
House, Dance, klassischer Techno.

PATTERN 02 – PSYTRANCE ROLLING

- X X X | - X X X |
- X X X | - X X X

Wirkung:
Hypnotisch, schnell, kontinuierlich.

PATTERN 03 – DRIVING EIGHTHS

X - X - | X - X - |
X - X - | X - X -

Wirkung:
Treibend, direkt, Rock und Electronic.

PATTERN 04 – FULL SIXTEENTHS

X X X X | X X X X |
X X X X | X X X X

Wirkung:
Hohe Geschwindigkeit und kontinuierliche Energie.

PATTERN 05 – SYNCOPATED

X - - X | - X - - |
X - X - | - - X -

Wirkung:
Cool, groovig, unvorhersehbar.

PATTERN 06 – FUNK

A - G X | - - A - |
X G - X | - A - G

Wirkung:
Verspielt, selbstbewusst, körperlich.

PATTERN 07 – TRAP

A - - - | - - X - |
- - - X | - - S -

Wirkung:
Weit, dominant, rhythmisch flexibel.

PATTERN 08 – INDUSTRIAL

A X - - | A - X - |
A X - X | - - A -

Wirkung:
Mechanisch, aggressiv, militärisch.

PATTERN 09 – HEARTBEAT

X X - - | - - - - |
X X - - | - - - -

Wirkung:
Organisch, gespannt, emotional.

PATTERN 10 – SPARSE CINEMATIC

A - - - | - - - - |
X - - - | - - - -

Wirkung:
Monumental, zurückhaltend, dramatisch.

PATTERN 11 – BREAKBEAT

X - - X | - - X - |
- X - - | X - - X

Wirkung:
Gebrochen, dynamisch, urban.

PATTERN 12 – GALLOP

X - X X | X - X X |
X - X X | X - X X

Wirkung:
Kämpferisch, treibend, Metal-Hybrid.

PATTERN 13 – DIGITAL GLITCH

X - X X | - G - X |
X X - - | G - X -

Wirkung:
Technologisch, futuristisch, unregelmäßig.

PATTERN 14 – HYPNOTIC PULSE

A - X - | X - X - |
A - X - | X - X -

Wirkung:
Meditativ, hypnotisch, kontrolliert.

PATTERN 15 – HALF-TIME

A - - - | - - - X |
- - A - | - X - -

Wirkung:
Schwer, dominant, langsam empfunden.

Der Agent darf neue Patterns erzeugen.

Jedes Pattern benötigt:

- Musikalischen Schwerpunkt
- Rhythmische Funktion
- Bewusste Pausen
- Geeignete Artikulation
- Bezug zum Schlagzeug

============================================================
11 – HARMONISCHE KOMPOSITION
============================================================

Die Bassline muss mit den vorhandenen Akkorden
und der gewünschten musikalischen Wirkung
abgestimmt werden.

BEISPIELTONART:

D-Moll

Tonmaterial:

D – E – F – G – A – Bb – C

BEISPIELAKKORDFOLGE:

Dm | Bb | F | C

GRUNDTÖNE:

D | Bb | F | C

KOMPOSITIONSMETHODE 01 – ROOT NOTE

Ausschließlich Grundtöne.

Wirkung:
Stabil, kraftvoll, minimalistisch.

KOMPOSITIONSMETHODE 02 – ROOT AND FIFTH

Grundton und Quinte.

Wirkung:
Offen, erhaben, kämpferisch.

KOMPOSITIONSMETHODE 03 – OCTAVE MOVEMENT

Grundton und Oktave.

Wirkung:
Energetisch, tanzbar, modern.

KOMPOSITIONSMETHODE 04 – CHORD TONES

Grundton, Terz, Quinte und gegebenenfalls Septime.

Wirkung:
Melodisch, harmonisch, musikalisch.

KOMPOSITIONSMETHODE 05 – WALKING BASS

Schrittweise Verbindung zwischen Akkorden.

Wirkung:
Organisch, Jazz, Swing, Funk.

KOMPOSITIONSMETHODE 06 – CHROMATIC APPROACH

Kurze chromatische Annäherung an einen Zielton.

Wirkung:
Spannung, Eleganz, Bewegung.

Chromatische Noten bewusst als Durchgang verwenden.

KOMPOSITIONSMETHODE 07 – PEDAL TONE

Gehaltener oder wiederholter Grundton,
während sich andere Harmonien verändern.

Wirkung:
Hypnose, Spannung, Monumentalität.

KOMPOSITIONSMETHODE 08 – OSTINATO

Wiederkehrendes melodisches Grundmotiv.

Wirkung:
Wiedererkennung, Spannung, Ausdauer.

KOMPOSITIONSMETHODE 09 – COUNTER MELODY

Bassline bildet eine eigene Gegenmelodie.

Wirkung:
Emotional, anspruchsvoll, lebendig.

Die Bassline darf dabei nicht dauerhaft mit
dem Hauptgesang konkurrieren.

KOMPOSITIONSMETHODE 10 – CALL AND RESPONSE

Zwei unterschiedliche Bassmotive antworten
aufeinander.

Wirkung:
Verspielt, intelligent, abwechslungsreich.

KOMPOSITIONSMETHODE 11 – MODAL BASSLINE

Tonmaterial einer bestimmten Skala verwenden.

Beispiele:

Phrygisch:
Dunkel, fremdartig.

Dorisch:
Melancholisch und zugleich beweglich.

Lydisch:
Schwebend, kosmisch.

Harmonisch Moll:
Dramatisch, geheimnisvoll.

Die Akkorde müssen zur gewählten Skala passen.

============================================================
12 – VOLLSTÄNDIGES BASISPATTERN
============================================================

TEST:

Tempo: 120 BPM
Tonart: D-Moll
Länge: 4 Takte

Akkorde:

Dm | Bb | F | C

NOTENDEFINITION:

Step = Position innerhalb eines Taktes.
MIDI = Standard-MIDI-Notennummer.
Gate = Anteil einer Sechzehntelnote.
Velocity = MIDI-Referenzskala 0–127.

Velocity durch den LMMS-Adapter in die tatsächliche
Notenlautstärke des Projekts übersetzen.

TAKT 1 – Dm:

Step 01: D2  MIDI 38  Gate 140 %  Velocity 105
Step 04: D2  MIDI 38  Gate  70 %  Velocity 82
Step 06: A2  MIDI 45  Gate 100 %  Velocity 90
Step 09: D2  MIDI 38  Gate 160 %  Velocity 110
Step 13: F2  MIDI 41  Gate  70 %  Velocity 85
Step 15: A1  MIDI 33  Gate  60 %  Velocity 75

TAKT 2 – Bb:

Step 01: Bb1 MIDI 34  Gate 140 %  Velocity 105
Step 04: Bb1 MIDI 34  Gate  70 %  Velocity 80
Step 06: F2  MIDI 41  Gate 100 %  Velocity 92
Step 09: Bb1 MIDI 34  Gate 160 %  Velocity 108
Step 13: D2  MIDI 38  Gate  70 %  Velocity 83
Step 15: C2  MIDI 36  Gate  60 %  Velocity 72

TAKT 3 – F:

Step 01: F2  MIDI 41  Gate 140 %  Velocity 105
Step 04: F2  MIDI 41  Gate  70 %  Velocity 84
Step 06: C2  MIDI 36  Gate 100 %  Velocity 92
Step 09: F2  MIDI 41  Gate 160 %  Velocity 110
Step 13: A2  MIDI 45  Gate  70 %  Velocity 86
Step 15: G2  MIDI 43  Gate  60 %  Velocity 78

TAKT 4 – C:

Step 01: C2  MIDI 36  Gate 140 %  Velocity 105
Step 04: C2  MIDI 36  Gate  70 %  Velocity 82
Step 06: G2  MIDI 43  Gate 100 %  Velocity 90
Step 09: C2  MIDI 36  Gate 160 %  Velocity 110
Step 13: E2  MIDI 40  Gate  70 %  Velocity 84
Step 16: C#2 MIDI 37  Gate  55 %  Velocity 72

C#2 dient als chromatischer Übergang zurück zu D2.

Gate-Werte über 100 % entsprechen hier längeren Noten,
nicht automatisch überlappenden Noten.

Dieses Pattern dient als funktionierender Entwurf
für eine melodisch-synkopierte Bassline.

Nicht als universelles Pattern für jedes Genre verwenden.

============================================================
13 – GROOVE UND HUMANIZATION
============================================================

Eine Bassline erhält Charakter durch das Zusammenspiel
von Timing, Akzenten, Notenlänge und Pausen.

PARAMETER:

- Micro Timing
- Swing
- Velocity
- Gate
- Accent Position
- Ghost Notes
- Artikulation
- Rhythmische Verschiebung

HUMANIZATION-STUFEN:

LEVEL 0 – MACHINE:

Timing: exakt.
Velocity: weitgehend konstant.

Geeignet für Psytrance und mechanischen Industrial.

LEVEL 1 – CONTROLLED:

Timing: +/- 1–3 ms.
Velocity: geringe Variation.

Geeignet für modernen Techno.

LEVEL 2 – NATURAL:

Timing: +/- 3–8 ms.
Velocity: musikalisch abgestuft.

Geeignet für Pop und elektronische Hybridmusik.

LEVEL 3 – GROOVE:

Timing: +/- 5–15 ms.
Gezielte Akzente und Ghost Notes.

Geeignet für Hip-Hop, Funk und Soul.

LEVEL 4 – HUMAN PERFORMANCE:

Timing und Anschlag nach musikalischer Phrase.

Geeignet für organische Bassinstrumente.

SWING:

50 %:
Gerades Raster.

54–57 %:
Leichter Groove.

58–62 %:
Deutliches Swing-Gefühl.

63–67 %:
Starker Swing, teilweise triolischer Charakter.

Swing bezieht sich hier auf die zeitliche
Unterteilung eines Notenpaares.

Wenn LMMS keine entsprechende direkte Swing-Funktion
für das gewählte Pattern bereitstellt:

Notenpositionen gezielt verschieben.

Kick, Bass und Percussion gemeinsam abstimmen.

Keine unabhängige Zufallsverschiebung aller Instrumente.

============================================================
14 – SLIDES UND PITCH GLIDES
============================================================

Ein Slide verbindet zwei Tonhöhen gleitend.

Besonders geeignet für:

- Trap
- 808 Bass
- Acid
- Goa
- Dubstep
- Hip-Hop
- Funk
- Cyberpunk

SLIDE-VARIANTEN:

MICRO SLIDE:

0,5–1 Halbton.
20–80 ms.

QUICK GLIDE:

2–5 Halbtöne.
40–120 ms.

OCTAVE GLIDE:

12 Halbtöne.
80–250 ms.

SLOW EMOTIONAL GLIDE:

2–7 Halbtöne.
200–600 ms.

DOUBLE GLIDE:

Mehrere aufeinanderfolgende Tonhöhenbewegungen.

REVERSE GLIDE:

Von einer tiefen Frequenz aufwärts.

LMMS-UMSETZUNG:

Methode A:

Notenbezogene Detuning-Automation im Piano Roll,
sofern das Instrument diese unterstützt.

Methode B:

Pitch-Automation auf einem monophon verwendeten
Instrument.

Methode C:

Instrumenteneigene Slide- oder Glide-Funktion,
sofern vorhanden.

Methode D:

Separater Übergangs-Layer.

Sub und Body müssen zusammenpassen.

Keine ungewollte Verdoppelung mehrerer Bassnoten.

Der Zielton muss zur aktuellen Harmonie passen.

============================================================
15 – FILTERBEWEGUNG
============================================================

Statische Basslines können durch kontrollierte
Filterbewegungen erheblich lebendiger werden.

AUTOMATION 01 – SLOW EVOLUTION

Takt 1: Cutoff 300 Hz
Takt 2: Cutoff 450 Hz
Takt 3: Cutoff 700 Hz
Takt 4: Cutoff 1100 Hz
Takt 5: Cutoff 400 Hz

Wirkung:
Langsame Entwicklung.

AUTOMATION 02 – RHYTHMIC FILTER

Filteröffnung auf einzelnen Noten.

Normale Note: 450 Hz.
Betonte Note: 1000 Hz.
Ghost Note: 250 Hz.

Wirkung:
Groove und Artikulation.

AUTOMATION 03 – WOBBLE

Periodische Filterbewegung zwischen:

200 und 1500 Hz.

Modulationsdauer:

1/4, 1/8, 1/16 oder 1/32 Note.

Wirkung:
Psychedelisch, Dubstep, aggressiv.

AUTOMATION 04 – ACID RESONANCE

Kontrollierte Kombination aus:

- Filter Cutoff
- Resonanz
- Accent
- Slide
- Notenlänge

Wirkung:
Hypnotisch und lebendig.

AUTOMATION 05 – ORGANIC MOVEMENT

Langsame, unregelmäßige Veränderung.

Zyklusdauer:
2–12 Sekunden.

Wirkung:
Atmend und organisch.

AUTOMATION 06 – SECTION TRANSITION

Verse:
Dunkler und zurückhaltender.

Pre-Chorus:
Zunehmende Filteröffnung.

Chorus:
Heller und energiereicher.

Breakdown:
Stark gedämpft oder reduziert.

Drop:
Voller Klangcharakter.

LMMS-UMSETZUNG:

Automation Track erstellen.
STRG gedrückt halten.
Automatisierbaren Regler auf das Pattern ziehen.
Kontrollpunkte und Interpolation konfigurieren.

Sub Core nicht unnötig durch starke Filterbewegungen
destabilisieren.

============================================================
16 – DISTORTION UND SATURATION
============================================================

FUNKTION:

Erzeugt zusätzliche Obertöne und erhöht die
Wahrnehmbarkeit des Basses.

EFFEKTKETTE:

Bass Body
-> Highpass
-> Waveshaper
-> Equalizer
-> Ausgangspegel

SUB CORE:

Möglichst sauber halten.

SATURATION-STUFEN:

STUFE 0:
Keine Verzerrung.

STUFE 1:
Sanfte Sättigung.

STUFE 2:
Warme, analoge Charakteristik.

STUFE 3:
Deutlich rauer Bass.

STUFE 4:
Aggressiver Industrial Bass.

STUFE 5:
Experimenteller, stark verzerrter Bass.

Der Agent soll einen separaten Verzerrungslayer
bevorzugen, wenn Subfrequenzen sauber bleiben müssen.

WAVESHAPER:

Mit neutraler Kennlinie beginnen.

Sanfte S-Kurve:
Warme Sättigung.

Stärkere Abflachung:
Aggressivere Verzerrung.

Asymmetrische Kennlinie:
Veränderte Obertonstruktur.

Nachbearbeitung:

Highpass: ungefähr 100–180 Hz.
Lowpass: ungefähr 2500–7000 Hz.

Die Grenzwerte an den Klang anpassen.

Auf DC-Offset und unerwartete Pegelsprünge prüfen.

============================================================
17 – BASSLINE-VARIATIONSBIBLIOTHEK
============================================================

VARIATION 01 – CLEAN SUB BASSLINE

Waveform:
Sine.

Rhythmus:
Minimalistisch.

Artikulation:
Weich.

Verzerrung:
Keine.

Wirkung:
Tief, sauber, modern.

------------------------------------------------------------

VARIATION 02 – ANALOG BASSLINE

Waveforms:
Triangle und Saw.

Detuning:
1–5 Cent auf geeigneten oberen Oszillatoren.

Filter:
Warmer Lowpass.

Wirkung:
Nostalgisch, organisch, analog.

------------------------------------------------------------

VARIATION 03 – GOA BASSLINE

Waveforms:
Saw und Triangle.

Tempo:
135–150 BPM als Ausgangspunkt.

Rhythmus:
Rolling, Offbeat oder melodische Sequenz.

Gate:
45–75 %.

Attack:
1–5 ms.

Release:
10–30 ms.

Filter:
Beweglich und kontrolliert resonant.

Wirkung:
Hypnotisch, psychedelisch, treibend.

------------------------------------------------------------

VARIATION 04 – PSYTRANCE ROLLING BASS

Waveform:
Primär Saw.

Rhythmus:
Kick-Bass-Bass-Bass.

Tempo:
140–150 BPM.

Filter:
Kurze abfallende Cutoff-Hüllkurve.

Gate:
45–80 %, anhand der Kick-Länge bestimmen.

Sub:
Stabil und zentriert.

Wirkung:
Präzise, schnell, hypnotisch.

------------------------------------------------------------

VARIATION 05 – ACID BASSLINE

Instrument:
LB302 oder resonanter TripleOscillator.

Waveforms:
Saw oder Square.

Rhythmus:
Sechzehntel-Sequenzen.

Besonderheiten:
Accents, Slides und Filterautomation.

Wirkung:
Elektronisch, hypnotisch, rebellisch.

------------------------------------------------------------

VARIATION 06 – 808 BASSLINE

Waveform:
Sine oder Triangle.

Rhythmus:
Langgezogene und synkopierte Noten.

Pitch Glide:
Gelegentlich.

Saturation:
Leicht bis mittel.

Wirkung:
Modern, dominant, schwer.

------------------------------------------------------------

VARIATION 07 – TRAP BASSLINE

Sub:
Tief.

Noten:
Wechsel zwischen langen und kurzen Ereignissen.

Slides:
Ausgeprägt.

Pausen:
Bewusst einsetzen.

Wirkung:
Aggressiv, arrogant, selbstbewusst.

------------------------------------------------------------

VARIATION 08 – REESE BASSLINE

Waveforms:
Zwei oder mehrere leicht verstimmte Saw-Oszillatoren.

Detuning:
Ungefähr 5–20 Cent als Ausgangspunkt.

Sub:
Separat und stabil.

Filter:
Dunkel bis mittelhell.

Wirkung:
Dicht, bedrohlich, futuristisch.

------------------------------------------------------------

VARIATION 09 – WOBBLE BASSLINE

Waveforms:
Saw und Square.

Modulation:
Temposynchrone Filterbewegung.

LFO:
Unterschiedliche rhythmische Unterteilungen.

Sub:
Separat.

Wirkung:
Aggressiv, verspielt, rhythmisch.

------------------------------------------------------------

VARIATION 10 – GROWL BASSLINE

Synthese:
FM oder PM.

Bewegung:
Wandernde Resonanzen.

Verzerrung:
Mittel bis stark.

Wirkung:
Raubtierartig, fremdartig, brutal.

------------------------------------------------------------

VARIATION 11 – CYBERPUNK BASSLINE

Waveforms:
Saw, Square, FM.

Rhythmus:
Präzise Synkopen.

Textur:
Digital und metallisch.

Verzerrung:
Mittel bis hoch.

Wirkung:
Arrogant, futuristisch, dominant.

------------------------------------------------------------

VARIATION 12 – INDUSTRIAL BASSLINE

Rhythmus:
Mechanisch und repetitiv.

Klang:
Rau und metallisch.

Akzente:
Hart und kontrolliert.

Wirkung:
Kalt, diszipliniert, kompromisslos.

------------------------------------------------------------

VARIATION 13 – HARD TECHNO BASSLINE

Sub:
Kurz und kraftvoll.

Body:
Verzerrt.

Rhythmus:
Treibend und regelmäßig.

Kick-Konflikte:
Besonders sorgfältig kontrollieren.

Wirkung:
Massiv, kompromisslos, schnell.

------------------------------------------------------------

VARIATION 14 – MELODIC TECHNO BASSLINE

Waveforms:
Triangle und Saw.

Harmonie:
Melodische Akkordverbindungen.

Filter:
Langsame Entwicklung.

Wirkung:
Emotional, modern, euphorisch.

------------------------------------------------------------

VARIATION 15 – DEEP HOUSE BASSLINE

Waveforms:
Sine und Triangle.

Rhythmus:
Offbeat und Synkopen.

Attack:
Weich, aber präzise.

Wirkung:
Cool, warm, luxuriös.

------------------------------------------------------------

VARIATION 16 – FUNK BASSLINE

Instrument:
E-Bass-SoundFont oder Synth Bass.

Techniken:
Ghost Notes, Oktaven, Synkopen, kurze Noten.

Wirkung:
Cool, selbstbewusst, verspielt.

------------------------------------------------------------

VARIATION 17 – SLAP BASSLINE

Instrument:
Geeigneter SoundFont oder synthetischer Bass.

Attack:
Perkussiv und ausgeprägt.

Noten:
Kurze, dynamische Ereignisse.

Wirkung:
Funky, energisch, frech.

------------------------------------------------------------

VARIATION 18 – OLD SCHOOL HIP-HOP

Instrument:
E-Bass oder warmer Synth Bass.

Rhythmus:
Groovig und leicht geswingt.

Textur:
Optional dezent analog.

Wirkung:
Nostalgisch, urban, entspannt.

------------------------------------------------------------

VARIATION 19 – G-FUNK BASSLINE

Waveforms:
Sine, Triangle, gefilterte Saw.

Rhythmus:
Melodisch und synkopiert.

Glide:
Dezent.

Wirkung:
Lässig, luxuriös, selbstbewusst.

------------------------------------------------------------

VARIATION 20 – JAZZ BASSLINE

Instrument:
Kontrabass oder E-Bass.

Komposition:
Walking Bass, Durchgangsnoten.

Timing:
Organisch.

Wirkung:
Intelligent, elegant, musikalisch.

------------------------------------------------------------

VARIATION 21 – NOIR BASSLINE

Instrument:
Kontrabass oder dunkler Synth Bass.

Rhythmus:
Langsam und reduziert.

Harmonie:
Jazz-Akkorde und chromatische Übergänge.

Wirkung:
Geheimnisvoll, erwachsen, luxuriös.

------------------------------------------------------------

VARIATION 22 – METAL HYBRID BASSLINE

Body:
Stark verzerrt.

Sub:
Kontrolliert.

Rhythmus:
Gallop, Achtelnoten, präzise Akzente.

Wirkung:
Kämpferisch, brutal, monumental.

------------------------------------------------------------

VARIATION 23 – CINEMATIC BASSLINE

Noten:
Lang und gezielt.

Layer:
Sub, tiefe Streicher, Synth Body.

Dynamik:
Langsam zunehmend.

Wirkung:
Filmisch, erhaben, gewaltig.

------------------------------------------------------------

VARIATION 24 – COSMIC BASSLINE

Sub:
Sauber und tief.

Obertöne:
Räumlich und weich.

Bewegung:
Langsam, wellenförmig.

Wirkung:
Schwerelos, geheimnisvoll, kosmisch.

------------------------------------------------------------

VARIATION 25 – ORGANIC BASSLINE

Klang:
Warm und atmend.

Timing:
Leicht unregelmäßig.

Modulation:
Langsam und natürlich.

Wirkung:
Lebendig, biologisch, emotional.

------------------------------------------------------------

VARIATION 26 – ALIEN BASSLINE

Synthese:
FM, PM und ungewöhnliche Wellenformen.

Rhythmus:
Experimentell.

Harmonie:
Ungewöhnliche, kontrollierte Intervalle.

Wirkung:
Fremdartig, intelligent, neugierig.

------------------------------------------------------------

VARIATION 27 – GLITCH BASSLINE

Rhythmus:
Kurze Unterbrechungen und wechselnde Unterteilungen.

Pitch:
Stufenartige Veränderungen.

Texture:
Digital.

Wirkung:
Systemfehler, Technologie, Kontrollverlust.

------------------------------------------------------------

VARIATION 28 – EMOTIONAL BASSLINE

Waveforms:
Sine und Triangle.

Harmonie:
Melodische Gegenbewegungen.

Attack:
Weich.

Wirkung:
Sentimental, melancholisch, berührend.

------------------------------------------------------------

VARIATION 29 – LUXURY BASSLINE

Sub:
Sauber.

Body:
Warm und kontrolliert.

Rhythmus:
Präzise, zurückhaltend und groovig.

Wirkung:
Exklusiv, elegant, souverän.

------------------------------------------------------------

VARIATION 30 – TITAN BASSLINE

Sub:
Tief und gewaltig.

Rhythmus:
Langsam, schwer, monumental.

Body:
Metallische oder mineralische Resonanz.

Wirkung:
Gigantische Masse und Überlegenheit.

------------------------------------------------------------

VARIATION 31 – PREDATOR BASSLINE

Attack:
Schnell und präzise.

Rhythmus:
Unregelmäßige kurze Ereignisse.

Pausen:
Spannungsbildend.

Wirkung:
Jagd, Gefahr, kontrollierte Aggression.

------------------------------------------------------------

VARIATION 32 – UNDERWATER BASSLINE

Filter:
Gedämpfte Höhen.

Bewegung:
Wellenförmig.

Sub:
Weich und tief.

Wirkung:
Wasserdruck, Isolation, Tiefe.

------------------------------------------------------------

VARIATION 33 – MINIMAL BASSLINE

Noten:
Wenige.

Variation:
Subtile Veränderungen.

Klang:
Sauber und eigenständig.

Wirkung:
Hypnotisch, erwachsen, intelligent.

------------------------------------------------------------

VARIATION 34 – DRUM AND BASS

Tempo:
165–180 BPM als Ausgangspunkt.

Body:
Reese, Growl oder FM.

Rhythmus:
Mit Breakbeat verzahnt.

Sub:
Separat.

Wirkung:
Schnell, dynamisch, futuristisch.

------------------------------------------------------------

VARIATION 35 – ELECTRO SWING BASSLINE

Instrument:
Kontrabass und elektronischer Body.

Rhythmus:
Swing und Walking Bass.

Wirkung:
Verspielt, nostalgisch, elegant.

------------------------------------------------------------

VARIATION 36 – APOCALYPTIC BASSLINE

Sub:
Lang und tief.

Body:
Verzerrt und rau.

Rhythmus:
Schwer und unregelmäßig.

Texture:
Grollen und metallische Resonanz.

Wirkung:
Untergang, Gewaltigkeit, Bedrohung.

============================================================
18 – INTELLIGENTE VARIATIONSSTEUERUNG
============================================================

Alle semantischen Regler besitzen einen
Wertebereich von 0 bis 100.

sub_energy
bass_body
punch
warmth
brightness
darkness
aggression
distortion
groove
swing
syncopation
note_density
melodic_complexity
harmonic_complexity
rhythmic_complexity
octave_movement
pitch_glide
filter_movement
resonance
metallic_character
organic_character
digital_character
humanization
stereo_width
emotional_intensity
unpredictability
repetition
variation_strength
silence_density
accent_strength

Diese Regler sind keine direkten LMMS-Parameter.

Der Agent übersetzt die gewünschte Wirkung
in musikalische und technische Entscheidungen.

BEISPIEL – GROOVE ERHÖHEN:

- Akzente gezielt verschieben.
- Synkopen ergänzen.
- Ghost Notes einsetzen.
- Notenlängen verändern.
- Kick und Bass rhythmisch verzahnen.
- Leichte Timingvariationen erzeugen.

BEISPIEL – DOMINANZ ERHÖHEN:

- Hauptmotive vereinfachen.
- Starke Akzente setzen.
- Harmonische Obertöne verstärken.
- Dynamischen Kontrast erhöhen.
- Bewusste Pausen verwenden.

Nicht ausschließlich Lautstärke erhöhen.

BEISPIEL – MELODIC COMPLEXITY ERHÖHEN:

- Akkordtöne ergänzen.
- Gegenbewegungen erzeugen.
- Oktavsprünge einsetzen.
- Übergangsnoten verwenden.
- Motive miteinander verbinden.

BEISPIEL – DIGITAL CHARACTER ERHÖHEN:

- FM und PM verwenden.
- Präzises Timing bevorzugen.
- Filterbewegungen stufenartig gestalten.
- Kontrollierte Glitch-Ereignisse ergänzen.

BEISPIEL – NOSTALGIE ERHÖHEN:

- Warme Synthesizer verwenden.
- Dezentes Detuning.
- Melodische Akkordverbindungen.
- Leicht organisches Timing.
- Gedämpfte Höhen.

BEISPIEL – HYPNOSE ERHÖHEN:

- Grundmotiv wiederholen.
- Langsame Klangentwicklung.
- Kleine rhythmische Abweichungen.
- Gezielt platzierte Veränderungen.
- Wiedererkennbare Akzentstruktur.

============================================================
19 – MUTATIONSENGINE
============================================================

Der Agent muss Bassklang und Basskomposition
unabhängig voneinander verändern können.

MUTATIONSGRUPPE A – SOUND:

- Wellenform
- Oszillatorverhältnis
- Filter
- Hüllkurve
- Verzerrung
- Obertöne
- Modulation

MUTATIONSGRUPPE B – RHYTHMUS:

- Notenposition
- Gate
- Velocity
- Pause
- Accent
- Swing
- Ghost Note

MUTATIONSGRUPPE C – HARMONIE:

- Oktave
- Akkordton
- Durchgangsnote
- Tonfolge
- Motivtransposition
- Gegenmelodie

MUTATIONSGRUPPE D – ARRANGEMENT:

- Wiederholung
- Variation
- Verdichtung
- Reduktion
- Übergang
- Motivwechsel

MUTATIONSGRUPPE E – EMOTION:

- Wärme
- Spannung
- Aggression
- Melancholie
- Selbstbewusstsein
- Nostalgie

MUTATIONSSTUFEN:

01 – MICRO:

Kleine Parameteränderungen.
Grundmotiv bleibt vollständig erkennbar.

02 – LIGHT:

Einzelne Noten, Akzente und Klangparameter ändern.

03 – MEDIUM:

Neue rhythmische Untervarianten.
Andere Klangfarbe.
Neue Übergangsnoten.

04 – STRONG:

Neue Patternarchitektur.
Andere Synthese.
Deutlich veränderte Komposition.

05 – EXPERIMENTAL:

Neue Kompositionsmethoden.
Ungewöhnliche Rhythmen.
Genreübergreifende Kombinationen.

HARTE GRENZEN:

- Keine ungewollte Übersteuerung.
- Keine ungültigen Notenpositionen.
- Keine unbeabsichtigte Sub-Polyphonie.
- Keine ungewollte Disharmonie.
- Keine unkontrollierten Bassspitzen.
- Keine ungültigen LMMS-Parameter.

Jede Variante erhält einen Random Seed.

Zusätzlich speichern:

- Elternvariante
- Mutationsgruppen
- Veränderte Parameter
- Unveränderte Parameter
- Kompositionsmethode
- Technische Prüfresultate
- Bewertung

============================================================
20 – MUSIKALISCHE MOTIVENTWICKLUNG
============================================================

Die Bassline soll über den Song hinweg eine
musikalische Entwicklung besitzen.

BEISPIEL – 8 TAKTE:

Takt 1:
Grundmotiv A vorstellen.

Takt 2:
Grundmotiv A wiederholen.

Takt 3:
Eine rhythmische Veränderung.

Takt 4:
Übergangsnote oder kurze Pause.

Takt 5:
Grundmotiv A zurückbringen.

Takt 6:
Klangfarbe leicht verändern.

Takt 7:
Energie erhöhen.

Takt 8:
Erkennbarer Übergang zum nächsten Abschnitt.

BEISPIELFORMEN:

A – A – A – B

Einprägsam und klassisch.

A – A' – A – B

Wiedererkennung mit Variation.

A – B – A – C

Melodisch und abwechslungsreich.

A – A' – A'' – A'''

Kontinuierliche Entwicklung.

A – Pause – A – B

Dynamisch und überraschend.

A – B – C – A

Experimentell mit Wiederkehr zum Hauptmotiv.

Der Agent darf nicht bei jeder Wiederholung
sämtliche Noten neu randomisieren.

Wiedererkennung entsteht durch Wiederholung.

Interesse entsteht durch gezielte Veränderung.

============================================================
21 – KICK UND BASSLINE
============================================================

Kick und Bassline teilen häufig denselben
Frequenzbereich.

Die Koordination ist entscheidend für Klangqualität.

METHODE 01 – OFFBEAT:

Bass zwischen den Kick-Ereignissen platzieren.

METHODE 02 – ROLLING:

Kick auf dem ersten Sechzehntel.
Bass auf den folgenden Sechzehnteln.

METHODE 03 – DUCKING:

Bass während der Kick kurz absenken.

Startwerte:

Absenkung: 3–8 dB.
Attack: 0–10 ms.
Release: 50–180 ms.

Falls kein geeignetes Sidechain-Plugin verfügbar ist:

Volume Automation verwenden.

METHODE 04 – FREQUENZTRENNUNG:

Kick und Bass nach ihren tatsächlichen
Frequenzschwerpunkten abstimmen.

METHODE 05 – PHASENKONTROLLE:

Kick und Bass gemeinsam rendern.

Unkontrollierte Addition oder Auslöschung untersuchen.

METHODE 06 – GATE-OPTIMIERUNG:

Bassnoten kürzen, wenn diese ungewollt in
das nächste Kick-Ereignis hineinreichen.

METHODE 07 – SECTION CONTRAST:

Bass vor einem Drop kurz reduzieren.

Anschließend volle Energie zurückbringen.

GOA-/PSYTRANCE-BEISPIEL:

Tempo: 145 BPM.

Eine Sechzehntelnote:
Ungefähr 103,45 ms.

Bass-Gate bei 65 %:
Ungefähr 67,24 ms.

Release:
10–20 ms als Testwert.

Die letzte Bassnote eines Kick-Bass-Zyklus
soll vor der nächsten Kick kontrolliert ausklingen.

Kick-Länge separat berücksichtigen.

============================================================
22 – MIXING UND FREQUENZSTEUERUNG
============================================================

20–40 Hz:

Sehr tiefer Subbass.

40–80 Hz:

Hauptdruck vieler elektronischer Basslines.

80–150 Hz:

Hörbare Tiefe und Kraft.

150–300 Hz:

Wärme und Körper.

300–600 Hz:

Klangcharakter und mögliche Matschigkeit.

600–1500 Hz:

Durchsetzungsfähigkeit und Obertöne.

1500–4000 Hz:

Anschlag, Aggression und Detail.

Diese Bereiche sind Orientierungshilfen.

Die tatsächlichen Frequenzen hängen von
Tonhöhe, Wellenform und Arrangement ab.

RELATIVE LAYER-PEGEL ALS STARTPUNKT:

Sub Core:        0 dB Referenz
Body:           -3 dB
Harmonics:     -12 dB
Attack:        -15 dB
Distortion:    -15 dB
Texture:       -20 dB
Stereo:        -18 dB

Jeden Layer vor Anwendung der relativen
Pegel einzeln kalibrieren.

SUB CORE:

Mono beziehungsweise stark zentriert.

STEREO:

Nur geeignete obere Bassanteile verbreitern.

HALL:

Im Subbereich vermeiden.

Auf Obertönen und Texturen bei Bedarf einsetzen.

KOMPRESSION:

Startwerte bei ungleichmäßiger Dynamik:

Ratio: 2:1 bis 4:1.
Attack: 10–30 ms.
Release: 50–150 ms.
Gain Reduction: ungefähr 2–4 dB.

Nur verwenden, wenn die Bassline tatsächlich
eine Dynamikkorrektur benötigt.

Keinen Kompressor allein wegen des Genres einsetzen.

============================================================
23 – FEHLERDIAGNOSE
============================================================

PROBLEM 01:

Ein einzelner Basston ist zu laut.

MÖGLICHE URSACHEN:

- Filterresonanz auf dieser Frequenz.
- Überlappende Noten.
- Überlagerung mit der Kick.
- Phasenaddition mehrerer Layer.
- Ungeeignete Velocity.
- Clipping.
- Ungleichmäßige Verzerrung.

KORREKTUR:

Betroffenen Zeitpunkt identifizieren.

Einzelne Basslayer analysieren.

Kurzzeitige Energie zwischen 20 und 150 Hz prüfen.

Verdächtige Frequenzen bestimmen.

Nur betroffene Note oder Resonanz korrigieren.

Nicht automatisch die gesamte Bassline absenken.

------------------------------------------------------------

PROBLEM 02:

Bassline dröhnt.

KORREKTUR:

- Release-Zeiten verkürzen.
- Tiefe Resonanzen reduzieren.
- Hall auf Sub entfernen.
- Kick-Überlagerungen prüfen.
- Unnötige Layer entfernen.

------------------------------------------------------------

PROBLEM 03:

Bassline klingt langweilig.

KORREKTUR:

- Akzente variieren.
- Grundmotiv entwickeln.
- Einzelne Pausen ergänzen.
- Filterbewegung erzeugen.
- Oktavsprünge einsetzen.
- Rhythmische Untervarianten entwickeln.

------------------------------------------------------------

PROBLEM 04:

Bassline klingt billig.

KORREKTUR:

- Hüllkurven verfeinern.
- Obertöne gezielt gestalten.
- Unkontrollierte Resonanz reduzieren.
- Artikulation verbessern.
- Statische Velocity vermeiden.
- Klang im Gesamtmix beurteilen.

------------------------------------------------------------

PROBLEM 05:

Bassline verliert in Mono ihre Kraft.

KORREKTUR:

- Sub Detuning entfernen.
- Stereo Phase Offset kontrollieren.
- Breite obere Layer prüfen.
- Phasenauslöschung analysieren.

------------------------------------------------------------

PROBLEM 06:

Bassline überdeckt den Gesang.

KORREKTUR:

- Body- und Obertonpegel untersuchen.
- Harmonische Dichte reduzieren.
- Notenlänge anpassen.
- Frequenzkonflikte gezielt beheben.
- Bassmotive zwischen Gesangsphrasen platzieren.

------------------------------------------------------------

PROBLEM 07:

Bassline hat keine Bewegung.

KORREKTUR:

- Filterautomation.
- Artikulationswechsel.
- Rhythmische Synkopen.
- Dezente Tonhöhenbewegung.
- Accent-Variationen.

------------------------------------------------------------

PROBLEM 08:

Bassline klickt oder kratzt.

KORREKTUR:

- Attack leicht verlängern.
- Release kontrollieren.
- Abrupte Automationssprünge beseitigen.
- Resonanz überprüfen.
- Gewollte Verzerrung von Clipping unterscheiden.

============================================================
24 – SONGABSCHNITTE
============================================================

INTRO:

Bassmotiv zunächst andeuten.
Filter geschlossen.
Sub optional deaktiviert.

VERSE:

Weniger Noten.
Groove und Gesangsverständlichkeit priorisieren.

PRE-CHORUS:

Klangfarbe öffnen.
Rhythmische Spannung erhöhen.

CHORUS:

Wiedererkennbares Hauptmotiv.
Größere harmonische Energie.

BREAKDOWN:

Bassline entfernen oder stark reduzieren.
Einzelne tiefe Impulse möglich.

BUILD-UP:

Filterbewegung.
Zunehmende Notendichte.
Rhythmische Verdichtung.

DROP:

Vollständiger Basscharakter.
Präzise Verzahnung mit der Kick.

BRIDGE:

Alternative Klangfarbe.
Melodische Gegenbewegung.
Neues Bassmotiv.

FINAL CHORUS:

Variation des Hauptmotivs.
Zusätzliche Oktaven oder Akzente.

OUTRO:

Notendichte reduzieren.
Filter schließen.
Layer schrittweise entfernen.

Der Song muss eine erkennbare Entwicklung besitzen.

Nicht dieselbe Bassline unverändert über
das gesamte Lied laufen lassen,
außer die hypnotische Wiederholung ist beabsichtigt.

============================================================
25 – APORIA-SPEZIESVARIATIONEN
============================================================

DIGITALIDEN:

Cyberpunk + Glitch + Analog

Beginn:
Warme nostalgische Synth-Bassline.

Entwicklung:
Präzise digitale Sequenzen.

Finale:
Komplexe FM-Bassmotive und kosmische Obertöne.

Besonderheit:
Entwicklung von menschlicher Nostalgie
zu technologischer Selbstbestimmung.

------------------------------------------------------------

CHITINNOIDEN:

Industrial + Metal Hybrid + Predator

Rhythmus:
Disziplinierter Gallop.

Klang:
Gepanzert, hart, organisch-metallisch.

Akzente:
Präzise und kämpferisch.

Besonderheit:
Rhythmische Motive wie marschierende Legionen.

------------------------------------------------------------

TECHNOIDEN:

Industrial + Goa + Reese

Klang:
Mineralisch und resonant.

Bewegung:
Hypnotische Schwingungen.

Besonderheit:
Lebendige metallische Resonanz.

------------------------------------------------------------

PYROKARIDEN:

Apocalyptic + Growl + Metal Hybrid

Klang:
Vulkanisch, verzerrt, aggressiv.

Rhythmus:
Explosiv mit kontrollierten Pausen.

------------------------------------------------------------

GRAVANTEN:

Titan + Cinematic + Industrial

Klang:
Massiv, tief und schwer.

Rhythmus:
Langsam wirkende, monumentale Akzente.

------------------------------------------------------------

OZEANIDEN:

Underwater + Titan + Organic

Bewegung:
Langsam und wellenförmig.

Klang:
Tief, weich und gewaltig.

------------------------------------------------------------

KRYOTHAREN:

Titan + Cosmic + Minimal

Klang:
Kalt und klar.

Obertöne:
Kristallin.

Rhythmus:
Monumental und zurückhaltend.

------------------------------------------------------------

AEROTHANEN:

Cosmic + Melodic Techno + Emotional

Klang:
Schwebend und weich.

Rhythmus:
Fließend.

Bewegung:
Langsame melodische Entwicklung.

------------------------------------------------------------

FLORANOIDEN:

Organic + Emotional + Luxury

Klang:
Warm, lebendig und weich.

Timing:
Organisch.

Melodie:
Wachsend und sich entfaltend.

Diese Kombinationen dienen als Branding-Vorschläge.

Sie sind keine unveränderlichen Speziesvorgaben.

============================================================
26 – AUTOMATISCHE QUALITÄTSPRÜFUNG
============================================================

Jede erzeugte Bassline muss gerendert und
technisch untersucht werden.

PRÜFUNG 01 – DATEIINTEGRITÄT

- Existiert das Audio?
- Ist es lesbar?
- Ist die Länge korrekt?
- Sind alle benötigten Layer enthalten?

PRÜFUNG 02 – CLIPPING

Keine ungewollte digitale Übersteuerung.

Solo-Bassline:
Peak ungefähr -9 bis -6 dBFS als Startziel.

Ausreichend Headroom für den Gesamtmix.

PRÜFUNG 03 – BASS-PEAKS

Kurzzeitige Energie zwischen 20 und 150 Hz prüfen.

Vergleichbare Noten mit vergleichbaren
Artikulationen gegenüberstellen.

Bei ungewöhnlichen Abweichungen von beispielsweise
mehr als 4–6 dB einen Prüfhinweis erzeugen.

Gewollte Akzente dürfen erhalten bleiben.

PRÜFUNG 04 – HARMONIE

Noten mit Akkorden und Tonart vergleichen.

Bewusst eingesetzte Durchgangsnoten erlauben.

Unbeabsichtigte Konflikte melden.

PRÜFUNG 05 – TIMING

Notenpositionen, Gate und Release prüfen.

Kick-Konflikte erkennen.

PRÜFUNG 06 – MONO

Wichtige Bassanteile dürfen bei Monowiedergabe
nicht weitgehend verschwinden.

PRÜFUNG 07 – FREQUENZVERTEILUNG

Übermäßige Energie unter 20 Hz erkennen.

Dröhnen und extreme Resonanzen untersuchen.

PRÜFUNG 08 – KLICKGERÄUSCHE

Notenbeginn und Notenende untersuchen.

Ungewollte Signalunterbrechungen erkennen.

PRÜFUNG 09 – VARIANTENVIELFALT

Neue Variante mit bestehenden Basslines vergleichen.

Nicht nur Parameterdateien vergleichen.

Zusätzlich rhythmische und melodische
Ähnlichkeit berücksichtigen.

PRÜFUNG 10 – MUSIKALISCHE INTEGRATION

Bassline gemeinsam mit:

- Kick
- Drums
- Akkorden
- Melodie
- Gesang

beurteilen.

PRÜFUNG 11 – LOOP-INTEGRITÄT

Übergang vom letzten zum ersten Takt prüfen.

Keine ungewollten Klicks.

Keine abgeschnittenen Noten.

PRÜFUNG 12 – WIEDERERKENNUNGSWERT

Prüfen, ob ein charakteristisches Motiv vorhanden ist.

Technische Analyse kann musikalische Wirkung
nicht vollständig bewerten.

Ohne Hörtest keine tatsächliche menschliche
Klangbewertung behaupten.

============================================================
27 – BEWERTUNGS- UND LERNSYSTEM
============================================================

BEWERTUNGSKATEGORIEN:

Bassdruck:                0–10
Groove:                    0–10
Klangqualität:            0–10
Melodische Qualität:      0–10
Rhythmische Qualität:     0–10
Originalität:             0–10
Emotionale Wirkung:       0–10
Genre-Eignung:            0–10
Musikalische Integration: 0–10
Wiedererkennungswert:     0–10
Sauberkeit:               0–10
Nutzerbewertung:          0–10

SOUND DESIGN UND KOMPOSITION GETRENNT BEWERTEN.

BEISPIEL:

Bassklang: 9/10
Notenfolge: 5/10
Groove: 6/10

KONSEQUENZ:

Klangarchitektur erhalten.

Rhythmus und Komposition mutieren.

Nicht den vollständigen Bass neu erzeugen.

GEGENBEISPIEL:

Bassklang: 4/10
Notenfolge: 9/10
Groove: 9/10

KONSEQUENZ:

Komposition erhalten.

Neuen Synthesizerklang entwickeln.

BEWERTUNGSABHÄNGIGE AUSWAHL:

60 %:
Variationen positiv bewerteter Kombinationen.

25 %:
Neue Kombinationen bekannter Techniken.

15 %:
Experimentelle Klang- und Kompositionsmethoden.

Diese Verteilung ist ein konfigurierbarer Startwert.

WICHTIG:

Bewertungen dürfen nicht dazu führen,
dass sämtliche zukünftigen Lieder
dieselbe Bassline erhalten.

Originalität muss erhalten bleiben.

Neue Erkenntnisse zunächst als Lernkandidaten
speichern.

Nach Prüfung kontrolliert in die Rezeptbibliothek
übernehmen.

============================================================
28 – EXPORT UND WIEDERVERWENDUNG
============================================================

Zu jeder akzeptierten Bassline speichern:

01 – LMMS-Projekt (.mmp)
02 – Instrumenten-Presets (.xpf)
03 – Vollständiger Bassmix (.wav)
04 – Sub Core (.wav)
05 – Body Layer (.wav)
06 – Harmonic Layer (.wav)
07 – Attack Layer (.wav)
08 – Weitere verwendete Layer (.wav)
09 – Notenfolge (.json)
10 – MIDI-Datei, sofern Export unterstützt
11 – Parameterprofil (.json)
12 – Automationsprofil
13 – Rhythmusprofil
14 – Harmonieprofil
15 – Qualitätsbericht
16 – Bewertungsprofil
17 – Random Seed
18 – Rezeptversion
19 – Elternvariante
20 – Mutationshistorie

AUDIOFORMAT:

WAV.

Sample Rate:
Vorzugsweise 48000 Hz.

Bit-Tiefe:
24 Bit oder 32 Bit Float, sofern unterstützt.

Andernfalls höchstwertiges verfügbares WAV-Format.

Alle Stems zeitlich ausgerichtet exportieren.

Zusätzlich unterscheiden:

LOOP EXPORT:

Exakte Taktlänge.
Nahtloser Übergang.

ARRANGEMENT EXPORT:

Vollständige Songlänge.
Alle Automationen.
Benötigte Release- und Effekt-Tails.

Keine unnötige verlustbehaftete Kompression.

============================================================
29 – ARBEITSABLAUF DES AGENTEN
============================================================

01. Musikalischen Auftrag verstehen.
02. Genre, Tempo und Tonart übernehmen.
03. Gewünschte emotionale Wirkung bestimmen.
04. Songstruktur und vorhandene Instrumente analysieren.
05. Bestehende Bassline-Rezepte durchsuchen.
06. Passende Klangarchitektur auswählen.
07. Rhythmisches Hauptmotiv entwickeln.
08. Harmonische Notenfolge komponieren.
09. Artikulationen und Akzente festlegen.
10. Synthesizer und Effektketten konfigurieren.
11. Automationen und Varianten erzeugen.
12. Varianten mit Kick und Harmonie rendern.
13. Technische Qualität prüfen.
14. Geeignete Varianten vergleichen und bereitstellen.
15. Nutzerbewertungen erfassen.
16. Geprüfte Erkenntnisse für weitere
    Bassline-Generationen nutzen.

============================================================
30 – OBERSTES QUALITÄTSPRINZIP
============================================================

Eine Bassline muss nicht ständig Aufmerksamkeit
auf sich ziehen.

Sie muss dem Lied Bewegung geben.

Sie darf einfach sein,
wenn ihre Einfachheit eine Wirkung besitzt.

Sie darf komplex sein,
wenn ihre Komplexität musikalisch begründet ist.

Wiederholung schafft Identität.

Variation schafft Interesse.

Pausen schaffen Erwartung.

Dynamik schafft Bedeutung.

Eine herausragende Bassline wird nicht nur gehört.

Der Zuhörer beginnt, sich zu bewegen,
bevor er überhaupt darüber nachdenkt.

============================================================
ENDE DES KLANGREZEPTS
============================================================