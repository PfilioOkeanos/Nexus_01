# NEXUS AP02 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Open Terminal und Unreal-MCP waren beide auf 8000 vorgesehen | Portkorrektur geprüft | Open Terminal auf 8001 und „Lokaler PC“ auf dieselbe URL gestellt. Unreal-MCP ist im APORIA-Projekt auf 8000 konfiguriert. Chat-Gesamttest offen. |
| ERR-005 · Nativer Open-Terminal-Zugriff auf das Windows-Benutzerprofil | Im Containerpfad behoben und laut B11 geprüft | Der Negativtest auf das Windows-Benutzerprofil liefert im Container HTTP 404. Ordnerfreigaben im Chat sowie die eingeschränkten Windows-Rechte für native Adapter separat abnehmen. |
| ERR-009 · Executor und Comfy-Bridge erwarten A: | Offen | Gemeinsame Projektwurzel konfigurieren. Positiver Lauf auf E: und Ablehnung von Zielen außerhalb der Projektfreigabe. |
| Wiederholung nach unklarem Auftragsstatus | Prüfpunkt | Externe ID und Ergebnis zuerst abgleichen. Neustarttest mit exakt einer Ausführung belegen. |

## Planänderungen 06.12.2026 · Agenten- und Modellrouting

| Problem | Planstelle | Bisherige Regelung | Neue Regelung | Begründung | Auswirkung |
| --- | --- | --- | --- | --- | --- |
| W5 Nachtbetrieb gegen Bestätigung ab R2 | AP02.03, AP06.06 | Bestätigung je Aktion ab R2, Nachtbetrieb mit vorab erlaubten R0–R2 | Auftragsgebundene Vorabfreigabe durch den Nutzer (AP02.03b), nur R0–R2, begrenzt, widerrufbar | Widerspruch auflösen ohne Abschwächung | AP06.06 nutzt nur Vorabfreigaben |
| Auftragsvertrag ohne Felder für Rolle, Modell, Skills, Prüfung | AP02.05 | allgemeine Feldliste | Vertrag v1 mit Mindestfeldern (AP02.05a) | Agenten- und Modellarchitektur braucht sie | AP03.06, AP06.04 lesen daraus |
| Parallelität pauschal | AP02.06 | Reserven aus Messwerten, ohne Messverfahren | Messung mit Lastprofilen, exklusiver GPU-Platz, DAG, Schreibsperren (AP02.06a) | Überlastung vermeiden | AP04/AP05 melden Ressourcenprofile |
