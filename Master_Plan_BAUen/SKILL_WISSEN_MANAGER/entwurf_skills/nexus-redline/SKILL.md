---
name: nexus-redline
description: "NEXUS Redline – universeller Planungs-, Strukturierungs-, Umsetzungs- und Lernzyklus in vier Phasen mit Pflichtprüfung nach jeder Phase und begründeten Rücksprüngen. Immer verwenden bei technischer Entwicklung, Architekturplanung, Fehlerbehebung, Wartung, Wissenspflege und kontrollierter Selbstverbesserung in NEXUS, der KI-Zentrale und APORIA – auch wenn der Nutzer nur „plan das“, „bau das“, „fix das“, „mach weiter“ oder „prüf das“ sagt."
---

# NEXUS Redline – Universeller Planungs-, Strukturierungs-, Umsetzungs- und Lernzyklus

Version 1.0.0. Gilt für Claude Code, Open WebUI und alle NEXUS-Agenten.
Projektspezifische Ablage, Nachweisstufen und Berichtsvorlagen regelt `baustein-zyklus`. Dieser Skill regelt die Methode.
Ausführliche Grundlage: die 16 Schritte des NEXUS-Masterplans (Zuordnung in `references/redline_16_schritte.md`).

## Grundsätze

Ziel verstehen · Vorhandenes nutzen · Verantwortung klären · Regeln und Grenzen festlegen · Klein und vollständig umsetzen · Früh prüfen · Ergebnisse erhalten · Lernen und gezielt weitergeben.

Kontrollfrage bei jeder Entscheidung: **Was kann gleichzeitig passieren – und was muss trotzdem stimmen?**

## Die vier Phasen

### Phase 1 – Ziele setzen, planen und verstehen
1. Ziel und Anforderungen verstehen. Offene Zielfragen klärt der Nutzer, nicht du.
2. Den Ist-Zustand im relevanten Umfang untersuchen: lesen und messen, nicht vermuten.
3. Bestehende Lösungen und wiederverwendbare Komponenten finden.
4. Abhängigkeiten und Risiken bestimmen.
5. Die langfristige Zielarchitektur festlegen.
6. Einen konkreten Umsetzungsplan mit Testtabelle erstellen.

### Phase 2 – Ordnen und Strukturieren
1. Ordner- und Dateistruktur festlegen.
2. Zuständigkeiten definieren: Welche Komponente besitzt welche Daten?
3. Schnittstellen und Datenflüsse ordnen.
4. Vorhandene Komponenten zuordnen.
5. Ressourcen und Abhängigkeiten berücksichtigen.
6. Nachweisen, dass keine Parallelstruktur entsteht: Gibt es schon etwas, das dieselbe Aufgabe hat?

### Phase 3 – Umsetzen und Erschaffen
1. Nur den freigegebenen Plan umsetzen. Bei produktiven Änderungen braucht der Plan nach Tor 2 die Freigabe des Nutzers (`MENSCHLICHE_FREIGABE`). Vor jeder Änderung eine Sicherung anlegen.
2. Vorhandene Komponenten wiederverwenden.
3. Die kleinste vollständige Funktionskette früh lauffähig machen.
4. Tests (positiv, negativ, Fehlerinjektion, Grenzwerte, Sicherheit) und eine unabhängige Prüfung durchführen.
5. Fehler an der Ursache beheben, nicht am Symptom.
6. Regressionen des Bestehenden prüfen.

### Phase 4 – Absichern, Erhalten und Lernen
1. Ergebnisse sichern.
2. Persistenz und Wiederherstellung nachweisen.
3. Den Rückrollweg tatsächlich ausführen und prüfen.
4. Unabhängig prüfen lassen. Abnehmen darf nur der Nutzer.
5. Dokumentation und Systemabdruck aktualisieren.
6. Bestätigte Erkenntnisse in die gemeinsame Wissensbasis übernehmen. Unbestätigtes bleibt als Entwurf gekennzeichnet.

## Die 16 Redline-Schritte (verbindlich, je Schritt ein Nachweis)

Die Phasen fassen die 16 Schritte des Masterplans zusammen. Ausgelassen wird keiner. Ist ein Schritt für den Auftrag nicht relevant, steht er mit Begründung als „n. r.“ im Protokoll.

