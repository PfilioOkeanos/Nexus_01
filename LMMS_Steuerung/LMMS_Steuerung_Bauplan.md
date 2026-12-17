
# NEXUS – MASTERPLAN LMMS-STEUERUNG 2.0

Stand: 07.12.2026
Projekt: OPENWEBUI TRAINING
System: NEXUS Music Studio
Status: Erweiterter Planungsentwurf
Bauphasen: 8
Arbeitspakete: 40

==================================================
01. PROJEKTZIEL
==================================================

NEXUS soll das vollständige technisch erschließbare
Potenzial von LMMS über OpenWebUI nutzbar machen.

Die bisherige Steuerung ermöglicht lediglich einen
begrenzten Teil der musikalischen Möglichkeiten.

Das System wird deshalb zu einer vollständigen
Musikproduktions- und Klangdesign-Oberfläche erweitert.

OpenWebUI bildet die zentrale Benutzeroberfläche.
LMMS arbeitet im Hintergrund als Musik-, Synthese-,
Arrangement-, Effekt- und Mixing-Engine.

Der Benutzer soll Musik erstellen können, ohne
umfangreiche Kenntnisse in Musiktheorie oder der
direkten Bedienung von LMMS besitzen zu müssen.

Die Steuerung erfolgt über:

- Deutsche Prompts
- Englische Prompts
- Interaktive Einstellungsfenster
- Schieberegler
- Drehregler
- Auswahlfelder
- Tickfelder
- Musikalische Vorschläge
- Grafische Editoren
- Audiovorschauen
- Kontextbezogene Folgeanweisungen

Alle Bedienungsmöglichkeiten greifen auf denselben
Projektzustand zu.

Prompts und manuelle Einstellungen dürfen sich nicht
gegenseitig überschreiben oder widersprechen.

Langfristig soll NEXUS vollständige Musikstücke,
eigene Instrumente, Soundeffekte und dynamische
Spielmusik erstellen können.


==================================================
02. BESTEHENDE TECHNISCHE GRUNDLAGE
==================================================

Die bereits vorhandenen Komponenten werden erweitert
und nicht ohne nachgewiesenen Grund ersetzt.

Bekannter Ausgangsstand:

- Musik-API auf Port 8770
- OpenWebUI-Musiksteuerung
- Studio-Steuerung
- Kompositionsplanung
- MIDI-Erstellung
- MIDI-Import in LMMS
- SoundFont-Integration
- GeneralUser GS SoundFont
- Projektleser
- Projektwriter
- LMMS-Renderer
- Instrumentrollen
- Grundlegende Mischfunktionen
- Vorhandene Python-Audiowerkzeuge

Bekannter Installationspfad:

E:\Musik_master\LMMS MUSIK PRODUCTION\LMMS\lmms.exe

Musik-Pipeline:

E:\AI Programms\Musik_Pipeline

Vorhandene Werkzeugumgebung:

E:\AI Programms\Musik_Pipeline\
03_Umgebungen\werkzeuge\Scripts\python.exe

Bereits vorhandene Audiowerkzeuge umfassen unter
anderem:

- NumPy
- librosa
- soundfile
- pretty_midi
- mido
- sounddevice
- pedalboard
- audio-separator
- FastAPI
- uvicorn

Der tatsächliche aktuelle Installationszustand
und Funktionsumfang werden in F01 überprüft.

Es dürfen keine parallelen, unnötig redundanten
Musik-Pipelines entstehen.


==================================================
03. ZENTRALE ENTWICKLUNGSREGELN
==================================================

01. Bestehende funktionierende Technik erhalten.
02. Keine unnötigen Neuimplementierungen.
03. Kostenlose und lokal nutzbare Lösungen bevorzugen.
04. Deutsch als primäre Bedienungssprache.
05. Englische Fachbegriffe ebenfalls unterstützen.
06. Alle wichtigen Funktionen per Prompt steuerbar.
07. Komplexe Einstellungen zusätzlich grafisch.
08. Keine erfundenen Plugin-Parameter verwenden.
09. Jede technische Funktion tatsächlich prüfen.
10. Änderungen nachvollziehbar protokollieren.
11. Projekte nicht ungefragt überschreiben.
12. Änderungen rückgängig machen können.
13. Hörbare Ergebnisse statt bloßer Erfolgsmeldungen.
14. Plugin-Unterstützung modular erweitern.
15. Keine unnötigen zusätzlichen Programme starten.
16. Automatische Prozessverwaltung über NEXUS.
17. Nutzerfreigaben bei destruktiven Änderungen.
18. Wiederverwendbare Klangbibliothek aufbauen.
19. APORIA-Spieleentwicklung berücksichtigen.
20. Nach jedem Arbeitspaket einen Abschlussbericht
    und technische Prüfnachweise erstellen.


==================================================
04. NEXUS MUSIC STUDIO – BENUTZEROBERFLÄCHE
==================================================

Innerhalb von OpenWebUI entsteht eine zentrale
Musikproduktionsoberfläche.

Diese besteht aus mehreren kompakten, separat
aufrufbaren Bedienungsfenstern.

Geplante Fenster:

UI01 – Projektübersicht
UI02 – Beat-Editor
UI03 – Piano-Roll
UI04 – Instrumentenauswahl
UI05 – Klangdesigner
UI06 – Synthesizer-Editor
UI07 – Sample-Editor
UI08 – Kompositionsassistent
UI09 – Song-Editor
UI10 – Automations-Editor
UI11 – Mixer
UI12 – Effekt-Editor
UI13 – Klangbibliothek
UI14 – Musikalischer Ideengeber
UI15 – Audioplayer
UI16 – Audioanalyse
UI17 – Aufnahme und Audioimport
UI18 – Exportverwaltung
UI19 – Versionsverwaltung
UI20 – Erweiterte Einstellungen

--------------------------------------------------
04.1 Allgemeine Bedienungsregeln
--------------------------------------------------

Die Fenster sollen:

- Direkt über OpenWebUI aufrufbar sein
- Über deutsche Prompts geöffnet werden können
- Möglichst wenig Platz im Chat beanspruchen
- Einklappbar sein
- Eigene Scrollbereiche besitzen
- Dynamisch auf den Projektzustand reagieren
- Werteänderungen zuverlässig übertragen
- Eine Vorschaufunktion enthalten
- Änderungen übernehmen oder verwerfen können
- Auf kleinen und großen Bildschirmen funktionieren
- Keine unnötigen externen Fenster öffnen

Die technische Integration erfolgt über die
tatsächlich verfügbaren und geprüften
Erweiterungsmöglichkeiten der OpenWebUI-Version.

Falls native Chat-Komponenten nicht ausreichen,
wird eine lokal bereitgestellte, sicher eingebettete
Studio-Oberfläche verwendet.

Es dürfen keine Browser-Sicherheitsmechanismen
pauschal deaktiviert werden.

--------------------------------------------------
04.2 Schnellansicht und Expertenansicht
--------------------------------------------------

Jedes größere Einstellungsfenster besitzt zwei
Bedienungsebenen.

SCHNELLANSICHT:

- Wichtigste Einstellungen
- Verständliche deutsche Bezeichnungen
- Musikalische Schnellregler
- Presets
- Vorschläge
- Direkte Hörprobe

EXPERTENANSICHT:

- Sämtliche geprüften Plugin-Parameter
- Konkrete Werte und Einheiten
- Modulationszuweisungen
- Automationsparameter
- Erweiterte Signalverarbeitung
- Technische Details
- Routing
- Export und Speicherung

Ein Schnellregler darf mehrere technische Parameter
gleichzeitig verändern, sofern die Zuordnung
dokumentiert und überprüft ist.

Beispiele:

- Härter
- Weicher
- Dunkler
- Heller
- Wärmer
- Aggressiver
- Bedrohlicher
- Räumlicher
- Metallischer
- Verzerrter
- Organischer
- Elektronischer
- Bewegter
- Ruhiger
- Kürzer
- Länger

Die tatsächlichen Parameteränderungen müssen in der
Expertenansicht sichtbar sein.


==================================================
05. PROJEKTÜBERSICHT
==================================================

Die Projektübersicht zeigt:

- Aktuellen Projektnamen
- Projektpfad
- Projektversion
- LMMS-Version
- Aktuellen Bearbeitungszustand
- Songlänge
- Anzahl der Takte
- Tempo
- Taktart
- Tonart, sofern bekannt
- Verwendete Instrumente
- Instrumentenspuren
- Pattern
- Audiospuren
- Mixerkanäle
- Effektketten
- Automationen
- Verwendete Samples
- Verwendete Presets
- Fehlende Dateien
- Nicht unterstützte Plugins
- Letzte Änderungen
- Letzte Vorschau
- Offene Aufträge

Funktionen:

- Neues Projekt
- Projekt öffnen
- Projekt analysieren
- Projekt speichern
- Projekt duplizieren
- Projektversion erstellen
- Projekt schließen
- Letzte Version wiederherstellen

Spuren, Pattern, Instrumente und Automationen
erhalten stabile interne NEXUS-Identitäten.

Gleichnamige Spuren müssen eindeutig unterschieden
werden können.


==================================================
06. BEAT-EDITOR / STEP-SEQUENZER
==================================================

Der Beat-Editor bildet eine der wichtigsten
Funktionen der ersten Ausbaustufe.

Er ermöglicht das direkte Setzen und Entfernen
musikalischer Schläge über Tickfelder.

Beispiel für ein 16-Step-Pattern:

            1---2---3---4---
Kick        X...X...X...X...
Snare       ....X.......X...
Hi-Hat      X.X.X.X.X.X.X.X.
Open Hat    ......X.......X.
Percussion  ...X.......X....
Bass        X.......X.......
Impact      ...............X

X = Aktiver Step
. = Inaktiver Step

--------------------------------------------------
06.1 Grundfunktionen
--------------------------------------------------

- Einzelne Steps aktivieren
- Einzelne Steps deaktivieren
- Mehrere Steps auswählen
- Steps verschieben
- Steps kopieren
- Steps duplizieren
- Steps löschen
- Pattern erstellen
- Pattern kopieren
- Pattern kombinieren
- Pattern benennen
- Pattern speichern
- Pattern aus Bibliothek laden
- Pattern verlängern
- Pattern verkürzen
- Pattern wiederholen

--------------------------------------------------
06.2 Rhythmische Einstellungen
--------------------------------------------------

- BPM
- Taktart
- Anzahl der Takte
- Rasterauflösung
- 8 Steps
- 16 Steps
- 32 Steps
- 64 Steps
- Erweiterbare Step-Anzahl
- Triolen
- Swing
- Humanisierung
- Anschlagstärke
- Mikrotiming
- Notenlänge
- Wiederholungen
- Akzente
- Pausen
- Rolls
- Beat-Fills
- Kontrollierte Zufallsvariationen
- Unterschiedliche rhythmische Zyklen

Rhythmische Eigenschaften ohne direkten LMMS-Regler
werden durch NEXUS in konkrete Notenpositionen,
Notenlängen und Anschlagstärken übersetzt.

Wahrscheinlichkeitsbasierte Steps werden, sofern
nicht nativ unterstützt, beim Erzeugen einer
Pattern-Variante ausgewertet.

Der verwendete Zufallsseed wird gespeichert.

--------------------------------------------------
06.3 Instrumentenspuren
--------------------------------------------------

Standardmäßig verfügbare Rollen:

- Kick
- Snare
- Clap
- Closed Hi-Hat
- Open Hi-Hat
- Cymbal
- Ride
- Crash
- Tom
- Percussion
- Shaker
- Tambourine
- Bass
- Synthesizer
- Impact
- Special FX

Eigene Instrumente können jederzeit ergänzt werden.

Pro Instrument:

- Instrument auswählen
- Sample auswählen
- Eigenen Klang erstellen
- Lautstärke
- Panorama
- Tonhöhe
- Anschlagstärke
- Mixerkanal
- Effekte
- Solo
- Mute

--------------------------------------------------
06.4 Beat-Vorschläge
--------------------------------------------------

NEXUS soll musikalische Beat-Vorschläge erzeugen.

Beispiele:

- Cinematic
- Industrial
- Ambient
- Techno
- House
- Drum and Bass
- Breakbeat
- Hip-Hop
- Trap
- Orchestral
- Tribal
- Horror
- Science-Fiction
- Experimental
- Battle Music
- Boss Music

NEXUS kann mehrere Beat-Varianten erstellen und
diese mit identischem Tempo vergleichen.

--------------------------------------------------
06.5 Beispielprompts
--------------------------------------------------

"Erstelle einen langsamen, bedrohlichen Beat."

"Setze die Kick auf Step 1, 5, 9 und 13."

"Entferne die Hi-Hat auf dem letzten Schlag."

"Füge alle vier Takte einen metallischen Fill ein."

"Mach den Beat unregelmäßiger."

"Erstelle drei Variationen dieses Beats."

"Verwende denselben Rhythmus mit anderen
Instrumenten."

--------------------------------------------------
06.6 Abnahme
--------------------------------------------------

Der Benutzer kann:

- Einen Beat per Prompt erstellen
- Das Tickfenster öffnen
- Einzelne Schläge verändern
- Ein anderes Instrument auswählen
- Eine Hörprobe erzeugen
- Das Pattern speichern
- Den Beat im LMMS-Projekt öffnen

Manuelle Änderungen und Promptänderungen müssen
denselben Pattern-Zustand verwenden.


==================================================
07. PIANO-ROLL UND NOTENBEARBEITUNG
==================================================

NEXUS erhält einen vollständigen grafischen
Noteneditor.

Dieser dient der Erstellung und Bearbeitung von:

- Melodien
- Basslines
- Akkorden
- Ostinatos
- Arpeggios
- Begleitstimmen
- Leitmotiven
- Harmonien
- Orchestralen Motiven

--------------------------------------------------
07.1 Notenfunktionen
--------------------------------------------------

