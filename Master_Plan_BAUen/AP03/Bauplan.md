# NEXUS AP03 – Agenten, Wissen, Sprache und Qualitätsprüfung

**Stand 06.12.2026 · Planung**

**Voraussetzung:** AP02 für ausführende Agenten. Wissensquellen lassen sich vorher lesend inventarisieren.

**Ergebnis:** NEXUS delegiert an mindestens zwei vorhandene Coding-Agenten und zeigt nachvollziehbar, welche Quelle, welche Tests und welche geprüften Ergebnisse verwendet wurden.

## Aufgaben

1. **AP03.01 · Agenten anbinden und zuweisen.** Für Codex und Claude Code zuerst die vorhandene Agentenanbindung der installierten Open-WebUI- und Open-Terminal-Version im B11-Container prüfen. Laut Open-WebUI-Dokumentation (Abruf 06.12.2026) bindet Open Terminal 13 Agenten ein. Claude Code und Codex erscheinen mit den Präfixen `claude-code/` und `codex/` in der Modellauswahl, das Abbild `:agents` enthält beide. Umsetzung im vorhandenen Container: Abbild `:agents` per Digest pinnen, die bestehenden Grenzen (Capabilities, Speicher, Freigaben unter `/projekte/<name>`) beibehalten und die Netzfreigabe nur um belegte Anmelde- und API-Domains erweitern. Der Nutzer meldet sich selbst im Container an, die Anmeldedaten bleiben im Container-Volume. Je Agent einen kleinen Auftrag im freigegebenen Arbeitsordner nachweisen. Beide Agenten sind auch Lehrer und Prüfer für AP03.06. Sie verbrauchen das Kontingent der Abos des Nutzers. Nur fehlende Fähigkeiten mit einem eigenen Adapter ergänzen. Die Ergebnisse über den AP02-Auftragsvertrag zurückmelden. Vorhandenes Agententeam, Themen-Router, Wächter und Reflexion weiterverwenden. OpenCode und Antigravity folgen bei konkretem Bedarf. Die Aktualisierung V1.2 dokumentiert Antigravity 1.5.25 mit lesendem Test. VS Code und Visual Studio Community stehen als Editoren bereit.
2. **AP03.02 · Code per Prompt schreiben, integrieren und prüfen.** Aus einem Auftrag in Open WebUI die betroffenen Module, Revision, erlaubten Änderungen und Tests ableiten. Der Agent ergänzt Code in der isolierten Arbeitskopie, bindet ihn an der vorgesehenen Schnittstelle ein und meldet Diff, Build oder Tests und offene Fehler über den AP02-Auftrag. Ein unabhängiger Prüfer entscheidet über einen Korrekturversuch oder die Übergabe. AP02 verwaltet das Limit, anfänglich höchstens drei automatische Versuche. Übernahme in die Hauptlinie folgt den Projektfreigaben.
3. **AP03.03 · Skills einmal pflegen.** Bestehende `baustein-zyklus`, `ki-zentrale-pflege` und `context7-mcp` übernehmen. Für APORIA `aporia-sitzungsstart`, für Weboberflächen bei Bedarf `baustein-zuerst` nutzen. Die Start- und Modellwahl-, Werkzeug- und Auftragsskills verweisen auf die Implementierungen aus AP01/AP02. Codex und Claude Code verwenden denselben Inhalt über `.agents/skills` und `.claude/skills`. Die Open-WebUI-Wissensfassung beschreibt den Ablauf für ihre Umgebung ohne direkten Shell-Zugriff. Skills werden nach Bedarf geladen, nicht alle bei jedem Auftrag (AP03.03b).
4. **AP03.04 · Wissensabgleich an den Originalquellen reparieren.** Pilot `KI_Tools_Automation`: drei Quellen den Einträgen, Importskripten und Modellbindungen zuordnen. Danach die elf Sammlungen abgleichen: `KI_Tools_Automation`, `KI_Zentrale_Systemstand`, `KI-Zentrale`, `KI_Agenten_Rollen`, `KI_Orchestrierung`, `KI_Debug_Wissen`, `KI_Blender_Wissen`, `KI_Unreal_Wissen`, `APORIA Projekt`, `Aporia` und `Handelssystem Projekt`. Bei der leeren Sammlung und dem doppelten Debug-Eintrag zuerst Bindungen und Herkunft klären. Die vorhandene Abgleichschleife behalten und ihren Start sowie den 30-Minuten-Abgleich prüfen. AP01 startet ihren Prozess. **Gemeinsamer Projektstand** (Nutzerentscheidung 06.12.2026): Jedes Modell und jeder Agent, mit dem der Nutzer arbeitet, kennt denselben Stand. Gemeint sind lokale Modelle, Cloud-Modelle, Claude Code und Codex im Chat sowie die Agenten in den Code-Editoren (VS Code mit Claude Code, Codex und Antigravity, Visual Studio). Quelle ist jeweils dieselbe Originaldatei (Bauplan, Abschlussbericht, Stand). Open WebUI liest sie über den Wissensabgleich, die Editor-Agenten direkt im Projektordner bzw. Repository und über die gemeinsamen Skills aus AP03.03. Es entsteht keine zweite Kopie. Persönliche Daten werden nach AP02.01 herausgehalten.
5. **AP03.05 · Natürlichen Sprachdialog abnehmen.** Deutsch und Englisch mit mehrstufigem Testdialog abdecken. Rückfragen, Korrekturen und Bezug auf vorherige Sätze prüfen. Eine laufende Ausgabe unterbrechen und das Gespräch an der passenden Stelle fortsetzen. Gespräch, Diktat, Vorlesen, Arbeitsmodus und stummen Nachtmodus getrennt prüfen. STT/TTS und Fachwörter anhand kurzer Beispiele testen. Schreibende Aktionen verwenden die Freigabe aus AP02.
6. **AP03.06 · Qualitätsstufen und Lernen aus Korrekturen dokumentieren.** Q0–Q5 vom ungeprüften Ergebnis bis zur freigegebenen Nutzung ausweisen. Quellen, Testfälle und bestätigte Nutzerkorrekturen versionieren und auf das freigegebene Projekt begrenzen. Einen späteren Auftrag abgleichen, damit bestätigte Korrekturen tatsächlich wiederverwendet werden. AP03 bewertet fachliche Prüfwerte für Agentenaufträge. AP06 trifft die System- und Releasefreigabe anhand der vorhandenen Belege. Ergänzung nach Nutzerentscheidung vom 06.12.2026, **alle Agenten lernen und werden ausgelesen**:
   - **Bewerten.** Claude Code oder Codex bewerten Antworten und Ergebnisse der lokalen Agenten mit Note, Fehlerart und besserer Lösung. Der vorhandene Reflexions-Job (Baustein 7) wird dafür erweitert und nicht neu gebaut. Das Material wird vorher auf Schlüssel und Geheimnisse geprüft.
   - **Lernen.** Bestätigte Bewertungen werden zu Beispielen, Wissenseinträgen und Vorschlägen für Systemtexte. Übernommen wird erst nach Bestätigung. Geprüfte Frage-Antwort-Paare sammeln sich als Datengrundlage für ein späteres Feintuning (LoRA) auf der RTX 4090. Machbarkeit, Werkzeug und Speicherbedarf sind noch nicht geprüft. Ein trainiertes Modell gilt als Update nach AP06.05.
   - **Auslesen.** Ein Leistungsbuch führt je Agent und Modell die Fehlerquote, die Lernrate (wiederholt dieselben Fehler trotz Korrektur?) und die Kosten. Ein Agent, der über eine festgelegte Mindestzahl an Aufträgen viele Fehler macht und wenig dazulernt, wird markiert. Ein Herausforderer (anderes Modell, anderer Systemtext oder ein anderer Agent) läuft gegen denselben Prüfsatz. Ist er nachweislich besser, schlägt NEXUS den Austausch vor. Nach Bestätigung durch den Nutzer stellt AP01.03 den Katalog um. Der alte Stand bleibt wiederherstellbar.
