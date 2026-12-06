# NEXUS AP04 – Musik, Blender und Unreal

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP02 für Werkzeug- und Dateizugriff. AP03 für Coding-Delegation.

**Ergebnis:** Open WebUI beauftragt einen WAV-Export sowie einen Blender-Export. Ein Testasset wird in ein Unreal-Testprojekt übernommen und geprüft.

## Ausgangslage

Die Musik-API 1.0 antwortete auf 8770. Ihre Worker-Zustände änderten sich zwischen den Messzeitpunkten. Blender 5.3.0 erzeugte im Hintergrund eine `.blend`- und eine `.glb`-Datei. Ein separater Reimport ergab ein Mesh mit 12 Flächen. Unreal Engine Assets Exporter 4.4.8 liegt als Add-on vor. Unreal-Editoren 5.7 und 5.8 sind installiert. Das APORIA-Projekt enthält die Unreal-MCP-Verbindung auf `127.0.0.1:8000/mcp`. Der laufende Editor und seine MCP-Werkzeuge wurden bisher nicht geprüft.

## Aufgaben

1. **AP04.01 · Audio erzeugen und prüfen.** Die vorhandene Musik-API über das AP02-Gateway für einen kurzen Loop mit freigegebenen Parametern anbinden. Den bestehenden `musik_status` aus AP02.04 verwenden. Laufzeit, Audioeigenschaften und WAV-Datei dem gemeinsamen Job zuordnen. Stimme, SFX, Atmosphäre und Musik getrennt verarbeiten. Arrangement, Spuren, Analyse und Mix verwenden die geprüften Audiodateien. Für kommerzielle Nutzung Modell-, Sample- und gegebenenfalls Stimmenrechte dokumentieren. Den Import in eine Video-Timeline prüft AP05.
2. **AP04.02 · Blender-Asset per Prompt erstellen und exportieren.** `blender_asset_exportieren` aus registriertem Projekt, geprüfter Vorlage und typisierten Einstellungen bauen. Der Prompt steuert erlaubte Parameter wie Form, Maße und Material. Das begrenzte Skript erzeugt im Blender-Hintergrundlauf `.blend`, `.glb` und Vorschau. Export durch Reimport prüfen und Texturen, Material, Maßstab, Pivot, UVs und Polygonbudget protokollieren. Für APORIA optional LOD, Kollisionen und Materialslots ergänzen. Blender-MCP gehört zu einem gesonderten Pilot für eine geöffnete Szene.
3. **AP04.03 · Unreal-Szenen per Prompt bearbeiten, importieren und bauen.** Ein Testmodul mit Tür und Fenster verwenden. Engine-Version im Projektregister hinterlegen. Offizielle Editor-Skripte, Import und Build zuerst prüfen. Den vorhandenen Exporter einsetzen, wenn Vergleichstest und Lizenz passen. Ein Agent soll in einer Testkopie ein Asset importieren, platzieren, per Transform bearbeiten und die Szene speichern können. Unreal-MCP für den geöffneten Editor gesondert testen. Ergebnis nach erneutem Laden anhand von Maßstab, Scharnier-Pivot, Kollision und Materialien kontrollieren. Gameplay-Änderungen verwenden die Agentendelegation aus AP03. Build und Spieltest erhalten eigene Nachweise.
4. **AP04.04 · Fachliche Prüfwerte übergeben.** Audio- und 3D-Adapter füllen die gemeinsamen Artefaktfelder aus AP02.05 mit Herkunft, Version, Vorlage, Lizenz und Prüfergebnis. AP04 übergibt die WAV-Dateien, Modelle, Texturen und bereits erzeugten Vorschaubilder. Das Paket, die beiliegenden Nutzungsbedingungen und der Inseratsentwurf gehören zu AP06. GPU-Bedarf an die vorhandene Warteschlange melden.
5. **AP04.05 · Audacity per Prompt für Tonbearbeitung anbinden.** Einen verfügbaren Steuerungsweg am installierten Audacity prüfen. Zuerst eine erlaubte, reproduzierbare Bearbeitung auf einer Arbeitskopie umsetzen, etwa Zuschnitt oder Ein-/Ausblenden. WAV exportieren und Ergebnis mit Dauer und Bearbeitungsschritten über den AP02-Auftrag zurückmelden.

