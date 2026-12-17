NEXUS Klangrezept KR-0002 Accent

Rezept-ID: KR-0002 · Version: 1.0 · Kategorie: Betonung und musikalische Aufmerksamkeit · Status: Konzeptrezept, noch nicht akustisch validiert

Ein Accent (Akzent) hebt einen musikalischen Moment durch Kontrast hervor. Er ist keine festgelegte Instrumentenart: Eine laute Trommel, eine leise Glocke, ein unerwarteter Akkord, eine Pause oder eine längere Note können dieselbe Funktion erfüllen. Ziel dieses Wissensmoduls ist es, dem NEXUS-Komponisten-Agenten die Auswahl, Synthese, Anordnung, Variation und Bewertung von Akzenten zu ermöglichen. Alle technischen Werte sind reproduzierbare Startwerte für Hörtests, keine verbindlichen Qualitätsgrenzen.

01. Definition und Abgrenzung

Ein Akzent entsteht relativ zur musikalischen Umgebung. Ohne einen wahrnehmbaren Unterschied zur Umgebung gibt es keinen wirksamen Akzent. Die wahrgenommene Betonung ist nicht identisch mit der gemessenen Lautstärke.

Klangart

Primäre Funktion

Accent

Aufmerksamkeit gezielt lenken

Hit

Einzelner kurzer Klangimpuls

Impact

Kraftvoller Einschlag

Stab

Kurzer, prägnanter Ton oder Akkord

Stinger

Kurzes dramatisches oder emotionales Signal

Transient

Einschwingphase eines Klangs

Fill

Rhythmische Überleitung

Riser

Erwartung aufbauen

Drop

Beginn eines intensiveren Abschnitts

Ein Hit oder Impact kann als Accent dienen. Ein Accent kann dagegen vollständig ohne neue Audiospur entstehen, etwa durch eine stärkere MIDI-Note oder eine Unterbrechung der Begleitung.

02. Musikalische Einsatzgebiete

- Hervorhebung wichtiger Taktschläge und Phrasenanfänge.
- Gestaltung von Groove, Synkopen und rhythmischen Antworten.
- Betonung von Melodien, Leitmotiven und harmonischen Wendepunkten.
- Markierung von Szenenwechseln, Enthüllungen und emotionalen Aussagen.
- Synchronisation mit sichtbaren Aktionen, Schnittpunkten, Schritten oder Interface-Ereignissen.
- Verstärkung von Sprache, Gesang und musikalischen Fragen oder Antworten.
- Aufbrechen monotoner Wiederholungen und Erzeugung von Erwartung oder Überraschung.

Akzente sollten eine erkennbare Hierarchie besitzen: Hauptakzente markieren strukturelle Ereignisse, Nebenakzente beleben den Verlauf und Mikroakzente formen die lokale Artikulation.

03. Grundtypen der Akzentuierung

Typ

Technischer Mechanismus

Wirkung

Dynamic Accent

Pegel oder Velocity erhöhen

Kraft, Wichtigkeit

Agogic Accent

Note länger halten

Gewicht, Ruhe

Metric Accent

Position im Takt betonen

Orientierung

Syncopated Accent

Schwache Zählzeit betonen

Bewegung, Überraschung

Melodic Accent

Sprung, Richtungswechsel oder Registerwechsel

Aufmerksamkeit

Harmonic Accent

Akkordwechsel, Spannung, Auflösung

Bedeutung

Timbral Accent

Andere Klangfarbe oder Artikulation

Charakter, Wiedererkennung

Spectral Accent

Frequenzbereich kurz hervorheben

Präsenz

Spatial Accent

Räumlichen Kontrast herstellen

Nähe, Richtung

Textural Accent

Instrumente hinzufügen oder entfernen

Größe, Klarheit

Negative Accent

Kurze Pause oder Ducking der Umgebung

Erwartung

Articulation Accent

Härterer oder weicherer Anschlag

Ausdruck

Motif Accent

Charakteristisches Kurzmotiv

Identität

Die Auswahl hängt vom Kontext ab. Ein lauter Akzent in einem bereits lauten Arrangement kann weniger deutlich wirken als ein leiser Akzent nach einer kurzen Pause.

