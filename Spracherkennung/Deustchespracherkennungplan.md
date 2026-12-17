# NEXUS – MASTERPLAN SPRACHERKENNUNG UND GEDANKENREKORDER

**Version:** 1.0  
**Stand:** 08.12.2026  
**Projekt:** OPENWEBUI TRAINING  
**Zielplattform:** Windows 11  
**Projektsprache:** Deutsch  
**Status:** Technischer Planungsentwurf zur Implementierung

---

# 01. Übergeordnetes Ziel

NEXUS erhält ein zentrales, lokal betriebenes Sprachsystem, das sämtliche sprachbezogenen Aufgaben innerhalb der bestehenden Infrastruktur übernimmt.

Es werden keine voneinander unabhängigen Spracherkennungssysteme für einzelne Programme aufgebaut.

Das Sprachsystem soll durch NEXUS verwaltet, bedarfsgesteuert gestartet, überwacht und beendet werden.

## 01.01 Hauptfunktionen

- Deutsche Spracherkennung mit hoher Genauigkeit.
- Unterstützung englischer Sprache.
- Automatische Aufnahme gesprochener Gedanken.
- Speicherung einzelner Ideen ohne durchgehende Audioaufzeichnung.
- Persönliches Gedankenarchiv.
- Automatische und manuelle Kategorisierung.
- Durchsuchbare Sprachaufzeichnungen.
- Persönliches Projektwörterbuch.
- Lernfähiges Korrekturwörterbuch.
- Sprachsteuerung angeschlossener Programme.
- Diktierfunktion innerhalb von OpenWebUI.
- Interaktiver Sprachchat.
- Verbindung mit vorhandener Sprachausgabe.
- Ressourcenorientierte Modellverwaltung.
- Wiederherstellung nach Programm- oder Systemabstürzen.
- Unterstützung späterer NEXUS-Agenten.

## 01.02 Grundregeln

1. Deutsch besitzt höchste Priorität.
2. Keine verpflichtenden kostenpflichtigen Dienste.
3. Keine zusätzlichen Abonnements.
4. Lokale Verarbeitung als Standard.
5. Vorhandene Installationen werden wiederverwendet.
6. Ein zentraler NEXUS-Starter verwaltet sämtliche Dienste.
7. Keine unnötigen dauerhaft geladenen KI-Modelle.
8. Keine automatische Ausführung diktierter Gedanken.
9. Originaldaten dürfen nicht unbemerkt verändert werden.
10. Sämtliche wichtigen Einstellungen müssen ohne Programmcode bedienbar sein.
11. Keine ungefragte Übertragung von Sprachaufnahmen an externe Anbieter.
12. Keine Veröffentlichung persönlicher Aufnahmen oder Wörterbücher auf GitHub.

---

# 02. Technischer Bestand und Vorprüfung

## 02.01 Bekannte Projektverzeichnisse

NEXUS-Entwicklungsprojekt:

`E:\AI Programms\VSCODE PLANUNG\OPENWEBUI TRAINING`

Bestehende Musik- und Audiopipeline:

`E:\AI Programms\Musik_Pipeline`

Bekannte Python-Werkzeugumgebung:

`E:\AI Programms\Musik_Pipeline\03_Umgebungen\werkzeuge\Scripts\python.exe`

Diese Pfade sind vor der Umsetzung zu überprüfen.

## 02.02 Bekannte vorhandene Komponenten

- OpenWebUI
- Ollama
- Whisper beziehungsweise bestehende STT-Anbindung
- Piper
- FFmpeg
- Sounddevice
- SoundFile
- NumPy
- FastAPI
- Uvicorn
- Audacity
- Applio
- Qwen3TTS
- Bestehender zentraler NEXUS-Starter

Der tatsächliche Installations- und Funktionsstand ist noch zu ermitteln.

## 02.03 Verpflichtende Systemanalyse

Vor jeder Installation sind folgende Punkte zu prüfen:

- Vorhandene Python-Versionen.
- Virtuelle Python-Umgebungen.
- Installierte Pakete und Paketversionen.
- Vorhandene Whisper-Modelle.
- Modellcache und Speicherorte.
- CUDA-Kompatibilität.
- GPU-Modell und verfügbarer VRAM.
- Arbeitsspeicher.
- Prozessor und verfügbare CPU-Kerne.
- Vorhandene Mikrofone.
- Unterstützte Audio-Abtastraten.
- OpenWebUI-Version.
- Native Installation oder Containerbetrieb.
- Vorhandene NEXUS-APIs.
- Bereits belegte Ports.
- Bestehende Start- und Stoppskripte.
- Vorhandene Protokollierung.
- Bestehende Wissensbank-Schnittstellen.

Ergebnisdatei:

`IST_ANALYSE_SPEECH_CORE.md`

Keine bestehende funktionierende Installation darf ohne nachvollziehbaren Grund ersetzt werden.

---

# 03. Auswahl der Spracherkennungsmodelle

## 03.01 Primäres deutsches Modell

Modell:

`primeline/whisper-large-v3-turbo-german`

Quelle:

https://huggingface.co/primeline/whisper-large-v3-turbo-german

Eigenschaften:

- Speziell auf deutsche Spracherkennung nachtrainiert.
- 809 Millionen Parameter.
- Originalmodell mit Apache-2.0-Lizenz laut Modellkarte.
- Geeignet für lokale Inferenz.
- Unterstützung durch Transformers.
- Konvertierung für CTranslate2 zu prüfen.
- Quantisierte Ausführung zu testen.

Das Modell ist der bevorzugte Kandidat, wird jedoch erst nach einem eigenen Qualitäts- und Leistungstest als Standard freigegeben.

## 03.02 Vergleichs- und Rückfallmodelle

- Whisper Large V3 Turbo.
- Whisper Large V3 German.
- Distil Whisper Large V3 German.
- Whisper Small.
- Whisper Base.

