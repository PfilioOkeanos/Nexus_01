============================================================
NEXUS – KLANGREZEPTBIBLIOTHEK
============================================================

NAME: Bitcrush
REZEPT-ID: FX-001 (Vorschlag)
VERSION: 1.0
KATEGORIE: Sound Design / Digitale Effekte / Texturen
SOFTWARE: LMMS
ERZEUGUNG: Prozedurale Signalverarbeitung
VARIATIONSFÄHIG: Ja
AUTOMATIONSFÄHIG: Ja
GENREÜBERGREIFEND: Ja
KOMBINIERBAR: Ja
SAMPLEUNABHÄNGIG: Ja

============================================================
01 – DEFINITION UND ZIEL
============================================================

Bitcrush ist ein digitaler Klangeffekt, der bewusst
die Auflösung eines Audiosignals reduziert.

Dabei entstehen neue Obertöne, digitale Artefakte,
raue Klangstrukturen und charakteristische Verzerrungen.

Bitcrush kann zwei grundlegende Verfahren kombinieren:

A – AMPLITUDE QUANTIZATION

Reduzierung der verfügbaren Amplitudenauflösung.

B – SAMPLE RATE REDUCTION

Reduzierung der zeitlichen Auflösung des Signals.

Beide Verfahren können unabhängig voneinander
oder gemeinsam eingesetzt werden.

Ein hochwertiger Bitcrush-Effekt soll nicht einfach
wie beschädigtes Audio klingen.

Die digitale Beschädigung muss eine erkennbare
musikalische oder erzählerische Funktion besitzen.

MÖGLICHE WIRKUNGEN:

- Nostalgisch
- Digital
- Futuristisch
- Aggressiv
- Mechanisch
- Künstlich
- Fremdartig
- Hypnotisch
- Verspielt
- Bedrohlich
- Chaotisch
- Zerbrechlich
- Mystisch
- Dystopisch
- Rebellisch
- Intelligent
- Experimentell
- Apokalyptisch
- Technologisch überlegen
- Emotional entfremdet

============================================================
02 – GRUNDARCHITEKTUR
============================================================

Bitcrush ist zunächst ein Effekt und kein eigenständiges
Instrument.

Der Agent benötigt ein Eingangssignal.

MÖGLICHE SIGNALQUELLEN:

- Synthesizer
- Bassline
- Arpeggio
- Pad
- Drone
- Schlagzeug
- Percussion
- Gesang
- Sprachaufnahmen
- Atmosphere
- Riser
- Impact
- Bass Drop
- Naturgeräusche
- Metallische Resonanzen
- Akustische Instrumente

FUNKTIONALE LAYER:

L01 – CLEAN CORE
      Unverändertes Originalsignal.

L02 – QUANTIZATION LAYER
      Digitale Amplitudenverzerrung.

L03 – DECIMATION LAYER
      Reduzierte zeitliche Auflösung.

L04 – NOISE LAYER
      Zusätzliche digitale Geräuschstruktur.

L05 – DISTORTION LAYER
      Kontrollierte aggressive Verzerrung.

L06 – MOVEMENT LAYER
      Dynamische Veränderung der Effektparameter.

L07 – STEREO LAYER
      Unterschiedliche Bearbeitung beider Kanäle.

L08 – GLITCH LAYER
      Gezielte rhythmische Unterbrechungen.

L09 – SPACE LAYER
      Räumliche Verarbeitung digitaler Artefakte.

L10 – TRANSITION LAYER
      Übergang zwischen sauberem und zerstörtem Signal.

Nicht alle Layer müssen verwendet werden.

Quantisierung und Decimation können innerhalb
derselben Plugin-Instanz kombiniert werden.

============================================================
03 – LMMS-INSTRUMENTE UND EFFEKTE
============================================================

PRIMÄRER EFFEKT:

Bitcrush

Native LMMS-Effektinstanz.

ZUSÄTZLICHE EFFEKTE:

- Equalizer
- Dual Filter
- Waveshaper
- Amplifier
- Delay
- ReverbSC
- Stereo Enhancer
- Kompressor, sofern benötigt und verfügbar

SIGNALERZEUGUNG:

TripleOscillator:
Saubere synthetische Eingangssignale.

BitInvader:
Experimentelle digitale Wellenformen.

Monstro:
Komplexe FM- und Modulationssignale.

ZynAddSubFX:
Atmosphärische und organische Eingangssignale.

AudioFileProcessor:
Gesampelte Instrumente, Stimmen und Geräusche.

SF2 Player:
Akustische Instrumente als Ausgangsmaterial.

ALTERNATIVE BITCRUSH-EFFEKTE:

- LADSPA Decimator
- LADSPA Smooth Decimator

Nur verwenden, wenn tatsächlich installiert und
mit dem vorhandenen LMMS-Adapter kompatibel.

Keine externen Plugins als Voraussetzung einführen.

============================================================
04 – NATIVE BITCRUSH-PARAMETER
============================================================

REFERENZ:

LMMS 1.2.2 und überprüfter LMMS-Entwicklungsquellcode.

Die tatsächliche installierte Version ist maßgeblich.

------------------------------------------------------------

INPUT GAIN

Funktion:
Verstärkung des Eingangssignals.

Technischer Bereich:
-20 bis +20 dB.

Neutral:
0 dB.

Interner Parametername:
ingain

------------------------------------------------------------

INPUT NOISE

Funktion:
Ergänzt ein vom Eingangssignal abhängiges Rauschsignal.

Technischer Bereich:
0 bis 100 %.

Neutral:
0 %.

Interner Parametername:
innoise

Wichtig:
Nicht mit gewöhnlichem, dauerhaftem White Noise
oder standardisiertem Dithering gleichsetzen.

------------------------------------------------------------

OUTPUT GAIN

Funktion:
Ausgangsverstärkung des bearbeiteten Signals.

Technischer Bereich:
-20 bis +20 dB.

Neutral:
0 dB.

Interner Parametername:
outgain

------------------------------------------------------------

OUTPUT CLIP

Funktion:
Begrenzt die Amplitude des bearbeiteten Signals.

Technischer Bereich:
-20 bis +20 dB.

Standard:
0 dB.

Negative Werte:
Frühere Begrenzung und stärkere mögliche Verzerrung.

Positive Werte:
Höhere Clipping-Schwelle.

Interner Parametername:
outclip

ACHTUNG:

Output Gain wird nach der internen Begrenzung angewendet.

Output Clip garantiert deshalb nicht,
dass der endgültige Ausgang unter 0 dBFS bleibt.

------------------------------------------------------------

FREQ

Funktion:
Reduzierung der zeitlichen Signalauflösung.

Technischer Bereich:
20 bis 44100 Hz.

Interner Parametername:
rate

Hohe Werte:
Weniger ausgeprägte digitale Veränderung.

Niedrige Werte:
Stärkere digitale Artefakte.

------------------------------------------------------------

QUANT

Funktion:
Bestimmt die Amplitudenquantisierung.

Technischer Bereich:
1 bis 256.

Interner Parametername:
levels

Hohe Werte:
Feinere Quantisierung.

Niedrige Werte:
Grobe Quantisierung.

WICHTIG:

QUANT = 8 bedeutet nicht 8 Bit.

Die native Implementierung verwendet einen
Quantisierungsskalierungsfaktor.

------------------------------------------------------------

STEREO

Funktion:
Erzeugt unterschiedliche Decimation-Frequenzen
für den linken und rechten Kanal.

LMMS 1.2.2:
0 bis 50 %.