04. Dauer und musikalisches Timing

Dauer

Einsatz

5–30 ms

Mikrotransient, Klick, Anschlagsdetail

30–100 ms

Percussiver Akzent, Snap

100–300 ms

Kurzer tonaler oder rhythmischer Akzent

300–800 ms

Stab, Glocke, emotionaler Akzent

0,8–2 s

Dramatische Betonung mit Nachklang

2–5 s

Ausgeprägter Akzent mit langer Hallfahne

Die Dauer der wahrnehmbaren Betonung und die Dauer des Nachklangs sind getrennt zu betrachten.

Bei 120 BPM im 4/4-Takt dauert eine Viertelnote 500 ms, eine Achtelnote 250 ms, eine Sechzehntelnote 125 ms und eine Zweiunddreißigstelnote 62,5 ms.

Formel für die Dauer einer Viertelnote: 60.000 / BPM in Millisekunden. Für andere Notenwerte entsprechend multiplizieren oder teilen.

Die Akzentposition kann exakt auf dem Raster liegen, leicht davor oder danach. Elektronische und bildsynchronisierte Akzente benötigen häufig exaktes Timing. Bei organischen Grooves können wenige Millisekunden Abweichung sinnvoll sein; sie sind nicht automatisch auf alle Spuren anzuwenden.

05. Dynamik, Hüllkurve und Transienten

Charakter

Attack

Decay

Sustain

Release

Hart, perkussiv

1–5 ms

40–120 ms

0–10 %

20–80 ms

Knackig, tonal

2–10 ms

80–250 ms

0–30 %

40–150 ms

Weich, emotional

20–80 ms

150–500 ms

20–70 %

150–800 ms

Glockenartig

2–15 ms

300–1.500 ms

0 %

100–1.000 ms

Dramatisch, getragen

10–60 ms

150–600 ms

40–80 %

300–1.500 ms

Sustain ist ein relativer Haltepegel; die tatsächlich gehaltene Zeit hängt von der Notenlänge ab. Bei Samples kann die natürliche Hüllkurve bereits passend sein.

Für dynamische Betonung sind +1 bis +3 dB gegenüber benachbarten vergleichbaren Noten ein subtiler Ausgangspunkt, +3 bis +6 dB ein deutlicher. Die Werte beziehen sich auf relative Verstärkung, nicht auf garantierte Spitzenpegel.

Bei MIDI-Instrumenten sind beispielsweise Velocity 65–75 für normale Noten und 95–110 für Hauptakzente sinnvoll. Die Zuordnung zwischen Velocity, Pegel und Klangfarbe ist instrumentenabhängig.

Zu kurze Attack- oder Release-Zeiten können bei tonalen Klängen Klicks erzeugen. Das ist bei bewusst perkussiven Schichten teilweise erwünscht, bei weichen Akzenten dagegen zu vermeiden.

06. Aufbau eines mehrschichtigen Accents

Layer A – Transient

Erzeugt den zeitlich präzisen Anschlag. Quellen: kurzer Noise-Burst, Rimshot, Fingersnap, Klavieranschlag, Holz oder Metall. Typische Dauer 10–80 ms; Hochpass bei etwa 200–1.000 Hz je nach Quelle. Sehr kurze Attack-Zeit, keine unnötig lange Hallfahne.

Layer B – Körper

Erzeugt Gewicht und erkennbare Klangfarbe. Quellen: Trommel, Pluck, Piano, kurzer Streicherakkord, Dreieck- oder Sägezahnsynthese. Typische Dauer 80–400 ms. Die Tonhöhe bei tonalen Schichten auf Harmonie und Register abstimmen.

Layer C – Fundament

Optionaler Sinus, tiefe Trommel oder Bassnote. Typische Grundfrequenz 40–100 Hz, Dauer 80–250 ms. Tiefe Frequenzen möglichst mittig halten. Bei gleichzeitigem Kick oder Bass diesen Layer reduzieren oder weglassen.

Layer D – Brillanz

Leise Glocke, Shaker, Glas, metallisches Detail oder Noise. Typisch 50–300 ms; unnötige Tiefen entfernen und Schärfe zwischen 2 und 8 kHz kontrollieren. Liefert Wiedererkennung, ohne die Hauptschicht zu überdecken.

