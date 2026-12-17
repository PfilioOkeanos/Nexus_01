> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 14 Rückrollmanifest

**Maschinenlesbar:** `Agenten\R1_Sicherung_20261217_230207\rueckrollmanifest.json` (SHA-256 je Datei + eigene Manifest-Prüfsumme; `kern.sicherung.pruefen()` meldete [] = keine Abweichung).

**Gesichert (121 Dateien):** 98 × `serie.json`, `_musikauftraege.json` und alle geänderten Programmdateien als `<datei>.vorR1V32.bak`; `nexus.db` über die SQLite-Backup-API als `nexus.db.vorR1V32.sqlite`.

**Rückrollen – Programm (nur Code, Daten bleiben):**
```
python -c "import sys; sys.path.insert(0, r'KI_Daten\NEXUS'); from kern import sicherung; print(sicherung.programm_zurueckrollen(r'KI_Daten\Agenten\R1_Sicherung_20261217_230207\rueckrollmanifest.json'))"
```
Danach neue Dateien entfernen: `NEXUS\kern\`, `NEXUS\abteilungen\`, `NEXUS\vertraege\abteilung.schema.json`, `projekte.json`, `Agenten\musik_reparatur.py`, neue Tests; Steuerprogramm neu starten; Werkzeug `nexus_steuerung` mit der gesicherten Fassung neu installieren.

**Rückrollen – Datenbank (nur falls nötig, Steuerung/Serie vorher beenden):** `sicherung.datenbank_wiederherstellen(manifest)` stellt `nexus.db.vorR1V32.sqlite` her (Hinweis: verwirft alle Aufträge/Ereignisse seit 17.12.2026 23:02). Die neuen Kerntabellen stören den alten Code nicht (additiv).

**Rollen:** `rollen_register.json.vorR1V32.bak` zurückkopieren, `python NEXUS\rollen.py einspielen`.