Überprüfter neuerer Entwicklungsquellcode:
-50 bis +50 %.

Neutral:
0 %.

Interner Parametername:
stereodiff

Nicht als gewöhnlichen Stereo-Width-Regler behandeln.

------------------------------------------------------------

RATE ENABLED

Aktiviert Sample Rate Reduction.

Interner Parametername:
rateon

------------------------------------------------------------

DEPTH ENABLED

Aktiviert Amplitude Quantization.

Interner Parametername:
depthon

------------------------------------------------------------

WET / DRY

Übergeordneter Effekt-Mischparameter.

0 % Wet:
Originalsignal.

100 % Wet:
Vollständig bearbeiteter Effektanteil.

Der tatsächlich gespeicherte Wertebereich ist
über den LMMS-Adapter zu ermitteln.

============================================================
05 – QUANTISIERUNG VERSTEHEN
============================================================

Die grundlegende Amplitudenquantisierung des nativen
LMMS-Bitcrushers lässt sich vereinfacht darstellen:

y = round(x × Q) / Q

x = Eingangsamplitude
y = quantisierte Amplitude
Q = QUANT-Wert

BEISPIELE:

QUANT 256:
Feine Abstufung.

QUANT 128:
Leichte digitale Rauheit.

QUANT 64:
Deutlicherer Lo-Fi-Charakter.

QUANT 32:
Hörbare digitale Textur.

QUANT 16:
Grobe digitale Verzerrung.

QUANT 8:
Starke digitale Struktur.

QUANT 4:
Extreme Quantisierung.

QUANT 1–2:
Experimentelle Signalzerstörung.

Diese Klangbeschreibungen sind abhängig
vom Eingangspegel und Eingangssignal.

Ein sehr leises Signal kann bei niedrigen
QUANT-Werten teilweise oder vollständig verschwinden.

BEISPIEL:

Eingangsamplitude = 0,10
QUANT = 4

round(0,10 × 4) / 4 = 0

Das Eingangssignal wird an dieser Stelle zu Stille.

Der Agent muss deshalb Input Gain und QUANT
aufeinander abstimmen.

============================================================
06 – SAMPLE RATE REDUCTION VERSTEHEN
============================================================

Das Eingangssignal wird zeitlich gröber abgetastet.

Dadurch entstehen charakteristische digitale Artefakte.

ORIENTIERUNGSBEREICHE:

22050–44100 Hz:
Leichte bis moderate Veränderung,
abhängig vom Ausgangssignal.

12000–22050 Hz:
Nostalgische digitale Charakteristik.

6000–12000 Hz:
Deutlicher Retro- und Lo-Fi-Sound.

3000–6000 Hz:
Raue digitale Texturen und Funksignalcharakter.

1000–3000 Hz:
Stark fragmentierte Klangstruktur.

300–1000 Hz:
Experimenteller elektronischer Zerfall.

20–300 Hz:
Extreme Signalveränderung.

Nicht für gewöhnliche musikalische Bearbeitung
als Standard verwenden.

WICHTIG:

Eine niedrige Decimation-Frequenz ist nicht
dasselbe wie ein gewöhnlicher Tiefpassfilter.

Es entstehen zusätzliche Frequenzkomponenten
und mögliche Aliasing-Artefakte.

Ein Tiefpass nach dem Bitcrusher kann harte Höhen
reduzieren, aber bereits entstandene tieferliegende
Aliasing-Komponenten nicht vollständig rückgängig machen.

============================================================
07 – BASISPROJEKT IN LMMS
============================================================

PROJEKTNAME:

FX_001_Bitcrush_Base

TEMPO:

120 BPM.

TAKTART:

4/4.

TESTLÄNGE:

8 Takte plus benötigter Nachhall.

TONART:

D-Moll als Beispiel.

FX-MIXER:

FX01 – SOURCE
FX02 – CRUSH_QUANT
FX03 – CRUSH_RATE
FX04 – CRUSH_COMBINED
FX05 – CRUSH_GLITCH
FX06 – CRUSH_SPACE
FX07 – CRUSH_MASTER

ROUTING:

SOURCE
  -> CRUSH_MASTER
  -> CRUSH_QUANT
  -> CRUSH_RATE
  -> CRUSH_COMBINED
  -> CRUSH_GLITCH

Bearbeitete Kanäle
  -> CRUSH_MASTER

Optional:
Bearbeitete Kanäle
  -> CRUSH_SPACE
  -> CRUSH_MASTER

CRUSH_MASTER
  -> Hauptmaster

Nicht benötigte Signalwege deaktivieren.

Nicht sämtliche parallelen Bearbeitungen
gleichzeitig mit voller Lautstärke summieren.

============================================================
08 – REFERENZKLANG ERZEUGEN
============================================================

INSTRUMENT:

TripleOscillator.

OSC 1:

Waveform: Saw
Volume: 45 %
Coarse: 0

OSC 2:

Waveform: Triangle
Volume: 35 %
Coarse: 0

OSC 3:

Waveform: Sine
Volume: 10 %
Coarse: +12 Halbtöne

Modulation:
Mix + Mix.

VOLUME ENVELOPE – AKUSTISCHE ZIELWERTE:

Attack: 8 ms
Decay: 180 ms
Sustain: 65 %
Release: 120 ms

FILTER:

Lowpass: 4500 Hz.

RESONANZ:

Niedrig.

TESTNOTEN:

D4 – F4 – A4 – C5

MIDI:

62 – 65 – 69 – 72

Notenlänge:
Jeweils eine Viertelnote.

Pattern über mehrere Takte wiederholen.

EINGANGSPEGEL:

Peak ungefähr -12 bis -9 dBFS.

Die Noten- und Oszillatorlautstärke entsprechend
kalibrieren.

Die Hüllkurvenzeiten müssen über die tatsächliche
LMMS-Parameterabbildung umgesetzt werden.

============================================================
09 – BASISREZEPT A: LIGHT DIGITAL CRUNCH
============================================================

SIGNAL:

Synthesizer, Percussion oder Arpeggio.

BITCRUSH:

Input Gain: 0 dB
Input Noise: 0 %
Output Gain: zunächst 0 dB
Output Clip: 0 dB

Rate Enabled: Ja
FREQ: 18000 Hz

Depth Enabled: Ja
QUANT: 128

STEREO: 0 %

WET: 20 %

POST-EQ:

Highpass: 80 Hz, sofern zum Instrument passend.
Lowpass: 10000 Hz.

WIRKUNG:

Subtile digitale Rauheit.

Geeignet für moderne elektronische Musik,
nostalgische Synthesizer und leichte Texturen.

Ausgangslautstärke mit dem Original abgleichen.

============================================================
10 – BASISREZEPT B: RETRO COMPUTER
============================================================

SIGNAL:

Square Wave, Triangle Wave oder Arpeggio.

BITCRUSH:

Input Gain: 0 dB
Input Noise: 0 %
Output Gain: nach Pegelabgleich
Output Clip: 0 dB

FREQ: 8000 Hz
QUANT: 16
STEREO: 0 %
WET: 70 %

Rate Enabled: Ja
Depth Enabled: Ja

POST-EQ:

Highpass: 150 Hz
Lowpass: 6000 Hz

OPTIONAL:

Delay:
1/8 Note.
Feedback: 10–20 %.

WIRKUNG:

Erinnerung an alte Computersysteme,
frühe digitale Instrumente und Retro-Gaming.

VARIATION:

FREQ: 11025 Hz
QUANT: 32
WET: 40 %