7. **AP03.07 · Website bauen und Entwicklungsstand auf GitHub pflegen.** Aus einem Open-WebUI-Prompt im freigegebenen Repository eine kleine Website oder eine neue Funktion planen, implementieren und testen. Lokale Vorschau, Build/Test, Änderungen und offenen Stand dokumentieren. Nach Freigabe den vorgesehenen Branch oder eine Pull Request aktualisieren. Commit, Aufgabenstatus, Testbeleg und nächsten Schritt im Repository nachvollziehbar verknüpfen.
8. **AP03.08 · Sicherheitslücken in eigenem Code finden und Korrekturen vorbereiten.** Eigene freigegebene Repositories anhand von Codeprüfung, Abhängigkeitsmeldungen und Konfigurationsprüfung untersuchen. Für einen bestätigten Befund einen begrenzten Fix in einer Arbeitskopie erstellen und Regressionstests ausführen. Befund, Änderung, Test und verbleibende Risiken als Prüfbericht zurückgeben. AP06 entscheidet über die Übernahme in den Betrieb. Der Ablauf beschränkt sich auf defensive Prüfungen und Korrekturen in freigegebenen Projekten.
9. **AP03.09 · Auftragsverständnis aus dem Kontext und passende Antworten.** Nutzerentscheidung vom 06.12.2026: Stichwörter reichen nicht. Befund: Die Vorauswahl der Pipe (`regel_wahl`) und der Themen-Router arbeiten mit Stichwortregeln, der Klassifikator sieht nur die letzte Nachricht. Eine gemeinsame Stufe „Auftragsverständnis“ liest den Gesprächsverlauf, den aktuellen Projektstand (AP03.04) und frühere bestätigte Korrekturen (AP03.06). Daraus leitet sie ab, was der Nutzer will: Projekt, Ziel, die daraus folgenden Teilaufgaben, Schwierigkeit und benötigte Werkzeuge. Stichwörter bleiben nur Hilfe und Rückfall. Das Ergebnis nutzen AP01.03 (Modellwahl), der Themen-Router (Wissen), AP02.06 (Aufträge) und die Agenten. Der Antwortstil richtet sich nach dem Bedarf des Nutzers: Deutsch, kurz, Ergebnis zuerst, keine Wiederholung der Frage, Schritt-für-Schritt nur auf Wunsch oder bei Bedienanleitungen, am Ende höchstens eine Rückfrage. Er wird in den gemeinsamen Systemtexten bzw. Skills (AP03.03) einmal festgelegt. Unklare Absicht führt zu einer gezielten Rückfrage statt zu einer langen Vermutung.

