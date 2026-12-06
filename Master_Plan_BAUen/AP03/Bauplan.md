# NEXUS AP03 – Agenten, Wissen, Sprache und Qualitätsprüfung

**Stand 06.12.2026 · Planung**

**Voraussetzung:** AP02 für ausführende Agenten. Wissensquellen lassen sich vorher lesend inventarisieren.

**Ergebnis:** NEXUS delegiert an mindestens zwei vorhandene Coding-Agenten und zeigt nachvollziehbar, welche Quelle, welche Tests und welche geprüften Ergebnisse verwendet wurden.

## Aufgaben

1. **AP03.01 · Agenten anbinden und zuweisen.** Codex und Claude Code zuerst an den Auftragsvertrag aus AP02 anschließen. Vorhandenes Agententeam, Themen-Router, Wächter und Reflexion für Projektzuordnung und Agentenauswahl weiterverwenden. Die Pipe aus AP01 liefert die Modellentscheidung. OpenCode und Antigravity folgen bei einem konkreten Bedarf. Die Aktualisierung V1.2 dokumentiert Antigravity 1.5.25 mit lesendem Test. VS Code und Visual Studio Community stehen als Editoren bereit.
2. **AP03.02 · Delegation und fachliche Prüfung umsetzen.** Auftrag, Projektpfad, Revision, erlaubte Änderungen und Tests an den Agenten übergeben. Er arbeitet in einer Arbeitskopie oder einem eigenen Git-Worktree und meldet Diff, Testausgabe und offenen Fehler über den AP02-Auftrag. Ein unabhängiger Prüfer entscheidet über einen fachlichen Korrekturversuch. AP02 verwaltet das Limit, anfänglich höchstens drei automatische Versuche. Danach Übergabe oder Blockierung im selben Auftrag.
3. **AP03.03 · Skills einmal pflegen.** Bestehende `baustein-zyklus`, `ki-zentrale-pflege` und `context7-mcp` übernehmen. Für APORIA `aporia-sitzungsstart`, für Weboberflächen bei Bedarf `baustein-zuerst` nutzen. Die Start- und Modellwahl-, Werkzeug- und Auftragsskills verweisen auf die Implementierungen aus AP01/AP02. Codex und Claude Code verwenden denselben Inhalt über `.agents/skills` und `.claude/skills`. Die Open-WebUI-Wissensfassung beschreibt den Ablauf für ihre Umgebung ohne direkten Shell-Zugriff.
4. **AP03.04 · Wissensabgleich an den Originalquellen reparieren.** Pilot `KI_Tools_Automation`: drei Quellen den Einträgen, Importskripten und Modellbindungen zuordnen. Danach die elf Sammlungen abgleichen: `KI_Tools_Automation`, `KI_Zentrale_Systemstand`, `KI-Zentrale`, `KI_Agenten_Rollen`, `KI_Orchestrierung`, `KI_Debug_Wissen`, `KI_Blender_Wissen`, `KI_Unreal_Wissen`, `APORIA Projekt`, `Aporia` und `Handelssystem Projekt`. Bei der leeren Sammlung und dem doppelten Debug-Eintrag zuerst Bindungen und Herkunft klären. Die vorhandene Abgleichschleife behalten und ihren Start sowie den 30-Minuten-Abgleich prüfen. AP01 startet ihren Prozess.
5. **AP03.05 · Sprachdialog abnehmen.** Deutsch und Englisch mit festem Testdialog abdecken. Gespräch, Diktat, Vorlesen, Arbeitsmodus und stummen Nachtmodus getrennt prüfen. STT/TTS und Fachwortliste anhand kurzer Beispiele auswählen. Das Unterbrechen der Ausgabe prüfen. Schreibende Aktionen verwenden die Freigabe aus AP02.
6. **AP03.06 · Qualitätsstufen und Nutzerkorrekturen dokumentieren.** Q0–Q5 vom ungeprüften Ergebnis bis zur freigegebenen Nutzung ausweisen. Quellen, Testfälle und Nutzerkorrekturen versionieren und an den vorhandenen Auftrag hängen. Fachadapter liefern technische Prüfwerte. AP03 bewertet diese für Agentenaufträge. AP06 trifft die System- und Releasefreigabe anhand der vorhandenen Belege.

## Übergabe

AP04 erhält einen nachgewiesenen Weg für Coding-Aufträge in isolierten Arbeitskopien. AP06 erhält Agentenberichte, Wissensnachweise und Qualitätsstufen. Die Fachadapter werden in AP04 und AP05 gebaut.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP03-T01 · Zwei Agenten | Je ein Testauftrag mit nachvollziehbarer Zuweisung, Diff und Testprotokoll. Kein gemeinsamer schreibender Arbeitsordner. |
| AP03-T02 · Planbearbeitung und unabhängige Prüfung | Arbeitskopie ist wiederherstellbar. Quellen und abweichende Prüferbefunde werden dokumentiert. |
| AP03-T03 · Wissensabgleich | Drei Pilotquellen sind aus dem Chat nachweisbar. Nach Umbenennung und unterbrochenem Import liefert der Wiederholungslauf den gültigen Stand ohne doppelte Treffer. |
| AP03-T04 · Sprachdialog | Gespräch, Diktat und Vorlesen unterscheiden sich im Ergebnis. Deutsche und englische Tests einschließlich Unterbrechung bestehen. |
| AP03-T05 · Korrekturbudget | Ein fehlerhaftes Testergebnis löst höchstens die vereinbarte Zahl an Korrekturen aus. Der letzte Stand bleibt reproduzierbar. |

**Herkunft:** F05, F07, F08, Teile F06/F10 und Wissensplan vom 05.12.2026. Zuordnung AC-003, AC-004, AC-014, AC-015, AC-017–AC-019, AC-021 sowie PILOT-01, PILOT-02 und PILOT-07.
