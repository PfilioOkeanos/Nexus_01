> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 07 Architekturdelta

- **Ein Status für alle Clients:** `songserie_steuerung.reparatur_stand()` (DB-Stand + Worker-Wartegrund) → `/api/reparatur` → Ring/Statuszeile (HUD), Werkzeug `stand`, Chat-Statuszeile, Banner. Kein zweiter Zustand.
- **Worker:** Ressourcen-Vorprüfung im generischen Kern (gilt für jede Abteilung); endgültige Prüfung bleibt atomar in `ressourcen.reservieren` (kein Doppel-Claim, r1_kern B-Block 20 Prozesse grün).
- **Batch:** serverseitig, idempotent über die vorhandene Einzel-Einreihung (K04/K05 = schon vorhanden); Chat und Fenster nutzen denselben Pfad.
