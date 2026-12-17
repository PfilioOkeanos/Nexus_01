> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 04 Implementierungsdelta – was tatsächlich verändert wurde

Basis `E:\AI Programms\VERwaltungs_Zentrale\KI_Daten`. Jede geänderte Bestandsdatei hat eine Sicherung `<datei>.vorR1V32.bak` (Liste: 14_Rueckrollmanifest.md).

**Neu – Kern (`NEXUS\kern\`, 15 Module, ~2.200 Zeilen):** `__init__`, `db`, `zustand`, `ereignisse`, `ressourcen`, `arbeiter`, `handler`, `uebernahme`, `recovery`, `berechtigung`, `erfahrung`, `prozess`, `dateisperre`, `sicherung`, `abteilungen`.

**Neu – Verträge/Abteilungen:** `vertraege\abteilung.schema.json`, `vertraege\projekte.json`, `abteilungen\musik.json`, `abteilungen\probe.json`, `abteilungen\probe_handler.py`.

**Neu – Adapter:** `Agenten\musik_reparatur.py` (628 Zeilen): Einreihen (einzeln/alle), Entfernen (Agent nur eigene), Erneut, Prio, Schlange, Historie, Stapelstand, Handler `MusikReparatur`.

**Neu – Tests (`NEXUS\tests\`):** `r1_kern_test.py` (53), `r1_waechter_test.py` (5), `schema11_kompat_test.py` (13), `steuerung_auth_test.py` (28), `r1_tool_test.py` (17); `lied_reparatur_test.py` verschärft.

**Angepasste Bestandstests (mit Sicherung, Grund im Fixdelta F11–F17):** `songserie_s4c_test.py` (CSRF), `ue1_auftragsuebersicht_test.py` (eigener hängender Auftrag), `ap0205_0206_test.py` (Validator + Negativfall), `ap0301b_test.py` (16 Rollen).

**Geändert:**
| Datei | Änderung |
|---|---|
| `NEXUS\vertraege\auftrag.schema.json` | v1.1: optionale Felder vertrag_version, auftragstyp, abteilung, ziel_ref, versuch_id, angewendete_regeln; projekt_id über Register |
| `NEXUS\auftraege.py` | Register-Prüfung, Typ object; status_setzen/_beenden über kern.zustand; Schema sicherstellen; 3 Konsolenflags |
| `NEXUS\warteschlange.py` | Profile/Reserven aus kern.ressourcen; starten/fertig/_freigeben über kern; wiederaufnahme mit Validierungs-Hook (sonst pausiert K56) |
| `NEXUS\auftragsuebersicht.py` | direktes `UPDATE warteschlange SET status` entfernt |
| `NEXUS\musiklauf_sperre.py` | delegiert an kern.ressourcen (GPU-weit), Schnittstelle gleich |
| `NEXUS\qualitaet.py` | Konsolenflags, Ausgabe-Kodierung utf-8/replace |
| `NEXUS\aenderungen.py` | 2 Konsolenflags |
| `NEXUS\rollen_register.json` | Rolle musik-studio (R2) – eingespielt (16 Rollen) |
| `Agenten\songserie_steuerung.py` | Reparatur über Kern (Einreihen statt AU02), Worker „musik“ in serve(), /api/reparatur, reparatur_*-Aktionen, CSRF/Bearer-Pflicht (K60), Revision in version(), Banner mit Reparaturstand und Revisions-Trigger |
| `Agenten\songserie_hud.html` | CSRF-Kopf für alle POST, Reparatur-Warteschlange, Stapelleiste je Auftrag, „Alle Fehler reparieren“, Vorziehen/Entfernen/Pause/Weiter/Verlauf, Ladesperre gegen überlappende Abfragen |
| `Agenten\songserie.py` | neu_vertonen mit Übernahme-Hook; serie.json-Schreiben unter Dateisperre |
| `Agenten\musikauftraege.py` | `serie_sperre`, `_serie_schreiben` unter Sperre |
| `Agenten\chat_werkbank.py` | Werkbank-Vertonung reserviert die GPU über kern.ressourcen |
| `Agenten\nexus_steuerung_tool.py` | v1.9.0: Aktion `musik_reparatur` (reparieren/alle/liste/details/verlauf/entfernen/erneut) mit Rollenprüfung + Bestätigungsdialog; 1 Konsolenflag |
| `Agenten\hud_exe\songserie_fenster.py` | sendet Bearer-Token (wirksam erst nach EXE-Neubau) |
| `Musik_Pipeline\04_Skripte\musik_api.py` (10), `nexus_start.py` (2), `stimmenbibliothek.py`, `stimme_pruefen.py`, `stimme_trainieren.py` | Konsolenflags |
| `NEXUS\tests\lied_reparatur_test.py` | echte Sinus-WAV, Test-DB, Fehlerinjektion kaputtes Audio, Stapel/Historie |

**Produktionsdaten verändert:** 8 verwaiste Reservierungen freigegeben, zugehörige 8 hängende Aufträge `laeuft → abgebrochen` (Grund K22, Ereignis protokolliert); Kerntabellen in `nexus.db` angelegt; Rollentabelle neu eingespielt.