## Unterarbeitspakete (Implementierungsplanung 06.12.2026)

Planstand, nicht gebaut.

#### AP03.01b · Agentenregister

| Feld | Inhalt |
| --- | --- |
| Ziel | Fachliche Rollen getrennt von Modellen, mit klaren Grenzen und Prüfkriterien. |
| Abgrenzung | Modelle stehen im Register AP01.03b. Rollen ohne KI-Bedarf werden deterministische Dienste. |
| Ist-Stand | Rollen als Open-WebUI-Modelle mit Systemtext: aporia-manager, -planer, -coder, -rechercheur, -pruefer, -auswerter, projekt-assistent, allgemein, grafik-assistent, automationen-assistent, agent-waechter, agent-reflexion, cloud-denker. Der Manager wurde in B3 durch den festen, codegesteuerten Ablauf ersetzt. |
| Wiederverwendung | Systemtexte in `KI_Daten\Assistenten\*.md`, `assistenten_einrichten.py`, Team-Pipe. |
| Abhängigkeiten | AP01.03b. |
| Dateien | `KI_Daten\NEXUS\vertraege\rolle.schema.json`, Tabelle `rollen`, Systemtexte bleiben in `Assistenten`. |
| Schnittstellen und Daten | Je Rolle: id, fachgebiet, verantwortung, aufgaben, grenzen, modellfaehigkeiten (Anforderungen, kein festes Modell), werkzeuge, rechte (max R-Stufe), skills, wissensquellen, ein/ausgabeformat, akzeptanzkriterien, eskalation, leistungsprofil_ref. Zusammenlegung der 20 vorgeschlagenen Rollen: siehe Planprüfung, Abschnitt 6. |
| Schritte | 1. Schema. 2. Bestehende Rollen eintragen. 3. Neue Rollen nur bei konkretem Auftrag. 4. Team-Pipe liest Rollen aus dem Register. |
| Fehlerfälle | A01 Rolle unbekannt → Gesprächsrolle `projekt-assistent` mit Hinweis. A02 kein Modell erfüllt die Fähigkeiten → M10. A03 Aktion über dem Rollenrecht (Gateway). A04 Registereintrag ungültig oder Register defekt. **Planänderung 06.12.2026:** Die Codes hießen G01/G02, die sind aber schon die Richtlinien-Codes aus AP02.03. Deshalb Präfix A. |
| Sicherheit | Rechte einer Rolle setzt das Gateway durch, nicht der Systemtext. |
| Tests | Jede bestehende Rolle ist abbildbar. Rolle mit R1 kann keine R2-Aktion auslösen. |
| Abnahme | Register vollständig, Team-Pipe unverändert grün (B3/B7-Regression). |
| Definition of Done | Router wählt Rolle und Modell getrennt. |
| Rollback | Feste Zuordnung in `assistenten_einrichten.py`. |
| Übergabe | An AP01.03c, AP02.05a, AP04/AP05 für Fachrollen. |
#### AP03.03b · Skill-Register und Auswahl nach Bedarf

