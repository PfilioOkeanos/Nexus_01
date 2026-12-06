# NEXUS – Masterplan Sound-Pipeline

**Version:** 1.0  
**Projektverzeichnis:** `E:\AI Programms\Musik_Pipeline`  
**Bedienoberfläche:** OpenWebUI  
**Betriebssystem:** Windows 11  
**Status:** Planung – Implementierung ausstehend

---

## 01 – Übergeordnetes Ziel

Entwicklung einer modularen, möglichst vollständig lokalen und kostenfreien KI-Audioproduktionspipeline.

Der Benutzer soll sämtliche wesentlichen Produktionsschritte über OpenWebUI steuern können, ohne die beteiligten Programme manuell öffnen zu müssen.

Die Pipeline muss Musik, Sprache, Dialoge, Geräusche, Atmosphären und Soundeffekte sowohl einzeln als auch kombiniert produzieren können.

Jede erzeugte Komponente muss unabhängig gespeichert, bearbeitet, regeneriert, ausgetauscht und exportiert werden können.

## 02 – Verbindliche Grundanforderungen

- Ein zentraler Starter.
- Automatischer bedarfsgesteuerter Programmstart.
- Automatische Modellwahl entsprechend der Aufgabe.
- Gemeinsame Projektverwaltung.
- Steuerung durch Text- und Sprachbefehle.
- Aufnahme der tatsächlichen Benutzerstimme.
- Bearbeitung und Transformation vorhandener Stimmen.
- Generierung neuer Stimmen.
- Mehrspurige Musikkomposition.
- Editierbare Noten und Instrumente.
- Gemeinsame Audio-Timeline.
- Synchronisierte Einzelspuren.
- Automatisches Speichern und Wiederherstellen.
- Fortsetzung unterbrochener Aufträge.
- Keine unnötigen kostenpflichtigen Dienste.
- Keine doppelten Installationen.
- Vorbereitung auf spätere Agentensteuerung.

---

# BAUPHASE 01 – Bestandsaufnahme und Foundation

## AP01.01 – Vorhandene Programme prüfen

Vorhandene Installationen, Versionen, Modellvarianten, Schnittstellen und Startdateien erfassen.

Zu prüfen:

- OpenWebUI
- Ollama
- Qwen3-TTS
- MOSS
- FFmpeg
- FFprobe
- LMMS
- Audacity
- Applio
- Whisper
- Piper
- ACE-Step, sofern vorhanden
- Python
- FastAPI
- Uvicorn

Keine funktionierende Installation ersetzen, bevor ein tatsächlicher Bedarf nachgewiesen wurde.

## AP01.02 – Fehlende Komponenten ergänzen

- Pretty MIDI
- NumPy
- SoundFile
- Pydantic
- SoundFont-Instrumentenbibliothek
- Optional Mido für erweiterte MIDI-Steuerung

Bereits vorhandene Python-Umgebungen auf Wiederverwendbarkeit prüfen. Bei inkompatiblen Abhängigkeiten getrennte Umgebungen verwenden.

## AP01.03 – Audio Manager entwickeln

Zentralen Verwaltungsdienst erstellen.

Aufgaben:

- Programme registrieren.
- Schnittstellen verwalten.
- Verfügbarkeit prüfen.
- Programme automatisch starten und beenden.
- Modelle laden und entladen.
- GPU-, VRAM- und RAM-Auslastung berücksichtigen.
- Aufträge priorisieren.
- Fehler protokollieren.
- Unterbrochene Aufträge wiederherstellen.
- Ergebnisse eindeutig einem Projekt zuordnen.

## AP01.04 – Zentralen Starter erweitern

Ein einziger Starter soll die Sound-Pipeline verfügbar machen.

Nicht benötigte Programme und Modelle bleiben deaktiviert.

Nach Abschluss werden Ergebnisse gespeichert und nicht mehr benötigte Ressourcen freigegeben.

---

# BAUPHASE 02 – Musikproduktion mit LMMS

## AP02.01 – LMMS Bridge entwickeln

