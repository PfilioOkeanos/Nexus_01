# NEXUS AP04 – Musik, Blender und Unreal

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP02 für Werkzeug- und Dateizugriff. AP03 für Coding-Delegation.

**Ergebnis:** Open WebUI beauftragt einen WAV-Export sowie einen Blender-Export. Ein Testasset wird in ein Unreal-Testprojekt übernommen und geprüft.

## Ausgangslage

Die Musik-API 1.0 antwortete auf 8770. Ihre Worker-Zustände änderten sich zwischen den Messzeitpunkten. Blender 5.3.0 erzeugte im Hintergrund eine `.blend`- und eine `.glb`-Datei. Ein separater Reimport ergab ein Mesh mit 12 Flächen. Unreal Engine Assets Exporter 4.4.8 liegt als Add-on vor. Unreal-Editoren 5.7 und 5.8 sind installiert. Das APORIA-Projekt enthält die Unreal-MCP-Verbindung auf `127.0.0.1:8000/mcp`. Der laufende Editor und seine MCP-Werkzeuge wurden bisher nicht geprüft.

## Aufgaben

1. **AP04.01 · Audio erzeugen und prüfen.** Die vorhandene Musik-API über das AP02-Gateway für einen kurzen Loop mit freigegebenen Parametern anbinden. Den bestehenden `musik_status` aus AP02.04 verwenden. Laufzeit, Audioeigenschaften und WAV-Datei dem gemeinsamen Job zuordnen. Stimme, SFX, Atmosphäre und Musik getrennt verarbeiten. Arrangement, Spuren, Analyse und Mix verwenden die geprüften Audiodateien. Für kommerzielle Nutzung Modell-, Sample- und gegebenenfalls Stimmenrechte dokumentieren. Den Import in eine Video-Timeline prüft AP05.
2. **AP04.02 · Blender-Asset und Vorschau exportieren.** `blender_asset_exportieren` aus registriertem Projekt, geprüfter Vorlage und typisierten Einstellungen bauen. Blender im Hintergrund über den AP01-Startweg aufrufen. Das begrenzte Skript erzeugt `.blend`, `.glb` und Vorschau im Ausgabeordner. Export durch Reimport prüfen und Texturen, Material, Maßstab, Pivot, UVs und Polygonbudget protokollieren. Für APORIA optional LOD, Kollisionen und Materialslots ergänzen. Blender-MCP gehört zu einem separaten optionalen Pilot für eine geöffnete Szene.
3. **AP04.03 · In Unreal importieren und bauen.** Ein begrenztes Testmodul mit Tür und Fenster verwenden. Engine-Version im bestehenden Projektregister hinterlegen. Editor-Skripte, Import- und Build-Werkzeuge zuerst prüfen. Vorhandenen Exporter verwenden, wenn Vergleichstest und Lizenz passen. Unreal-MCP für den geöffneten Editor gesondert testen. In Unreal die Unterschiede gegenüber dem geprüften Blender-Asset kontrollieren, insbesondere Maßstab, Scharnier-Pivot, Kollision und Materialzuordnung. Gameplay-Änderungen verwenden die Agentendelegation aus AP03. Build und Spieltest erhalten eigene Nachweise.
4. **AP04.04 · Fachliche Prüfwerte übergeben.** Audio- und 3D-Adapter füllen die gemeinsamen Artefaktfelder aus AP02.05 mit Herkunft, Version, Vorlage, Lizenz und Prüfergebnis. AP04 übergibt die WAV-Dateien, Modelle, Texturen und bereits erzeugten Vorschaubilder. Das Paket, die beiliegenden Nutzungsbedingungen und der Inseratsentwurf gehören zu AP06. GPU-Bedarf an die vorhandene Warteschlange melden.

## Übergabe

AP05 erhält geprüfte Audio- und 3D-Artefakt-IDs für die Medienproduktion. AP06 erhält die exportierten Modelle, Vorschaubilder und technischen Prüfbelege für die Verpackung. AP04 nimmt Audioausgaben, Modelle und Unreal-Import ab.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP04-T01 · Musik im Chat | Ein kurzer Auftrag liefert eine abspielbare WAV-Datei. Der Dienststatus, Job und Dateipfad sind zuordenbar. |
| AP04-T02 · Audioarten und Rechte | Stimme, Atmosphäre und SFX lassen sich jeweils prüfen. Laufzeit, Format und Lizenzstatus sind dokumentiert. |
| AP04-T03 · Blender im Chat | Open WebUI erhält die geprüfte `.blend`-, `.glb`- und Vorschaudatei. Ein absichtlich fehlendes Ergebnis wird als Fehler gemeldet. |
| AP04-T04 · Blender nach Unreal | Testmodul bleibt nach Import maßhaltig, Tür dreht am Scharnier, Kollision und Interaktion bestehen. Ein Build-Protokoll ist vorhanden. |
| AP04-T05 · Engine- und Editorzustand | Bei falscher Engine-Version oder fehlendem Editor liefert der Adapter einen verständlichen Zustand. Bedarfssteuerung greift. |

**Herkunft:** Audio, Blender, Unreal und Git-Projektanbindung aus F09 und §§34–37 der Erweiterung. Zugeordnet sind PILOT-03 und PILOT-06. Die Nachweise für die gemeinsamen Integrationskriterien werden in AP06 zusammengeführt.
