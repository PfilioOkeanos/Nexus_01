# NEXUS AP06 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Erweiterungen und Selbstentwicklung zu früh im alten Ablauf | Im Bauplan nachgeordnet | Gemeinsames SDK erst nach erprobten Adaptern. Vergleichstest und unabhängige Freigabe vor einem Release. |
| Veröffentlichung hängt von Account- und Plattformrechten ab | Offen | Ersten Pilot als lokalen Entwurf abnehmen. Plattform-Entwurf, Veröffentlichung und Abbruch mit klarer Berechtigung separat prüfen. |
| Handelssystem-Snapshot belegt keinen laufenden Brokerzugang | Offen | Vorhandenen Testweg prüfen. FIN2/FIN3 nur bei belegtem Testkonto oder Offline-Simulation freigeben. |
| Unbeaufsichtigter Betrieb und Rollback | Offen | Vorher Not-Aus, Wiederherstellung, Kostenlimit und Versionsanzeige im Testlauf belegen. |

## Planänderungen 06.12.2026 · Agenten- und Modellrouting

| Problem | Planstelle | Bisherige Regelung | Neue Regelung | Begründung | Auswirkung |
| --- | --- | --- | --- | --- | --- |
| Betriebsansicht ohne Lern- und Modelldaten | AP06.04 | Dienste, Aufträge, Artefakte | zusätzlich Modelle, Leistung, Kontingente, Auslese, Skills, Wissensaktualität | Nachvollziehbarkeit | liest nur Verträge AP01–AP03 |
| Selbstverbesserung ohne Grenzen für Kernbereiche | AP06.05 | Freigabe für Systemrechte, Kosten, Sicherheitskern | ausdrücklich auch produktive Modelle und Architektur, Trennung Entwicklung/Test/Betrieb | kontrolliertes Lernen | AP03.06c-Austausch läuft als Update |