Layer E – Raum und Ausklang

Optionaler Hall, Delay oder resonanter Ausklang. Bei rhythmischen Akzenten kurz und kontrolliert, bei emotionalen Akzenten länger. Der eigentliche Anschlag bleibt klar hörbar.

Nicht jeder Accent benötigt alle Layer. Ein einzelner gut platzierter Klang ist oft überzeugender als fünf übereinandergelegte Klänge.

07. Synthese und Klangquellen

Subtraktive Synthese

Dreieck oder Sägezahn als Körper, Sinus als Fundament, Noise als kurzer Anschlag. Tiefpass mit Startwert 2–5 kHz; bei einem knackigen Accent kann eine kurze Filterhüllkurve den Klang zunächst öffnen und innerhalb von 50–200 ms schließen. Resonanz niedrig beginnen.

FM-Synthese

Sinusträger und Modulator mit einfachen Frequenzverhältnissen, etwa 1:1, 2:1 oder 3:2, für tonale oder glockenartige Akzente. Höhere Modulationsindizes erzeugen mehr Obertöne. Für metallische Varianten können nicht ganzzahlige Verhältnisse sinnvoll sein. Modulationsindex und seine Abklingkurve hängen vom Synthesizer ab.

Sample-basierte Synthese

Einzelne Percussion-, Holz-, Metall-, Piano-, Streicher- oder Atemsamples nach Rolle wählen. Startpunkt, Pitch, Hüllkurve, Pegel und Filter anpassen. Samples möglichst am tatsächlichen Anschlag ausrichten, nicht blind am Dateianfang.

Organische Akzentuierung

Bei vorhandenen Instrumenten bevorzugt Artikulation, Velocity, Notenlänge, Tonwahl und Spielweise verändern. Eine zusätzliche Synthesizerspur ist nicht erforderlich.

Negative Akzentuierung

Umgebung kurz absenken oder unterbrechen, etwa 30–150 ms vor einer Zielnote. Mit kleinen Fades unbeabsichtigte Klicks verhindern. Der folgende Klang kann unverändert bleiben und trotzdem stärker wirken.

08. Frequenzverteilung und Mischung

Frequenzbereich

Typischer Beitrag

30–80 Hz

Tiefe und körperliches Gewicht

80–250 Hz

Druck, Wärme

250–500 Hz

Körper, mögliche Überfüllung

500–2.000 Hz

Tonale Identität, Holz, Artikulation

2.000–5.000 Hz

Präsenz, Anschlagsklarheit

5.000–8.000 Hz

Snap, metallische Details

8.000–16.000 Hz

Luftigkeit, Glanz

EQ: Nicht pauschal sämtliche Schichten anheben. Tiefen aus Detail-Layern entfernen, wenn sie nicht benötigt werden. Störende Resonanzen nach Gehör oder Spektralanalyse reduzieren.

Kompression: Für einen stabilen Accent mit Ratio 2:1 bis 3:1, Attack 10–25 ms, Release 50–150 ms und 1–3 dB Gain Reduction beginnen. Zu schnelle Attack kann den gewünschten Transienten abschwächen.

Sättigung: Leicht für Wärme und Obertöne, stärker für industrielle Akzente. Pegel vor und nach der Bearbeitung angleichen, damit Lautstärkeunterschiede nicht fälschlich als Qualitätsgewinn gelten.

Hall: Für präzise Akzente etwa 0,2–0,8 s Hallzeit, für emotionale 1–3 s, für mystische oder cineastische 2–5 s. Wet-Anteil als Startwert 5–25 %. Bei Bedarf 10–40 ms Pre-Delay zur Trennung vom Anschlag.

Stereo: Tieffundament mittig, Breite vorwiegend über Obertöne, zusätzliche Instrumente oder Hall erzeugen. Mono-Kompatibilität überprüfen.

09. Rhythmische Platzierung und Akzenthierarchie

Beispiel für einen 4/4-Takt mit Sechzehntelraster. Die Zahlen sind MIDI-Velocities, 0 bedeutet keine Note.

Zählzeit

1

e

&