Für englische Sprache ist bei Bedarf ein allgemeines mehrsprachiges Whisper-Modell vorzusehen.

Es dürfen nicht gleichzeitig mehrere große STT-Modelle ohne tatsächlichen Bedarf geladen werden.

## 03.03 Modellprofile

**Qualitätsmodus**

- Höchstmögliche deutsche Erkennungsqualität.
- Geeignet für Storys, Dialoge und komplexe Projektbeschreibungen.

**Standardmodus**

- Ausgewogenes Verhältnis zwischen Geschwindigkeit, Genauigkeit und Ressourcenverbrauch.

**Performancemodus**

- Kleineres oder stärker quantisiertes Modell.
- Geeignet bei hoher Auslastung durch Blender, Unreal Engine oder ComfyUI.

**CPU-Modus**

- Verarbeitung ohne GPU.
- Geeignet bei belegtem Grafikspeicher.
- CPU-Threads konfigurierbar.

## 03.04 Modellverwaltung

- Modelle nur einmal herunterladen.
- Zentraler Modellcache.
- Modellrevisionen dokumentieren.
- Lizenz und Herkunft dokumentieren.
- Prüfsummen hinterlegen, soweit verfügbar.
- Modellwechsel über die Oberfläche ermöglichen.
- Modelle bei Bedarf laden.
- Modelle nach Leerlauf entladen.
- Unvollständige Downloads erkennen.
- Offlinebetrieb nach Installation ermöglichen.
- Keine automatische Ausführung nicht vertrauenswürdigen Modellcodes.

Die kommerzielle Nutzbarkeit aller Modellgewichte und Konvertierungen muss vor ihrer produktiven Verwendung geprüft werden.

---

# 04. NEXUS Speech Core

Der Speech Core ist der zentrale Sprachdienst.

Er stellt eine gemeinsame Infrastruktur für alle angeschlossenen Anwendungen bereit.

## 04.01 Verantwortlichkeiten

- Mikrofonverwaltung.
- Audioeingabe.
- Audioformatkonvertierung.
- Sprachaktivierung.
- Segmentierung von Sprachaufnahmen.
- Aufnahmezustände.
- Modellverwaltung.
- Spracherkennung.
- Zeitstempel.
- Wörterbuchverwaltung.
- Korrekturen.
- Weiterleitung an Zielmodule.
- Fehlerbehandlung.
- Warteschlangenverwaltung.
- Ressourcenüberwachung.
- Bereitstellung der lokalen API.

## 04.02 Modulaufteilung

- AudioCapture
- AudioDeviceManager
- VoiceActivityDetector
- RecordingSessionManager
- AudioSegmenter
- TranscriptionEngine
- ModelManager
- DictionaryManager
- CorrectionEngine
- TranscriptRouter
- ThoughtArchive
- SpeechAPI
- ResourceManager
- RecoveryManager
- SpeechSettings
- Diagnostics

Diese Namen sind Architekturvorschläge und an vorhandene NEXUS-Konventionen anzupassen.

## 04.03 Zentrale Verarbeitungskette

Mikrofon → AudioCapture → VAD → Sprachsegment → Auftragswarteschlange → STT-Modell → Rohtranskript → Wörterbuchkorrektur → Zielmodul → Speicherung.

Ein Sprachsegment darf nicht durch mehrere unabhängige Systeme unkoordiniert verarbeitet werden.

Alle Sprachmodule verwenden eindeutige Segment-, Sitzungs- und Auftrags-IDs.

---

# 05. Mikrofon- und Audioverwaltung

## 05.01 Mikrofonzugriff

- Automatische Erkennung verfügbarer Eingabegeräte.
- Manuelle Auswahl eines Standardmikrofons.
- Speicherung der Geräteauswahl.
- Erkennung angeschlossener und entfernter Geräte.
- Wiederverbindung nach Geräteverlust.
- Anzeige des aktuellen Eingabepegels.
- Anzeige von Übersteuerungen.
- Mikrofontest.
- Konfigurierbare Eingangsverstärkung.
- Unterstützung mehrerer Audioquellen als spätere Erweiterung.

## 05.02 Audioformate

Das Mikrofon soll mit einer tatsächlich unterstützten Abtastrate geöffnet werden.

Internes STT-Format:

- Mono.
- 16.000 Hz.
- PCM beziehungsweise normalisierte Float32-Daten.
- Resampling, falls das Mikrofon beispielsweise mit 48.000 Hz arbeitet.

Optionale Archivierung:

- FLAC zur platzsparenden verlustfreien Speicherung.
- WAV für Export und Weiterverarbeitung.

## 05.03 Ringpuffer

Ein kurzer Ringpuffer im Arbeitsspeicher verhindert das Abschneiden erster Wörter.

Standardwert:

- 500 Millisekunden Vorlauf.

Einstellbereich:

- 200 bis 2.000 Millisekunden.

Inaktive Audiodaten werden überschrieben und nicht dauerhaft gespeichert.

Die Mikrofonüberwachung darf keine unbeschränkte Speicherbelegung verursachen.

---

# 06. Automatische Sprachaktivierung

## 06.01 Technologie

Silero VAD dient zur Erkennung von Sprachabschnitten.

Bevorzugt wird eine ressourcenschonende ONNX-Ausführung geprüft.

Die Sprachaktivierung muss ohne dauerhaft geladenes großes Whisper-Modell funktionieren.

## 06.02 Aufnahmemodi

### Modus A – Gedanken automatisch aufnehmen

- Mikrofon wird überwacht.
- Erkennung von Sprache startet eine Aufnahmesitzung.
- Kurze Sprechpausen unterbrechen den Gedanken nicht.
- Nach längerer Stille wird die Aufnahme abgeschlossen.
- Das Sprachsegment wird transkribiert und archiviert.
- Es erfolgt keine automatische Befehlsausführung.

