============================================================
NEXUS – KLANGREZEPTBIBLIOTHEK
============================================================

NAME: Bass Drop
REZEPT-ID: BASS-001 (Vorschlag)
VERSION: 1.0
KATEGORIE: Bass / Dynamik / Übergang
SOFTWARE: LMMS
ERZEUGUNG: Prozedurale Synthese
VARIATIONSFÄHIG: Ja
AUTOMATIONSFÄHIG: Ja
GENREÜBERGREIFEND: Ja
SAMPLEUNABHÄNGIG: Ja
KOMBINIERBAR: Ja

============================================================
01 – DEFINITION UND ZIEL
============================================================

Ein Bass Drop erzeugt einen akustischen Moment, in dem
aufgestaute Energie freigesetzt wird.

Er kann abrupt einsetzen, langsam absinken, explodieren,
sich rhythmisch entfalten oder in der Tiefe verschwinden.

Ein hochwertiger Bass Drop wird nicht ausschließlich
durch hohe Lautstärke erzeugt.

Seine Wirkung entsteht durch:

- Frequenzveränderung
- Dynamischen Kontrast
- Tonhöhenbewegung
- Harmonische Obertöne
- Rhythmische Vorbereitung
- Kontrollierte Verzerrung
- Räumliche Veränderung
- Erwartung und Auflösung
- Frequenzverteilung
- Musikalischen Kontext

MÖGLICHE WIRKUNGEN:

- Gewaltig
- Bedrohlich
- Futuristisch
- Brutal
- Dominant
- Euphorisch
- Hypnotisch
- Luxuriös
- Kosmisch
- Emotional
- Mechanisch
- Organisch
- Befreiend
- Apokalyptisch
- Schwerelos
- Überwältigend
- Mystisch
- Aggressiv
- Dramatisch
- Überraschend

============================================================
02 – GRUNDARCHITEKTUR
============================================================

Ein Bass Drop kann aus mehreren funktionalen Layern
zusammengesetzt werden.

L01 – SUB CORE
      Tiefes Frequenzfundament.

L02 – BASS BODY
      Hörbarer Körper des Bass Drops.

L03 – HARMONIC LAYER
      Obertöne und Klangcharakter.

L04 – TRANSIENT
      Kurzer, kraftvoller Beginn.

L05 – DISTORTION LAYER
      Aggressivität und wahrnehmbare Energie.

L06 – MOVEMENT LAYER
      Veränderung von Tonhöhe und Frequenz.

L07 – TEXTURE LAYER
      Metallische, digitale oder organische Struktur.

L08 – IMPACT LAYER
      Zusätzlicher musikalischer Einschlag.

L09 – SPACE LAYER
      Räumliche Ausdehnung und Nachhall.

L10 – TAIL LAYER
      Kontrolliertes Ausklingen.

EINFACHER BASS DROP:
1–2 Layer.

PROFESSIONELLER BASS DROP:
3–5 Layer.

KOMPLEXER CINEMATIC BASS DROP:
5–10 Layer.

Nicht alle Layer müssen verwendet werden.

Der Sub Core muss als eigenständiger Klangbestandteil
kontrollierbar bleiben.

============================================================
03 – LMMS-INSTRUMENTE
============================================================

TRIPLEOSCILLATOR:

Primäres Instrument für:

- Sub Bass
- Pitch Drops
- Synth Bass
- Obertonschichten
- FM Bass
- Reese-artigen Bass
- Digitale Bassklänge

KICKER:

Geeignet für:

- Kurze tieffrequente Impulse
- Synthetische Einschläge
- Kick-artige Bass Drops
- Perkussive Tonhöhenabsenkungen

BITINVADER:

Geeignet für:

- Digitale Basscharakteristik
- Experimentelle Wellenformen
- Roboterartige Klangfarben
- Raue elektronische Texturen

ZYNADDSUBFX:

Geeignet für:

- Komplexe Bassflächen
- Organische Bassklänge
- Mehrdimensionale Obertöne
- Atmosphärische Bass Drops

Nicht alle ZynAddSubFX-Parameter lassen sich innerhalb
von LMMS direkt automatisieren.

AUDIOFILEPROCESSOR:

Optional für:

- Metallische Einschläge
- Industrielle Geräusche
- Aufgenommene Explosionseffekte
- Reverse Bass Samples
- Naturgeräusche
- Mechanische Texturen

EFFEKTE:

- Equalizer
- Waveshaper
- Amplifier
- Dual Filter
- ReverbSC
- Delay
- Kompressor, sofern verfügbar
- Limiter, sofern verfügbar
- Bitcrusher, sofern verfügbar

Plugin-Verfügbarkeit vor Verwendung feststellen.

Keine externen Plugins voraussetzen.

============================================================
04 – BASISPROJEKT
============================================================

PROJEKTNAME:

BASS_001_Base

TEMPO:

120 BPM als Testtempo.

TAKTART:

4/4

TONART:

D-Moll als Testbeispiel.

PROJEKTLÄNGE:

4 Takte.

Takt 1:
Vorbereitungsphase oder Stille.

Takt 2:
Bass Drop.

Takt 3:
Nachhall und Ausklang.

Takt 4:
Sicherheitsreserve für Effekt-Tails.

MIXERSTRUKTUR:

FX01 – DROP_SUB
FX02 – DROP_BODY
FX03 – DROP_HARMONICS
FX04 – DROP_TRANSIENT
FX05 – DROP_DISTORTION
FX06 – DROP_TEXTURE
FX07 – DROP_IMPACT
FX08 – DROP_SPACE
FX09 – DROP_TAIL
FX10 – DROP_MASTER

Alle aktiven Layer kontrolliert an DROP_MASTER leiten.

Doppelte Signalwege vermeiden.

Sub Core nicht durch räumliche oder aggressive
Verzerrungseffekte leiten.

============================================================
05 – SUB CORE
============================================================

FUNKTION:

Erzeugt die tiefste, körperlich wahrnehmbare Frequenz.

INSTRUMENT:

TripleOscillator

OSCILLATOR 1:

Waveform: Sine
Volume: 65 %
Coarse: 0 Halbtöne
Fine Left: 0 Cent
Fine Right: 0 Cent
Panorama: Mitte
Stereo Phase Offset: 0

OSCILLATOR 2:

Volume: 0 %

OSCILLATOR 3:

Volume: 0 %

MODULATION:

Mix

NOTE:

D2 = MIDI 38
Frequenz: ungefähr 73,42 Hz.

Die tatsächliche Oktavbezeichnung in LMMS prüfen.

VOLUME ENVELOPE – AKUSTISCHE ZIELWERTE:

Delay: 0
Attack: 8 Millisekunden
Hold: 0
Decay: 1000 Millisekunden
Sustain: 35 %
Release: 250 Millisekunden
Amount: vollständig aktiviert

Notenlänge: 1750 Millisekunden.

Gesamtlänge einschließlich Release:
Ungefähr 2 Sekunden.

Die Zeitangaben sind akustische Zielwerte.

Die tatsächlichen LMMS-Reglerwerte müssen über die
installierte Version beziehungsweise den vorhandenen
LMMS-Adapter korrekt abgebildet werden.

Keine ungeprüfte Übertragung von Sekundenwerten in XML.

FILTER:

Highpass: ungefähr 25 Hz
Lowpass: ungefähr 120 Hz

Falls der obere Beginn des Pitch Drops hörbar bleiben
soll, Lowpass entsprechend höher setzen oder automatisieren.

REVERB:

Deaktiviert.

CHORUS:

Deaktiviert.

STEREO:

Mono beziehungsweise identisches Signal links und rechts.

============================================================
06 – PITCH DROP AUTOMATION
============================================================

Die Tonhöhenautomation ist eines der wichtigsten
Gestaltungselemente.

Der Ton beginnt oberhalb der Grundfrequenz und gleitet
kontrolliert in den Bassbereich.

BASISBEISPIEL:

Grundnote: D2
Pitch Range: mindestens +/-12 Halbtöne.

AUTOMATION:

Zeit          Pitch              Frequenz ungefähr

0,000 s       +12 Halbtöne       146,83 Hz
0,125 s        +7 Halbtöne       110,00 Hz
0,375 s        +1 Halbton         77,78 Hz
0,750 s        -5 Halbtöne        55,00 Hz
1,250 s       -10 Halbtöne        41,20 Hz
1,750 s       -12 Halbtöne        36,71 Hz
2,000 s       -12 Halbtöne        36,71 Hz

Die Tonhöhe fällt zunächst deutlich und anschließend
immer langsamer.

Der Bass scheint dadurch an Gewicht zu gewinnen.

INTERPOLATION:

Lineare Verbindungen zwischen den Kontrollpunkten
als zuverlässiger Ausgangspunkt.

Mehrere Kontrollpunkte verwenden, um eine nichtlineare
Gesamtkurve zu erzeugen.

LMMS-UMSETZUNG:

1. Automation Track im Song Editor erstellen.
2. Automation Pattern am Bass-Drop-Zeitpunkt anlegen.
3. Pitch Range des Instruments einstellen.
4. STRG gedrückt halten.
5. Pitch-Regler auf das Automation Pattern ziehen.
6. Automation Pattern öffnen.
7. Kontrollpunkte erzeugen.
8. Lineare Interpolation auswählen.
9. Bass Drop rendern.
10. Tatsächlichen Frequenzverlauf kontrollieren.

Falls der Pitch-Regler nicht den benötigten Bereich
abbildet, alternative kompatible Automation verwenden.

Zum Beispiel:

- Notenbezogene Tonhöhenautomation
- Piano-Roll-Pitch-Funktion der installierten Version
- Automatisierbarer Oszillatorparameter

Keine hörbaren Tonhöhensprünge als Standard.

Pitch nach vollständigem Ausklingen zurücksetzen.

WICHTIG:

Der Pitch Drop darf nicht automatisch unter 20 Hz fallen.

Extrem tiefe Frequenzen können hohe Signalenergie
verursachen, ohne musikalisch sinnvoll hörbar zu sein.

============================================================
07 – PITCH-KURVENBIBLIOTHEK
============================================================

KURVE 01 – LINEAR FALL

Zeitverlauf:
Gleichmäßige Änderung in Halbtönen.

Wirkung:
Kontrolliert, synthetisch, neutral.

------------------------------------------------------------

KURVE 02 – FAST FALL / SLOW TAIL

Zeitverlauf:
Schneller Abfall am Anfang.
Langsames Absinken am Ende.

Wirkung:
Massiv, schwer, filmisch.

------------------------------------------------------------

KURVE 03 – SLOW FALL / FAST END

Zeitverlauf:
Langsame Bewegung am Anfang.
Beschleunigung gegen Ende.

Wirkung:
Absturz, Kontrollverlust, Instabilität.

------------------------------------------------------------

KURVE 04 – STAIRCASE

Zeitverlauf:
Mehrere gezielte Tonhöhensprünge.

Wirkung:
Digital, mechanisch, rhythmisch.

Die einzelnen Tonhöhen musikalisch abstimmen.

------------------------------------------------------------

KURVE 05 – DOUBLE DROP

Zeitverlauf:
Erster kurzer Pitch Fall.
Leichte Tonhöhenanhebung.
Zweiter tiefer Pitch Fall.

Wirkung:
Überraschend, aggressiv, technisch.

------------------------------------------------------------

KURVE 06 – OSCILLATING DROP

Zeitverlauf:
Fallende Grundtonhöhe mit zusätzlicher Schwingung.

Modulation:
Ungefähr +/-0,2 bis 2 Halbtöne.

Wirkung:
Psychedelisch, fremdartig, lebendig.

------------------------------------------------------------

KURVE 07 – REVERSE DROP

Zeitverlauf:
Beginnt tief und steigt an.

Am Zielpunkt:
Abrupter Wechsel, Impact oder normaler Bass Drop.

Wirkung:
Erwartung, Anziehung, Energieaufbau.

------------------------------------------------------------

KURVE 08 – TERMINAL DROP

Zeitverlauf:
Schneller Fall in den Subbereich.
Kurze Stabilisierung auf der Zielnote.
Kontrolliertes Ausblenden.

Wirkung:
Endgültigkeit, Dominanz, Schwere.

------------------------------------------------------------

KURVE 09 – GRAVITY DROP

Zeitverlauf:
Mehrstufige Beschleunigung.
Leichte Instabilität.
Anschließende Stabilisierung.

Wirkung:
Gigantische Masse, Gravitation, kosmische Ereignisse.

------------------------------------------------------------

KURVE 10 – STATIC POWER DROP

Zeitverlauf:
Keine wesentliche Tonhöhenabsenkung.

Wirkung entsteht durch plötzliches Einsetzen,
Filteröffnung und dynamischen Kontrast.

Geeignet für Techno, House und Hip-Hop.

============================================================
08 – BASS BODY
============================================================

FUNKTION:

Macht den Bass Drop auch auf kleineren Lautsprechern
wahrnehmbar.

Ein reiner Sinus-Subbass reicht dafür häufig nicht aus.

INSTRUMENT:

TripleOscillator

GRUNDNOTE:

D3 = MIDI 50.

Eine Oktave oberhalb des Sub Core.

OSCILLATOR 1:

Waveform: Triangle
Volume: 50 %
Coarse: 0

OSCILLATOR 2:

Waveform: Saw
Volume: 20 %
Coarse: 0

OSCILLATOR 3:

Waveform: Sine
Volume: 15 %
Coarse: +12 Halbtöne

MODULATION:

Mix + Mix

VOLUME ENVELOPE:

Attack: 12 ms
Decay: 650 ms
Sustain: 20 %
Release: 350 ms

NOTENLÄNGE:

Ungefähr 1,5 Sekunden.

PITCH:

Gleiche relative Pitch-Kurve wie Sub Core verwenden.

Dadurch bleiben beide Layer harmonisch verbunden.

FILTER:

Highpass: 90–140 Hz
Lowpass: 1000–1800 Hz

FILTERAUTOMATION:

Beginn: 1800 Hz
Nach 250 ms: 1100 Hz
Nach 750 ms: 650 Hz
Nach 1500 ms: 300 Hz

RESONANZ:

Niedrig bis moderat.

WIRKUNG:

Der Klang beginnt mit hörbarer Präsenz.
Während des Absinkens verschwinden die höheren
Frequenzen zunehmend.

VARIATIONEN:

Triangle + Sine:
Weich, sauber, emotional.

Saw + Triangle:
Elektronisch, modern, kräftig.

Square + Saw:
Aggressiv, kantig, digital.

Saw + Saw:
Dicht, rau, dominant.

FM/PM:
Metallisch, fremdartig, technologisch.

============================================================
09 – HARMONIC LAYER
============================================================

FUNKTION:

Erzeugt einen charakteristischen Obertonbereich.

Geeignet für:

- Kleine Lautsprecher
- Mobiltelefone
- Durchsetzungsfähigkeit im Mix
- Wiedererkennungswert
- Spezies-Branding

INSTRUMENT:

TripleOscillator

GRUNDNOTE:

D3 oder D4, abhängig von gewünschter Wirkung.

OSCILLATOR 1:

Triangle, 45 %, 0 Halbtöne.

OSCILLATOR 2:

Sine, 20 %, +12 Halbtöne.

OSCILLATOR 3:

Sine, 10 %, +19 Halbtöne.

MODULATION:

Mix

VOLUME ENVELOPE:

Attack: 20 ms
Decay: 450 ms
Sustain: 10 %
Release: 400 ms

FILTER:

Highpass: 180–300 Hz
Lowpass: 1500–3500 Hz

VARIATIONEN:

Harmonische Obertöne:
Sauber, musikalisch, kontrolliert.

Unharmonische Obertöne:
Bedrohlich, metallisch, experimentell.

Oktavschichtung:
Massiv und klar.

FM-Obertöne:
Digital, fremdartig, aggressiv.

Der Harmonic Layer soll den Sub Core ergänzen,
nicht dessen Frequenzen unnötig verdoppeln.

============================================================
10 – TRANSIENT LAYER
============================================================

FUNKTION:

Erzeugt den ersten kurzen Energieimpuls.

Der Transient entscheidet wesentlich darüber,
ob der Bass Drop weich oder explosiv einsetzt.

INSTRUMENT:

Kicker oder TripleOscillator.

TRIPLEOSCILLATOR:

OSC 1:
White Noise, 25 %.

OSC 2:
Triangle, 30 %.

OSC 3:
Sine, 10 %.

MODULATION:

Mix.

VOLUME ENVELOPE:

Attack: 2–5 ms
Decay: 50–120 ms
Sustain: 0 %
Release: 20–50 ms

FILTER:

Highpass: 150–250 Hz
Lowpass: 2500–6000 Hz

TRANSIENT-VARIANTEN:

Soft:
20–80 ms Anstieg.
Weicher Einsatz.

Punch:
5–20 ms Anstieg.
Kraftvoller Beginn.

Sharp:
Sehr kurzer Impuls.
Präzise und aggressiv.

Metallic:
Kurzer metallischer Oberton.

Noise Burst:
Breitbandiger Geräuschimpuls.

Cinematic:
Mehrschichtiger, schwerer Einschlag.

Digital:
Kurzer synthetischer Signalimpuls.

Ein Transient muss nicht besonders laut sein,
um wirkungsvoll wahrgenommen zu werden.

Unbeabsichtigte Klicks sind von gewollten
musikalischen Transienten zu unterscheiden.

============================================================
11 – DISTORTION LAYER
============================================================

FUNKTION:

Erhöht die wahrnehmbare Energie durch Obertöne
und kontrollierte Verzerrung.

Nicht den vollständigen Sub Core verzerren.

Eigene parallele Basskopie verwenden.

INSTRUMENT:

TripleOscillator.

OSC 1:
Saw, 45 %.

OSC 2:
Square, 15 %.

OSC 3:
Triangle, 15 %.

EFFEKTKETTE:

1. Highpass
2. Waveshaper
3. Equalizer
4. Ausgangspegel

HIGHPASS:

100–150 Hz.

WAVESHAPER:

Mit einer neutralen Kennlinie beginnen.

Anschließend die Kennlinie kontrolliert abflachen
oder eine sanfte S-Kurve erzeugen.

SOFT SATURATION:

Runde Übergänge.
Wärme und zusätzliche Obertöne.

HARD DISTORTION:

Stärkere Abflachung.
Aggressiver Klang.

ASYMMETRIC DISTORTION:

Unterschiedliche positive und negative Kennlinie.
Veränderte Obertonstruktur.

Nach asymmetrischer Verzerrung auf DC-Offset prüfen.

EQUALIZER NACH VERZERRUNG:

Highpass: 120–180 Hz
Lowpass: 2500–7000 Hz

Bei unangenehmer Schärfe:

Bereich zwischen 2000 und 5000 Hz untersuchen.

STARTPEGEL:

Distortion Layer ungefähr 12–18 dB unter
dem kalibrierten Sub-/Body-Referenzpegel.

Bei aggressiven Varianten schrittweise erhöhen.

QUALITÄTSREGEL:

Gewollte Verzerrung innerhalb des Synthesizers
ist ein Gestaltungsmittel.

Unkontrolliertes digitales Clipping im Mixer
oder Export ist ein Fehler.

============================================================
12 – MOVEMENT LAYER
============================================================

FUNKTION:

Erzeugt Bewegung innerhalb des Bass Drops.

MODULIERBARE PARAMETER:

- Tonhöhe
- Filter Cutoff
- Filterresonanz
- Lautstärke
- Obertöne
- Panorama
- Verzerrungsanteil
- FM- oder PM-Intensität

MODULATIONSARTEN:

WOBBLE:

Rhythmische Filterbewegung.

GROWL:

Bewegung resonanter Frequenzbereiche.

PULSE:

Rhythmische Lautstärkeveränderung.

TREMOLO:

Regelmäßige Pegelmodulation.

VIBRATO:

Kontrollierte Tonhöhenmodulation.

GLITCH:

Kurze, gezielte Unterbrechungen.

FORMANT-ARTIGE BEWEGUNG:

Wandernde Resonanzbereiche, die an Vokale erinnern.

TEMPOSYNCHRONE MODULATION:

Bei 120 BPM:

1/4 Note: 500 ms
1/8 Note: 250 ms
1/16 Note: 125 ms
1/32 Note: 62,5 ms

WOBBLE-BEISPIEL:

Filter Cutoff:

0 ms:    250 Hz
125 ms:  900 Hz
250 ms:  250 Hz
375 ms:  900 Hz
500 ms:  250 Hz

Fortsetzen oder rhythmisch variieren.

Alternativ LFO im Cutoff-Bereich verwenden.

Den LFO auf die tatsächlich gewünschte
Zeit beziehungsweise Frequenz kalibrieren.

WICHTIG:

Rhythmische Filterbewegung bevorzugt auf
Body und Harmonic Layer anwenden.

Sub Core weitgehend stabil halten.

============================================================
13 – TEXTURE LAYER
============================================================

FUNKTION:

Verleiht dem Bass Drop eine materielle Identität.

METALLISCHE TEXTUR:

FM oder PM.
Unharmonische Obertöne.
Kurze metallische Resonanzen.

BIOLOGISCHE TEXTUR:

Unregelmäßige Bewegung.
Weiche Filtermodulation.
Subtile atmende Geräusche.

DIGITALE TEXTUR:

BitInvader.
Glitch-Ereignisse.
Kurze Signalimpulse.

VULKANISCHE TEXTUR:

Gefiltertes Rauschen.
Tiefes Grollen.
Kontrollierte Verzerrung.

KRISTALLINE TEXTUR:

Hohe Sinus-Obertöne.
Kurze Echos.
Schmale Resonanzbereiche.

MECHANISCHE TEXTUR:

Regelmäßige Impulse.
Präzise Tonhöhenwechsel.
Metallische Einschläge.

KOSMISCHE TEXTUR:

Langsame Frequenzbewegung.
Breite räumliche Obertöne.
Verzögerte Details.

WASSERARTIGE TEXTUR:

Weiche Tiefpassfilter.
Wellenförmige Modulation.
Diffuse Resonanz.

BASISPEGEL:

-14 bis -24 dB relativ zum kalibrierten
Hauptlayer.

Die Textur soll den Charakter verändern,
ohne den Bass Drop mit Geräuschen zu überdecken.

============================================================
14 – SPACE UND TAIL
============================================================

FUNKTION:

Erzeugt die räumliche Ausdehnung und kontrolliert
das Ende des Klangereignisses.

SUB CORE:

Trocken und zentriert halten.

BODY:

Optional leichter Hallanteil.

HARMONICS:

Mittlerer Hallanteil möglich.

TEXTURE:

Größerer Raum möglich.

REVERB-BUS:

ReverbSC verwenden.

Bei parallelem Hall-Bus:

100 % Wet.
Hallanteil über Send-Pegel regulieren.

EQ IM HALLKANAL:

Highpass: 180–300 Hz.
Lowpass: 3000–7000 Hz.

AKUSTISCHE ZIELWERTE:

Kurzer Techno Drop:
0,2–0,6 Sekunden Nachhall.

Moderner Hip-Hop Drop:
0,3–1 Sekunde.

Industrial Drop:
0,8–2 Sekunden.

Cinematic Drop:
2–5 Sekunden.

Cosmic Drop:
4–8 Sekunden.

TAIL-VARIANTEN:

Clean Tail:
Sanfter Lautstärkeabfall.

Pitch Tail:
Weiter absinkende Tonhöhe.

Metallic Tail:
Verklingende metallische Obertöne.

Digital Tail:
Kurze, zunehmend seltene Signalimpulse.

Atmospheric Tail:
Übergang in einen Ambient Layer.

Reverse Tail:
Zusätzliche umgekehrte Klangbewegung.

Infinite-artiger Tail:
Langer Nachhall mit langsamem Ausblenden.

Der Nachhall darf nicht unbeabsichtigt den
nachfolgenden Bass oder Gesang überdecken.

============================================================
15 – DYNAMISCHER KONTRAST
============================================================

Ein Bass Drop wirkt stärker, wenn der Zuhörer
seinen Einsatz erwartet oder überrascht wird.

VORBEREITUNGSMETHODEN:

METHODE 01 – BASS CUT

Tieffrequente Instrumente vor dem Drop reduzieren.

Ungefähr 1/4 bis 1 Takt vorher.

METHODE 02 – SILENCE

Kurze musikalische Pause.

Dauer:
1/16 bis 1/4 Note.

METHODE 03 – RISER

Ansteigende Tonhöhe.
Zunehmende Filteröffnung.
Spannungssteigerung.

METHODE 04 – REVERSE IMPACT

Umgekehrter Einschlag führt zum Bass Drop.

METHODE 05 – FILTER CONTRAST

Vorheriger Klang wird ausgedünnt.
Beim Drop kehrt der volle Frequenzbereich zurück.

METHODE 06 – VOCAL TRIGGER

Letztes Wort oder kurzer Ausruf unmittelbar
vor dem Bass Drop.

METHODE 07 – FAKE DROP

Erwarteten Drop zunächst zurückhalten.

Anschließend tatsächlichen Bass Drop einsetzen.

METHODE 08 – DOUBLE IMPACT

Erster kurzer Einschlag.
Kleine Pause.
Zweiter vollständiger Bass Drop.

METHODE 09 – STEREO CONTRAST

Vorbereitungsphase schmaler gestalten.

Beim Drop obere Frequenzen räumlich erweitern.

Sub Core weiterhin zentriert halten.

METHODE 10 – HARMONIC RELEASE

Dissonante oder schwebende Harmonie vorbereiten.

Mit dem Bass Drop harmonische Auflösung erzeugen.

============================================================
16 – FREQUENZSTEUERUNG
============================================================

20–30 Hz:

Extrem tiefer Bereich.
Nur bewusst und kontrolliert verwenden.

30–45 Hz:

Sehr tiefer, schwerer Subbass.

45–65 Hz:

Kräftiger und häufig besser wahrnehmbarer Subbass.

65–100 Hz:

Bassdruck und hörbare Tiefe.

100–200 Hz:

Körper und Wärme.

200–500 Hz:

Materialcharakter und Dichte.

500–1500 Hz:

Growl, Struktur und elektronische Präsenz.