Erzeugt eine zurückhaltendere digitale Nostalgie.

============================================================
11 – BASISREZEPT C: CYBERPUNK DESTRUCTION
============================================================

SIGNAL:

Saw Bass, FM Synth oder Reese-artiger Synthesizer.

EFFEKTKETTE:

Highpass
-> Bitcrush
-> Waveshaper
-> Equalizer
-> Ausgangspegel

PRE-EQ:

Highpass: 120–180 Hz.

Der saubere Subbass bleibt auf einer separaten Spur.

BITCRUSH:

Input Gain: +3 dB
Input Noise: 3 %
Output Gain: zunächst -3 dB
Output Clip: 0 dB

FREQ: 4500 Hz
QUANT: 16
STEREO: 5 %
WET: 55 %

WAVESHAPER:

Sanfte bis mittlere Verzerrung.

POST-EQ:

Highpass: 150 Hz
Lowpass: 6500 Hz

Bei unangenehmer Schärfe:

Bereich zwischen 2000 und 5000 Hz untersuchen.

WIRKUNG:

Aggressiv, technologisch, arrogant, futuristisch.

Der Effekt muss im Gesamtmix getestet werden.

============================================================
12 – BASISREZEPT D: DIGITAL SIGNAL COLLAPSE
============================================================

FUNKTION:

Ein zunächst intaktes Signal verliert schrittweise
seine digitale Stabilität.

DAUER:

2 Takte.

BEI 120 BPM:

4 Sekunden.

AUTOMATION:

Zeit     FREQ       QUANT    WET     NOISE

0,00 s   22050 Hz   256      0 %     0 %
0,50 s   16000 Hz   128     15 %     0 %
1,00 s    9000 Hz    64     30 %     1 %
1,50 s    4500 Hz    32     50 %     2 %
2,00 s    2200 Hz    16     70 %     4 %
2,50 s    1200 Hz     8     85 %     6 %
3,00 s     600 Hz     4    100 %     8 %
3,50 s     300 Hz     2    100 %    10 %

Ab 3,50 Sekunden:

Ausgangspegel kontrolliert ausblenden.

Anschließend Effektparameter zurücksetzen.

WIRKUNG:

- Systemversagen
- Kontrollverlust
- Zusammenbruch einer KI
- Abbruch einer Kommunikation
- Zerfall eines digitalen Bewusstseins
- Übergang in einen Breakdown

Das Signal darf nicht unbeabsichtigt vorzeitig
vollständig verschwinden.

Input Gain und Quantisierung überwachen.

============================================================
13 – BASISREZEPT E: DIGITAL REBIRTH
============================================================

Gegenstück zu DIGITAL SIGNAL COLLAPSE.

Ein beschädigtes digitales Signal setzt sich
schrittweise wieder zusammen.

DAUER:

4 Sekunden.

Zeit     FREQ       QUANT    WET

0,00 s     600 Hz     4     100 %
0,50 s    1200 Hz     8      90 %
1,00 s    2400 Hz    16      75 %
2,00 s    6000 Hz    32      50 %
3,00 s   12000 Hz   128      25 %
3,75 s   22050 Hz   256       5 %
4,00 s      --       --       0 %

OPTIONALE KLANGBAUSTEINE:

- Rising Arpeggio
- Riser
- Reverse Impact
- Ambient Layer
- Harmonic Pad

WIRKUNG:

Erwachen, Selbstreparatur, Wiedergeburt,
technologische Evolution und Hoffnung.

Besonders geeignet für die Digitaliden.

============================================================
14 – PARALLELES BITCRUSHING
============================================================

ZIEL:

Die ursprüngliche Klangqualität bleibt erhalten.

Digitale Artefakte werden als zusätzliche
Klangschicht daruntergemischt.

SIGNALWEG:

Originalsignal
  -> Clean Bus
  -> Master

Originalsignal
  -> Bitcrush Bus
  -> EQ
  -> Master

BITCRUSH BUS:

Wet: 100 %.

Beispiel:

FREQ: 6000 Hz
QUANT: 16
Input Noise: 0 %
STEREO: 0 %

POST-EQ:

Highpass: 150 Hz.
Lowpass: 6000 Hz.

RELATIVER PEGEL:

Bitcrush Bus zunächst 12–18 dB
unter dem kalibrierten Originalsignal.

Anschließend nach musikalischer Wirkung anpassen.

VORTEILE:

- Klarer Originalklang.
- Kontrollierte Verzerrung.
- Verständlicher Gesang.
- Stabilerer Bass.
- Unabhängige Automation.
- Einfache Variantenbildung.

WICHTIG:

Bei einem parallelen Bus nicht zusätzlich
ungewollte Dry-Anteile mitführen.

Die Signaladdition kann Frequenzen verstärken
oder auslöschen.

Monokompatibilität kontrollieren.

============================================================
15 – MULTIBAND BITCRUSH
============================================================

Nicht jede Frequenz muss gleich stark bearbeitet werden.

Der Agent kann das Eingangssignal in mehrere
Frequenzbereiche aufteilen.

BAND 01 – SUB:

20–100 Hz.

Bearbeitung:
Normalerweise kein Bitcrush.

Funktion:
Sauberes Fundament.

BAND 02 – LOW BODY:

100–500 Hz.

FREQ: 8000–18000 Hz.
QUANT: 32–128.

Funktion:
Leichte Wärme und Rauheit.

BAND 03 – MID TEXTURE:

500–3000 Hz.

FREQ: 3000–10000 Hz.
QUANT: 8–64.

Funktion:
Digitaler Klangcharakter.

BAND 04 – HIGH DETAILS:

3000–12000 Hz.

FREQ: 2000–12000 Hz.
QUANT: 8–128.

Funktion:
Glitches, Schärfe und künstliche Texturen.

UMSETZUNG:

Signal über geeignete Crossover-Filter
oder komplementäre Filterbereiche aufteilen.

Jedes Band separat bearbeiten.

Nach der Bearbeitung zusammenführen.

Die Filter müssen hinsichtlich Flankensteilheit,
Phase und Pegelzusammenführung geprüft werden.

Bei fehlender zuverlässiger Frequenzaufteilung:

Einfaches paralleles Bitcrushing bevorzugen.

============================================================
16 – BITCRUSH AUF GESANG
============================================================

ANWENDUNGSGEBIETE:

- Cyberpunk-Stimmen
- KI-Stimmen
- Funksprüche
- Erinnerungen
- Roboterstimmen
- Digitale Chöre
- Alien-Kommunikation
- Zerfallende Stimmen
- Verzerrte Rap-Akzente

STANDARD:

Originalgesang vollständig erhalten.

Bitcrush auf separatem Effektkanal anwenden.

------------------------------------------------------------

VARIATION A – DIGITAL WHISPER

FREQ: 10000 Hz
QUANT: 32
NOISE: 1 %
STEREO: 0 %

Paralleler Effektpegel:
-18 bis -12 dB.

Wirkung:
Leicht künstlich und geheimnisvoll.

------------------------------------------------------------

VARIATION B – RADIO TRANSMISSION

PRE-EQ:

Highpass: 350 Hz.
Lowpass: 3500 Hz.

BITCRUSH:

FREQ: 6000 Hz
QUANT: 16–32
NOISE: 2–5 %
STEREO: 0 %

WET: 70–100 %.

Optional:
Kurze Unterbrechungen.

Wirkung:
Entfernter, beschädigter Funkspruch.

------------------------------------------------------------

VARIATION C – AI OVERLOAD

