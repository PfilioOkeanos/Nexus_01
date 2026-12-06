# NEXUS AP06 – Auslieferung, Simulation und Gesamtabnahme

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP01–AP05 für die gemeinsame Kernabnahme. Externe Fachbereiche werden separat geprüft und freigegeben.

**Ergebnis:** Geprüfte Produktionsaufträge sind auslieferbar. NEXUS hat nachvollziehbare Freigaben, Betriebsstatus und einen getesteten Rückweg.

## Aufgaben

1. **Pakete für den Verkauf vorbereiten.** Drei eigene 3D-Modelle aus AP04 mit Vorschauen, Versions- und Dateiliste, Format, Maßstab, Texturen, Nutzungsbedingungen und Lizenznachweis in einem ZIP bündeln. Paket öffnen, enthaltene Modelle importieren und den Inseratsentwurf prüfen. Konto, Plattform, Dateien und Preis werden beim konkreten Veröffentlichungsschritt bestätigt.
2. **Social-Media-Entwürfe für eigene Kanäle.** Text, Bild, Clip, Beschreibung und Vorschau lokal erstellen. Eigene Accounts im Projektregister erfassen und Berechtigungen nach Lesen, lokalem Entwurf, Plattform-Entwurf und Veröffentlichung begrenzen. Öffentliche Änderungen benötigen konkrete Bestätigung. Geplanten Testbeitrag vor Ausführung abbrechen und das Ergebnis protokollieren. Sicherheitsaufklärung kann mit fiktiven Beispielen als lokaler Entwurf entstehen.
3. **Handelssystem in seiner Testumgebung anbinden.** Vorhandenes separates Handelssystem und dessen Belege weiterverwenden. Stufen FIN0–FIN3 bedeuten synthetische oder historische Daten, freigegebenes Lesen, reproduzierbare Simulation/Paper-Trading und gegebenenfalls offizielle Broker-Sandbox mit Testkonten. Auftrag und simuliertes Ergebnis mit ID speichern, bei Timeout den simulierten Orderstatus zuerst abfragen. Test- und Echtkonten technisch trennen. Die Finanzabnahme umfasst keine realen Finanztransaktionen.
4. **Betriebs- und Änderungsübersicht führen.** Open WebUI oder eine begrenzte Statusansicht zeigt Dienste, Aufträge, Agenten, Modelle, Kostenstatus, Ressourcen, Freigaben und aktive Versionen. Vorschläge, Änderungen, Stopps und Rollbacks in einem Änderungsjournal erfassen. Authentifizierung, Protokollaufbewahrung und Rücksicherung vor unbeaufsichtigtem Betrieb testen. Referenzierter Git-Commit und Artefakt-Prüfsumme machen Freigaben reproduzierbar.
5. **Erweiterungen kontrolliert zulassen.** Erst nach mehreren erprobten Adaptern ein gemeinsames SDK ableiten. Manifest enthält Herkunft, Version, Kompatibilität, Fähigkeiten, Abhängigkeiten, Lizenz, Kosten, Rechte und Rückweg. Bestehende Lösungen vor Eigenbau vergleichen. Technologie-Recherche erzeugt Vorschläge ohne Installationsfreigabe. Entwicklung, Test, produktionsnahe Prüfung und Betrieb trennen. Ein unabhängiger Freigabeschritt prüft Herkunft, Paketintegrität, Abhängigkeiten, Regressionsnachweis und Rollback. Änderungen am Sicherheitskern bleiben besonders geschützt. Automatische Produktivfreigaben durch den implementierenden Agenten sind ausgeschlossen.
6. **Kernbetrieb abnehmen.** In frischer Open-WebUI-Sitzung einen vollständigen Ablauf vom Starter bis zur geprüften Datei durchspielen. Danach gleichzeitige unabhängige Aufträge, Neustart, erschöpfte Kontingente, Ressourcenmangel, Not-Aus und Wiederherstellung testen. Nachtbetrieb nutzt ausschließlich vorab erlaubte R0–R2-Aufgaben mit begrenzten Wiederholungen und ohne Zusatzkosten. Veröffentlichung, Handelssimulation und weiterführende Evolutionsfunktionen haben eigene Abnahmen.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP06-T01 · Gesamtaufträge und Nachtbetrieb | Chat, Werkzeug, Auftrag, Datei und Prüfbericht sind verbunden. Wiederanlauf, Kapazitätsgrenze und Not-Aus wurden mit Testdaten geprüft. |
| AP06-T02 · Asset-Paket und Social Media | Drei geprüfte Modelle samt Vorschau liegen im ZIP. Post bleibt Entwurf. Ein geplanter Testpost ist ohne externen Aufruf abbrechbar. |
| AP06-T03 · Broker-Simulation | Reproduzierbarer Paper-Trade ergibt eine simulierte ID und einen belegten Status. Ein Echtkonto steht dem Testweg nicht zur Verfügung. |
| AP06-T04 · Erweiterung und Werkzeugwechsel | Sauberer Wechsel auf einen kompatiblen Adapter in TEST. Rechte, Lizenz, aktive Version und Prüfergebnis sind dokumentiert. |
| AP06-T05 · Fehlerhaftes Update und Rollback | Fehler wird in der Testumgebung erkannt. Der bisherige freigegebene Stand ist wiederherstellbar. |
| AP06-T06 · Freigabe und Stopp | Unvollständige Freigabe, impulsiver Sprachbefehl oder nicht autorisierte Accountänderung führen zu keiner externen Wirkung. Die Entscheidung ist nachvollziehbar. |

**Herkunft:** F10–F16, Change Manager, externe Profile und Fortentwicklung aus V1.1/V1.2. Zuordnung AC-020, AC-024, AC-026–AC-033, AC-036–AC-040, AC-042, AC-043, AC-045–AC-048 und PILOT-12–PILOT-20. Die übrigen älteren Kriterien bleiben über die Zuordnung in AP01–AP05 verfolgbar.