1500–4000 Hz:

Aggressivität und Detail.

4000–8000 Hz:

Transienten, Schärfe und Geräuschtexturen.

Die Frequenzbereiche sind Gestaltungshilfen.

Sie dürfen nicht unabhängig von Tonart,
Lautsprechern und Songkontext ausgewählt werden.

BASSFREQUENZEN:

C1 = MIDI 24 = 32,70 Hz
D1 = MIDI 26 = 36,71 Hz
E1 = MIDI 28 = 41,20 Hz
F1 = MIDI 29 = 43,65 Hz
G1 = MIDI 31 = 49,00 Hz
A1 = MIDI 33 = 55,00 Hz
B1 = MIDI 35 = 61,74 Hz
C2 = MIDI 36 = 65,41 Hz

Die Zielfrequenz eines tonalen Bass Drops sollte
zur aktuellen Harmonie passen.

FREQUENZFORMEL:

f = 440 × 2^((MIDI_NOTE - 69) / 12)

Damit kann der Agent jede gewünschte Grundnote
in eine Frequenz umrechnen.

============================================================
17 – VARIATIONSBIBLIOTHEK
============================================================

VARIATION 01 – CLEAN SUB DROP

Instrument: Sine
Layer: 1–2
Dauer: 0,8–2 Sekunden
Pitch Fall: 12–24 Halbtöne
Verzerrung: keine
Stereo: Mono

Wirkung:
Sauber, tief, modern.

------------------------------------------------------------

VARIATION 02 – CINEMATIC BASS DROP

Layer:
Sub, Body, Impact, Texture, Tail.

Dauer: 2–5 Sekunden
Pitch: schneller Beginn, langsamer Ausklang
Hall: groß, ausschließlich auf geeigneten Layern

Wirkung:
Filmisch, monumental, gewaltig.

------------------------------------------------------------

VARIATION 03 – HIP-HOP 808 DROP

Instrument: Sine oder Triangle
Pitch: 0–12 Halbtöne
Saturation: leicht
Tail: lang und tonal

Wirkung:
Cool, dominant, modern.

------------------------------------------------------------

VARIATION 04 – TRAP BASS DROP

Sub: tief
Pitch Glide: ausgeprägt
Rhythmus: synkopiert
Distortion: moderat
Länge: variabel

Wirkung:
Aggressiv, selbstbewusst, dynamisch.

------------------------------------------------------------

VARIATION 05 – DUBSTEP DROP

Body: Saw und Square
Movement: stark
Wobble: 1/4 bis 1/32 Note
Distortion: hoch, kontrolliert
Sub: separat

Wirkung:
Brutal, rhythmisch, explosiv.

------------------------------------------------------------

VARIATION 06 – GOA BASS DROP

Sub: präzise
Movement: hypnotisch
Filter: resonant
Pitch: kurz oder fließend

Anschließend Übergang in eine temposynchrone
Rolling Bassline.

Wirkung:
Psychedelisch, energetisch, treibend.

------------------------------------------------------------

VARIATION 07 – HARD TECHNO DROP

Transient: kräftig
Body: verzerrt
Sub: kurz bis mittellang
Bewegung: mechanisch

Kick und Bass Drop zeitlich abstimmen.

Wirkung:
Kompromisslos, maschinell, dominant.

------------------------------------------------------------

VARIATION 08 – MELODIC TECHNO DROP

Sub: warm
Body: weich
Harmonien: tonal
Distortion: gering
Stereo: breite Obertöne

Wirkung:
Emotional, euphorisch, modern.

------------------------------------------------------------

VARIATION 09 – CYBERPUNK DROP

Body: Saw, FM, PM
Texture: digital
Movement: präzise und instabil
Distortion: mittel bis hoch

Wirkung:
Futuristisch, arrogant, technologisch.

------------------------------------------------------------

VARIATION 10 – INDUSTRIAL DROP

Texture: metallisch
Body: rau
Transient: hart
Bewegung: mechanisch
Hall: Industriehallen-Charakter

Wirkung:
Schwer, kalt, kompromisslos.

------------------------------------------------------------

VARIATION 11 – APOCALYPTIC DROP

Sub: lang und tief
Texture: Grollen
Impact: monumental
Pitch: stark fallend
Tail: lang

Wirkung:
Untergang, Gewaltigkeit, kosmische Zerstörung.

------------------------------------------------------------

VARIATION 12 – LUXURY BASS DROP

Sub: sauber
Body: warm
Transient: weich
Obertöne: kontrolliert
Verzerrung: gering

Wirkung:
Elegant, teuer wirkend, selbstbewusst.

------------------------------------------------------------

VARIATION 13 – HORROR BASS DROP

Pitch: instabil
Harmonics: unharmonisch
Texture: unregelmäßig
Tail: dunkel

Wirkung:
Unbehagen, Unsicherheit, Bedrohung.

------------------------------------------------------------

VARIATION 14 – COSMIC GRAVITY DROP

Pitch: beschleunigt fallend
Sub: tief und stabilisiert
Obertöne: räumlich
Texture: resonant
Tail: atmosphärisch

Wirkung:
Gravitation, gigantische Masse, Unendlichkeit.

------------------------------------------------------------

VARIATION 15 – EMOTIONAL DROP

Sub: weich
Body: harmonisch
Attack: langsam
Pitch Fall: gering
Reverb: warm auf oberen Layern

Wirkung:
Befreiung, Melancholie, Erhabenheit.

------------------------------------------------------------

VARIATION 16 – ALIEN DROP

Obertöne: ungewöhnlich
Pitch: mehrstufig
Movement: unvorhersehbar
Texture: experimentell

Wirkung:
Fremdartigkeit, unbekannte Technologie.

------------------------------------------------------------

VARIATION 17 – ORGANIC DROP

Body: weich und lebendig
Movement: atmend
Texture: biologisch
Verzerrung: sanft

Wirkung:
Natürliche Kraft, Wachstum, Lebendigkeit.

------------------------------------------------------------

VARIATION 18 – METAL HYBRID DROP

Sub: kontrolliert
Body: stark verzerrt
Impact: perkussiv
Rhythmus: mit Gitarren abgestimmt

Wirkung:
Brutal, kraftvoll, kämpferisch.

------------------------------------------------------------

VARIATION 19 – GLITCH DROP

Pitch: stufenartig
Volume: rhythmisch unterbrochen
Texture: digital
Transient: präzise

Wirkung:
Systemfehler, künstliche Intelligenz, Kontrollverlust.

------------------------------------------------------------

VARIATION 20 – TITAN DROP

Mehrschichtiger Bass.
Tiefe Resonanzen.
Langsame, massive Tonhöhenbewegung.
Metallischer Einschlag.
Langer, kontrollierter Tail.