- Noten setzen
- Noten entfernen
- Noten verschieben
- Noten verlängern
- Noten verkürzen
- Noten kopieren
- Noten duplizieren
- Mehrfachauswahl
- Transponieren
- Oktaven verändern
- Anschlagstärke bearbeiten
- Quantisierung
- Timing korrigieren
- Mikrotiming
- Noten humanisieren
- Melodien umkehren
- Melodien rückwärts anordnen
- Rhythmische Variationen
- Harmonische Variationen
- Tonhöhenverläufe, soweit unterstützt

--------------------------------------------------
07.2 Musiktheoretische Einstellungen
--------------------------------------------------

- Grundton
- Tonart
- Dur
- Moll
- Harmonisch Moll
- Melodisch Moll
- Pentatonik
- Chromatik
- Kirchentonarten
- Ganztonskalen
- Benutzerdefinierte Skalen

Optionale Hervorhebung:

- Tonleiterzugehörige Noten
- Akkordtöne
- Grundton
- Harmonische Spannung
- Noten außerhalb der gewählten Skala

Noten außerhalb der Tonart werden nicht grundsätzlich
als Fehler behandelt.

--------------------------------------------------
07.3 Akkord-Generator
--------------------------------------------------

Unterstützung für:

- Dur-Akkorde
- Moll-Akkorde
- Verminderte Akkorde
- Übermäßige Akkorde
- Sus2
- Sus4
- Septakkorde
- Nonakkorde
- Erweiterte Akkorde
- Akkordumkehrungen
- Akkordprogressionen
- Voice Leading

--------------------------------------------------
07.4 Ostinato-Generator
--------------------------------------------------

Einstellbar:

- Instrument
- Grundton
- Tonart
- Motivlänge
- Rhythmus
- Notenanzahl
- Oktavbereich
- Wiederholungsanzahl
- Akzentmuster
- Variationsstärke
- Harmonische Spannung
- Dynamik
- Artikulation
- Komplexitätsentwicklung

Beispiele:

"Erstelle ein tiefes Streicher-Ostinato."

"Mach das Motiv zunehmend bedrohlicher."

"Erzeuge ein Ostinato, das sich über acht
Takte immer weiter entwickelt."

--------------------------------------------------
07.5 Arpeggiator
--------------------------------------------------

- Aufsteigend
- Absteigend
- Auf- und absteigend
- Zufällig
- Benutzerdefinierte Reihenfolge
- Oktaverweiterung
- Notenlänge
- Gate
- Rhythmus
- Geschwindigkeit
- Anschlagstärke
- Variationsstärke

NEXUS kann Arpeggios entweder über native
Instrumentfunktionen oder als direkt editierbare
Notenfolge erzeugen.

--------------------------------------------------
07.6 MIDI-Verarbeitung
--------------------------------------------------

- MIDI importieren
- MIDI exportieren
- Instrumente zuweisen
- MIDI-Spuren trennen
- MIDI-Spuren zusammenführen
- Noten und Tempo übernehmen
- MIDI-Controller auswerten
- Unterstützte Controller übertragen
- Nicht unterstützte Inhalte melden

--------------------------------------------------
07.7 Abnahme
--------------------------------------------------

Eine mehrstimmige Melodie, eine Bassline,
eine Akkordfolge und ein Ostinato können erstellt,
bearbeitet, gespeichert und gerendert werden.


==================================================
08. INSTRUMENTENAUSWAHL
==================================================

Der Benutzer soll Instrumente auswählen können,
ohne deren technische Plugin-Namen kennen zu müssen.

Die Instrumentenbibliothek unterscheidet:

- Akustische Instrumente
- Orchestrale Instrumente
- Elektronische Instrumente
- Synthetische Instrumente
- Sample-Instrumente
- Eigene Instrumente
- Effekt-Instrumente

--------------------------------------------------
08.1 Instrumentenkategorien
--------------------------------------------------

TASTENINSTRUMENTE:

- Klavier
- E-Piano
- Orgel
- Cembalo
- Celesta

STREICHINSTRUMENTE:

- Violine
- Viola
- Cello
- Kontrabass
- Streicherensemble
- Synthetische Streicher

BLASINSTRUMENTE:

- Flöte
- Klarinette
- Oboe
- Fagott
- Trompete
- Posaune
- Horn
- Tuba

SAITENINSTRUMENTE:

- Akustische Gitarre
- Elektrische Gitarre
- Bassgitarre
- Harfe
- Zupfinstrumente

SCHLAGINSTRUMENTE:

- Schlagzeug
- Pauken
- Trommeln
- Glocken
- Xylophon
- Marimba
- Vibraphon
- Metallische Percussion

ELEKTRONISCHE INSTRUMENTE:

- Synth Bass
- Subbass
- Lead
- Pad
- Pluck
- Arp
- FM-Synth
- Acid Bass
- Chiptune
- Noise
- Drone

Die tatsächlich verfügbaren Instrumente hängen
von den vorhandenen Plugins, SoundFonts und
Samples ab.

--------------------------------------------------
08.2 Instrumentenbrowser
--------------------------------------------------

Jeder Instrumenteneintrag enthält:

- Name
- Kategorie
- Beschreibung
- Klangcharakter
- Verwendetes Plugin
- Preset
- Verfügbare Artikulationen
- Geeignete Einsatzbereiche
- Hörprobe
- Lizenzinformationen
- Technischen Unterstützungsstatus

Filter:

- Dunkel
- Hell
- Aggressiv
- Sanft
- Organisch
- Elektronisch
- Orchestral
- Cinematic
- Horror
- Science-Fiction
- Fantasy
- Experimentell

--------------------------------------------------
08.3 Instrumentenvorschläge
--------------------------------------------------

NEXUS analysiert den aktuellen musikalischen
Kontext und schlägt passende Instrumente vor.

Beispiel:

Benutzer:

"Welches Instrument würde hier noch passen?"

NEXUS berücksichtigt:

- Bereits vorhandene Instrumente
- Tonart
- Tempo
- Rhythmus
- Stimmung
- Frequenzverteilung
- Musikalische Funktion
- Verfügbare Instrumente

NEXUS bietet mehrere Alternativen mit kurzen
Erklärungen und optionalen Hörproben an.


==================================================
09. KLANGDESIGNER
==================================================

Der Klangdesigner ermöglicht die Erstellung
vollständig neuer Klänge.

Es sollen nicht nur bestehende Presets und
Samples verwendet werden.

NEXUS muss eigene Synthesizer-Konfigurationen,
Notenfolgen, Modulationen und Effektketten
entwickeln können.

--------------------------------------------------
09.1 Musikalische Klangtypen
--------------------------------------------------

- Riser
- Downlifter
- Sweep
- Whoosh
- Impact
- Braam
- Trailer-Hit
- Drone
- Dark Pad
- Ambient Pad
- Pluck
- Lead
- Subbass
- Reese Bass
- 808 Bass
- Acid Bass
- Pulsierender Bass
- Stinger
- Fanfare
- Chiptune
- Glitch
- Noise Texture
- Dissonante Klangfläche

--------------------------------------------------
09.2 Schlagzeugklänge
--------------------------------------------------

- Kick
- Snare
- Clap
- Closed Hi-Hat
- Open Hi-Hat
- Tom
- Cymbal
- Crash
- Elektronische Percussion
- Metallische Percussion
- Tieffrequenter Impuls
- Industrieller Schlag

--------------------------------------------------
09.3 Spiel-Soundeffekte
--------------------------------------------------

SCIENCE-FICTION:

- Laser
- Energiesignale
- Raumschiffgeräusche
- Elektronische Scanner
- Robotergeräusche
- Maschinen
- Energiemotoren
- Energieentladungen
- Technologische Interfaces

FANTASY:

- Zauber
- Magische Impulse
- Portale
- Beschwörungen
- Magische Atmosphären
- Energiefelder

HORROR:

- Unheimliche Drones
- Dissonante Klänge
- Verzerrte Texturen
- Herzschlag
- Spannungsklänge
- Bedrohliche Übergänge

NATUR:

- Wind
- Regen
- Donner
- Wasser
- Blätterrauschen
- Feuer
- Atmosphärische Naturklänge

INDUSTRIE:

- Motoren
- Metall
- Maschinen
- Hydraulik
- Mechanische Impulse
- Produktionsanlagen

Natürliche Geräusche werden in LMMS zunächst
synthetisch angenähert oder über vorhandene
Samples erzeugt.

Für realistische Tierlaute, Stimmen oder komplexe
Naturaufnahmen darf NEXUS spezialisierte vorhandene
Werkzeuge der Musik-Pipeline verwenden.

--------------------------------------------------
09.4 Schnellparameter
--------------------------------------------------

- Klangtyp
- Dauer
- Grundton
- Tonhöhenbereich
- Klangfarbe
- Härte
- Helligkeit
- Wärme
- Bedrohlichkeit
- Aggressivität
- Dichte
- Bewegung
- Räumlichkeit
- Verzerrung
- Dynamik
- Anschlag
- Ausklang
- Lautstärke
- Stereo-Breite

Die Schnellparameter werden über dokumentierte
Klangrezepte auf reale Synthesizer- und
Effektparameter abgebildet.

--------------------------------------------------
09.5 Riser-Generator
--------------------------------------------------

Einstellbar:

- Dauer in Sekunden oder Takten
- Grundton
- Starttonhöhe
- Zieltonhöhe
- Tonhöhenentwicklung
- Rauschanteil
- Lautstärkeentwicklung
- Filteröffnung
- Resonanz
- Modulation
- Intensität
- Stereobreite
- Hall
- Verzerrung
- Übergang zum Impact
- Ausklang

Beispiel:

"Erstelle einen düsteren Riser über acht Takte,
der langsam beginnt und am Ende extrem bedrohlich
und metallisch klingt."

NEXUS erstellt:

- Geeignetes Instrument
- Synthesizer-Konfiguration
- Noten oder Klangquellen
- Automationskurven
- Effektkette
- Hörprobe
- Bearbeitbares Preset beziehungsweise Klangprojekt

--------------------------------------------------
09.6 Impact-Generator
--------------------------------------------------

- Anschlag
- Tieffrequenter Anteil
- Mittelfrequenter Anteil
- Hochfrequenter Anteil
- Metallischer Anteil
- Rauschanteil
- Verzerrung
- Nachhall
- Ausklang
- Klangschichten
- Intensität

--------------------------------------------------
09.7 Drone- und Pad-Generator
--------------------------------------------------

- Grundton
- Harmonische Schichten
- Dissonanz
- Bewegung
- Modulation
- Klangdichte
- Dauer
- Stereo-Breite
- Textur
- Filterentwicklung
- Hall
- Loop-Fähigkeit

--------------------------------------------------
09.8 Klangvariationen
--------------------------------------------------

NEXUS kann zu einem vorhandenen Klang Varianten
erstellen, beispielsweise:

- Dunklere Variante
- Hellere Variante
- Härtere Variante
- Weichere Variante
- Längere Variante
- Kürzere Variante
- Aggressivere Variante
- Räumlichere Variante

Die Originalversion bleibt erhalten.

--------------------------------------------------
09.9 Abnahme
--------------------------------------------------

Mindestens folgende Klänge müssen ohne Rückgriff
auf ausschließlich fertige Audio-Samples selbst
synthetisiert werden können:

- Bass
- Kick
- Lead
- Riser
- Impact
- Drone
- Atmosphärischer Pad-Klang

Jeder Klang muss gespeichert, erneut geladen,
bearbeitet und gerendert werden können.


==================================================
10. SYNTHESIZER-STEUERUNG
==================================================

Die Synthesizer-Steuerung wird modular aufgebaut.

Jedes Instrument besitzt eine eigene geprüfte
Parameterdefinition.

--------------------------------------------------
10.1 Oszillatoren
--------------------------------------------------

Unterstützte Eigenschaften, soweit pluginabhängig
verfügbar:

- Anzahl der Oszillatoren
- Sinus
- Dreieck
- Sägezahn
- Rechteck
- Puls
- Rauschen
- Eigene Wellenformen
- Oktave
- Halbton
- Feinverstimmung
- Phase
- Pulsbreite
- Lautstärke
- Mischung
- Synchronisation
- Ringmodulation
- Frequenzmodulation
- Amplitudenmodulation
- Weitere pluginspezifische Modulationsarten

--------------------------------------------------
10.2 Hüllkurven
--------------------------------------------------

- Delay
- Attack
- Hold
- Decay
- Sustain
- Release
- Hüllkurvenintensität
- Hüllkurvenziel
- Lautstärke-Hüllkurve
- Filter-Hüllkurve
- Resonanz-Hüllkurve
- Tonhöhen-Hüllkurve, soweit unterstützt

Die Hüllkurve wird grafisch dargestellt.

--------------------------------------------------
10.3 Filter
--------------------------------------------------

- Tiefpass
- Hochpass
- Bandpass
- Bandsperre
- Weitere verfügbare Filtertypen
- Cutoff
- Resonanz
- Filtersteilheit, soweit unterstützt
- Filtermodulation
- Filter-Hüllkurve

--------------------------------------------------
10.4 LFO
--------------------------------------------------

- Geschwindigkeit
- Intensität
- Wellenform
- Phase
- Verzögerung
- Synchronisation
- Modulationsziel
- Mehrere LFOs, soweit unterstützt

--------------------------------------------------
10.5 Tonhöhe und Stimmen
--------------------------------------------------

- Pitch
- Pitch-Bend
- Portamento
- Glide
- Monophonie
- Polyphonie
- Unisono
- Stimmenanzahl
- Verstimmung
- Artikulation
- Anschlagsabhängigkeit

--------------------------------------------------
10.6 Instrumentenschichten
--------------------------------------------------

NEXUS kann komplexere Instrumente aus mehreren
einzelnen Klangerzeugern zusammensetzen.

Beispiele:

- Subbass und verzerrter Bass
- Streicher und synthetischer Pad
- Kick und metallischer Anschlag
- Rauschen und steigender Synthesizer
- Drone und dissonante Obertöne

Falls LMMS keine gemeinsame Instrumentenschicht
für den gewählten Anwendungsfall bereitstellt,
wird das Klanginstrument über synchronisierte
Einzelspuren umgesetzt.

