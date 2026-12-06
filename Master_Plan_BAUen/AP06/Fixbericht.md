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

## Umsetzung 06.12.2026 · AP06.04 und AP06.05 (Bau-Reihenfolge Schritt 13)

Dateien (KI_Daten): neu `NEXUS/betriebsansicht.py` (Ausgabe `NEXUS/Betriebsansicht/betrieb.html` + `betrieb.md`), `NEXUS/aenderungen.py` (Tabelle `aenderungen`, Ablage `NEXUS/Aenderungen/<id>/neu|test|vorher`), Test `NEXUS/tests/ap0604_0605_test.py`.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Änderungs-ID aus Zeit + Manifest-Hash kollidierte bei zwei gleichen Manifesten in derselben Sekunde | Behoben | Zufallsteil (uuid). |
| Test U10 las das Journal nach Zeit sortiert (mehrdeutig bei gleicher Sekunde), Test U16 kopierte das benötigte Modul nicht in TEST | Test korrigiert | 25/25. |
| Betriebsansicht: Diagrammfarben nach der Referenzpalette des Skills dataviz (eine Reihe Blau, Dunkelmodus eigene Stufe), Tooltip je Balken/Punkt, Tabelle als zugängliche Fassung, Textfassung als Markdown | Umgesetzt | Darstellung im Edge-Bildschirmfoto geprüft. |