### Modus B – Aktivierungswort

Beispiel:

„NEXUS, neue Idee.“

Erst nach erkanntem Aktivierungswort wird der folgende Sprachabschnitt als gewünschte Aufnahme verarbeitet.

Ein eigener Wake-Word-Mechanismus ist hierfür erforderlich. VAD allein kann das Aktivierungswort nicht erkennen.

### Modus C – Push-to-Talk

- Aufnahme startet über eine Tastenkombination.
- Aufnahme endet durch Loslassen oder erneutes Drücken.
- Systemweite Tastenkombination unter Windows.
- Anpassbare Tastenbelegung.

### Modus D – Sprachchat

- Aufnahme wird gezielt an das Chatmodul weitergeleitet.
- Rückfragen und Antworten über die vorhandene NEXUS-Sprachausgabe.
- Keine Vermischung mit dem Gedankenarchiv, sofern nicht ausdrücklich gewünscht.

### Modus E – Programmsteuerung

- Sprachbefehle werden einem ausgewählten Programm zugeordnet.
- Ausführung ausschließlich über definierte Berechtigungen.
- Kritische Aktionen erfordern eine Freigabe.

### Modus F – Datenschutzpause

- Mikrofonüberwachung vollständig deaktivieren.
- Keine VAD-Verarbeitung.
- Keine Audioaufnahme.
- Keine Transkription.
- Eindeutige Statusanzeige.

## 06.03 Ausgangseinstellungen

- VAD-Schwellenwert: 0,5.
- Mindestsprachdauer: 300 ms.
- Sprachvorlauf: 500 ms.
- Nachlauf: 300 ms.
- Gedankensitzung abschließen nach 2,5 Sekunden Stille.
- Maximale technische Segmentlänge: zunächst 30 Sekunden.
- Längere Gedanken als zusammengehörige Sitzung weiterführen.

Diese Werte sind Ausgangswerte und müssen praktisch kalibriert werden.

## 06.04 Schutz vor Fehlauslösungen

- Tastaturgeräusche.
- Lüfter.
- Mausklicks.
- Hintergrundgeräusche.
- Kurze Störgeräusche.
- Wiedergabe von Videos.
- Eigene TTS-Ausgabe von NEXUS.

VAD erkennt Sprache, aber nicht zuverlässig die Absicht des Sprechers.

Für die Vermeidung von Aufnahmeschleifen muss NEXUS während seiner eigenen Sprachausgabe die Aufnahme entsprechend dem gewählten Modus pausieren oder filtern.

Ein späteres Sprecherprofil kann zusätzliche Filterung ermöglichen. Es ist nicht als sicherer Identitätsnachweis zu behandeln.

---

# 07. Deutsche Spracherkennung

## 07.01 Standardparameter

Ausgangskonfiguration:

- Sprache: de.
- Aufgabe: transcribe.
- Übersetzung: deaktiviert.
- Temperatur: zunächst 0.
- Beam Size: zunächst 5.
- Vorheriger Textkontext: kontrolliert und konfigurierbar.
- Wortzeitstempel: nach Bedarf.
- Externe VAD-Segmentierung: aktiv.
- Zusätzliche interne VAD-Filterung: optional.

Doppelte VAD-Filterung darf nicht unbemerkt Wörter oder Satzanfänge entfernen.

## 07.02 Sprachprofile

- Deutsch fest.
- Englisch fest.
- Automatische Spracherkennung.
- Deutsch mit englischen Fachbegriffen.

Deutsch fest ist das Standardprofil des Gedankenrekorders.

## 07.03 Qualitätssicherung

Erkennen und kennzeichnen von:

- Leeren Transkripten.
- Wiederholungsschleifen.
- Unplausiblen Transkripten.
- Erkannten Texten ohne ausreichendes Sprachsignal.
- Ungewöhnlichen Schriftzeichen.
- Niedrigen modellabhängigen Erkennungswerten.
- Unvollständigen Sprachsegmenten.

Fragwürdige Aufnahmen werden als überprüfungsbedürftig markiert und nicht automatisch verworfen.

Modellwerte sind nicht als kalibrierte Wahrscheinlichkeiten für die Richtigkeit eines Wortes darzustellen.

## 07.04 Original und Korrektur

Für jede Aufnahme sind getrennt zu verwalten:

1. Ursprüngliches Audiomaterial, sofern Speicherung aktiviert.
2. Rohtranskript.
3. Wörterbuchkorrigiertes Transkript.
4. Optional sprachlich überarbeiteter Text.
5. Optional zusammengefasste Fassung.

Keine nachträgliche Bearbeitung darf das Rohtranskript unbemerkt überschreiben.

---

# 08. Persönliches Projektwörterbuch

## 08.01 Zielsetzung

NEXUS muss häufig verwendete Eigennamen, technische Ausdrücke und projektspezifische Begriffe zunehmend zuverlässiger erkennen.

## 08.02 Wörterbuchbereiche

### Allgemeine Sprache

- Häufige deutsche Ausdrücke.
- Persönliche Schreibweisen.
- Wiederkehrende Formulierungen.

### APORIA

- APORIA.
- Unter fremden Kronen.
- Speziesnamen.
- Planetennamen.
- Fraktionen.
- Sternensysteme.
- Charaktere.
- Spielmechaniken.
- Eigene Technologien.

### Unreal Engine

- Blueprint.
- Substrate.
- Nanite.
- Lumen.
- Mover.
- Gameplay.
- World Partition.
- HISM.
- ISM.
- Matroschka Framework.
- Traversal.

### Blender

- Outliner.
- Asset Browser.
- UV Mapping.
- Trimsheet.
- Instancing.
- Geometry Nodes.
- Material Slots.

### Audio und Medien

- LMMS.
- DaVinci Resolve.
- Applio.
- Qwen3TTS.
- Synthesizer.
- Ostinato.
- Riser.
- MIDI.