Alle zugehörigen Spuren bleiben als logische
Instrumentengruppe in NEXUS adressierbar.


==================================================
11. PLUGIN-INTEGRATION
==================================================

Die vorhandenen LMMS-Instrumente werden vollständig
erfasst und schrittweise integriert.

--------------------------------------------------
11.1 Priorisierte Instrumente
--------------------------------------------------

PRIORITÄT 1:

- Triple Oscillator
- Kicker
- AudioFileProcessor
- Sf2Player

PRIORITÄT 2:

- Monstro
- ZynAddSubFx

PRIORITÄT 3:

- BitInvader
- FreeBoy
- NEScaline
- SID
- Organic
- Mallets
- LB302
- OpulenZ
- Watsyn
- Vibed

PRIORITÄT 4:

- VeSTige
- Kompatible externe VST-Instrumente
- Weitere lokal installierte Instrumente

Diese Liste beschreibt den vorgesehenen Umfang.

Welche Instrumente tatsächlich installiert,
kompatibel und vollständig steuerbar sind,
wird in der Bestandsaufnahme festgestellt.

--------------------------------------------------
11.2 Triple Oscillator
--------------------------------------------------

Verwendung:

- Bass
- Lead
- Riser
- Sweep
- Drone
- Elektronische Geräusche
- Synthesizer-Grundklänge

Der Triple Oscillator dient als erster vollständiger
Referenzadapter für die Synthese-Engine.

--------------------------------------------------
11.3 Monstro
--------------------------------------------------

Verwendung:

- Komplexere Modulation
- Experimentelle Klänge
- Aggressive Synthesizer
- Mehrschichtige elektronische Sounds

--------------------------------------------------
11.4 ZynAddSubFx
--------------------------------------------------

Verwendung:

- Atmosphärische Pads
- Orchestrale Klangflächen
- Komplexe Synthese
- Vielschichtige Instrumente

Zunächst werden vorhandene Presets unterstützt.

Eine tiefere Parametersteuerung erfolgt erst,
nachdem das interne Speicherformat zuverlässig
gelesen und geschrieben werden kann.

--------------------------------------------------
11.5 Sf2Player
--------------------------------------------------

Verwendung:

- Klavier
- Orchester
- Streicher
- Gitarren
- Blasinstrumente
- Schlagzeug
- Weitere SoundFont-Instrumente

Funktionen:

- SoundFont-Datei auswählen
- Bank auswählen
- Programm auswählen
- Instrument auswählen
- Lautstärke
- Panorama
- Tonhöhe
- Pluginabhängige Einstellungen
- Hörproben

--------------------------------------------------
11.6 Kicker
--------------------------------------------------

Verwendung:

- Elektronische Bassdrums
- Percussion
- Tieffrequente Impulse

--------------------------------------------------
11.7 AudioFileProcessor
--------------------------------------------------

Verwendung:

- Samples
- Drum-Samples
- Eigene Aufnahmen
- Soundeffekte
- Tonal spielbare Audiodateien


==================================================
12. SAMPLE-EDITOR
==================================================

Der Sample-Editor verwaltet und bearbeitet
vorhandene Audiodateien.

Funktionen:

- Sample importieren
- Wellenform anzeigen
- Sample anhören
- Startpunkt setzen
- Endpunkt setzen
- Sample trimmen
- Loop-Bereich festlegen
- Lautstärke verändern
- Fade-in
- Fade-out
- Rückwärtswiedergabe
- Tonhöhe verändern
- Normalisierung
- Stille entfernen
- Sample schneiden
- Sample duplizieren
- Sample kategorisieren
- Sample ersetzen
- Mono/Stereo-Konvertierung

Soweit Funktionen nicht direkt über LMMS
bereitgestellt werden, übernimmt die vorhandene
Python-Audio-Pipeline die Verarbeitung.

Das bearbeitete Sample wird anschließend in
LMMS eingebunden.

Originalaufnahmen bleiben unverändert erhalten.


==================================================
13. MUSIKALISCHER KOMPONIST
==================================================

NEXUS erhält eine eigenständige Kompositionsschicht.

Diese übersetzt musikalische Absichten in:

- Noten
- Akkorde
- Instrumente
- Rhythmus
- Dynamik
- Arrangement
- Modulation
- Effekte

--------------------------------------------------
13.1 Musikalische Grundparameter
--------------------------------------------------

- Stilrichtung
- Genre
- Stimmung
- Tempo
- Tonart
- Taktart
- Dauer
- Komplexität
- Instrumentierung
- Rhythmusdichte
- Harmonische Spannung
- Dynamik
- Melodische Entwicklung

--------------------------------------------------
13.2 Stimmungen
--------------------------------------------------

- Fröhlich
- Traurig
- Episch
- Bedrohlich
- Unheimlich
- Melancholisch
- Mystisch
- Ruhig
- Aggressiv
- Spannend
- Hoffnungsvoll
- Dystopisch
- Fremdartig
- Erhaben
- Romantisch
- Abenteuerlich

--------------------------------------------------
13.3 Musikalische Elemente
--------------------------------------------------

- Melodie
- Gegenmelodie
- Bassline
- Akkordfolge
- Ostinato
- Arpeggio
- Drone
- Pad
- Leitmotiv
- Intro
- Übergang
- Crescendo
- Decrescendo
- Riser
- Impact
- Stinger
- Rhythmus
- Percussion
- Fill
- Outro

--------------------------------------------------
13.4 Kompositionsvarianten
--------------------------------------------------

NEXUS kann:

- Ein bestehendes Motiv weiterentwickeln
- Neue Begleitstimmen erstellen
- Harmonien ergänzen
- Rhythmus variieren
- Instrumentierung verändern
- Musikalische Spannung steigern
- Komplexität erhöhen oder reduzieren
- Einen Abschnitt verlängern
- Einen Abschnitt verkürzen
- Ein Motiv in anderer Stimmung neu interpretieren

Die KI erzeugt strukturierte musikalische Daten.

Deterministische Werkzeuge übernehmen die
eigentliche Noten- und Projektbearbeitung.


==================================================
14. MUSIKALISCHER IDEENGEBER
==================================================

NEXUS soll aktiv musikalische Möglichkeiten
anbieten können.

Der Ideengeber wird als eigenständiges Fenster
in OpenWebUI verfügbar.

--------------------------------------------------
14.1 Kontextanalyse
--------------------------------------------------

NEXUS untersucht:

- Vorhandene Instrumente
- Vorhandene Melodien
- Rhythmus
- Tonart
- Tempo
- Arrangement
- Stimmungen
- Frequenzbereiche
- Musikalische Dynamik
- Vorhandene Effekte
- Fehlende musikalische Funktionen
- Wiederholungen
- Spannungsentwicklung

--------------------------------------------------
14.2 Vorschlagskategorien
--------------------------------------------------

- Passende Instrumente
- Ergänzende Melodien
- Gegenmelodien
- Ostinatos
- Arpeggios
- Harmonien
- Übergänge
- Riser
- Downlifter
- Impacts
- Rhythmusvariationen
- Atmosphären
- Soundeffekte
- Mixerverbesserungen
- Klangverbesserungen
- Dynamikverbesserungen

--------------------------------------------------
14.3 Vorschlagsfenster
--------------------------------------------------

Beispiel:

[ ] Tiefes Streicher-Ostinato
[ ] Subbass-Drone
[ ] Metallische Percussion
[ ] Dissonante Klangfläche
[ ] Langsamer Riser
[ ] Entfernter Herzschlag
[ ] Orchestraler Impact
[ ] Rückwärts abgespielter Hall

Jeder Vorschlag enthält:

- Beschreibung
- Musikalische Wirkung
- Geeignetes Instrument
- Vorgeschlagene Position
- Geschätzte Dauer
- Hörprobe, sofern erzeugt
- Auswahlfeld

Mehrere Vorschläge können gleichzeitig ausgewählt
und als gemeinsamer Auftrag vorbereitet werden.

--------------------------------------------------
14.4 Bedienungsregeln
--------------------------------------------------

Vorschläge werden nicht ungefragt dauerhaft in
das Projekt übernommen.

Der Benutzer kann:

- Vorschlag auswählen
- Vorschlag ablehnen
- Vorschlag anhören
- Andere Variante verlangen
- Parameter verändern
- Mehrere Vorschläge kombinieren


==================================================
15. SONG-EDITOR UND ARRANGEMENT
==================================================

NEXUS erhält eine grafische Songübersicht mit
Spuren, Takten und musikalischen Abschnitten.

--------------------------------------------------
15.1 Songabschnitte
--------------------------------------------------

- Intro
- Strophe
- Refrain
- Bridge
- Break
- Aufbau
- Höhepunkt
- Drop
- Übergang
- Outro
- Benutzerdefinierte Abschnitte

--------------------------------------------------
15.2 Spurenverwaltung
--------------------------------------------------

- Spur erstellen
- Spur entfernen
- Spur duplizieren
- Spur umbenennen
- Spur verschieben
- Spur gruppieren
- Spur stummschalten
- Spur solo abspielen
- Instrument wechseln
- Mixerkanal zuweisen
- Spuren logisch organisieren

--------------------------------------------------
15.3 Pattern- und Clip-Verwaltung
--------------------------------------------------

- Pattern platzieren
- Pattern verschieben
- Pattern kopieren
- Pattern wiederholen
- Pattern verlängern
- Pattern kürzen
- Pattern aufteilen
- Clips importieren
- Clips positionieren
- Übergänge erstellen
- Musikalische Abschnitte wiederverwenden

--------------------------------------------------
15.4 Zeitsteuerung
--------------------------------------------------

- Taktposition
- Beatposition
- Step-Position
- Sekunden
- Millisekunden
- Loop-Bereich
- Marker
- Tempoverläufe
- Taktartänderungen, soweit unterstützt
- Zeitliche Ausrichtung
- Automatische Synchronisierung

--------------------------------------------------
15.5 Kontextbezogene Bearbeitung
--------------------------------------------------

Beispielprompt:

"Füge nach jedem vierten Takt ein Wolfsgeheul
ein, ohne den vorhandenen Beat zu verändern."

NEXUS muss:

1. Vorhandenes Arrangement analysieren.
2. Betroffene Taktpositionen bestimmen.
3. Geeigneten Klang erzeugen oder auswählen.
4. Eine separate Effektspur anlegen.
5. Klang an den richtigen Positionen einfügen.
6. Das bestehende Arrangement erhalten.
7. Eine Hörprobe erstellen.
8. Die Änderungen anzeigen.

--------------------------------------------------
15.6 Abnahme
--------------------------------------------------

Ein mindestens 32-taktiges Musikstück mit mehreren
Spuren, Pattern, Übergängen, Effekten und
Automationen kann vollständig erstellt und
bearbeitet werden.


==================================================
16. AUTOMATIONS-EDITOR
==================================================

Der Automations-Editor ermöglicht zeitliche
Veränderungen musikalischer Parameter.

--------------------------------------------------
16.1 Automationsziele
--------------------------------------------------

- Lautstärke
- Panorama
- Tonhöhe
- Filterfrequenz
- Resonanz
- Effektanteil
- Hall
- Delay
- Verzerrung
- LFO-Geschwindigkeit
- LFO-Intensität
- Oszillator-Lautstärke
- Tempo
- Mixerparameter
- Weitere geprüfte Plugin-Parameter

--------------------------------------------------
16.2 Kurventypen
--------------------------------------------------

- Linear
- Exponentiell
- Logarithmisch
- Sinusförmig
- Stufenförmig
- Pulsierend
- Dreieck
- Sägezahn
- Kontrollierter Zufall
- Benutzerdefiniert

Nicht direkt unterstützte Kurven werden durch
geeignete Automationspunkte angenähert.

--------------------------------------------------
16.3 Grafischer Kurveneditor
--------------------------------------------------

Funktionen:

- Automationsziel auswählen
- Startwert setzen
- Endwert setzen
- Kontrollpunkte hinzufügen
- Kontrollpunkte entfernen
- Kontrollpunkte verschieben
- Zeitbereich auswählen
- Kurve invertieren
- Kurve wiederholen
- Kurve skalieren
- Kurve kopieren
- Kurve speichern
- Kurve aus Bibliothek laden
- Automationsintensität verändern

--------------------------------------------------
16.4 Beispielprompts
--------------------------------------------------

"Öffne den Tiefpass langsam über acht Takte."

"Lass den Bass während des Refrains pulsieren."

"Erhöhe die Tonhöhe bis zum Impact."

"Lass den Hall am Ende immer stärker werden."

"Bewege den Klang langsam von links nach rechts."

--------------------------------------------------
16.5 Abnahme
--------------------------------------------------

Eine Automationskurve kann per Prompt und
anschließend grafisch bearbeitet werden.

Die Automation muss nach dem Öffnen des Projekts
in LMMS erhalten bleiben und beim Rendering
hörbar wirksam sein.


==================================================
17. MIXER UND SIGNALROUTING
==================================================

NEXUS erhält einen vollständigen Mixer-Editor
für die technisch unterstützten LMMS-Funktionen.

--------------------------------------------------
17.1 Kanalverwaltung
--------------------------------------------------

- Mixerkanal erstellen
- Mixerkanal entfernen
- Mixerkanal umbenennen
- Instrument zuweisen
- Lautstärke
- Panorama
- Mute
- Solo
- Signalpegel
- Kanalgruppen
- Signalrouting
- Send-Effekte
- Effektketten
- Masterkanal

Gruppen und Send-Funktionen werden entsprechend
der tatsächlich vorhandenen Routing-Möglichkeiten
von LMMS umgesetzt.

--------------------------------------------------
17.2 Grafische Mixeransicht
--------------------------------------------------

Jeder Kanal zeigt:

- Kanalname
- Instrumente
- Lautstärkeregler
- Panorama
- Mute
- Solo
- Effektliste
- Routing
- Pegelanzeige

Echtzeitpegel werden nur angezeigt, wenn dafür
eine echte Live-Audio-Anbindung besteht.

Andernfalls wird der Pegel aus der letzten
gerenderten Vorschau dargestellt und entsprechend
gekennzeichnet.