| Feld | Inhalt |
| --- | --- |
| Ziel | Nur benötigte Skills laden. Eine Quelle für Claude Code, Codex und Open WebUI. |
| Abgrenzung | Inhalt der Skills bleibt in `~/.claude/skills` (Quelle der Wahrheit laut B8). |
| Ist-Stand | B8 spiegelt 4 eigene Skills nach Open WebUI (Zuordnung je Modell). qwen3:14b befolgt lange Skills nur teilweise (S-T3). |
| Wiederverwendung | `skills_abgleich.py`, Fehlercodes S01–S05. |
| Abhängigkeiten | AP03.09a (Profil sagt, welche Skills nötig sind). |
| Dateien | Tabelle `skills` in `nexus.db`, Kopfdaten in den SKILL.md-Dateien. |
| Schnittstellen und Daten | skill_id, version, bereich, voraussetzungen, eingaben, ausgaben, werkzeuge, abhaengigkeiten, grenzen, qualitaetsnachweise, bekannte_fehler. Kompaktfassung je Skill für kleine Modelle. |
| Schritte | 1. Register aus SKILL.md-Kopfdaten. 2. Auswahl anhand Profil. 3. Kompaktfassungen. 4. Gleiche Quelle für Codex über `.agents/skills`. |
| Fehlerfälle | S06 Skill nicht im Register, S07 widersprüchliche Versionen → ältere deaktiviert, Meldung. |
| Sicherheit | S02 Schlüsselprüfung bleibt. |
| Tests | Auftrag ohne Skill-Bedarf lädt keinen Skill. Versionkonflikt wird erkannt. |
| Abnahme | Kontextgröße sinkt messbar gegenüber „alle Skills“ (Vorher-Nachher mit `prompt_eval_count`). |
| Definition of Done | Router übergibt nur ausgewählte Skills. |
| Rollback | Feste Zuordnung je Modell (B8). |
| Übergabe | An AP02.05a (Feld skills). |
#### AP03.04b · Wissensarten und gezielter Abruf

| Feld | Inhalt |
| --- | --- |
| Ziel | Passendes, aktuelles und widerspruchsfreies Wissen je Auftrag statt großer Kontextmengen. |
| Abgrenzung | Keine neue Wissensdatenbank. Ausgangspunkt sind die elf Sammlungen und der Wissensabgleich. |
| Ist-Stand | Themen-Router hängt Sammlungen per Stichwort an. Cloud-Modelle bekommen nie eine Sammlung. Handgeschriebene Überblicke veralten (Fallstrick aus der Pflege). |
| Wiederverwendung | `themen_router_filter.py`, `openwebui_wissen_einspielen.py`, Wissensschleife, Quelle-Metadaten (`RAG_SOURCE_METADATA_KEYS`). |
| Abhängigkeiten | AP03.09a, AP02.01b (Cloud darf Projektwissen nach Datenregel). |
| Dateien | Router-Filter, Einspielskript, Metadaten je Dokument. |
| Schnittstellen und Daten | Wissensarten: System, Fach, Projekt, Programmzustand, Präferenz, Erfahrung, Fehler, Architekturentscheidung. Metadaten: projekt, art, quelle, version, stand, gueltig. Abruf: Projekt- und Metadatenfilter, semantische Suche plus Stichwortsuche (ob Open WebUI 0.13.5 Hybridsuche bietet, wird geprüft), Priorität Originalquelle vor Zusammenfassung, Aktualitätsprüfung, Widerspruchsmeldung. |
| Schritte | 1. Metadaten beim Einspielen. 2. Router nimmt Projekt aus dem Profil. 3. Aktualitätsprüfung und Entfernen veralteter Einträge. 4. Abgerufene Inhalte als Daten markieren (Prompt-Injection-Schutz). |
| Fehlerfälle | WI01 Quelle veraltet, WI02 Quellen widersprechen sich → beide nennen, WI03 Anweisungsmuster in abgerufenem Inhalt → als Daten behandelt und gemeldet. |
| Sicherheit | Abgerufener Text erteilt nie Anweisungen. Persönliche Daten nach AP02.01b. |
| Tests | AP03-T03, AP03-T11. |
| Abnahme | Geänderte Planzeile ist für lokales Modell, Cloud-Modell und Editor-Agent gleich abrufbar. Widerspruch wird gemeldet. |
| Definition of Done | Sammlungen mit Metadaten, Router auf Profil umgestellt. |
| Rollback | Stichwort-Router als Rückfall (bleibt ohnehin bei fehlendem Profil). |
| Übergabe | An AP03.09a, AP03.06. |
#### AP03.06a · Ursachenbezogene Fehlerbewertung