## 08.03 Wörterbuchfunktionen

- Begriffe manuell hinzufügen.
- Begriffe aus vorhandener Wissensbank importieren.
- Falsch erkannte Begriffe korrigieren.
- Synonyme hinterlegen.
- Alternative Schreibweisen verwalten.
- Projektspezifische Wörterbücher auswählen.
- Begriffe exportieren und importieren.
- Änderungen rückgängig machen.
- Wörterbuchversionen verwalten.

## 08.04 Lernmechanismus

Beispiel:

Erkannter Begriff: „D4-Pore“

Korrigierter Begriff: „APORIA“

NEXUS bietet an, diese Korrektur als Wörterbuchregel zu speichern.

Eine gespeicherte Regel kann anschließend:

- Als STT-Kontexthinweis verwendet werden.
- Über unterstützte Hotword-Parameter berücksichtigt werden.
- Kontextabhängige Nachkorrekturen durchführen.
- Bei zukünftigen Aufnahmen vorgeschlagen werden.

Die Lernfunktion darf keine unkontrollierten globalen Textersetzungen durchführen.

Eine Wörterbuchkorrektur ist kein automatisches Nachtrainieren des neuronalen Modells.

Ein späteres tatsächliches Modelltraining ist als separates Arbeitspaket zu behandeln.

---

# 09. Gedankenrekorder

## 09.01 Hauptfunktion

Der Gedankenrekorder ermöglicht das spontane Aussprechen von Ideen während anderer Arbeiten.

Er darf nicht voraussetzen, dass OpenWebUI dauerhaft im Vordergrund geöffnet bleibt.

Der lokale Windows-Aufnahmedienst arbeitet unabhängig vom Browserfenster.

## 09.02 Gespeicherte Informationen

- Eindeutige Aufnahme-ID.
- Sitzungs-ID.
- Datum.
- Uhrzeit.
- Aufnahmedauer.
- Rohtranskript.
- Korrigierter Text.
- Optionaler Audiodateipfad.
- Verwendetes Sprachmodell.
- Sprachprofil.
- Projektzuordnung.
- Kategorie.
- Schlagwörter.
- Bearbeitungsstatus.
- Freigabestatus.
- Erkennungsdiagnostik.
- Änderungsverlauf.

## 09.03 Kategorien

- Allgemeine Gedanken.
- APORIA.
- Story.
- Spezies.
- Planeten.
- Gameplay.
- Unreal Engine.
- Blender.
- Asset-Produktion.
- Musik.
- Sounddesign.
- Video.
- Website.
- NEXUS.
- Programmierung.
- Fehlerberichte.
- Offene Aufgaben.
- Persönliche Notizen.
- Nicht zugeordnet.

Kategorien müssen erweiterbar sein.

## 09.04 Status eines Gedankens

- Neu.
- Ungeprüft.
- Geprüft.
- Korrigiert.
- Kategorisiert.
- Als Aufgabe vorgemerkt.
- Für Wissensbank freigegeben.
- Übernommen.
- Archiviert.
- Gelöscht.

## 09.05 Bedienfunktionen

- Aufnahmen nach Datum anzeigen.
- Volltextsuche.
- Kategorien filtern.
- Favoriten markieren.
- Text bearbeiten.
- Originalaufnahme anhören.
- Gedanken zusammenführen.
- Gedanken teilen.
- Kategorien ändern.
- Einzelne Gedanken exportieren.
- Tagesexport.
- Wochenexport.
- Mehrfachauswahl.
- Freigabe für Wissensbank.
- Umwandlung in einen Entwurf für einen Arbeitsauftrag.
- Löschen einzelner Aufnahmen.

---

# 10. Datenbank und dauerhafte Speicherung

## 10.01 Datenbanktechnologie

SQLite mit überprüfter WAL-Unterstützung.

Volltextsuche über FTS5.

Audiodateien werden vorzugsweise getrennt von der Datenbank gespeichert.

## 10.02 Vorgeschlagene Tabellen

- recording_sessions
- audio_segments
- transcripts
- transcript_revisions
- thoughts
- projects
- categories
- tags
- thought_tags
- dictionary_entries
- correction_rules
- processing_jobs
- model_profiles
- settings
- schema_migrations

Vorhandene NEXUS-Datenbankstrukturen sind zu berücksichtigen.

## 10.03 Speicherstruktur

NEXUS_DATA/SPEECH/

- recordings/
- models/
- archive/
- exports/
- dictionaries/
- database/
- backups/
- logs/
- temp/

Die tatsächlichen Pfade werden über die NEXUS-Konfiguration festgelegt.

Aufnahmen und Datenbanken dürfen nicht versehentlich im öffentlichen Git-Repository landen.

## 10.04 Ausfallsicherheit

- Transaktionen.
- Atomare Dateifertigstellung.
- Wiederherstellung nicht abgeschlossener Aufträge.
- Persistente Verarbeitungswarteschlange.
- Eindeutige Auftrags-IDs.
- Vermeidung doppelter Verarbeitung.
- Integritätsprüfung.
- Versionierte Datenbankschemata.
- Datenbankmigrationen.
- Kontrollierte Backups über SQLite-kompatible Verfahren.
- Speicherplatzüberwachung.

## 10.05 Aufbewahrung

Einstellbare Optionen:

- Audio dauerhaft speichern.
- Audio nach einer definierten Zeit löschen.
- Nur Transkripte speichern.
- Persönliche Aufnahmen separat verwalten.
- Speicherlimit.
- Manuelle Archivierung.
- Vollständige Löschung einzelner Einträge einschließlich zugehöriger Dateien und Suchindexeinträge.

Das Löschen muss vorhandene Sicherungskopien und deren Aufbewahrungsregeln berücksichtigen.

---

# 11. Integration in OpenWebUI

## 11.01 Standard-Spracherkennung

