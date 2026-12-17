> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 02 Bauplan

Verbindlicher Plan: `NEXUS_R1_V32_REPARATUR_GENERISCHER_KERN.md` (Repo OPENWEBUI TRAINING, Ordner `Master_Plan_BAUen\SONGEDITOR\R1_V32_Reparatur_2026-12-17\`). Er ersetzt R1 V3.1.

**Umfang dieses Durchgangs:** Stufe 1 (Sofortnutzen) + H1–H5; Stufe 2/3 nur soweit sicher machbar.

| Schritt | Inhalt | Stand |
|---|---|---|
| R1.0 | Bestandsaufnahme, Sicherung (Rückrollmanifest), Ausgangsmessung | erledigt |
| R1.1 | Konsolenfenster: Wächter + alle Aufrufe umstellen | erledigt (0 offene Aufrufe) |
| R1.2 | Verträge: Auftrag 1.1, projekte.json, abteilung.schema, musik.json, probe.json | erledigt |
| R1.3 | kern.zustand + Ereignistabelle (H2) | erledigt |
| R1.4 | kern.ressourcen (H3), Altwege angebunden | erledigt |
| R1.5 | kern.arbeiter (Lease, Heartbeat, Fencing) | erledigt |
| R1.6/7 | kern.uebernahme + kern.recovery (H4), Probe-Handler | erledigt |
| R1.8/9 | Musikadapter + Stapelstand | erledigt |
| R1.14a | Auth/Rollen (H5) vor Open WebUI | erledigt |
| R1.10/11 | HUD (Warteschlange, Stapelleiste, Knöpfe, Banner), Open-WebUI-Aktion | erledigt (Anzeige nicht vom Nutzer gesehen) |
| R1.12 | Lern-Outbox → fehlerbuch/lernbuch, Feed-forward abrufbar | erledigt (Anwendung im Handler offen) |
| R1.17 | Vollregression | siehe Testbericht |
| R1.18 | Reale Abnahme | nur Nutzer |

**Testtabelle:** siehe 12_Testbericht.md.
