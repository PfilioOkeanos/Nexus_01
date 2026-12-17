> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 05 Fixdelta – Fehler während des Bausteins und ihre Behebung

| # | Fehler | Ursache | Behebung | Nachweis |
|---|---|---|---|---|
| F1 | Rauchtest J01 „Pflichtfeld fehlt: rolle“ | Probe-Aufträge ohne Rolle | Probe-Aufträge mit Rolle „probe“ | Rauchtest grün |
| F2 | Versehentliche Fremdzeilen in `status_setzen` | Bearbeitungsfehler | entfernt, durch `db.sicherstellen(DB)` ersetzt | Regression |
| F3 | Mögliche Selbstblockade: Schema-Anlage in offener Transaktion | `sicherstellen` innerhalb einer Verbindung | `auftraege._db()` legt Schema VOR dem Verbinden an | Regression |
| F4 | Revisionsprüfung nach eigener Metadatenübernahme meldete „fremd geändert“ | Revision nach Übernahme verändert | `aktuelle_revision(ziel_ref, manifest)` erkennt eigene Fassung | r1_kern_test C02 |
| F5 | `lied_reparieren` akzeptierte Index −1 (fiel auf Titelsuche zurück) | Index nur bei gültigem Wert geprüft | ungültiger Index → RP06 | lied_reparatur_test |
| F6 | Zweiter Klick auf gescheitertes Lied → K07 | fehlgeschlagener Auftrag gleicher Zielrevision | Klick des Nutzers = bewusste Wiederholung (`erneut`) | lied_reparatur_test |
| F7 | **Manipuliertes Manifest → Auftrag lief still erneut** (statt blockiert) | Eigentümer aus unlesbarem Manifest unbekannt | Auftrag über Ablagepfad bestimmen und pausieren (K56) | r1_kern_test C10 |
| F8 | Agent konnte fremde wartende Reparaturen entfernen | Eigentum nicht geprüft | nur eigene (angefordert_von) oder Recht ≥ R2 | r1_tool_test T12/T12b |
| F9 | Skriptfehler: `musik_api.py` kurz syntaktisch kaputt (Einfügung vor Prüfung geschrieben) | Werkzeugskript schrieb vor `ast.parse` | aus `.vorR1V32.bak` wiederhergestellt (SHA geprüft), Skript prüft jetzt vor dem Schreiben | Waechter W5, Syntax ok |
| F10 | Testaufräumen scheiterte (DB-Datei belegt) | Verbindung in Referenzzyklus, erst vom GC freigegeben | Test schließt Server + `gc.collect()`; Ursache offen (Fehlerregister E5) | steuerung_auth_test |
| F11 | Regression `cw_werkbank_test` 38/40 | GPU-Sperre lief über `ss._nexus` – Test injiziert ein Ersatz-`ss`; zusätzlich fehlte `import sys` | eigener Helfer `_gpu_reservieren()` + Import | cw_werkbank 40/40 |
| F12 | Regression `ue1_auftragsuebersicht_test` 34/38 | Test stützte sich still auf die 8 hängenden Aufträge der echten DB, die R1 bereinigt hat | Test legt seinen hängenden Auftrag in der Kopie selbst an | ue1 38/38 |
| F13 | Regression `songserie_s4c_test` F2d | Test erwartete Annahme nur mit Origin – genau das ist seit H5 verboten | Test: ohne CSRF → 401 (neu F2d0), mit CSRF → angenommen | s4c 44/44 |
| F14 | Regression `ap0205_0206_test` R1 | Wiederaufnahme übernimmt Ergebnis nur noch validiert (H4) | Test mit Validator + Negativfall R1b (ungültig → pausiert) | 33/33 |
| F15 | Testprozesse mit `serve()` hätten den Worker auf der Produktions-DB gestartet | Worker-Start ohne Umgebungsprüfung | `_worker_erlaubt()`: kein Worker bei Test-Ablage ohne eigene `NEXUS_DB` | Code-Durchsicht, s4c |
| F16 | Sicherung von `ue1_auftragsuebersicht_test.py` erst NACH der Änderung angelegt | Reihenfolgefehler | Original rekonstruiert (aktuelle Datei ohne eingefügten Block), Manifest-Eintrag + Prüfsumme korrigiert, `pruefen()` = [] | Manifest-Hinweis im Eintrag |
| F17 | `ap0301b_test` E3: musik-studio-Skills wichen von `assistenten_einrichten.py` ab | Skill-Liste erfunden statt übernommen | Skills = [] wie dort; E1 erwartet jetzt 16 Rollen | ap0301b 35/38 (Rest vorbestehend) |
