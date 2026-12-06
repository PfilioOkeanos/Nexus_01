# Entwicklungsauftrag – NEXUS Sound-Pipeline
**Projekt:** APORIA / NEXUS  
**Priorität:** Hoch  
**Ziel:** Vollständig steuerbare, lokale und modulare Audio-Produktionspipeline über OpenWebUI.

---

# 1. Gesamtziel

Entwickle eine vollständige Soundproduktionsumgebung, die über OpenWebUI bedient werden kann.

Ich möchte Musik, Sprache, Stimmen, Soundeffekte und Atmosphären produzieren, bearbeiten, kombinieren und exportieren können.

Die Bedienung soll möglichst über natürliche Sprache erfolgen.

Beispiel:

„Erstelle mir eine spannungsgeladene Musiksequenz für eine Szene in APORIA. Beginne ruhig, baue langsam Spannung auf, füge tiefe Streicher, ein dezentes Klavier und atmosphärische Geräusche hinzu. Nach 20 Sekunden soll die Spannung deutlich steigen. Anschließend soll eine männliche Erzählerstimme einsetzen.“

Das System soll daraus eigenständig einen Produktionsablauf erstellen, die benötigten Werkzeuge auswählen, die einzelnen Bestandteile produzieren und anschließend ein bearbeitbares Mehrspurprojekt erstellen.

**Grundprinzip:**
- Einzelne Instrumente und Sounds bleiben separate Spuren.
- Stimmen bleiben separate Spuren.
- Originalaufnahmen werden niemals überschrieben.
- Alle Bestandteile bleiben nachträglich bearbeitbar.
- Ein Gesamtmix wird zusätzlich erstellt.
- Die fertigen Projekte müssen für DaVinci Resolve vorbereitet werden.

Das System soll lokal, möglichst kostenlos und modular funktionieren.

# 2. Bestehende Umgebung – zuerst vollständig untersuchen

Projektverzeichnis:

`E:\AI Programms\Musik_Pipeline`

Vorhandene Python-Umgebung:

`E:\AI Programms\Musik_Pipeline\03_Umgebungen\werkzeuge\Scripts\python.exe`

LMMS:

`E:\Musik_master\LMMS MUSIK PRODUCTION\LMMS\lmms.exe`

Python-Version: 3.12.

Bereits installiert bzw. vorhanden:

- LMMS
- GeneralUser GS SoundFont
- FFmpeg
- Python
- pretty_midi
- mido
- sounddevice
- pedalboard
- soundfile
- NumPy
- SciPy
- librosa
- FastAPI
- Uvicorn
- Qwen3-TTS
- MOSS-TTS
- MOSS-SFX
- ACE-Step 1.5
- Applio

Die tatsächliche Installation, Pfade, Versionen und Funktionsfähigkeit sind zu überprüfen.

**Wichtig:**
Keine doppelten Installationen anlegen.
Keine bestehenden funktionierenden Python-Umgebungen ersetzen.
Keine unnötigen Updates durchführen.
Keine vorhandenen Modelle oder Daten löschen.

Vorhandene Installationen sollen bevorzugt weiterverwendet werden.

# 3. LMMS-Steuerung und Musikproduktion

LMMS soll über eine eigene Schnittstelle steuerbar werden.

Folgende Funktionen werden benötigt:

- LMMS starten und beenden.
- Projekte erstellen und speichern.
- Bestehende Projekte öffnen.
- MIDI-Dateien importieren.
- Instrumente auswählen und zuweisen.
- Noten und Instrumentenspuren erzeugen.
- Tempo und Taktart einstellen.
- Instrumentenspuren bearbeiten.
- Einzelne Instrumente rendern.
- Gesamtmix rendern.
- Projekte automatisiert exportieren.

Die vorhandene GeneralUser-GS-Bibliothek soll eingebunden bleiben.

Die einzelnen Instrumente müssen unabhängig voneinander funktionieren.

Beispielsweise:

1. Klavier
2. Streicher
3. Cello
4. Synthesizer
5. Percussion
6. Atmosphärische Instrumente

Die Instrumentierung muss später dynamisch erweiterbar sein.

**Wichtig:** Prüfen, welche Funktionen LMMS tatsächlich über Kommandozeile, Projektdateien und vorhandene Schnittstellen unterstützt. Nicht versuchen, nicht vorhandene Funktionen zu erzwingen.

# 4. KI-Musikproduktion

Die vorhandenen KI-Modelle sollen in die Pipeline integriert werden.

Insbesondere:

- ACE-Step 1.5 für Musikgenerierung.
- LMMS für MIDI-basierte Komposition und Instrumentierung.
- MOSS-SFX für Soundeffekte, sofern die installierte Version dies unterstützt.
- FFmpeg für Konvertierung und Verarbeitung.

Ziel ist eine Musikproduktion mit möglichst getrennten Bestandteilen.

Beispielsweise sollen nicht nur fertige Stereo-Musikstücke erzeugt werden.

Stattdessen sollen Instrumente und musikalische Bestandteile möglichst einzeln generiert, arrangiert und zusammengesetzt werden.

Wenn ein Modell keine echten Einzelspuren ausgeben kann, muss eine alternative Produktionsmethode verwendet werden.

Keine künstliche Aufteilung eines fertigen Stereomixes als vermeintlich echte Instrumentenspuren.

# 5. Sprachaufnahme und Mikrofonsteuerung

Eine vollständige Sprachaufnahmemöglichkeit muss integriert werden.

Folgende Funktionen werden benötigt:

- Verfügbare Mikrofone erkennen.
- Mikrofon auswählen.
- Aufnahme starten und stoppen.
- Aufnahme abhören.
- Aufnahme wiederholen.
- Originalaufnahme dauerhaft speichern.
- Aufnahmen Projekten und Szenen zuordnen.
- Aufnahmen zeitlich verschieben.
- Mehrere Takes verwalten.
- Sprachaufnahmen in die Mehrspur-Timeline übernehmen.

Die Aufnahme muss über eine bewusste Benutzeraktion gestartet werden.

Es muss jederzeit sichtbar sein, ob gerade aufgenommen wird.

Die Originalaufnahme darf niemals verändert werden.

Wenn OpenWebUI selbst keinen direkten Zugriff auf das Mikrofon bereitstellt, soll eine kleine lokale Aufnahmeoberfläche entwickelt werden, die mit der zentralen Pipeline verbunden ist.

# 6. Stimmenbearbeitung und KI-Stimmen

Die Sprachbearbeitung soll möglichst umfangreich werden.

## Klassische Stimmenbearbeitung

- Tonhöhe verändern.
- Stimme tiefer oder höher machen.
- Geschwindigkeit verändern.
- Rauschen entfernen.
- Equalizer.
- Kompressor.
- De-Esser.
- Hall.
- Delay.
- Chorus.
- Verzerrung.
- Räumliche Effekte.
- Lautstärkeanpassung.

## KI-Stimmen

Die vorhandenen Modelle sollen integriert werden:

- Qwen3-TTS
- MOSS-TTS
- Applio
- MOSS-SFX, soweit relevant für die Audioproduktion.

Unterscheide zwischen Text-to-Speech und Voice Conversion.

Ich möchte meine eigene Stimme aufnehmen und anschließend unterschiedliche Bearbeitungsvarianten ausprobieren können.

Beispielsweise:

- Originalstimme.
- Tiefe Erzählerstimme.
- Alte Stimme.
- Junge Stimme.
- Roboterstimme.
- Alien-Stimme.
- Flüsternde Stimme.
- Bedrohliche Stimme.
- Emotionale Stimme.

Die verschiedenen Varianten sollen vor der endgültigen Übernahme angehört werden können.

Es soll möglich sein, eine ausgewählte Variante direkt in das Musikprojekt zu übernehmen.

Voice Conversion darf nur mit eigenen oder ausdrücklich autorisierten Stimmen erfolgen.

# 7. Eigene Mehrspur-Audio-Engine entwickeln

Dies ist ein zentraler Bestandteil des Projekts.

LMMS soll für die Musikkomposition eingesetzt werden.

Zusätzlich soll eine eigene Audio-Engine entwickelt werden, die alle Audiodateien auf einer gemeinsamen Zeitachse verwaltet und mischt.

Sie soll unabhängig von LMMS funktionieren.

## Funktionen

- Mehrere Audiospuren verwalten.
- Audiodateien importieren.
- Spuren zeitlich verschieben.
- Spuren kürzen und verlängern.
- Lautstärke pro Spur einstellen.
- Panorama einstellen.
- Stummschalten.
- Solo-Funktion.
- Überblendungen.
- Lautstärkeautomation.
- Effekte pro Spur.
- Synchronisation.
- Gemeinsame Zeitachse.
- Mehrere Audiospuren gruppieren.
- Busse und Masterkanal.
- Gesamtmix erstellen.
- Einzelspuren separat exportieren.

Folgende Spuren sollen gleichzeitig verarbeitet werden können:

- Musik
- Instrumente
- Sprache
- KI-Stimmen
- Soundeffekte
- Umgebungsgeräusche
- Atmosphären

Die Engine soll intern möglichst in hochwertigem Floating-Point-Audio arbeiten.

## Audioqualität

Eine automatische Qualitätskontrolle muss eingebaut werden.

Sie soll erkennen:

- Übersteuerungen.
- Ungültige Samples.
- NaN-Werte.
- Unendliche Werte.
- Stille Spuren.
- Ungewöhnliche Pegelsprünge.
- Abweichende Sample-Raten.
- Unterschiedliche Kanalzahlen.
- Falsche oder fehlende Audiodateien.

Fehlerhafte Audiodateien dürfen nicht einfach normalisiert und als fehlerfrei ausgegeben werden.

Fehler sollen protokolliert und nachvollziehbar angezeigt werden.

# 8. Aktuellen LMMS-Exportfehler untersuchen

Es existiert bereits ein funktionierender automatischer Mehrspurexport.

Verwendeter Projektpfad:

`E:\AI Programms\Musik_Pipeline\LMMS_PROJECTS\Spuren_test4Spuren.mmpz`

Exportverzeichnis:

`E:\AI Programms\Musik_Pipeline\Audio_Tests\Auto_Export`

Der Export funktioniert über LMMS mit dem Befehl `rendertracks`.

Die Ausgabe erfolgt als WAV, 48 kHz, Float.

Allerdings wurden bei der anschließenden Qualitätsanalyse Auffälligkeiten festgestellt:

- TripleOscillator: Maximalwert ca. 7,73.
- Streicher: Maximalwert ca. 1,875.
- Cello: Maximalwert ca. 5,77 × 10³⁷.
- Klavier: unauffällig.
- Sample track: vollständig still.
- Kicker: vollständig still.
- Atmosphäre: Maximalwert ca. 7,73.

Beim Cello wurden sechs Samples über 1,0 gefunden.

Diese Fehler müssen untersucht werden.

Vergleiche insbesondere:

- Manuellen LMMS-Export.
- Automatischen LMMS-Export.
- Float-Export.
- PCM-Export.
- Instrumenten- und SoundFont-Einstellungen.

Untersuche, ob die Fehler aus dem MIDI-Projekt, den Instrumenten, dem SoundFont oder dem Rendering entstehen.

Die vorhandenen Testdateien dürfen nicht überschrieben werden.

Erstelle gegebenenfalls zusätzliche minimale Testprojekte, um die Fehlerursache einzugrenzen.

# 9. Projektverwaltung und Speicherstruktur

Jedes Musikprojekt benötigt eine eigene Ordnerstruktur.

Vorgeschlagene Struktur:

`Musik_Pipeline/Projekte/Projekt_ID/`

- 01_Projektbeschreibung
- 02_Originalaufnahmen
- 03_Sprachaufnahmen
- 04_Bearbeitete_Stimmen
- 05_MIDI
- 06_LMMS_Projekte
- 07_Instrumentenspuren
- 08_Soundeffekte
- 09_Mischung
- 10_Gesamtmix
- 11_DaVinci_Export
- 12_Versionen
- 13_Protokolle

Jedes Projekt soll seine Einstellungen und Produktionsinformationen speichern.

Dazu gehören:

- Tempo.
- Taktart.
- Instrumente.
- Effekte.
- Spuren.
- Startzeiten.
- Lautstärken.
- Panoramawerte.
- Verwendete Modelle.
- Exportinformationen.

Projekte müssen nach einem Neustart wiederherstellbar sein.

Änderungen sollen versioniert werden.

# 10. OpenWebUI-Integration

OpenWebUI wird zur zentralen Bedienoberfläche.

Entwickle dafür eine lokale Schnittstelle.

Bevorzugte Architektur:

- Python/FastAPI als lokaler Audio-Backend-Dienst.
- OpenWebUI als Bedienoberfläche.
- Eigene Tools bzw. OpenAPI-Schnittstelle.
- LMMS als Musikproduktionswerkzeug.
- FFmpeg als Verarbeitungskomponente.
- Vorhandene KI-Modelle als austauschbare Produktionsmodule.

Die Integration muss mit der tatsächlich installierten OpenWebUI-Version kompatibel sein.

Keine unnötigen Änderungen am OpenWebUI-Kern.

OpenWebUI soll folgende Aufgaben ausführen können:

1. Musikprojekte erstellen.
2. Projekte öffnen.
3. Produktionsaufträge entgegennehmen.
4. Musik und MIDI generieren.
5. LMMS steuern.
6. Instrumente auswählen.
7. Musikspuren exportieren.
8. Mikrofonaufnahmen starten und verwalten.
9. Stimmen bearbeiten.
10. KI-Stimmen generieren.
11. Soundeffekte generieren.
12. Einzelspuren verwalten.
13. Audiodateien analysieren.
14. Mehrspurprojekte mischen.
15. Gesamtmix erstellen.
16. Projekte exportieren.
17. Produktionsfehler erkennen und melden.

Die Kommunikation soll möglichst über klar definierte Funktionen erfolgen.

Beispielsweise:

- create_audio_project
- list_audio_devices
- start_voice_recording
- stop_voice_recording
- import_audio
- generate_midi
- generate_music
- generate_speech
- convert_voice
- process_audio
- create_lmms_project
- render_lmms_tracks
- analyze_audio
- create_multitrack_mix
- export_audio_stems
- export_davinci_package

Die Funktionen müssen echte Aktionen ausführen und dürfen keine bloßen Platzhalter sein.

# 11. DaVinci-Resolve-Integration

Das endgültige Ziel ist, die fertige Musikproduktion direkt in DaVinci Resolve weiterverwenden zu können.

Dafür muss ein Exportpaket erstellt werden.

Es enthält:

- Einzelne Instrumentenspuren.
- Sprachspuren.
- KI-Stimmspuren.
- Soundeffekte.
- Atmosphären.
- Gesamtmix.
- Projektinformationen.
- Synchronisationsinformationen.

Exportstandard:

- WAV.
- 48.000 Hz.
- 24 Bit PCM für finale Dateien.
- Einheitliche Startposition.
- Einheitliche Timeline-Länge, soweit erforderlich.
- Eindeutige Dateinamen.

Prüfe zusätzlich, ob eine automatisierte Übergabe über eine unterstützte DaVinci-Schnittstelle möglich ist.

Falls möglich, soll später automatisch eine Timeline mit den einzelnen Spuren angelegt werden.

Die Einzelspuren müssen in DaVinci weiterhin unabhängig austauschbar bleiben.

# 12. Bedienoberfläche und Arbeitsablauf

Die Bedienung soll möglichst einfach sein.

Ich möchte nicht ständig zwischen Programmen wechseln müssen.

Beispiel eines späteren Produktionsablaufs:

1. Ich beschreibe eine Szene.
2. OpenWebUI analysiert den Auftrag.
3. Es erstellt einen Produktionsplan.
4. Die benötigten Instrumente werden ausgewählt.
5. Musik wird generiert oder komponiert.
6. Ich kann meine Stimme aufnehmen.
7. Das System bietet verschiedene Stimmenbearbeitungen an.
8. Ich höre die Varianten an.
9. Ich wähle eine Variante.
10. Sprache und Musik werden auf einer gemeinsamen Timeline angeordnet.
11. Das System erstellt den Gesamtmix.
12. Die Qualitätskontrolle überprüft alle Spuren.
13. Das System exportiert alle Einzelspuren.
14. Das DaVinci-Paket wird vorbereitet.

Während der Produktion muss ich jederzeit eingreifen und Änderungen vornehmen können.

# 13. Automatisierung und zentraler Starter

Langfristig soll es einen einzigen Starter geben.

Dieser soll:

- Benötigte Dienste erkennen.
- Benötigte Modelle bedarfsgerecht aktivieren.
- LMMS bei Bedarf starten.
- Die Audio-Engine starten.
- OpenWebUI anbinden.
- Nicht benötigte Dienste wieder beenden.
- Ressourcen freigeben.
- Fehler protokollieren.
- Einen geordneten Shutdown ermöglichen.

Keine unnötigen dauerhaft laufenden Programme.

Keine Vielzahl manueller Startskripte.

Alle Module müssen einzeln testbar und austauschbar bleiben.

# 14. Sicherheits- und Zuverlässigkeitsanforderungen

- Originaldateien niemals überschreiben.
- Vor Änderungen Sicherungskopien erstellen.
- Keine Dateien ungefragt löschen.
- Keine Dienste öffentlich ins Internet stellen.
- Lokale APIs absichern.
- Mikrofonaufnahmen nur nach bewusster Aktivierung.
- Kritische Änderungen mit Freigabe.
- Fehler und Ausnahmen protokollieren.
- Nach Neustarts den letzten Projektstand wiederherstellen.
- Keine kostenpflichtigen Dienste voraussetzen.
- Keine bestehenden funktionierenden Umgebungen beschädigen.