a

1

110

0

70

0

2

88

0

65

78

3

98

0

70

0

4

88

0

74

95

Das Beispiel setzt einen Hauptakzent auf 1, einen Nebenakzent auf 3 und eine vorwärtsdrängende Synkope auf 4-a. Das ist ein mögliches Muster, keine universelle Regel.

Für Hip-Hop kann eine Snare auf 2 und 4 entscheidend sein; für einen House-Groove können Offbeat-Akzente wichtig sein. Bei einem Walzer wird oft der erste Schlag stärker gewichtet. In 5/4 oder 7/8 sind die musikalischen Untergruppen ausschlaggebend.

Akzentmuster über zwei bis acht Takte variieren. Wiederkehrende Hauptakzente schaffen Orientierung, gezielt veränderte Nebenakzente verhindern Monotonie. Zufällige Velocity-Abweichung nur innerhalb einer beabsichtigten Hierarchie verwenden.

10. Emotionale Klangrezepte

A – Luxuriös und modern

Ziel: Eleganz, Exklusivität, Präzision. Weicher Pluck aus Dreieck und Sinus, leises Glasdetail, sanfte Sättigung. Attack 8–20 ms, Decay 150–300 ms, Release 100–300 ms; Hall 0,8–1,8 s. Harmonisch passende Tonhöhe, zurückhaltender Subbass, kaum Noise. Einsatz sparsam auf Übergängen oder markanten Melodietönen.

B – Emotional und melancholisch

Ziel: Sehnsucht, Verletzlichkeit, Erinnerung. Piano oder gezupfte Streicher; natürliche Anschlagsdynamik, weiches Pad oder Chor im Ausklang. Attack nach Quelle, Hauptklang 250–800 ms, Hall 1,5–3 s. Tonale Betonung eines wichtigen Melodietons statt maximaler Lautstärke. Keine aggressiven Transienten.

C – Episch und heroisch

Ziel: Größe, Entschlossenheit, Macht. Kurzes Horn- oder Streicher-Stab, tiefe Trommel, optional Subfundament und Becken. Attack 3–20 ms, Körper 150–500 ms, Hall 1–3 s. Harmonisch mit Zielakkord abstimmen. Hauptakzente an strukturellen Höhepunkten einsetzen, nicht jeden Schlag monumental gestalten.

D – Horror und Bedrohung

Ziel: Unsicherheit und Schreckmoment. Metallischer Anschlag, dissonantes Streicherintervall oder Noise, kurzer tiefer Puls. Hauptimpuls 30–200 ms, dunkler Hall 1–4 s. Unerwartete Position oder vorherige kurze Stille; Dissonanz bewusst dosieren. Starke Lautstärkesprünge auf angenehme und sichere Wiedergabe prüfen.

E – Futuristisch und technologisch

Ziel: Aktivierung, Präzision, digitale Identität. Kurzer FM-Pluck, Sinuspuls, hochfrequenter Klick. Attack 1–5 ms, Decay 50–180 ms, Release 20–100 ms. Optional kurzer Pitch-Glide von 1–7 Halbtönen. Hall 0,2–0,8 s, kontrollierte räumliche Position.

F – Industriell und aggressiv

Ziel: Mechanik, Härte, rohe Energie. Metall-Sample, verzerrte Sägezahn- oder Noise-Schicht, kurzer tiefer Körper. Attack 1–5 ms, Decay 80–250 ms. Sättigung parallel oder moderat; Resonanzen kontrollieren. Rhythmisch präzise setzen, Basskonflikte mit Kick vermeiden.

G – Organisch und außerirdisch

Ziel: Fremdartiges Leben und ungewöhnliche Biologie. Atem-, Reibungs-, Flüssigkeits- oder Stimmtextur, leise resonante Schicht. Unregelmäßige Hüllkurve, kleine Pitch-Schwankungen, variable Dauer 100–600 ms. Variationen durch Auswahl anderer Samples und Modulation, nicht nur durch Lautstärke.

H – Mystisch und magisch