Wirkung:
Gigantische Wesen, unvorstellbare Masse.

------------------------------------------------------------

VARIATION 21 – PREDATOR DROP

Kurzer Transient.
Schneller Pitch Fall.
Aggressive mittlere Obertöne.
Abrupt kontrolliertes Ende.

Wirkung:
Jagd, Gefahr, Präzision.

------------------------------------------------------------

VARIATION 22 – UNDERWATER DROP

Höhen stark gedämpft.
Langsame Filterbewegung.
Diffuse Textur.
Weicher Subbass.

Wirkung:
Wasserdruck, Tiefe, Isolation.

------------------------------------------------------------

VARIATION 23 – CRYSTAL DROP

Sauberer Sub.
Hohe, kristalline Resonanzen.
Kurze Echos.
Präziser Frequenzverlauf.

Wirkung:
Kälte, Schönheit, Fremdartigkeit.

------------------------------------------------------------

VARIATION 24 – REVERSE GRAVITY DROP

Ansteigende tiefe Frequenz.
Kurze Stille.
Anschließend massiver normaler Bass Drop.

Wirkung:
Anziehung, Freisetzung, kosmische Energie.

============================================================
18 – INTELLIGENTE VARIATIONSSTEUERUNG
============================================================

Abstrakte Steuerparameter:

Alle Werte zwischen 0 und 100.

intensity
sub_energy
punch
aggression
warmth
darkness
brightness
distortion
pitch_depth
pitch_speed
pitch_instability
harmonic_complexity
texture_density
movement
rhythmic_complexity
stereo_width
spatial_depth
tail_length
metallic_character
organic_character
digital_character
unpredictability
emotional_intensity

Diese Werte sind semantische Steuerparameter,
keine direkten LMMS-Reglerwerte.

BEISPIELE:

INTENSITY ERHÖHEN:

- Dynamischen Kontrast verstärken.
- Body Layer ergänzen.
- Transient präzisieren.
- Mehr harmonische Obertöne erzeugen.

Nicht ausschließlich Lautstärke erhöhen.

AGGRESSION ERHÖHEN:

- Saw- und Square-Anteile erhöhen.
- Verzerrung verstärken.
- Kürzere Transienten verwenden.
- Filterbewegung intensivieren.

WARMTH ERHÖHEN:

- Triangle und Sine bevorzugen.
- Harte Höhen reduzieren.
- Sanfte Sättigung verwenden.

PITCH_DEPTH ERHÖHEN:

- Größeren Tonhöhenbereich verwenden.
- Zielfrequenz weiterhin begrenzen.
- Ausgangsnote entsprechend anpassen.

METALLIC_CHARACTER ERHÖHEN:

- FM und PM verwenden.
- Schmale Resonanzen ergänzen.
- Metallische Transienten hinzufügen.

ORGANIC_CHARACTER ERHÖHEN:

- Langsame unregelmäßige Modulation.
- Weiche Hüllkurven.
- Weniger harte Frequenzsprünge.

DIGITAL_CHARACTER ERHÖHEN:

- Stufenartige Modulation.
- BitInvader-Wellenformen.
- Glitches.
- Präzise Frequenzveränderungen.

PUNCH ERHÖHEN:

- Kürzere Attack-Zeit.
- Zusätzlichen Transient erzeugen.
- Konkurrierende Kick-Frequenzen reduzieren.
- Pegelkontrast erhöhen.

STEREO_WIDTH ERHÖHEN:

- Ausschließlich geeignete obere Layer verbreitern.
- Sub Core zentriert halten.
- Monokompatibilität prüfen.

============================================================
19 – MUTATION UND NEUKOMBINATION
============================================================

Der Agent darf unterschiedliche Rezepte kombinieren.

BEISPIEL:

70 % Cyberpunk
20 % Industrial
10 % Cosmic Gravity

Die Gewichtung bestimmt die Auswahl und
Intensität kompatibler Eigenschaften.

Sie darf nicht als blindes Mitteln aller
technischen Reglerwerte verstanden werden.

VARIATIONSSTUFE 01 – MICRO:

- Kleine Pegelveränderungen.
- Leichte Pitch-Abweichungen.
- Veränderte Filterfrequenzen.
- Ungefähr 0–5 % Mutation.

VARIATIONSSTUFE 02 – LIGHT:

- Andere Hüllkurven.
- Kleine Veränderungen der Klangfarbe.
- Ungefähr 5–15 % Mutation.

VARIATIONSSTUFE 03 – MEDIUM:

- Andere Pitch-Kurve.
- Austausch einzelner Layer.
- Neue Obertonkombinationen.
- Ungefähr 15–30 % Mutation.

VARIATIONSSTUFE 04 – STRONG:

- Neue Bassarchitektur.
- Andere Syntheseverfahren.
- Stark veränderte Dynamik.
- Ungefähr 30–60 % Mutation.

VARIATIONSSTUFE 05 – EXPERIMENTAL:

- Kombination mehrerer Bass-Drop-Typen.
- Neue Modulationskonzepte.
- Ungewöhnliche Wellenformen.
- Eigene Klangarchitektur.

Jede Variante erhält einen Random Seed.

Zusätzlich speichern:

- Basisrezept
- Elternvariante
- Mutationsstufe
- Veränderte Parameter
- Unveränderte Parameter
- Technische Prüfresultate
- Nutzerbewertungen

Reproduzierbarkeit der Parameter gewährleisten.

Stochastische Synthesizer können dennoch
geringfügig unterschiedliche Audiosignale erzeugen.

============================================================
20 – KICK- UND BASS-KONFLIKTE
============================================================

Bass Drop, Kick und Hauptbass können denselben
Frequenzbereich beanspruchen.

Dadurch entstehen:

- Clipping
- Übermäßiges Dröhnen
- Phasenauslöschung
- Unkontrollierte Bassspitzen
- Verlust von Punch
- Matschiger Gesamtklang

LÖSUNG 01 – ZEITLICHE TRENNUNG

Kick zuerst.
Bass Drop leicht verzögert.

Startbereich:
Ungefähr 20–80 ms.

Nur verwenden, wenn das rhythmisch funktioniert.

LÖSUNG 02 – FREQUENZTRENNUNG

Kick und Bass Drop anhand ihrer tatsächlichen
Frequenzschwerpunkte unterscheiden.

LÖSUNG 03 – VOLUME DUCKING

Bass Drop während der Kick kurz absenken.

Startwerte:

Absenkung: 3–8 dB.
Attack: 0–10 ms.
Release: 60–180 ms.

Bei fehlendem kompatiblem Sidechain-Verfahren
über Lautstärkeautomation nachbilden.