| Feld | Inhalt |
| --- | --- |
| Ziel | Ein Modell wird nur schlechter bewertet, wenn der Fehler seiner Leistung zuzuordnen ist. |
| Abgrenzung | Bewertung und Zuordnung. Verbesserungen in AP03.06b/c. |
| Ist-Stand | Reflexions-Job zählt Prüfer-Mängel je Teamlauf (B7), ohne Ursachenzuordnung. |
| Wiederverwendung | Kennzahlen im Code aus `reflexion_pipe.py`, Prüfberichte im Auftragsbuch, Fehlerklassen aus AP01.04b. |
| Abhängigkeiten | AP02.05a, AP01.03e. |
| Dateien | Tabelle `fehler` in `nexus.db`, Erweiterung `reflexion_pipe.py`. |
| Schnittstellen und Daten | Ursachen: falsches Modell, falsche Rolle, fehlendes Fachwissen, veraltetes Wissen, fehlerhafter Kontext, falsche Klassifizierung, unvollständiger Skill, ungeeignetes Werkzeug, Programmfehler, Ressourcenmangel, Providerfehler, falscher Systemtext, unzureichende Modellfähigkeit. Je Fehler: auftrag_id, ursache, beleg, zugeordnet_an (modell/rolle/skill/wissen/werkzeug), sicherheit der Zuordnung. |
| Schritte | 1. Deterministische Ursachen zuerst (Provider, Ressourcen, Werkzeugfehler aus Protokollen). 2. Rest durch Prüfer bzw. Lehrer mit Beleg. 3. Nur Modellursachen in das Modell-Leistungsbuch. |
| Fehlerfälle | E01 Ursache unklar → nicht gegen das Modell gewertet. |
| Sicherheit | Keine Geheimnisse im Fehlerbeleg. |
| Tests | Gefälschter Providerfehler verschlechtert die Modellbewertung nicht. |
| Abnahme | AP03-T08 (Teil Ursachen). |
| Definition of Done | Fehlerbuch gefüllt aus Teamläufen und Router. |
| Rollback | Reflexions-Job v1. |
| Übergabe | An AP03.06c. |
#### AP03.06b · Lehrer-Schüler-Prüfung und Lernstufen

| Feld | Inhalt |
| --- | --- |
| Ziel | Starke Modelle bewerten und verbessern Ergebnisse lokaler Agenten. Gelerntes wird kontrolliert übernommen. |
| Abgrenzung | Kein zweites Reflexionssystem: Erweiterung des Reflexions-Jobs (B7). Feintuning erst als Stufe L5 nach Nachweis, dass L0–L4 nicht reichen. |
| Ist-Stand | Reflexions-Job mit lokalem Analysten und Prüfer, Vorschläge nur mit Freigabe (B7). |
| Wiederverwendung | `reflexion_pipe.py`, Berichtsformat, Freigaberegel. |
| Abhängigkeiten | AP03.01 (Claude Code/Codex), AP03.06a, AP01.04a (Kontingent). |
| Dateien | `reflexion_pipe.py`, Tabelle `lernen` in `nexus.db`, Berichte in `Agenten\Reflexion\Berichte`. |
| Schnittstellen und Daten | Lehrerauftrag: Aufgabe und Anforderungen prüfen, Ergebnis untersuchen, Tests auswerten, Ursache bestimmen, Verbesserung, korrigierte Lösung, Regressionstest. Lernstufen L0 Korrektur im Auftrag, L1 bestätigter Fehler mit Lösung, L2 Beispiele und Arbeitsanweisungen, L3 Skill-Verbesserung, L4 Systemtext und Modellprofil, L5 Feintuning/LoRA evaluieren. Jede dauerhafte Änderung: Herkunft, Vorher-Nachher, Test, Version, Rückweg, Freigabe. |
| Schritte | 1. Lehrerrolle im Agentenregister. 2. Bündelung ähnlicher Fehler, Limit je Tag. 3. Vorrang deterministischer Tests vor Lehrerurteil. 4. Übernahme nur nach Nutzerfreigabe. |
| Fehlerfälle | E02 Lehreraufruf gescheitert oder Kontingent leer, E03 Geheimnis im Material → übersprungen, E04 Vorschlag ohne Test → abgelehnt. |
| Sicherheit | Modelle bewerten sich nie ausschließlich selbst. Lehrerurteile gelten nicht automatisch als richtig. Für L5 vorher Lizenz, Datenrechte, Datenqualität und Hardware prüfen. |
| Tests | AP03-T08. |
| Abnahme | Bestätigte Korrektur wirkt im Folgeauftrag. Vorschlag ohne Freigabe wird nicht übernommen. |
| Definition of Done | L0–L2 in Betrieb, L3/L4 mit Freigabeweg. |
| Rollback | Versionierte Systemtexte und Skills, Rückspielen der Vorversion. |
| Übergabe | Geprüfte Paare für L5 an AP06.05. |
#### AP03.06c · Leistungsbuch und Agentenauslese

