# NEXUS AP02 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Open Terminal und Unreal-MCP waren beide auf 8000 vorgesehen | Portkorrektur geprüft | Open Terminal auf 8001 und „Lokaler PC“ auf dieselbe URL gestellt. Unreal-MCP ist im APORIA-Projekt auf 8000 konfiguriert. Chat-Gesamttest offen. |
| ERR-005 · Nativer Open-Terminal-Zugriff auf das Windows-Benutzerprofil | Im Containerpfad behoben und laut B11 geprüft | Der Negativtest auf das Windows-Benutzerprofil liefert im Container HTTP 404. Ordnerfreigaben im Chat sowie die eingeschränkten Windows-Rechte für native Adapter separat abnehmen. |
| ERR-009 · Executor und Comfy-Bridge erwarten A: | Offen | Gemeinsame Projektwurzel konfigurieren. Positiver Lauf auf E: und Ablehnung von Zielen außerhalb der Projektfreigabe. |
| Wiederholung nach unklarem Auftragsstatus | Prüfpunkt | Externe ID und Ergebnis zuerst abgleichen. Neustarttest mit exakt einer Ausführung belegen. |
