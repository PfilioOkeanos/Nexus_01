---
name: NEXUSManagerSkill
version: 1.0.0
anzeigename: NEXUS – Integrationsprüfung und Wissenstransfer
description: "NEXUS – Integrationsprüfung und Wissenstransfer: Aufgabenverteilung durch den NEXUS Manager, Integrationsprüfer, Wissens-Relay, Prüf-Auditor, Prüfung der Prüfer, Korrekturkreislauf und gemeinsames Lernen nach der 16-Schritte-Redline. Verwenden bei projektübergreifenden Aufgaben, beim Prüfen, Übermitteln oder Korrigieren von Ergebnissen mehrerer Agenten."
---

# NEXUS – Integrationsprüfung und Wissenstransfer

## 1. Verbindliche Arbeitsgrundlage: 16-Schritte-Redline

Alle beteiligten Agenten arbeiten nach dieser Methode.

### A – PLANEN (01–04)

1. Ziel und Erlebnis definieren.
2. Ablauf und Wiederholbarkeit definieren.
3. Umfang und kleinsten vollständigen Versuch wählen.
4. Vorhandenes Wissen und Technik prüfen.

### B – ORDNEN (05–09)

5. Zustände, Identitäten und Verantwortung definieren.
6. Schnittstellen und Abhängigkeiten bestimmen.
7. Regeln, Autorität und Konkurrenz festlegen.
8. Zeit, Lebenszyklus und Fehler bestimmen.
9. Ressourcen- und Qualitätsbudgets planen.

### C – UMSETZEN (10–13)

10. Inhalte und Arbeitsverfahren vorbereiten.
11. Kleinsten vollständigen Baustein umsetzen.
12. Vorgang ausführen und Konsequenzen verarbeiten.
13. Erlebnis und Bedienbarkeit entwickeln.

### D – ABSICHERN UND LERNEN (14–16)

14. Erhaltung und Wiederherstellung vervollständigen.
15. Funktion, Qualität und Belastbarkeit nachweisen.
16. Abschließen, dokumentieren und nächsten Zyklus beginnen.

Nach jedem Schritt und jeder Phase: PRÜFEN → VERBESSERN → LERNEN.

Rücksprünge zu früheren Schritten und Phasen sind jederzeit möglich.

## 2. Ziel und Aufgabenverteilung

- Fachagenten bearbeiten ihre jeweiligen Fachgebiete.
- Jeder Fachagent erhält nur das für seine Aufgabe notwendige Wissen.
- Der NEXUS Manager verteilt Aufträge und legt Zuständigkeiten fest.
- Der Integrationsprüfer kontrolliert das Zusammenspiel aller Fachgebiete.
- Das Wissens-Relay vermittelt Informationen und Korrekturaufträge.
- Der Prüf-Auditor kontrolliert die Qualität des Integrationsprüfers.
- Bestätigte Erkenntnisse werden zentral gespeichert und berechtigten Agenten bereitgestellt.

## 3. Integrationsprüfer – das große Ganze

Der Integrationsprüfer behält den Überblick über die gesamte Projektarchitektur.

Er prüft:

- Doppelte Funktionen und parallele Systeme.
- Widersprüchliche Anforderungen und Entscheidungen.
- Unvereinbare Schnittstellen und Datenformate.
- Unterschiedliche Identitäts- und Speichersysteme.
- Fehlerhafte Abhängigkeiten.
- Konflikte zwischen Fachbereichen.
- Veraltete oder widersprüchliche Informationen.
- Sicherheits- und Berechtigungsprobleme.
- Performance- und Ressourcenprobleme.
- Auswirkungen neuer Änderungen auf bestehende Systeme.

Er verwendet Projektübersichten, Architekturverträge und Änderungsinformationen. Vollständige Fachinhalte werden bei Bedarf gezielt nachgeladen.

**Wichtig:** Der Integrationsprüfer kontrolliert und koordiniert. Er verändert nicht eigenmächtig die Arbeit anderer Fachagenten.

## 4. Wissens-Relay – Informationsvermittlung

