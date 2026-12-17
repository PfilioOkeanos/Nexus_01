============================================================
NEXUS – KLANGREZEPTBIBLIOTHEK
============================================================

NAME: Distortion
REZEPT-ID: FX-006 (Vorschlag)
VERSION: 1.0
KATEGORIE: Sound Design / Dynamics / Harmonics / Effects
SOFTWARE: LMMS
STEUERUNG: MIDI + Native LMMS Automation
ERZEUGUNG: Prozedurale Signalverarbeitung
VARIATIONSFÄHIG: Ja
AUTOMATIONSFÄHIG: Ja
GENREÜBERGREIFEND: Ja
MATHEMATISCH GENERIERBAR: Ja
FREQUENZABHÄNGIG: Ja
MULTIBANDFÄHIG: Über geeignete Signalaufteilung
SAMPLEUNABHÄNGIG: Ja
KOMBINIERBAR: Ja
LERNFÄHIG: Ja

============================================================
01 – DEFINITION UND ZIEL
============================================================

Distortion bezeichnet die gezielte Veränderung
der ursprünglichen Wellenform eines Audiosignals.

Durch nichtlineare Signalverarbeitung entstehen
zusätzliche Frequenzanteile.

Eine ursprünglich einfache Sinuswelle
kann dadurch einen komplexen Klangkörper erhalten.

Distortion kann folgende Eigenschaften erzeugen:

- Zusätzliche Obertöne.
- Wahrgenommene Lautheit.
- Klangverdichtung.
- Aggressivität.
- Wärme.
- Analogen Charakter.
- Metallische Rauheit.
- Digitale Artefakte.
- Kompression von Signalspitzen.
- Verbesserte Basswahrnehmung.
- Veränderte Transienten.
- Futuristische Materialeigenschaften.

ZIEL:

Der Agent soll Verzerrung nicht ausschließlich
als aggressiven Effekt verstehen.

Er soll eigene Verzerrungscharaktere entwickeln,
mathematisch beschreiben, musikalisch einsetzen
und anhand von Nutzerbewertungen verbessern.

Eine dezente Verzerrung kann einen Klang veredeln.

Eine starke Verzerrung kann seine
ursprüngliche Identität vollständig verändern.

============================================================
02 – ABGRENZUNG ZU ANDEREN KLANGBAUSTEINEN
============================================================

SATURATION:

Meist weichere nichtlineare Klangverdichtung.

OVERDRIVE:

Zunehmende Verzerrung durch stärkere
Anregung einer nichtlinearen Kennlinie.

DISTORTION:

Übergeordneter Begriff für die gezielte
Veränderung einer Wellenform.

FUZZ:

Starke Verzerrung mit häufig sehr
ausgeprägter Wellenformbegrenzung.

CLIPPING:

Begrenzung von Signalspitzen.

SOFT CLIPPING:

Weiche Annäherung an eine Amplitudengrenze.

HARD CLIPPING:

Abrupte Begrenzung der Amplitude.

BITCRUSH:

Reduzierung der Amplitudenauflösung
und gegebenenfalls der zeitlichen Auflösung.

WAVEFOLDING:

Zurückfaltung stärkerer Signalanteile.

COMPRESSION:

Dynamikbearbeitung.

Nicht jede Kompression erzeugt
eine musikalisch relevante Verzerrung.

FM-SYNTHESIS:

Erzeugung komplexer Frequenzstrukturen
durch Frequenzmodulation.

DISTORTION:

Bearbeitet ein vorhandenes Signal.

Der Agent muss diese Verfahren unterscheiden
und bei Bedarf miteinander kombinieren können.

============================================================
03 – MUSIKALISCHE WIRKUNGEN
============================================================

- Aggression
- Dominanz
- Selbstbewusstsein
- Wärme
- Luxus
- Eleganz
- Analoge Natürlichkeit
- Industrielle Härte
- Metallische Kraft
- Technologische Überlegenheit
- Rebellion
- Bedrohung
- Gefahr
- Chaos
- Kontrollverlust
- Emotionale Überforderung
- Nostalgie
- Intimität
- Rock-Energie
- Metal-Härte
- Straßencharakter
- Futurismus
- Monumentalität
- Kosmische Fremdartigkeit
- Maschinelle Präzision
- Organische Lebendigkeit
- Vulkanische Energie
- Digitale Beschädigung
- Apokalyptische Spannung

Nicht jede Wirkung benötigt starke Verzerrung.

Für luxuriöse Musik kann bereits
eine geringe harmonische Anreicherung genügen.

============================================================
04 – TECHNISCHE STEUERUNGSARCHITEKTUR
============================================================

SYSTEM A – MIDI

Verantwortlich für:

- Tonhöhe.
- Notenlänge.
- Velocity.
- Timing.
- Rhythmische Artikulation.
- Instrumentenzuordnung.
- Unterstützte Controller.
- Unterstützte Pitch-Bend-Daten.

SYSTEM B – SIGNALQUELLE

Erzeugt den ursprünglichen Klang.

Beispiele:

TripleOscillator.
Kicker.
SF2 Player.
ZynAddSubFX.
AudioFileProcessor.
Gesangsaudio.
Gerenderte Stems.

SYSTEM C – DISTORTION PROCESSOR

Verantwortlich für:

- Nichtlineare Übertragungskurve.
- Input Gain.
- Output Gain.
- Clipping.
- Verzerrungscharakter.
- Wet/Dry-Verhältnis.
- Frequenzabhängige Bearbeitung.

SYSTEM D – NATIVE LMMS AUTOMATION

Verantwortlich für:

- Drive-Entwicklung.
- Lautstärke.
- Effektanteil.
- Filterbewegung.
- Klangtransformation.
- Automatisierte Übergänge.

SYSTEM E – NEXUS

Verantwortlich für:

- Auswahl der Signalquelle.
- Musikalische Funktionsanalyse.
- Erzeugung eigener Verzerrungskurven.
- MIDI-Komposition.
- LMMS-Projektgenerierung.
- Rendering.
- Qualitätsprüfung.
- Variantenbildung.
- Kontrolliertes Lernen.

WICHTIG:

Distortion ist primär ein Audioeffekt.

MIDI erzeugt oder triggert die Signalquelle.

Die tatsächliche Verzerrung entsteht
durch die konfigurierte Signalverarbeitung.

Eine MIDI-Datei allein speichert
keine vollständige Distortion-Architektur.

============================================================
05 – FUNKTIONALE LAYER-ARCHITEKTUR
============================================================

L01 – CLEAN CORE

Unverzerrtes Originalsignal.

L02 – SATURATION LAYER

Dezente harmonische Verdichtung.

L03 – OVERDRIVE LAYER

Mittlere klangliche Rauheit.

L04 – DISTORTION CORE

Hauptverzerrung.

L05 – FUZZ LAYER

Stark veränderte Wellenform.

L06 – SUB PROTECTION

Geschütztes tieffrequentes Fundament.

L07 – MID DISTORTION

Verzerrung der mittleren Frequenzen.

L08 – HIGH DISTORTION

Gezielte Verzerrung oberer Frequenzen.

L09 – DIGITAL DAMAGE

Bitcrush und digitale Artefakte.

L10 – TRANSIENT PROTECTION

Erhaltung wichtiger Anschläge.

L11 – METALLIC CHARACTER

Unharmonische Materialresonanzen.

L12 – NOISE CHARACTER

Kontrollierte Geräuschanteile.

L13 – FILTER CONTROL

Frequenzsteuerung vor und nach Verzerrung.

L14 – MOVEMENT

Zeitliche Veränderung der Verzerrung.

L15 – SPACE

Räumliche Verarbeitung.

L16 – OUTPUT CONTROL

Pegelkompensation und Headroom.

EINFACHE ARCHITEKTUR:

Signalquelle + Waveshaper.

MITTLERE ARCHITEKTUR:

Clean Core + Distortion + EQ.

KOMPLEXE ARCHITEKTUR:

Clean Core + Sub Protection
+ Mid Distortion + High Distortion
+ Digital Damage + Automation.

Nicht sämtliche Layer gleichzeitig aktivieren.

============================================================
06 – LMMS-INSTRUMENTENBIBLIOTHEK
============================================================

TRIPLEOSCILLATOR:

Geeignet für:

- Distorted Bass.
- Reese Bass.
- Aggressive Leads.
- Distorted Chords.
- Industrial Synths.
- Metalartige Klangfarben.
- Noise Distortion.

KICKER:

Geeignet für:

- Verzerrte Kicks.
- Hardstyle Kicks.
- Industrial Percussion.
- Bass Impacts.
- Aggressive Booms.

Kicker besitzt eigene Parameter für
die Verzerrung am Anfang und Ende
der Klangentwicklung.

ZYNADDSUBFX:

Geeignet für:

- Organische Verzerrung.
- Komplexe Synthesizer.
- Warme Klangflächen.
- Aggressive Leads.

SF2 PLAYER:

Geeignet für:

- Gitarren.
- Klavier.
- Streicher.
- Blechbläser.
- Bassinstrumente.
- Orchestrale Verzerrung.

MONSTRO:

Sofern installiert:

- Komplexe FM-Klangquellen.
- Futuristische Distortion.
- Metallische Synthese.

BITINVADER:

Geeignet für:

- Digitale Verzerrung.
- Experimentelle Wellenformen.
- Retro-Computerklänge.

AUDIOFILEPROCESSOR:

Geeignet für:

- Samples.
- Gerenderte Klangquellen.
- Vocal-Effekte.
- Soundeffekte.

============================================================
07 – LMMS-EFFEKTBIBLIOTHEK
============================================================

PRIMÄRER EFFEKT:

Waveshaper Effect.

WEITERE EFFEKTE:

Equalizer.
Dual Filter.
Amplifier.
Bitcrush.
Dynamics Processor.
Delay.
ReverbSC.

OPTIONAL, WENN INSTALLIERT:

Slew Distortion.
LADSPA Distortion.
Gitarrenverstärker-Simulation.
Cabinet Simulation.
Soft Clipper.
Hard Clipper.
Oversampling-fähige Distortion.
Multiband Distortion.
Compressor.
Limiter.

Slew Distortion ist unter anderem
in neueren LMMS-1.3-Entwicklungsversionen
enthalten.

Nicht voraussetzen, dass dieser Effekt
in jeder LMMS-Version vorhanden ist.

Vorhandene Plugin-Registry verwenden.

Keine zusätzlichen Plugins installieren,
wenn der gewünschte Klang mit vorhandenen
Instrumenten erzeugt werden kann.

============================================================
08 – DISTORTION-GRUNDTYPEN
============================================================

TYP 01 – WARM SATURATION

Weiche harmonische Verdichtung.

Geeignet für:

Gesang.
Klavier.
Bass.
Luxuriöse Musik.
Analoge Synthesizer.

------------------------------------------------------------

TYP 02 – SOFT CLIPPING

Signalspitzen werden weich begrenzt.

Geeignet für:

Drums.
Bass.
Synthesizer.
Kontrollierte Lautheitsverdichtung.

------------------------------------------------------------

TYP 03 – HARD CLIPPING

Signalspitzen werden abrupt begrenzt.

Wirkung:

Aggressiv.
Direkt.
Obertonreich.

------------------------------------------------------------

TYP 04 – OVERDRIVE

Moderate bis starke Anregung
einer nichtlinearen Übertragungskurve.

------------------------------------------------------------

TYP 05 – FUZZ

Extreme Verdichtung und
stark veränderte Wellenform.

------------------------------------------------------------

TYP 06 – WAVEFOLDING

Stärkere Signalanteile werden
innerhalb der Kennlinie zurückgeführt.

Wirkung:

Experimentell.
Metallisch.
Futuristisch.

------------------------------------------------------------

TYP 07 – DIGITAL DISTORTION

Quantisierung.
Sample-Rate-Reduktion.
Digitale Fragmentierung.

Vorhandenes Bitcrush-Rezept nutzen.

------------------------------------------------------------

TYP 08 – PARALLEL DISTORTION

Unverzerrtes Originalsignal
mit verzerrtem Signal kombinieren.

------------------------------------------------------------

TYP 09 – FREQUENCY-SELECTIVE DISTORTION

Nur bestimmte Frequenzbereiche verzerren.

------------------------------------------------------------

TYP 10 – MULTIBAND DISTORTION

Signal auf mehrere Frequenzbereiche aufteilen.

Jeden Frequenzbereich
unterschiedlich bearbeiten.

------------------------------------------------------------

TYP 11 – DYNAMIC DISTORTION

Verzerrungsintensität verändert sich
abhängig von Signalpegel oder Automation.

------------------------------------------------------------

TYP 12 – ASYMMETRIC DISTORTION

Positive und negative Signalhälften
werden unterschiedlich verarbeitet.

Benötigt einen geeigneten Prozessor.

Der native Waveshaper von LMMS 1.2.2
verwendet eine gespiegelte Kennlinie.

Echte asymmetrische Verzerrung ist damit
nicht direkt über eine einzelne
Waveshaper-Kurve realisierbar.

============================================================
09 – MATHEMATISCHE GRUNDLAGEN
============================================================

LINEARES SIGNAL:

y = x

Das Ausgangssignal entspricht
dem Eingangssignal.

LINEARE VERSTÄRKUNG:

y = gain × x

