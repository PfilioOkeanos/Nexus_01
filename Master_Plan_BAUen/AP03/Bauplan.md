# NEXUS AP03 – Agenten, Wissen, Sprache und Qualitätsprüfung

**Stand 06.12.2026 · Planung**

**Voraussetzung:** AP02 für ausführende Agenten. Wissensquellen lassen sich vorher lesend inventarisieren.

**Ergebnis:** NEXUS delegiert an mindestens zwei vorhandene Coding-Agenten und zeigt nachvollziehbar, welche Quelle, welche Tests und welche geprüften Ergebnisse verwendet wurden.

## Aufgaben

1. **AP03.01 · Agenten anbinden und zuweisen.** Codex und Claude Code zuerst an den Auftragsvertrag aus AP02 anschließen. Vorhandenes Agententeam, Themen-Router, Wächter und Reflexion für Projektzuordnung und Agentenauswahl weiterverwenden. Die Pipe aus AP01 liefert die Modellentscheidung. OpenCode und Antigravity folgen bei einem konkreten Bedarf. Die Aktualisierung V1.2 dokumentiert Antigravity 1.5.25 mit lesendem Test. VS Code und Visual Studio Community stehen als Editoren bereit.
2. **AP03.02 · Code per Prompt schreiben, integrieren und prüfen.** Aus einem Auftrag in Open WebUI die betroffenen Module, Revision, erlaubten Änderungen und Tests ableiten. Der Agent ergänzt Code in der isolierten Arbeitskopie, bindet ihn an der vorgesehenen Schnittstelle ein und meldet Diff, Build oder Tests und offene Fehler über den AP02-Auftrag. Ein unabhängiger Prüfer entscheidet über einen Korrekturversuch oder die Übergabe. AP02 verwaltet das Limit, anfänglich höchstens drei automatische Versuche. Übernahme in die Hauptlinie folgt den Projektfreigaben.
3. **AP03.03 · Skills einmal pflegen.** Bestehende `baustein-zyklus`, `ki-zentrale-pflege` und `context7-mcp` übernehmen. Für APORIA `aporia-sitzungsstart`, für Weboberflächen bei Bedarf `baustein-zuerst` nutzen. Die Start- und Modellwahl-, Werkzeug- und Auftragsskills verweisen auf die Implementierungen aus AP01/AP02. Codex und Claude Code verwenden denselben Inhalt über `.agents/skills` und `.claude/skills`. Die Open-WebUI-Wissensfassung beschreibt den Ablauf für ihre Umgebung ohne direkten Shell-Zugriff.
4. **AP03.04 · Wissensabgleich an den Originalquellen reparieren.** Pilot `KI_Tools_Automation`: drei Quellen den Einträgen, Importskripten und Modellbindungen zuordnen. Danach die elf Sammlungen abgleichen: `KI_Tools_Automation`, `KI_Zentrale_Systemstand`, `KI-Zentrale`, `KI_Agenten_Rollen`, `KI_Orchestrierung`, `KI_Debug_Wissen`, `KI_Blender_Wissen`, `KI_Unreal_Wissen`, `APORIA Projekt`, `Aporia` und `Handelssystem Projekt`. Bei der leeren Sammlung und dem doppelten Debug-Eintrag zuerst Bindungen und Herkunft klären. Die vorhandene Abgleichschleife behalten und ihren Start sowie den 30-Minuten-Abgleich prüfen. AP01 startet ihren Prozess.
5. **AP03.05 · Natürlichen Sprachdialog abnehmen.** Deutsch und Englisch mit mehrstufigem Testdialog abdecken. Rückfragen, Korrekturen und Bezug auf vorherige Sätze prüfen. Eine laufende Ausgabe unterbrechen und das Gespräch an der passenden Stelle fortsetzen. Gespräch, Diktat, Vorlesen, Arbeitsmodus und stummen Nachtmodus getrennt prüfen. STT/TTS und Fachwörter anhand kurzer Beispiele testen. Schreibende Aktionen verwenden die Freigabe aus AP02.
6. **AP03.06 · Qualitätsstufen und Lernen aus Korrekturen dokumentieren.** Q0–Q5 vom ungeprüften Ergebnis bis zur freigegebenen Nutzung ausweisen. Quellen, Testfälle und bestätigte Nutzerkorrekturen versionieren und auf das freigegebene Projekt begrenzen. Einen späteren Auftrag abgleichen, damit bestätigte Korrekturen tatsächlich wiederverwendet werden. AP03 bewertet fachliche Prüfwerte für Agentenaufträge. AP06 trifft die System- und Releasefreigabe anhand der vorhandenen Belege.
7. **AP03.07 · Website bauen und Entwicklungsstand auf GitHub pflegen.** Aus einem Open-WebUI-Prompt im freigegebenen Repository eine kleine Website oder eine neue Funktion planen, implementieren und testen. Lokale Vorschau, Build/Test, Änderungen und offenen Stand dokumentieren. Nach Freigabe den vorgesehenen Branch oder eine Pull Request aktualisieren. Commit, Aufgabenstatus, Testbeleg und nächsten Schritt im Repository nachvollziehbar verknüpfen.
8. **AP03.08 · Sicherheitslücken in eigenem Code finden und Korrekturen vorbereiten.** Eigene freigegebene Repositories anhand von Codeprüfung, Abhängigkeitsmeldungen und Konfigurationsprüfung untersuchen. Für einen bestätigten Befund einen begrenzten Fix in einer Arbeitskopie erstellen und Regressionstests ausführen. Befund, Änderung, Test und verbleibende Risiken als Prüfbericht zurückgeben. AP06 entscheidet über die Übernahme in den Betrieb. Der Ablauf beschränkt sich auf defensive Prüfungen und Korrekturen in freigegebenen Projekten.