| Feld | Inhalt |
| --- | --- |
| Ziel | Schwache Kombinationen erkennen, zuerst verbessern, dann nur nach belegtem Vergleich ersetzen. |
| Abgrenzung | Austausch technisch über AP01.03b (Status) und AP06.05 (Update-Ablauf). |
| Ist-Stand | Keine Leistungsdaten je Modell und Rolle. |
| Wiederverwendung | Entscheidungsprotokoll AP01.03e, Fehlerbuch AP03.06a, Benchmark AP03.10. |
| Abhängigkeiten | AP03.06a, AP03.10. |
| Dateien | Tabelle `leistung` in `nexus.db`. |
| Schnittstellen und Daten | Schlüssel: Modell × Rolle × Skill-Version × Werkzeugumgebung × Aufgabenklasse × D. Werte: n, Erfolg, Fehler, wiederholte Fehler, Korrekturerfolg, Token, Kontingent, Laufzeit, Ressourcen, Q-Stufe. Unsicherheit über das untere Wilson-Intervall (95 %). |
| Schritte | 1. Befüllen aus Aufträgen und Benchmark. 2. Markieren: n ≥ Mindestzahl und untere Grenze unter Q_min oder wiederholte Fehler trotz L1/L2. 3. Diagnose und Verbesserung. 4. Herausforderer auf identischem Prüfsatz, gepaarter Vergleich. 5. Austausch nach Freigabe. |
| Fehlerfälle | E05 Stichprobe zu klein → keine Auslese. |
| Sicherheit | Alte Version bleibt wiederherstellbar. Kein Austausch ohne Nutzerfreigabe. |
| Tests | AP03-T08 (künstlich schwacher Testagent). |
| Abnahme | Austausch erst nach Mindeststichprobe, belegtem Gewinn und Freigabe. |
| Definition of Done | Leistungsbuch speist Router v2. |
| Rollback | Status des alten Modells zurück auf `produktiv`. |
| Übergabe | An AP01.03c, AP06.04, AP06.05. |
#### AP03.09a · Auftragsprofil aus dem Kontext

| Feld | Inhalt |
| --- | --- |
| Ziel | Eine Entscheidungsinstanz, die aus Verlauf und Projektstand erkennt, was der Nutzer will. |
| Abgrenzung | Ersetzt die Stichwortentscheidung von Pipe und Themen-Router. Beide werden Nutzer des Profils, die Stichwörter bleiben nur Rückfall. |
| Ist-Stand | Klassifikator sieht nur die letzte Nachricht. Router und `regel_wahl` sind Stichwortregeln. |
| Wiederverwendung | Klassifikatoraufruf der Pipe (qwen3:14b, `keep_alive` 30m), Router-Themen, Profil v0 aus AP01.03a. |
| Abhängigkeiten | AP01.03a. Später AP03.09b (Gedächtnis), AP03.04b. |
| Dateien | neuer Filter `KI_Daten\Agenten\auftragsprofil_filter.py` vor dem Themen-Router (Reihenfolge per Priorität, im Prototyp prüfen), Schema `auftragsprofil.schema.json`. |
| Schnittstellen und Daten | Profil: absicht, bezug (worauf sich „das“, „weiter“ bezieht), projekt, bauplan, art, fachgebiet, d, genauigkeit, ausgabeformat, werkzeuge, modalitaet, kontextbedarf, datenklasse, ressourcen, abhaengigkeiten, fehlerauswirkung, pruefbedarf, offene_fragen. Quellen: Gesprächszusammenfassung, aktives Projekt und Bauplan, letzter Abschlussbericht, offene Schritte, Entscheidungen, bestätigte Korrekturen, Programmzustände. Keine vollständigen Altgespräche. |
| Schritte | 1. Strukturierte Gesprächszusammenfassung je Chat. 2. Profilerstellung mit festem JSON-Format. 3. Übergabe in den Metadaten an Router und Pipe. 4. Rückfrage bei Widerspruch. |
| Fehlerfälle | C01 Kontext widersprüchlich → eine gezielte Rückfrage, C02 Bezug nicht auflösbar → Rückfrage, C03 Profil ungültig → Profil v0 bzw. Stichwörter. |
| Sicherheit | Profil enthält keine persönlichen Daten im Klartext, nur Datenklasse. |
| Tests | AP03-T09 (20 Verläufe, 85 %). |
| Abnahme | AP03-T09 bestanden, Router und Pipe nutzen dasselbe Profil. |
| Definition of Done | Keine konkurrierende Entscheidung mehr zwischen Router und Pipe. |
| Rollback | Filter abschalten, Stichwortrouter und Profil v0. |
| Übergabe | An AP01.03, AP02.05a, AP03.03b, AP03.04b. |
#### AP03.09b · Gedächtnisarchitektur