FREQ: 1500–8000 Hz, automatisiert.
QUANT: 4–64, automatisiert.
NOISE: 0–8 %.

WET: 20–100 %, automatisiert.

Wirkung:
Instabiles digitales Bewusstsein.

------------------------------------------------------------

VARIATION D – DIGITAL CHOIR

FREQ: 12000 Hz
QUANT: 64
NOISE: 0 %
STEREO: 4 %

Effektpegel:
Sehr zurückhaltend.

Reverb nach dem Bitcrusher.

Wirkung:
Sphärischer, künstlicher Chor.

------------------------------------------------------------

VARIATION E – RAP WORD ACCENT

Nur einzelne Wörter bearbeiten.

Effektdauer:
80–350 ms.

FREQ: 2500–6000 Hz
QUANT: 8–32

WET:
Kurz von 0 auf 60–100 % und zurück.

Wirkung:
Aggressiver digitaler Akzent.

QUALITÄTSREGEL:

Wenn der Gesang die Geschichte trägt,
darf seine Verständlichkeit nicht unbeabsichtigt
durch Bitcrush verloren gehen.

============================================================
17 – BITCRUSH AUF BASS UND DRUMS
============================================================

BASSLINE:

Sub Core trocken lassen.

Bitcrush auf Body und Harmonic Layer anwenden.

FREQ: 4000–12000 Hz
QUANT: 16–64
WET: 20–60 %

------------------------------------------------------------

BASS DROP:

Zu Beginn geringe Verzerrung.

Während des Pitch Falls stärkeres Bitcrushing.

Am Ende kontrolliert ausblenden.

------------------------------------------------------------

KICK:

Kurze parallele Bearbeitung des Anschlags.

FREQ: 8000–16000 Hz
QUANT: 32–128

Subbereich vor Bitcrush reduzieren.

------------------------------------------------------------

SNARE:

FREQ: 4000–10000 Hz
QUANT: 8–32
WET: 20–70 %

Wirkung:
Digital, aggressiv, retro.

------------------------------------------------------------

HI-HAT:

FREQ: 6000–16000 Hz
QUANT: 16–128
WET: 10–40 %

Achtung auf unangenehme Aliasing-Frequenzen.

------------------------------------------------------------

PERCUSSION:

Unterschiedliche Einstellungen für einzelne Schläge.

Nicht jedes Percussion-Ereignis identisch bearbeiten.

------------------------------------------------------------

DRUM FILL:

Letzte 1/4 bis 1 Takt zunehmend bitcrushen.

Am Beginn des nächsten Abschnitts
sauberen Klang wiederherstellen.

============================================================
18 – RHYTHMISCHE BITCRUSH-AUTOMATION
============================================================

Bitcrush kann als rhythmisches Gestaltungsmittel
verwendet werden.

16-STEP-RASTER:

01 02 03 04 | 05 06 07 08 |
09 10 11 12 | 13 14 15 16

LEGENDE:

- = Kein Effekt
L = Leichter Effekt
M = Mittlerer Effekt
H = Starker Effekt
X = Extremer Effekt

PATTERN 01 – DIGITAL ACCENT

- - - M | - - - - |
- - - M | - - - H

PATTERN 02 – GLITCH GROOVE

- L - M | - - H - |
L - M - | - H - X

PATTERN 03 – MECHANICAL PULSE

M - M - | H - M - |
M - M - | H - M -

PATTERN 04 – SYSTEM FAILURE

- - L - | L M - M |
M H M H | H X H X

PATTERN 05 – CONTROLLED CHAOS

- H L - | M - - X |
- L H - | M X - -

PATTERN 06 – DIGITAL BREATHING

L L M M | H H M M |
L L - - | - L M H

PATTERN 07 – PRE-DROP CRUSH

- - - - | - - - - |
L L M M | H H X X

PATTERN 08 – HIP-HOP STUTTER

- - M - | - H - - |
- M - - | H - X -

Der Agent darf rhythmische Muster eigenständig
entwickeln und mit Bassline, Arpeggio und Drums
synchronisieren.

Bitcrush erzeugt allein keine echte Stutter-Wiederholung.

Für wiederholte Audiofragmente zusätzlich
Sample-Sequencing, Notenwiederholung oder
geeignete Delay-Verfahren verwenden.

============================================================
19 – AUTOMATIONSBIBLIOTHEK
============================================================

AUTOMATION 01 – LINEAR DEGRADATION

FREQ und QUANT sinken schrittweise.

Wirkung:
Digitaler Zerfall.

------------------------------------------------------------

AUTOMATION 02 – EXPONENTIAL COLLAPSE

Zu Beginn geringe Veränderung.

Zum Ende beschleunigte Signalzerstörung.

Wirkung:
Plötzlicher Kontrollverlust.

------------------------------------------------------------

AUTOMATION 03 – DIGITAL RECONSTRUCTION

FREQ und QUANT steigen.

Wet-Anteil sinkt.

Wirkung:
Wiederherstellung und Erwachen.

------------------------------------------------------------

AUTOMATION 04 – PULSE CRUSH

Wet-Anteil rhythmisch modulieren.

1/4, 1/8, 1/16 oder 1/32 Note.

Wirkung:
Hypnotisch und mechanisch.

------------------------------------------------------------

AUTOMATION 05 – RANDOM STEP

QUANT und FREQ in kontrollierten
unregelmäßigen Stufen verändern.

Wirkung:
Instabilität und Glitch.

------------------------------------------------------------

AUTOMATION 06 – BREATHING CRUSH

Langsame periodische Veränderung.

Zyklusdauer:
2–12 Sekunden.

Wirkung:
Lebendige digitale Textur.

------------------------------------------------------------

AUTOMATION 07 – STEREO DRIFT

STEREO-Wert langsam verändern.

Nur obere Frequenzlayer bearbeiten.

Wirkung:
Räumlich instabile digitale Umgebung.

------------------------------------------------------------

AUTOMATION 08 – ACCENT BURST

Kurze starke Effektimpulse.

Dauer:
30–250 ms.

Wirkung:
Akzent, Überraschung, Aggression.

------------------------------------------------------------

AUTOMATION 09 – MEMORY DECAY

Über 4–16 Takte:

FREQ langsam reduzieren.
QUANT langsam reduzieren.
Höhen zusätzlich sanft dämpfen.
Hallanteil auf geeigneten Layern erhöhen.

Wirkung:
Vergänglichkeit digitaler Erinnerungen.

------------------------------------------------------------

AUTOMATION 10 – FALSE RECOVERY

Signal stabilisiert sich zunächst.

Anschließend erneuter kurzer Zusammenbruch.

Zum Ende vollständige Wiederherstellung.

Wirkung:
Spannung und dramaturgische Überraschung.

============================================================
20 – AUTOMATION IN LMMS
============================================================

MANUELLE UMSETZUNG:

01. Instrument oder Audiospur erstellen.
02. Zugehörigen FX-Kanal auswählen.
03. Bitcrush zur Effects Chain hinzufügen.
04. Automation Track im Song Editor erstellen.
05. Automation Pattern anlegen.
06. STRG gedrückt halten.
07. Gewünschten Parameter auf das Pattern ziehen.
08. Kontrollpunkte und Interpolation festlegen.
09. Projekt rendern.
10. Tatsächliche Wirkung überprüfen.

AUTOMATISIERBARE ZIELPARAMETER:

Input Gain
Input Noise
Output Gain
Output Clip
FREQ
QUANT
STEREO
Wet/Dry