Eine lokale Schnittstelle zwischen NEXUS und LMMS aufbauen.

Die Schnittstelle verwendet MIDI-Erzeugung, versionierte LMMS-Projektvorlagen und unterstützte Kommandozeilenfunktionen.

Keine Abhängigkeit von unzuverlässiger Maus- oder Tastaturautomatisierung, sofern eine programmatische Lösung möglich ist.

## AP02.02 – KI-Kompositionssystem

Die KI soll folgende Eigenschaften bestimmen und bearbeiten können:

- Genre
- Stimmung
- Tempo
- Tonart
- Tonleiter
- Akkorde
- Melodie
- Harmonie
- Rhythmus
- Taktart
- Notenlänge
- Anschlagstärke
- Instrumentierung
- Spannungsaufbau
- Höhepunkte
- Übergänge
- Wiederholungen
- Musikalische Auflösung

Die Komposition wird zunächst in einem validierbaren strukturierten Datenformat gespeichert und anschließend in MIDI und LMMS-Projektdaten übersetzt.

## AP02.03 – Mehrspursystem

Jedes Instrument erhält eine eigenständige Spur.

Beispielsweise:

- Klavier
- Bass
- Schlagzeug
- Streicher
- Blasinstrumente
- Synthesizer
- Chor
- Atmosphärische Instrumente
- Percussion

Jede Spur besitzt eigene Noten, Instrumenteneinstellungen, Zeitpositionen, Lautstärke, Panorama und Effekte.

## AP02.04 – Musikbearbeitung

Folgende Befehle müssen über OpenWebUI möglich sein:

- Neue Instrumentenspur hinzufügen.
- Instrument ersetzen.
- Einzelne Noten verändern.
- Musik verlängern.
- Tempo verändern.
- Spannung erhöhen oder reduzieren.
- Abschnitt neu komponieren.
- Musikalischen Übergang ergänzen.
- Musikschleifen erzeugen.
- Nur eine ausgewählte Spur regenerieren.

Andere Spuren dürfen durch diese Änderungen nicht unbeabsichtigt verändert werden.

## AP02.05 – Instrumentenbibliothek

Kostenfreie virtuelle Instrumente, SoundFonts und geeignete Samples zentral verwalten.

Für jede Bibliothek Herkunft, Lizenz, Instrumentenklasse und kommerzielle Nutzbarkeit dokumentieren.

---

# BAUPHASE 03 – Mikrofonaufnahme und Benutzerstimme

## AP03.01 – Mikrofonsteuerung in OpenWebUI

Einen eigenen Aufnahmemodus für Audioproduktion bereitstellen.

Funktionen:

- Mikrofon auswählen.
- Eingangslautstärke anzeigen.
- Aufnahme starten.
- Aufnahme pausieren.
- Aufnahme fortsetzen.
- Aufnahme beenden.
- Aufnahme anhören.
- Aufnahme wiederholen.
- Aufnahme speichern.
- Aufnahme verwerfen.

Diktierfunktion und tatsächliche Sprachaufnahme müssen getrennte Betriebsmodi sein.

## AP03.02 – Originalaufnahme sichern

Jede Aufnahme wird vor der Bearbeitung als unveränderte Originaldatei gespeichert.

Bearbeitete Dateien dürfen das Original niemals überschreiben.

## AP03.03 – Automatische Audioanalyse

Nach der Aufnahme folgende Eigenschaften prüfen:

- Lautstärke
- Hintergrundgeräusche
- Übersteuerung
- Stille
- Sprachverständlichkeit
- Tonhöhe
- Aufnahmequalität
- Pausen und Dauer

Probleme erkennen und geeignete Korrekturen vorschlagen.

## AP03.04 – Interaktive Bearbeitungsauswahl

Nach jeder Aufnahme soll OpenWebUI geeignete Bearbeitungsoptionen anbieten.

Verfügbare Optionen:

- Stimme unverändert übernehmen.
- Stimme reinigen.
- Hintergrundgeräusche reduzieren.
- Atemgeräusche reduzieren.
- Lautstärke normalisieren.
- Stimme tiefer machen.
- Stimme höher machen.
- Stimme wärmer machen.
- Stimme kräftiger machen.
- Stimme verzerren.
- Stimme in eine Roboterstimme umwandeln.
- Stimme in eine Alien-Stimme umwandeln.
- Radio- oder Funkeffekt hinzufügen.
- Flüstereffekt erzeugen.
- Hall hinzufügen.
- Echo hinzufügen.
- Andere autorisierte Stimme verwenden.
- Neue synthetische Stimme erzeugen.

Vor der endgültigen Übernahme eine Vorschau erzeugen.

---

# BAUPHASE 04 – KI-Stimmen und Charakterdialoge

## AP04.01 – Qwen3-TTS anbinden

Verfügbare Modellvarianten registrieren.

Unterstützen, soweit vom jeweiligen Modell verfügbar:

- Text-zu-Sprache
- Voice Design
- Voice Cloning
- Emotionale Sprachausgabe
- Mehrsprachigkeit
- Charakterstimmen

## AP04.02 – MOSS anbinden

MOSS als alternativen Anbieter für Sprachproduktion, Dialoge und gegebenenfalls Soundeffekte integrieren.

Funktionen entsprechend den tatsächlich installierten Modellvarianten freischalten.

## AP04.03 – Applio anbinden

Vorhandene Sprachaufnahmen in andere autorisierte Stimmen transformieren.

Dabei nach Möglichkeit erhalten:

- Gesprochenen Inhalt
- Sprechgeschwindigkeit
- Betonung
- Sprachrhythmus
- Emotionale Ausdrucksweise
- Pausen

## AP04.04 – Stimmenbibliothek

Wiederverwendbare Stimmenprofile speichern.

Jedes Profil enthält:

- Eindeutige Stimmen-ID
- Charaktername
- Beschreibung
- Sprachvarianten
- Modellzuordnung
- Referenzaufnahme
- Bearbeitungseinstellungen
- Emotionale Varianten
- Nutzungsberechtigung

Stimmklone nur mit entsprechender Berechtigung anlegen.

## AP04.05 – Dialogproduktion

Mehrere Charaktere innerhalb einer Szene verwalten.

Jeder Charakter erhält eine eigene Dialogspur.

Unterstützt werden:

- Gespräche
- Monologe
- Erzähler
- Hintergrundgespräche
- Funksprüche
- Schreie
- Flüstern
- Emotionale Dialoge
- Fremdartige Stimmen

Jeder Dialogabschnitt muss einzeln regeneriert und ausgetauscht werden können.

---

# BAUPHASE 05 – Soundeffekte und Atmosphären

## AP05.01 – Geräuschbibliothek

Zentrale Verwaltung für:

- Naturgeräusche
- Tiergeräusche
- Maschinen
- Fahrzeuge
- Schritte
- Türen
- Waffen- und Kampfgeräusche für Spiel und Film
- Technische Geräte
- Weltraumgeräusche
- Wetter
- Alien-Geräusche
- Benutzeraufnahmen

## AP05.02 – KI-Soundgenerierung

Vorhandene Modelle auf ihre Soundeffektfähigkeiten prüfen.

Nur wenn wesentliche Funktionen fehlen, ein zusätzliches spezialisiertes Audio-KI-Modell evaluieren.

## AP05.03 – Atmosphärische Soundlandschaften

Mehrere unabhängige Geräuschschichten erzeugen.

Beispielsweise Wind, Regen, Schritte, entfernte Maschinen und Hintergrundatmosphäre.

Jede Schicht wird als eigene Spur gespeichert.

## AP05.04 – Geräuschbearbeitung

- Tonhöhe
- Geschwindigkeit
- Länge
- Hall
- Echo
- Equalizer
- Kompression
- Verzerrung
- Räumliche Verteilung
- Ein- und Ausblendungen
- Nahtlose Wiederholung

---

# BAUPHASE 06 – Zentrales Audio-Timeline-System

## AP06.01 – Gemeinsames Zeitmodell