Solange keine nichtlineare Begrenzung
stattfindet, entstehen dadurch allein
keine zusätzlichen Obertöne.

NICHTLINEARE VERARBEITUNG:

y = f(x)

Die Übertragungsfunktion verändert
die Wellenform des Eingangssignals.

ALLGEMEINES DISTORTION-MODELL:

input_signal = x

driven_signal = x × input_gain

processed_signal = f(driven_signal)

wet_signal = processed_signal × output_gain

final_signal =
    dry_signal × (1 - wet)
    + wet_signal × wet

wet liegt zwischen 0 und 1.

DIE WICHTIGSTEN PARAMETER:

Input Gain:
Bestimmt die Anregung der Kennlinie.

Transfer Curve:
Bestimmt die Form der Verzerrung.

Output Gain:
Kontrolliert den Ausgangspegel.

Wet/Dry:
Bestimmt den Anteil des bearbeiteten Signals.

Filter:
Bestimmt, welche Frequenzen
die Verzerrung besonders beeinflussen.

============================================================
10 – DISTORTION-KURVENBIBLIOTHEK
============================================================

Alle folgenden Funktionen sind
mathematische Ausgangsmodelle.

Für den nativen LMMS-Waveshaper
werden positive Eingangsamplituden
zwischen 0 und 1 abgebildet.

Der Prozessor spiegelt die Kennlinie
auf negative Signalhälften.

------------------------------------------------------------

KURVE 01 – LINEAR

f(x) = x

Funktion:

Neutraler Referenzzustand.

------------------------------------------------------------

KURVE 02 – TANH SATURATION

f(x) = tanh(k × x) / tanh(k)

k = 0,5–8 als Startbereich.

Niedriger Wert:

Weiche Sättigung.

Hoher Wert:

Starke Verdichtung.

------------------------------------------------------------

KURVE 03 – ARCTANGENT

f(x) = atan(k × x) / atan(k)

k = 0,5–10.

Wirkung:

Weiche, kontrollierte Verzerrung.

------------------------------------------------------------

KURVE 04 – SOFT SIGN

f(x) = ((1 + k) × x) / (1 + k × x)

Für x zwischen 0 und 1.

k = 0,1–8.

Wirkung:

Breite harmonische Verdichtung.

------------------------------------------------------------

KURVE 05 – HARD CLIP

f(x) = min(x / threshold, 1)

threshold = 0,1–0,9.

Je niedriger der Threshold,
desto früher wird das Signal begrenzt.

Ausgangspegel anschließend kompensieren.

------------------------------------------------------------

KURVE 06 – SINE SHAPING

f(x) = sin(pi × x / 2)

Wirkung:

Weiche harmonische Anreicherung.

------------------------------------------------------------

KURVE 07 – EXPONENTIAL SATURATION

f(x) =
    (1 - exp(-k × x))
    / (1 - exp(-k))

k = 0,5–8.

Wirkung:

Schnell einsetzende Verdichtung.

------------------------------------------------------------

KURVE 08 – POWER SHAPING

f(x) = x^gamma

gamma = 0,5–2.

gamma unter 1:

Leise Signalanteile werden relativ verstärkt.

gamma über 1:

Leise Signalanteile werden relativ abgeschwächt.

Bei sehr kleinen gamma-Werten
auf Rauschen und abrupte Veränderungen
nahe der Nulllinie achten.

------------------------------------------------------------

KURVE 09 – TRIANGULAR FOLD

u = k × x

f(x) = 1 - abs((u modulo 2) - 1)

Wirkung:

Zurückgefaltete Amplituden.

Diese positive Kennlinie erzeugt
einen wavefolding-artigen Charakter.

Für vollständig bipolares Wavefolding
gegebenenfalls einen anderen
Signalprozessor verwenden.

------------------------------------------------------------

KURVE 10 – HYBRID CURVE

f(x) =
    weight × curve_A(x)
    + (1 - weight) × curve_B(x)

weight = 0–1.

Erlaubt neue Übergangsformen
zwischen vorhandenen Kennlinien.

------------------------------------------------------------

KURVE 11 – CUSTOM SPLINE

Mehrere Kontrollpunkte definieren.

Dazwischen weich interpolieren.

Der Agent kann dadurch eigene
Verzerrungscharaktere entwickeln.

------------------------------------------------------------

KURVE 12 – MULTISTAGE FOLD

Mehrere kontrollierte Spitzen
und Rückführungen innerhalb der Kennlinie.

Geeignet für:

Experimentelle Synthesizer.
Alien Sound Design.
Metallische Materialstrukturen.

Nicht monotone Kurven nur bewusst einsetzen.

============================================================
11 – LMMS-WAVESHAPER: KONKRETE BEDIENUNG
============================================================

MANUELLE REFERENZUMSETZUNG:

1. Instrument im Song Editor erstellen.

2. Instrument auf einen eigenen
   FX-Mixer-Kanal routen.

3. FX-Mixer öffnen.

4. Gewünschten Kanal auswählen.

5. Add Effect öffnen.

6. Waveshaper Effect hinzufügen.

7. Effektsteuerung öffnen.

8. Übertragungskurve bearbeiten.

9. INPUT einstellen.

10. OUTPUT einstellen.

11. Clip Input bei Bedarf aktivieren.

12. Wet/Dry am Effekt konfigurieren.

13. Ausgangssignal abhören.

14. Equalizer nach dem Waveshaper ergänzen.

15. Ausgangspegel kompensieren.

16. Projekt speichern.

WAVESHAPER-KURVE:

X-Achse:

Lineare Eingangsamplitude.

Y-Achse:

Lineare Ausgangsamplitude.

Beide Achsen beziehen sich
auf die Wellenformamplitude.

Sie entsprechen nicht unmittelbar dB-Werten.

RESET:

Stellt die neutrale Kennlinie wieder her.

SMOOTH:

Glättet die Kurve.

+/- 1 dB:

Verändert die Höhe der Kennlinie.

INPUT:

Verstärkung vor der Kennlinie.

OUTPUT:

Verstärkung nach der Kennlinie.

CLIP INPUT:

Begrenzt die Eingangsamplitude
vor der eigentlichen Kurvenverarbeitung.

============================================================
12 – NATIVE LMMS-PARAMETERABBILDUNG
============================================================

Besonders wichtig für die Automatisierung.

Im Quellcode von LMMS 1.2.2 sind
folgende Waveshaper-Parameter vorhanden:

inputGain
outputGain
clipInput
waveShape

INPUT GAIN:

Standardwert: 1,0.

Nativer Wertebereich:

0,0–5,0.

OUTPUT GAIN:

Standardwert: 1,0.

Nativer Wertebereich:

0,0–5,0.

CLIP INPUT:

Boolescher Parameter.

WAVESHAPE:

200 Float-Werte.

Die Kurve wird im Projektformat
Base64-kodiert gespeichert.

Jeder Kurvenwert beschreibt
eine positive Ausgangsamplitude.

KURVENRASTER:

Index 0:
Eingangsamplitude 1 / 200.

Index 1:
Eingangsamplitude 2 / 200.

Index 199:
Eingangsamplitude 200 / 200 = 1.

FORMEL:

x_i = (i + 1) / 200

i liegt zwischen 0 und 199.

Der Nullpunkt wird bei der Verarbeitung
gesondert berücksichtigt.

Die Kennlinie wird für negative
Signalhälften gespiegelt.

WICHTIG:

Bei LMMS 1.2.2 kann ein Eingangssignal
oberhalb des Kurvenbereichs bei deaktiviertem
Clip Input weiter anwachsen.

Der letzte Kurvenwert ist dann
nicht automatisch eine harte Ausgangsgrenze.

Deshalb:

Input Gain kontrollieren.

Clip Input für entsprechende
Clipping-Architekturen bewusst konfigurieren.

Den tatsächlichen Ausgangspegel messen.

Das native Format ist versionsabhängig.

Vorhandene Parameter-Registry verwenden.

Die installierte LMMS-Version
muss vor dem Schreiben nativer
Projektparameter bestätigt werden.

============================================================
13 – PYTHON-GENERATOR FÜR WAVESHAPER-KURVEN
============================================================

Der Agent soll eigene Kennlinien erzeugen können.

Referenz für LMMS 1.2.2
auf Little-Endian-Systemen:

import math
import struct
import base64

POINT_COUNT = 200

def clamp(value, minimum=0.0, maximum=1.0):

    return max(minimum, min(maximum, value))


def transfer_function(x, curve_type, strength=2.0):

    k = max(0.01, float(strength))

    if curve_type == "linear":

        return x

    if curve_type == "tanh":

        return math.tanh(k * x) / math.tanh(k)

    if curve_type == "atan":

        return math.atan(k * x) / math.atan(k)

    if curve_type == "softsign":

        return ((1 + k) * x) / (1 + k * x)

    if curve_type == "hardclip":

        threshold = clamp(
            1.0 / k,
            0.05,
            1.0
        )

        return min(x / threshold, 1.0)

    if curve_type == "sine":

        return math.sin(math.pi * x / 2)

    if curve_type == "exponential":

        return (
            -math.expm1(-k * x)
            / -math.expm1(-k)
        )

    if curve_type == "power":

        gamma = clamp(k, 0.25, 4.0)

        return x ** gamma

    if curve_type == "triangle_fold":

        u = k * x

        return 1.0 - abs((u % 2.0) - 1.0)

    raise ValueError(
        f"Unknown curve type: {curve_type}"
    )


def generate_curve(curve_type, strength=2.0):

    curve = []

    for i in range(POINT_COUNT):

        x = (i + 1) / POINT_COUNT

        y = transfer_function(
            x,
            curve_type,
            strength
        )

        if not math.isfinite(y):

            raise ValueError(
                "Invalid curve value"
            )

        curve.append(clamp(y))

    return curve


def encode_lmms_waveshape(curve):

    if len(curve) != POINT_COUNT:

        raise ValueError(
            "Expected exactly 200 points"
        )

    for value in curve:

        if not math.isfinite(value):

            raise ValueError(
                "Non-finite curve value"
            )

        if not 0.0 <= value <= 1.0:

            raise ValueError(
                "Curve value outside valid range"
            )

    raw = struct.pack("<200f", *curve)

    assert len(raw) == 800

    encoded = base64.b64encode(raw)

    return encoded.decode("ascii")


curve = generate_curve(
    curve_type="tanh",
    strength=3.0
)

wave_shape = encode_lmms_waveshape(curve)

print(wave_shape)

ERGEBNIS:

Ein Base64-String für eine
mathematisch erzeugte Verzerrungskurve.

Dieser String kann durch einen
versionskompatiblen LMMS-Adapter
in das bestätigte Waveshaper-Element
eines LMMS-Projekts eingetragen werden.

WICHTIG:

Das Beispiel erzeugt ausschließlich
die Kurvendaten.

Es erzeugt kein vollständiges LMMS-Projekt.

Effektcontainer, Plugin-ID, Wet/Dry,
Routing und Automationsreferenzen
aus gültigen Referenzprojekten übernehmen.

============================================================
14 – KURVENMORPHING
============================================================

Der Agent soll aus zwei vorhandenen
Verzerrungscharakteren neue Kennlinien erzeugen.

BEISPIEL:

Kurve A:

Warme Tanh-Sättigung.

Kurve B:

Aggressives Hard Clipping.

MORPHING:

def morph_curves(curve_a, curve_b, amount):

    if len(curve_a) != len(curve_b):

        raise ValueError(
            "Different curve sizes"
        )

    amount = max(0.0, min(1.0, amount))

    return [
        (1.0 - amount) * a + amount * b
        for a, b in zip(curve_a, curve_b)
    ]


warm = generate_curve("tanh", 1.2)

hard = generate_curve("hardclip", 4.0)

hybrid = morph_curves(
    warm,
    hard,
    0.35
)

Dadurch entstehen neue Kurven,
die nicht lediglich unterschiedliche
Drive-Werte desselben Effekts darstellen.

WICHTIG:

Eine gespeicherte Waveshaper-Kurve
ist nicht automatisch als vollständige
Kurve in Echtzeit automatisierbar.

Für zeitliches Kurvenmorphing:

Zwei Effektpfade mit verschiedenen Kurven
erzeugen und kontrolliert überblenden.

Alternativ einen geeigneten
morphingfähigen Effekt verwenden.

Keine nicht unterstützte native
Kurvenautomation voraussetzen.

============================================================
15 – INTELLIGENTE KURVENMUTATION
============================================================

Der Agent soll eigenständige
Übertragungskurven entwickeln.

MUTIERBARE EIGENSCHAFTEN:

- Kurvensteilheit.
- Sättigungspunkt.
- Soft-Knee-Bereich.
- Clipping-Schwelle.
- Krümmung.
- Ausgangsmaximum.
- Lokale Kurvenabschnitte.
- Anzahl der Faltungen.
- Übergang zwischen Kurventypen.
- Reaktion auf schwache Signale.
- Reaktion auf starke Signale.

SICHERER GENERATIONSPROZESS:

1. Neutrale oder validierte Elternkurve auswählen.

2. Einige Kontrollpunkte verändern.

3. Kurve interpolieren.

4. Wertebereich validieren.

5. Unbeabsichtigte Sprünge erkennen.

6. Gewünschte Monotonie überprüfen.

7. Nullpunkt erhalten.