NEXUS stellt einen OpenAI-kompatiblen Transkriptionsendpunkt bereit.

Vorgesehener Endpunkt:

`POST /v1/audio/transcriptions`

Unterstützung:

- Multipart-Dateiupload.
- Modellkennung.
- Sprachparameter.
- JSON-Antwort mit Textfeld.
- Browserübliche Audioformate.
- Sinnvolle Fehlercodes.
- Authentifizierung.
- Konfigurierbare Dateigrößenlimits.

Die tatsächlich installierte OpenWebUI-Version bestimmt den benötigten API-Vertrag.

## 11.02 Beispielkonfiguration

- Speech-to-Text Engine: OpenAI.
- API Base URL: http://127.0.0.1:8765/v1
- STT Model: nexus-stt-de
- Request Format: Multipart Upload.
- API Key: lokal konfigurierter Schlüssel.

Port 8765 ist ein Vorschlag und vor Verwendung auf Konflikte zu prüfen.

Die Einstellung OpenAI bezeichnet hier das API-Protokoll. Die Verarbeitung erfolgt weiterhin lokal.

Bei Containerbetrieb müssen Netzwerkadresse, Bind-Adresse und Firewall entsprechend angepasst werden.

## 11.03 Zusätzliche NEXUS-Endpunkte

Vorgeschlagene Schnittstellen:

- GET /health
- GET /ready
- GET /api/speech/status
- GET /api/speech/devices
- GET /api/speech/models
- GET /api/speech/settings
- PATCH /api/speech/settings
- POST /api/speech/recorder/start
- POST /api/speech/recorder/stop
- POST /api/speech/recorder/pause
- GET /api/speech/thoughts
- GET /api/speech/thoughts/{id}
- PATCH /api/speech/thoughts/{id}
- DELETE /api/speech/thoughts/{id}
- POST /api/speech/thoughts/{id}/approve
- POST /api/speech/thoughts/{id}/export
- GET /api/speech/dictionary
- POST /api/speech/dictionary
- GET /api/speech/jobs
- POST /api/speech/jobs/{id}/retry

Alle Endpunkte sind zu dokumentieren, zu authentifizieren und durch Integrationstests abzusichern.

Vorhandene NEXUS-API-Konventionen haben Vorrang.

---

# 12. Bedienoberfläche innerhalb von NEXUS

## 12.01 Integrationsstrategie

Die Oberfläche soll möglichst ohne umfangreichen Fork von OpenWebUI umgesetzt werden.

Reihenfolge:

1. Vorhandenes NEXUS-Frontend und Erweiterungssystem prüfen.
2. Unterstützte OpenWebUI-Funktionen und Schnittstellen prüfen.
3. Lokales Bedienpanel über vorhandene Integration einbinden.
4. Falls erforderlich, zunächst eine lokale Weboberfläche bereitstellen und aus NEXUS erreichbar machen.
5. Native UI-Erweiterung nur bei begründetem Bedarf.

Ein OpenWebUI-Tool allein kann keine dauerhafte systemweite Mikrofonaufnahme garantieren.

## 12.02 Hauptübersicht

Anzeige:

- Mikrofonstatus.
- Aktueller Aufnahmemodus.
- Aufnahme aktiv oder pausiert.
- Audiopegel.
- Sprachmodell.
- Modellstatus.
- Aktuelle Sprache.
- Offene Transkriptionsaufträge.
- CPU- und GPU-Auslastung.
- Letzte Aufzeichnung.
- Anzahl heutiger Gedanken.
- Speicherverbrauch.

## 12.03 Einstellungsfenster

Bedienelemente:

- Mikrofon auswählen.
- Sprache auswählen.
- Modell auswählen.
- Qualitätsprofil auswählen.
- Automatische Aufnahme aktivieren.
- Mikrofonüberwachung deaktivieren.
- VAD-Empfindlichkeit einstellen.
- Mindestsprachdauer einstellen.
- Pausenlänge einstellen.
- Vorlauf einstellen.
- Nachlauf einstellen.
- Originalaudio speichern.
- Wörterbuch aktivieren.
- Projekt auswählen.
- Speicherlimit einstellen.
- Aufbewahrungszeit einstellen.
- Leerlaufzeit des Modells einstellen.
- CPU- oder GPU-Betrieb auswählen.
- Autostart aktivieren.
- Tastenkombination konfigurieren.

## 12.04 Windows-Integration

- Taskleisten- beziehungsweise Tray-Symbol.
- Sichtbarer Aufnahmestatus.
- Schnellstart und Pause.
- Datenschutzpause.
- Aktuelles Modell anzeigen.
- Gedankenarchiv öffnen.
- Mikrofonprobleme anzeigen.
- Geordnetes Beenden.

Die Tray-Komponente ist nur eine Bedienhilfe und keine eigenständige zweite Sprachpipeline.

---

# 13. Ressourcenverwaltung

## 13.01 Ziel

Der Gedankenrekorder soll parallel zu Blender, Unreal Engine, LMMS, ComfyUI und anderen Programmen einsetzbar sein.

## 13.02 Leerlauf

Im Leerlauf laufen nur erforderliche Komponenten:

- Mikrofonüberwachung, sofern aktiviert.
- Kleines VAD-Modell.
- Lokaler API-Dienst.
- Auftragswarteschlange.
- Statusverwaltung.

Keine dauerhafte LLM-Auswertung.

Kein zwingend dauerhaft geladenes großes Whisper-Modell.

## 13.03 Aktive Verarbeitung

- Sprachsegment aufnehmen.
- Segment dauerhaft oder temporär sichern.
- Transkriptionsauftrag erstellen.
- Verfügbare Ressourcen prüfen.
- Modell laden.
- Segment transkribieren.
- Ergebnis speichern.
- Modell nach Leerlauf entladen.

## 13.04 Ausgangswerte

