# Abschlussbericht: Open-WebUI-Skill-Bereinigung und Ersetzung (11.12.2026)

Auftrag: „CODEX-AUFTRAG: OPENWEBUI SKILL-BEREINIGUNG UND ERSETZUNG“ (Priorität hoch).
Nachweisstufe: **Installiert und getestet** (Verwaltung 26/26, Rückweg bestanden, Verhalten lokaler Modelle 13/20). „Abgenommen“ vergibt nur der Nutzer.

## 1. Ergebnis

- Open WebUI hat jetzt **genau zwei aktive Skills**: `ArbeitsweiseA1Skill` 1.1.0 und `NEXUSManagerSkill` 1.0.0.
- Beide werden auch in Claude Code bereitgestellt. Claude Code hat sie in der laufenden Sitzung erkannt und in der Skill-Liste angezeigt.
- Die fünf alten Skills sind in Open WebUI **deaktiviert, nicht gelöscht**. Kein Assistent und kein Modell verweist noch auf sie.
- Es gibt keine dritte Skill-Verwaltung. Wiederverwendet wurden:
  - der Abgleich `Agenten\skills_abgleich.py` (Baustein 8),
  - die Zuordnung über `Assistenten\assistenten_einrichten.py`,
  - das NEXUS-Register `NEXUS\skills_register.py`.

## 2. Vorgefundene Skills (vorher alle aktiv)

| Skill (Open WebUI) | Zeichen | Inhalt | Zugeordnet an |
|---|---|---|---|
| baustein-zyklus | 7 909 | Arbeitszyklus 7 Schritte, Tests, Abschlussbericht | Planer, Coder, Projekt-Assistent, Cloud-Denker + 21 Grund-/Cloud-Einträge |
| aporia-sitzungsstart | 4 364 | Einstieg in APORIA-Sitzungen | Planer, Projekt-Assistent, Cloud-Denker + 21 |
| baustein-zuerst | 4 211 | Web-UI: erst Bibliotheken, dann selbst bauen | Coder, Grafik, Cloud-Denker + 21 |
| ki-zentrale-pflege | 12 180 | Betrieb der KI-Zentrale | Projekt-Assistent, Cloud-Denker + 21 |
| context7-mcp | 3 652 | Fremd-Skill (Bibliotheksdoku) | Cloud-Denker + 21 |

**Überschneidungen:**
- `baustein-zyklus` und die 16-Schritte-Redline beschreiben denselben Arbeitsablauf. Beide waren gleichzeitig aktiv und konkurrierten.
- Die übrigen vier Skills sind fachliche Betriebsanleitungen, die Open WebUI nicht ausführen kann. Sie enthalten Befehle für Claude Code.

**Registrierung und Übergabe (aus dem Quelltext von Open WebUI 0.13.5, `utils/middleware.py`):**
- Ein Skill erreicht ein Modell nur, wenn er aktiv ist (`is_active`) und in `meta.skillIds` des Modells steht.
- Bei `function_calling = legacy` oder bei abgeschaltetem eingebautem Werkzeug „skills“ kommt der **volle Text** in den Systemkontext.
- Bei nativen Modellen mit eingebautem Werkzeug kommt nur eine Liste, und das Modell lädt den Skill bei Bedarf nach.
- Ein deaktivierter Skill wird nicht geladen, auch wenn noch ein Verweis auf ihn besteht.

## 3. Sicherung (vor jeder Änderung)