# 15. Umsetzung in Arbeitspaketen

Die Umsetzung erfolgt in dieser Reihenfolge:

**AP01 – Bestandsaufnahme und Architektur**
- Installationen und Versionen untersuchen.
- Bestehende Python-Umgebungen prüfen.
- Vorhandene Modelle und Schnittstellen prüfen.
- Bestehende Dateien und Testprojekte sichern.
- Architektur und Abhängigkeiten dokumentieren.

**AP02 – LMMS-Integration**
- LMMS-Steuerung.
- Projektverwaltung.
- MIDI-Import.
- Einzelspurexport.
- Gesamtmix.
- Fehlerbehebung des aktuellen Exportproblems.

**AP03 – Audio-Engine**
- Mehrspurverwaltung.
- Zeitachse.
- Lautstärke.
- Panorama.
- Effekte.
- Synchronisation.
- Qualitätskontrolle.

**AP04 – Sprachaufnahme und Stimmen**
- Mikrofonverwaltung.
- Aufnahme.
- Originalverwaltung.
- Stimmenbearbeitung.
- Qwen3-TTS.
- MOSS-TTS.
- Applio.
- Vorschau und Auswahl.

**AP05 – KI-Musik und Soundeffekte**
- ACE-Step.
- MOSS-SFX.
- Instrumentengenerierung.
- Musikarrangement.
- Soundeffektverwaltung.

**AP06 – OpenWebUI-Integration**
- Backend.
- Schnittstellen.
- Tools.
- Auftragssteuerung.
- Statusmeldungen.
- Projektverwaltung.

**AP07 – DaVinci-Integration**
- Einzelspurexport.
- Gesamtmix.
- Synchronisation.
- Exportpakete.
- Automatisierte Übergabe, soweit unterstützt.

**AP08 – Automatisierung und Abschluss**
- Zentraler Starter.
- Wiederherstellung.
- Fehlerbehandlung.
- Ressourcenverwaltung.
- Vollständige Integrationstests.
- Technische Dokumentation.

# 16. Verbindliche Arbeitsweise für Codex

Arbeite eigenständig und systematisch.

Wichtig:

1. Untersuche zuerst die vorhandene Umgebung.
2. Erstelle eine Bestandsaufnahme.
3. Erstelle eine technische Architektur.
4. Teile die Umsetzung in überprüfbare Arbeitspakete.
5. Beginne anschließend mit der tatsächlichen Implementierung.
6. Erstelle echte Funktionen statt leerer Platzhalter.
7. Teste jede Schnittstelle einzeln.
8. Dokumentiere alle Änderungen.
9. Aktualisiere den Projektstatus nach jedem Arbeitspaket.
10. Sichere den Fortschritt regelmäßig.

Nicht nur einen Masterplan erstellen und anschließend auf weitere Anweisungen warten.

Die tatsächliche Umsetzung ist ausdrücklich Teil dieses Auftrags.

Wenn eine technische Funktion nicht unterstützt wird, untersuche eine geeignete Alternative und dokumentiere die Entscheidung.

Bei gefährlichen oder nicht rückgängig zu machenden Änderungen vorher nachfragen.

Bei normalen, reversiblen Implementierungsschritten selbstständig fortfahren.

# 17. Abnahmekriterien

Die Sound-Pipeline gilt erst dann als funktionsfähig, wenn folgender Ablauf erfolgreich getestet wurde:

- Ein Musikprojekt kann über OpenWebUI angelegt werden.
- LMMS kann über OpenWebUI gesteuert werden.
- Mehrere Instrumente können unabhängig voneinander erzeugt werden.
- Einzelspuren können automatisch exportiert werden.
- Eine Mikrofonaufnahme kann gestartet und gespeichert werden.
- Eine Stimme kann bearbeitet und als Vorschau angehört werden.
- Eine KI-Stimme kann erzeugt oder konvertiert werden.
- Musik und Sprache können zeitlich synchronisiert werden.
- Mehrere Spuren können unabhängig gemischt werden.
- Ein Gesamtmix kann erzeugt werden.
- Die Qualitätskontrolle erkennt fehlerhafte Audiodaten.
- Ein vollständiges DaVinci-Exportpaket wird erstellt.
- Das Projekt lässt sich nach einem Neustart wieder öffnen.

**Endziel: Eine vollständige lokale Soundproduktionspipeline, die über OpenWebUI gesteuert wird und Musik, Sprache, KI-Stimmen, Soundeffekte und Mehrspurproduktion zu einem gemeinsamen Produktionssystem verbindet.**