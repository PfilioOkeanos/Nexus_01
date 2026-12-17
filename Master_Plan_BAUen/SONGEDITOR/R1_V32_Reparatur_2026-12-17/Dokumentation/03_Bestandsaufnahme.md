> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 03 Bestandsaufnahme (Zustand VOR der Änderung, 17.12.2026 23:02)

**Code-Befunde (A1–A11, Details im Plan Teil A):**
- Auftragsvertrag v1 kannte `auftragstyp/abteilung/ziel_ref` nicht (J01); `projekt_id` fest auf APORIA/HANDEL/KIZ/keins.
- Zwei Statusfelder (`auftraege.status`, `warteschlange.status`), getrennt geschrieben (anlegen/einreihen in zwei Verbindungen).
- `musiklauf_sperre` war nur eine Dateisperre **je Ablage** – Serie in Auftrag A und Reparatur in Auftrag B konnten gleichzeitig rendern.
- `warteschlange.wiederaufnahme()` setzte bei vorhandenem Ergebnis direkt `fertig(True)` – ohne Validierung.
- Kein Lease/Heartbeat/Fencing, keine Statusrevision; Checkpoints als wachsende JSON-Liste.
- `songserie_steuerung.lied_reparieren` lehnte jede zweite Reparatur mit **AU02 „Bitte den laufenden Song abwarten“** ab (Kernproblem des Nutzers); Pfadprüfung per `startswith`.
- Steuerung: Schutz nur über Origin/Host.
- Konsolenfenster: 21 subprocess-Aufrufe ohne `CREATE_NO_WINDOW` in NEXUS/Agenten/Musik_Pipeline-Skripten (AST-Zählung; die frühere Grob-Zählung 128/17 umfasste auch Tests und Sicherungen).
- Lernsystem vorhanden, aber verstreut (fehlerbuch, lernbuch, leistungsbuch, training/*); fehlerbuch-Schlüssel ohne Versuch-ID.

**Produktionsdaten:** `nexus.db` 1,19 MB, WAL, integrity ok, 55,5 GB frei. Aufträge: erledigt 147, fehlgeschlagen 25, laeuft 8, neu 2. **8 verwaiste exklusive `llm32b`-Reservierungen** (aporia_team-Läufe 11.–13.12.) hätten nach Umstellung alle Musikläufe blockiert.

**Ausgangsmessung (Regression vorher):** siehe 12_Testbericht.md, Spalte „vorher“. Vorbestehende Fehler: `stems_test` (TypeError, None-stdout/UnicodeDecodeError), `ap0301b_test` (Rollen fehlen im Register: musik-studio u. a.), `v0a_entwicklungsuebergabe_test` (braucht Argumente).
