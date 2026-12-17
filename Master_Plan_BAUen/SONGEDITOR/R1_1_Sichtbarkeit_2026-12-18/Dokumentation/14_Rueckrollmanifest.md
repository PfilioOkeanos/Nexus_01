> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 14 Rückrollmanifest

`KI_Daten\Agenten\R1_1_Sicherung_20261218_002955\rueckrollmanifest.json` (Baustein `R1V32b`, `pruefen()` = []):
8 Dateien als `<datei>.vorR1V32b.bak` (auto_modell_pipe.py, songserie_steuerung.py, songserie_hud.html, musik_reparatur.py, nexus_steuerung_tool.py, kern\arbeiter.py, kern\ressourcen.py [unverändert], tests\r1_kern_test.py) + `nexus.db.vorR1V32b.sqlite` (SQLite-Backup-API).
Neu (Rückrollen = löschen): `NEXUS\tests\r1_1_sichtbar_test.py`.

Rückrollen: `kern.sicherung.programm_zurueckrollen(<manifest>)`, danach Steuerprogramm `neu_laden`, `auto_einrichten.py --kein-standard`, `nexus_steuerung_installieren.py`. Die Datenbank nur bei Bedarf zurückspielen (spätere Reparaturen gingen sonst verloren).