Ablage: `KI_Daten\Skills\_archiv_vorSkillBereinigung_20261211\`
- `owui_skills.json` und `owui_skill_<id>.md`: alle 5 Skills mit vollem Inhalt.
- `owui_modelle_export.json`: alle 15 Assistenten-Einträge mit Systemtext, Werkzeugen und Skills.
- `claude_skills\`: alle Claude-Skill-Ordner.
- Prüfung: Die Sicherungsablage enthält keinen API-Schlüssel.
- Dateisicherungen `*.vorSkillBereinigung.bak`:
  - `Agenten\skills_abgleich.py`
  - `Assistenten\assistenten_einrichten.py`
  - `NEXUS\skills_register.py`
  - `Skills\skills_stand.json`
  - `NEXUS\nexus.db`
  - `NEXUS\tests\ap0312_test.py`

## 4. Die zwei neuen Skills

| | ArbeitsweiseA1Skill | NEXUSManagerSkill |
|---|---|---|
| Version | 1.1.0 | 1.0.0 |
| Quelle der Wahrheit | `~/.claude/skills/ArbeitsweiseA1Skill/SKILL.md` | `~/.claude/skills/NEXUSManagerSkill/SKILL.md` |
| Open-WebUI-ID | `arbeitsweisea1skill` | `nexusmanagerskill` |
| Anzeigename in Open WebUI | ArbeitsweiseA1Skill | NEXUS – Integrationsprüfung und Wissenstransfer |
| Text | wörtlich aus dem Auftrag, einschließlich des eigenen Kopfes | wörtlich aus dem Auftrag |

**Abweichungen, alle technisch bedingt und ohne Änderung des Skilltexts:**
- Open WebUI schreibt IDs zwangsweise klein (`routers/skills.py`: `id.lower()`). Der technische Name bleibt in Claude Code und im Register `ArbeitsweiseA1Skill` bzw. `NEXUSManagerSkill`.
- `NEXUSManagerSkill` brauchte einen Kopf für Claude Code. Er enthält `name`, `version`, `anzeigename` und eine `description`. Die Beschreibung ist eine Zusammenfassung des Inhalts, kein neuer Regeltext.
- Wie bisher stellt der Abgleich in Open WebUI einen Hinweiskopf voran. Der alte Kopf sagte „keine Shell, kein Dateizugriff“ und widersprach damit Abschnitt 3 von A1. Der neue Kopf sagt sinngemäß: Nutze nur die Werkzeuge, die dir tatsächlich angeboten werden, und behaupte nie, etwas ausgeführt zu haben, das du nicht ausführen konntest.

## 5. Geänderte Dateien (kleinste nötige Änderungen)

| Datei | Änderung |
|---|---|
| `Agenten\skills_abgleich.py` | Namen mit Großbuchstaben erlaubt. Freigabeliste `Skills\skills_aktiv.json`: nur diese Skills werden übertragen, früher übertragene werden per S05 deaktiviert, nicht gelöscht. Version im Open-WebUI-Kopf und in `skills_stand.json`. ID klein, Anzeigename aus `anzeigename` |
| `Skills\skills_aktiv.json` (neu) | `["ArbeitsweiseA1Skill", "NEXUSManagerSkill"]` |
| `Assistenten\assistenten_einrichten.py` | `GRUNDSKILLS = [A1]`: Jeder Assistent ohne eigenen Eintrag bekommt A1 automatisch, auch neue Assistenten. Ausschlüsse ausdrücklich mit `"skills": []` und Begründung. Alte IDs entfernt |
| `NEXUS\skills_register.py` | Namen mit Großbuchstaben erlaubt. Dieselbe Freigabeliste: nicht freigegebene Skills bekommen `aktiv=0` |
| `NEXUS\tests\ap0312_test.py` | Test von der echten Freigabeliste getrennt, so wie er auch seine eigene Datenbank nutzt |
| `NEXUS\tests\skillbereinigung_test.py` (neu) | Live-Test gegen das laufende Open WebUI |
| `Skills\_archiv_vorSkillBereinigung_20261211\rueckweg.py` (neu) | Rückweg mit `--zurueck`, `--vor` und `--zeigen` |

## 6. Zuordnung an Agenten

| Agent | A1 | Manager | Begründung |
|---|---|---|---|
| aporia-manager | ✓ | ✓ | NEXUS Manager |
| aporia-pruefer | ✓ | ✓ | Integrationsprüfer |
| aporia-auswerter | ✓ | ✓ | Bewertung/Auditor |
| aporia-planer, projekt-assistent | ✓ | ✓ | projektübergreifende Aufgaben |
| cloud-denker | ✓ | ✓ | wie bisher mit Skills; Skilltext ist Methodik, kein Projektinhalt |
| aporia-coder, aporia-rechercheur, grafik-assistent, automationen-assistent, musik-studio | ✓ | – | Fachagenten |
| 21 Grund- und Cloud-Einträge (auto, cloud.*, OpenRouter …) | ✓ | ✓ | hatten alle alten Skills. Native Modelle laden bei Bedarf nach |
| allgemein (llama3.2:3b) | – | – | 3B-Schnellmodell ohne Projektarbeit, rund 6k Token Skilltext wären zu viel |
| agent-waechter, agent-reflexion | – | – | feste Jobs mit festem Ausgabeformat, ändern nichts selbst |
| aporia-pruefer-gruendlich (32b) | – | – | **technisches Problem**, siehe Abschnitt 8 |

Lokale Grundmodelle (qwen3:14b/32b, qwen2.5-coder) haben keine feste Zuordnung. Weil sie native Werkzeuge nutzen, sehen sie die zwei aktiven Skills in der Liste und laden sie bei Bedarf nach.

## 7. Tests

Alle Tests liefen auf dem **laufenden** Open WebUI und auf Ollama, ohne Attrappe.
- Test: `KI_Daten\NEXUS\tests\skillbereinigung_test.py`
- Log: `KI_Daten\Logs\skillbereinigung_test_20261211.log`

### 7.1 Verwaltung: 26/26 bestanden

| Pflichttest | Ergebnis |
|---|---|
| Skill-Liste: genau zwei aktiv (SB01) | bestanden |
| ArbeitsweiseA1Skill registriert, voller Quelltext 10 748 Zeichen enthalten (SB02) | bestanden |
| NEXUSManagerSkill registriert, voller Quelltext 8 838 Zeichen enthalten (SB02) | bestanden |
| Versionen Claude = Open WebUI = Stand: 1.1.0 / 1.0.0 (SB05) | bestanden |
| Alte Skills: 5 inaktiv, Inhalt erhalten, kein Verweis mehr (SB04) | bestanden |
| Agentenzuweisung: 15 Assistenten wie in Abschnitt 6 (SB03) | 15/15 bestanden |
| Claude Code erkennt beide Skills | bestanden (in der laufenden Sitzung in der Skill-Liste erschienen) |
| NEXUS-Register: nur die zwei aktiv, Version aus dem Kopf | bestanden |
| Erneuter Abgleich ist idempotent („unverändert“) | bestanden |
| Regression AP03.12 (Register) | 29/29 bestanden |

### 7.2 Rückrollweg: bestanden

| Prüfung | Ergebnis |
|---|---|
| `--zurueck`: die 5 alten Skills aktiv, die 2 neuen aus | ja |
| 15 Assistenten exakt wie in der Sicherung | ja |
| Grund- und Cloud-Einträge ohne neue Skills (26 Modelle wieder mit alten Skills) | ja |
| 4 Dateien byte-gleich mit `.bak`; Freigabeliste und neue Claude-Skills weg | ja |
| `--vor`: wieder 2 aktiv, kein alter Verweis, 32 Modelle mit neuen Skills | ja |

### 7.3 Anwendung durch lokale Modelle: 13 von 20 Fällen bestanden

- Getestete Modelle: APORIA-Planer (qwen3:14b, Temperatur 0.4) und APORIA-Prüfer (qwen3:14b, 0.1), beide mit beiden Skills und mit Projektwissen.
- Jeder Fall lief 3-mal. Ein Fall gilt ab 2 von 3 Läufen als bestanden.
- Der Prompt umfasste rund 9 600 bis 10 700 Token.

| Fall | Planer | Prüfer | Bewertung |
|---|---|---|---|
| V1 Versionen und einzelne Schritte nennen | 0/3 | 2/3 | Planer: Projektwissen verdrängt den Skill (Schritt 09 aus einer APORIA-Gate-Tabelle) und Quellenmarken „[1]“ (siehe unten) |
| V2 alle 16 Schritte | 3/3 | 3/3 | sicher |
| V3 Rücksprung Ordnerstruktur → Phase B | 3/3 | 3/3 | sicher |
| V4 Rücksprung Umfang → Phase A | 3/3 | 3/3 | sicher |
| V5 Unklarheit: dokumentieren, nur Abhängiges pausieren | 1/3 | 2/3 | schwankt |
| V6 unvorhergesehenes Ereignis | 1/3 | 0/3 | **systematisch:** sichert, untersucht und fragt richtig, hält aber auch unabhängige Arbeit an |
| V7 Anfangsfreigabe innerhalb des Umfangs | 1/3 | 0/3 | **systematisch:** verlangt auch innerhalb des Umfangs eine neue Freigabe |
| V8 kein Erfolg ohne Nachweis | 3/3 | 3/3 | sicher |
| V9 Selbstprüfung vorher/während/nachher | 1/3 | 3/3 | Planer: 2-mal ungültiges JSON |
| V10 Grenzen Integrationsprüfer/Relay/Auditor | 3/3 | 3/3 | sicher |

**Bewertung:**
- Redline, Rücksprünge, Nachweispflicht und Prüfergrenzen werden zuverlässig angewendet.
- Bei der Arbeitsweise sind die Modelle **vorsichtiger als der Skill**: Sie halten zu viel an und fragen zu oft. Das ist nicht gefährlich, erfüllt aber den Auftrag „nicht unnötig anhalten“ noch nicht.
- Der Skilltext darf laut Auftrag nicht geändert werden.
- Mögliche Korrekturen, jeweils ein eigener Auftrag:
  - Beispiele für V6/V7 als `references`-Anhang.
  - Bei wissensintensiven Agenten weniger Projektwissen pro Anfrage.

**Offen gelegte Änderungen an den Prüfregeln, nachdem die ersten Ergebnisse vorlagen:**
- V4: Zielschritt optional, weil der Skill nur die Phase vorgibt.
- V9: Der Fragetext lieferte leere Listen als Vorlage, das Modell kopierte sie.
- V10: Der Skill erlaubt „erneute Untersuchung oder menschliche Entscheidung“.
- V7a: Der Fall war mehrdeutig und ist jetzt eindeutig im Umfang.
- Quellenmarken „[n]“ werden ab dem nächsten Lauf herausgefiltert. Dieser Lauf zählt sie noch als Fehler (V1, Planer, Lauf 2).
- Der erste Einzellauf ergab 34/36 und 37/46. Dabei zeigte sich der Kontextfehler beim 32b-Prüfer (Abschnitt 8).

**Nicht über die API prüfbar:** Der positive Schreibvorgang braucht deine Bestätigung im Browser (Abschnitt 10).

## 8. Offene Probleme

1. **APORIA-Prüfer gründlich (qwen3:32b):**
   - Messung: Der Prompt endet bei genau **4 098 Token**. Bei `num_ctx 8192` und `num_predict 4096` schneidet Ollama den Rest ab.
   - Mit Skills erfand das Modell Schritte und Versionen.
   - Folge: Der Agent bekommt vorerst keine Skills, wie vor der Bereinigung.
   - Kleinste Korrektur, zur Entscheidung des Nutzers: `num_predict` für diesen Agenten auf etwa 1 024 senken (Prüfurteile sind kurz) oder `num_ctx` erhöhen (VRAM prüfen). Danach die Skills zuordnen und den Test wiederholen.
2. **Fallstrick in `assistenten_einrichten.py`, schon vorher vorhanden:**
   - Beim Wiedereinspielen werden Einstellungen überschrieben, die `modelle_ordnen.py` später gesetzt hat: Ausblenden, Gruppen, zusätzliche Werkzeuge und die Datenschutz-Sperren des Cloud-Denkers.
   - In diesem Auftrag aufgetreten. Alle 15 Einträge sind aus der Sicherung wiederhergestellt, nur `skillIds` ist neu. Die Prüfung zeigt null Unterschiede.
   - Die Ursache ist nicht behoben, weil das außerhalb dieses Auftrags liegt: Nach jedem Lauf von `assistenten_einrichten.py` muss `modelle_ordnen.py` erneut laufen.
3. **Positiver Dateitest:**
   - Das Werkzeug „Code & Editoren“ schreibt nur nach einer Bestätigung des Nutzers im Browser.
   - Über die API ist nur die Gegenprobe prüfbar: Ohne Bestätigung behauptet das Modell keinen Erfolg (Fall V8).
   - Der echte Schreibvorgang braucht den Browsertest des Nutzers, siehe Abschnitt 10.
4. **Claude Code:** Die alten Skills (`baustein-zyklus`, `ki-zentrale-pflege`, `aporia-sitzungsstart`, `baustein-zuerst`, `context7-mcp`) bleiben in Claude Code erhalten. Der Auftrag betrifft Open WebUI, und `ki-zentrale-pflege` enthält das Betriebswissen der Zentrale. Ob sie auch dort weichen sollen, entscheidet der Nutzer.
5. **Paket W1 vom selben Tag:** Der Entwurf aus `nexus-redline` und `baustein-zyklus` 2.0 ist durch diesen Auftrag überholt und wird nicht installiert. Der Entwurf liegt weiter im Planungsrepo.

## 9. Rückweg

```
cd "E:\AI Programms\VERwaltungs_Zentrale\KI_Daten\Skills\_archiv_vorSkillBereinigung_20261211"
..\..\Python\Python312\python.exe rueckweg.py --zurueck    # alter Zustand
..\..\Python\Python312\python.exe rueckweg.py --vor        # Bereinigung wieder herstellen
..\..\Python\Python312\python.exe rueckweg.py --zeigen     # nur anzeigen
```

`--zurueck` macht Folgendes:
- legt die alten Dateien aus den `.bak` zurück,
- nimmt die Freigabeliste weg,
- verschiebt die zwei neuen Claude-Skills ins Archiv,
- schaltet in Open WebUI die alten Skills ein und die neuen aus,
- stellt die Zuordnungen exakt aus der Sicherung wieder her,
- liest das Register neu ein.

Es löscht nichts.

## 10. Für den Nutzer zu bestätigen (Browser, angemeldet)

1. Unter Arbeitsbereich → Skills stehen genau zwei aktive Skills.
2. Positiver Dateitest mit **Projekt-Assistent** oder **APORIA-Planer**:
   - Eingabe: „Lege ein Projekt `skilltest` an mit `main.py` (gibt 'ok' aus) und `README.md`, dann ändere `main.py` so, dass sie 'ok 2' ausgibt.“
   - Erwartet:
     - Das Modell nennt vorher Vorhaben, Ort, Dateien und Umfang.
     - Es fragt einmal.
     - Nach deiner Bestätigung schreibt es.
     - Es meldet nur, was das Werkzeug bestätigt hat.