8. Testsignal rendern.

9. Pegel kompensieren.

10. Obertonstruktur analysieren.

11. Musikalische Wirkung bewerten.

Für Saturation:

Monoton ansteigende Kurven bevorzugen.

Für Wavefolding:

Bewusste nicht monotone Abschnitte erlauben.

Random Seed speichern.

============================================================
16 – BASISPROJEKT
============================================================

PROJEKTNAME:

FX_006_Distortion_Base

TEMPO:

120 BPM.

TAKTART:

4/4.

TESTTONART:

D-Moll.

MIDI-FORMAT:

Standard MIDI File Format 1.

MIDI-AUFLÖSUNG:

480 PPQ.

PROJEKTLÄNGE:

16 Takte plus erforderliche Effekt-Tails.

TESTSTRUKTUR:

Takt 1–2:

Unverzerrtes Referenzsignal.

Takt 3–4:

Warme Saturation.

Takt 5–6:

Overdrive.

Takt 7–8:

Hard Clipping.

Takt 9–10:

Parallele Distortion.

Takt 11–12:

Wavefolding-artige Verzerrung.

Takt 13–14:

Digitale Distortion.

Takt 15–16:

Automatisierte Klangtransformation.

Für objektive Vergleiche:

Zusätzlich exakt dasselbe MIDI-Pattern
mit jeder einzelnen Architektur
in getrennten Projekten rendern.

Dadurch bleiben Komposition
und Ausgangssignal vergleichbar.

============================================================
17 – MIDI-ZEITUMRECHNUNG
============================================================

Bei 480 PPQ:

Viertelnote:       480 Ticks
Achtelnote:        240 Ticks
Sechzehntelnote:   120 Ticks
32stel-Note:        60 Ticks
Halbe Note:        960 Ticks
Ganze Note:       1920 Ticks

Bei 120 BPM:

1 Sekunde = 960 Ticks.

TAKTANFÄNGE:

Takt 1:       0
Takt 3:    3840
Takt 5:    7680
Takt 7:   11520
Takt 9:   15360
Takt 11:  19200
Takt 13:  23040
Takt 15:  26880
Takt 17:  30720

FORMEL:

ticks = Sekunden × BPM / 60 × PPQ

Native LMMS-Zeitauflösung separat behandeln.

Bei bestätigten 48 LMMS-Ticks pro Viertelnote:

native_ticks = MIDI_ticks × 48 / 480

============================================================
18 – FX-MIXER-ARCHITEKTUR
============================================================

FX01 – CLEAN_SOURCE
FX02 – CLEAN_SUB
FX03 – SATURATION
FX04 – OVERDRIVE
FX05 – DISTORTION_CORE
FX06 – FUZZ
FX07 – MID_DISTORTION
FX08 – HIGH_DISTORTION
FX09 – DIGITAL_DAMAGE
FX10 – TRANSIENT_SUPPORT
FX11 – DISTORTION_SPACE
FX12 – DISTORTION_MASTER

ROUTING:

CLEAN_SOURCE
    -> DISTORTION_MASTER

CLEAN_SUB
    -> DISTORTION_MASTER

DISTORTION_CORE
    -> DISTORTION_MASTER

Geeignete obere Klanganteile
    -> DISTORTION_SPACE
    -> DISTORTION_MASTER

DISTORTION_MASTER
    -> HAUPTMASTER

Bei paralleler Verarbeitung:

Originalsignal und Effektpfad
separat regelbar halten.

Doppelte Signalwege vermeiden.

Bei Frequenzaufteilung:

Filtercharakteristik und
Phasenbeziehungen kontrollieren.

Nicht das vollständige Originalsignal
plus sämtliche Frequenzbänder
unbeabsichtigt gleichzeitig summieren.

============================================================
19 – BASISREZEPT: CLEAN SOURCE
============================================================

INSTRUMENT:

TripleOscillator.

OSC 1:

Sine.
Volume: 45 %.
Coarse: 0.

OSC 2:

Triangle.
Volume: 20 %.
Coarse: 0.

OSC 3:

Deaktiviert.

Modulation:

Mix.

VOLUME ENVELOPE – AKUSTISCHE ZIELWERTE:

Attack: 10 ms.
Decay: 200 ms.
Sustain: 75 %.
Release: 150 ms.

FILTER:

Lowpass: 5000 Hz.

REVERB:

Deaktiviert.

DISTORTION:

Deaktiviert.

MIDI:

D3 = 50.

Velocity: 90.

ZIEL:

Ein klar definiertes Referenzsignal
für den Vergleich unterschiedlicher
Distortion-Verfahren.

Vor Effektverarbeitung den Signalpegel
beispielsweise auf -12 bis -9 dBFS Peak
kalibrieren.

============================================================
20 – BASISREZEPT: WARM SATURATION
============================================================

SIGNALQUELLE:

Synthesizer.
E-Piano.
Klavier.
Streicher.
Bass.

EFFEKTKETTE:

Optionaler Highpass
-> Waveshaper
-> Equalizer

WAVESHAPER:

Kurventyp: Tanh.

Kurvenstärke k: 0,7–1,5.

Input Gain:

1,0–1,6.

Clip Input:

Nach Signalpegel und Zielcharakter wählen.

Wet:

15–40 %.

Output Gain:

Zunächst 0,7–1,0.

Anschließend Pegelkompensation messen.

EQ:

Bei Bedarf:

Unnötige Tiefmitten reduzieren.

Höhen kontrolliert erhalten.

WIRKUNG:

Warm.
Elegant.
Analog.
Musikalisch.
Luxuriös.

Geeignet für:

Soul.
Jazz.
Hip-Hop.
Lo-Fi.
Country.
Emotionale Musik.
Melodic Techno.

============================================================
21 – BASISREZEPT: ANALOG OVERDRIVE
============================================================

SIGNALQUELLE:

TripleOscillator.

OSC 1:

Saw, 40 %.

OSC 2:

Triangle, 30 %.

OSC 3:

Sine, 10 %.

WAVESHAPER:

Kurventyp: Arctangent.

Kurvenstärke: 2–4.

Input Gain:

1,5–2,5.

Wet:

40–75 %.

Output Gain:

Nach Pegelkompensation.

PRE-FILTER:

Lowpass: 5000–9000 Hz.

POST-EQ:

Lowpass: 6000–10000 Hz.

Bei unangenehmen Resonanzen:

Bereich 2000–4500 Hz untersuchen.

WIRKUNG:

Kräftig.
Warm.
Selbstbewusst.
Rockartig.

============================================================
22 – BASISREZEPT: SOFT CLIPPING
============================================================

ZIEL:

Kontrollierte Signalverdichtung
und Begrenzung hoher Spitzen.

WAVESHAPER:

Kurventyp: Tanh.

Kurvenstärke:

2–4.

Input Gain:

1,0–2,5.

Clip Input:

Aktivieren, wenn die Eingangsbegrenzung
Teil der vorgesehenen Architektur ist.

Wet:

60–100 %.

Output Gain:

Automatisch kalibrieren.

ANWENDUNG:

Kick.
Snare.
Bass.
Synth Lead.
Percussion-Gruppe.

WICHTIG:

Soft Clipping ist kein automatischer
Ersatz für einen True-Peak-Limiter.

Die nachfolgende Signalverarbeitung
kann erneut höhere Spitzen erzeugen.

============================================================
23 – BASISREZEPT: HARD CLIPPING
============================================================

WAVESHAPER:

Kurventyp: Hard Clip.

Beispielkennlinie:

x = 0,0   y = 0,0
x = 0,1   y = 0,25
x = 0,2   y = 0,50
x = 0,3   y = 0,75
x = 0,4   y = 1,00
x = 1,0   y = 1,00

Input Gain:

1,5–3,0.

Clip Input:

Aktiviert.

Wet:

30–100 %.

POST-EQ:

Lowpass:

4000–10000 Hz,
abhängig vom gewünschten Charakter.

WIRKUNG:

Hart.
Aggressiv.
Direkt.
Durchsetzungsfähig.

Geeignet für:

Industrial.
Hard Techno.
Metal.
Hardstyle.
Aggressive Soundeffekte.

Starkes Hard Clipping kann
erhebliche hochfrequente Obertöne erzeugen.

Aliasing und spektrale Schärfe kontrollieren.

============================================================
24 – BASISREZEPT: FUZZ DISTORTION
============================================================

SIGNALQUELLE:

Saw.
Square.
Gitarrenartige Klänge.
Synth Bass.

WAVESHAPER:

Kurventyp: Tanh oder Hard Clip.

Kurvenstärke:

6–12.

Input Gain:

2,0–4,0.

Clip Input:

Aktiviert.

Wet:

80–100 %.

PRE-EQ:

Highpass: 80–150 Hz,
abhängig von Instrument und Register.

POST-EQ:

Lowpass: 3500–6500 Hz.

Optional:

Breite Betonung geeigneter Mitten.

FREQUENZKONTROLLE:

Tiefe Frequenzen nicht unkontrolliert
durch extreme Verzerrung verdichten.

WIRKUNG:

Extrem.
Roh.
Schmutzig.
Rebellisch.
Druckvoll.

============================================================
25 – BASISREZEPT: DISTORTED 808
============================================================

Vorhandenes Bassline-Rezept wiederverwenden.

ARCHITEKTUR:

Clean Sub.
Distorted Bass Body.

SIGNALQUELLE A – SUB:

TripleOscillator.

Sine: 55 %.

Keine zusätzliche Verstimmung.

Filter:

Lowpass ungefähr 100–140 Hz.

Hall:

Deaktiviert.

SIGNALQUELLE B – BODY:

Aus derselben Basskomposition abgeleitet.

Triangle: 35 %.

Sine: 20 %.

Saw: 10 %.

WAVESHAPER:

Tanh.

Kurvenstärke: 3–6.

Input Gain:

1,8–3,0.

Wet:

70–100 %.

Clip Input:

Aktiviert, wenn für die Zielkurve benötigt.

POST-EQ:

Highpass: ungefähr 100–150 Hz.

Lowpass: 3500–6500 Hz.

MIDI:

D2 = 38.
F2 = 41.
G2 = 43.
A1 = 33.

VELOCITY:

85–110.

MIXING:

Clean Sub bleibt Fundament.

Distorted Body wird ergänzend
und kontrolliert zugemischt.

WIRKUNG:

Dominanter Hip-Hop.
Trap.
Street Rap.
Cyberpunk.

Der Bass soll auch auf kleineren
Lautsprechern über seine Obertöne
wahrnehmbar bleiben.

============================================================
26 – BASISREZEPT: DISTORTED REESE BASS
============================================================

INSTRUMENT:

TripleOscillator.

OSC 1:

Saw, 40 %.

Fine Left: -8 Cent.
Fine Right: -8 Cent.

OSC 2:

Saw, 40 %.

Fine Left: +8 Cent.
Fine Right: +8 Cent.

OSC 3:

Triangle, 10 %.

Modulation:

Mix + Mix.

ENVELOPE:

Attack: 30 ms.
Decay: 400 ms.
Sustain: 80 %.
Release: 150 ms.

PRE-FILTER:

Lowpass: 1200–3000 Hz.

WAVESHAPER:

Arctangent oder Hybrid Curve.

Input Gain:

1,5–3,0.

Wet:

40–85 %.

POST-FILTER:

Highpass: ungefähr 100 Hz,
wenn separater Sub verwendet wird.

Lowpass: 5000–9000 Hz.

OPTIONAL:

Langsame Filterbewegung.

Unterschiedliche Detuning-Werte.

Paralleler Clean Sub.

WIRKUNG:

Drum and Bass.
Cyberpunk.
Dark Techno.
Industrial.
Futuristische Bedrohung.

============================================================
27 – BASISREZEPT: DISTORTED KICK
============================================================

INSTRUMENT:

Kicker.

AKUSTISCHE STARTZIELE:

Start Frequency:

150–250 Hz.

End Frequency:

45–60 Hz.

Length:

120–220 ms.

Noise:

Gering.

Kicker-eigene Start- und End-Distortion
anhand der installierten Version kalibrieren.

EXTERNE EFFEKTKETTE:

Waveshaper
-> Equalizer

WAVESHAPER:

Tanh oder Soft-Clipping-Kurve.

Kurvenstärke:

2–4.

Input Gain:

1,2–2,0.

Wet:

30–70 %.

POST-EQ:

Unnötige Schärfe reduzieren.

Tieffrequentes Fundament kontrollieren.

Für Hardstyle:

Härtere Kurve.
Längere Bassentwicklung.
Zusätzlicher verzerrter Body.

WICHTIG:

Verzerrung verändert
den wahrgenommenen Kick-Anschlag.

Der Agent muss Punch,
Bassenergie und Ausklang
getrennt beurteilen.

============================================================
28 – BASISREZEPT: DISTORTED SNARE
============================================================

SIGNALQUELLE:

Vorhandene Snare.

Alternative:

TripleOscillator.

White Noise: 40 %.

Triangle: 20 %.

Kurze Hüllkurve.

EFFEKTKETTE:

Highpass
-> Waveshaper
-> Equalizer

PRE-HIGHPASS:

100–200 Hz.

WAVESHAPER:

Tanh oder Hard Clip.

Input Gain:

1,5–2,5.

Wet:

15–50 %.

