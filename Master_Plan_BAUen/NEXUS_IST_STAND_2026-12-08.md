# NEXUS – verifizierter Ist-Stand vom 8. Dezember 2026

Fortschreibung der [Prüfung AP01–AP06](Pruefung_AP01-AP06_2026-12-06.md). Der [technische Bericht](NEXUS_ARCHITEKTURAUDIT_2026-12-08.md) enthält Messbedingungen, Gegenproben und Befundgrenzen. Der [bereinigte Systemabdruck](NEXUS_SYSTEMABDRUCK_2026-12-08.json) enthält Registrierungen, Quellstände und Messreihen.

## Managementbericht

Der Wissensabgleich kann eine fehlgeschlagene Entfernung als Erfolg buchen und anschließend die Datei-ID vergessen. Das ließ sich isoliert mit dem produktiven Synchronisationscode reproduzieren. Die Priorität liegt auf einer überprüfbaren Bestätigung jeder Datenänderung und auf unabhängigen Ergebnisnachweisen für Agenten. Für diese beiden Probleme ist keine zusätzliche MCP-Infrastruktur erforderlich.

Die lokale Inferenz beanspruchte im kontrollierten Versuch bis zu 11.634 MiB GPU-Speicher auf Geräteebene. Das größte unmittelbar gemessene Freigabepotenzial lag bei einem verbliebenen Test-Runner. Der GPU-Verbrauch fiel nach seiner gezielten Bereinigung von 10.620 MiB in der Messreihe auf 1.005 MiB laut separater Konsolenablesung. Ob dieser Zustand auch beim regulären produktiven Abschalten entsteht, bleibt offen.

Ein Teamauftrag kann trotz Prüfurteil „MAENGEL“ und fehlender Ergebnisreferenz als erledigt enden. Dieser Fall trat im isolierten Test mit der registrierten Team-Pipe auf. Statusbasierte Berichte können dadurch die fachliche Abnahme überschätzen. Die Warteschlange selbst bestand separat alle 32 Prüfungen ihres Vertragstests.

## Zählstand und Freigabe

| Gegenstand | Befund und Zählregel |
|---|---|
| Implementierung | 82 einzeln inventarisierte Python-Module in Kern, Agenten, Launcher, Audio, Bild, Blender, Assistenteneinrichtung und Wissensabgleich. Weitere Dienste und Schnittstellen im Detailbericht. |
| Dienste | 0 von 5 geprüften produktiven Listenern nach dem planmäßigen Leerlaufstopp. Frühere Betriebsmessung separat ausgewiesen. |
| Rollen und Assistenten | 15 NEXUS-Rollen, davon 3 Hintergrundrollen. 15 OpenWebUI-Assistenten mit Basismodell unter 45 Modellprofilen. Bestände überschneiden sich. |
| Hintergrundbetrieb | 3 aktivierte OpenWebUI-Zeitpläne, 9 als erfolgreich gespeicherte Läufe. Beim ausgeschalteten Backend 0 laufende OpenWebUI-Hintergrundagenten. |
| Modelle | 5 lokale Modellmanifeste. Vor dem Test kein laufender produktiver Ollama-Server. Im Versuch Textmodell und Embedding-Modell verwendet. |
| Fachwerkzeuge | 7 aktivierte Toolgruppen, 4 Pipes, 1 globaler Filter. Registrierung und Ende-zu-Ende-Funktion sind getrennt ausgewertet. |
| Fehler | 5 Befundgruppen. F01 und F05 isoliert reproduziert, F04 per Registervergleich bestätigt. F02 und F03 betreffen historische Vorfälle mit teilweise offener Ursache. |
| Architektur | Sechs wesentliche Überschneidungen und vier Kopplungsprobleme im Detailbericht. Kein hier bestätigter P0-Befund. |
| Abnahme | TEILWEISE BESTÄTIGT. Offene Produktiv-, Last- und Langzeitszenarien im Detailbericht. Keine Implementierungsfreigabe. |

## Ergänzung vom 9. Dezember 2026

S0 bestätigte im isolierten Chroma-Index den Abruf von Ausgangsrevision und Delta, die unveränderte Wiederholung ohne neuen Eintrag sowie den Abruf nach Prozessneustart. Im anschließenden Live-Test nahm OpenWebUI beide synthetischen Revisionen an und lieferte pro Revision genau einen korrekten Treffer. Bei Wiederholung gab es keine weiteren Schreibaufrufe. Der Abruf mit einem zweiten berechtigten Konto und die automatische Übernahme des vollständigen Berichts bleiben offen. Die Übergabe liegt im Projektverzeichnis. [S0-Delta](NEXUS_S0_DELTA_2026-12-09.md)

## Planung und V0a

Der isolierte V0a-Pilot belegt Fehlernachweis, simulierte Freigabe, Abruf nach Prozesswechsel, kontrollierte Anwendung und Widerruf. Die Korrektur für den internen Abruf ohne Rollenangabe wurde in einer temporären Kopie geprüft. Automatische Kandidatenerzeugung, unabhängige Prüfung und Anwendung über eine zweite authentifizierte Rolle stehen aus. Die Reihenfolge und Abnahmebedingungen stehen im [Masterplan V3.2](MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md). Die Ergebnisse stehen im [S0- und V0a-Delta](NEXUS_S0_DELTA_2026-12-09.md).