--------------------------------------------------
17.3 Mischvorschläge
--------------------------------------------------

NEXUS kann:

- Zu laute Spuren erkennen
- Frequenzüberschneidungen untersuchen
- Bass und Kick aufeinander abstimmen
- Lautstärkeverhältnisse vorschlagen
- Räumliche Verteilung vorschlagen
- Dynamikprobleme erkennen
- Übersteuerungen erkennen

Vorschläge werden zunächst als Änderungen
vorbereitet und nicht ungefragt übernommen.


==================================================
18. EFFEKT-EDITOR
==================================================

Die Effektsteuerung umfasst sämtliche lokal
verfügbaren und geprüften Effekt-Plugins.

--------------------------------------------------
18.1 Effektkategorien
--------------------------------------------------

- Equalizer
- Tiefpassfilter
- Hochpassfilter
- Bandpassfilter
- Kompressor
- Limiter
- Noise Gate
- Reverb
- Delay
- Chorus
- Flanger
- Phaser
- Distortion
- Saturation
- Bitcrusher
- Stereo Enhancer
- Transient Shaper
- Sidechain-Kompression
- Weitere kompatible Effekte

Nicht verfügbare Effekte werden nicht als
funktionierende Regler angeboten.

Externe Audioverarbeitung darf verwendet werden,
muss aber eindeutig als solche gekennzeichnet sein.

--------------------------------------------------
18.2 Equalizer
--------------------------------------------------

- Frequenz
- Gain
- Q-Faktor
- Filtertyp
- Low Cut
- High Cut
- Low Shelf
- High Shelf
- Bell Filter
- Frequenzband aktivieren
- Frequenzband deaktivieren

--------------------------------------------------
18.3 Kompressor
--------------------------------------------------

- Threshold
- Ratio
- Attack
- Release
- Makeup Gain
- Knee, soweit verfügbar
- Sidechain, soweit verfügbar

--------------------------------------------------
18.4 Reverb
--------------------------------------------------

- Raumgröße
- Decay
- Pre-Delay
- Damping
- Dry
- Wet
- Stereo-Breite, soweit verfügbar

--------------------------------------------------
18.5 Delay
--------------------------------------------------

- Delay-Zeit
- Feedback
- Dry/Wet
- Tempo-Synchronisation
- Stereo-Delay
- Filterung, soweit verfügbar

--------------------------------------------------
18.6 Effektketten
--------------------------------------------------

- Effekte hinzufügen
- Effekte entfernen
- Reihenfolge verändern
- Effekt aktivieren
- Effekt deaktivieren
- Bypass
- Parameter verändern
- Effektketten kopieren
- Effektketten speichern
- Effektketten laden

Beispiel:

"Mach den Bass härter, mit kurzer Hüllkurve,
leichter Sättigung und weniger tiefem Hall."

NEXUS erstellt eine konkrete Änderungsliste mit:

- Zielspur
- Betroffenem Instrument
- Alter Konfiguration
- Neuer Konfiguration
- Begründung
- Audiovorschau


==================================================
19. MUSIKALISCHE WISSENSBIBLIOTHEK
==================================================

NEXUS benötigt eine eigene, erweiterbare
Wissensgrundlage für Musikproduktion.

--------------------------------------------------
19.1 Wissensbereiche
--------------------------------------------------

W01 – Grundlagen der Musiktheorie
W02 – Rhythmus
W03 – Taktarten
W04 – Tonarten
W05 – Tonleitern
W06 – Akkorde
W07 – Harmonien
W08 – Melodiebildung
W09 – Basslines
W10 – Ostinatos
W11 – Arpeggios
W12 – Komposition
W13 – Arrangement
W14 – Instrumentenkunde
W15 – Orchestrierung
W16 – Synthese
W17 – Oszillatoren
W18 – Hüllkurven
W19 – Filter
W20 – Modulation
W21 – Klangdesign
W22 – Riser
W23 – Impact
W24 – Drones
W25 – Atmosphären
W26 – Soundeffekte
W27 – Mixing
W28 – Mastering
W29 – Audioanalyse
W30 – Dynamische Spielmusik
W31 – LMMS-Instrumente
W32 – LMMS-Effekte
W33 – LMMS-Projektstruktur
W34 – Plugin-Parameter
W35 – Musikalische Fachbegriffe
W36 – Deutsche Synonyme
W37 – Genre-Wissen
W38 – Emotionale Klanggestaltung
W39 – Sample-Verarbeitung
W40 – Audioexport

--------------------------------------------------
19.2 Fachbegriffe
--------------------------------------------------

Beispiele:

Ostinato:
Wiederkehrendes musikalisches Motiv.

Arpeggio:
Nacheinander gespielte Akkordtöne.

Riser:
Ansteigender Spannungsklang.

Downlifter:
Abfallender Übergangsklang.

Drone:
Langanhaltender Grundklang.

Stinger:
Kurzer musikalischer Akzent.

Braam:
Gewaltiger, meist tiefer Cinematic-Klang.

Leitmotiv:
Wiederkehrendes musikalisches Erkennungsthema.

Countermelody:
Ergänzende Gegenmelodie.

Crescendo:
Zunehmende Lautstärke.

Glissando:
Gleitender Tonhöhenwechsel.

Dissonanz:
Spannungsreiche Tonkombination.

Fill:
Kurzer rhythmischer Übergang.

--------------------------------------------------
19.3 Deutsche Klangbeschreibungen
--------------------------------------------------

NEXUS muss freie deutsche Klangbeschreibungen
verstehen und in technische Möglichkeiten
übersetzen können.

Beispiele:

"Dunkler":
Mögliche Absenkung hoher Frequenzen,
Tiefpassfilter, dunklere Klangquelle.

"Härter":
Mögliche stärkere Transienten, kürzere Hüllkurve,
Verzerrung oder Sättigung.

"Räumlicher":
Mögliche Hall-, Delay- oder Panoramaänderungen.

"Bedrohlicher":
Mögliche tiefere Register, Dissonanzen,
langsame Modulation oder düstere Klangfarben.

Die Zuordnungen sind kontextabhängig.

Es darf keine starre Einheitslösung für alle
Instrumente verwendet werden.

--------------------------------------------------
19.4 Wissensaktualisierung
--------------------------------------------------

Die Wissensbibliothek wird mit dem vorhandenen
OpenWebUI-Knowledge-System beziehungsweise der
NEXUS-Wissensverwaltung verbunden.

Neue Erkenntnisse aus technischen Tests können
als geprüfte Wissenseinträge übernommen werden.

Ungeprüfte KI-Ausgaben gelten nicht automatisch
als bestätigtes technisches Wissen.


==================================================
20. KLANGBIBLIOTHEK
==================================================

NEXUS erhält eine zentrale wiederverwendbare
Bibliothek für musikalische Inhalte.

--------------------------------------------------
20.1 Kategorien
--------------------------------------------------

- Drums
- Percussion
- Bass
- Synthesizer
- Orchester
- Streicher
- Blasinstrumente
- Cinematic
- Riser
- Downlifter
- Impact
- Braam
- Ostinato
- Arpeggio
- Drone
- Atmosphäre
- Science-Fiction
- Horror
- Fantasy
- Natur
- Maschinen
- Roboter
- Eigene Instrumente
- Eigene Samples
- Eigene Effektketten
- Eigene Beat-Patterns
- Eigene Automationen
- Vollständige Musikabschnitte
- Vollständige Musikstücke

--------------------------------------------------
20.2 Metadaten
--------------------------------------------------

Jeder Bibliothekseintrag enthält:

- Eindeutige ID
- Name
- Kategorie
- Beschreibung
- Tags
- Erstellungsdatum
- Änderungsdatum
- Versionsnummer
- Ursprünglichen Prompt
- Verwendete Plugins
- Plugin-Versionen
- Parameterwerte
- Noteninformationen
- BPM, sofern relevant
- Tonart, sofern relevant
- Dauer
- Audioformat
- Hörprobe
- Quelldateien
- Abhängigkeiten
- Lizenzinformationen
- Prüfergebnisse
- Freigabestatus

--------------------------------------------------
20.3 Inhaltstypen
--------------------------------------------------

1. Gerenderte Audiodatei
2. Bearbeitbares Synthesizer-Preset
3. Instrumentengruppe
4. MIDI-Pattern
5. Beat-Pattern
6. Effektkette
7. Automationskurve
8. Musikabschnitt
9. Vollständiges LMMS-Projekt

Die Inhaltstypen dürfen nicht miteinander
verwechselt werden.

--------------------------------------------------
20.4 Suchfunktionen
--------------------------------------------------

- Name
- Kategorie
- Stimmung
- Instrument
- Genre
- Klangcharakter
- Dauer
- BPM
- Tonart
- Erstellungsdatum
- Ähnlichkeit
- Projektzugehörigkeit

Beispielprompt:

"Benutze den Riser, den wir gestern erstellt
haben, aber mache ihn doppelt so lang."


==================================================
21. AUDIOVORSCHAU UND A/B-VERGLEICH
==================================================

Jede relevante Änderung soll hörbar überprüft
werden können.

--------------------------------------------------
21.1 Audioplayer
--------------------------------------------------

- Wiedergabe
- Pause
- Stopp
- Lautstärke
- Zeitposition
- Fortschrittsanzeige
- Loop
- Abschnittsauswahl
- Wellenform
- Vergleich mehrerer Varianten

--------------------------------------------------
21.2 Vorschautypen
--------------------------------------------------

- Einzelnes Instrument
- Einzelner Klang
- Beat
- Melodie
- Pattern
- Taktbereich
- Einzelne Spur
- Effektkette
- Gesamtes Arrangement
- Mastermix

--------------------------------------------------
21.3 A/B-Vergleich
--------------------------------------------------

A = Ausgangsversion
B = Bearbeitete Version

Beide Varianten verwenden nach Möglichkeit:

- Identische Noten
- Identisches Tempo
- Identischen Taktbereich
- Vergleichbare Lautheit
- Identische Render-Einstellungen

Originalpegel und lautheitsangepasster Vergleich
werden getrennt angeboten.

Dadurch soll nicht automatisch die lautere
Version als bessere Version erscheinen.

--------------------------------------------------
21.4 Freigabe
--------------------------------------------------

Nach einer Vorschau kann der Benutzer:

- Übernehmen
- Verwerfen
- Weitere Variante erstellen
- Werte verändern
- Klang speichern
- Original wiederherstellen

--------------------------------------------------
21.5 Technische Vorschau
--------------------------------------------------

Die Vorschau verwendet zunächst den vorhandenen
LMMS-Renderer.

Eine echte verzögerungsarme Live-Vorschau ist ein
erweitertes Ziel.

Falls Rendering erforderlich ist, zeigt NEXUS
den tatsächlichen Renderstatus.

Eine vorberechnete Hörprobe darf nicht als
echte Echtzeitsteuerung bezeichnet werden.


==================================================
22. AUDIOANALYSE
==================================================

NEXUS soll erzeugte Musik und Soundeffekte
technisch untersuchen können.

Vorhandene Audiowerkzeuge werden wiederverwendet.

--------------------------------------------------
22.1 Analysefunktionen
--------------------------------------------------

- Wellenform
- Frequenzspektrum
- Spektrogramm
- Peak-Pegel
- True Peak, falls messbar
- RMS
- LUFS
- Dynamik
- Transienten
- Stereo-Breite
- Phasenbeziehungen
- Stille
- Übersteuerungen
- Gleichspannungsanteil
- Dauer
- Sample-Rate
- Kanalanzahl
- Tempoabschätzung
- Tonartabschätzung
- Loop-Übergänge
- Frequenzüberschneidungen

--------------------------------------------------
22.2 Fehlererkennung
--------------------------------------------------

NEXUS erkennt beziehungsweise untersucht:

- Stille Renderings
- Beschädigte Audiodateien
- Fehlende Audiodateien
- Fehlende Samples
- Fehlende Plugins
- Übersteuerungen
- Auffällige Pegelsprünge
- Fehlerhafte Loop-Übergänge
- Ungewöhnliche Renderabbrüche
- Fehlerhafte Projektdaten

--------------------------------------------------
22.3 Verbesserungsvorschläge
--------------------------------------------------

- Lautstärke anpassen
- Frequenzkonflikte reduzieren
- Dynamik verbessern
- Bass kontrollieren
- Übersteuerungen reduzieren
- Räumlichkeit anpassen
- Übergänge verbessern
- Loop-Grenzen verbessern
- Instrumente anders verteilen

Messbare technische Probleme und subjektive
musikalische Empfehlungen werden getrennt
dargestellt.


==================================================
23. AUFNAHME UND EXTERNE AUDIOVERARBEITUNG
==================================================

NEXUS soll vorhandene Aufnahme- und
Audiobearbeitungsfunktionen nutzen können.

Funktionen:

- Mikrofon auswählen
- Aufnahme starten
- Aufnahme stoppen
- Aufnahme anhören
- Aufnahme speichern
- Aufnahme schneiden
- Aufnahme normalisieren
- Aufnahme importieren
- Aufnahme als Sample verwenden

Zusätzliche Programme und Module werden nur bei
Bedarf eingesetzt.

Beispiele:

- Applio für Voice Conversion
- Vorhandene TTS-Werkzeuge
- Audacity für geeignete Audiobearbeitung
- Python-Audiowerkzeuge
- Vorhandene Musikgenerierungsmodelle

Die LMMS-Steuerung soll diese Werkzeuge nicht
unnötig ersetzen.

LMMS bleibt auf Komposition, Synthese,
Arrangement, Effekte und Mixing spezialisiert.


==================================================
24. TECHNISCHE SYSTEMARCHITEKTUR
==================================================

Systemübersicht:

OPENWEBUI
    |
NEXUS MUSIC STUDIO
    |
MUSIKALISCHE AUFTRAGSVERARBEITUNG
    |