Ziel: Geheimnis, Erkenntnis, übernatürliche Präsenz. Glocke, FM-Sinus, Harfe oder Shimmer-Detail. Sanfter Körper, heller Obertonimpuls, Hall 2–5 s. Auf harmonische Reibung und Auflösung achten. Langer Nachklang darf den nächsten Akzent nicht verdecken.

I – Hip-Hop und Trap

Ziel: Groove, Selbstbewusstsein, Bewegungsenergie. Rimshot, Clap, kurzer Vocal-Chop oder Pluck; bei Bedarf Hi-Hat-Akzent. Kurzer Attack, Körper 50–250 ms, Hall 0,2–0,8 s. Haupt- und Nebenakzente über Velocity und Platzierung unterscheiden. Bei 808-Bass keine unnötige tiefe Zusatzschicht.

J – Minimalistisch und intim

Ziel: Aufmerksamkeit ohne Ablenkung. Einzelnes Holzgeräusch, Fingeranschlag, Atem oder Piano. Relative Betonung ungefähr +1–3 dB oder leicht verlängerte Note. Kurze Raumfahne und keine zusätzlichen Layer, sofern der vorhandene Klang genügt.

K – Verspielt und freundlich

Ziel: Neugier, Humor, leichte Überraschung. Marimba, Pizzicato, kurzer Sinus-Pluck oder dezenter Pitch-Bend. Dauer 80–300 ms, helle aber nicht scharfe Obertöne. Kleine rhythmische Verschiebungen und melodische Antworten einsetzen.

L – Dunkel und luxuriös

Ziel: Eleganz mit unterschwelliger Spannung. Tiefer weicher Pluck, gedämpftes Metall, leiser Raum. Attack 10–25 ms, Decay 150–350 ms, dunkler Hall 1–2 s. Obertöne kontrollieren, Dissonanz subtil halten und wenige gezielt gesetzte Akzente bevorzugen.

11. Praktisches LMMS-Beispiel

Projekt: 120 BPM, 4/4, vier Takte. Ziel: ein moderner, leicht luxuriöser Akzent mit präzisem Anschlag, warmem Körper und kurzer räumlicher Signatur. Als Beispielharmonie dient A-Moll, nicht als universeller Standard.

Spur

Instrument

Startkonfiguration

01 Körper

Triple Oscillator

Dreieck dominant, Sinus unterstützend, übrige Oszillatoren stumm

02 Anschlag

Triple Oscillator oder Sample

Noise oder kurzer Holzanschlag, 20–50 ms

03 Brillanz

SoundFont Player oder Sample

Glocke/Glas, leise, tonal passend

04 Fundament

Triple Oscillator

Sinus A2 = 110 Hz oder A1 = 55 Hz, optional

05 Raum

FX-Effekt auf geeignetem Mixerkanal

Kurzer Hall, Startwert 1 s

Körper: Note A4 (440 Hz bei Standardstimmung) auf 1, Achtelnote (250 ms), Attack 8 ms, Decay 180 ms, Sustain 10–20 %, Release 80 ms. Tiefpass als Ausgangspunkt 3,5 kHz, geringe Resonanz. Bei Instrumenten mit anderer Oktavnummerierung anhand der Frequenz kontrollieren.

Anschlag: Noise mit kurzer Hüllkurve, Attack 2 ms, Decay 30 ms, Sustain 0 %, Release 10 ms. Tiefen bei Bedarf mit Hochpass entfernen. Alternativ ein kurzes Sample mit passendem Anschlag.

Brillanz: A5 oder ein harmonisch passender Ton, etwa eine Quinte E5; Attack und Abklingzeit nach Instrument. Deutlich leiser als Körper mischen.

Fundament: A2 oder A1, Attack 5 ms, Decay 100 ms, Sustain 0 %, Release 40 ms. Nur hinzufügen, wenn die Begleitung genügend Platz lässt.

Mixer: Jede Schicht einem geeigneten FX-Kanal zuweisen; auf einen gemeinsamen Accent-Bus routen, sofern die konkrete LMMS-Konfiguration das unterstützt. Mit niedrigen Spurpegeln beginnen. Bei gleichzeitiger Wiedergabe keine digitalen Übersteuerungen zulassen.