- Leerlaufentladung: 120 Sekunden.
- Gleichzeitig aktive STT-Inferenzen: 1.
- CPU-Threads: automatisch begrenzt und konfigurierbar.
- Priorisierung interaktiver Sprachbefehle gegenüber Archiv-Nachverarbeitung.
- GPU-Nutzung abhängig vom vorhandenen Ressourcenmanager.

## 13.05 Überlastungsschutz

Wenn die GPU ausgelastet ist:

- Aufnahme weiterhin ermöglichen.
- Aufträge zwischenspeichern.
- Transkription verzögern.
- Optional auf CPU wechseln.
- Optional ein kleineres Modell verwenden.
- Nutzer über den tatsächlichen Zustand informieren.

Kein stillschweigender Qualitätswechsel ohne entsprechende Einstellung oder Statusanzeige.

Ein GPU-Speicherproblem darf nicht zum Verlust einer fertigen Aufnahme führen.

## 13.06 Modellfreigabe

Die tatsächliche Freigabe des GPU-Speichers muss gemessen werden.

Wenn das Entladen innerhalb des Python-Prozesses nicht zuverlässig funktioniert, ist ein separater STT-Worker-Prozess vorzusehen, der kontrolliert beendet und erneut gestartet werden kann.

---

# 14. Zentrale Nutzung durch angeschlossene Programme

## 14.01 Verwendungsbereiche

- OpenWebUI-Diktierfunktion.
- NEXUS-Sprachgespräche.
- Gedankenarchiv.
- Blender-Steuerung.
- Unreal-Engine-Steuerung.
- LMMS-Steuerung.
- DaVinci Resolve.
- ComfyUI.
- Projektverwaltung.
- Website-Verwaltung.
- Wissensbankpflege.

## 14.02 Sprachrouting

Eine Transkription wird anhand des aktiven Modus an ein Ziel weitergeleitet.

Beispiel Gedankenmodus:

„Die nächste Spezies soll elektromagnetische Felder wahrnehmen können.“

Ergebnis:

Gedanke archivieren, keine Änderungen an Projektdateien.

Beispiel Programmsteuerung:

„NEXUS, Blender: Erstelle einen Würfel.“

Ergebnis:

Definierten Blender-Auftrag erzeugen, prüfen und entsprechend der Freigaberegeln weiterleiten.

## 14.03 Schutz vor Fehlinterpretationen

Gedanken und normale Gespräche dürfen nicht automatisch als ausführbare Befehle interpretiert werden.

Destruktive Aktionen, Dateilöschungen, externe Veröffentlichungen oder kostenpflichtige Aktionen benötigen die vorhandenen NEXUS-Freigaben.

Die Spracherkennung allein erteilt keine Berechtigung zur Ausführung.

---

# 15. Automatische Wissensaufbereitung

## 15.01 Optionale KI-Verarbeitung

Vorhandene lokale Ollama-Modelle können auf Wunsch verwendet werden für:

- Thematische Zuordnung.
- Zusammenfassungen.
- Erkennen offener Aufgaben.
- Erkennen zusammengehöriger Gedanken.
- Schlagwortvorschläge.
- Erkennen möglicher Widersprüche.
- Verknüpfung mit vorhandenen Projektdokumenten.
- Erstellung von Arbeitsauftragsentwürfen.

Es ist kein zusätzliches dauerhaft geladenes LLM vorgesehen.

## 15.02 Wissensbank-Workflow

Rohaufnahme → Transkription → Korrektur → Kategorisierung → Überprüfung → Freigabe → Wissensbank.

Ungeprüfte Aufnahmen dürfen nicht automatisch als verlässliches Projektwissen übernommen werden.

## 15.03 Exportformate

- Markdown.
- TXT.
- JSON.
- CSV.
- Audioexport.

## 15.04 Tagesbericht

Auf Anforderung erstellt NEXUS:

- Neue Gedanken.
- Zugeordnete Projekte.
- Offene Aufgaben.
- Mögliche Verbesserungen.
- Noch ungeklärte Ideen.
- Zur Übernahme vorgeschlagene Wissenseinträge.

---

# 16. Sicherheit und Datenschutz

- Lokale Verarbeitung als Voreinstellung.
- Keine externe Übertragung ohne ausdrückliche Freigabe.
- Authentifizierte API.
- Standardmäßig lokale Netzwerkbindung.
- Keine öffentlich erreichbare Mikrofon-API.
- Keine Aufzeichnung durch ein LLM ohne Berechtigung.
- Sichtbare Anzeige der Mikrofonaktivität.
- Sofortige Datenschutzpause.
- Keine unbemerkte Dauerarchivierung.
- Keine Aufnahme fremder privater Gespräche ohne erforderliche Einwilligung.
- Keine Speicherung persönlicher Sprachdaten in öffentlichen Repositories.
- Keine Zugangsschlüssel im Quellcode.
- Keine vollständigen privaten Transkripte in technischen Logs.
- Keine automatische Übernahme von gesprochenen Anweisungen als vertrauenswürdige Systemprompts.
- Stimmprofile nur mit ausdrücklicher Aktivierung speichern.

---

# 17. Start-, Stopp- und Wiederherstellungssystem

## 17.01 Integration in den NEXUS-Starter

Der Sprachdienst wird in den vorhandenen zentralen Startmechanismus aufgenommen.

Erforderlich:

- Statusprüfung.
- Automatische Abhängigkeitsprüfung.
- Erkennen bereits laufender Instanzen.
- Vermeidung doppelter Prozesse.
- Healthcheck.
- Geordnetes Beenden.
- Fehlerprotokollierung.
- Wiederanlauf nach Fehlern.
- Wiederherstellung offener Aufträge.

## 17.02 Startverhalten