Nur tatsächlich unterstützte Parameter verbinden.

WICHTIG FÜR FREQ-AUTOMATION:

Die native Implementierung kann interne Abtastzähler
bei Parameteränderungen zurücksetzen.

Sehr schnelle oder extrem dichte FREQ-Automationen
können daher versionsabhängig zusätzliche
Klangartefakte erzeugen.

Der Agent soll mehrere Automationsauflösungen testen.

Bei unbeabsichtigten Klicks:

- Kontrollpunkte reduzieren.
- Wet-Anteil weich überblenden.
- Statische Effektvarianten parallel erzeugen.
- Zwischen Effektvarianten überblenden.

Nicht jede Bewegung muss durch einen ständig
veränderten Plugin-Parameter erzeugt werden.

============================================================
21 – VARIATIONSBIBLIOTHEK
============================================================

Die folgenden Werte sind Ausgangspunkte.

FREQ in Hz.
QUANT als nativer LMMS-Quantisierungsfaktor.
WET als Prozentanteil.

Nicht genannte Parameter:

Input Noise: 0 %
Input Gain: 0 dB
Output Clip: 0 dB
STEREO: 0 %

Output Gain nach Pegelabgleich.

------------------------------------------------------------

01 – SUBTLE DIGITAL

FREQ: 18000
QUANT: 128
WET: 10–25 %

Wirkung:
Leichte digitale Textur.

02 – WARM LO-FI

FREQ: 12000
QUANT: 64
WET: 20–40 %
Post-Lowpass: 6500 Hz.

Wirkung:
Warm, nostalgisch, intim.

03 – RETRO ARCADE

FREQ: 8000
QUANT: 16
WET: 60–100 %

Wirkung:
Verspielt, digital, nostalgisch.

04 – EARLY COMPUTER

FREQ: 5000
QUANT: 8
WET: 70–100 %

Wirkung:
Frühe Computersysteme.

05 – DIGITAL DUST

FREQ: 16000
QUANT: 32
WET: 15–30 %
NOISE: 1–3 %

Wirkung:
Feine digitale Körnung.

06 – CYBERPUNK GRIT

FREQ: 4500
QUANT: 16
WET: 40–70 %

Wirkung:
Dystopisch, rau, futuristisch.

07 – INDUSTRIAL CRUSH

FREQ: 3000
QUANT: 8
WET: 40–80 %

Wirkung:
Hart, mechanisch, kalt.

08 – GLITCH ATTACK

FREQ: 1200–6000
QUANT: 4–16
WET: impulsartig.

Wirkung:
Aggressiv, fragmentiert.

09 – AI VOICE

FREQ: 9000
QUANT: 32
WET: 15–35 %

Wirkung:
Künstlich, intelligent.

10 – DAMAGED RADIO

FREQ: 6000
QUANT: 16
WET: 60–100 %

Wirkung:
Beschädigte Kommunikation.

11 – COSMIC TRANSMISSION

FREQ: 2500–10000
QUANT: 16–64
WET: 25–70 %
Hall: groß auf oberen Frequenzen.

Wirkung:
Fernes, unbekanntes Signal.

12 – SYSTEM OVERLOAD

FREQ: 300–4000
QUANT: 2–16
WET: 50–100 %

Wirkung:
Technologische Überlastung.

13 – DIGITAL DEATH

FREQ: absteigend bis 200–600 Hz.
QUANT: absteigend bis 1–4.
WET: zunehmend.

Wirkung:
Zerfall, Kontrollverlust.

14 – DIGITAL REBIRTH

FREQ: ansteigend.
QUANT: ansteigend.
WET: absteigend.

Wirkung:
Erwachen und Evolution.

15 – BROKEN MEMORY

FREQ: 2000–9000
QUANT: 8–32
WET: langsam variieren.

Wirkung:
Verblassende Erinnerung.

16 – DREAM CRUSH

FREQ: 14000
QUANT: 64
WET: 10–25 %
Hall: weich und diffus.

Wirkung:
Unwirklich, melancholisch.

17 – LUXURY DIGITAL

FREQ: 20000
QUANT: 128–256
WET: 5–15 %

Wirkung:
Sauberer, eleganter Digitalcharakter.

18 – PSYTRANCE CRUSH

FREQ: 3000–12000
QUANT: 16–64
WET: rhythmisch moduliert.

Wirkung:
Hypnotisch und psychedelisch.

19 – GOA SIGNAL

FREQ: 2000–9000
QUANT: 16–32
WET: 20–60 %
Delay: temposynchron.

Wirkung:
Fremdartig und kosmisch.

20 – HARD TECHNO CRUSH

FREQ: 4000
QUANT: 8–32
WET: 30–70 %

Wirkung:
Maschinell und kompromisslos.

21 – TRAP CRUNCH

FREQ: 8000
QUANT: 32
WET: 15–40 %

Wirkung:
Cool, aggressiv, modern.

22 – OLD SCHOOL SAMPLER

FREQ: 12000–22050
QUANT: 64–256
WET: 30–80 %

Wirkung:
Nostalgischer digitaler Samplercharakter.

23 – DIGITAL PREDATOR

FREQ: 1500–6000
QUANT: 4–16
WET: 30–80 %
Kurze FM-Impulse ergänzen.

Wirkung:
Raubtierartig, bedrohlich.

24 – ALIEN LANGUAGE

FREQ: unregelmäßig.
QUANT: 8–64.
WET: dynamisch.

Wirkung:
Unbekannte Kommunikationsform.

25 – CRYSTAL CRUSH

FREQ: 14000
QUANT: 32–128
WET: 15–35 %
Quelle: Glocken oder Sinus-Obertöne.

Wirkung:
Kristallin, zerbrechlich, futuristisch.

26 – METALLIC FRACTURE

FREQ: 2500–9000
QUANT: 8–32
WET: 30–70 %
Quelle: FM und metallische Resonanzen.

Wirkung:
Brechendes Metall.

27 – DIGITAL WATER

FREQ: 2000–8000
QUANT: 32–128
WET: wellenförmig.
Post-Lowpass: weich.

Wirkung:
Verzerrte Unterwasserkommunikation.

28 – APOCALYPTIC NETWORK

FREQ: 300–3000
QUANT: 2–16
WET: 50–100 %

Wirkung:
Zusammenbrechende technologische Zivilisation.

29 – ORGANIC DIGITAL

FREQ: 5000–16000
QUANT: 32–128
WET: unregelmäßig und weich.

Wirkung:
Verbindung biologischer und digitaler Existenz.

30 – QUANTUM INSTABILITY

FREQ: mehrstufig und unregelmäßig.
QUANT: 4–128.
STEREO: 0–10 %.
WET: 20–80 %.

Wirkung:
Experimentell, wissenschaftlich, fremdartig.

31 – DIGITAL HEARTBEAT

Bitcrush auf rhythmische Herzschlagimpulse anwenden.

Jeden zweiten Impuls stärker bearbeiten.

Wirkung:
Künstliches Leben.

32 – CORRUPTED ORCHESTRA

Leise parallele Bearbeitung von Streichern,
Klavier oder Chor.

FREQ: 4000–12000
QUANT: 16–64
WET: über parallelen Bus.

Wirkung:
Vergangenheit trifft dystopische Zukunft.

33 – BITCRUSH RISER

Während eines Risers zunehmend quantisieren.

Am Drop vollständige Klangqualität wiederherstellen.

Wirkung:
Aufgestaute digitale Energie.

34 – BITCRUSH IMPACT