Musik, Sprache und Soundeffekte auf einer gemeinsamen Zeitachse verwalten.

Zeitpositionen müssen präzise und unabhängig von den beteiligten Programmen gespeichert werden.

Die zentrale Timeline bildet die Grundlage für die Synchronisation aller Komponenten.

## AP06.02 – Spurverwaltung

Jede Spur besitzt:

- Stabile Spur-ID
- Spurname
- Spurtyp
- Startzeit
- Endzeit
- Quelldatei
- Versionsnummer
- Lautstärke
- Panorama
- Effekte
- Ein- und Ausblendungen
- Stummschaltung
- Solo-Funktion
- Bearbeitungsstatus

## AP06.03 – Automatische Integration

Aufgenommene und generierte Stimmen automatisch in das Musikprojekt beziehungsweise dessen übergeordnete Audio-Timeline integrieren.

Die Sprache darf nicht dauerhaft mit der Musik verschmolzen werden.

## AP06.04 – Automatisches Mixing

- Sprachverständlichkeit sicherstellen.
- Musik während Dialogen absenken.
- Übersteuerung vermeiden.
- Lautstärkeverhältnisse ausgleichen.
- Übergänge bearbeiten.
- Effekte und Hall abstimmen.
- Gesamtmix erzeugen.

Die ursprünglichen Spuren bleiben unabhängig erhalten.

## AP06.05 – Nichtdestruktive Bearbeitung

Jede Veränderung erzeugt eine nachvollziehbare Version.

Einzelne Spuren können zurückgesetzt, ausgetauscht oder neu generiert werden, ohne das gesamte Projekt erneut erzeugen zu müssen.

---

# BAUPHASE 07 – Sound Studio in OpenWebUI

## AP07.01 – Bedienoberfläche

Ein integriertes Sound-Studio-Bedienmodul für OpenWebUI entwickeln.

Benötigte Bereiche:

- Projektverwaltung
- Mikrofonaufnahme
- Musikgenerierung
- Instrumentenauswahl
- Stimmenbibliothek
- Stimmenbearbeitung
- Soundeffekte
- Audio-Timeline
- Spurverwaltung
- Audioplayer
- Mischpult
- Exportverwaltung

## AP07.02 – Sprachsteuerung

Arbeitsaufträge in natürlicher Sprache entgegennehmen.

Beispiele:

„Erstelle mir zwei Minuten bedrohliche Hintergrundmusik.“

„Nimm meine Stimme auf und mache daraus eine ältere Alien-Stimme.“

„Füge meine Aufnahme ab Sekunde 25 ein.“

„Ersetze nur die Streicher durch einen tiefen Synthesizer.“

„Mache die Musik leiser, sobald gesprochen wird.“

„Exportiere alle Spuren für DaVinci Resolve.“

## AP07.03 – Interaktive Auswahlmöglichkeiten

Neben Chatbefehlen auch grafische Einstellungen bereitstellen.

- Regler
- Auswahlfelder
- Schaltflächen
- Audiovorschauen
- Vergleich mehrerer Varianten
- Bestätigungsdialoge

## AP07.04 – Auftragsstatus

Fortschritt, aktive Programme, Fehler, aktuelle Arbeitsschritte und erzeugte Dateien anzeigen.

Laufende Aufträge müssen abgebrochen oder nach einem Neustart kontrolliert fortgesetzt werden können.

---

# BAUPHASE 08 – DaVinci- und Unreal-Export

## AP08.01 – Standardisiertes Exportformat

Standardmäßig verwenden:

- WAV PCM
- 48.000 Hz
- 24 Bit
- Mono für geeignete Dialogspuren
- Stereo für Musik und geeignete Atmosphären

Bei abweichenden nativen Renderformaten kontrollierte Konvertierung mit FFmpeg durchführen.

## AP08.02 – Synchronisierter Einzelspurexport

Alle exportierten Spuren beginnen am gleichen definierten Projektzeitpunkt.

Nicht belegte Bereiche werden bei vollständigen Timeline-Spuren mit Stille aufgefüllt.