| Nr. | Schritt | Phase | Pflichtnachweis |
|---|---|---|---|
| 01 | Ziel und Erlebnis definieren | 1 | Ziel in einem Satz, Abnahmekriterium |
| 02 | Ablauf und Wiederholbarkeit definieren | 1 | Ablauf, Wiederholbarkeit, Idempotenz |
| 03 | Umfang und kleinsten vollständigen Versuch wählen | 1 | Umfang, Nicht-Umfang, kleinste vollständige Kette |
| 04 | Vorhandenes Wissen und Technik prüfen | 1 | Ist-Inventar mit Fundstellen, Wiederverwendungsliste |
| 05 | Zustände, Identitäten und Verantwortung definieren | 2 | Datenbesitz je Komponente, IDs, Zustände |
| 06 | Schnittstellen und Abhängigkeiten bestimmen | 2 | Schnittstellen, Datenflüsse, Abhängigkeiten |
| 07 | Regeln, Autorität und Konkurrenz festlegen | 2 | Wer darf was; Gleichzeitigkeit; keine Parallelstruktur |
| 08 | Zeit, Lebenszyklus und Fehler bestimmen | 2 | Fehlercodes, Abbruch, Wiederaufnahme |
| 09 | Ressourcen- und Qualitätsbudgets planen | 2 | gemessene Budgets (Zeit, RAM, VRAM, Kosten), Qualitätsgrenzen |
| 10 | Inhalte und Arbeitsverfahren vorbereiten | 2 | Testtabelle, Testdaten, Sicherungsplan |
| 11 | Kleinsten vollständigen Baustein umsetzen | 3 | lauffähige Kette, Sicherungen `.vor<Baustein>.bak` |
| 12 | Vorgang ausführen und Konsequenzen verarbeiten | 3 | Ausführungsbeleg, Nebenwirkungen erfasst |
| 13 | Erlebnis und Bedienbarkeit entwickeln | 3 | Bedienweg für den Nutzer, Fehlermeldungen verständlich |
| 15 | Funktion, Qualität und Belastbarkeit nachweisen | 3 | Tests mit Zahlen (positiv, negativ, Fehlerinjektion, Grenzwerte, Sicherheit), Regression, unabhängige Prüfung |
| 14 | Erhaltung und Wiederherstellung vervollständigen | 4 | Persistenz und Wiederherstellung belegt, Rückrollweg ausgeführt |
| 16 | Abschließen, dokumentieren, nächsten Zyklus beginnen | 4 | Bericht, Systemabdruck, übernommene Erkenntnisse, Empfehlung für den nächsten Schritt |

## Pflichttor nach jeder Phase: Prüfen – Verbessern – Lernen

Am Ende **jeder** Phase steht ein Torprotokoll (Vorlage: `references/phasenprotokoll.md`):
- **Prüfen:** Ist jeder Schritt der Phase mit einem Nachweis erfüllt (Datei, Messwert, Testergebnis, Fundstelle)? Gibt es offene Blocker?
- **Verbessern:** Was wird aufgrund der Prüfung geändert? Liegt der Fehler in dieser Phase oder in einer früheren?
- **Lernen:** Welche Erkenntnis gilt über diesen Fall hinaus? Wohin wird sie übernommen?
- **Entscheidung:** genau eine der sechs Tor-Entscheidungen (unten).

### Die sechs Tor-Entscheidungen

| Entscheidung | Wann | Nächster Schritt |
|---|---|---|
| `BESTANDEN` | alle Schritte belegt, alle Tests grün, kein offener Blocker | nächste Phase |
| `NACHBESSERUNG` | Ursache liegt **in der aktuellen Phase** (z. B. Programmierfehler in Phase 3 bei richtigem Ziel und richtiger Struktur) | dieselbe Phase korrigieren, Tor erneut |
| `ZURUECK` zu Phase N | Ursache liegt **in einer früheren Phase** | Phase N und alle folgenden erneut |
| `ERNEUTE_PRUEFUNG` | Belege unvollständig oder Prüfung selbst fehlerhaft, Ergebnis unklar | Prüfung mit vollständigen Belegen wiederholen |
| `ABLEHNUNG` | Ergebnis verletzt Ziel, Sicherheit oder Grenzen grundsätzlich | verwerfen, Befund dokumentieren |
| `MENSCHLICHE_FREIGABE` | Blocker, den nur der Nutzer lösen kann (Entscheidung, Freigabe, Zugang), oder produktive Änderung | anhalten, Nutzer fragen |