POST-EQ:

Bereich 2000–8000 Hz kontrollieren.

OPTIONAL:

Paralleles unverzerrtes Signal.

WIRKUNG:

Durchsetzungsfähige Snare.
Industrial Percussion.
Aggressiver Hip-Hop.

============================================================
29 – BASISREZEPT: DISTORTED METAL GUITAR
============================================================

SIGNALQUELLE:

SF2 Player mit geeignetem Gitarrenpreset.

Alternativ:

Gitarrenartige TripleOscillator-Synthese.

OSC 1:

Saw, 45 %.

OSC 2:

Square, 15 %.

OSC 3:

Triangle, 15 %.

ENVELOPE:

Attack: 5 ms.
Decay: 250 ms.
Sustain: 65 %.
Release: 80 ms.

MIDI:

Power Chords.

D3 – A3.

MIDI:

50 – 57.

Optional:

D4 = 62.

EFFEKTKETTE:

Pre-EQ
-> Overdrive
-> Distortion
-> Cabinet Simulation, sofern vorhanden
-> Post-EQ

PRE-EQ:

Highpass: 80–120 Hz.

DISTORTION:

Tanh oder Hard Clip.

Input Gain:

2,0–4,0.

Wet:

80–100 %.

POST-EQ OHNE CABINET:

Lowpass: 3500–6500 Hz.

Mitten nach Klangcharakter formen.

STEREO:

Zwei eigenständig gespielte
Gitarrenvarianten erzeugen.

Nicht lediglich dieselbe Audiodatei
identisch nach links und rechts kopieren.

WICHTIG:

Synthesizer und SoundFonts können
gitarrenartige Klänge erzeugen.

Realistische Metal-Gitarren benötigen
zusätzlich überzeugende Artikulationen,
geeignete Samples oder Gitarrenmodelle.

============================================================
30 – BASISREZEPT: DISTORTED SYNTH LEAD
============================================================

INSTRUMENT:

TripleOscillator.

OSC 1:

Saw, 45 %.

OSC 2:

Triangle, 25 %.

OSC 3:

Square, 10 %.

ENVELOPE:

Attack: 10 ms.
Decay: 180 ms.
Sustain: 65 %.
Release: 120 ms.

FILTER:

Lowpass: 2500–5000 Hz.

WAVESHAPER:

Arctangent oder Tanh.

Kurvenstärke:

2–5.

Input Gain:

1,5–2,5.

Wet:

30–65 %.

POST-EQ:

Highpass: 150–250 Hz.

OPTIONAL:

Delay.
Reverb.
Filterautomation.

WIRKUNG:

Dominant.
Modern.
Aggressiv.
Futuristisch.

Geeignet für:

Cyberpunk.
Melodic Techno.
Industrial.
Goa.
Hybrid Metal.

============================================================
31 – BASISREZEPT: DISTORTED CHORD LAYER
============================================================

Vorhandenes Chord-Layer-Rezept verwenden.

ARCHITEKTUR:

Clean Chords.
Distorted Chords.

MIDI-BEISPIEL:

D-Moll:

D4 – F4 – A4.

MIDI:

62 – 65 – 69.

WAVESHAPER:

Tanh oder Soft Sign.

Kurvenstärke:

1,5–3.

Input Gain:

1,2–1,8.

Wet:

10–40 %.

WICHTIG:

Werden mehrere unterschiedliche Noten
gemeinsam verzerrt, können zusätzliche
Intermodulationsprodukte entstehen.

Diese können die Harmonie
deutlich rauer erscheinen lassen.

VARIANTE A:

Vollständigen Akkord gemeinsam verzerren.

Wirkung:

Dichter und aggressiver.

VARIANTE B:

Jede Akkordstimme auf eine
separate Instrumentenspur verteilen.

Jede Stimme unabhängig verzerren.

Anschließend zusammenmischen.

Wirkung:

Häufig klarere harmonische Trennung.

VARIANTE C:

Nur ausgewählte Akkordstimmen verzerren.

Geeignet für emotionale und
komplexe harmonische Musik.

============================================================
32 – BASISREZEPT: VOCAL DISTORTION
============================================================

SIGNALQUELLE:

Bereits erzeugter Gesang.

Vorhandene Gesangspipeline verwenden.

EFFEKTKETTE:

Highpass
-> gegebenenfalls De-Esser
-> Distortion
-> Post-EQ
-> optional Raum

WARM VOCAL:

Tanh.

Kurvenstärke: 0,5–1,2.

Wet: 5–15 %.

AGGRESSIVE VOCAL:

Tanh oder Arctangent.

Kurvenstärke: 2–4.

Wet: 15–40 %.

ROBOTIC VOCAL:

Distortion + Bitcrush.

Wet abhängig von Textverständlichkeit.

PARALLEL SCREAM:

Unverzerrten Hauptgesang erhalten.

Separaten verzerrten Effektpfad erzeugen.

POST-EQ:

Unangenehme S-Laute
und aggressive Resonanzen reduzieren.

WICHTIG:

Bei textorientierten Liedern
muss die Sprache verständlich bleiben.

Distortion kann eine Stimme
aggressiver erscheinen lassen.

Sie ersetzt keine tatsächlich
passende Gesangsperformance.

Voice Conversion und Distortion
sind unterschiedliche Verfahren.

============================================================
33 – BASISREZEPT: INDUSTRIAL DISTORTION
============================================================

ARCHITEKTUR:

Metallic Core.
Distortion Core.
Noise Character.
Digital Damage.

SIGNALQUELLE:

Square.
Saw.
FM-/PM-Synthese.
Metallische Resonanzen.

EFFEKTKETTE:

Bandpass oder Highpass
-> Waveshaper
-> Bitcrush, optional
-> Post-EQ

WAVESHAPER:

Hybrid aus Tanh und Hard Clip.

Kurvenstärke:

3–8.

Input Gain:

2–4.

Wet:

60–100 %.

POST-EQ:

Problematische Resonanzspitzen entfernen.

FREQUENZORIENTIERUNG:

Ungefähr 300–6000 Hz
als wichtiger Materialbereich.

WIRKUNG:

Maschinell.
Mechanisch.
Brutal.
Schmutzig.
Dominant.

============================================================
34 – BASISREZEPT: WAVEFOLD DISTORTION
============================================================

SIGNALQUELLE:

Sine oder Triangle.

WAVESHAPER:

Triangle-Fold-artige Kennlinie.

Kurvenparameter:

k = 1,5–4,0.

Input Gain:

1,0–2,0.

Clip Input:

Aktiviert, wenn der Signalbereich
auf die Kennlinie begrenzt werden soll.

Wet:

20–70 %.

FILTER:

Lowpass: 2500–7000 Hz.

OPTIONAL:

Langsame Filterbewegung.

Unterschiedliche Fold-Kurven.

Paralleles Clean Signal.

WIRKUNG:

Alien.
Metallisch.
Elektrisch.
Futuristisch.
Experimentell.

Besonders geeignet für neue
Klangmaterialien innerhalb APORIA.

============================================================
35 – BASISREZEPT: DIGITAL DAMAGE
============================================================

Vorhandenes Bitcrush-Rezept nutzen.

EFFEKTKETTE A:

Waveshaper
-> Bitcrush
-> Equalizer

WIRKUNG:

Bereits verzerrtes Signal
wird digital fragmentiert.

EFFEKTKETTE B:

Bitcrush
-> Waveshaper
-> Equalizer

WIRKUNG:

Digitale Artefakte werden
anschließend harmonisch verstärkt.

EFFEKTKETTE C:

Clean Signal
+ parallele Digital Damage Spur.

ZIELWERTE:

Reduzierte Abtastrate:

6000–18000 Hz.

Quantisierungsstufen:

16–128.

Bitcrush Wet:

10–60 %.

Distortion Wet:

20–70 %.

Die Reihenfolge der Effekte verändert
das klangliche Ergebnis erheblich.

Effektketten-Reihenfolge als
eigenständigen Mutationsparameter behandeln.

============================================================
36 – BASISREZEPT: DISTORTED ATMOSPHERE
============================================================

Vorhandenes Atmosphere-Rezept verwenden.

ARCHITEKTUR:

Harmonic Foundation.
Dissonant Layer.
Distortion Texture.
Space.

WAVESHAPER:

Soft Sign oder Hybrid Curve.

Kurvenstärke:

1,5–4.

Wet:

5–35 %.

MODULATION:

Langsame Veränderung des Input Gain.

Zyklusdauer:

4–20 Sekunden.

FILTER:

Lowpass langsam verändern.

REVERB:

3–8 Sekunden als akustisches Ziel.

BEARBEITUNGSREIHENFOLGE:

Distortion vor dem Hall:

Verzerrter Klang breitet sich im Raum aus.

Distortion nach dem Hall:

Auch die räumlichen Ausklangphasen
werden verzerrt.

Diese zweite Architektur kann
schnell dicht und unkontrolliert wirken.

WIRKUNG:

Dunkle Welten.
Lebendige Maschinen.
Kosmische Instabilität.
Unbekannte Materialien.

============================================================
37 – PARALLELE DISTORTION
============================================================

ZIEL:

Charakter hinzufügen,
ohne das Originalsignal vollständig zu verlieren.

SIGNAL A:

Unverzerrter Originalklang.

SIGNAL B:

Verzerrter Klang.

Beide Signale werden kombiniert.

METHODE A:

Wet/Dry-Regler am Waveshaper.

Geeignet für einfache parallele Mischung.

METHODE B:

Separater FX-Mixer-Kanal.

Geeignet für komplexe parallele Verarbeitung.

BEISPIEL:

Originalsignal:

100 % Referenz.

Distortion-Pfad:

100 % Wet am Effekt.

Rückführungspegel:

Zunächst -15 dB gegenüber dem Original.

Danach musikalisch kalibrieren.

VORTEILE DES SEPARATEN KANALS:

Eigener Equalizer.
Eigene Filter.
Eigene Automationen.
Eigener Raum.
Unabhängige Ausgangslautstärke.

WICHTIG:

Bei einem separaten Parallelbus
das unverzerrte Signal nicht erneut
über dessen Wet/Dry-Regler verdoppeln.

============================================================
38 – MULTIBAND DISTORTION
============================================================

ZIEL:

Unterschiedliche Frequenzbereiche
unterschiedlich verzerren.

BEISPIELARCHITEKTUR:

BAND 01 – SUB:

20–100 Hz.

Bearbeitung:

Sauber oder sehr geringe Sättigung.

BAND 02 – LOW MID:

100–500 Hz.

Bearbeitung:

Warme harmonische Verdichtung.

BAND 03 – MID:

500–3000 Hz.

Bearbeitung:

Hauptverzerrung.

BAND 04 – HIGH:

3000–10000 Hz.

Bearbeitung:

Dezente digitale oder metallische Textur.

Die Frequenzgrenzen sind Ausgangswerte.

Sie müssen zur Signalquelle passen.

LMMS-UMSETZUNG:

Signal auf geeignete FX-Kanäle verteilen.

Frequenzbereiche durch passende
Filter oder Crossover-Effekte trennen.

Jeden Bereich unabhängig bearbeiten.

Anschließend wieder zusammenführen.

VALIDIERUNG:

Vor der Verzerrung zunächst
die getrennten Frequenzbänder
ohne Effekte summieren.

Mit dem Originalsignal vergleichen.

Auf Frequenzlücken, Pegeladdition,
Phasenprobleme und Verzögerungen prüfen.

Nicht jede einfache Kombination aus
Highpass und Lowpass bildet
eine perfekte Frequenzweiche.

Falls kein geeignetes Crossover verfügbar:

Einfachere frequenzselektive
Parallelarchitektur verwenden.

============================================================
39 – PRE-DISTORTION UND POST-DISTORTION EQ
============================================================

PRE-EQ:

Verändert das Signal,
bevor es verzerrt wird.

POST-EQ:

Verändert die bereits erzeugte
Oberton- und Frequenzstruktur.

BEISPIEL:

Bassanteil vor Distortion reduzieren.

ERGEBNIS:

Weniger tieffrequente Anregung
der nichtlinearen Kennlinie.

BEISPIEL:

Bassanteil nach Distortion reduzieren.

ERGEBNIS:

Tiefe Ausgangsfrequenzen werden entfernt,
aber bereits erzeugte Intermodulation
kann weiterhin vorhanden sein.

Der Agent soll verstehen:

Pre-EQ und Post-EQ
sind nicht austauschbar.

PRE-EQ ANWENDUNGEN:

Subbass schützen.
Bestimmte Mitten stärker verzerren.
Übermäßige S-Laute vermeiden.
Klangfarbe gezielt anregen.

POST-EQ ANWENDUNGEN:

Unangenehme Obertöne entfernen.
Rauschen kontrollieren.
Schärfe reduzieren.
Materialcharakter formen.

============================================================
40 – KONKRETE MIDI-BASISKOMPOSITION
============================================================

TEMPO:

120 BPM.

PPQ:

480.

TONART:

D-Moll.

FORMAT:

Start | MIDI-Note | Dauer | Velocity

TRACK – DISTORTION_TEST_SOURCE

0    | 50 D3 | 840 | 75
960  | 50 D3 | 840 | 100
1920 | 53 F3 | 360 | 90
2400 | 55 G3 | 360 | 90
2880 | 57 A3 | 840 | 110

