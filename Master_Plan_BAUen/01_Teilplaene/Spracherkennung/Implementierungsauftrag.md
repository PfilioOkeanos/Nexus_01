# IMPLEMENTIERUNGSAUFTRAG – NEXUS SPEECH CORE

Arbeite im bestehenden Projekt:

E:\AI Programms\VSCODE PLANUNG\OPENWEBUI TRAINING

Verwende als verbindliche Planungsgrundlage:

NEXUS_MASTERPLAN_SPRACHERKENNUNG_UND_GEDANKENREKORDER_V1.0.md

Suche die Datei innerhalb der vorhandenen Projektwissensbank.

## Aufgabe

Erweitere die bestehende NEXUS- und OpenWebUI-Infrastruktur um den im Masterplan definierten zentralen Speech Core mit deutscher Spracherkennung, sprachaktiviertem Gedankenrekorder, Gedankenarchiv, Projektwörterbuch, Ressourcenverwaltung und späterer universeller Sprachsteuerung.

## Vorgehensweise

1. Lies den vollständigen Masterplan.
2. Lies die vorhandenen NEXUS-Masterpläne und Architekturunterlagen.
3. Ermittle den aktuellen Implementierungsstand.
4. Prüfe bereits vorhandene Audio- und Sprachmodule.
5. Prüfe die vorhandene Musikpipeline unter E:\AI Programms\Musik_Pipeline.
6. Ermittle vorhandene Python-Umgebungen und installierte Abhängigkeiten.
7. Prüfe vorhandene Whisper-Modelle und Modellcaches.
8. Ermittle die verfügbare Hardware und GPU-Kompatibilität.
9. Prüfe die aktuelle OpenWebUI-Version und die vorhandenen Schnittstellen.
10. Prüfe Modell- und Paketlizenzen.
11. Erstelle eine Ist-Analyse und einen konkreten Integrationsplan.
12. Unterteile den Masterplan in die definierten Phasen F01 bis F06 und die zugehörigen Arbeitspakete AP01 bis AP44.
13. Beginne anschließend mit F01 und führe die freigegebenen Arbeitspakete strukturiert aus.

## Verbindliche Regeln

- Keine unnötigen Neuinstallationen.
- Keine doppelte Sprachpipeline.
- Keine zweite unabhängige NEXUS-Zentrale.
- Keine Beschädigung vorhandener Funktionen.
- Keine unkontrollierten Änderungen an OpenWebUI-Kernkomponenten.
- Keine verpflichtenden kostenpflichtigen APIs.
- Keine ungefragte Cloudverarbeitung privater Sprachaufnahmen.
- Keine Zugangsschlüssel oder persönlichen Aufnahmen in GitHub.
- Keine automatischen Projektänderungen aufgrund eines gewöhnlichen diktierten Gedankens.
- Keine erfundenen Test- oder Abnahmeergebnisse.
- Keine ungetesteten Modellwechsel als produktiven Standard deklarieren.
- Keine unnötigen Rückfragen bei reversiblen technischen Entscheidungen.
- Kritische oder irreversible Änderungen nur entsprechend den bestehenden Freigaberegeln.

Verwende die offiziellen technischen Referenzen des Masterplans.

## Modellstrategie

Prüfe primär:

primeline/whisper-large-v3-turbo-german

Verwende eine geeignete und lizenzrechtlich nachvollziehbare CTranslate2-Konvertierung beziehungsweise erstelle diese selbst.

Vergleiche das Modell mit der vorhandenen NEXUS-Spracherkennung und dem allgemeinen Whisper Large V3 Turbo.

Deutsch soll höchste Priorität haben.

Implementiere ein austauschbares Modellbackend.

## Arbeitsweise

Vor jedem Arbeitspaket:

- Voraussetzungen prüfen.
- Betroffene Dateien identifizieren.
- Änderungen planen.
- Rückrollmöglichkeit sicherstellen.

Nach jedem Arbeitspaket:

- Funktionen praktisch testen.
- Relevante Regressionstests ausführen.
- Ergebnis dokumentieren.
- Fortschrittsdatei aktualisieren.
- Offene Punkte kennzeichnen.
- Abnahmestatus festhalten.

Nutze bestehende NEXUS-Konventionen für Arbeitspakete und Freigabepunkte.

## Erste produktiv nutzbare Ausbaustufe

Priorisiere zunächst folgenden vollständigen vertikalen Funktionsablauf:

USB-Mikrofon → Silero VAD → Sprachsegment → deutsches Whisper-Modell → dauerhaft gespeichertes Transkript → durchsuchbares Gedankenarchiv → OpenWebUI-Bedienung.

Erst nachdem dieser Ablauf zuverlässig funktioniert, sollen optionale Sprechererkennung, Aktivierungswörter, intelligente Kategorisierung und zusätzliche Komfortfunktionen ausgebaut werden.

## Abschlussanforderung

Das Sprachsystem muss über den vorhandenen zentralen NEXUS-Starter startbar und stoppbar sein.

Der Nutzer muss seine Gedanken während der Arbeit mit Blender oder Unreal Engine aufnehmen können, ohne ein weiteres Diktierprogramm manuell bedienen zu müssen.

Führe alle vorgeschriebenen Abnahmetests durch und erstelle einen nachvollziehbaren Abschlussbericht.

Beginne jetzt mit der Bestandsanalyse und prüfe F01. Arbeite vorhandene Strukturen weiter aus, anstatt sie unnötig neu aufzubauen.