MUSIK-API – PORT 8770
    |
    +-- Project State Manager
    +-- Beat Engine
    +-- Composition Engine
    +-- Instrument Engine
    +-- Synthesis Engine
    +-- Plugin Registry
    +-- Sample Engine
    +-- Arrangement Engine
    +-- Automation Engine
    +-- Mixer Engine
    +-- Effects Engine
    +-- Audio Analysis Engine
    +-- Preview Engine
    +-- Sound Library Manager
    +-- Export Engine
    +-- Version Manager
    +-- Process Manager
    |
LMMS ADAPTER
    |
LMMS
    |
AUDIORENDERING UND PROJEKTSPEICHERUNG

--------------------------------------------------
24.1 Verantwortlichkeiten
--------------------------------------------------

OPENWEBUI:

- Benutzerkommunikation
- Deutsche Prompts
- Interaktive Fenster
- Vorschläge
- Freigaben
- Audiovorschau

NEXUS:

- Absichtserkennung
- Kontextverwaltung
- Musikwissen
- Auftragsplanung
- Werkzeugauswahl
- Ergebnisdarstellung

MUSIK-API:

- Strukturierte Werkzeugaufrufe
- Eingabevalidierung
- Zustandsverwaltung
- Auftragsverwaltung
- Sicherheit
- Protokollierung

LMMS-ADAPTER:

- Projekt lesen
- Projekt bearbeiten
- Projekt speichern
- Instrumente konfigurieren
- Automationen erstellen
- Rendering ausführen

AUDIO-PIPELINE:

- Analyse
- Audioverarbeitung
- Formatkonvertierung
- Vorschau
- Export


==================================================
25. MUSIK-API UND WERKZEUGE
==================================================

Die folgenden Funktionsnamen sind geplante
Schnittstellen.

Vorhandene gleichwertige Funktionen werden
wiederverwendet.

--------------------------------------------------
25.1 Projektwerkzeuge
--------------------------------------------------

get_project_state
create_project
open_project
save_project
duplicate_project
validate_project
list_tracks
get_track
create_track
update_track
delete_track
duplicate_track
get_capabilities

--------------------------------------------------
25.2 Plugin-Werkzeuge
--------------------------------------------------

list_instruments
list_effects
get_plugin_schema
get_plugin_parameters
update_plugin_parameters
list_presets
load_preset
save_preset
validate_plugin
test_plugin_render

--------------------------------------------------
25.3 Beat-Werkzeuge
--------------------------------------------------

create_beat
update_beat_step
delete_beat_step
set_step_velocity
set_step_timing
set_step_length
duplicate_pattern
generate_beat_variation
apply_swing
humanize_pattern
create_fill
save_beat_pattern

--------------------------------------------------
25.4 Kompositionswerkzeuge
--------------------------------------------------

create_melody
create_chords
create_bassline
create_ostinato
create_arpeggio
create_countermelody
edit_notes
transpose_notes
quantize_notes
humanize_notes
harmonize_melody
generate_music_variation
import_midi
export_midi

--------------------------------------------------
25.5 Klangdesign-Werkzeuge
--------------------------------------------------

create_sound
create_instrument
create_riser
create_downlifter
create_impact
create_braam
create_drone
create_pad
create_lead
create_bass
create_drum_sound
create_noise_texture
generate_sound_variation
layer_instruments

--------------------------------------------------
25.6 Sample-Werkzeuge
--------------------------------------------------

import_sample
analyze_sample
trim_sample
reverse_sample
normalize_sample
create_sample_loop
pitch_sample
convert_sample
assign_sample

--------------------------------------------------
25.7 Arrangement-Werkzeuge
--------------------------------------------------

arrange_song
create_song_section
move_pattern
place_pattern
repeat_pattern
place_audio_clip
create_transition
insert_sound_effect
set_tempo
set_time_signature

--------------------------------------------------
25.8 Automations-Werkzeuge
--------------------------------------------------

create_automation
update_automation
delete_automation
set_automation_points
generate_automation_curve
assign_automation_target
save_automation_preset

--------------------------------------------------
25.9 Mixer-Werkzeuge
--------------------------------------------------

create_mixer_channel
update_mixer_channel
route_mixer_channel
set_channel_volume
set_channel_pan
set_channel_mute
set_channel_solo
add_effect
update_effect
remove_effect
reorder_effects
bypass_effect
save_effect_chain

--------------------------------------------------
25.10 Analyse- und Vorschauwerkzeuge
--------------------------------------------------

analyze_audio
analyze_mix
analyze_spectrum
detect_clipping
detect_silence
analyze_loop
render_preview
render_track
render_pattern
compare_versions
suggest_mix_improvements
suggest_music_elements
suggest_instruments
suggest_sound_design

--------------------------------------------------
25.11 Bibliothekswerkzeuge
--------------------------------------------------

search_sound_library
save_sound
save_instrument
save_pattern
save_effect_chain
save_automation
load_library_item
update_library_metadata
create_library_variation

--------------------------------------------------
25.12 Verwaltungswerkzeuge
--------------------------------------------------

create_project_version
list_project_versions
restore_project_version
undo_change
redo_change
get_job_status
cancel_job
retry_job
approve_change
reject_change
export_project
export_audio
export_stems

--------------------------------------------------
25.13 API-Regeln
--------------------------------------------------

Alle Werkzeuge erhalten:

- Eindeutigen Namen
- Dokumentierte Beschreibung
- Festes Eingabeschema
- Festes Ausgabeschema
- Parametervalidierung
- Fehlercodes
- Berechtigungsprüfung
- Zustandsprüfung
- Protokollierung

Die KI darf keine beliebigen, nicht geprüften
Systembefehle oder Plugin-Parameter ausführen.

Schreibende Aufträge enthalten mindestens:

- Projekt-ID
- Erwartete Projektversion
- Zielobjekt-ID
- Operation
- Parameter
- Auftrags-ID

Doppelte Auftragsübermittlungen dürfen nicht
unbeabsichtigt doppelte Änderungen verursachen.


==================================================
26. GENERISCHE PLUGIN-REGISTRY
==================================================

Die Plugin-Registry ist eine zentrale Grundlage
für die vollständige LMMS-Integration.

Sie verhindert, dass alle Plugins einzeln
vollständig in die Benutzeroberfläche
einprogrammiert werden müssen.

--------------------------------------------------
26.1 Plugin-Metadaten
--------------------------------------------------

- Plugin-ID
- Anzeigename
- Plugin-Typ
- Version
- Hersteller
- Installationspfad
- Unterstützte Funktionen
- Unterstützte Presets
- Dateiformat
- Abhängigkeiten
- Prüfergebnisse
- Kompatibilitätsstatus

--------------------------------------------------
26.2 Parameter-Metadaten
--------------------------------------------------

- Eindeutige Parameter-ID
- Interne Kennung
- Anzeigename
- Deutsche Bezeichnung
- Beschreibung
- Datentyp
- Einheit
- Minimalwert
- Maximalwert
- Standardwert
- Schrittweite
- Auswahlmöglichkeiten
- Logarithmische oder lineare Skalierung
- Speicherformat
- Automatisierbarkeit
- Lesbarkeit
- Schreibbarkeit
- Renderfähigkeit
- Deutsche Synonyme
- Englische Synonyme
- Abhängigkeiten
- Validierungsregeln
- Empfohlenes UI-Element

--------------------------------------------------
26.3 UI-Generierung
--------------------------------------------------

Aus der Plugin-Registry werden automatisch
geeignete Bedienelemente erzeugt:

- Slider
- Drehregler
- Zahlenfelder
- Checkboxen
- Auswahlmenüs
- Wellenformauswahl
- Hüllkurven
- Automationskurven
- Presetauswahl

--------------------------------------------------
26.4 Unterstützungsstatus
--------------------------------------------------

STUFE 0 – UNBEKANNT

Plugin wurde erkannt, aber noch nicht untersucht.

STUFE 1 – LESBAR

Plugin-Zustand kann zuverlässig gelesen werden.

STUFE 2 – SCHREIBBAR

Geprüfte Parameter können verändert werden.

STUFE 3 – RENDERFÄHIG

Geänderte Konfiguration erzeugt gültiges Audio.

STUFE 4 – AUTOMATISIERBAR

Geprüfte Parameter können automatisiert werden.

STUFE 5 – VOLLSTÄNDIG INTEGRIERT

Alle für den Adapter definierten und technisch
erschließbaren Funktionen sind geprüft.

Nicht getestete Parameter bleiben gesperrt.

--------------------------------------------------
26.5 Plugin-Prüfverfahren
--------------------------------------------------

1. Referenzprojekt erzeugen.
2. Plugin mit Standardwerten speichern.
3. Einzelnen Parameter manuell verändern.
4. Projektdateien vergleichen.
5. Interne Kennung feststellen.
6. Datentyp feststellen.
7. Wertebereich untersuchen.
8. Testweise schreiben.
9. Projekt erneut öffnen.
10. Gespeicherten Wert kontrollieren.
11. Audio rendern.
12. Hörbare beziehungsweise messbare Änderung prüfen.
13. Grenzen und Fehlerfälle testen.
14. Ergebnisse dokumentieren.
15. Registry aktualisieren.


==================================================
27. TECHNISCHE STEUERUNGSEBENEN
==================================================

Da nicht vorausgesetzt werden kann, dass LMMS
eine vollständige externe Echtzeit-API besitzt,
wird die Integration in drei Ebenen aufgebaut.

--------------------------------------------------
27.1 Ebene 1 – Projektbasierte Steuerung
--------------------------------------------------

- MMP-Projekte lesen
- MMP-Projekte schreiben
- MMPZ-Projekte verarbeiten
- Presets lesen
- Presets schreiben
- Noten bearbeiten
- Pattern bearbeiten
- Automationen bearbeiten
- Effekte bearbeiten
- Projekte rendern

Unbekannte Inhalte müssen bei einer Bearbeitung
erhalten bleiben.

--------------------------------------------------
27.2 Ebene 2 – Spezialisierte Adapter
--------------------------------------------------

Spezialisierte Adapter für:

- Komplexe Synthesizer
- SoundFonts
- Sample-Instrumente
- Externe Plugins
- Effektzustände
- Nicht generisch speicherbare Parameter

--------------------------------------------------
27.3 Ebene 3 – Erweiterte LMMS-Bridge
--------------------------------------------------

Langfristige mögliche Erweiterung:

- Live-Parametersteuerung
- Live-Projektzustand
- Echtzeit-Pegel
- Transportsteuerung
- Direkte Wiedergabe
- Sofortige Parameteränderungen
- Live-Synchronisation
- Erweiterter Plugin-Zugriff

Falls erforderlich, wird untersucht, ob dafür
eine eigene Bridge oder eine Anpassung des
LMMS-Quellcodes erforderlich ist.

Diese Ebene wird erst implementiert, wenn
die bisherigen Steuerungsmöglichkeiten
nachweislich nicht ausreichen.

GUI-Automatisierung ist lediglich eine klar
gekennzeichnete Ausweichlösung und kein Ersatz
für zuverlässige strukturierte Schnittstellen.


==================================================
28. PROZESS- UND STARTVERWALTUNG
==================================================

Die bestehende zentrale NEXUS-Starter-Architektur
bleibt erhalten.

Der Benutzer soll keine zusätzlichen Programme
manuell starten müssen.

--------------------------------------------------
28.1 Startablauf
--------------------------------------------------

1. Benutzer erteilt Musikauftrag.
2. NEXUS analysiert benötigte Komponenten.
3. NEXUS prüft vorhandene Prozesse.
4. Fehlende benötigte Dienste starten.
5. Bereits laufende Dienste wiederverwenden.
6. Erreichbarkeit prüfen.
7. Plugin- und Projektzustand laden.
8. Auftrag ausführen.
9. Hörprobe erzeugen.
10. Ergebnis in OpenWebUI anzeigen.

--------------------------------------------------
28.2 Beenden
--------------------------------------------------

1. Prüfen, ob weitere Aufträge laufen.
2. Projektzustand sichern.
3. Zwischenergebnisse sichern.
4. Renderer geordnet beenden.
5. Selbst gestartete Prozesse beenden.
6. Nicht mehr benötigte Ressourcen freigeben.
7. Abschlussstatus speichern.

Manuell gestartete Programme dürfen nicht
ungefragt geschlossen werden.

Ungespeicherte Änderungen müssen geschützt werden.

--------------------------------------------------
28.3 Fehlerbehandlung
--------------------------------------------------

- Startfehler erkennen
- Portkonflikte erkennen
- Fehlende Prozesse erkennen
- Abstürze erkennen
- Zeitüberschreitungen behandeln
- Renderfehler melden
- Fehlende Plugins melden
- Fehlende Samples melden
- Wiederholbare Aufträge erneut ausführen
- Defekte Aufträge kontrolliert abbrechen
- Zwischenergebnisse sichern

Keine Erfolgsmeldung ohne überprüftes Ergebnis.


==================================================
29. PROJEKTZUSTAND UND SYNCHRONISATION
==================================================

NEXUS verwendet einen zentralen, versionierten
Projektzustand.

Alle Editoren und Prompts greifen auf diesen
Zustand zu.

--------------------------------------------------
29.1 Gemeinsames Datenmodell
--------------------------------------------------

- Projekt
- Spuren
- Instrumente
- Instrumentengruppen
- Pattern
- Noten
- Steps
- Audio-Clips
- Mixerkanäle
- Effekte
- Automationen
- Abschnitte
- Marker
- Samples
- Presets
- Bibliothekseinträge
- Vorschauen
- Projektversionen

Jedes relevante Objekt besitzt:

- Eindeutige ID
- Objekt-Typ
- Projektzugehörigkeit
- Änderungsstand
- Referenzen
- Validierungsstatus

--------------------------------------------------
29.2 Prompt- und UI-Synchronisation
--------------------------------------------------

Beispiel:

1. Benutzer erstellt einen Beat per Prompt.
2. Beat erscheint im Step-Sequenzer.
3. Benutzer verändert einzelne Steps.
4. Änderungen werden an die Musik-API übertragen.
5. Projektzustand wird aktualisiert.
6. Benutzer erteilt einen Folgeprompt.
7. NEXUS verwendet den aktualisierten Zustand.
8. Der Editor zeigt die neue Version.

