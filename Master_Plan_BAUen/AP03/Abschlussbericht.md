# NEXUS AP03 – Abschlussbericht

**Stand 06.12.2026 · Bauabnahme offen**

- Codex, Claude Code, OpenCode und die vorhandenen KI-Zentrale-Dateien wurden gefunden. Die neuere Inventur dokumentiert zusätzlich den lesenden Antigravity-Test.
- Der frühere Wissensplan dokumentiert elf Sammlungen und drei Quellen für den ersten Automatisierungspiloten.
- Mikrofoneingabe und Vorlesen wurden früher beobachtet. Ein aktueller Test für Gespräch, Diktat und unterbrechbare Ausgabe steht aus.

## Zur späteren Abnahme

- [ ] Alle Abnahmetests aus dem [Bauplan](Bauplan.md) mit Auftrags-IDs, Referenzen, Testergebnis und Qualitätsstufe belegen.
- [ ] Übernommene Skills, Pilotquellen und Aufbewahrung des letzten gültigen Wissensstands nennen.
- [ ] Freigabe für Agentendelegation und die Fachadapter festhalten.

## Planungsstand 06.12.2026 (Agenten- und Modellrouting)

Nur Planung, keine Implementierung und keine Abnahme. Planabnahme durch den Nutzer offen. Details: [Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md).

- Unterarbeitspakete AP03.01b, AP03.03b, AP03.04b, AP03.06a–c, AP03.09a–b, AP03.10 geplant. Tests AP03-T10 bis T12 ergänzt.

## Umsetzungsstand 06.12.2026 · AP03.09a

Nachweisstufe: **Getestet (offline und Klassifikator live)**. Noch nicht eingespielt und nicht eingeschaltet. Grund: Codex braucht Ollama gerade für Audio-Tests. Einspielen, Live-Durchlauf und Ressourcenmessung folgen, sobald Ollama frei ist.

In `Agenten/auto_modell_pipe.py` (Sicherung `.vorAP0103a.bak`, keine neue Datei):
- **Profil v1:** `{art, d, projekt: APORIA|HANDEL|KIZ|keins, absicht, rueckfrage}` aus den letzten drei Nutzernachrichten und dem Anfang der letzten Antwort samt Rolle.
- **Katalogschalter `profil_v1`:** Das Profil entscheidet auch dort, wo bisher Stichwortregel, Themen-Stichwort oder Folgefrage entschieden haben.
- **Rückfall C03:** Stichwortentscheidung bei ungültigem oder fehlendem Profil.
- **Rückfragen:** C01 Rückfrage aus dem Profil, C02 Fortsetzung ohne Verlauf; beide antworten ohne Modellaufruf.
- **Router:** Erkanntes Projekt → `thema_fest` an den Themen-Router.
- **Rückweg:** `profil_v1` aus.

| Test | Ergebnis |
| --- | --- |
| AP03-T09 (20 Verläufe ohne Stichwort, `NEXUS/tests/ap03_t09_kontext.py`), Klassifikator live | `qwen3:14b` 18/20 = 90 %. Zusammen mit der C02-Regel der Pipe 19/20 = 95 % (Abnahme ≥ 85 %). Fehler: Diagrammwunsch zu APORIA ohne Projekt erkannt; eine Rückfrage bei „das andere“ fehlte. |
| Vergleich `llama3.2:3b` | 6/20, für das Profil ungeeignet |
| Einheit `ap0309a_unit.py` | 11/11 (C01, C02 ohne Modellaufruf, Profil entscheidet statt Regel, `thema_fest`, C03 bei kaputtem Profil und bei Ausfall, Allgemeinwissen ohne Thema, M05 über Profil, Schalter aus = alter Weg, Auftrag enthält Verlauf und letzte Antwort) |
| Regression | `ap0103a_unit.py` 26/26, `ap0201b_pipe_test.py` 11/11 |

Leistung:
- Mit `profil_v1` läuft der Klassifikator bei jeder normalen Nachricht.
- Bei Codeaufträgen wird `qwen2.5-coder` danach neu geladen (gemessen 4–8 s, Dateien im Windows-Cache).
- Durch `OLLAMA_MAX_LOADED_MODELS=2` liegt nie mehr als ein großes Modell plus Klassifikator im Speicher.
- Die RAM-Messung nach dem Einschalten steht aus.

Noch nicht umgesetzt aus dem Plan (folgt mit AP03.09b/AP03.04b): Gesprächszusammenfassung je Chat, Bauplan und Abschlussbericht als Profilquelle sowie die übrigen Profilfelder (genauigkeit, ausgabeformat, ressourcen …). Das Profil enthält keine persönlichen Daten, die Datenklasse liefert der Datenfilter.