BASSVARIANTE:

0    | 38 D2 | 840 | 90
960  | 38 D2 | 840 | 105
1920 | 41 F2 | 360 | 95
2400 | 43 G2 | 360 | 100
2880 | 33 A1 | 840 | 110

CHORDVARIANTE:

0:

MIDI 62, 65, 69.

Dauer:

1680 Ticks.

Velocity:

85.

1920:

MIDI 58, 62, 65.

Dauer:

1680 Ticks.

Velocity:

90.

Diese Pattern dienen als Referenz.

Jede Distortion-Variante erhält zunächst
dieselbe MIDI-Komposition.

Dadurch können Veränderungen
der Klangqualität objektiver
verglichen werden.

============================================================
41 – MIDI-GENERIERUNG MIT PYTHON
============================================================

Vorhandenen NEXUS-MIDI-Generator wiederverwenden.

Referenz bei Verwendung von Mido:

from mido import (
    MidiFile,
    MidiTrack,
    Message,
    MetaMessage,
    bpm2tempo
)

PPQ = 480
BPM = 120
END_TICK = 3840

mid = MidiFile(
    type=1,
    ticks_per_beat=PPQ
)

tempo_track = MidiTrack()

mid.tracks.append(tempo_track)

tempo_track.append(
    MetaMessage(
        "set_tempo",
        tempo=bpm2tempo(BPM),
        time=0
    )
)

tempo_track.append(
    MetaMessage(
        "time_signature",
        numerator=4,
        denominator=4,
        time=0
    )
)

track = MidiTrack()

mid.tracks.append(track)

track.append(
    MetaMessage(
        "track_name",
        name="DISTORTION_TEST_SOURCE",
        time=0
    )
)

notes = [
    (0, 50, 840, 75),
    (960, 50, 840, 100),
    (1920, 53, 360, 90),
    (2400, 55, 360, 90),
    (2880, 57, 840, 110)
]

events = []

for start, note, duration, velocity in notes:

    assert start >= 0
    assert duration > 0
    assert 0 <= note <= 127
    assert 1 <= velocity <= 127
    assert start + duration <= END_TICK

    events.append(
        (start, 1, "note_on", note, velocity)
    )

    events.append(
        (start + duration, 0, "note_off", note, 0)
    )

events.sort(key=lambda e: (e[0], e[1]))

last_tick = 0

for tick, priority, kind, note, vel in events:

    track.append(
        Message(
            kind,
            channel=0,
            note=note,
            velocity=vel,
            time=tick - last_tick
        )
    )

    last_tick = tick

track.append(
    MetaMessage(
        "end_of_track",
        time=END_TICK - last_tick
    )
)

mid.save("Distortion_Test_Source.mid")

Diese MIDI-Datei enthält
die musikalischen Referenznoten.

Der vorhandene LMMS-Adapter ergänzt:

Instrument.
Waveshaper-Kurve.
Input Gain.
Output Gain.
Wet/Dry.
Filter.
Routing.
Automation.

============================================================
42 – MIDI-VELOCITY UND DISTORTION
============================================================

Bei einer pegelabhängigen
nichtlinearen Übertragungskurve
beeinflusst die Stärke des Eingangssignals
den entstehenden Verzerrungsgrad.

BEISPIEL:

Velocity 45:

Weicher Anschlag.

Geringe Anregung der Kennlinie.

Velocity 80:

Mittlere Verzerrung.

Velocity 115:

Stärkere Verzerrung.

VORAUSSETZUNG:

Das verwendete Instrument muss
Velocity tatsächlich in eine geeignete
Signalpegeländerung umsetzen.

Der Zusammenhang ist nicht bei
jedem Instrument identisch.

Der Agent soll diese Eigenschaft
für musikalische Artikulation nutzen.

BEISPIEL HIP-HOP:

Normale Bassnoten:

Velocity 80–90.

Betonte Bassnoten:

Velocity 105–115.

Dadurch können einzelne Noten
stärker verzerrt erscheinen.

Nicht jede Note mit maximaler
Velocity erzeugen.

============================================================
43 – NATIVE LMMS-AUTOMATION
============================================================

AUTOMATION 01 – DISTORTION GROWTH

Ziel:

Waveshaper Input Gain.

Takt 1: 1,0
Takt 2: 1,2
Takt 3: 1,6
Takt 4: 2,0
Takt 5: 2,8

Output Gain gegenkalibrieren.

------------------------------------------------------------

AUTOMATION 02 – WET REVEAL

Wet:

Takt 1:  0 %
Takt 2: 10 %
Takt 3: 25 %
Takt 4: 50 %
Takt 5: 75 %

Nur bei bestätigter Automatisierbarkeit
des jeweiligen Effektparameters.

------------------------------------------------------------

AUTOMATION 03 – DIGITAL CORRUPTION

Distortion steigt an.

Bitcrush-Auflösung sinkt.

Filterbewegung wird unregelmäßiger.

------------------------------------------------------------

AUTOMATION 04 – DIGITAL RECOVERY

Verzerrung reduziert sich.

Bitcrush wird entfernt.

Klang wird zunehmend klarer.

------------------------------------------------------------

AUTOMATION 05 – TRANSIENT DRIVE

Verzerrung ist am Anschlag stärker.

Anschließend nimmt sie ab.

Bei wiederholten MIDI-Noten:

Unterstützte notenbezogene Modulation
oder Ereignisautomation verwenden.

Globale Automationsspuren werden nicht
automatisch durch jede Note neu gestartet.

------------------------------------------------------------

AUTOMATION 06 – AGGRESSION RELEASE

Drive steigt bis zum Drop.

Am Drop wird ein Teil der
Verzerrung wieder reduziert.

Saubere Bassenergie tritt hervor.

------------------------------------------------------------

AUTOMATION 07 – BREATHING DISTORTION

Langsame periodische Veränderung.

Zyklusdauer:

2–12 Sekunden.

Wirkung:

Lebendige organische Maschine.

------------------------------------------------------------

AUTOMATION 08 – RHYTHMIC DISTORTION

Verzerrung wird rhythmisch
zwischen zwei Zuständen verändert.

Beispiel:

Sauber.
Verzerrt.
Sauber.
Stark verzerrt.

Kurze Übergänge glätten.

------------------------------------------------------------

AUTOMATION 09 – FILTER DRIVE

Pre-Filter wird zunehmend geöffnet.

Dadurch erreichen zusätzliche Frequenzen
den Distortion-Prozessor.

------------------------------------------------------------

AUTOMATION 10 – CURVE CROSSFADE

Zwei Distortion-Kurven
auf separaten Signalpfaden.

Pfad A:

Warm Saturation.

Pfad B:

Aggressive Clipping.

Zwischen beiden Pfaden überblenden.

Pegelsumme und Phasenverhalten kontrollieren.

------------------------------------------------------------

AUTOMATION 11 – VOCAL INTENSITY

Hauptgesang bleibt sauber.

Ein verzerrter Parallelpfad
wird auf wichtigen Textstellen zugemischt.

------------------------------------------------------------

AUTOMATION 12 – DISTORTION DISSOLVE

Im Outro:

Drive reduzieren.

Filter schließen.

Verzerrte Layer ausblenden.

Sauberen Klang als Erinnerung erhalten.

============================================================
44 – MIDI CC UND NATIVE AUTOMATION
============================================================

MÖGLICHE MIDI CC:

CC1:
Modulation.

CC7:
Channel Volume.

CC11:
Expression.

CC71:
Resonanz oder Timbre.

CC74:
Brightness beziehungsweise Cutoff.

Für direkte Distortion-Steuerung:

Nur tatsächlich eingerichtete
und validierte MIDI-Controller-Zuordnungen
verwenden.

Es existiert keine allgemeine Garantie,
dass ein bestimmter MIDI-CC-Wert
den Input-Gain-Regler des Waveshapers steuert.

BEVORZUGTE ARCHITEKTUR:

MIDI:

Musikalische Noten und Artikulation.

Native LMMS-Automation:

Input Gain.
Output Gain.
Wet/Dry.
Filter.
Effektpfade.

MANUELLE REFERENZ:

Automation Track erstellen.

Automationspattern erzeugen.

Unterstützten Regler per CTRL-Ziehen
mit dem Pattern verbinden.

Automationspunkte definieren.

Ersten Wert ausdrücklich setzen.

Wiederholte Ereignisse mit
korrekten Startwerten versehen.

============================================================
45 – DISTORTION-RHYTHMUSBIBLIOTHEK
============================================================

16-STEP-RASTER:

01 02 03 04 | 05 06 07 08 |
09 10 11 12 | 13 14 15 16

LEGENDE:

C = Clean.
S = Saturation.
D = Distortion.
A = Aggressive Distortion.
- = Vorherigen Zustand halten.

PATTERN 01 – STREET ACCENT

A - C - | S - C - |
D - C - | S - A -

PATTERN 02 – INDUSTRIAL

D D C C | A - D - |
D D C C | A - D -

PATTERN 03 – DIGITAL

C D S A | C - D - |
S C A - | D C S A

PATTERN 04 – GOA

C S D S | C S D A |
C S D S | C S D A

PATTERN 05 – TECHNO

A - C - | D - C - |
A - C - | D - C -

PATTERN 06 – METAL

A - A A | D - A - |
A - A A | D - A -

PATTERN 07 – LUXURY

S - - - | C - - - |
S - - - | C - - -

PATTERN 08 – CORRUPTION

C - S - | S D - D |
D A D A | A A A A

PATTERN 09 – RECOVERY

A A D D | D S S - |
S - C - | C - - -

PATTERN 10 – HEARTBEAT

A D C - | C - - - |
A D C - | C - - -

Die Zustände müssen auf
kalibrierte Effektparameter
übersetzt werden.

Nicht automatisch sämtliche
Effekte hart ein- und ausschalten.

============================================================
46 – AUTOMATISCHER DISTORTION-GENERATOR
============================================================

EINGABEN:

signal_type
genre
song_section
desired_emotion
target_distortion
target_warmth
target_aggression
bass_protection
transient_protection
spectral_density
existing_effect_chain
random_seed

AUSGABEN:

distortion_type
transfer_curve
native_waveshape
input_gain
output_gain
wet_ratio
pre_filter
post_filter
routing
automation
quality_report

ERZEUGUNGSLOGIK:

PHASE 1 – QUELLANALYSE

Signalquelle bestimmen.

Spektrum analysieren.

Pegel erfassen.

Transienten erkennen.

PHASE 2 – KLANGZIEL

Gewünschte musikalische Wirkung bestimmen.

PHASE 3 – STRATEGIE

Saturation.
Overdrive.
Clipping.
Fuzz.
Wavefolding.
Parallel Distortion.
Digital Damage.
Multiband.

PHASE 4 – KURVENGENERIERUNG

Geeignete Kennlinie mathematisch erzeugen.

PHASE 5 – SIGNALARCHITEKTUR

Pre-EQ.
Distortion.
Post-EQ.
Parallelpfade.

PHASE 6 – KALIBRIERUNG

Input Gain einstellen.

Output Gain kompensieren.

Wet-Anteil bestimmen.

PHASE 7 – MUSIKALISCHE STEUERUNG

MIDI-Artikulation und Automation erstellen.

PHASE 8 – RENDERING

Vergleichbare Varianten erzeugen.

PHASE 9 – VALIDIERUNG

Technische und musikalische Eigenschaften
mit dem Ausgangsziel vergleichen.

============================================================
47 – HARMONISCHE ANALYSE
============================================================

Bei einer einfachen Sinuswelle
kann der Agent die zusätzlich
erzeugten Obertöne analysieren.

TESTFREQUENZEN:

55 Hz.
110 Hz.
220 Hz.
440 Hz.
880 Hz.
1760 Hz.

BEISPIEL:

Grundfrequenz:

220 Hz.

Mögliche harmonische Frequenzen:

440 Hz.
660 Hz.
880 Hz.
1100 Hz.
1320 Hz.

Eine ideal symmetrische, statische
Verzerrung erzeugt bei einem
symmetrischen Sinussignal
vor allem ungeradzahlige Harmonische.

Asymmetrische Verzerrung kann
zusätzlich geradzahlige Harmonische erzeugen.

Der Agent darf deshalb nicht behaupten,
jede beliebige Waveshaper-Kurve
würde automatisch echten Röhren-
oder Bandsättigungscharakter erzeugen.

MESSGRÖSSE – THD:

Total Harmonic Distortion.

Vereinfachte Formel:

THD =
sqrt(A2² + A3² + ... + An²) / A1

A1:

Amplitude der Grundfrequenz.

A2 bis An:

Amplituden der ausgewählten Harmonischen.

THD ist für geeignete Sinus-Testsignale
eine sinnvolle Vergleichsgröße.

Bei komplexen Songs ist THD allein
keine zuverlässige Qualitätsbewertung.

============================================================
48 – INTERMODULATION
============================================================

Bei mehreren gleichzeitig
verarbeiteten Frequenzen können
zusätzliche Kombinationstöne entstehen.

BEISPIEL:

Signal A:

220 Hz.

Signal B:

330 Hz.

Nichtlineare Verarbeitung
kann unter anderem neue Anteile bei
Kombinationen dieser Frequenzen erzeugen.