6. **AP04.06 · Fachliche Qualitätsprofile und Prüfschritte (Planung 06.12.2026).** Jede Prüfung zuerst deterministisch, Modelle nur für Bewertung ohne messbare Regel. Testfälle gehen in den Benchmark AP03.10.
   - **Blender** (Rolle Blender-Agent, Modell mit Code- und Werkzeugfähigkeit): Geometrie und Topologie (Flächenzahl, nicht-mannigfaltige Kanten), Maßstab, Pivot, Materialslots, UVs, Objektstruktur, Animation, Export und Wiederimport. Automatisch per Blender-Hintergrundskript prüfbar.
   - **Unreal** (Rollen Unreal-Agent und Coding-Agent): C++ und Blueprints, Asset-Import, Gameplay, Architekturregeln des Projekts, Kompilierung, Automation Tests, Performance, Interaktion (Tür, Fenster). Prüfung über Build-Protokoll, Automation Tests und erneutes Laden.
   - **Audio** (Rolle Audio-Agent): Dateiformat, Dauer, Abtastrate, Pegel, Stille und Übersteuerung, getrennte Spuren, Importierbarkeit. Prüfung mit FFmpeg bzw. ffprobe.
   - Keine neue Anwendung installieren, wenn vorhandene Werkzeuge reichen.

## Übergabe

AP05 erhält geprüfte Audio- und 3D-Artefakt-IDs für die Medienproduktion. AP06 erhält die exportierten Modelle, Vorschaubilder und technischen Prüfbelege für die Verpackung. AP04 nimmt Audioausgaben, Modelle und Unreal-Import ab.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP04-T01 · Musik im Chat | Ein kurzer Auftrag liefert eine abspielbare WAV-Datei. Der Dienststatus, Job und Dateipfad sind zuordenbar. |
| AP04-T02 · Audioarten und Rechte | Stimme, Atmosphäre und SFX lassen sich jeweils prüfen. Laufzeit, Format und Lizenzstatus sind dokumentiert. |
| AP04-T03 · Blender im Chat | Open WebUI erhält die geprüfte `.blend`-, `.glb`- und Vorschaudatei. Ein absichtlich fehlendes Ergebnis wird als Fehler gemeldet. |
| AP04-T04 · Blender nach Unreal und Szenenbearbeitung | Der Prompt importiert und verändert ein Testobjekt in einer Arbeitskopie. Nach erneutem Laden liegen Transform, Maßstab, Pivot, Kollision und Interaktion vor. Ein Build-Protokoll ist vorhanden. |
| AP04-T05 · Engine- und Editorzustand | Bei falscher Engine-Version oder fehlendem Editor liefert der Adapter einen verständlichen Zustand. Bedarfssteuerung greift. |
| AP04-T06 · Audacity | Ein Prompt bearbeitet eine Audio-Arbeitskopie über die geprüfte Audacity-Anbindung. Die erwartete Änderung und die abspielbare Exportdatei sind belegbar. |
| AP04-T07 · Qualitätsprofile | Für Blender, Unreal und Audio laufen die deterministischen Prüfschritte auf je einem Positiv- und einem absichtlich fehlerhaften Testartefakt und erkennen den Fehler. Die Fälle stehen im Benchmark AP03.10. |

**Herkunft:** Audio, Blender, Unreal und Git-Projektanbindung aus F09 und §§34–37 der Erweiterung. Zugeordnet sind PILOT-03 und PILOT-06. Die Nachweise für die gemeinsamen Integrationskriterien werden in AP06 zusammengeführt.