Dadurch bleiben alle Spuren in DaVinci ohne manuelle zeitliche Neuausrichtung synchron.

## AP08.03 – Exportpaket

Jedes vollständige Projekt enthält:

- Gesamtmix
- Einzelne Instrumentenspuren
- Einzelne Dialogspuren
- Einzelne Geräuschspuren
- Einzelne Atmosphärenspuren
- Unbearbeitete Sprachaufnahmen
- Bearbeitete Sprachaufnahmen
- MIDI-Dateien
- LMMS-Projektdatei
- Timeline-Manifest
- Exportinformationen
- Lizenzinformationen

## AP08.04 – Austausch einzelner Spuren

Stabile Spur-IDs und Dateinamenkonventionen verwenden.

Eine neu generierte Spur muss dieselbe definierte Zeitbasis behalten.

Dadurch kann sie später in DaVinci gezielt ersetzt werden.

## AP08.05 – Unreal-Exportprofil

Zusätzliche Exporteinstellungen für:

- Dynamische Spielmusik
- MetaSounds
- Nahtlose Loops
- Charakterdialoge
- Einzelgeräusche
- Umgebungsgeräusche

---

# BAUPHASE 09 – Qualitätssicherung und Abnahme

## Verbindlicher Integrationstest

Ein vollständiges Testprojekt über OpenWebUI erstellen.

1. Eine 60-sekündige Musikkomposition erzeugen.
2. Mindestens fünf unabhängige Instrumentenspuren erstellen.
3. Benutzerstimme über das Mikrofon aufnehmen.
4. Drei unterschiedliche Stimmbearbeitungen anbieten.
5. Eine Variante auswählen und anhören.
6. Eine zusätzliche synthetische Charakterstimme generieren.
7. Beide Stimmen zeitlich in das Projekt integrieren.
8. Zwei unterschiedliche Soundeffekte hinzufügen.
9. Gesamtmix erstellen.
10. Ein Instrument unabhängig austauschen.
11. Einen Dialogabschnitt unabhängig regenerieren.
12. Alle Spuren synchronisiert exportieren.
13. In DaVinci Resolve importieren.
14. Spuren erfolgreich unabhängig bearbeiten und austauschen.
15. Projekt schließen, erneut öffnen und weiterbearbeiten.

## Abnahmekriterien

- Vollständige Steuerung über OpenWebUI.
- Keine manuelle Mehrfachstartprozedur.
- Keine Überschreibung der Originalaufnahmen.
- Keine unbeabsichtigte Änderung anderer Spuren.
- Keine fehlenden Quelldateien.
- Korrekte Synchronisation.
- Funktionsfähige Vorschau.
- Vollständiger Einzelspurexport.
- Erfolgreiche Wiederherstellung.
- Dokumentierte Modell- und Instrumentenlizenzen.
- Keine unkontrollierten Programm- oder Systemänderungen.

---

# BAUPHASE 10 – Vorbereitung zukünftiger Audio-Agenten

Diese Phase zunächst nur architektonisch vorbereiten.

Spätere spezialisierte Agenten:

- Musikkomponist
- Dialogproduzent
- Stimmenentwickler
- Sounddesigner
- Audio-Mixing-Agent
- Audio-Qualitätsprüfer
- DaVinci-Integrationsagent
- Unreal-Audio-Agent

Der spätere DaVinci-Agent soll freigegebene Projekte öffnen, Audiospuren importieren, zuordnen, synchronisieren und gezielt ersetzen können.

Änderungen an bestehenden DaVinci-Projekten erfordern eine kontrollierte Freigabe und Wiederherstellungsmöglichkeit.

## Implementierungsregeln

Jedes Arbeitspaket separat implementieren, testen und dokumentieren.

Nach jeder Bauphase einen Abschlussbericht erstellen.

Vorhandene Programme und funktionierende Module erhalten.

Keine vollständige Neuinstallation der bestehenden Musikpipeline durchführen.

Die Implementierung gilt erst nach nachgewiesenen Integrationstests als abgeschlossen.