--------------------------------------------------
29.3 Konfliktbehandlung
--------------------------------------------------

Falls ein Projekt gleichzeitig in LMMS manuell
bearbeitet oder gespeichert wird:

- Dateistand prüfen
- Projektversion prüfen
- Änderungen erkennen
- Veraltete Schreibvorgänge blockieren
- Betroffene Objekte erneut einlesen
- Konflikte anzeigen
- Sichere Zusammenführung nur bei eindeutig
  unabhängigen Änderungen erlauben

Ungespeicherte Änderungen im laufenden LMMS
können nicht allein durch Lesen der Projektdatei
erkannt werden.

Solange keine Live-Bridge existiert, wird deshalb
nicht ungefragt in gleichzeitig manuell
bearbeitete Projektdateien geschrieben.


==================================================
30. VERSIONIERUNG UND SICHERHEIT
==================================================

--------------------------------------------------
30.1 Änderungsverlauf
--------------------------------------------------

Jede Änderung protokolliert:

- Zeitpunkt
- Auftrags-ID
- Benutzerauftrag
- Betroffenes Projekt
- Betroffene Spur
- Betroffenes Plugin
- Ausgangswerte
- Zielwerte
- Ausführungsstatus
- Fehler
- Vorschau
- Freigabestatus

--------------------------------------------------
30.2 Projektversionen
--------------------------------------------------

- Originalversion
- Arbeitsversion
- Vorschauversion
- Freigegebene Version
- Archivversion

--------------------------------------------------
30.3 Schreibverfahren
--------------------------------------------------

1. Aktuellen Projektzustand prüfen.
2. Änderungen vorbereiten.
3. Temporäre Projektversion erstellen.
4. Änderungen validieren.
5. Projekt erneut lesen.
6. Vorschau rendern.
7. Audioprüfung durchführen.
8. Ergebnis anzeigen.
9. Benutzerfreigabe verarbeiten.
10. Neue Projektversion sicher speichern.

Originaldateien bleiben erhalten.

--------------------------------------------------
30.4 Wiederherstellung
--------------------------------------------------

- Undo
- Redo
- Autosave
- Backups
- Projektversionen
- Letzten gültigen Zustand wiederherstellen
- Abgebrochene Aufträge erkennen
- Fortsetzbare Aufträge speichern

--------------------------------------------------
30.5 Sicherheitsregeln
--------------------------------------------------

- Lokale API absichern
- Authentifizierte Zugriffe
- Freigegebene Dateipfade
- Eingaben validieren
- Unbekannte Plugins kontrolliert testen
- Externe Dateiformate prüfen
- Keine ungeprüften Shell-Befehle
- Keine unkontrollierten Löschvorgänge
- Keine automatischen kostenpflichtigen Dienste
- Keine ungefragte Veröffentlichung
- Keine Übertragung privater Audiodateien an
  externe Anbieter ohne entsprechende Freigabe

--------------------------------------------------
30.6 Freigabestufen
--------------------------------------------------

STUFE A – LESEND

- Analysieren
- Auflisten
- Untersuchen
- Vorschläge erstellen

STUFE B – REVERSIBLE VORSCHAU

- Neue Variante erzeugen
- Temporäre Projekte bearbeiten
- Hörproben rendern

STUFE C – DAUERHAFT SPEICHERN

- Projektversion übernehmen
- Preset speichern
- Bibliothek erweitern

STUFE D – DESTRUKTIVE ÄNDERUNGEN

- Originaldateien überschreiben
- Projekte löschen
- Bibliotheksdateien löschen

Stufe D erfordert eine ausdrückliche Freigabe.


==================================================
31. EXPORT UND SPIELEPRODUKTION
==================================================

NEXUS unterstützt den Export für Musikproduktion,
Sounddesign und Spieleentwicklung.

--------------------------------------------------
31.1 Exportformate
--------------------------------------------------

- WAV
- OGG
- FLAC
- MP3
- MIDI
- MMP
- MMPZ
- Presets
- JSON-Metadaten

Nicht direkt durch LMMS unterstützte Audioformate
werden über geprüfte vorhandene Audiowerkzeuge
erzeugt.

--------------------------------------------------
31.2 Exporttypen
--------------------------------------------------

- Vollständiges Musikstück
- Einzelne Spur
- Einzelnes Instrument
- Einzelner Klang
- One-Shot
- Loop
- Musikabschnitt
- Instrumentengruppe
- Stem
- Atmosphärischer Klang
- Soundeffekt
- Dynamisches Musikpaket

--------------------------------------------------
31.3 Exportparameter
--------------------------------------------------

- Dateiformat
- Sample-Rate
- Bit-Tiefe
- Mono
- Stereo
- Zielordner
- Dateiname
- Lautstärke
- Normalisierung
- Loop-Grenzen
- Nachhall berücksichtigen
- Zusätzliche Metadaten

--------------------------------------------------
31.4 Unreal-Engine-Integration
--------------------------------------------------

Vorbereitung für:

- Sound Waves
- Sound Cues
- MetaSounds
- Audio-Loops
- Atmosphären
- Soundeffekte
- Dynamische Musiksysteme
- Mehrschichtige Kampfmusik

Die direkte Unreal-Integration erfolgt über
die vorgesehene NEXUS-Unreal-Schnittstelle.

LMMS bleibt für die musikalische Erstellung
und Klangproduktion verantwortlich.

--------------------------------------------------
31.5 Dynamische APORIA-Musik
--------------------------------------------------

NEXUS soll Musik in verschiedenen Intensitäts-
und Instrumentenschichten erstellen können.

Beispiel:

LAYER 01 – Atmosphäre
LAYER 02 – Erkundung
LAYER 03 – Leichte Bedrohung
LAYER 04 – Erhöhte Gefahr
LAYER 05 – Kampf
LAYER 06 – Schwerer Kampf
LAYER 07 – Bosskampf
LAYER 08 – Auflösung

Alle Layer verwenden abgestimmte:

- BPM
- Tonart
- Harmonische Struktur
- Taktlängen
- Loop-Grenzen
- Sample-Raten
- Synchronisationspunkte

Dadurch können Musikschichten später in Unreal
abhängig von der Spielsituation ein- und
ausgeblendet werden.

--------------------------------------------------
31.6 Stem-Export
--------------------------------------------------

Mögliche Gruppen:

- Drums
- Percussion
- Bass
- Streicher
- Blasinstrumente
- Synthesizer
- Melodie
- Atmosphäre
- Riser
- Impact
- Soundeffekte

Alle Stems müssen zeitlich synchron exportiert
werden.

Gemeinsam verwendete dynamische Master-Effekte
oder Sidechain-Routings können dazu führen,
dass einzeln exportierte Stems nicht exakt dem
Summensignal entsprechen.

Solche Abweichungen werden geprüft und
dokumentiert.


==================================================
32. KONTROLLIERTES LERNEN UND VERBESSERN
==================================================

NEXUS soll aus der Zusammenarbeit mit dem
Benutzer lernen können.

--------------------------------------------------
32.1 Lernbare Präferenzen
--------------------------------------------------

- Bevorzugte Genres
- Bevorzugte Instrumente
- Bevorzugte Stimmungen
- Bevorzugte Klangfarben
- Häufig verwendete Presets
- Bevorzugte Tempi
- Bevorzugte Effektketten
- Bevorzugte musikalische Strukturen
- Wiederkehrende Klangbeschreibungen
- Projektbezogene Fachbegriffe

--------------------------------------------------
32.2 Technische Erkenntnisse
--------------------------------------------------

- Erfolgreiche Plugin-Konfigurationen
- Erfolgreiche Klangrezepte
- Fehlerhafte Parameterkombinationen
- Bekannte Plugin-Grenzen
- Erfolgreiche Render-Einstellungen
- Wiederkehrende Fehler
- Geprüfte Problemlösungen

--------------------------------------------------
32.3 Kontrollierte Weiterentwicklung
--------------------------------------------------

NEXUS darf:

- Verbesserungen vorschlagen
- Neue Klangrezepte vorbereiten
- Wissenseinträge vorbereiten
- Fehlende Adapter erkennen
- Erweiterungsbedarf dokumentieren
- Tests für neue Funktionen vorschlagen

NEXUS darf nicht ungeprüft:

- Sicherheitsregeln verändern
- Berechtigungen erweitern
- Produktionscode überschreiben
- Unbekannte Plugins installieren
- Ungeprüfte technische Erkenntnisse als
  bestätigtes Wissen übernehmen

Neue technische Änderungen durchlaufen
die vorgesehenen Planungs-, Prüfungs- und
Freigabestufen.


==================================================
33. BAUPHASEN UND ARBEITSPAKETE
==================================================

Gesamtumfang:

8 Bauphasen
40 Arbeitspakete

F01 – Technische Grundlage
F02 – Beat und Komposition
F03 – Synthese und Klangdesign
F04 – Arrangement und Automation
F05 – Mixer und Audioanalyse
F06 – OpenWebUI-Bedienoberflächen
F07 – Musikwissen und Assistenz
F08 – Integration und Gesamtabnahme


==================================================
F01 – TECHNISCHE GRUNDLAGE
==================================================

AP01 – Bestandsaufnahme

Aufgaben:

- Bestehende Musik-API untersuchen
- Vorhandene Werkzeuge erfassen
- Projektstruktur erfassen
- Renderer untersuchen
- Startmechanismen prüfen
- Funktionsfähige Komponenten identifizieren
- Fehler und Einschränkungen dokumentieren
- Vorhandene OpenWebUI-Integration prüfen

Abnahme:

- Vollständiger Ist-Stand vorhanden
- Keine unnötigen Neuimplementierungen geplant
- Bestehende Funktionen durch Tests bestätigt

--------------------------------------------------

AP02 – LMMS- und Plugin-Inventar

Aufgaben:

- LMMS-Version feststellen
- Instrumente erfassen
- Effekte erfassen
- Presets erfassen
- SoundFonts erfassen
- Samples erfassen
- Kommandozeilenfunktionen prüfen
- Plugin-Kompatibilität dokumentieren

Abnahme:

- Maschinenlesbares Plugin-Inventar
- Reproduzierbare Bestandsaufnahme
- Unterstützungsstatus pro Plugin

--------------------------------------------------

AP03 – Projektleser und Projektwriter

Aufgaben:

- Projektstruktur untersuchen
- Spuren lesen
- Instrumente lesen
- Pattern lesen
- Noten lesen
- Mixer lesen
- Automationen lesen
- Unbekannte Daten erhalten
- Stabile IDs integrieren
- Schreiboperationen validieren

Abnahme:

- Unverändertes Projekt kann verlustfrei
  hinsichtlich seiner Funktion erneut gespeichert
  und geöffnet werden.
- Gezielte Änderungen betreffen ausschließlich
  vorgesehene Objekte.

--------------------------------------------------

AP04 – Plugin-Registry

Aufgaben:

- Registry-Datenmodell erstellen
- Parameter-Metadaten definieren
- Wertevalidierung implementieren
- Unterstützungsstufen implementieren
- Referenzadapter entwickeln
- Automatische UI-Definitionen vorbereiten

Abnahme:

- Geprüfte Parameter werden korrekt angezeigt.
- Ungültige Werte werden abgelehnt.
- Nicht unterstützte Parameter bleiben gesperrt.

--------------------------------------------------

AP05 – Prozessverwaltung und Sicherheit

Aufgaben:

- Automatischer Start
- Prozessüberwachung
- Geordnetes Beenden
- Backups
- Projektversionen
- Recovery
- Dateisperren
- API-Sicherheit

Abnahme:

- Automatischer Start funktioniert.
- Manuell gestartete Prozesse bleiben geschützt.
- Fehlgeschlagene Änderungen beschädigen
  das Originalprojekt nicht.

--------------------------------------------------
F01 GESAMTABNAHME
--------------------------------------------------

Bestehende Projekte können zuverlässig gelesen,
gezielt bearbeitet, gespeichert und gerendert
werden.

Eine überprüfte technische Grundlage für die
weiteren Bauphasen ist vorhanden.


==================================================
F02 – BEAT UND KOMPOSITION
==================================================

AP06 – Step-Sequenzer

Aufgaben:

- Beat-Datenmodell
- Tickfelder
- Pattern-Erstellung
- Steps bearbeiten
- Instrumentenzuweisung
- Tempo und Taktart
- Erste OpenWebUI-Oberfläche

Abnahme:

- Ein Beat kann per Prompt und Tickfeld erstellt
  und bearbeitet werden.
- Das Ergebnis ist in LMMS hörbar.

--------------------------------------------------

AP07 – Erweiterte Rhythmusfunktionen

Aufgaben:

- Swing
- Humanisierung
- Mikrotiming
- Anschlagstärke
- Rolls
- Fills
- Pattern-Variationen
- Reproduzierbarer Zufall

Abnahme:

- Mehrere hörbar unterschiedliche Beat-Varianten
  können erzeugt werden.

--------------------------------------------------

AP08 – Piano-Roll

Aufgaben:

- Noten-Datenmodell
- Grafischer Editor
- Notenbearbeitung
- Quantisierung
- Transponierung
- MIDI-Verarbeitung
- Synchronisation mit Prompts

Abnahme:

- Manuelle und promptbasierte Notenänderungen
  sind konsistent und bleiben nach Speicherung
  erhalten.

--------------------------------------------------

AP09 – Tonarten, Akkorde und Melodien

Aufgaben:

- Tonleitern
- Akkordgenerator
- Melodiegenerator
- Harmonisierung
- Akkordprogressionen
- Voice Leading
- Musikalische Variationen

Abnahme:

- Mehrstimmige musikalische Motive können
  erzeugt und gezielt verändert werden.

--------------------------------------------------

AP10 – Musikalische Generatoren

Aufgaben:

- Ostinato-Generator
- Arpeggio-Generator
- Bassline-Generator
- Gegenmelodien
- Wiederkehrende Motive
- Rhythmische Entwicklungen

Abnahme:

