# NEXUS AP04 – Abschlussbericht

**Stand 06.12.2026 · Bauabnahme offen**

| Teil | Vorhandener Nachweis |
| --- | --- |
| Musik | Lokale Statusabfrage und OpenAPI-Schema geprüft. Ein neuer Audioauftrag aus Open WebUI wurde noch nicht abgenommen. |
| Blender | Das lokale Testmodell wurde als BLEND und GLB exportiert. Der GLB-Reimport ergab ein Mesh mit 12 Flächen. Die Chat-Anbindung und Vorschauerzeugung stehen aus. |
| Unreal | Editor-Versionen und MCP-Konfiguration gefunden. Aktiver Editor, Exporter, Import und Build sind noch zu testen. |

## Zur späteren Abnahme

- [ ] Alle Abnahmetests aus dem [Bauplan](Bauplan.md) mit Datei-, Job- oder Build-Nachweisen eintragen.
- [ ] Qualitätsprofile und Lizenzstatus der übergebenen Artefakte dokumentieren.
- [ ] Abgenommene Ausgaben für AP05 und AP06 referenzieren.

## Planungsstand 06.12.2026 (Agenten- und Modellrouting)

Nur Planung, keine Implementierung und keine Abnahme. Planabnahme durch den Nutzer offen. Details: [Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md).

- AP04.06 und AP04-T07 geplant.

## AP04.06 · Fachliche Qualitätsprofile (06.12.2026, Nachweisstufe: getestet)

`NEXUS/qualitaet.py`, nur vorhandene Werkzeuge (ffprobe/ffmpeg 9.1, Blender 5.3 im Hintergrund):
- **Audio** QA01–QA06: Datei/lesbar, Format, Dauer, Abtastrate/Kanäle, Übersteuerung (Spitze > −0,1 dB), Stille (Mittel < −60 dB).
- **Blender** QB01–QB07: Import/Wiederimport, Flächenbudget, nicht-mannigfaltige Kanten, Maße, Material, UV, Pivot; verständliche Meldung, wenn Blender fehlt.
- **Unreal** QU01–QU03: Kompilierfehler, Build ohne Erfolgsbeleg, fehlgeschlagene Automation-Tests.

| Test (AP04-T07) | Ergebnis |
| --- | --- |
| Audio: sauber, übersteuert, still, zu kurz/falsche Rate, fehlt, kaputt, MP3 | 7/7 |
| Blender: Würfel ok, offenes Mesh ohne Material/UV, Budget, Maßstab, fehlt, Blender fehlt | 6/6 |
| Unreal-Protokolle: Erfolg, Kompilierfehler, Test fehlgeschlagen, leer | 4/4 |
| Benchmark `qualitaet_v0` (Lauf 10) | 5/5 (Audio, Video, Blender, Unreal, ComfyUI) |

Offen: Anbindung an die Fachadapter AP04.01–AP04.05 (Prüfung nach jedem Export), Unreal-Build im Editor.
