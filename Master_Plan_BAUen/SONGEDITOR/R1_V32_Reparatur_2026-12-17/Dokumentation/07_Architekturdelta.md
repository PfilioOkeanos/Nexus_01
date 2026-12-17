> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 07 Architekturdelta – Schnittstellen und Zuständigkeiten

**Neue Zuständigkeiten (eine Wahrheit je Thema):**
| Thema | Führend | Einziger Schreibweg |
|---|---|---|
| Technischer Auftragszustand | `auftraege.status` | `kern.zustand.setzen_in()` (spiegelt `warteschlange.status` in derselben Transaktion + Ereignis) |
| Statusrevision/Historie/Outbox | `ereignisse.seq` | `kern.ereignisse.schreiben()` |
| GPU/RAM-Reservierung | `reservierungen` + `reservierung_besitz` | `kern.ressourcen.reservieren_in()` / `reservieren()`; Altwege (Serie, Training, Werkbank) über `musiklauf_sperre` → kern |
| Worker-Exklusivität | Tabelle `arbeiter` (Lease, Generation = Fencing) | `kern.arbeiter.Arbeiter` |
| Artefakt-Übernahme | Manifest `<recovery>\<job>\<versuch>\manifest.json` | `kern.uebernahme` |
| Fachlicher Songzustand | `serie.json` | unter Dateisperre `.serie.json.lock` (Serie, Werkbank, Adapter) |
| Anmeldung | CSRF je Prozess (HUD) / Bearer `.steuerung_token` | `kern.berechtigung` |

**Handler-Vertrag** (`kern.handler.Handler`): `ressourcenbedarf`, `ausfuehren(ctx)`, `fehler_klassifizieren`, `erfahrungsmerkmale`, `aktuelle_revision(ziel_ref, manifest)`, `metadaten_stand/uebernehmen/zuruecksetzen`, `artefakt_validieren`. Registrierung nur im Code (`handler.registrieren(typ, instanz)`).

**Neue HTTP-Schnittstellen (Steuerung, Port 8790):** `GET /api/reparatur[?auftrag=]`; POST `reparatur_alle | reparatur_entfernen | reparatur_erneut | reparatur_prio | reparatur_pause | reparatur_weiter`; `lied_reparieren` reiht jetzt ein. Alle POST brauchen `X-NEXUS-CSRF` oder `Authorization: Bearer` (sonst 401 K60), Origin-Prüfung bleibt (403).

**Open WebUI:** Werkzeug `nexus_steuerung` 1.9.0, Methode `musik_reparatur(aktion, auftrag, lied, job)`.

**Importregel:** `kern` importiert keine Abteilung (Wächter W1).