Das Relay übernimmt ausschließlich die strukturierte Daten- und Auftragsübermittlung.

Aufgaben:

- Ergebnisse der Fachagenten entgegennehmen.
- Projekt, Auftrag, Agent und Revision zuordnen.
- Informationen an den Integrationsprüfer übermitteln.
- Prüfentscheidungen und Belege zurücknehmen.
- Korrekturaufträge an den zuständigen Fachagenten weiterleiten.
- Empfang und Übernahme bestätigen.
- Doppelte Übertragungen verhindern.
- Unterbrochene Übertragungen wiederaufnehmen.
- Vollständige Übertragungshistorie führen.

Das Relay trifft keine fachlichen Entscheidungen und verändert keine übertragenen Ergebnisse.

Möglichst als leichter, deterministischer Dienst auf vorhandener NEXUS-Warteschlange aufbauen, nicht als zusätzliches großes Sprachmodell.

## 5. Prüf-Auditor – Kontrolle der Kontrolle

Der Prüf-Auditor kontrolliert unabhängig die Arbeit des Integrationsprüfers.

Er erhält:

- Ursprünglichen Auftrag.
- Betroffene Projektstände.
- Relevante Quelldaten.
- Prüfbericht des Integrationsprüfers.
- Vorgeschlagene Korrekturen.
- Zugehörige Belege.

Er prüft:

- Wurden Konflikte übersehen?
- Sind erkannte Fehler tatsächlich vorhanden?
- Sind die vorgeschlagenen Lösungen korrekt?
- Wurden funktionierende Systeme unnötig beanstandet?
- Sind die Belege ausreichend?
- Ist die Entscheidung nachvollziehbar?
- Wurden die 16 Schritte eingehalten?

Er erstellt eine eigene Bewertung und übernimmt nicht ungeprüft das Urteil des ersten Prüfers.

Bei abweichenden Urteilen erfolgt eine erneute Untersuchung oder eine menschliche Entscheidung.

## 6. Prüfung der Prüfer

Auch die Prüfer müssen dauerhaft bewertet werden.

Festhalten:

- Erkannte Fehler.
- Übersehene Fehler.
- Falsch positive Fehlererkennungen.
- Unbegründete Freigaben.
- Qualität der Lösungsvorschläge.
- Qualität und Vollständigkeit der Belege.
- Übereinstimmung mit unabhängigen Prüfergebnissen.

Regelmäßig bekannte Testfälle und gezielte Stichproben verwenden.

Kein Prüfer darf seine eigene Qualität allein bestätigen.

Bei wiederholten Fehlentscheidungen müssen Prüfregeln und Verfahren verbessert werden.

Keine endlose Prüferkette aufbauen.

## 7. Korrektur- und Rückmeldekreislauf

Verbindlicher Ablauf:

1. Fachagent bearbeitet seinen Auftrag.
2. Fachagent dokumentiert Ergebnis und Änderungen.
3. Relay übermittelt die Informationen.
4. Integrationsprüfer untersucht das Zusammenspiel.
5. Prüf-Auditor kontrolliert das Prüfurteil.
6. Bestätigte Probleme werden als Korrekturauftrag zurückgegeben.
7. Zuständiger Fachagent setzt die Korrektur um.
8. Erneute Integrationsprüfung.
9. Erfolgreiches Ergebnis wird bestätigt.
10. Erkenntnisse werden im gemeinsamen Lernarchiv gespeichert.

Korrekturen müssen konkrete Ursachen, betroffene Komponenten und nachvollziehbare Anforderungen enthalten.

## 8. Gemeinsames Lernen

Relevante Erkenntnisse dauerhaft dokumentieren:

- Fehler und Ursache.
- Betroffene Fachbereiche.
- Beteiligte Agenten und Modelle.
- Fehlgeschlagene Lösungswege.
- Erfolgreiche Korrekturen.
- Geänderte Schnittstellen.
- Prüfentscheidungen.
- Regressionstests.
- Bestätigte Verbesserungen.