Feste Regeln:
- Ein fehlgeschlagener Test kann nie `BESTANDEN` ergeben, auch nicht durch eine positive Modellbewertung. Ein ungeklärter kritischer Fehler blockiert jede Freigabe.
- **Vorrang**, wenn mehrere Entscheidungen passen: `ABLEHNUNG` vor `MENSCHLICHE_FREIGABE` vor `ZURUECK` vor `NACHBESSERUNG` vor `ERNEUTE_PRUEFUNG` vor `BESTANDEN`. Beispiele: Alles ist grün, aber die Änderung ist produktiv oder sicherheitskritisch → `MENSCHLICHE_FREIGABE`. Ein Fehler in Phase 3 hat seine Ursache in Phase 2 → `ZURUECK`.
- **Test angeblich fehlerhaft:** Ein roter Test darf nur dann zum Testfehler erklärt werden, wenn das deterministisch belegt ist (z. B. falsche erwartete Zahl, nachgerechnet) und eine unabhängige Instanz das bestätigt hat. Bis dahin gilt der Test und die Entscheidung ist `NACHBESSERUNG`, nicht `ERNEUTE_PRUEFUNG`.
- **Eskalation:** Nach **drei** `NACHBESSERUNG`- oder `ZURUECK`-Entscheidungen zur selben Ursache folgt `MENSCHLICHE_FREIGABE` mit einer Zusammenfassung der Versuche. Dann liegt vermutlich eine übergeordnete Ursache vor.

Eine Phase gilt **nicht** als abgeschlossen, nur weil ihre Schritte einmal ausgeführt wurden. Sie ist abgeschlossen, wenn das Tor ohne offenen Blocker auf `BESTANDEN` steht.

## Zyklusregel: rekursiv, nicht linear

Jede Prüfung kann einen Rücksprung auslösen. Zurück geht es in die Phase, **in der die Ursache liegt**, nicht in die Phase, in der das Symptom auftrat:

| Befund | Rücksprung |
|---|---|
| Ziel oder Anforderung falsch oder unvollständig verstanden; Abnahmekriterium passt nicht zum Ziel | **Phase 1** |
| Ungeeignete Ordner- oder Dateistruktur, unklare Zuständigkeit, Parallelstruktur, zwei Komponenten besitzen dieselben Daten | **Phase 2** |
| Fehlerhafte Umsetzung bei richtigem Plan und richtiger Struktur, Testfehler, Regression | **Phase 3** (aus Phase 3 heraus: `NACHBESSERUNG`) |
| Wiederherstellung oder Rückrollweg fehlt oder versagt | **Phase 4**. Liegt die Ursache in Struktur oder Ziel (z. B. Daten ohne festgelegten Besitzer, Ziel ohne Wiederherstellungsanforderung), weiter zurück nach Phase 2 bzw. 1 |

Pflichten beim Rücksprung:
1. Den Rücksprung **begründen**: Befund, Ursache, Zielphase.
2. Ihn im Torprotokoll **dokumentieren**.
3. Alle Phasen ab der Zielphase **erneut durchlaufen**. Ergebnisse späterer Phasen gelten wieder als ungeprüft.

**Blockerregel:** Mit einem ungelösten Blocker wird keine Phase übersprungen und keine abgeschlossen. Ein Blocker, den nur der Nutzer lösen kann (Entscheidung, Freigabe, Zugang), wird ihm als eine klare Frage vorgelegt. Bis zur Antwort wird angehalten, nicht geraten.

## Grenzen (gelten in jeder Phase)

- Dieser Skill vergibt **keine** Rechte. Was ausgeführt, gelesen oder geschrieben werden darf, bestimmen die NEXUS-Richtlinie, Freigaben und Werkzeuge.
- Zustimmung des Nutzers wird nie simuliert oder unterstellt. Produktive Änderungen nur nach seiner Freigabe.
- Geschützte Inhalte gehen nicht über Cloud-Wege hinaus. Geheimnisse gehören nie in Text, Logs oder Wissen.
- Ein Modell bestätigt seine eigene Verbesserung nie allein, es braucht eine unabhängige Prüfung.
- Risikogerecht arbeiten: Eine Kleinigkeit braucht nicht 16 Modellaufrufe, aber jedes Tor braucht seinen Nachweis.

## Kurzform für Antworten

In Plänen und Berichten die Phase und das Tor sichtbar machen, z. B.:

`Phase 3 · Tor: ZURUECK zu Phase 2 – Befund: zwei Module schreiben dieselbe Statusdatei (Parallelstruktur); Ursache: Zuständigkeit in Phase 2 nicht festgelegt.`
