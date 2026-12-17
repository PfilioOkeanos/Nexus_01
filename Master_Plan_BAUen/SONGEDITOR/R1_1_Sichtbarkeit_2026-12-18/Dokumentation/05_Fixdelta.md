> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 05 Fixdelta (während R1.1 behoben)

| # | Fehler | Behebung |
|---|---|---|
| F1 | Test: verschachtelte Transaktion → K01 „database is locked“ | Test korrigiert (Einreihen vor eigener Transaktion) |
| F2 | Live: nach `neu_laden` kein Worker (K10, alte Lease von PID 24532) – Fehler bestand seit R1 V3.2 | `_beenden_fuer_neustart` gibt Lease frei; Start mit Wiederholung alle 15 s bis 10 Min. Live: K10 → nach 15 s „Worker gestartet“ |
| F3 | Live-E2E: Frage landete trotz Router-Fix beim Planer (Songgespräch-Schranke) | `songbezug` schließt `reparatur_absicht()` aus |
| F4 | r1_kern Z01 rot durch Heartbeat des Live-Workers | Prüfung inhaltlich (Probe-Aufträge in Produktion = vorher) |
