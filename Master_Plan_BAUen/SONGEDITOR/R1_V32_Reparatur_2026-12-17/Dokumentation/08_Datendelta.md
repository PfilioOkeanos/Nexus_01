> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 08 Datendelta – Daten, Verträge, Schemata

**nexus.db – neue Tabellen (additiv, `CREATE TABLE IF NOT EXISTS`):** `kern_meta`, `ereignisse(seq, ereignis_id UNIQUE, zeit, job_id, versuch_id, fencing, art, abteilung, daten, lern_uebertragen)`, `reservierung_besitz`, `arbeiter`, `laeufe`. Bestehende Tabellen unverändert (gleiche DDL).

**Auftragsvertrag 1.1** (`vertraege\auftrag.schema.json`): neue optionale Felder `vertrag_version`, `auftragstyp`, `abteilung`, `ziel_ref`(object), `versuch_id`, `angewendete_regeln`; `projekt_id` gegen `vertraege\projekte.json` (APORIA, HANDEL, KIZ, keins). Rückwärtskompatibel: alle 181 unter v1 gültigen Bestandszeilen gültig (schema11_kompat_test S02).

**Neue Verträge:** `abteilung.schema.json`, `projekte.json`, `abteilungen\musik.json` (musik.reparatur, Profil musik_render, Budget 2, max 200 wartend, Präfix RP), `abteilungen\probe.json`.

**serie.json:** Songs erhalten bei der Übernahme `song_id` (uuid5 aus Auftragsordner|Gruppe|Name, sonst unverändert).

**Datenbereinigung (Produktion):** 8 verwaiste Reservierungen freigegeben; 8 Aufträge `laeuft → abgebrochen` (K22). Rollentabelle: +musik-studio (16 Rollen). `rollen_register.json` neu formatiert geschrieben (Inhalt der übrigen Rollen identisch).

**Neue Dateien:** `NEXUS\.steuerung_token` (wird beim ersten Gebrauch erzeugt, nur Benutzer-ACL), `NEXUS\recovery\` (Manifeste).
