# NEXUS AP05 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Comfy-Bridge nutzt unvollständigen Beispielworkflow | Offen | Einen vollständigen API-Workflow ablegen. Ein lokaler Testlauf muss eine geprüfte Bilddatei liefern. |
| ComfyUI-Endpunkt war bei der Bestandsaufnahme nicht erreichbar | Offen | Bedarfsstart und Bereitschaft prüfen. Fehlender Listener muss als Dienstfehler sichtbar werden. |
| Resolve-Edition und externe Steuerung unbestätigt | Offen | Edition und Schnittstelle am installierten Programm prüfen. FFmpeg-Schnitt unabhängig abnehmen. |
| Alpha- und Container-Kompatibilität | Prüffall | Für das gewählte Zielformat echten Alphakanal, Framezahl und erfolgreichen Import belegen. |

## Umsetzung 06.12.2026 · AP05.07 Qualitätsprofile (Bau-Reihenfolge Schritt 13)

Gemeinsames Modul `NEXUS/qualitaet.py` mit AP04.06 (Video, ComfyUI-Graph). Keine Korrekturen am Plan nötig. ComfyUI lief beim Test nicht (Port 8188 ohne Antwort); die Graphprüfung wurde mit einer Knotenbeschreibung im Format von `/object_info` getestet. Eine vorhandene Dry-Run-Prüfung aus AP02.04 wurde im Code nicht gefunden – die Graphprüfung `comfy_graph_pruefen` ist dieser Dry-Run und wird beim echten Submit (AP05.02) vor dem Start aufgerufen.
