# NEXUS AP04 – Musik, Blender und Unreal

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP02 für Werkzeug- und Dateizugriff. AP03 für Coding-Delegation.

**Ergebnis:** Open WebUI beauftragt einen WAV-Export sowie einen Blender-Export. Ein Testasset wird in ein Unreal-Testprojekt übernommen und geprüft.

## Ausgangslage

Die Musik-API 1.0 antwortete auf 8770. Ihre Worker-Zustände änderten sich zwischen den Messzeitpunkten. Blender 5.3.0 erzeugte im Hintergrund eine `.blend`- und eine `.glb`-Datei. Ein separater Reimport ergab ein Mesh mit 12 Flächen. Unreal Engine Assets Exporter 4.4.8 liegt als Add-on vor. Unreal-Editoren 5.7 und 5.8 sind installiert. Das APORIA-Projekt enthält die Unreal-MCP-Verbindung auf `127.0.0.1:8000/mcp`. Der laufende Editor und seine MCP-Werkzeuge wurden bisher nicht geprüft.

## Aufgaben

1. **Audioadapter auf bestehender Musik-API aufbauen.** Nach dem lesenden Statuspilot aus AP02 einen kurzen Loop mit freigegebenen Parametern anfordern. Die beantwortete Auftrags-ID, Laufzeit, Audioeigenschaften und WAV-Datei nachweisen. Stimme, SFX, Atmosphäre und Musik separat behandeln. Arrangement, Spuren, Analyse, Mix und Resolve-Übergabe bauen auf den geprüften Ausgaben auf. Für kommerzielle Nutzung Modell-, Sample- und gegebenenfalls Stimmenrechte dokumentieren.
2. **Blender bei Bedarf im Hintergrund starten.** `blender_asset_exportieren` aus registriertem Projekt, geprüfter Vorlage und typisierten Einstellungen bauen. Begrenztes Skript erzeugt `.blend`, `.glb` und Vorschau im Ausgabeordner. Export durch Reimport prüfen, fehlende Texturen und Materialien erkennen sowie Maßstab, Pivot, UVs und Polygonbudget protokollieren. Für APORIA optional LOD, Kollisionen und Materialslots ergänzen. Blender-MCP ist ein gesonderter Pilot für eine geöffnete Szene. Der Hintergrundexport hat keinen zusätzlichen Portbedarf.
3. **Blender an Unreal übergeben.** Ein begrenztes Testmodul mit Tür und Fenster verwenden. Engine-Version je Projekt registrieren. Offizielle Editor-Skripte, Import- und Build-Werkzeuge zuerst prüfen. Den vorhandenen Exporter übernehmen, wenn Vergleichstest und Lizenz passen. Unreal-MCP kann später den geöffneten Editor für interaktive Arbeit anbinden. Im Testprojekt Import, Pivot am Scharnier, Kollision, Maßstab, Materialien und Interaktion belegen. Gameplay-Änderungen in C++ oder Blueprints laufen im Projektauftrag. Build und Spieltest haben getrennte Protokolle.
4. **Übergabeformat festlegen.** Projekt, Auftrag, Herkunft, Version, Seed oder Vorlage, Lizenz, Prüfergebnis und Dateireferenzen gemeinsam mit dem Asset speichern. Für das spätere Verkaufspaket in AP06 zusätzlich Vorschau und Nutzungsbedingungen vorbereiten. Große GPU-Jobs über die Warteschlange priorisieren und von NEXUS gestartete Leerlaufprozesse geordnet beenden.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP04-T01 · Musik im Chat | Ein kurzer Auftrag liefert eine abspielbare WAV-Datei. Der Dienststatus, Job und Dateipfad sind zuordenbar. |
| AP04-T02 · Audioarten und Rechte | Stimme, Atmosphäre und SFX lassen sich jeweils prüfen. Laufzeit, Format und Lizenzstatus sind dokumentiert. |
| AP04-T03 · Blender im Chat | Open WebUI erhält die geprüfte `.blend`-, `.glb`- und Vorschaudatei. Ein absichtlich fehlendes Ergebnis wird als Fehler gemeldet. |
| AP04-T04 · Blender nach Unreal | Testmodul bleibt nach Import maßhaltig, Tür dreht am Scharnier, Kollision und Interaktion bestehen. Ein Build-Protokoll ist vorhanden. |
| AP04-T05 · Engine- und Editorzustand | Bei falscher Engine-Version oder fehlendem Editor liefert der Adapter einen verständlichen Zustand. Bedarfssteuerung greift. |

**Herkunft:** Audio, Blender, Unreal und Git-Projektanbindung aus F09 und §§34–37 der Erweiterung. Zugeordnet sind Teile AC-022, AC-034 und AC-035 sowie PILOT-03 und PILOT-06.