Arrangement: Hauptakzent in Takt 1 und 3 auf Zählzeit 1, Nebenakzent in Takt 2 auf 2-und und in Takt 4 auf 4-und. Nebenakzente mit niedrigerer Velocity, weniger Layern oder kürzerem Ausklang umsetzen.

Bei einer reinen rhythmischen Betonung genügt die Anpassung der vorhandenen MIDI-Noten. Zusätzliche Instrumente nur für gewünschten Klangkontrast verwenden.

12. Automations- und Steuerparameter

Mögliche unabhängige Parameter:

- ACCENT_TARGET_BEAT: musikalische Zielposition.
- ACCENT_PRIORITY: Haupt-, Neben- oder Mikroakzent.
- ACCENT_VELOCITY: MIDI-Anschlagstärke, falls unterstützt.
- ACCENT_GAIN_DB: relative Pegelveränderung.
- ACCENT_ATTACK_MS, DECAY_MS, SUSTAIN_RATIO, RELEASE_MS: Hüllkurven.
- ACCENT_CUTOFF_HZ: Filterfrequenz.
- ACCENT_PITCH_SEMITONES: Tonhöhenveränderung.
- ACCENT_LAYER_MASK: Auswahl aktiver Klangschichten.
- ACCENT_PAN, ACCENT_REVERB_MIX: räumliche Gestaltung.
- ACCENT_CONTEXT_DUCK_DB, DUCK_MS: optionale Absenkung der Umgebung.

Der Agent muss die verfügbaren Instrumentenparameter und ihre Einheiten aus der tatsächlichen Schnittstelle ermitteln. Abstrakte Werte dürfen nicht ungeprüft in Projektdateien geschrieben werden. Insbesondere dB, lineare Verstärkung, normalisierte Regler und Prozentwerte sind nicht austauschbar.

Umrechnung für linearen Amplitudenfaktor: Faktor = 10^(dB/20). Beispiel: +3 dB entspricht etwa 1,413; −6 dB etwa 0,501.

13. Entscheidungsregeln für den Komponisten-Agenten

1. Musikalische Absicht ermitteln: Was soll hervorgehoben werden und warum?
2. Kontext analysieren: Tempo, Takt, Harmonie, Instrumente, vorhandene Dynamik und Zielereignis.
3. Bestehende Akzentmöglichkeiten nutzen, bevor zusätzliche Klangschichten angelegt werden.
4. Eine primäre Kontrastdimension auswählen; bei Bedarf eine zweite ergänzen.
5. Akzenthierarchie festlegen und Position, Dauer, Klangfarbe und Intensität daran ausrichten.
6. Bei tonalen Akzenten Harmonie und Register abgleichen.
7. Bei basslastigem Kontext Sub-Layer begrenzen; bei Gesang Platz im Präsenzbereich lassen.
8. Bei einem luxuriösen oder intimen Klang weiche Artikulation und kleine Kontraste bevorzugen.
9. Bei Action oder mechanischer Musik präzise Transienten verwenden, aber den Mix nicht durchgehend überlasten.
10. Bei wiederholten Akzenten Variationen einbauen, ohne deren Identität zu zerstören.
11. Einen kurzen musikalischen Ausschnitt mit und ohne Akzent rendern und vergleichen.
12. Unzureichende Betonung zuerst anhand des Kontrasts untersuchen, nicht automatisch lauter machen.

14. Qualitätskontrolle und Fehlerdiagnose

Fehlerbild

Mögliche Ursache

Korrektur

Accent kaum hörbar

Maskierung, fehlender Kontrast

Begleitung reduzieren, Klangfarbe oder Position ändern

Accent zu aggressiv

Zu heller Transient, hoher Pegel

Attack verlängern, Pegel oder Präsenz reduzieren

Klang wirkt plastisch

Zu starre Wiederholung, sterile Synthese

Natürliche Artikulation, subtile Variation, geeignete Samples

Bass wirkt schwammig

Überlagerung mit Kick/808

Sub kürzen, absenken oder entfernen

Rhythmus stolpert

Falsche Rasterposition, Sample-Vorlauf

Tatsächlichen Anschlag ausrichten

Hall verschluckt Details

Zu hoher Wet-Anteil

Hall reduzieren, Pre-Delay prüfen

Klicks oder Knackser

