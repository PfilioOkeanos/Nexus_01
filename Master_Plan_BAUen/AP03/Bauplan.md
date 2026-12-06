# NEXUS AP03 – Agenten, Wissen, Sprache und Qualitätsprüfung

**Stand 06.12.2026 · Planung**

**Voraussetzung:** AP02 für ausführende Agenten. Wissensquellen lassen sich vorher lesend inventarisieren.

**Ergebnis:** NEXUS delegiert an mindestens zwei vorhandene Coding-Agenten und zeigt nachvollziehbar, welche Quelle, welche Tests und welche geprüften Ergebnisse verwendet wurden.

## Aufgaben

1. **Agenten wiederverwenden.** Codex und Claude Code zuerst anbinden. Vorhandenes Agententeam, Prüfer, Themen-Router, Wächter, Reflexion und Auftragsbuch übernehmen. OpenCode und Antigravity danach als optionale Adapter prüfen. Die Aktualisierung V1.2 dokumentiert Antigravity 1.5.25 nach Neuinstallation mit lesendem Test. Bei erneutem Verlust den CLI-Status prüfen. VS Code und Visual Studio Community decken die vorhandenen Editorbedürfnisse ab.
2. **Delegation und Prüfung trennen.** Auftrag, Projektpfad, Revision, erlaubte Änderungen, Ressourcen und Tests eindeutig vorgeben. In einer Arbeitskopie oder einem eigenen Git-Worktree arbeiten. Ergebnis muss Diff, Testausgabe, Artefakte und offenen Fehler liefern. Unabhängiger Prüfer bewertet Ergebnis, ohne eine eigene Produktivfreigabe zu erteilen. Bei klar reproduzierbarem Fehler höchstens drei automatische Korrekturversuche und anschließend Übergabe oder Blockierung.
3. **Skills gemeinsam pflegen.** Bestehende `baustein-zyklus`, `ki-zentrale-pflege` und `context7-mcp` wiederverwenden. Für APORIA `aporia-sitzungsstart`, für Weboberflächen bei Bedarf `baustein-zuerst` nutzen. NEXUS-Skills beginnen mit Start und Modellwahl, Open-WebUI-Tools und Aufträgen. Die ausführenden Skills folgen dem Gate aus AP02. Codex und Claude Code verwenden gleichen Inhalt mit ihren projektbezogenen Discovery-Pfaden `.agents/skills` und `.claude/skills`. Die reine Open-WebUI-Wissensfassung des Pflege-Skills bleibt der Umgebung ohne direkten Shell-Zugriff zugeordnet.
4. **Wissensabgleich über die Originalquellen reparieren.** Pilot `KI_Tools_Automation`: drei Quellen den Open-WebUI-Einträgen, zuständigen Skripten und Modellbindungen zuordnen. Danach alle elf bekannten Sammlungen abgleichen: `KI_Tools_Automation`, `KI_Zentrale_Systemstand`, `KI-Zentrale`, `KI_Agenten_Rollen`, `KI_Orchestrierung`, `KI_Debug_Wissen`, `KI_Blender_Wissen`, `KI_Unreal_Wissen`, `APORIA Projekt`, `Aporia` und `Handelssystem Projekt`. Bei der leeren Sammlung und doppeltem Debug-Eintrag zuerst Bindungen und Herkunft klären. Startabgleich und 30-Minuten-Abgleich testen, damit aktualisierte Texte Bestand haben.
5. **Sprachbetrieb messbar machen.** Vorhandene Mikrofoneingabe und Vorlesen erneut prüfen. Deutsch und Englisch mit festem Testdialog abdecken. Gespräch, Diktat, Vorlesen, Arbeitsmodus und stummer Nachtmodus getrennt testen. STT/TTS und Fachwortliste anhand kurzer Abnahmebeispiele auswählen. Unterbrechung der Ausgabe muss funktionieren. Sprache allein erteilt keine Freigabe für kritische Aktionen.
6. **Qualität und Lernen dokumentieren.** Q0–Q5 vom ungeprüften Ergebnis bis zur freigegebenen Nutzung ausweisen. Quellen, Testfälle und Nutzerkorrekturen versionieren. Aus Fehlern entstehen überprüfbare Änderungsvorschläge. Freigaben und Systemupdates werden in AP06 behandelt.

## Abnahme

| Test | Erwartung |
| --- | --- |
| AP03-T01 · Zwei Agenten | Je ein Testauftrag mit nachvollziehbarer Zuweisung, Diff und Testprotokoll. Kein gemeinsamer schreibender Arbeitsordner. |
| AP03-T02 · Planbearbeitung und unabhängige Prüfung | Arbeitskopie ist wiederherstellbar. Quellen und abweichende Prüferbefunde werden dokumentiert. |
| AP03-T03 · Wissensabgleich | Drei Pilotquellen sind aus dem Chat nachweisbar. Nach Umbenennung und unterbrochenem Import liefert der Wiederholungslauf den gültigen Stand ohne doppelte Treffer. |
| AP03-T04 · Sprachdialog | Debatte, Diktat und Vorlesen unterscheiden sich im Ergebnis. Deutsche und englische Tests einschließlich Unterbrechung bestehen. |
| AP03-T05 · Korrekturbudget | Ein fehlerhaftes Testergebnis löst höchstens die vereinbarte Zahl an Korrekturen aus. Der letzte Stand bleibt reproduzierbar. |

**Herkunft:** F05, F07, F08, Teile F06/F10 und Wissensplan vom 05.12.2026. Zuordnung AC-003, AC-004, AC-014, AC-015, AC-017–AC-019, AC-021 sowie PILOT-01, PILOT-02 und PILOT-07.