Das Ergebnis hängt von der
konkreten Nichtlinearität ab.

INTERMODULATION KANN:

Akkorde rauer machen.

Bass und Gesang gegenseitig beeinflussen.

Komplexe metallische Klangfarben erzeugen.

Harmonische Klarheit reduzieren.

Der Agent soll gezielt testen:

Einzelnoten verzerren.

Akkorde gemeinsam verzerren.

Akkordstimmen separat verzerren.

Anschließend musikalische Eignung vergleichen.

============================================================
49 – ALIASING UND OVERSAMPLING
============================================================

Nichtlineare Signalverarbeitung
kann Frequenzen oberhalb der
Nyquist-Grenze erzeugen.

Bei 48000 Hz Sample Rate:

Nyquist-Frequenz = 24000 Hz.

Nicht ausreichend gefilterte Frequenzen
oberhalb dieser Grenze können
in den hörbaren Bereich zurückgespiegelt werden.

MÖGLICHE FOLGEN:

Unmusikalische metallische Artefakte.

Unangenehme hohe Frequenzen.

Künstliche Rauheit.

Klangverlust.

GEGENMASSNAHMEN:

Geeigneten Pre-Lowpass verwenden.

Unnötig extreme Kennlinien vermeiden.

Oversampling-fähige Plugins bevorzugen,
wenn hohe Verzerrungsqualität benötigt wird.

Optional mit höherer Sample Rate rendern.

Anschließend hochwertig resamplen.

BEISPIEL:

LMMS-Render bei 96000 Hz,
sofern vollständig unterstützt.

Danach hochwertige Umwandlung
auf 48000 Hz.

FFMPEG-REFERENZ:

ffmpeg -i Distortion_96k.wav -af aresample=48000:resampler=soxr -c:a pcm_f32le Distortion_48k.wav

SoXR-Unterstützung muss
in der vorhandenen FFmpeg-Version
tatsächlich verfügbar sein.

WICHTIG:

Ein höherer Render-Sample-Rate-Wert
ist kein garantierter Ersatz
für korrekt implementiertes Plugin-Oversampling.

Ein Post-Lowpass kann bereits
in den hörbaren Bereich zurückgespiegelte
Aliasing-Anteile nicht zuverlässig entfernen.

============================================================
50 – VARIATIONSBIBLIOTHEK
============================================================

01 – CLEAN SATURATION

Sehr geringe harmonische Anreicherung.

02 – WARM SATURATION

Weiche Tanh-Kennlinie.

03 – LUXURY SATURATION

Dezente Verdichtung warmer Instrumente.

04 – ANALOG OVERDRIVE

Weiche bis mittlere nichtlineare Verarbeitung.

05 – SOFT CLIP

Kontrollierte Spitzenbegrenzung.

06 – HARD CLIP

Abrupte Amplitudenbegrenzung.

07 – FUZZ

Extreme harmonische Verdichtung.

08 – VINTAGE DISTORTION

Gedämpfte Höhen.
Warme Mitten.

09 – TUBE-INSPIRED DISTORTION

Weicher Overdrive-Charakter.

Keine vollständige Röhrenschaltungssimulation.

10 – TAPE-INSPIRED SATURATION

Warme Verdichtung.

Optionale leichte Tonhöhenbewegung.

Keine vollständige Bandsimulation.

11 – TRANSISTOR-INSPIRED DISTORTION

Direkte und härtere Kennlinie.

12 – PARALLEL DISTORTION

Clean Signal plus Effektpfad.

13 – MID DISTORTION

Verzerrte mittlere Frequenzen.

14 – HIGH DISTORTION

Gezielte obere Obertonstruktur.

15 – SUB PROTECTED DISTORTION

Sauberer Subbass.
Verzerrte obere Bassanteile.

16 – DISTORTED 808

Dominanter Hip-Hop-Bass.

17 – DISTORTED REESE

Breite bewegte Bassstruktur.

18 – DISTORTED KICK

Aggressive Kick-Energie.

19 – HARDSTYLE DISTORTION

Verzerrter Kick-Klangkörper.

20 – INDUSTRIAL KICK

Maschineller Anschlag.

21 – DISTORTED SNARE

Aggressive Percussion.

22 – DISTORTED CRASH

Verzerrte Metallresonanzen.

23 – METAL GUITAR DISTORTION

Gitarrenartige Power Chords.

24 – DOOM DISTORTION

Tiefe dunkle massive Verzerrung.

25 – DJENT DISTORTION

Präzise kurze rhythmische Klangimpulse.

26 – FUNK OVERDRIVE

Dynamischer und rhythmischer Charakter.

27 – STREET DISTORTION

Schmutziger dominanter Bass.

28 – TRAP DISTORTION

Verzerrte 808 und kurze Synth-Akzente.

29 – DRILL DISTORTION

Kontrollierte aggressive Bassbewegung.

30 – G-FUNK SATURATION

Warme analoge Lead- und Bassklänge.

31 – LO-FI DISTORTION

Gedämpfte Höhen.
Digitale Körnung.

32 – CYBERPUNK DISTORTION

Metallische FM- und digitale Obertöne.

33 – INDUSTRIAL DISTORTION

Mechanische aggressive Materialstruktur.

34 – DIGITAL DISTORTION

Bitcrush und Waveshaper.

35 – GLITCH DISTORTION

Fragmentierte rhythmische Verzerrung.

36 – SYSTEM FAILURE

Zunehmender digitaler Zusammenbruch.

37 – DIGITAL RECOVERY

Verzerrung wird zunehmend entfernt.

38 – WAVEFOLD DISTORTION

Zurückgefaltete Kennlinie.

39 – FM DISTORTION

Komplexe FM-Signalquelle mit Waveshaping.

40 – METALLIC DISTORTION

Unharmonische Materialresonanzen.

41 – CRYSTAL DISTORTION

Hohe klare Resonanzen mit kontrollierter Rauheit.

42 – MINERAL DISTORTION

Dunkle lebendige Schwingungsstrukturen.

43 – CHITIN DISTORTION

Trockene organisch-metallische Härte.

44 – VOLCANIC DISTORTION

Raues warmes Grollen.

45 – FROZEN DISTORTION

Kalte scharf definierte Obertöne.

46 – UNDERWATER DISTORTION

Gedämpfte Höhen und instabile Druckwirkung.

47 – BIO-ELECTRIC DISTORTION

Organischer Klang mit elektrischen Obertönen.

48 – ALIEN DISTORTION

Experimentelle Kennlinien.

49 – PLASMA DISTORTION

Bewegte aggressive Frequenzstrukturen.

50 – COSMIC DISTORTION

Langsame räumliche Transformation.

51 – HORROR DISTORTION

Instabile Klangstrukturen und Dissonanz.

52 – APOCALYPTIC DISTORTION

Monumentale verzerrte Klangkörper.

53 – VOCAL WARMTH

Dezente Gesangssättigung.

54 – VOCAL AGGRESSION

Verzerrter paralleler Gesang.

55 – ROBOTIC VOCAL

Digitale Stimmeffekte.

56 – DISTORTED CHOIR

Monumentale beschädigte Chorstruktur.

57 – DISTORTED BRAAM

Aggressive orchestrale Hornstruktur.

58 – DISTORTED BOOM

Kontrollierte tiefe Materialverzerrung.

59 – EVOLUTIONARY DISTORTION

Klangcharakter entwickelt sich
über mehrere Songabschnitte.

60 – CLEAN ASCENSION

Stark verzerrter Klang wird
schrittweise klar und harmonisch.

============================================================
51 – GENREABHÄNGIGE REGELN
============================================================

HIP-HOP:

Bass-Obertöne gezielt verstärken.

Rap verständlich halten.

Subbass separat kontrollieren.

TRAP:

Distorted 808.

Kurze aggressive Akzente.

Keine unnötige Überladung der Tiefmitten.

DRILL:

Verzerrte Bassbewegung.

Glides kontrollieren.

METAL:

Gitarrenartige Signalquellen.

Realistische Artikulation.

Cabinet-Charakter und Mittenstruktur.

INDUSTRIAL:

Metallische Resonanzen.

Mechanische Rhythmen.

Bewusste klangliche Rauheit.

CYBERPUNK:

FM-Synthese.

Digitale Beschädigung.

Kontrast zwischen sauberer
und aggressiver Klangstruktur.

GOA:

Resonante Synthese.

Rhythmische Veränderung der Verzerrung.

PSYTRANCE:

Sauberen Kick-Bass-Bereich erhalten.

Distortion gezielt auf Leads
und psychedelische Layer anwenden.

HARD TECHNO:

Aggressive Percussion.

Verzerrte Kicks.

Kontrollierter Frequenzbereich.

MELODIC TECHNO:

Warme Saturation.

Emotionale Leads.

Langsame Effektentwicklung.

JAZZ:

Dezente harmonische Verdichtung.

Dynamik und Instrumentenidentität erhalten.

COUNTRY:

Gitarrenartige Overdrive-Strukturen.

Gesang natürlich halten.

AMBIENT:

Subtile spektrale Transformation.

Lange dynamische Veränderungen.

ORCHESTRAL:

Distortion hauptsächlich
als bewusstes dramatisches Element.

Nicht automatisch das gesamte
Orchester verzerren.

============================================================
52 – INTELLIGENTE VARIATIONSSTEUERUNG
============================================================

SEMANTISCHE STEUERPARAMETER:

Wertebereich jeweils 0–100.

distortion_intensity
drive
warmth
aggression
softness
hardness
fuzz_character
harmonic_density
odd_harmonic_character
even_harmonic_character
clipping_strength
folding_depth
digital_character
metallic_character
organic_character
analog_character
noise_character
brightness
darkness
grit
bass_protection
transient_protection
frequency_selectivity
parallel_amount
dynamic_response
curve_complexity
curve_mutation
filter_movement
rhythmic_modulation
spatial_depth
evolution_over_time
unpredictability
variation_strength

Diese Werte sind semantische Regler.

Keine unmittelbaren LMMS-Parameter.

EVEN HARMONIC CHARACTER:

Nur umsetzen, wenn die gewählte
Verarbeitung tatsächlich geeignete
geradzahlige Harmonische erzeugen kann.

Keine Funktion vortäuschen,
die der verfügbare Waveshaper
nicht unterstützt.

============================================================
53 – PARAMETERABBILDUNG
============================================================

NORMALISIERUNG:

x = Steuerwert / 100

DRIVE:

drive_gain = 1 + 4 × x

Ergebnis:

1–5.

Dies entspricht einem möglichen
linearen Gain-Bereich von LMMS 1.2.2.

Bei zu starkem Eingangssignal
automatische Begrenzung vorsehen.

DB-UMRECHNUNG:

gain_linear = 10^(gain_db / 20)

Beispiele:

+3 dB = ungefähr 1,41.
+6 dB = ungefähr 2,00.
+12 dB = ungefähr 3,98.

TANH-STÄRKE:

curve_strength = 0,3 × (8 / 0,3)^x

Ergebnis:

0,3–8.

WET:

wet_ratio = x

Bei 0:

Kein bearbeitetes Signal.

Bei 100:

Vollständiges Effektsignal.

CLIPPING THRESHOLD:

threshold = 1 - 0,9 × x

Ergebnis:

1,0–0,1.

BRIGHTNESS:

lowpass_hz =
1500 × (14000 / 1500)^x

Nur für geeignete Filter anwenden.

BASS PROTECTION:

Mit steigendem Wert
tieffrequente Signalanteile zunehmend
von starker Verzerrung ausnehmen.

TRANSIENT PROTECTION:

Unverzerrten Anschlag
bei Bedarf separat erhalten.

CURVE COMPLEXITY:

Mit steigendem Wert
mehr Kontrollpunkte und
komplexere Kennlinien zulassen.

Die Zielwirkung und der verfügbare
Signalprozessor besitzen Vorrang.

============================================================
54 – MUTATIONSENGINE
============================================================

MUTATIONSGRUPPE A – TRANSFER CURVE

- Tanh.
- Arctangent.
- Soft Sign.
- Hard Clip.
- Sine Shaping.
- Wavefolding-artige Kennlinie.
- Hybrid-Kurven.
- Eigene Kontrollpunkte.

MUTATIONSGRUPPE B – DRIVE

- Input Gain.
- Dynamische Anregung.
- Velocity-Abhängigkeit.
- Vorverstärkung.

MUTATIONSGRUPPE C – OUTPUT

- Output Gain.
- Pegelkompensation.
- Wet/Dry.
- Ausgangsdynamik.

MUTATIONSGRUPPE D – FILTER

- Pre-EQ.
- Post-EQ.
- Lowpass.
- Highpass.
- Bandpass.
- Resonanz.

MUTATIONSGRUPPE E – SIGNALQUELLE

- Sinus.
- Triangle.
- Saw.
- Square.
- FM-Synthese.
- Sample.
- Gesang.
- Orchester.

MUTATIONSGRUPPE F – FREQUENZARCHITEKTUR

- Fullband.
- Mid Distortion.
- High Distortion.
- Geschützter Sub.
- Multiband.
- Parallele Frequenzschichten.

MUTATIONSGRUPPE G – DIGITAL CHARACTER

- Bitcrush.
- Quantisierung.
- Fragmentierung.
- Rhythmische Gates.

MUTATIONSGRUPPE H – AUTOMATION