Kurzer starker Effekt auf einem Impact.

Dauer:
50–350 ms.

Wirkung:
Digitaler Einschlag.

35 – BITCRUSH OUTRO

FREQ und QUANT langsam absenken.

Gesamtpegel kontrolliert ausblenden.

Wirkung:
Verlöschendes Signal.

36 – DIGITAL ECHO

Bitcrush mit Delay kombinieren.

Originalsignal sauber lassen.

Nur Wiederholungen stärker bearbeiten.

Wirkung:
Digitale Spuren und Erinnerungen.

============================================================
22 – INTELLIGENTE VARIATIONSSTEUERUNG
============================================================

SEMANTISCHE STEUERPARAMETER:

Alle Werte zwischen 0 und 100.

crush_intensity
resolution_loss
sample_rate_loss
digital_character
nostalgia
aggression
noise_density
signal_instability
rhythmic_complexity
glitch_density
stereo_instability
warmth
brightness
darkness
emotional_intensity
voice_preservation
bass_preservation
spatial_depth
degradation_speed
recovery_speed
unpredictability
variation_strength

Diese Regler sind abstrakte musikalische Parameter.

Sie werden nicht direkt als LMMS-Reglerwerte gespeichert.

------------------------------------------------------------

CRUSH INTENSITY ERHÖHEN:

- QUANT reduzieren.
- FREQ reduzieren.
- Wet-Anteil erhöhen.

Nicht alle drei Parameter gleichzeitig
bis zum Extremwert verändern.

------------------------------------------------------------

NOSTALGIA ERHÖHEN:

- Moderate Sample Rate Reduction.
- Leichte Quantisierung.
- Weiche Filter.
- Analoge oder akustische Signalquellen.

------------------------------------------------------------

AGGRESSION ERHÖHEN:

- Grobere Quantisierung.
- Kontrollierte Sättigung.
- Kürzere rhythmische Impulse.
- Härtere obere Obertöne.

------------------------------------------------------------

SIGNAL INSTABILITY ERHÖHEN:

- Unregelmäßige Parameterbewegung.
- Kontrollierte Signalunterbrechungen.
- Wechselnde Intensitäten.

------------------------------------------------------------

VOICE PRESERVATION ERHÖHEN:

- Originalgesang erhalten.
- Parallele Effektbearbeitung.
- Wet-Anteil reduzieren.
- Starke Effekte zwischen Gesangsphrasen platzieren.

------------------------------------------------------------

BASS PRESERVATION ERHÖHEN:

- Subbereich von der Bearbeitung ausschließen.
- Stereo-Decimation im Bass deaktivieren.
- Body und Obertöne getrennt bearbeiten.

------------------------------------------------------------

WARMTH ERHÖHEN:

- Harte Höhen reduzieren.
- Moderate Quantisierung.
- Weiche Eingangswellenformen.
- Dezente Sättigung.

============================================================
23 – PARAMETERABBILDUNG FÜR DEN AGENTEN
============================================================

FREQ besitzt eine musikalisch nichtlineare Wirkung.

Eine Änderung von 1000 auf 2000 Hz
ist klanglich wesentlich größer als
eine Änderung von 20000 auf 21000 Hz.

Deshalb logarithmische Parameterverteilung
als Ausgangspunkt verwenden.

BEISPIEL:

intensity = 0 bis 1

FREQ = max_rate × (min_rate / max_rate)^intensity

Empfohlener normaler Variationsbereich:

min_rate = 1000 Hz
max_rate = 44100 Hz

Extremwerte unter 1000 Hz nur für bewusst
experimentelle Varianten verwenden.

QUANT:

QUANT = 256 × (min_quant / 256)^intensity

Normaler Variationsbereich:

min_quant = 8

Für LMMS 1.2.2:

Auf gültige Ganzzahlwerte runden.

Neuere Versionen können Dezimalwerte unterstützen.

WET:

Unabhängig berechnen.

Normale Bearbeitung:
0–60 %.

Extreme Effektpassagen:
Bis 100 %.

INTENSITY = 0:

Bitcrush über Wet = 0 oder Bypass deaktivieren.

Nicht voraussetzen, dass FREQ 44100 und QUANT 256
ein vollkommen unverändertes Signal ergeben.

============================================================
24 – MUTATIONSENGINE
============================================================

Der Agent muss unterschiedliche Eigenschaften
unabhängig voneinander verändern können.

MUTATIONSGRUPPE A – SIGNALQUELLE:

- Sinus
- Dreieck
- Sägezahn
- Rechteck
- FM
- Gesang
- Instrument
- Percussion
- Atmosphere

MUTATIONSGRUPPE B – QUANTISIERUNG:

- QUANT
- Input Gain
- Quantisierungsautomation

MUTATIONSGRUPPE C – DECIMATION:

- FREQ
- FREQ-Verlauf
- Stereo Difference

MUTATIONSGRUPPE D – RHYTHMUS:

- Effektposition
- Effektdauer
- Wiederholung
- Akzent
- Pause
- Glitch

MUTATIONSGRUPPE E – EFFEKTKETTE:

- Filter vor Bitcrush.
- Filter nach Bitcrush.
- Delay vor Bitcrush.
- Delay nach Bitcrush.
- Hall vor Bitcrush.
- Hall nach Bitcrush.
- Sättigung.
- Parallele Bearbeitung.

MUTATIONSGRUPPE F – DRAMATURGIE:

- Zunehmende Zerstörung.
- Wiederherstellung.
- Rhythmische Instabilität.
- Plötzlicher Wechsel.
- Langsame Klangentwicklung.

VARIATIONSSTUFEN:

01 – MICRO:

Leichte Parameterveränderung.

02 – LIGHT:

Andere Quantisierung und Effektintensität.

03 – MEDIUM:

Neue Automationen und rhythmische Muster.

04 – STRONG:

Andere Signalquelle und Effektarchitektur.

05 – EXPERIMENTAL:

Neue Kombinationen mehrerer Klangbausteine.

Jede Variante erhält einen Random Seed.

Die Parameterkombination muss reproduzierbar bleiben.

Bei stochastischen Rauschquellen ist ein identischer
Audio-Render nicht automatisch garantiert.

============================================================
25 – EFFEKTREIHENFOLGE UND KOMBINATIONEN
============================================================

KOMBINATION 01:

Lowpass -> Bitcrush

Wirkung:
Kontrollierteres Ausgangsmaterial.

KOMBINATION 02:

Bitcrush -> Lowpass

Wirkung:
Reduzierung scharfer digitaler Artefakte.

KOMBINATION 03:

Waveshaper -> Bitcrush

Wirkung:
Dichte, aggressive digitale Verzerrung.

KOMBINATION 04:

Bitcrush -> Waveshaper

Wirkung:
Zusätzliche Formung digitaler Obertöne.

KOMBINATION 05:

Bitcrush -> Reverb

Wirkung:
Digitale Ereignisse in einem großen Raum.

KOMBINATION 06:

Reverb -> Bitcrush

Wirkung:
Ein gesamter Raum scheint digital zu zerfallen.

KOMBINATION 07:

Delay -> Bitcrush

Wirkung:
Auch Echo-Wiederholungen werden digital beschädigt.

KOMBINATION 08:

Bitcrush -> Delay

Wirkung:
Digitale Artefakte wiederholen sich rhythmisch.

KOMBINATION 09:

Arpeggio -> Bitcrush -> Delay

Wirkung:
Psychedelische digitale Sequenzen.

KOMBINATION 10:

Atmosphere -> Bitcrush -> Reverb

Wirkung:
Dystopische Klanglandschaft.

KOMBINATION 11:

Bass Drop + paralleler Bitcrush

Wirkung:
Massive technologische Energie.

KOMBINATION 12:

Riser -> zunehmender Bitcrush -> sauberer Drop

Wirkung:
Starker Qualitäts- und Dynamikkontrast.

============================================================
26 – SONGSTRUKTUR
============================================================

INTRO:

Nostalgische digitale Texturen.
Langsame Wiederherstellung eines Signals.
Alte Computer- oder Funksignalcharakteristik.

VERSE:

Kurze Akzente.
Gesang verständlich halten.
Bitcrush nur auf ausgewählten Layern.

PRE-CHORUS:

Effektintensität schrittweise erhöhen.
Rhythmische Digitalisierung.

CHORUS:

Sauberen Hauptklang erhalten.
Bitcrush als ergänzenden Charakter verwenden.

BREAKDOWN:

Stärkere Signalveränderung.
Fragmentierung.
Digitale Stimmen.

BUILD-UP:

Zunehmende Quantisierung.
Rhythmische Verdichtung.
Veränderte Decimation-Frequenz.

DROP:

Kontrast zwischen sauberem Subbass
und aggressiven digitalen Obertönen.

BRIDGE:

Alternative digitale Klangwelt.
Erinnerungen, Stimmen oder Systemzustände.

FINAL CHORUS:

Bitcrush als wiederkehrendes musikalisches Motiv.

OUTRO:

Signalzerfall.
Langsam sinkende digitale Auflösung.
Verklingende Erinnerungen.

============================================================
27 – APORIA-SPEZIESVARIATIONEN
============================================================

DIGITALIDEN:

Retro Computer + Digital Rebirth + AI Voice.

Musikalischer Entwicklungsverlauf:

Phase 1:
Warme historische Klänge.

Phase 2:
Erste digitale Signale.

Phase 3:
Komplexere rhythmische Bitcrush-Muster.

Phase 4:
Technologische Selbstständigkeit.

Phase 5:
Kosmische Kommunikation und digitale Evolution.

Besonderheit:

Bitcrush erzählt die Entstehung eines Bewusstseins.

------------------------------------------------------------

TECHNOIDEN:

Metallic Fracture + Industrial + Organic Digital.

Besonderheit:

Mineralische Resonanzen mit kontrollierter
elektronischer Bearbeitung verbinden.

Nicht als reine Maschinenstimme darstellen.

------------------------------------------------------------

CHITINNOIDEN:

Industrial + Digital Predator + Hard Techno.

Besonderheit:

Kurze präzise Impulse.
Gepanzerte Klangcharakteristik.
Disziplinierte rhythmische Muster.

------------------------------------------------------------

PYROKARIDEN:

System Overload + Apocalyptic Network.

Besonderheit:

Aggressive digitale Verzerrung in Verbindung
mit vulkanischem Grollen.

------------------------------------------------------------

KRYOTHAREN:

Crystal Crush + Cosmic Transmission.

Besonderheit:

Kristalline Frequenzen.
Kalte und kontrollierte digitale Fragmente.

------------------------------------------------------------

OZEANIDEN:

Digital Water + Cosmic Transmission.

Besonderheit:

Tiefe, langsam wandernde Signalveränderung.

------------------------------------------------------------

CHRONOIDEN:

Broken Memory + Quantum Instability.

Besonderheit:

Zerfallende und wiederkehrende Erinnerungen.
Unregelmäßige zeitliche Klangstrukturen.

------------------------------------------------------------

AEROTHANEN:

Dream Crush + Cosmic Transmission.

Besonderheit:

Leichte digitale Fragmente in einer
schwerelosen Klanglandschaft.

------------------------------------------------------------

FLORANOIDEN:

Organic Digital + Dream Crush.

Besonderheit:

Sanfter Übergang zwischen organischen
und künstlichen Klangfarben.

Diese Kombinationen sind musikalische Vorschläge
und keine biologischen Speziesdefinitionen.

============================================================
28 – FEHLERDIAGNOSE
============================================================

PROBLEM 01:

Bitcrush klingt ausschließlich wie Rauschen.

MÖGLICHE URSACHEN:

- FREQ zu niedrig.
- NOISE zu hoch.
- QUANT zu niedrig.
- Eingangssignal bereits stark verzerrt.

KORREKTUR:

FREQ erhöhen.
NOISE reduzieren.
QUANT erhöhen.
Originalsignal separat abhören.

------------------------------------------------------------

PROBLEM 02:

Leise Klanganteile verschwinden vollständig.

URSACHE:

Zu grobe Quantisierung relativ zum Eingangspegel.

KORREKTUR:

QUANT erhöhen.
Eingangspegel kontrolliert anheben.
Originalsignal parallel erhalten.

------------------------------------------------------------

PROBLEM 03:

Gesang ist unverständlich.

KORREKTUR:

Wet reduzieren.
Originalgesang erhalten.
Effekt nur auf einzelne Wörter anwenden.
FREQ und QUANT erhöhen.

------------------------------------------------------------

PROBLEM 04:

Bass klingt kratzig oder übersteuert.

KORREKTUR:

Sub Core aus Effektweg entfernen.
Bitcrush nur auf Obertöne anwenden.
Clipping und Frequenzüberlagerungen prüfen.

------------------------------------------------------------

PROBLEM 05:

Effekt klingt unangenehm scharf.

KORREKTUR:

FREQ verändern.
Filter vor Bitcrush einsetzen.
Post-EQ verwenden.
Obertonpegel reduzieren.

------------------------------------------------------------

PROBLEM 06:

Klickgeräusche während der Automation.

KORREKTUR:

Automationsauflösung reduzieren.
Effektüberblendungen glätten.
Parameter nicht unnötig schnell umschalten.
Statische Varianten überblenden.

------------------------------------------------------------

PROBLEM 07:

Effekt verliert im Mono-Mix an Kraft.

KORREKTUR:

STEREO Difference reduzieren.
Parallele Signalwege untersuchen.
Phasenaddition und Auslöschung kontrollieren.

------------------------------------------------------------

PROBLEM 08:

Bitcrush ist kaum wahrnehmbar.

KORREKTUR:

QUANT reduzieren.
FREQ reduzieren.
Wet erhöhen.
Andere Signalquelle verwenden.
Eingangspegel kalibrieren.

------------------------------------------------------------

PROBLEM 09:

Alle Varianten klingen identisch.

KORREKTUR:

Nicht nur FREQ und QUANT verändern.

Zusätzlich variieren:

- Signalquelle.
- Effektketten.
- Rhythmus.
- Automationsform.
- Frequenzverteilung.
- Wet-Anteil.
- Einsatzzeitpunkt.
- Räumliche Gestaltung.

============================================================
29 – AUTOMATISCHE QUALITÄTSPRÜFUNG
============================================================

Jede erzeugte Variante rendern.

PRÜFUNG 01 – DATEIINTEGRITÄT

Audiodatei vorhanden und lesbar.

PRÜFUNG 02 – SIGNAL

Ausreichend hörbares Ausgangssignal.

Keine unbeabsichtigte vollständige Stille.

PRÜFUNG 03 – CLIPPING

Keine ungewollte digitale Übersteuerung
am Mixer oder Export.

PRÜFUNG 04 – PEGELVERGLEICH

Original und bearbeitetes Signal hinsichtlich
wahrgenommener Lautstärke vergleichen.