LÖSUNG 04 – PHASENKONTROLLE

Oszillatorphase und Überlagerung prüfen.

Keine willkürliche Phasendrehung ohne Analyse.

LÖSUNG 05 – TEMPORÄRE BASSABSCHALTUNG

Vorhandenen Hauptbass während eines kurzen
Bass Drops reduzieren oder vollständig ausblenden.

LÖSUNG 06 – HARMONISCHE TRENNUNG

Sub Core tonal abstimmen.

Body Layer stärker auf Obertöne konzentrieren.

============================================================
21 – GENREABHÄNGIGE INTEGRATION
============================================================

HIP-HOP:

Bass Drop als Akzent vor einer wichtigen Zeile,
am Ende eines Verses oder beim Refrainwechsel.

TRAP:

Pitch Glides, 808-Strukturen und rhythmische
Variationen bevorzugen.

GOA / PSYTRANCE:

Bass Drop kurz halten.

Anschließend Platz für die Rolling Bassline schaffen.

TECHNO:

Bass Drop mit Kick und Groove koordinieren.

METAL:

Mit Gitarrenakzenten, Breakdowns und
Schlagzeugimpulsen verbinden.

ORCHESTRAL:

Bass Drop zur Verstärkung großer musikalischer
Übergänge einsetzen.

POP:

Saubere, harmonische Bass Drops verwenden.

Gesang weiterhin verständlich halten.

AMBIENT:

Langsame, weiche Bass Drops mit wenig
perkussiver Energie verwenden.

CYBERPUNK:

Digitale Texturen und aggressive Obertöne.

INDUSTRIAL:

Metallische und mechanische Charakteristik.

CINEMATIC:

Große Pitch-Kurven, räumliche Tails
und dramatischen Kontrast kombinieren.

============================================================
22 – APORIA-SPEZIESVARIATIONEN
============================================================

CHITINNOIDEN:

Warrior + Industrial + Predator

Sub:
Kurz und kraftvoll.

Body:
Gepanzerte, harte Obertöne.

Texture:
Organisch-metallisch.

Movement:
Diszipliniert, rhythmisch, präzise.

------------------------------------------------------------

DIGITALIDEN:

Cyberpunk + Glitch + Cosmic

Sub:
Sauber und kontrolliert.

Body:
Digitale FM-/PM-Resonanzen.

Movement:
Mathematisch präzise mit experimentellen Brüchen.

------------------------------------------------------------

TECHNOIDEN:

Industrial + Gravity + Ancient

Sub:
Mineralisch und tektonisch wirkend.

Texture:
Metallische Resonanzen.

Tail:
Tiefe, steinerne Klanglandschaft.

------------------------------------------------------------

GRAVANTEN:

Gravity + Titan + Cinematic

Pitch:
Massive absinkende Bewegung.

Sub:
Tief und lang.

Impact:
Gewaltiges Gewicht.

------------------------------------------------------------

PYROKARIDEN:

Apocalyptic + Metal Hybrid + Industrial

Texture:
Vulkanisches Grollen.

Distortion:
Aggressiv.

Impact:
Explosiv.

------------------------------------------------------------

KRYOTHAREN:

Crystal + Titan + Cosmic

Sub:
Monumental und sauber.

Harmonics:
Kristallin und kalt.

Movement:
Langsam und majestätisch.

------------------------------------------------------------

AEROTHANEN:

Cosmic + Reverse Gravity + Emotional

Sub:
Weich und räumlich wirkend.

Body:
Schwebende Obertöne.

Pitch:
Ansteigende und absinkende Bewegungen.

------------------------------------------------------------

OZEANIDEN:

Underwater + Titan + Gravity

Sub:
Lang und massiv.

Texture:
Druckwellen und diffuse Resonanzen.

Movement:
Langsam und wellenförmig.

------------------------------------------------------------

FLORANOIDEN:

Organic + Emotional + Luxury

Sub:
Warm und weich.

Texture:
Lebendig.

Movement:
Atmend und organisch.

Diese Kombinationen dienen als musikalische
Branding-Vorschläge.

Sie sind keine unveränderlichen Speziesvorgaben.

============================================================
23 – AUTOMATISCHE QUALITÄTSPRÜFUNG
============================================================

Jede erzeugte Variante muss gerendert werden.

PRÜFUNG 01 – CLIPPING

Keine ungewollte digitale Übersteuerung.

Solo-Bass-Drop:

Startziel: Peak ungefähr -9 bis -6 dBFS.

Keine pauschale Normalisierung auf 0 dBFS.

PRÜFUNG 02 – FREQUENZVERLAUF

Spektrogramm oder Frequenzanalyse erstellen.

Kontrollieren:

- Erreichte Startfrequenz.
- Erreichte Zielfrequenz.
- Verlauf der Tonhöhe.
- Ungewollte Resonanzen.
- Übermäßige Energie unter 20 Hz.

PRÜFUNG 03 – BASS-PEAKS

Kurzzeitige Pegelspitzen analysieren.

Zusätzlich Frequenzenergie zwischen
20 und 150 Hz untersuchen.

Ungewöhnlich laute Ereignisse mit anderen
vergleichbaren Stellen abgleichen.

PRÜFUNG 04 – DC-OFFSET

Auf Gleichspannungsanteile prüfen.

Besonders nach asymmetrischer Verzerrung.

PRÜFUNG 05 – KLICKGERÄUSCHE

Anfang und Ende untersuchen.

Bei unbeabsichtigten Klicks:

- Attack leicht verlängern.
- Release verlängern.
- Abrupte Automationssprünge beseitigen.
- Audioübergänge glätten.

PRÜFUNG 06 – MONOKOMPATIBILITÄT

Stereo-Ausgabe zu Mono zusammenführen.

Sub Core darf dabei nicht wesentlich
an Energie verlieren.

PRÜFUNG 07 – KLEINE LAUTSPRECHER

Testweise tiefe Frequenzen unterhalb
von ungefähr 150 Hz entfernen.

Prüfen, ob die oberen Layer noch einen
erkennbaren Bass-Drop-Charakter besitzen.

PRÜFUNG 08 – SONGKONTEXT

Bass Drop zusammen mit folgenden Elementen rendern:

- Kick
- Hauptbass
- Gesang
- Musikalische Begleitung

Konflikte dürfen nicht ausschließlich
durch Lautstärkereduzierung des gesamten
Songs behoben werden.

PRÜFUNG 09 – TAIL

Keine unbeabsichtigte Abschneidung
des Nachhalls.

PRÜFUNG 10 – MUSIKALISCHE WIRKUNG

Technische Prüfung allein genügt nicht.

Beurteilen:

- Ist der Bass Drop wirkungsvoll?
- Passt er zum Genre?
- Unterstützt er die Geschichte?
- Erfüllt er seine emotionale Funktion?
- Ist seine Position sinnvoll?

Ohne Hörtest keine menschliche Klangbewertung
als tatsächlich durchgeführt ausgeben.

============================================================
24 – FEHLERDIAGNOSE
============================================================

PROBLEM:

Bass Drop klingt wie Rauschen.

MÖGLICHE URSACHEN:

- Verzerrungsanteil zu hoch.
- Zu starke Resonanz.
- Zu viel Noise Layer.
- Clipping.
- Überlagerung mehrerer Basslayer.

KORREKTUR:

Layer einzeln abhören.
Sub Core trocken kontrollieren.
Verzerrung und Resonanz reduzieren.
Mixer-Pegel überprüfen.

------------------------------------------------------------

PROBLEM:

Ein einzelner Basston ist deutlich zu laut.

MÖGLICHE URSACHEN:

- Frequenzüberlagerung.
- Resonanzspitze.
- Ungeeignete Tonhöhenautomation.
- Kick und Bass gleichzeitig.
- Phasenaddition.

KORREKTUR:

Betroffenen Zeitpunkt identifizieren.
Spektrum untersuchen.
Einzelnen Layer beziehungsweise die
betroffene Automation korrigieren.

Nicht automatisch den gesamten Bass absenken.

------------------------------------------------------------

PROBLEM:

Bass klingt schwach.

MÖGLICHE URSACHEN:

- Zielfrequenz zu tief.
- Phasenauslöschung.
- Fehlende Obertöne.
- Zu geringer dynamischer Kontrast.

KORREKTUR:

Zielfrequenz überprüfen.
Mono-Test durchführen.
Harmonic Layer ergänzen.
Vorbereitungsphase ausdünnen.

------------------------------------------------------------

PROBLEM:

Bass klingt matschig.

MÖGLICHE URSACHEN:

- Zu viele Frequenzen zwischen 100 und 300 Hz.
- Hall auf Subbass.
- Zu viele gleichartige Layer.
- Zu lange Release-Zeiten.

KORREKTUR:

Layer reduzieren.
Hall im Bassbereich entfernen.
Frequenzen gezielt aufteilen.
Release verkürzen.

------------------------------------------------------------

PROBLEM:

Bass Drop klingt künstlich und billig.

MÖGLICHE URSACHEN:

- Statische Oszillatoren.
- Einfache, unpassende Pitch-Kurve.
- Fehlende Dynamik.
- Zu aggressive Filterung.
- Unpassende digitale Artefakte.

KORREKTUR:

Kontrollierte Bewegung hinzufügen.
Pitch-Kurve variieren.
Hüllkurven verbessern.
Obertonstruktur neu gestalten.

============================================================
25 – BEWERTUNGS- UND LERNSYSTEM
============================================================

BEWERTUNGSKATEGORIEN:

Bassdruck:                0–10
Punch:                    0–10
Klangqualität:            0–10
Originalität:             0–10
Emotionale Wirkung:       0–10
Genre-Eignung:            0–10
Musikalische Integration: 0–10
Sauberkeit:               0–10
Wiedererkennungswert:     0–10
Nutzerbewertung:          0–10

BEISPIEL:

Variante: Cyberpunk Drop 0042
Nutzerbewertung: 9/10

Eigenschaften:

- Schneller Pitch Fall.
- Sauberer Sub.
- Metallische Obertöne.
- Moderater Distortion Layer.
- Kurzer digitaler Tail.

Diese Eigenschaften für ähnliche Aufgaben
bevorzugen.

Nicht dieselbe Variante ständig reproduzieren.

AUSWAHLVERTEILUNG ALS STARTVORSCHLAG:

60 %:
Variationen positiv bewerteter Kombinationen.

25 %:
Neue Kombinationen bekannter Techniken.

15 %:
Experimentelle Klangarchitekturen.

Die Verteilung konfigurierbar halten.

Eine schlechte Songbewertung darf nicht
automatisch dem Bass Drop zugerechnet werden.

Einzelne Klangbausteine separat bewerten.

Neue Erkenntnisse zunächst als Lernkandidaten
speichern und kontrolliert freigeben.

============================================================
26 – EXPORT UND WIEDERVERWENDUNG
============================================================

Zu jeder akzeptierten Variante speichern:

01 – LMMS-Projekt (.mmp)
02 – Instrument-Presets (.xpf), sofern unterstützt
03 – Vollständiger Bass Drop (.wav)
04 – Sub Core (.wav)
05 – Body Layer (.wav)
06 – Harmonic Layer (.wav)
07 – Transient Layer (.wav)
08 – Texture Layer (.wav)
09 – Tail Layer (.wav)
10 – Parameterprofil (.json)
11 – Automationsprofil
12 – Qualitätsbericht
13 – Bewertungsprofil
14 – Random Seed
15 – Rezeptversion

EXPORTFORMAT:

WAV.

Sample Rate:
Vorzugsweise 48000 Hz.

Bit-Tiefe:
24 Bit oder 32 Bit Float, sofern unterstützt.

Andernfalls höchstwertiges verfügbares WAV-Format.

Keine verlustbehaftete Zwischenkompression.

Alle Stems zeitlich ausgerichtet exportieren.

Nachhall und Release vollständig erhalten.

============================================================
27 – ARBEITSABLAUF DES AGENTEN
============================================================

01. Musikalischen Auftrag verstehen.
02. Songabschnitt identifizieren.
03. Gewünschte emotionale Wirkung bestimmen.
04. Tonart und Tempo übernehmen.
05. Vorhandene Bass-Drop-Varianten durchsuchen.
06. Passende Klangarchitektur auswählen.
07. Sub Core synthetisieren.
08. Body und Obertöne ergänzen.
09. Pitch-Kurve erzeugen.
10. Weitere Layer gezielt ergänzen.
11. Effektketten und Automationen konfigurieren.
12. Varianten rendern.
13. Technische Qualität prüfen.
14. Musikalische Integration beurteilen.
15. Ergebnisse bereitstellen und bewerten lassen.
16. Geprüfte Erkenntnisse für weitere
    Klanggenerationen verwenden.

============================================================
28 – OBERSTES QUALITÄTSPRINZIP
============================================================

Ein Bass Drop ist nicht hochwertig,
weil er besonders laut oder besonders tief ist.

Er ist hochwertig, wenn seine Energie
im richtigen Augenblick freigesetzt wird.

Der Zuhörer soll nicht lediglich
einen tiefen Ton hören.

Er soll den Augenblick spüren.

============================================================
ENDE DES KLANGREZEPTS
============================================================