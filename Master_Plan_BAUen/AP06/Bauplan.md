# NEXUS AP06 – Auslieferung, Simulation und Gesamtabnahme

**Stand 06.12.2026 · Planung**

**Voraussetzungen:** AP01–AP05 für die gemeinsame Kernabnahme. Externe Fachbereiche werden separat geprüft und freigegeben.

**Ergebnis:** Geprüfte Produktionsaufträge sind auslieferbar. NEXUS hat nachvollziehbare Freigaben, Betriebsstatus und einen getesteten Rückweg.

## Aufgaben

1. **AP06.01 · Geprüfte Modelle für den Verkauf bündeln.** Drei Modelle samt Vorschauen und Exportnachweisen aus AP04 übernehmen. Versions- und Dateiliste, Nutzungsbedingungen und Lizenznachweise im ZIP bündeln und ein Inserat entwerfen. Prüfen, ob die entpackten Dateien den geprüften Eingaben entsprechen. Die fachliche Modellprüfung bleibt bei AP04. Konto, Plattform, Dateien und Preis werden beim konkreten Veröffentlichungsschritt bestätigt.
2. **AP06.02 · Social-Media-Entwürfe für eigene Kanäle vorbereiten.** Text, Beschreibung und Vorschau zusammenstellen und Medien aus AP04/AP05 über ihre Artefakt-IDs übernehmen. Neue Medien über dieselben Fachadapter beauftragen. Eigene Accounts im AP02-Projektregister nutzen und dort Lesen, lokalen Entwurf, Plattform-Entwurf und Veröffentlichung getrennt autorisieren. Einen geplanten Testbeitrag über den bestehenden Auftragsabbruch zurückziehen. Sicherheitsaufklärung kann mit fiktiven Beispielen als lokaler Entwurf entstehen.
3. **AP06.03 · Das bestehende Handelssystem für die Simulation anbinden.** Synthetische oder historische Daten, freigegebenes Lesen, Paper-Trading und gegebenenfalls eine offizielle Broker-Sandbox mit Testkonten als getrennte Stufen führen. Der Adapter meldet simulierte Order-ID und Status an AP02.05. Der gemeinsame Auftragskern regelt den Abgleich bei Timeout. Test- und Echtkonten technisch trennen. Die Finanzabnahme umfasst keine realen Finanztransaktionen.
4. **AP06.04 · Vorhandene Betriebs- und Änderungssignale anzeigen.** Dienste, Modelle und Ressourcen aus AP01, Aufträge, Stopps und Freigaben aus AP02, Agenten- und Prüfstatus aus AP03 sowie fachliche Nachweise aus AP04/AP05 zusammen anzeigen. Im Änderungsjournal nur die zusätzlichen Release- und Rollback-Entscheidungen speichern. Vorhandene IDs verknüpfen. Git-Commit und Artefakt-Prüfsumme machen die Freigabe nachvollziehbar.
5. **AP06.05 · Erweiterungen und Releases prüfen.** Ein gemeinsames SDK erst nach mehreren erprobten Adaptern aus dem AP02-Vertrag ableiten. Ein Manifest ergänzt Herkunft, Version, Kompatibilität, Fähigkeiten, Abhängigkeiten, Lizenz, Kosten, Rechte und Rückweg. Alternativen vergleichen. Recherche liefert Vorschläge. Entwicklung, Test, produktionsnahe Prüfung und Betrieb trennen. Unabhängige Freigabe prüft Herkunft, Integrität, Regressionen und Rückweg. Sicherheitsfreigaben werden durch die vorhandene AP02-Richtlinie erzwungen.
6. **AP06.06 · Den integrierten Kernbetrieb abnehmen.** Die gezielten Einzeltests und Prüfdateien aus AP01–AP05 referenzieren. Zusätzlich in einer frischen Open-WebUI-Sitzung den zusammenhängenden Weg vom Start bis zur geprüften Datei ausführen. Diesen Gesamtweg mit mehreren Aufträgen, einem Neustart, Kontingenterschöpfung und Not-Aus prüfen. Nachtbetrieb nutzt vorab erlaubte R0–R2-Aufgaben, das vorhandene Wiederholungsbudget und das Null-Kosten-Profil. Veröffentlichung, Handelssimulation und optionale Erweiterungen haben getrennte Freigaben.

## Übergabe

Der Abschlussbericht verweist auf die technischen Nachweise der zuständigen Pakete, benennt die zusätzlich geprüften Paket- und Gesamtabläufe und hält freigegebene Versionen fest.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP06-T01 · Gesamtaufträge und Nachtbetrieb | Chat, Werkzeug, Auftrag, Datei und Prüfbericht sind verbunden. Wiederanlauf, Kapazitätsgrenze und Not-Aus wurden mit Testdaten geprüft. |
| AP06-T02 · Asset-Paket und Social Media | Drei geprüfte Modelle samt Vorschau liegen im ZIP. Post bleibt Entwurf. Ein geplanter Testpost ist ohne externen Aufruf abbrechbar. |
| AP06-T03 · Broker-Simulation | Reproduzierbarer Paper-Trade ergibt eine simulierte ID und einen belegten Status. Ein Echtkonto steht dem Testweg nicht zur Verfügung. |
| AP06-T04 · Erweiterung und Werkzeugwechsel | Sauberer Wechsel auf einen kompatiblen Adapter in TEST. Rechte, Lizenz, aktive Version und Prüfergebnis sind dokumentiert. |
| AP06-T05 · Fehlerhaftes Update und Rollback | Fehler wird in der Testumgebung erkannt. Der bisherige freigegebene Stand ist wiederherstellbar. |
| AP06-T06 · Freigabe und Stopp | Unvollständige Freigabe, impulsiver Sprachbefehl oder nicht autorisierte Accountänderung führen zu keiner externen Wirkung. Die Entscheidung ist nachvollziehbar. |

**Herkunft:** F10–F16, Change Manager, externe Profile und Fortentwicklung aus V1.1/V1.2. Zuordnung AC-020, AC-022, AC-024, AC-026–AC-040, AC-042, AC-043, AC-045–AC-048 und PILOT-12–PILOT-20. Für die gemeinsame Integrationsabnahme führt AP06 die technischen Einzelbelege aus AP04 und AP05 zusammen.
