# NEXUS AP04 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Musik-API antwortet, Worker-Zustand kann wechseln | Beobachtet | Status vor Auftrag abfragen und erst nach gültiger WAV-Ausgabe Erfolg melden. |
| Blender-MCP in geprüften Einstellungen nicht vorhanden | Optional | Den funktionierenden Hintergrundexport zuerst anbinden. Live-Szene nur bei Bedarf als separaten Pilot testen. |
| Pivot oder Material geht beim Unreal-Import verloren | Prüffall | Maßstab, Materialslots, Scharnier-Pivot und Kollision vor und nach dem Import vergleichen. |
| Unreal-MCP teilt den alten Port 8000 mit Open Terminal | Portkonflikt behoben | Open Terminal nutzt 8001. Echten Zugriff des Adapters auf den geöffneten Unreal Editor separat abnehmen. |