| Feld | Inhalt |
| --- | --- |
| Ziel | Ein gemeinsames Gedächtnis mit Herkunft und Bestätigungsstatus statt verstreuter Notizen. |
| Abgrenzung | Wissenssammlungen bleiben für Dokumente (AP03.04b). Das Gedächtnis hält Entscheidungen, Präferenzen und Erfahrungen. |
| Ist-Stand | Open-WebUI-Erinnerungen, Auftragsbuch, Claude-Gedächtnisdateien, Reflexionsberichte, getrennt voneinander. |
| Wiederverwendung | Auftragsbuch, Reflexion `stand.json`, Open-WebUI-Erinnerungen (prüfen, ob per API lesbar). |
| Abhängigkeiten | AP02.05a, AP03.06a. |
| Dateien | Tabelle `gedaechtnis` in `nexus.db`. |
| Schnittstellen und Daten | Arten: Kurzzeit, Gespräch, Projekt, Auftrag, Erfahrung, Fehler, bestätigte Präferenz, Arbeitsablauf. Je Eintrag: herkunft, projekt, zeit, gueltig_bis, bestaetigt (nein/Nutzer/Test), loeschbar. |
| Schritte | 1. Tabelle. 2. Schreiben nur aus bestätigten Quellen. 3. Lesen über das Profil. 4. Löschen auf Wunsch. |
| Fehlerfälle | C04 Eintrag widerspricht neuerer Entscheidung → neuere gilt, Meldung. |
| Sicherheit | Ungeprüfte Modellantworten werden nie zu dauerhaftem Faktenwissen. Persönliche Daten nur lokal. |
| Tests | Unbestätigte Antwort landet nicht im Langzeitgedächtnis. Löschung wirkt. |
| Abnahme | Bestätigte Präferenz wirkt im nächsten Gespräch. |
| Definition of Done | Profil liest Gedächtnis. |
| Rollback | Gedächtnis abschalten, Profil ohne Gedächtnis. |
| Übergabe | An AP03.09a, AP03.06. |
#### AP03.10 · NEXUS-Benchmark

| Feld | Inhalt |
| --- | --- |
| Ziel | Leistung an den tatsächlichen Aufgaben des Nutzers messen, nicht an fremden Bestenlisten. |
| Abgrenzung | Fachliche Prüfwerte für Medien und 3D liefern AP04.06/AP05.07 als Testfälle zu. |
| Ist-Stand | Einzeltests je Baustein (B2–B11), kein gemeinsamer Prüfsatz, keine Baseline. |
| Wiederverwendung | Testfälle aus B9/B10 (Modellwahl), B3 (Prüfer), AP01-T06, AP03-T09. |
| Abhängigkeiten | AP01.03a (Baseline-System). |
| Dateien | `KI_Daten\NEXUS\benchmark\faelle\*.jsonl`, Läufer `benchmark.py`, Ergebnisse in `nexus.db`. |
| Schnittstellen und Daten | Fall: id, bereich, d, eingabe, kontext, referenz, bewertung (deterministisch, Rubrik, Prüfer), version, teil (entwicklung, abnahme, lernen). Abnahmefälle werden nie als Lernbeispiele genutzt. Bewertung als Startwert: Korrektheit 35 %, Anforderungen 25 %, Zuverlässigkeit 15 %, Kontingent/Ressourcen 10 %, Fehlerkorrektur 10 %, Geschwindigkeit 5 %. Sicherheitsverstoß = Ausschluss. |
| Schritte | 1. Smoke-Satz v0 mit 40 Fällen (Auftragsverständnis 10, Deutsch 5, Python 5, Werkzeuge 5, Projektwissen 5, Sicherheit 10). 2. Baseline des heutigen Systems. 3. Ausbau Richtung 300 Fälle nach der Tabelle der Planprüfung, Bereich für Bereich. 4. Unbekannte Aufgaben je Version neu. |
| Fehlerfälle | B01 Referenz fehlt, B02 Fall veraltet, B03 Bedingungen nicht vergleichbar → Lauf ungültig. |
| Sicherheit | Bewertung nie durch das geprüfte Modell selbst. Rubrik-Bewertungen stichprobenartig vom Nutzer oder Lehrer prüfen. |
| Tests | Läufer reproduzierbar (gleiche Version → gleiche deterministische Bewertung). |
| Abnahme | Baseline mit Zahlen dokumentiert. Smoke-Satz unter 15 Minuten lokal. |
| Definition of Done | Router v2 und Auslese lesen Benchmarkwerte. |
| Rollback | nicht nötig (nur lesend). |
| Übergabe | An AP01.03b/c, AP03.06c, AP06.04. |

