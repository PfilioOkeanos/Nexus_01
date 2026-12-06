# NEXUS AP03 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| ERR-004 · Dauerhaftes Vorlesen | Offen | Gespräch kurz halten, Vorlesen separat wählen und eine laufende Ausgabe abbrechen können. |
| ERR-007 · Delegation bisher nicht durchgehend belegt | Offen | Codex und Claude Code über denselben Auftragsvertrag testen. Diff und unabhängigen Testbericht zurückgeben. |
| ERR-008 · Veraltete Wissensquellen, doppelte Definitionen | Offen | Ursprüngliche Quellen aktualisieren, Import und Wiederaufnahme prüfen. Leere Sammlung und doppelte Debug-Quelle erst nach Zuordnungsprüfung bereinigen. |
| ERR-010 · Antigravity-CLI kann nach Update fehlen | Bestand erneut belegt | V1.2 dokumentiert Neuinstallation und Prüfung. Vor einer Delegation Version und ausführbaren Pfad prüfen. |

## Planänderungen 06.12.2026 · Agenten- und Modellrouting

| Problem | Planstelle | Bisherige Regelung | Neue Regelung | Begründung | Auswirkung |
| --- | --- | --- | --- | --- | --- |
| W4 Stichwort-Router und Kontextanalyse als konkurrierende Instanzen | AP03.01, AP03.09 | Router und Pipe entscheiden je selbst per Stichwort | Ein Auftragsprofil (AP03.09a), Router und Pipe sind Nutzer, Stichwörter nur Rückfall | Eine Entscheidungsinstanz | AP01.03a/c, AP03.04b |
| W11 Selbstbewertung möglich | AP03.06 | lokaler Analyst und Prüfer im Reflexions-Job | Lehrer und Prüfer nie identisch mit dem geprüften Modell, deterministische Tests haben Vorrang | Aussagekraft der Bewertung | AP03.06b, AP03.10 |
| Agentenrollen an feste Modelle gebunden | AP03.01 | Rolle = Open-WebUI-Modell mit festem Grundmodell | Agentenregister trennt Rolle und Modell (AP03.01b) | Architekturgrundsatz | AP01.03c wählt Modell je Auftrag |
| Alle Skills werden mitgeschickt | AP03.03 | feste Zuordnung je Modell (B8) | Skill-Register, Auswahl nach Profil | Kontingent und Kontextgröße | AP03.03b |
| Lernen ohne Ursachenzuordnung | AP03.06 | Mängel zählen, Vorschläge | Ursachen zuerst, nur Modellursachen ins Modell-Leistungsbuch, Lernstufen L0–L5 | faire Auslese | AP03.06a–c |