- Ein Ostinato, eine Bassline und ein Arpeggio
  können aus deutschen Prompts erzeugt werden.

--------------------------------------------------
F02 GESAMTABNAHME
--------------------------------------------------

NEXUS kann Beats, Melodien, Akkorde und
wiederkehrende musikalische Motive erzeugen
und grafisch bearbeiten.


==================================================
F03 – SYNTHESE UND KLANGDESIGN
==================================================

AP11 – Triple-Oscillator-Integration

Aufgaben:

- Oszillatoren
- Wellenformen
- Tonhöhe
- Verstimmung
- Lautstärke
- Filter
- Hüllkurven
- Modulation
- Presets
- Renderprüfung

Abnahme:

- Eigene Synthesizer-Klänge können vollständig
  anhand der geprüften Parameter erstellt werden.

--------------------------------------------------

AP12 – Weitere native Synthesizer

Aufgaben:

- Kicker
- Monstro
- ZynAddSubFx
- Weitere lokal verfügbare Instrumente
- Plugin-spezifische Adapter
- Automatische Parameteroberflächen

Abnahme:

- Priorisierte Instrumente besitzen geprüfte
  Adapter und dokumentierte Funktionsgrenzen.

--------------------------------------------------

AP13 – SoundFonts und Samples

Aufgaben:

- Instrumentenbrowser
- SoundFont-Banken
- SoundFont-Programme
- AudioFileProcessor
- Sample-Import
- Sample-Bearbeitung
- Loop-Funktionen
- Hörproben

Abnahme:

- SoundFont- und Sample-Instrumente können
  ausgewählt, verändert und gespeichert werden.

--------------------------------------------------

AP14 – Klanggeneratoren

Aufgaben:

- Riser
- Downlifter
- Impact
- Braam
- Drone
- Pad
- Bass
- Lead
- Drum-Sounds
- Spiel-Soundeffekte

Abnahme:

- Selbst synthetisierte Klänge können per Prompt
  erstellt und anschließend verändert werden.

--------------------------------------------------

AP15 – Instrumente und Presets

Aufgaben:

- Eigene Instrumente speichern
- Instrumentenschichten
- Preset-Export
- Preset-Import
- Klangvariationen
- Metadaten
- Wiederverwendung

Abnahme:

- Ein eigener Klang kann in einem anderen
  Projekt vollständig wiederverwendet werden.

--------------------------------------------------
F03 GESAMTABNAHME
--------------------------------------------------

NEXUS kann neue Klänge synthetisieren und
vorhandene Instrumente gezielt gestalten.


==================================================
F04 – ARRANGEMENT UND AUTOMATION
==================================================

AP16 – Song-Editor

Aufgaben:

- Zeitachse
- Songabschnitte
- Spurenübersicht
- Taktbereiche
- Marker
- Erste grafische Ansicht

Abnahme:

- Vorhandene Musikprojekte können vollständig
  zeitlich dargestellt werden.

--------------------------------------------------

AP17 – Pattern- und Clip-Verwaltung

Aufgaben:

- Pattern platzieren
- Pattern verschieben
- Pattern wiederholen
- Audio-Clips platzieren
- Spuren gruppieren
- Abschnittsbezogene Bearbeitung

Abnahme:

- Ein gezielter Auftrag verändert ausschließlich
  den gewünschten musikalischen Abschnitt.

--------------------------------------------------

AP18 – Automations-Engine

Aufgaben:

- Automationsziele
- Automationspunkte
- Parameterzuweisungen
- Zeitbereiche
- Speicherung
- Renderprüfung

Abnahme:

- Automatisierte Parameteränderungen sind nach
  dem Rendern hörbar beziehungsweise messbar.

--------------------------------------------------

AP19 – Modulations- und Kurveneditor

Aufgaben:

- Lineare Kurven
- Exponentielle Kurven
- Logarithmische Kurven
- Pulsierende Kurven
- Benutzerdefinierte Kurven
- LFO-Integration

Abnahme:

- Automationskurven können grafisch und
  per Prompt bearbeitet werden.

--------------------------------------------------

AP20 – Übergänge und Songentwicklung

Aufgaben:

- Riser platzieren
- Impacts platzieren
- Übergänge erstellen
- Musikalische Spannung entwickeln
- Songabschnitte variieren
- Dynamik aufbauen

Abnahme:

- Ein vollständiges 32-taktiges Musikstück
  mit mehreren Übergängen kann erzeugt werden.

--------------------------------------------------
F04 GESAMTABNAHME
--------------------------------------------------

NEXUS kann vollständige Arrangements erstellen,
bearbeiten und zeitlich automatisieren.


==================================================
F05 – MIXER UND AUDIOANALYSE
==================================================

AP21 – Mixer und Routing

Aufgaben:

- Kanäle
- Lautstärke
- Panorama
- Mute
- Solo
- Signalrouting
- Masterkanal

Abnahme:

- Instrumente können gezielt unterschiedlichen
  Mixerkanälen zugeordnet werden.

--------------------------------------------------

AP22 – Effekt-Registry

Aufgaben:

- Effekte erfassen
- Parameter prüfen
- Effektketten erstellen
- Effekt-Reihenfolge
- Bypass
- Presets

Abnahme:

- Geprüfte Effekte können vollständig innerhalb
  ihres unterstützten Parameterumfangs gesteuert
  werden.

--------------------------------------------------

AP23 – Erweiterte Klangbearbeitung

Aufgaben:

- Equalizer
- Kompression
- Dynamik
- Hall
- Delay
- Verzerrung
- Räumlichkeit
- Weitere verfügbare Effekte

Abnahme:

- Ein Instrument kann gezielt klanglich
  verändert werden, ohne seine Noten zu ändern.

--------------------------------------------------

AP24 – Audioanalyse

Aufgaben:

- Wellenform
- Frequenzspektrum
- Pegel
- Lautheit
- Dynamik
- Transienten
- Stilleerkennung
- Loop-Prüfung

Abnahme:

- Fehlerhafte und übersteuerte Renderings werden
  anhand definierter Prüfregeln erkannt.

--------------------------------------------------

AP25 – Vorschau und Vergleich

Aufgaben:

- Abschnittsrendering
- A/B-Vergleich
- Lautheitsvergleich
- Audioplayer
- Varianten
- Verbesserungsvorschläge

Abnahme:

- Ausgangs- und Bearbeitungsversion können
  getrennt angehört und verglichen werden.

--------------------------------------------------
F05 GESAMTABNAHME
--------------------------------------------------

NEXUS kann Musik mischen, Effekte anwenden,
Ergebnisse analysieren und vergleichen.


==================================================
F06 – OPENWEBUI-BEDIENOBERFLÄCHEN
==================================================

AP26 – NEXUS Music Studio

Aufgaben:

- Zentrale Übersicht
- Navigation
- Projektinformationen
- Schnellansicht
- Expertenansicht
- Sichere API-Anbindung

Abnahme:

- Alle vorhandenen Musikfunktionen sind über
  die zentrale Oberfläche erreichbar.

--------------------------------------------------

AP27 – Beat-Editor und Piano-Roll

Aufgaben:

- Interaktive Tickfelder
- Notenraster
- Instrumentenauswahl
- Mehrfachbearbeitung
- Synchronisation
- Vorschau
- Bedienbarkeit

Abnahme:

- Beat- und Noteneditor können unabhängig
  vom direkten LMMS-Fenster genutzt werden.

--------------------------------------------------

AP28 – Klangdesigner und Plugin-Regler

Aufgaben:

- Klangkategorien
- Schnellparameter
- Expertenparameter
- Oszillatoransicht
- Hüllkurvenansicht
- Dynamische Plugin-Oberfläche
- Presetauswahl

Abnahme:

- Eigene Klänge können per Prompt erzeugt
  und anschließend grafisch verändert werden.

--------------------------------------------------

AP29 – Arrangement, Mixer und Automation

Aufgaben:

- Grafische Zeitachse
- Songabschnitte
- Mixeransicht
- Effektketten
- Kurveneditor
- Parameteränderungen

Abnahme:

- Die wichtigsten Produktionsfunktionen
  sind direkt in OpenWebUI bedienbar.

--------------------------------------------------

AP30 – Bibliothek und Vorschau

Aufgaben:

- Klangbibliothek
- Instrumentenbrowser
- Audioplayer
- A/B-Vergleich
- Versionsverwaltung
- Freigabefunktionen
- Exportansicht

Abnahme:

- Klänge können gesucht, angehört, bearbeitet,
  übernommen und exportiert werden.

--------------------------------------------------
F06 GESAMTABNAHME
--------------------------------------------------

OpenWebUI bildet eine gemeinsame Benutzeroberfläche
für alle geprüften Musikfunktionen.

Die ersten UI-Komponenten werden nicht erst nach
F05 begonnen, sondern bereits parallel zu den
zugehörigen Funktionspaketen entwickelt.


==================================================
F07 – MUSIKWISSEN UND ASSISTENZ
==================================================

AP31 – Musikalische Fachbegriffe

Aufgaben:

- Deutsche Fachbegriffe
- Englische Fachbegriffe
- Synonyme
- Freie Klangbeschreibungen
- Wissensstruktur
- Kontextbezogene Interpretation

Abnahme:

- NEXUS versteht musikalische Begriffe und
  einfache deutsche Beschreibungen.

--------------------------------------------------

AP32 – Instrumenten- und Klangwissen

Aufgaben:

- Instrumentenkunde
- Synthesewissen
- Klangrezepte
- Plugin-Wissen
- Preset-Wissen
- Instrumentenzuordnung

Abnahme:

- NEXUS kann geeignete verfügbare Instrumente
  für einen gewünschten Klang auswählen.

--------------------------------------------------

AP33 – Genre- und Kompositionswissen

Aufgaben:

- Genre-Eigenschaften
- Musikalische Stimmungen
- Rhythmus
- Harmonien
- Arrangement
- Spannungsentwicklung
- Dynamische Spielmusik

Abnahme:

- NEXUS kann musikalisch unterscheidbare
  stilbezogene Kompositionen vorbereiten.

--------------------------------------------------

AP34 – Kontextabhängige Vorschläge

Aufgaben:

- Projektanalyse
- Instrumentenvorschläge
- Musikalische Elemente
- Klangvorschläge
- Übergänge
- Mixerverbesserungen

Abnahme:

- Vorschläge berücksichtigen den aktuellen
  Projektzustand und vorhandene Instrumente.

--------------------------------------------------

AP35 – Kontrolliertes Lernen

Aufgaben:

- Nutzerpräferenzen
- Freigegebene Klangrezepte
- Korrekturen
- Erfolgreiche Konfigurationen
- Fehlerwissen
- Wissensaktualisierung

Abnahme:

- Bestätigte Präferenzen und technische
  Erkenntnisse können reproduzierbar
  wiederverwendet werden.

--------------------------------------------------
F07 GESAMTABNAHME
--------------------------------------------------

NEXUS versteht musikalische Absichten, kann
passende Vorschläge anbieten und bestätigtes
Wissen kontrolliert wiederverwenden.


==================================================
F08 – INTEGRATION UND GESAMTABNAHME
==================================================

AP36 – Zentraler Starter

Aufgaben:

- NEXUS-Starter integrieren
- Bedarfsgesteuerter Start
- Prozessverwaltung
- Geordnetes Beenden
- Wiederaufnahme
- Ressourcenverwaltung

Abnahme:

- Die Musikproduktion benötigt keine manuelle
  Startprozedur für mehrere Programme.

--------------------------------------------------

AP37 – Export und Spieleintegration

Aufgaben:

- Audioexport
- MIDI-Export
- Projekt-Export
- Stems
- Loops
- One-Shots
- Dynamische Musik-Layer
- Unreal-Übergabe vorbereiten

Abnahme:

- Musik und Soundeffekte können in den vorgesehenen
  Formaten für die Spieleproduktion exportiert
  werden.

--------------------------------------------------

AP38 – Vollständige Bibliotheksintegration

Aufgaben:

- Klangbibliothek
- Presets
- Samples
- Pattern
- Automationen
- Metadaten
- Projektübergreifende Wiederverwendung

Abnahme:

- Freigegebene Inhalte können in neuen Projekten
  gesucht und wiederverwendet werden.

--------------------------------------------------

AP39 – Langzeit-, Fehler- und Sicherheitstests

Aufgaben:

- Große Projekte
- Mehrere Aufträge
- Gleichzeitige Zugriffe
- Prozessabstürze
- Renderfehler
- Fehlende Plugins
- Fehlende Samples
- Veraltete Projektstände
- Neustart und Wiederherstellung
- Speicherverbrauch
- Sicherheitsprüfung

Abnahme:

- Definierte Fehlerszenarien werden kontrolliert
  behandelt.
- Originalprojekte bleiben geschützt.

--------------------------------------------------

AP40 – Gesamtabnahme

Aufgaben:

- Vollständige End-to-End-Tests
- Überprüfung aller Arbeitspakete
- Prüfung aller Oberflächen
- Prüfung aller Schnittstellen
- Prüfung der Dokumentation
- Offene Einschränkungen dokumentieren
- Abschlussbericht erstellen

Abnahme:

- Sämtliche als fertig definierten Funktionen
  besitzen nachvollziehbare technische
  Prüfnachweise.
- Keine offenen kritischen Fehler.
- Keine vorgetäuschten Funktionen.

--------------------------------------------------
F08 GESAMTABNAHME
--------------------------------------------------

NEXUS kann ein Musikprojekt vom ersten deutschen
Prompt bis zur bearbeitbaren Projektdatei und
zum fertigen Audioexport zuverlässig vorbereiten.


==================================================
34. BAUREIHENFOLGE UND PRIORITÄTEN
==================================================

Der Plan ist modular aufgebaut.

Die wichtigsten direkt nutzbaren Funktionen sollen
nicht erst am Ende aller Bauphasen erscheinen.

--------------------------------------------------
34.1 Erste nutzbare Ausbaustufe
--------------------------------------------------