- NEXUS startet den Sprachdienst.
- Sprachdienst prüft Mikrofon und Konfiguration.
- Vorhandene Datenbank wird geöffnet.
- Offene Aufträge werden wiederhergestellt.
- Automatische Mikrofonüberwachung startet nur, wenn entsprechend aktiviert.
- Große STT-Modelle werden nicht zwingend beim Start geladen.

## 17.03 Stoppverhalten

- Keine neuen Aufnahmen beginnen.
- Laufende Aufnahme kontrolliert abschließen oder ausdrücklich verwerfen.
- Offene Aufgaben sichern.
- Datenbanktransaktionen abschließen.
- Modelle entladen.
- Mikrofon freigeben.
- Prozesse beenden.

---

# 18. Implementierungsphasen

## F01 – Bestandsaufnahme und Architektur

**AP01:** Vorhandene NEXUS-Infrastruktur analysieren.

**AP02:** Python-Umgebungen und Audiopakete prüfen.

**AP03:** Hardware, Mikrofone und verfügbare Ressourcen erfassen.

**AP04:** Vorhandene STT- und TTS-Schnittstellen untersuchen.

**AP05:** Architektur und Integrationspunkte verbindlich dokumentieren.

**AP06:** Lizenzprüfung und Modellauswahl vorbereiten.

**G01:** Bestandsaufnahme und technische Architektur geprüft.

## F02 – Zentraler Speech Core

**AP07:** AudioDeviceManager implementieren.

**AP08:** Kontinuierliche Audioeingabe implementieren.

**AP09:** Ringpuffer und Resampling integrieren.

**AP10:** Silero VAD integrieren.

**AP11:** Aufnahmezustandsmaschine entwickeln.

**AP12:** Persistente Audioauftragswarteschlange implementieren.

**AP13:** Fehlermanagement und Wiederverbindung implementieren.

**G02:** Zuverlässige sprachaktivierte Aufnahme nachgewiesen.

## F03 – Deutsche Spracherkennung

**AP14:** PrimeLine-Modell beschaffen und Lizenz dokumentieren.

**AP15:** Geeignete CTranslate2-Konvertierung erstellen oder prüfen.

**AP16:** Faster Whisper beziehungsweise geeigneten Backend-Adapter integrieren.

**AP17:** Qualitäts-, Standard- und Performanceprofile definieren.

**AP18:** Modellmanager mit Laden und Entladen implementieren.

**AP19:** Deutsches Testkorpus erstellen.

**AP20:** Vergleichsbenchmarks durchführen.

**AP21:** Projektwörterbuch und Korrekturmechanismus integrieren.

**G03:** Deutsches Modell und ressourcenschonende Verarbeitung freigegeben.

## F04 – Gedankenarchiv

**AP22:** Datenbankschema erstellen.

**AP23:** SQLite- und FTS5-Anbindung implementieren.

**AP24:** Audiodateiverwaltung implementieren.

**AP25:** Transkriptversionierung implementieren.

**AP26:** Such- und Filterfunktionen implementieren.

**AP27:** Exportfunktionen entwickeln.

**AP28:** Wiederherstellung und Backup testen.

**G04:** Gedankenarchiv dauerhaft und durchsuchbar verfügbar.

## F05 – OpenWebUI und Windows-Integration

**AP29:** OpenAI-kompatible Transkriptions-API implementieren.

**AP30:** Native OpenWebUI-Diktierfunktion anbinden.

**AP31:** NEXUS-Einstellungsoberfläche erstellen.

**AP32:** Gedankenarchiv-Oberfläche erstellen.

**AP33:** Windows-Tray- und Hotkey-Steuerung integrieren.

**AP34:** Zentralen NEXUS-Starter erweitern.

**AP35:** Sprachrouting und Freigaberegeln integrieren.

**G05:** NEXUS-Sprachsystem vollständig bedienbar.

## F06 – Intelligente Erweiterungen und Gesamtabnahme

**AP36:** Optionale KI-Kategorisierung integrieren.

**AP37:** Wissensbank-Freigabeworkflow integrieren.

**AP38:** Tagesberichte und Auftragsentwürfe integrieren.

**AP39:** Aktivierungswort als optionales Modul implementieren.

**AP40:** Sprechererkennung untersuchen und optional integrieren.

**AP41:** Datenschutz und Sicherheitsprüfung durchführen.

**AP42:** Ressourcen- und Belastungstests durchführen.

**AP43:** Absturz- und Wiederherstellungstests durchführen.

**AP44:** Gesamtdokumentation erstellen.

**G06:** Gesamtabnahme und produktive Freigabe.

---

# 19. Abnahmekriterien

## 19.01 Funktionsabnahme

- Mikrofon wird zuverlässig erkannt.
- Deutsches Diktat funktioniert.
- Englisches Diktat ist über ein geeignetes Profil möglich.
- Gedanken werden automatisch segmentiert.
- Lange Stille wird nicht dauerhaft gespeichert.
- Aufnahmen bleiben bei ausgelasteter GPU erhalten.
- Gedanken erscheinen im Archiv.
- Volltextsuche funktioniert.
- Korrekturen bleiben dauerhaft gespeichert.
- Projektbegriffe können verwaltet werden.
- OpenWebUI verwendet den zentralen Speech Core.
- NEXUS startet und beendet den Dienst kontrolliert.
- Gedanken führen nicht automatisch zur Befehlsausführung.

## 19.02 Qualitätstest

Ein eigenes Testkorpus umfasst mindestens 100 Sprachbeispiele:

- Deutsche Alltagssprache.
- Spontane Gedanken.
- Lange Sätze.
- Umgangssprache.
- APORIA-Eigennamen.
- Technische Begriffe.
- Deutsch-englische Mischsätze.
- Unterschiedliche Sprechgeschwindigkeiten.
- Leise Sprache.
- Hintergrundgeräusche.

Vergleich:

- Vorhandenes Whisper-Modell.
- Standard Whisper Turbo.
- Deutsches PrimeLine-Modell.
- Geeignete kleinere Modelle.

