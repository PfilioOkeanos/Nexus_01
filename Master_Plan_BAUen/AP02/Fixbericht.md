# NEXUS AP02 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Open Terminal und Unreal-MCP waren beide auf 8000 vorgesehen | Portkorrektur geprüft | Open Terminal auf 8001 und „Lokaler PC“ auf dieselbe URL gestellt. Unreal-MCP ist im APORIA-Projekt auf 8000 konfiguriert. Chat-Gesamttest offen. |
| ERR-005 · Open Terminal hat Hostrechte des Benutzers | Offen | Ungehärtete Agentenfreigabe deaktivieren. Windows-Worker und NTFS-Grenzen prüfen. `access_grants` beschränkt die Nutzer der Verbindung, der Dateibrowser-Startordner beschränkt keine Terminalzugriffe. |
| ERR-009 · Executor und Comfy-Bridge erwarten A: | Offen | Gemeinsame Projektwurzel konfigurieren. Positiver Lauf auf E: und Ablehnung von Zielen außerhalb der Projektfreigabe. |
| Wiederholung nach unklarem Auftragsstatus | Prüfpunkt | Externe ID und Ergebnis zuerst abgleichen. Neustarttest mit exakt einer Ausführung belegen. |
