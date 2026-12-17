> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 01 Masterplan – Einordnung von R1.1

Auftrag: konsolidierter Plan **NEXUS R1.1 V2.1** (Nutzer, 18.12.2026, `OPENWEBUI TRAINING\ReperaturPläne\NEXUS_R1_1_Konsolidierter_Reparatur_und_Planner_Masterplan_V2_1_OpenWebUI_0_14_1.md`).
Er teilt R1.1 in **A – funktionierende Reparaturkette** (U1–U6) und **B – zuverlässige Planner-Fähigkeit** (U7: Auftragsbrief, Instruktionsvalidator, Recherche-Goldset, Plan-DAG, Lernen).

**Dieser Durchgang liefert R1.1-A** (B00/B00-U-Befund, B01-Sofortdelta, B05, B06, B07, B08, Kennzeichnung „zuletzt“). **R1.1-B ist nicht begonnen** – laut V2.1 bleibt R1.1 insgesamt damit offen („R1.1-A getestet; B offen“).

Architektur unverändert: NEXUS-Kern führt Aufträge, Ressourcen, Status; Open WebUI ist Client (Pipe, Werkzeug, Banner); das Steuerfenster ist zweiter Client derselben API (`/api/reparatur`).
