# NEXUS AP01 – Abschlussbericht

**Stand 06.12.2026 · Bauabnahme offen**

| Nachweis | Belegter Stand |
| --- | --- |
| Installation | Windows und Hardware inventarisiert. Open WebUI, Ollama, FreeLLMAPI, Entwicklerwerkzeuge und Startdateien gefunden. |
| Modellumschaltung | Baustein 10 dokumentiert getestete Fallbacks und Positivliste. Die aktuelle Oberfläche und die Provider-Verfügbarkeit müssen erneut geprüft werden. |
| Kaltstart | Im Zwischenstand zu Baustein 11 ist L1 bestanden: Docker nach rund 4 s, Open Terminal nach rund 8 s, Open WebUI nach rund 44 s erreichbar. AP01-T01 bleibt bis zum HTTP-gesteuerten Browserstart und zum Doppelstart-Test offen. |
| Stopp | Der erste L2-Lauf scheiterte. Nach der Korrektur des Wächters ist der zweite, isolierte L2-Lauf im Baustein-11-Zwischenstand als bestanden dokumentiert. Das Log zeigt um 11:14:29 den Stopp von Container, Docker Desktop und WSL. Der kombinierte Lauf aus Ein-Klick-Start und anschließendem Schließen sowie L3 über den STOP-Starter und AP01-T05 für fremde Dienste bleiben offen. |
| Ressourcen | Die WSL-Konfiguration setzt 8 GB RAM, 8 Prozessoren und 4 GB Swap an. Die geprüfte Container-Instanz hatte ein 4-GiB-RAM- und ein 4-CPU-Limit. Das Lastprofil für parallele Aufträge steht noch aus. |

## Aktueller Stand AP01–AP06

| Paket | Bereits belegt | Nächster offener Nachweis |
| --- | --- | --- |
| AP01 | B11-L1 und der isolierte Wiederholungslauf von B11-L2 bestanden. Die Modellwahl ist vorhanden. | Kombinierter Start/Stopp, STOP-Starter, HTTP-Bereitschaft, Doppelstart und Gratis-Fallback in der Oberfläche. |
| [AP02](../AP02/Abschlussbericht.md) | „Lokaler PC“ lief im isolierten Container und antwortete auf 8001. B11 dokumentiert den bestandenen Profil-Negativtest. | Chat-Freigaben, lesender Musikstatus im Chat, Executor von A: auf E:, Auftragsablage und Lastgrenzen. |
| [AP03](../AP03/Bauplan.md) | Coding-Werkzeuge und vorhandene Wissensfunktionen sind inventarisiert. | Claude Code und Codex über die eingebaute Anbindung im Container (AP03.01), danach Bewertung, Lernen und Auslese (AP03.06). |
| [AP04](../AP04/Abschlussbericht.md) | Musik-Status früher direkt geprüft. Blender hat GLB erzeugt und wieder importiert. Unreal-MCP ist als Verbindung eingerichtet. | Audio- und 3D-Auftrag aus dem Chat, Audacity-Bearbeitung sowie Unreal-Szenen- und Build-Nachweis. |
| [AP05](../AP05/Bauplan.md) | ComfyUI-Dateien und Modellgewichte sowie FFmpeg und Resolve gefunden. Krita ist in den geprüften Installationslisten nicht nachgewiesen. | ComfyUI-Render und Medienauftrag aus dem Chat, Resolve-Steuerung und Krita-Verfügbarkeit. |
| [AP06](../AP06/Abschlussbericht.md) | Die zwölf Ziele sind allen Bauplänen und Abnahmetests zugeordnet. | Integrierter Systemlauf sowie eigene Nachweise für Auslieferung, Social Media, Handelssimulation und Updates. |

Die direkte Stichprobe um 11:14 zeigte FreeLLMAPI mit HTTP 200. Open WebUI, Ollama, Musik-API, Local Executor und ComfyUI lauschten zum Prüfzeitpunkt nicht auf ihren vorgesehenen Ports. Open Terminal antwortete in der vorangehenden Stichprobe mit HTTP 200 und wurde während der parallelen Stoppprüfung beendet. Die Zeitpunkte dokumentieren beobachtete Betriebszustände.

Lokale Referenzen: `KI_Daten/Agenten/Baustein11_Zwischenstand.md` und `KI_Daten/Logs/Lebenszyklus.log`. Der laufende Prüfentwurf zur Planung liegt in `Pruefung_AP01-AP06_2026-12-06.md`.

## Zur späteren Abnahme

- [ ] AP01-T01 bis AP01-T05 mit Datum, Version, Beobachtung und Nachweis eintragen.
- [ ] Übrige Laufzeitentscheidungen und offene Abweichungen erfassen.
- [ ] Freigabe und Übergabe an AP02 festhalten.

Nachweise und Protokollpfade werden beim jeweiligen Test ergänzt.

## Planungsstand 06.12.2026 (Agenten- und Modellrouting)

Nur Planung, keine Implementierung und keine Abnahme. Planabnahme durch den Nutzer offen. Details: [Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md).

- Unterarbeitspakete AP01.03a–e und AP01.04a–b geplant, Vertragsverzeichnis und zyklenfreie Bau-Reihenfolge ergänzt.
- AP01-T04 an die neue Datenregel angepasst, AP01-T09 ergänzt.
- Zusätzlich technisch belegt (Baustein-11-Zwischenstand): Leerlauf-Abschaltung und STOP-Starter mit fremden Prozessen bestanden. Der Ein-Klick-Test mit dem Browser des Nutzers steht aus.