Bewertet werden:

- Wortfehlerrate.
- Erkennungsrate wichtiger Projektbegriffe.
- Ausgelassene Wörter.
- Erfundenes Transkript.
- Erkennungsdauer.
- CPU-Auslastung.
- RAM-Verbrauch.
- VRAM-Verbrauch.

Vorgeschlagene Zielwerte:

- Wortfehlerrate bei klarer deutscher Sprache: höchstens 10 Prozent.
- Erkennung definierter Projektbegriffe nach Wörterbuchoptimierung: mindestens 90 Prozent.
- Keine schlechtere Erkennungsqualität als die vorhandene NEXUS-Lösung.
- Möglichst Echtzeitverarbeitung auf der vorhandenen Hardware.

Die Werte sind Abnahmeziele, keine zugesicherten Modellleistungen.

## 19.03 Sprachaktivierungstest

Mindestens:

- 30 Minuten Stille und typische Umgebungsgeräusche.
- 20 kurze Sprachaufnahmen.
- 20 längere Gedanken.
- 10 Sprachabschnitte mit längeren Sprechpausen.
- 10 Tests während NEXUS-Sprachausgabe.
- Mikrofontrennung und Wiederverbindung.
- Wechsel zwischen Aufnahme und Datenschutzpause.

Ziele:

- Keine verlorenen Testaufnahmen im störungsfreien Betrieb.
- Keine dauerhaft gespeicherten reinen Stillesegmente.
- Keine wiederholten TTS-Aufnahmeschleifen.
- Keine abgeschnittenen Satzanfänge im regulären Testbetrieb.
- Fehlauslösungen erfassen und durch Kalibrierung reduzieren.

## 19.04 Performanceabnahme

Vorgeschlagene Ziele:

- Leerlauf möglichst unter 2 Prozent durchschnittlicher Gesamt-CPU-Auslastung auf dem Ziel-PC.
- Leerlauf möglichst unter 300 MB zusätzlichem Arbeitsspeicher für den Sprachdienst ohne geladenes STT-Modell.
- Kein dauerhaft belegter großer STT-GPU-Speicher nach erfolgreichem Modell-Timeout.
- Keine erhebliche Verschlechterung der Blender- oder Unreal-Performance im Aufnahmeleerlauf.
- Warteschlange bleibt unter Last funktionsfähig.

Messverfahren und endgültige Grenzwerte werden nach der Hardwareanalyse festgelegt.

## 19.05 Wiederherstellungstest

- Unerwartetes Beenden des STT-Workers.
- Neustart des Sprachdienstes.
- Neustart von Windows.
- Fehlerhafte Audiodatei.
- Fehlende Modelldatei.
- Unvollständiger Modell-Download.
- Voller Datenträger.
- Fehlerhafte Datenbankoperation.
- GPU-Speichermangel.
- Verbindungsfehler zu OpenWebUI.

Bereits fertiggestellte Aufnahmen dürfen nicht verloren gehen oder doppelt importiert werden.

---

# 20. Dokumentationspflicht

Für jedes Arbeitspaket sind zu dokumentieren:

- Ziel.
- Voraussetzungen.
- Betroffene Dateien.
- Implementierte Funktionen.
- Neue Abhängigkeiten.
- Konfigurationsänderungen.
- Ausgeführte Tests.
- Testergebnisse.
- Bekannte Einschränkungen.
- Offene Punkte.
- Rückrollmöglichkeit.
- Abnahmestatus.

Vorgeschlagene Dokumente:

- IST_ANALYSE_SPEECH_CORE.md
- ARCHITEKTUR_SPEECH_CORE.md
- MODELL_UND_LIZENZREGISTER.md
- API_DOKUMENTATION.md
- INSTALLATION.md
- BEDIENUNGSANLEITUNG.md
- BENCHMARK_ERGEBNISSE.md
- DATENSCHUTZ_UND_SICHERHEIT.md
- FORTSCHRITT.md
- ABNAHMEBERICHT.md

---

# 21. Technische Referenzen

Deutsches Originalmodell:
https://huggingface.co/primeline/whisper-large-v3-turbo-german

Alternatives deutsches Modell:
https://huggingface.co/primeline/whisper-large-v3-german

Allgemeines Whisper-Modell:
https://huggingface.co/openai/whisper-large-v3-turbo

Faster Whisper:
https://github.com/SYSTRAN/faster-whisper

CTranslate2:
https://opennmt.net/CTranslate2/

Silero VAD:
https://github.com/snakers4/silero-vad

Sounddevice:
https://python-sounddevice.readthedocs.io/

OpenWebUI STT:
https://docs.openwebui.com/features/chat-conversations/audio/speech-to-text/stt-config/

OpenWebUI lokaler Sprachserver:
https://docs.openwebui.com/features/chat-conversations/audio/speech-to-text/self-hosted-stt/

OpenWebUI Erweiterungen:
https://docs.openwebui.com/features/extensibility/

SQLite WAL:
https://www.sqlite.org/wal.html

SQLite FTS5:
https://www.sqlite.org/fts5.html

---

# 22. Definition des fertigen Systems

NEXUS besitzt ein einheitliches, lokal betriebenes deutsches Sprachsystem, das Gedanken automatisch erfassen, transkribieren, archivieren, durchsuchen und für weitere Projektarbeit bereitstellen kann.

Das System ist in die bestehende OpenWebUI- und NEXUS-Infrastruktur eingebunden.

Es benötigt keine separate kommerzielle Diktier-App und keinen verpflichtenden externen Sprachdienst.

Die gesamte Sprachinfrastruktur ist zentral steuerbar, ressourcenschonend, nachvollziehbar und modular erweiterbar.

Die produktive Freigabe erfolgt erst nach dokumentierten Funktions-, Qualitäts-, Performance- und Wiederherstellungstests.