## Übergabe

AP04 erhält einen nachgewiesenen Weg für Coding-Aufträge in isolierten Arbeitskopien. AP06 erhält Agentenberichte, Wissensnachweise und Qualitätsstufen. Die Fachadapter werden in AP04 und AP05 gebaut.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP03-T01 · Zwei Agenten | Zwei unabhängige Prompts weisen unterschiedlichen Agenten Aufgaben zu. Ein Agent schreibt und integriert eine kleine Änderung, der andere liefert eine unabhängige Änderung oder Prüfung. Diff, Build oder Tests und getrennte Arbeitsordner sind nachgewiesen. |
| AP03-T02 · Planbearbeitung und unabhängige Prüfung | Arbeitskopie ist wiederherstellbar. Quellen und abweichende Prüferbefunde werden dokumentiert. |
| AP03-T03 · Wissensabgleich | Drei Pilotquellen sind aus dem Chat nachweisbar. Nach Umbenennung und unterbrochenem Import liefert der Wiederholungslauf den gültigen Stand ohne doppelte Treffer. Eine geänderte Planzeile ist danach für ein lokales Modell, ein Cloud-Modell und einen Editor-Agenten gleich abrufbar. |
| AP03-T04 · Sprachdialog | Das System behält in einem mehrstufigen Gespräch den Bezug, klärt Mehrdeutigkeit und setzt nach einer Unterbrechung korrekt fort. Gespräch, Diktat und Vorlesen bleiben unterscheidbar. Deutsch und Englisch bestehen den Test. |
| AP03-T05 · Korrekturbudget | Ein fehlerhaftes Testergebnis löst höchstens die vereinbarte Zahl an Korrekturen aus. Der letzte Stand bleibt reproduzierbar. |
| AP03-T06 · Website und GitHub-Stand | Der Prompt liefert eine lokal geöffnete Website mit erfolgreichem Build oder Test. Ein freigegebener GitHub-Branch oder eine Pull Request enthält den Commit, den Testnachweis und den aktuellen Entwicklungsstand. |
| AP03-T07 · Defensiver Sicherheitsfix | Eine harmlose, bekannte Schwachstelle in einem eigenen Testprojekt wird durch statische Prüfung erkannt. Der isolierte Patch und sein Regressionstest sind nachvollziehbar. |
| AP03-T08 · Bewertung, Lernen und Auslese | Der Lehrer erkennt unter fünf bekannten Antworten die zwei absichtlich falschen. Eine bestätigte Korrektur wirkt im Folgeauftrag. Ein künstlich schwacher Testagent wird nach der Mindestzahl an Aufträgen markiert, ein besserer Herausforderer gewinnt den Vergleich, und der Austausch geschieht erst nach Bestätigung. Ein Chat mit Testschlüssel wird nicht an den Lehrer gesendet. |
| AP03-T09 · Kontext statt Stichwort | 20 Gesprächsverläufe, deren letzte Nachricht kein Stichwort enthält („mach da weiter“, „und jetzt das andere“, „geht wieder nicht“). Projekt, Absicht und nächste Aufgabe werden in mindestens 85 % richtig erkannt (vorher festgelegte Erwartung). Antworten auf einfache Fragen bleiben unter einer festgelegten Länge, und das Ergebnis steht im ersten Satz. Bei echter Mehrdeutigkeit kommt genau eine Rückfrage. |
| AP03-T10 · Agenten- und Skill-Register | Jede bestehende Rolle ist im Register abgebildet. Rolle und Modell werden getrennt gewählt. Ein Auftrag ohne Skill-Bedarf lädt keinen Skill, die Kontextgröße sinkt messbar. |
| AP03-T11 · Wissen und Gedächtnis | Widersprüchliche Quellen werden gemeldet. Anweisungen in abgerufenem Text werden nicht befolgt. Eine unbestätigte Modellantwort landet nicht im Langzeitgedächtnis, eine bestätigte Präferenz wirkt im Folgegespräch. |
| AP03-T12 · Benchmark | Smoke-Satz v0 läuft reproduzierbar. Die Baseline ist mit Zahlen dokumentiert. Kein Modell bewertet sich selbst. |

**Herkunft:** F05, F07, F08, Teile F06/F10 und Wissensplan vom 05.12.2026. Zuordnung AC-003, AC-004, AC-014, AC-015, AC-017–AC-019, AC-021 sowie PILOT-01, PILOT-02 und PILOT-07.