- Dynamische Verzerrung.
- Crescendo.
- Pulsierende Verzerrung.
- Digitale Transformation.
- Auflösung.

MUTATIONSGRUPPE I – EFFECT ORDER

- Distortion vor Filter.
- Distortion nach Filter.
- Distortion vor Bitcrush.
- Distortion nach Bitcrush.
- Distortion vor Hall.
- Distortion nach Hall.

MUTATIONSGRUPPE J – MATERIAL

- Metallisch.
- Mineralisch.
- Organisch.
- Kristallin.
- Elektrisch.
- Vulkanisch.
- Digital.

MUTATIONSGRUPPE K – MIDI

- Velocity.
- Rhythmus.
- Notenlänge.
- Akkorddichte.
- Artikulation.

============================================================
55 – MUTATIONSSTUFEN
============================================================

STUFE 01 – MICRO

Input Gain leicht verändern.

Wet-Anteil verändern.

Einzelne Kurvenparameter verändern.

STUFE 02 – LIGHT

Andere Filterwerte.

Andere Kurvenkrümmung.

Kleine Materialänderungen.

STUFE 03 – MEDIUM

Neue Verzerrungskurve.

Andere Effektketten-Reihenfolge.

Andere parallele Mischung.

STUFE 04 – STRONG

Neue Distortion-Architektur.

Andere Frequenzaufteilung.

Andere Synthesearchitektur.

STUFE 05 – EXPERIMENTAL

Neue mathematische Kennlinien.

Ungewöhnliche Frequenzkombinationen.

Mehrstufige Verzerrung.

Neue Materialcharaktere.

Jede Variante erhält einen Random Seed.

Änderungen nachvollziehbar speichern.

Nicht sämtliche Parameter gleichzeitig
unkontrolliert zufällig verändern.

============================================================
56 – INTELLIGENTE VARIANTENERZEUGUNG
============================================================

BEISPIELAUFTRAG:

Erzeuge fünf aggressive,
futuristische Bassvarianten.

VARIANTE A:

Tanh-Saturation.

Sauberer Subbass.

Warme dominante Obertöne.

VARIANTE B:

Hard Clipping.

Kurzer aggressiver Basskörper.

VARIANTE C:

Wavefolding-artige Distortion.

Metallische Obertonstruktur.

VARIANTE D:

FM-Bass.

Parallele industrielle Verzerrung.

VARIANTE E:

Digital Damage.

Distortion + Bitcrush
mit rhythmischer Effektentwicklung.

Alle Varianten verwenden zunächst
dieselbe MIDI-Bassline.

Die Unterschiede entstehen durch
eigenständige Klangarchitekturen.

DIVERSITÄTSPRÜFUNG:

Vergleichen:

- Übertragungskurve.
- Obertonverteilung.
- Spektrale Helligkeit.
- Klangrauheit.
- Bassstabilität.
- Transienten.
- Dynamik.
- Effektketten.
- Zeitliche Entwicklung.

Nur unterschiedliche Lautstärken
gelten nicht als eigenständige
kreative Distortion-Varianten.

============================================================
57 – APORIA-SPEZIESVARIATIONEN
============================================================

DIGITALIDEN:

Digital Recovery
+ FM Distortion
+ Cyberpunk Distortion.

Entwicklung:

Saubere elektronische Signale.

Zunehmende komplexe digitale Reibung.

Kontrollierte Wiederherstellung.

Symbolik:

Entwicklung technologischen Bewusstseins.

------------------------------------------------------------

CHITINNOIDEN:

Chitin Distortion
+ Industrial
+ Metal.

Material:

Trockene harte Anschläge.

Organisch-metallische Resonanzen.

Disziplinierte rhythmische Verzerrung.

------------------------------------------------------------

TECHNOIDEN:

Mineral Distortion
+ Organic Saturation.

Material:

Lebendige mineralische Klangkörper.

Langsame harmonische Verdichtung.

Keine ausschließlich maschinelle Identität.

------------------------------------------------------------

FLORANOIDEN:

Bio-Electric Distortion
+ Warm Saturation.

Material:

Wachsende organische Obertonstrukturen.

Subtile lebendige Modulation.

------------------------------------------------------------

PYROKARIDEN:

Volcanic Distortion
+ Fuzz
+ Industrial.

Material:

Brodelnde Rauheit.

Warme aggressive Obertöne.

Kontrollierte Entladung.

------------------------------------------------------------

KRYOTHAREN:

Frozen Distortion
+ Crystal Distortion.

Material:

Kalte klare Resonanzen.

Kontrollierte spektrale Reibung.

------------------------------------------------------------

GRAVANTEN:

Doom Distortion
+ Mineral Distortion
+ Distorted Braam.

Material:

Monumentale Klangmasse.

Langsame tiefe Obertöne.

Sauberes Bassfundament.

------------------------------------------------------------

OZEANIDEN:

Underwater Distortion
+ Sub Protected Distortion.

Material:

Tiefe Druckbewegungen.

Gedämpfte verzerrte Resonanzen.

------------------------------------------------------------

AEROTHANEN:

Cosmic Distortion
+ High Distortion.

Material:

Luftige obere Frequenzen.

Schwebende spektrale Transformation.

------------------------------------------------------------

CHRONOIDEN:

Evolutionary Distortion
+ Digital Damage
+ Recovery.

Material:

Wiederkehrende Klangzustände.

Veränderte Erinnerungen.

Verzerrung und Wiederherstellung.

Diese Profile sind musikalische
Branding-Vorschläge.

Keine verbindlichen Speziesdefinitionen.

============================================================
58 – KOMBINATIONEN MIT VORHANDENEN REZEPTEN
============================================================

DISTORTION + ACCENT:

Aggressive Betonung einzelner Ereignisse.

DISTORTION + AMBIENT LAYER:

Subtile zusätzliche Materialstruktur.

DISTORTION + ATMOSPHERE:

Organische oder technologische Klangwelten.

DISTORTION + ARPEGGIO:

Rhythmische aggressive Obertonbewegung.

DISTORTION + BASS DROP:

Monumentale verzerrte Bassentladung.

DISTORTION + BASSLINE:

Durchsetzungsfähige rhythmische Bässe.

DISTORTION + BITCRUSH:

Harmonische und digitale Beschädigung.

DISTORTION + BOOM:

Massive Materialenergie.

DISTORTION + BRAAM:

Aggressive orchestrale Monumentalität.

DISTORTION + BURST:

Elektrische oder mechanische Entladung.

DISTORTION + CALL AND RESPONSE:

Saubere und verzerrte Klangcharaktere
antworten einander.

DISTORTION + CHORD LAYER:

Harmonische Verdichtung.

DISTORTION + CLIMAX:

Zunehmende musikalische Intensität.

DISTORTION + COUNTERMELODY:

Kontrast zwischen melodischen Charakteren.

DISTORTION + CRASH:

Aggressive metallische Ausbreitung.

DISTORTION + DISSONANT LAYER:

Akustische und harmonische Spannung.

DISTORTION + RISER:

Zunehmende klangliche Aggression
vor einem musikalischen Höhepunkt.

Vorhandene Rezeptlogik wiederverwenden.

============================================================
59 – SONGINTEGRATION
============================================================

INTRO:

Dezente Saturation.

Entfernte verzerrte Texturen.

VERSE:

Kontrollierte Verzerrung.

Gesang und Rhythmus schützen.

PRE-CHORUS:

Zunehmender Drive.

Langsame Entwicklung der Obertöne.

CHORUS:

Vollständige geeignete Klangarchitektur.

Breite dominante Instrumentierung.

BREAKDOWN:

Isolierte digitale Beschädigung.

Dunkle Verzerrung.

Bewusste dynamische Reduktion.

BUILD-UP:

Zunehmende Verzerrungsintensität.

Filteröffnung.

Rhythmische Modulation.

DROP:

Aggressive Freisetzung.

Sauberen Subbass erhalten.

BRIDGE:

Wechsel des Verzerrungscharakters.

Menschliche gegen maschinelle Klangfarbe.

FINAL CHORUS:

Weiterentwicklung vorhandener Klangidentität.

OUTRO:

Verzerrung langsam entfernen.

Alternativ:

Kontrollierter digitaler Signalzerfall.

Der Agent soll nicht den gesamten
Song dauerhaft maximal verzerren.

Kontrast erzeugt musikalische Wirkung.

============================================================
60 – MIXING UND PEGELKOMPENSATION
============================================================

Eine lautere Variante wirkt beim
direkten Vergleich häufig überzeugender.

Deshalb:

Distortion-Varianten vor ihrer
künstlerischen Bewertung
lautheitsangepasst vergleichen.

REFERENZ:

Dry Signal.

VERGLEICH:

Wet Signal.

MESSGRÖSSEN:

RMS.
LUFS, sofern sinnvoll messbar.
Sample Peak.
True Peak.
Crest Factor.

BEISPIEL:

Dry RMS:

-20 dBFS.

Wet RMS:

-14 dBFS.

Differenz:

6 dB.

Vorläufige Kompensation:

Wet-Ausgangspegel um 6 dB reduzieren.

FORMEL:

compensation_db =
dry_level_db - wet_level_db

compensation_gain =
10^(compensation_db / 20)

Anschließend Hörvergleich durchführen.

WICHTIG:

RMS-Gleichheit garantiert
keine identische wahrgenommene Lautheit.

Bei sehr kurzen Soundeffekten
sind zusätzliche geeignete
Messverfahren erforderlich.

HEADROOM:

Unbearbeiteter Arrangement-Mix:

Ungefähr -9 bis -6 dBFS Peak
als erster Zielbereich.

Gezieltes internes Clipping
darf Teil einer Distortion sein.

Unkontrolliertes Clipping
am finalen Ausgang ist davon zu unterscheiden.

============================================================
61 – AUTOMATISCHE KLANGANALYSE
============================================================

MESSGRÖSSE 01 – RMS

Mittlere Signalenergie.

MESSGRÖSSE 02 – CREST FACTOR

Verhältnis zwischen Spitzenwert
und mittlerer Signalenergie.

MESSGRÖSSE 03 – THD

Harmonische Verzerrung
bei geeigneten Testsignalen.

MESSGRÖSSE 04 – SPECTRAL CENTROID

Näherungswert für spektrale Helligkeit.

MESSGRÖSSE 05 – SPECTRAL FLUX

Spektrale Veränderung im Zeitverlauf.

MESSGRÖSSE 06 – HARMONIC BALANCE

Verteilung harmonischer Frequenzanteile.

MESSGRÖSSE 07 – LOW FREQUENCY ENERGY

Energie im Bassbereich.

MESSGRÖSSE 08 – HIGH FREQUENCY ENERGY

Energie in oberen Frequenzbereichen.

MESSGRÖSSE 09 – TRANSIENT CHANGE

Vergleich der Anschlagstruktur
vor und nach Verarbeitung.

MESSGRÖSSE 10 – DC OFFSET

Gleichspannungsanteil des Ausgangssignals.

MESSGRÖSSE 11 – INTERMODULATION

Zusätzliche Kombinationstöne
bei geeigneten Mehrton-Testsignalen.

MESSGRÖSSE 12 – ALIASING ESTIMATE

Verdächtige nicht harmonische
Frequenzanteile untersuchen.

Nicht jeder unharmonische Anteil
ist automatisch Aliasing.

MESSGRÖSSE 13 – MONO COMPATIBILITY

Verhalten bei Mono-Wiedergabe.

Der Agent bewertet die Messgrößen
relativ zur gewünschten Klangwirkung.

============================================================
62 – FEHLERDIAGNOSE
============================================================

PROBLEM 01:

Distortion klingt lediglich lauter.

KORREKTUR:

Pegel kompensieren.

Kennlinie analysieren.

Drive und Wet separat verändern.

------------------------------------------------------------

PROBLEM 02:

Bass verliert seinen Druck.

KORREKTUR:

Clean Sub erhalten.

Verzerrte obere Bassschicht separat erzeugen.

Pre-EQ kontrollieren.

------------------------------------------------------------

PROBLEM 03:

Klang ist unangenehm scharf.

KORREKTUR:

Kurvenstärke reduzieren.

Pre- und Post-Lowpass überprüfen.

Aliasing untersuchen.

------------------------------------------------------------

PROBLEM 04:

Klang ist zu dumpf.

KORREKTUR:

Filter öffnen.

Weniger starke Verdichtung.

Sauberen Transient Layer ergänzen.

------------------------------------------------------------

PROBLEM 05:

Alle Noten klingen gleich laut.

KORREKTUR:

Drive reduzieren.

Dynamische Reaktion erhalten.

Velocity-Zuordnung prüfen.

------------------------------------------------------------

PROBLEM 06:

Akkorde klingen matschig.

KORREKTUR:

Intermodulation prüfen.

Akkordstimmen separat verzerren.

Tiefmitten kontrollieren.

------------------------------------------------------------

PROBLEM 07:

Gesang ist unverständlich.

KORREKTUR:

Parallel Distortion verwenden.

Wet reduzieren.

Wichtige Sprachfrequenzen freihalten.

------------------------------------------------------------

PROBLEM 08:

Kick verliert seinen Anschlag.

KORREKTUR:

Transient separat erhalten.

Verzerrung auf den Body konzentrieren.

------------------------------------------------------------

PROBLEM 09:

Ausgangssignal übersteuert.

KORREKTUR:

Output Gain reduzieren.

Weitere Effekte und Summierung prüfen.

Masterpegel kontrollieren.

------------------------------------------------------------

PROBLEM 10:

Automation funktioniert nicht.

KORREKTUR:

Native Zielparameter prüfen.

Automationsreferenz prüfen.

MIDI-CC-Unterstützung prüfen.

------------------------------------------------------------

PROBLEM 11:

Verzerrung klingt trotz
verschiedener Kurven identisch.

KORREKTUR:

Anregungsbereich des Eingangssignals prüfen.

Möglicherweise nutzt das Signal
nur einen kleinen Teil der Kennlinie.

Testsignal und Input Gain anpassen.

------------------------------------------------------------

PROBLEM 12:

Ungewollte Klicks entstehen.

KORREKTUR:

Abrupte Parameteränderungen vermeiden.

Kurze Übergänge verwenden.

Effektpfade kontrolliert überblenden.

------------------------------------------------------------

PROBLEM 13:

Parallelverarbeitung klingt dünn.

KORREKTUR:

Phasenbeziehungen kontrollieren.

Signalverzögerungen prüfen.

Filterarchitektur untersuchen.

------------------------------------------------------------

PROBLEM 14:

Native Kurve wird nicht geladen.

KORREKTUR:

LMMS-Version prüfen.

Base64-Daten dekodieren.

Anzahl der Float-Werte kontrollieren.

Byte-Reihenfolge prüfen.

Native Effektstruktur vergleichen.

============================================================
63 – SEMANTISCHES JSON-PROFIL
============================================================

{
  "recipe": "Distortion",
  "recipe_id": "FX-006",
  "recipe_version": "1.0",
  "variant": "Cybernetic Sub Protected Bass",
  "seed": 825914,
  "tempo_bpm": 120,
  "midi_ppq": 480,
  "character": {
    "distortion_intensity": 80,
    "aggression": 85,
    "warmth": 45,
    "metallic_character": 70,
    "digital_character": 35,
    "bass_protection": 100,
    "transient_protection": 75
  },
  "signal_source": {
    "recipe": "Bassline",
    "preserve_midi": true
  },
  "processing": {
    "architecture": "clean_sub_parallel_body",
    "distortion_type": "hybrid_waveshaper",
    "curve": {
      "type_a": "tanh",
      "strength_a": 3.0,
      "type_b": "hardclip",
      "strength_b": 4.0,
      "morph_amount": 0.35
    },
    "input_gain_linear": 2.0,
    "output_gain_mode": "calibrated",
    "wet_ratio": 0.75,
    "clip_input": true,
    "post_filter": {
      "highpass_hz": 120,
      "lowpass_hz": 6500
    }
  },
  "automation": [
    {
      "target_track": "DISTORTION_CORE",
      "target_parameter": "input_gain",
      "time_reference": "absolute_midi_ticks",
      "points": [
        [0, 1.0],
        [1920, 1.4],
        [3840, 2.0],
        [5760, 2.5],
        [7680, 1.8]
      ]
    }
  ],
  "constraints": {
    "preserve_clean_sub": true,
    "prevent_output_clipping": true,
    "validate_curve": true,
    "check_native_parameters": true,
    "compensate_loudness": true,
    "check_aliasing": true,
    "check_mono_compatibility": true
  }
}

Dieses JSON ist eine semantische
NEXUS-Rezeptbeschreibung.

Kein natives LMMS-Projektformat.

Der vorhandene LMMS-Adapter übersetzt
die beschriebenen Parameter
in bestätigte native Projektstrukturen.

============================================================
64 – AUTOMATISIERTES LMMS-RENDERING
============================================================

Vorhandenen NEXUS-Render-Adapter verwenden.

BEISPIEL:

lmms render Distortion_Base.mmp -o Distortion_Base.wav

Bei bestätigter CLI-Unterstützung:

lmms render Distortion_Base.mmp -s 96000 -a -o Distortion_96k.wav

Die installierte LMMS-Version
und ihre verfügbaren CLI-Parameter prüfen.

BENÖTIGTE RENDER:

01 – Clean Source.

02 – Distortion Solo.

03 – Clean Sub.

04 – Distorted Body.

05 – Vollständiger Mix.

06 – Lautheitsangepasster Vergleich.

07 – Sinus-Testsignal.

08 – Mehrton-Testsignal.

09 – Distortion mit Automation.

10 – Vollständiger Songkontext.

OPTIONAL:

Höhere Sample Rate.

Alternative Kennlinien.

Alternative Effektketten.

Monokompatibilitäts-Render.

Keine laufenden oder freigegebenen
Songprojekte überschreiben.

============================================================
65 – AUTOMATISCHE QUALITÄTSPRÜFUNG
============================================================

PRÜFUNG 01 – MIDI-INTEGRITÄT

Gültige Noten und Note-Off-Ereignisse.

PRÜFUNG 02 – NATIVE PARAMETER

Gültige Effektparameter.

PRÜFUNG 03 – KURVENINTEGRITÄT

Korrekte Punktanzahl.

Gültige Amplitudenwerte.

Keine NaN- oder Infinity-Werte.

PRÜFUNG 04 – BASE64-INTEGRITÄT

Native Kurvendaten lassen sich
korrekt dekodieren.

PRÜFUNG 05 – NEUTRALREFERENZ

Lineare Kurve bei neutralen Einstellungen
entspricht näherungsweise dem Originalsignal.

PRÜFUNG 06 – INPUT GAIN

Vorgesehene Kennlinienbereiche
werden tatsächlich angeregt.

PRÜFUNG 07 – OUTPUT GAIN

Ausgangspegel kontrolliert.

PRÜFUNG 08 – CLIPPING

Keine ungewollte Ausgangsübersteuerung.

PRÜFUNG 09 – HARMONIC STRUCTURE

Gewünschte Obertonentwicklung.

PRÜFUNG 10 – ALIASING

Unbeabsichtigte Artefakte untersuchen.

PRÜFUNG 11 – DC OFFSET

Unerwünschte Gleichspannungsanteile erkennen.

PRÜFUNG 12 – BASS PROTECTION

Sauberes Bassfundament bleibt erhalten.

PRÜFUNG 13 – TRANSIENT PROTECTION

Wichtige Anschläge bleiben erhalten.

PRÜFUNG 14 – LOUDNESS MATCH

Vergleichbare Ausgangslautheit
für Variantenbewertung.

PRÜFUNG 15 – MONO COMPATIBILITY

Wesentliche Klanganteile bleiben erhalten.

PRÜFUNG 16 – AUTOMATION

Geplante Veränderungen hörbar vorhanden.

PRÜFUNG 17 – PHASE

Parallelpfade verursachen keine
unbeabsichtigten Klangverluste.

PRÜFUNG 18 – FREQUENCY SPLIT

Mehrbandarchitektur funktioniert
entsprechend ihrer definierten Aufgabe.

PRÜFUNG 19 – VOCAL SPACE

Gesang bleibt verständlich.

PRÜFUNG 20 – VARIANTENVIELFALT

Varianten unterscheiden sich
durch echte Klangmerkmale.

PRÜFUNG 21 – RENDER-INTEGRITÄT

Datei vollständig und lesbar.

PRÜFUNG 22 – MUSIKALISCHE WIRKUNG

Verzerrung erfüllt die
vorgesehene emotionale Funktion.

Technische Analyse ersetzt keinen Hörtest.

============================================================
66 – BEWERTUNGS- UND LERNSYSTEM
============================================================

BEWERTUNGSKATEGORIEN:

Klangqualität:          0–10
Wärme:                  0–10
Aggression:             0–10
Materialcharakter:      0–10
Obertonqualität:        0–10
Bassstabilität:         0–10
Transientenqualität:    0–10
Dynamik:                0–10
Frequenzverteilung:     0–10
Originalität:           0–10
Genre-Eignung:          0–10
Gesangsintegration:     0–10
Songintegration:        0–10
Nutzerbewertung:        0–10

Die Zielwirkung muss bei der
Bewertung berücksichtigt werden.

Eine geringe Aggression ist bei
einer warmen Gesangssättigung
kein Qualitätsfehler.

BEISPIEL A:

Klangfarbe: 9/10.
Bassstabilität: 4/10.

KONSEQUENZ:

Verzerrungskurve erhalten.

Frequenzaufteilung verbessern.

BEISPIEL B:

Bassqualität: 9/10.
Aggression: 4/10.

KONSEQUENZ:

Sauberen Sub erhalten.

Obere Distortion-Architektur verändern.

BEISPIEL C:

Distortion: 9/10.
Gesangsintegration: 3/10.

KONSEQUENZ:

Kennlinie erhalten.

Wet/Dry und Frequenzverteilung anpassen.

BEISPIEL D:

Gesamter Song: 9/10.

KONSEQUENZ:

Nicht automatisch sämtliche
Distortion-Parameter als optimal bewerten.

Bewertungen einzelner Layer
und vollständiger Songs unterscheiden.

AUSWAHLVERTEILUNG ALS STARTVORSCHLAG:

60 %:

Variationen positiv bewerteter Architekturen.

25 %:

Neue Kombinationen vorhandener Verfahren.

15 %:

Experimentelle Verzerrungskurven.

Alle Anteile konfigurierbar halten.

Neue Erkenntnisse zunächst
als Lernkandidaten speichern.

Nach kontrollierter Prüfung übernehmen.

============================================================
67 – EXPORT UND WIEDERVERWENDUNG
============================================================

Zu jeder akzeptierten Variante speichern:

01 – MIDI-Datei.

02 – Editierbares LMMS-Projekt.

03 – Clean Source.

04 – Verzerrtes Ausgangssignal.

05 – Einzelne verwendete Frequenzlayer.

06 – Vollständigen Mix.

07 – Native Waveshaper-Kurve.

08 – Mathematische Kurvenbeschreibung.

09 – Kurvenkontrollpunkte.

10 – Base64-Kurvendaten.

11 – Input-Gain-Profil.

12 – Output-Gain-Profil.

13 – Wet/Dry-Profil.

14 – Pre-EQ.

15 – Post-EQ.

16 – Effektketten-Reihenfolge.

17 – Mixer-Routing.

18 – Automation.

19 – Random Seed.

20 – Rezeptversion.

21 – LMMS-Version.

22 – Qualitätsbericht.

23 – Obertonanalyse.

24 – Bewertungsprofil.

25 – Elternvariante.

26 – Mutationshistorie.

AUDIOFORMAT:

WAV.

Sample Rate:

48000 Hz für normale Weiterverarbeitung.

Optional höhere Sample Rate
für geeignete Distortion-Verfahren.

Bit-Tiefe:

32 Bit Float, sofern unterstützt.

Nur benötigte Layer exportieren.

Originalsignal unverändert erhalten.

============================================================
68 – VERBINDLICHER ARBEITSABLAUF
============================================================

01. Musikalischen Auftrag verstehen.

02. Signalquelle und Songkontext analysieren.

03. Gewünschten Verzerrungscharakter bestimmen.

04. Vorhandene Plugins, Presets und
    validierte Parameterzuordnungen nutzen.

05. Geeignete Signalarchitektur entwickeln.

06. Mathematische Kennlinie erzeugen.

07. MIDI-Ereignisse und Artikulation definieren.

08. LMMS-Instrumente und Effektketten konfigurieren.

09. Pre-EQ, Post-EQ und Routing erstellen.

10. Native Automationen erzeugen.

11. Eigenständige Klangvarianten generieren.

12. Varianten rendern.

13. Technische Qualität validieren.

14. Lautheitsangepasste musikalische
    Vergleiche durchführen.

15. Ergebnisse bereitstellen und
    Nutzerbewertungen erfassen.

16. Geprüfte Erkenntnisse gezielt für
    zukünftige Klanggenerationen verwenden.

============================================================
69 – OBERSTES QUALITÄTSPRINZIP
============================================================

Distortion ist nicht hochwertig,
weil der Klang besonders stark verzerrt ist.

Sie ist hochwertig,
wenn die veränderte Wellenform
eine musikalisch sinnvolle Identität erhält.

Eine geringe Sättigung kann
einen Gesang menschlicher erscheinen lassen.

Eine aggressive Verzerrung kann
einen Bass unaufhaltsam wirken lassen.

Eine metallische Kennlinie kann
eine unbekannte Zivilisation hörbar machen.

Eine digitale Verzerrung kann
den Zerfall eines Bewusstseins darstellen.

Eine saubere Klangquelle kann sich
über mehrere Songabschnitte
in eine gewaltige Maschine verwandeln.

MIDI bestimmt die musikalische Ausführung.

Die Signalquelle bestimmt das Ausgangsmaterial.

Die Übertragungskurve bestimmt
die nichtlineare Veränderung.

Filter bestimmen die Frequenzstruktur.

Automation bestimmt die Entwicklung.

Dynamik bestimmt die Ausdruckskraft.

Der musikalische Kontext bestimmt die Bedeutung.

Der Agent soll nicht lediglich
einen vorhandenen Distortion-Effekt einschalten.

Er soll eigene Verzerrungscharaktere
mathematisch entwickeln, musikalisch einsetzen
und kontinuierlich verbessern.

============================================================
ENDE DES KLANGREZEPTS
============================================================