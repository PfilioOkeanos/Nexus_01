# EM Ersatzmodelle der Agenten – Abschlussbericht (12.12.2026)
Nachweisstufe: **Getestet** (Modellaufruf simuliert). Live ist es nicht geprüft, weil Open WebUI (Port 8080) beim Test nicht lief. Abgenommen ist EM nicht.

## Anlass
Der Nutzer fragte: „Wäre es nicht sinnvoll, weitere Modelle nutzen zu können, damit der Komponist Fallbacks hat?“ Codex' Messlauf war an einer Speichergrenze gestoppt (TR06).

## Umsetzung (`Agenten/aporia_team_pipe.py`, Sicherung `.vorErsatzmodelle.bak`)
- **`_agent`:** Ruft zuerst das eingerichtete Agentenmodell. Fällt es aus (Speicher, Zeitlimit, HTTP-Fehler, kaputte Antwort), versucht `_agent` der Reihe nach die Ersatzmodelle. Der eigentliche Aufruf liegt jetzt in `_agent_einmal`, optional mit Systemtext.
- **Rollentext für Grundmodelle:** Reine Grundmodelle (z. B. `qwen3:14b`) bekommen den Rollentext aus `Assistenten/<agent>.md` als Systemanweisung. Fehlt die Datei, gilt der Grundagent, z. B. `aporia-pruefer-gruendlich` → `aporia-pruefer.md`, so wie in `assistenten_einrichten.py`.
- **Einstellungen in Open WebUI:** Die Valve `ERSATZMODELLE` (JSON, leer = aus) und die Valve `ASSISTENTEN_ORDNER`. Die Standardkette:

| Agent | Ersatz 1 | Ersatz 2 |
|---|---|---|
| aporia-pruefer-gruendlich (32b) | aporia-pruefer (14b) | qwen3:14b |
| aporia-textlektor (32b) | qwen3:14b | – |
| aporia-komponist | qwen3:14b | qwen2.5-coder:14b |
| songwriter, rechercheur, pruefer, auswerter, gestalter | qwen3:14b | – |

- **Sicherheit:**
  - Ziele, deren Name auf Cloud hinweist (cloud, free, gpt, claude, gemini, openrouter), werden nie aufgerufen.
  - Der Cloud-Agent bekommt keinen Ersatz.
  - Anmeldefehler (401/403) lösen keinen Wechsel aus.
- **Protokoll:** Jeder Wechsel landet im Agentenbuch des Songs (`agentenkette.md`) und in `ergebnis["ersatzmodelle"]`. Außerdem vermerkt `songherkunft.json` je Rolle `ersatzmodell`, damit das Training Ersatzläufe unterscheiden kann.

## Fehlercodes
- EM01: Ersatzmodell hat übernommen.
- EM02: Alle Modelle ausgefallen, der erste Fehler wird weitergegeben.
- EM03: Rollentext fehlt, Grundmodell übersprungen.
- EM04: Cloud-Ziel verboten.
- EM05: `ERSATZMODELLE` ist kein gültiges JSON.

## Tests
`NEXUS/tests/ersatzmodelle_test.py`: **19/19**.

| Gruppe | Fälle |
|---|---|
| Positiv | Ohne Ausfall; Komponist auf qwen3:14b; zweite Stufe Coder; 32b-Prüfer auf 14b-Preset |
| Negativ | Alle Modelle aus, 401, Rollentext fehlt |
| Sicherheit | Cloud-Ziele, Cloud-Agent |
| Grenzen | Kette leer, kaputtes JSON, Selbstbezug und Doppelungen |
| Herkunft | Ersatzmodell wird in `songherkunft` vermerkt |
| Konfiguration | Standardkette und echte Rollentexte |

Regression:

| Test | Ergebnis |
|---|---|
| agentennetz | 47/47 |
| songserie_s4 | 46/46 |
| songserie_s4c | 43/43 |
| songserie | 48/48 |
| songserie_s1b | 80/80 |
| nachtbetrieb | 14/14 |
| ap0205_0206 | 32/32 |
| komponist_wissen | 21/21 |
| Training T1 (Codex) | 61/61 |

## Einschränkungen und Offen
1. **Live-Prüfung:** Nicht möglich, weil Open WebUI nicht lief. Danach prüfen, ob `qwen3:14b` und `qwen2.5-coder:14b` in `/api/models` stehen. Ollama-Modelle erscheinen dort normalerweise unter ihrem Namen.
2. **Einspielen:** Die Pipe muss in Open WebUI neu eingespielt werden, ebenso das Chat-Werkzeug aus S4c.
3. **Wartezeit:** Ein Ausfall durch Zeitlimit kostet erst die volle Wartezeit (`ZEITLIMIT_SEKUNDEN` 600), bevor das Ersatzmodell startet. Speicherfehler melden sich sofort.
4. **Codex' Messlauf:** Er misst weiter den Arbeitsspeicher statt des Grafikspeichers. Die Korrektur ist an Codex übergeben (`messlauf.py`, Codex' Datei).
5. **Download:** Ein musikalisch stärkerer Ersatz für den Komponisten bräuchte ein neues Modell, also einen Download. Der braucht die Freigabe des Nutzers.