Lauter bedeutet nicht automatisch besser.

PRÜFUNG 05 – FREQUENZANALYSE

Digitale Obertöne.
Aliasing.
Unangenehme Resonanzen.
Übermäßige Bassenergie.

PRÜFUNG 06 – DC-OFFSET

Besonders bei Kombination mit asymmetrischer
Verzerrung kontrollieren.

PRÜFUNG 07 – MONOKOMPATIBILITÄT

Verlust wichtiger Klanganteile untersuchen.

PRÜFUNG 08 – AUTOMATION

Alle vorgesehenen Parameterbewegungen
müssen tatsächlich stattfinden.

PRÜFUNG 09 – GESANGSVERSTÄNDLICHKEIT

Nur sofern Gesang bearbeitet wird.

PRÜFUNG 10 – VARIANTENVIELFALT

Neue Variante mit bestehenden Varianten vergleichen.

Audioeigenschaften und Parameter berücksichtigen.

PRÜFUNG 11 – MUSIKALISCHE FUNKTION

Unterstützt der Effekt:

- Rhythmus?
- Übergang?
- Stimmung?
- Geschichte?
- Spezies-Branding?
- Wiedererkennung?

PRÜFUNG 12 – EFFEKTENDE

Ungewollte Restgeräusche und abrupte
Signalunterbrechungen erkennen.

Technische Analyse ersetzt keinen Hörtest.

============================================================
30 – BEWERTUNGS- UND LERNSYSTEM
============================================================

BEWERTUNGSKATEGORIEN:

Digitaler Charakter:       0–10
Klangqualität:              0–10
Originalität:               0–10
Emotionale Wirkung:        0–10
Rhythmische Integration:   0–10
Gesangsverständlichkeit:   0–10
Musikalische Integration:  0–10
Kontrollierte Verzerrung:   0–10
Wiedererkennungswert:       0–10
Variantenvielfalt:          0–10
Nutzerbewertung:            0–10

BEISPIEL:

Signalquelle: 9/10
Bitcrush-Effekt: 4/10
Automation: 8/10

KONSEQUENZ:

Signalquelle erhalten.
Automation grundsätzlich erhalten.
Bitcrush-Parameter verändern.

Nicht den vollständigen Klang neu erzeugen.

AUSWAHLVERTEILUNG ALS STARTVORSCHLAG:

60 %:
Variationen positiv bewerteter Kombinationen.

25 %:
Neue Kombinationen vorhandener Techniken.

15 %:
Experimentelle Varianten.

Die Verteilung konfigurierbar halten.

Gute Bewertungen dürfen nicht dazu führen,
dass der Agent ständig denselben Effekt verwendet.

Neue Erkenntnisse zunächst als Lernkandidaten speichern.

Nach Prüfung kontrolliert übernehmen.

============================================================
31 – LMMS-ADAPTER-INTEGRATION
============================================================

Der Agent muss vor der Projekterzeugung
die installierte LMMS-Version berücksichtigen.

BENÖTIGTE KOMPONENTEN:

- Effect Registry
- Parameter Registry
- Automation Registry
- Mixer Routing
- Render-System
- Qualitätsvalidator

Vorhandene NEXUS-Komponenten wiederverwenden.

Keine separate parallele Infrastruktur
nur für Bitcrush entwickeln.

BEISPIEL FÜR EIN SEMANTISCHES PARAMETERPROFIL:

{
  "recipe": "Bitcrush",
  "recipe_version": "1.0",
  "variant": "Cyberpunk Grit",
  "seed": 482195,
  "source": "bass_body",
  "plugin": "bitcrush",
  "parameters": {
    "input_gain_db": 0,
    "input_noise_percent": 2,
    "output_gain_db": -3,
    "output_clip_db": 0,
    "sample_rate_hz": 4500,
    "quantization_levels": 16,
    "stereo_difference": 0,
    "rate_enabled": true,
    "depth_enabled": true,
    "wet_percent": 55
  },
  "constraints": {
    "preserve_sub": true,
    "prevent_clipping": true,
    "check_mono": true,
    "preserve_original": true
  }
}

Dieses JSON ist ein Rezeptprofil.

Es ist kein direktes LMMS-Projektformat.

Der vorhandene Adapter übersetzt die semantischen
Parameter in die gültige Projektstruktur.

Vorgegebene Parameter dürfen nicht stillschweigend
ignoriert werden.

Bei fehlender Unterstützung:

Fehler oder nachvollziehbaren Fallback melden.

============================================================
32 – EXPORT UND WIEDERVERWENDUNG
============================================================

Zu jeder akzeptierten Variante speichern:

01 – Editierbares LMMS-Projekt (.mmp)
02 – Originalsignal (.wav)
03 – Bearbeitetes Signal (.wav)
04 – Separaten Effektanteil, sofern gerendert
05 – Vollständigen Klangmix (.wav)
06 – Parameterprofil (.json)
07 – Automationsprofil
08 – Effektkettenprofil
09 – Mixer-Routing
10 – Random Seed
11 – Rezeptversion
12 – LMMS-Version
13 – Plugin-Konfiguration
14 – Qualitätsbericht
15 – Bewertungsprofil
16 – Elternvariante
17 – Mutationshistorie

EXPORTFORMAT:

WAV.

Sample Rate:
Vorzugsweise 48000 Hz.

Bit-Tiefe:
24 Bit oder 32 Bit Float, sofern unterstützt.

Andernfalls höchstwertiges verfügbares WAV-Format.

WICHTIG:

Bitcrush wird als Effekt innerhalb des Projekts erzeugt.

Die Exportqualität soll trotzdem möglichst hoch bleiben.

Nicht zusätzlich die gesamte Audiodatei
mit niedriger Bit-Tiefe exportieren.

Alle zusammengehörigen Stems zeitlich ausrichten.

Benötigte Hall- und Delay-Tails vollständig erhalten.

============================================================
33 – ARBEITSABLAUF DES AGENTEN
============================================================

01. Musikalischen Auftrag verstehen.
02. Gewünschte emotionale Wirkung bestimmen.
03. Signalquelle identifizieren.
04. Vorhandene Rezepte durchsuchen.
05. Passende Effektarchitektur auswählen.
06. Eingangspegel kalibrieren.
07. Bitcrush konfigurieren.
08. Effektketten und Filter erstellen.
09. Automationen entwickeln.
10. Mehrere unterschiedliche Varianten erzeugen.
11. Varianten rendern.
12. Technische Qualität prüfen.
13. Musikalische Funktion beurteilen.
14. Beste Varianten bereitstellen.
15. Nutzerbewertung erfassen.
16. Geprüfte Erkenntnisse für weitere
    Klanggenerationen verwenden.

============================================================
34 – OBERSTES QUALITÄTSPRINZIP
============================================================

Bitcrush bedeutet nicht,
einen Klang möglichst stark zu beschädigen.

Es bedeutet,
digitale Unvollkommenheit gezielt zu gestalten.

Ein beschädigtes Signal kann eine Erinnerung erzählen.

Eine quantisierte Stimme kann künstliches Leben
zum Ausdruck bringen.

Ein zerfallender Klang kann das Ende einer
Zivilisation symbolisieren.

Und die Wiederherstellung eines Signals
kann sich wie eine Wiedergeburt anfühlen.

Der Agent soll nicht einfach Klangqualität reduzieren.

Er soll aus dem Verlust von Klangqualität
eine neue musikalische Qualität erschaffen.

============================================================
ENDE DES KLANGREZEPTS
============================================================