> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 02 Bauplan R1.1-A

| Paket | Inhalt | Stand |
|---|---|---|
| B00 | Inventar, Sicherung (`Agenten\R1_1_Sicherung_20261218_002955`, 8 Dateien + nexus.db), Ursachen U1–U6 am Code belegt | erledigt |
| B00-U | Open-WebUI-Version geprüft (Befund: 0.14.1 installiert, **0.13.5 läuft**) – keine Änderung an Open WebUI | Befund dokumentiert, Entscheidung beim Nutzer |
| B01 | Router: `songserie\w*`, `reparatur_absicht()` mit Musikbezug + Fremddomänen-Ausschluss, Route gibt `musik_reparatur` frei, Reparaturfragen nicht mehr als „Songgespräch“ | erledigt |
| B05 | Worker: RAM-Vorprüfung vor dem Beanspruchen, kein Versuch/Budget, ein Ereignis je Ursache, Wartestufen 20/40/80/120 s, kein Kopfblock | erledigt |
| B06 | Globaler Server-Batch `alle_einreihen_global`, globaler Knopf im Reaktor, Auftragsknopf ab 1 Fehler | erledigt |
| B07 | `status_text`, Dauerstatistik (Median), Restzeit ohne erfundene Endzeit, Werkzeug-Aktion `stand`, Statuszeile im Chat, eigener Banner `nexus-reparatur` | erledigt (kein Live-Push in Open WebUI, s. 15) |
| B08 | Reaktor-Ring folgt Reparatur (läuft/wartet/eingereiht), Uhr = Restzeit, Statuszeile; Deployment ohne EXE-Neubau | erledigt |
| Zusatz | Kennzeichnung „★ zuletzt repariert/fertig“ in der Auftragsliste (Nutzerwunsch 18.12.) | erledigt |
| Zusatz | Worker nach `neu_laden` (Lease-Freigabe + Wiederholung bei K10) | erledigt |
| R1.1-B | B02–B04, B09-Goldsets, B10 | **offen** |
