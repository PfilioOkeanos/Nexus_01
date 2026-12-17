> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 12 Testbericht (18.12.2026, Python 3.12 venv, Open WebUI 0.13.5)

| Test | Ergebnis |
|---|---|
| r1_1_sichtbar_test (neu) | **38/38** – R01–R07 Router, W00–W12 Worker, E01–E06 Dauer/Restzeit, B01–B05 Banner/Status, Z01–Z02 Kennzeichnung, H01–H05 HUD-Quelltext |
| r1_kern_test | 53/53 (Z01 jetzt inhaltlich, vorher 52/53 wegen Live-Heartbeat) |
| steuerung_auth / r1_tool / schema11 / r1_waechter | 28/28 · 17/17 · 13/13 · 5/5 |
| lied_reparatur / songserie_s4c / ue1 / ap0205_0206 / cw_werkbank | OK · 44/44 · 38/38 · 33/33 · 40/40 |
| universum_route / agentennetz / b1_diagnoseweg / beat / ma1 | 0 Fehler · 50/50 · 79/79 · 31/31 · 19/19 |
| ap0301b | 35/38 (vorbestehender Register-Drift, unverändert) |
| HUD-JavaScript | `node --check` ohne Fehler |

**Live (Produktion, nur lesend bzw. vom Auftrag gedeckt):**
- `/api/reparatur`: `status_text` „Reparatur pausiert, 2 warten · reine Reparaturzeit geschätzt ca. 8 Min. (Median 4.2 Min. aus 7 Reparaturen) · zuletzt repariert: Thalassoiden 24 (00:29)“, `offen` 4 Lieder in 4 Aufträgen.
- `/api/auftraege`: `zuletzt` = thalassoiden aporia 24 (repariert 00:29:45), genau dieser Eintrag markiert.
- Ausgeliefertes HUD enthält Knopf, Marke, Ring-Abfrage.
- Chat-E2E (Stream, Originalfrage): Modell ruft `musik_reparatur {"aktion":"stand"}`. Über die API führt Open WebUI 0.13.5 Werkzeuge nicht aus → Werkzeugfunktion direkt ausgeführt: deutsche Antwort mit Platz 1/2, Restzeit, zuletzt repariert.
- Kopfzeile der Chat-Antwort zeigt weiter „lokal-denken … M05 Projektbezug (Themen-Router → planer)“: das ist die Bezeichnung des lokalen Rückfallmodells (Cloud gesperrt wegen Projektbezug), nicht mehr der Planer-Weg.

**NOT_RUN:** DOM-/Klicktest im Fenster, Browser-Chat mit Werkzeugausführung, T33/T45/T58 Live in Open WebUI, alle R1.1-B-Tests, T46–T64.