## Übergabe

AP04 erhält einen nachgewiesenen Weg für Coding-Aufträge in isolierten Arbeitskopien. AP06 erhält Agentenberichte, Wissensnachweise und Qualitätsstufen. Die Fachadapter werden in AP04 und AP05 gebaut.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP03-T01 · Zwei Agenten | Zwei unabhängige Prompts weisen unterschiedlichen Agenten Aufgaben zu. Ein Agent schreibt und integriert eine kleine Änderung, der andere liefert eine unabhängige Änderung oder Prüfung. Diff, Build oder Tests und getrennte Arbeitsordner sind nachgewiesen. |
| AP03-T02 · Planbearbeitung und unabhängige Prüfung | Arbeitskopie ist wiederherstellbar. Quellen und abweichende Prüferbefunde werden dokumentiert. |
| AP03-T03 · Wissensabgleich | Drei Pilotquellen sind aus dem Chat nachweisbar. Nach Umbenennung und unterbrochenem Import liefert der Wiederholungslauf den gültigen Stand ohne doppelte Treffer. |
| AP03-T04 · Sprachdialog | Das System behält in einem mehrstufigen Gespräch den Bezug, klärt Mehrdeutigkeit und setzt nach einer Unterbrechung korrekt fort. Gespräch, Diktat und Vorlesen bleiben unterscheidbar. Deutsch und Englisch bestehen den Test. |
| AP03-T05 · Korrekturbudget | Ein fehlerhaftes Testergebnis löst höchstens die vereinbarte Zahl an Korrekturen aus. Der letzte Stand bleibt reproduzierbar. |
| AP03-T06 · Website und GitHub-Stand | Der Prompt liefert eine lokal geöffnete Website mit erfolgreichem Build oder Test. Ein freigegebener GitHub-Branch oder eine Pull Request enthält den Commit, den Testnachweis und den aktuellen Entwicklungsstand. |
| AP03-T07 · Defensiver Sicherheitsfix | Eine harmlose, bekannte Schwachstelle in einem eigenen Testprojekt wird durch statische Prüfung erkannt. Der isolierte Patch und sein Regressionstest sind nachvollziehbar. |

**Herkunft:** F05, F07, F08, Teile F06/F10 und Wissensplan vom 05.12.2026. Zuordnung AC-003, AC-004, AC-014, AC-015, AC-017–AC-019, AC-021 sowie PILOT-01, PILOT-02 und PILOT-07.
