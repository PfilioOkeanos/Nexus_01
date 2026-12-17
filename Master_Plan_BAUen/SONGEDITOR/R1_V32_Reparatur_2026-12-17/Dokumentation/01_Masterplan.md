> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 01 Masterplan – Einordnung von R1 V3.2

**Langfristiges Ziel:** selbstlernende Agenten, die Aufträge zuverlässig abarbeiten, aus Fehlern lernen und das Gelernte vor der nächsten Ausführung nutzen. Gesamtplan: `MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2.md` (Repo OPENWEBUI TRAINING, liegt beim Nutzer jetzt unter `Master_Plan_BAUen\ZUsammenfassung_masterPlan_deltas\`).

**Gesamtarchitektur nach R1 (drei Schichten, harte Importregel):**

```text
NEXUS/kern/              generisch – kennt keine Abteilung
  db, zustand (EIN Statusweg), ereignisse (Revision/Historie/Outbox), ressourcen (EIN Reservierungsweg),
  arbeiter (Lease/Heartbeat/Fencing), handler (Vertrag), uebernahme (Artefakt-Transaktion), recovery,
  berechtigung (CSRF/Bearer/Rollen), erfahrung (Lern-Andockpunkt), prozess, dateisperre, sicherung, abteilungen
NEXUS/vertraege/         auftrag 1.1, abteilung 1, projekte (Register)
NEXUS/abteilungen/       musik.json, probe.json (+ probe_handler.py)
Agenten/musik_reparatur.py   Musik-Adapter (Handler + Einreihen/Stapel)
```

**Stellung im Masterplan:** R1 ist der erste Baustein, der den Auftragskern produktiv für eine Fachabteilung nutzt. Spätere Abteilungen (DaVinci, Blender, Software, Veröffentlichung) brauchen nur `abteilungen/<x>.json` + einen Handler; der Kern bleibt unverändert (Nachweis: Probe-Abteilung, r1_kern_test 53/53).

**Lernkreislauf (Ziel selbstlernend):** Ereignis → fehlerbuch (Schlüssel = Ereignis-ID) → ab 3 Vorfällen Lernvorschlag (L1, Freigabe nötig) → Feed-forward `kern.erfahrung.empfehlung()` → Wirksamkeit `kern.erfahrung.wirksamkeit()`. Automatische Anwendung im Handler ist Stufe 3 (offen).
