> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 04 Implementierungsdelta

| Datei | Änderung |
|---|---|
| `NEXUS\kern\arbeiter.py` | `_beanspruchen`: Messung vor der Transaktion, `_konflikt(..., gemessen)`, `continue` statt Abbruch (leichtere Aufträge laufen), `_warten_merken` (ein Ereignis `ressourcen_warten` je Auftrag+Ursache), `WARTEN_STUFEN_S=(20,40,80,120)`, `wecken()` setzt zurück, `stand()["wartet"]` |
| `Agenten\musik_reparatur.py` | `zuletzt_repariert()`, `dauer_statistik()` (Median laeufe ok), `restzeit()` (keine Endzeit bei Warten), `stand()` + `dauer/restzeit/zuletzt/zaehler`, `offene_fehler()`, `alle_einreihen_global()` |
| `Agenten\songserie_steuerung.py` | `reparatur_text()`, `_zuletzt_fertig()`, `auftraege()` + `zuletzt`/`reparatur_stand`, `reparatur_stand()` + Wartegrund/`status_text`/`offen`, globales `reparatur_alle` ohne Name, Banner `nexus-reparatur` getrennt + ohne Wiederhol-POST, `_beenden_fuer_neustart()` (Lease frei), `arbeiter_starten_mit_wiederholung()` |
| `Agenten\songserie_hud.html` | Knopf `#b-rp-alle`, `#rp-zeile`, `RP`-Stand alle 2 s (`reparaturRing`), Ring-Zustände Reparatur, Uhr = Restzeit, Auftragsknopf ab 1, Kennzeichnung `li.zuletzt` + `★ zuletzt repariert/fertig` |
| `Agenten\auto_modell_pipe.py` | `SERIE_RE` `songserie\w*`, `REPARATUR_RE`, `REPARATUR_MUSIK_RE`, `REPARATUR_FREMD_RE`, `WARTESCHLANGE_RE`, `reparatur_absicht()`, Route `{"songserie","musik_reparatur"}` + deutsche Anweisung, `songbezug` ohne Reparaturfragen, `_reparatur_status()` (eine Statuszeile, 1 s Timeout) |
| `Agenten\nexus_steuerung_tool.py` | 1.9.1: `musik_reparatur(aktion="stand")` über `/api/reparatur` (Rückfall DB), `alle` ohne Auftrag = globaler Batch |
| `NEXUS\tests\r1_kern_test.py` | Z01 inhaltlich (keine Probe-Aufträge in Produktion) statt Zeit/Größe – der Live-Worker schreibt alle 10 s |
| neu `NEXUS\tests\r1_1_sichtbar_test.py` | 38 Prüfungen (R/W/E/B/Z/H) |

Eingespielt: Pipe `auto` (`auto_einrichten.py --kein-standard`, Standardmodell unverändert), Werkzeug `nexus_steuerung` 1.9.1; Steuerprogramm 3× neu geladen (nichts lief, Pause des Nutzers blieb erhalten).