Ungeeignete Hüllkurve oder Schnitt

Kurze Fades, Startpunkt prüfen

Akzent verliert Wirkung

Zu häufige gleich starke Betonung

Hierarchie und Pausen herstellen

Mono verliert Körper

Phasenauslöschung

Layer und Stereo-Effekte überprüfen

Klang übersteuert

Summierung mehrerer Layer

Einzelpegel und Bus reduzieren

Abnahme: Zielzeitpunkt stimmt; gewünschter Kontrast ist hörbar; Tonhöhe passt; Haupt- und Nebenakzente sind unterscheidbar; keine unbeabsichtigten Klicks oder Übersteuerungen; genügend Headroom für den Gesamtmix; Mono-Wiedergabe bleibt sinnvoll; Projekt und Einzelspuren sind reproduzierbar.

Messen: Sample Peak und bei geeigneter Messung True Peak, zeitlicher Verlauf, Spektrum, Transientenposition, optional Stereo-Korrelation. Bei kurzen Einzelschlägen ist integrierte LUFS allein kein verlässliches Maß für wahrgenommene Akzentwirkung. Hörvergleich im musikalischen Kontext bleibt erforderlich.

15. Wissensspeicherung und kontrolliertes Lernen

Das allgemeine Klangwissen bleibt von der LMMS-Implementierung getrennt. Pro Versuch speichert NEXUS Rezept-ID, Version, Eingabewunsch, Tempo, Takt, Harmonie, Zielposition, Akzenttyp, Priorität, Dauer, Layer, Noten, Velocity, Hüllkurven, Filter, Effekte, Routing, Samples und deren Herkunft, verfügbare Zufalls-Seeds, Projektdatei, Render, Messwerte, menschliche Bewertung, Fehlerdiagnose und Änderungen.

Beispiel eines maschinenlesbaren Rezeptdatensatzes:

recipe_id: KR-0002
version: "1.0"
status: experimental
sound_type: accent
variant: modern_luxury
function: emphasis
primary_contrast: timbre
secondary_contrast: dynamics
tempo_bpm: 120
time_signature: "4/4"
key: A_minor
target:
  bar: 1
  beat: 1
  priority: primary
note: A4
note_frequency_hz: 440
note_duration_ms: 250
midi_velocity: 102
envelope:
  attack_ms: 8
  decay_ms: 180
  sustain_ratio: 0.15
  release_ms: 80
filter:
  type: lowpass
  cutoff_hz: 3500
layers:
  - tonal_body
  - short_transient
  - subtle_glass_detail
  - optional_sub
quality:
  clipping_allowed: false
  context_ab_comparison: required
  listening_validation: pending

Der Datensatz beschreibt eine beabsichtigte Konfiguration, keine verbindliche LMMS-Dateistruktur. Experimente getrennt von freigegebenen Rezepten halten. Erst nach überprüfter Verbesserung und dokumentierter Bewertung eine Variante übernehmen. Kein erfolgreiches Lernen allein aus dem Umstand ableiten, dass ein Render erzeugt wurde.

16. Produktionsziel und Freigabe

Der Agent soll Akzente aus vorhandenen Instrumenten, neu synthetisierten Klängen, Samples oder gezielten Arrangementänderungen erzeugen können. Er muss zwischen musikalischer Betonung und bloßer Lautstärke unterscheiden, die Wirkung an Tempo und Harmonie anpassen, verschiedene emotionale Varianten erzeugen und Ergebnisse im Kontext bewerten können.

Vorgesehene Ausgaben: bearbeitbares LMMS-Projekt, WAV-Gesamtklang, optionale Einzelspuren, MIDI-Daten für tonale und rhythmische Anteile, strukturierter Rezeptdatensatz und Prüfprotokoll. MIDI allein enthält keine vollständige Synthesizer- oder Effektkonfiguration.

Freigabe erst nach tatsächlichem Hörtest, technischem Exporttest und nachvollziehbarem Vergleich mit einer Referenz oder einer Variante ohne Akzent. Die hier definierten Parameter sind Startpunkte; ihre praktische Eignung muss in der vorhandenen NEXUS-/LMMS-Umgebung geprüft werden.