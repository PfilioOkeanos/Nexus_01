# NEXUS AP06 – Abschlussbericht

**Stand 06.12.2026 · Bauabnahme offen**

- Die sechs Baupläne sind die gemeinsame Planungsgrundlage. Produktivnachweise für Kernbetrieb, Verkauf, Social Media, Handelssimulation und Updates gehören in die spätere Abnahme.
- Für das Handelssystem ist ein Dokumentations-Snapshot belegt. Ein aktiver Sandbox-Connector ist offen.
- Ein Kontroll- und Wiederherstellungslauf samt aktiver Version, Freigaben und Ergebnisdateien steht aus.

## Zur späteren Abnahme

- [ ] Alle Abnahmetests aus dem [Bauplan](Bauplan.md) samt Referenzen auf AP01–AP05 erfassen.
- [ ] Kernfreigabe, optionale Fachfreigaben und aktive Versionen dokumentieren.
- [ ] Wiederherstellungsweg und Ergebnis der Produktionsfreigabe angeben.

## Planungsstand 06.12.2026 (Agenten- und Modellrouting)

Nur Planung, keine Implementierung und keine Abnahme. Planabnahme durch den Nutzer offen. Details: [Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md).

- Erweiterung AP06.04/AP06.05 und AP06-T12 geplant.

## AP06.04 und AP06.05 · Betriebsansicht und kontrollierte Updates (06.12.2026, Nachweisstufe: getestet)

- **Betriebsansicht** (`python NEXUS\betriebsansicht.py`): nur lesend aus `nexus.db` – Register, Aufträge, Warteschlange, Entscheidungen (Agent, Modell, Grund, Modellwechsel), Kontingent, Fehler nach Ursache, Leistungsbuch, Auslesekandidaten, offene Vorschläge, Benchmark-Verlauf, Skills, Freigaben, Wissensaktualität, Änderungsjournal. `ansicht()` wählt die Form selbst: Zeitachse → Linie, Kategorien → Balken, sonst Tabelle; immer mit Quelle, Einheit, offenen Punkten und Textfassung.
- **Änderungen** (`NEXUS/aenderungen.py`): Manifest (Herkunft, Version, Kompatibilität, Rechte, Lizenz, Kosten, Rückweg, Risiko, Tests) → TEST in einer Kopie mit eigener Test-DB → Freigabe mit Bestätigungszeitpunkt (Sicherheitskern/Rechte/Kosten/produktives Modell/Architektur nur gesondert, U03) → Einspielen mit Sicherung → Nachprüfung im Betrieb → bei Fehler automatischer Rückweg mit Ursache (U05). Journal mit Git-Commit. Agentenaustausch aus der Auslese (L4-Vorschlag) und später ein feinabgestimmtes Modell laufen über denselben Weg.

| Test | Ergebnis |
| --- | --- |
| `ap0604_0605_test.py`: fehlerhaftes Update in TEST erkannt (AP06-T05), ohne Test/Freigabe kein Einspielen, gesonderte Freigabe, Nachprüfung scheitert → Rückweg, neue Datei wird beim Rückweg entfernt; Formwahl, Maskierung, Ansicht mit Entscheidung/Auslesekandidat/offenem Vorschlag ohne Übernahme (AP06-T08/T10/T12) | 25/25 |
| Live-Betriebsansicht erzeugt und als Bild geprüft | ok |

Offen: Anzeige der Betriebsansicht in Open WebUI (z. B. als Werkzeugausgabe oder Link), Erkennen verfügbarer Fremd-Updates (Open WebUI, Ollama: Ollama nie automatisch aktualisieren, siehe Pflege-Regeln).
