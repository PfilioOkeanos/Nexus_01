> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 16 Übergabezustand – hier weiterarbeiten

**Stand (17.12.2026 23:42):** Code, Tests, Doku fertig. Steuerprogramm mit neuem Code neu geladen; Worker „musik“ läuft (Generation 1, Lease gültig, Recovery beim Start: nichts offen). Werkzeug `nexus_steuerung` 1.9.0 in Open WebUI installiert (Funktion `musik_reparatur` per API bestätigt). Live geprüft: POST ohne Token → 401.

**Prüfen nach dem Neustart:** `GET http://127.0.0.1:8790/api/version` → `reparatur_worker: true`, `revision` gesetzt; `GET /api/reparatur` → Arbeiter `laeuft: true`.

**Offene Aufgaben (Priorität):**
1. Nutzerabnahme R1 (HUD: Warteschlange, Stapelleiste, „Alle Fehler reparieren“; Chat: „Repariere <Lied> in <Auftrag>“ mit Musik-Studio oder Projekt-Assistent).
2. Fenster-EXE neu bauen (`Agenten\hud_exe\bauen.bat`), danach `OHNE_ANMELDUNG` leeren.
3. Stufe 2: Fairness Serie↔Reparatur, kooperativer Abbruch im Erzeuger, 2-h-Dauertest mit Probe-Abteilung.
4. Stufe 3: Feed-forward automatisch im Handler anwenden (`angewendete_regeln` setzen), Wirksamkeit nach ≥ 10 Fällen je Seite auswerten.
5. Vorbestehende rote Tests E1–E3.

**Wichtige Pfade:** Kern `KI_Daten\NEXUS\kern\`; Recovery `KI_Daten\NEXUS\recovery\`; Token `KI_Daten\NEXUS\.steuerung_token`; Sicherung `KI_Daten\Agenten\R1_Sicherung_20261217_230207\`; Tests `KI_Daten\NEXUS\tests\r1_*.py`, `schema11_kompat_test.py`, `steuerung_auth_test.py`, `lied_reparatur_test.py`.