1. Technische Bestandsaufnahme
2. Gemeinsamer Projektzustand
3. Grundlegende Plugin-Registry
4. Beat-Editor
5. Interaktive Tickfelder
6. Instrumentenauswahl
7. Audiovorschau
8. Sichere Projektspeicherung

Ziel:

Beats sofort innerhalb von OpenWebUI erstellen
und gezielt bearbeiten können.

--------------------------------------------------
34.2 Zweite nutzbare Ausbaustufe
--------------------------------------------------

1. Piano-Roll
2. Melodiegenerator
3. Akkordgenerator
4. Ostinato-Generator
5. Arpeggiator
6. Bassline-Generator
7. Erweiterter Instrumentenbrowser

Ziel:

Eigenständige musikalische Kompositionen
innerhalb von OpenWebUI erstellen können.

--------------------------------------------------
34.3 Dritte nutzbare Ausbaustufe
--------------------------------------------------

1. Triple-Oscillator-Steuerung
2. Klangdesigner
3. Riser-Generator
4. Impact-Generator
5. Drone-Generator
6. Eigene Drum-Sounds
7. Synthesizer-Regler
8. Eigene Presets

Ziel:

Eigene Klänge statt ausschließlich fertiger
Samples und Presets erzeugen können.

--------------------------------------------------
34.4 Vierte nutzbare Ausbaustufe
--------------------------------------------------

1. Song-Editor
2. Automation
3. Mixer
4. Effekte
5. Audioanalyse
6. A/B-Vergleich

--------------------------------------------------
34.5 Fünfte nutzbare Ausbaustufe
--------------------------------------------------

1. Musikalischer Ideengeber
2. Wissensbibliothek
3. Klangbibliothek
4. Kontrolliertes Lernen
5. Dynamische Spielmusik
6. Export
7. Weitere Plugin-Integration


==================================================
35. VERPFLICHTENDE ABNAHMETESTS
==================================================

T01 – Beat-Erstellung

Prompt:

"Erstelle einen bedrohlichen Beat mit 95 BPM."

Erwartung:

- Gültiges Projekt
- Beat-Pattern
- Instrumente
- Hörprobe
- Sichtbarer Beat-Editor

--------------------------------------------------

T02 – Tickfeldbearbeitung

Aktion:

Einzelnen Kick-Step deaktivieren.

Erwartung:

- Geänderter Projektzustand
- Korrekte neue Hörprobe
- Keine Veränderung anderer Steps

--------------------------------------------------

T03 – Kontextbezogener Folgeprompt

Prompt:

"Mach die Hi-Hat etwas unregelmäßiger."

Erwartung:

- Richtige Zielspur
- Geändertes Timing oder Anschlagstärke
- Andere Spuren bleiben unverändert

--------------------------------------------------

T04 – Ostinato

Prompt:

"Erstelle ein tiefes Streicher-Ostinato
in D-Moll über acht Takte."

Erwartung:

- Verfügbares Streicherinstrument
- Passende Noten
- Acht Takte
- Bearbeitbare Piano-Roll
- Hörprobe

--------------------------------------------------

T05 – Riser

Prompt:

"Erstelle einen bedrohlichen metallischen
Riser über acht Takte."

Erwartung:

- Eigene Synthese
- Geeignete Automationen
- Effektkette
- Bearbeitbare Instrumentenkonfiguration
- Hörprobe

--------------------------------------------------

T06 – Synthesizer-Nachbearbeitung

Prompt:

"Etwas weniger Resonanz und einen
längeren Ausklang."

Erwartung:

- Richtiger vorheriger Klang
- Geänderte Resonanz
- Geänderter Release-Wert oder geeignete
  gleichwertige Umsetzung
- Andere Parameter bleiben unverändert

--------------------------------------------------

T07 – Instrumentenvorschläge

Prompt:

"Welche Instrumente würden dazu passen?"

Erwartung:

- Analyse des aktuellen Musikprojekts
- Mehrere verfügbare Instrumentenvorschläge
- Musikalische Begründungen
- Keine ungefragte Projektänderung

--------------------------------------------------

T08 – Wolfsgeheul

Prompt:

"Füge nach jedem vierten Takt ein
unheimliches Wolfsgeheul ein."

Erwartung:

- Korrekte Taktpositionen
- Geeignete vorhandene oder erzeugte Klangquelle
- Separate Spur
- Vorhandener Beat bleibt erhalten
- Hörprobe

--------------------------------------------------

T09 – Arrangement

Prompt:

"Erstelle einen 32-taktigen Aufbau mit
Drone, Streichern, Bass, Percussion,
Riser und Impact."

Erwartung:

- Mehrere Spuren
- Sinnvolles Arrangement
- Übergänge
- Korrekte Songlänge
- Gültiges Rendering

--------------------------------------------------

T10 – Mixer

Prompt:

"Mach den Bass etwas leiser und gib
den Streichern mehr Raum."

Erwartung:

- Richtige Mixerkanäle
- Lautstärkeänderung
- Geeignete Halländerung
- A/B-Vergleich

--------------------------------------------------

T11 – Versionsverwaltung

Aktion:

Bearbeitete Version verwerfen.

Erwartung:

- Originalprojekt bleibt unverändert.
- Vorschauversion wird nicht zur Arbeitsversion.

--------------------------------------------------

T12 – Neustart

Aktion:

NEXUS während einer vorbereiteten
Projektbearbeitung neu starten.

Erwartung:

- Letzter gültiger Zustand vorhanden
- Auftrag eindeutig wiederherstellbar oder
  kontrolliert als unterbrochen markiert
- Keine beschädigte Originaldatei

--------------------------------------------------

T13 – Gleichzeitige Bearbeitung

Aktion:

Projekt während einer NEXUS-Vorschau
manuell in LMMS speichern.

Erwartung:

- Versionskonflikt erkannt
- Kein unkontrolliertes Überschreiben

--------------------------------------------------

T14 – Fehlendes Plugin

Aktion:

Projekt mit nicht verfügbarem Plugin öffnen.

Erwartung:

- Fehlendes Plugin melden
- Nicht unterstützte Daten erhalten
- Keine erfundenen Parameter
- Kein vorgetäuschtes erfolgreiches Rendering

--------------------------------------------------

T15 – Dynamische Spielmusik

Prompt:

"Erstelle eine Kampfmusik mit drei
Intensitätsstufen und getrennten Stems."

Erwartung:

- Harmonisch abgestimmte Layer
- Zeitlich synchrone Exporte
- Gleiche Sample-Rate
- Dokumentierte Loop-Grenzen
- Geeignete Metadaten


==================================================
36. DOKUMENTATION UND ABSCHLUSSBERICHTE
==================================================

Jedes Arbeitspaket erhält eine eigene Dokumentation.

Empfohlener Aufbau:

01 – Zielsetzung
02 – Voraussetzungen
03 – Betroffene Komponenten
04 – Technische Planung
05 – Datenmodelle
06 – Schnittstellen
07 – Sicherheitsregeln
08 – Implementierung
09 – Testfälle
10 – Testergebnisse
11 – Bekannte Einschränkungen
12 – Offene Punkte
13 – Abschlussbericht
14 – Abnahmestatus

Abnahmestatus:

- OFFEN
- IN PLANUNG
- PLANUNG ABGENOMMEN
- IMPLEMENTIERUNGSBEREIT
- IN IMPLEMENTIERUNG
- IMPLEMENTIERT
- IN PRÜFUNG
- TECHNISCH ABGENOMMEN
- ABGESCHLOSSEN
- BLOCKIERT

Eine abgeschlossene Planung ist nicht automatisch
eine technisch abgeschlossene Implementierung.


==================================================
37. VORGESCHLAGENE PLANUNGSORDNER
==================================================

OPENWEBUI TRAINING/
|
+-- LMMS Steuerung/
    |
    +-- MASTERPLAN_LMMS_STEUERUNG_V2.md
    +-- IST_STAND.md
    +-- ARCHITEKTUR.md
    +-- API_WERKZEUGLISTE.md
    +-- PLUGIN_REGISTRY_PLAN.md
    +-- UI_KONZEPT.md
    +-- MUSIKWISSEN_PLAN.md
    +-- ABNAHMEKRITERIEN.md
    |
    +-- F01/
    |   +-- AP01/
    |   +-- AP02/
    |   +-- AP03/
    |   +-- AP04/
    |   +-- AP05/
    |
    +-- F02/
    |   +-- AP06/
    |   +-- AP07/
    |   +-- AP08/
    |   +-- AP09/
    |   +-- AP10/
    |
    +-- F03/
    |   +-- AP11/
    |   +-- AP12/
    |   +-- AP13/
    |   +-- AP14/
    |   +-- AP15/
    |
    +-- F04/
    |   +-- AP16/
    |   +-- AP17/
    |   +-- AP18/
    |   +-- AP19/
    |   +-- AP20/
    |
    +-- F05/
    |   +-- AP21/
    |   +-- AP22/
    |   +-- AP23/
    |   +-- AP24/
    |   +-- AP25/
    |
    +-- F06/
    |   +-- AP26/
    |   +-- AP27/
    |   +-- AP28/
    |   +-- AP29/
    |   +-- AP30/
    |
    +-- F07/
    |   +-- AP31/
    |   +-- AP32/
    |   +-- AP33/
    |   +-- AP34/
    |   +-- AP35/
    |
    +-- F08/
        +-- AP36/
        +-- AP37/
        +-- AP38/
        +-- AP39/
        +-- AP40/

Dies ist die vorgeschlagene Planungsstruktur.

Vorhandene Ordner, Dateien und Implementierungen
werden vor Änderungen geprüft.

Die tatsächlichen Quellcode-Module verbleiben
in der bestehenden technischen Projektstruktur,
sofern keine begründete Umstrukturierung nötig ist.


==================================================
38. ABSCHLIESSENDE DEFINITION OF DONE
==================================================

Die LMMS-Steuerung gilt erst dann als vollständig
abgenommen, wenn die definierten Anforderungen
technisch umgesetzt und nachweislich geprüft
wurden.

[ ] Automatischer bedarfsgesteuerter Start
[ ] Automatisches geordnetes Beenden
[ ] Deutsche Prompt-Steuerung
[ ] Englische Prompt-Steuerung
[ ] Gemeinsamer Projektzustand
[ ] Projektübersicht
[ ] Interaktiver Beat-Editor
[ ] Tickfelder
[ ] Piano-Roll
[ ] Instrumentenbrowser
[ ] SoundFont-Integration
[ ] Sample-Editor
[ ] Eigene Synthesizer-Klänge
[ ] Riser-Generator
[ ] Impact-Generator
[ ] Drone-Generator
[ ] Ostinato-Generator
[ ] Arpeggio-Generator
[ ] Akkordgenerator
[ ] Melodiegenerator
[ ] Bassline-Generator
[ ] Song-Editor
[ ] Automations-Editor
[ ] Mixer
[ ] Effektsteuerung
[ ] Generische Plugin-Registry
[ ] Musikalischer Ideengeber
[ ] Wissensbibliothek
[ ] Klangbibliothek
[ ] Audiovorschau
[ ] A/B-Vergleich
[ ] Audioanalyse
[ ] Projektversionen
[ ] Undo und Redo
[ ] Backup
[ ] Recovery
[ ] Konflikterkennung
[ ] Kontrolliertes Lernen
[ ] Audioexport
[ ] MIDI-Export
[ ] Stem-Export
[ ] Loop-Export
[ ] Dynamische Spielmusik
[ ] Integration in NEXUS
[ ] Technische Dokumentation
[ ] Vollständige Gesamtabnahme

Technisch nicht erschließbare Funktionen werden
als Einschränkungen dokumentiert und nicht als
fertig markiert.


==================================================
39. ERSTER KONKRETER IMPLEMENTIERUNGSAUFTRAG
==================================================

Beginne mit F01/AP01.

Untersuche die vorhandene LMMS-Steuerung im
Projekt OPENWEBUI TRAINING und die bestehende
Musik-Pipeline.

Ermittle:

- Was bereits funktioniert
- Welche Schnittstellen existieren
- Welche Funktionen fehlen
- Welche Fehler vorhanden sind
- Welche Module wiederverwendet werden können
- Welche Plugins verfügbar sind
- Welche OpenWebUI-Oberflächen technisch
  umgesetzt werden können
- Welche LMMS-Funktionen direkt steuerbar sind
- Welche Funktionen Adapter benötigen
- Welche Funktionen eine spätere Bridge benötigen

Erstelle anschließend einen vollständigen
Ist-Stand mit Funktionsmatrix und technischen
Prüfnachweisen.

Arbeite danach die Detailplanung für AP02 bis
AP05 aus.

Die erste praktisch nutzbare Erweiterung nach
der technischen Grundlage ist der Beat-Editor
mit interaktiven Tickfeldern, Instrumentenauswahl
und Audiovorschau.

Keine unnötige Neuinstallation.
Keine parallele Musik-API.
Keine Beschädigung vorhandener Funktionen.
Keine erfundenen Erfolgsmeldungen.
Keine vorzeitige technische Abnahme.


==================================================
40. LANGFRISTIGES GESAMTZIEL
==================================================

NEXUS Music Studio soll eine eigenständige,
intelligente Musikproduktionsoberfläche innerhalb
von OpenWebUI werden.

Der Benutzer beschreibt eine musikalische Idee.

NEXUS unterstützt ihn bei:

- Auswahl geeigneter Instrumente
- Rhythmusgestaltung
- Beat-Erstellung
- Komposition
- Harmonisierung
- Klangdesign
- Synthese
- Arrangement
- Modulation
- Automation
- Mixing
- Audioanalyse
- Verbesserung
- Speicherung
- Export

Die KI übernimmt die technische Übersetzung.

Der Benutzer behält die kreative Kontrolle.

LMMS bildet gemeinsam mit den bereits vorhandenen
Audiowerkzeugen die technische Produktionsbasis.

Das langfristige Ziel ist nicht lediglich eine
Fernsteuerung von LMMS, sondern ein vollständiger,
modularer und erweiterbarer musikalischer
Arbeitsbereich innerhalb von NEXUS.


==================================================
ENDE DES MASTERPLANS
==================================================
