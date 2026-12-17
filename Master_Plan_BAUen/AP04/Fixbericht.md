# NEXUS AP04 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Musik-API antwortet, Worker-Zustand kann wechseln | Beobachtet | Status vor Auftrag abfragen und erst nach gültiger WAV-Ausgabe Erfolg melden. |
| Blender-MCP in geprüften Einstellungen nicht vorhanden | Optional | Den funktionierenden Hintergrundexport zuerst anbinden. Live-Szene nur bei Bedarf als separaten Pilot testen. |
| Pivot oder Material geht beim Unreal-Import verloren | Prüffall | Maßstab, Materialslots, Scharnier-Pivot und Kollision vor und nach dem Import vergleichen. |
| Unreal-MCP teilt den alten Port 8000 mit Open Terminal | Portkonflikt behoben | Open Terminal nutzt 8001. Echten Zugriff des Adapters auf den geöffneten Unreal Editor separat abnehmen. |

## Umsetzung 06.12.2026 · AP04.06 Qualitätsprofile (Bau-Reihenfolge Schritt 13)

Dateien (KI_Daten): neu `NEXUS/qualitaet.py` (Audio, Blender, Unreal-Protokoll; gemeinsam mit AP05.07), Test `NEXUS/tests/ap0406_0507_test.py`, Benchmarksatz `NEXUS/benchmark/faelle/qualitaet_v0.jsonl`; geändert `NEXUS/benchmark/benchmark.py` (interne Prüfung `qualitaet:<Gruppe>`, Sicherung `.vorAP0306.bak` von heute).

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Blender-Prüfung meldete einen geschlossenen Würfel als „24 nicht-mannigfaltige Kanten“: der glTF-Import trennt Vertices an UV-/Normalen-Nähten | Behoben, getestet | Vor der Kantenprüfung `remove_doubles` (nur in der Prüfkopie). B1 ok, B2 erkennt das offene Mesh (4 Kanten). |
| Testgenerator: `bm.faces[0]` ohne `ensure_lookup_table` (Blender 5.3) | Behoben | Testskript korrigiert. |
| Ein Würfel hat nach dem glTF-Reimport 12 Flächen (Dreiecke) – bestätigt die Ausgangslage („Reimport 12 Flächen“) | Hinweis | Flächenbudgets beziehen sich auf Dreiecke. |
| Unreal-Prüfung nur über Protokolle (Build, Automation) | Einschränkung | Build und Automation Tests selbst brauchen den Editor/UBT (AP04.03); der Prüfer verlangt eine ausdrückliche Erfolgszeile. |

---

## AP04.01 – 06.12.2026
- F1: `/suche` erwartet Parameter `q`, Werkzeug sendete `text` → korrigiert vor Einspielen.
- F2: Assistentenliste in `assistenten_einrichten.py` endete mit zwei Leerzeilen → Patch per Skript schlug fehl, per Edit gesetzt.
- F3: Heredoc zerlegte `\n` in einem Windows-Pfad im Test → per Edit korrigiert (bekannte Falle).
- F4: Autostart: Liste `["cmd","/c","start","Musik-API","/min","cmd","/c",BAT]` mit Leerzeichen im Pfad → Nutzer sah 4× „Musik-API nicht gefunden“. Korrigiert auf `cmd /c start "Musik-API" /min "<BAT>"`; API manuell neu gestartet (antwortet nach 6 s). Ungeprüft.
- Plankorrektur: Cloud-Modelle dürfen `musik_sound` (Nutzerentscheidung, Grund: Blender + 32 GB RAM); andere PC-Werkzeuge bleiben für Cloud gesperrt.

- 17:05 Befund: cloud.auto im Modus legacy rief Werkzeuge nur über das Hilfsmodell auf, Bearbeitungen wurden nie ausgeführt, Antwort "kein Zugriff". Fix: cloud.auto/:smart/:fast auf function_calling=native (Test per API: Modell ruft sound_bearbeiten mit stille_entfernen + hohe_toene_ab_hz=5000 selbst auf). Sicherung assistenten_einrichten.py.vorNative.bak. Ausführung im Chat: Nutzertest offen.


## AP04.02 – Fortsetzung der Blender-Übergabe am 07.12.2026

| Befund | Status | Nachweis |
| --- | --- | --- |
| OpenWebUI enthält noch acht Funktionen, während `blender_tool.py` 2.0.0 und der Installer 15 erwarten. | Aktualisierung offen | Werkzeug `blender_3d` in OpenWebUI read-only geprüft, acht Funktionen gespeichert. `auto`, `cloud.auto:smart` und `qwen3:14b` haben die Werkzeug-ID bereits zugewiesen. |
| Textursuche übersah Kartensätze mit generischen Dateinamen unter Auflösungsordnern wie `Ziegel/rot/2K`. Gleichnamige Treffer konnten eine besser passende Variante überschreiben. | Korrigiert und mit Testdaten geprüft | Suche berücksichtigt den relativen Pfad, sammelt Karten pro Satz und behält bei Namensgleichheit den bevorzugten Treffer. Geprüft mit verschachteltem Satz, doppeltem Namen, Umlaut und unvollständigem Satz. Sicherung `blender_tool.py.vorTextursuche.bak`. |
| Diese Codex-Sitzung erreicht den lokalen OpenWebUI-Port nicht und kann Blender 5.3 auf E: nicht starten. | Live-Nachweis offen | HTTP-Healthcheck endet mit WinError 10013. Blender endet bereits bei `--version` mit `0xC0000022`. |