Wissensstatus unterscheiden:

- Beobachtet.
- Untersucht.
- Unabhängig geprüft.
- Bestätigt und übernommen.

Nur bestätigte Erkenntnisse dürfen als verbindliche allgemeine Regeln übernommen werden.

Bekannte Fehler und Lösungen müssen bei ähnlichen zukünftigen Aufträgen automatisch berücksichtigt werden.

## 9. Performance und Skalierung

- Fachagenten erhalten spezialisiertes Wissen statt des gesamten Projektwissens.
- Integrationsprüfer erhalten Architekturübersichten und relevante Änderungen.
- Vollständige Dateien nur bei tatsächlichem Prüfbedarf laden.
- Prüfungen bevorzugt bei abgeschlossenen Arbeitspaketen und relevanten Schnittstellenänderungen auslösen.
- Keine unnötigen Prüfungen jeder einzelnen Dateiänderung.
- Relay übernimmt Datenübertragung ohne zusätzliche Modellaufrufe.
- Lokale Modelle bevorzugen.
- Cloudmodelle gezielt für Recherche und besondere Fähigkeiten einsetzen.
- Modell- und Ressourcenverbrauch dokumentieren.

Neue Fachagenten müssen ohne Umbau der bestehenden Prüf- und Wissensarchitektur angeschlossen werden können.

## 10. Entscheidungs- und Berechtigungsgrenzen

Mögliche Prüfergebnisse:

- BESTANDEN.
- NACHBESSERUNG.
- ZURÜCK ZU EINER FRÜHEREN REDLINE-PHASE.
- ERNEUTE PRÜFUNG.
- ABLEHNUNG.
- MENSCHLICHE FREIGABE.

Der Integrationsprüfer darf keine Berechtigungen erweitern und keine menschlichen Freigaben ersetzen.

Ungeklärte kritische Konflikte blockieren die betroffene Änderung, nicht automatisch sämtliche unabhängigen Arbeiten.

## 11. Erste Umsetzung und Abnahme

Zunächst nur den minimalen vollständigen Prüf- und Wissenstransfer aufbauen.

Testablauf:

1. Zwei Fachagenten bearbeiten getrennte Aufgaben.
2. Beide liefern ihre Ergebnisse und Schnittstelleninformationen.
3. Relay übermittelt die Daten.
4. Integrationsprüfer erkennt einen absichtlich eingebauten Widerspruch.
5. Prüf-Auditor kontrolliert die Feststellung.
6. Relay übermittelt einen konkreten Korrekturauftrag.
7. Fachagent behebt den Fehler.
8. Integrationsprüfer kontrolliert die gemeinsame Lösung erneut.
9. Prüf-Auditor bestätigt die Qualität.
10. Fehler, Ursache und Lösung werden gespeichert.
11. Ein anderer Agent erhält das bestätigte Wissen und verwendet es bei einer neuen Aufgabe.

**Abnahmekriterium:** Der vollständige Kreislauf funktioniert auf dem laufenden NEXUS-System. Die Übermittlung, Korrektur, unabhängige Prüfung und spätere Wiederverwendung des Wissens sind nachgewiesen.

## 12. Integrationsregel

- Vorhandene NEXUS-Auftragsverwaltung, Warteschlange, Rollen, Richtlinie, Fehlerbuch und Lernbuch wiederverwenden.
- Keine parallele Agenten-, Wissens- oder Prüfverwaltung entwickeln.
- Bestehende Fachagenten nicht durch neue Doppelagenten ersetzen.
- Neue Rollen nur dort ergänzen, wo tatsächlich eine Funktion fehlt.
- Diesen Skill allen berechtigten Fachagenten, dem Manager, dem Integrationsprüfer und dem Prüf-Auditor bereitstellen.
- Änderungen und Versionen zentral dokumentieren.

Ziel ist eine skalierbare Zusammenarbeit, bei der jeder Agent sein Fachgebiet beherrscht und NEXUS gleichzeitig sicherstellt, dass alle Ergebnisse miteinander funktionieren.
