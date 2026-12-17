> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 10 Fähigkeitsdelta

| Fähigkeit | vorher | nachher (Nachweisstufe) |
|---|---|---|
| Chat „wie lange dauert die Reparatur …“ | Planer, englischer RAG-Text | Route NEXUS-Steuerung → Modell ruft `musik_reparatur(aktion="stand")` (Live-Stream belegt); Werkzeugergebnis deutsch mit Warteschlange, Restzeit, zuletzt repariert (direkt ausgeführt). **Getestet**; Anzeige im Browser-Chat: Nutzerabnahme |
| Alle Fehler reparieren | nur je Auftrag ab 2 | global im Reaktor + je Auftrag ab 1, Chat `alle` ohne Auftrag. **Getestet** (Code/Daten), Klick: Nutzerabnahme |
| Ring zeigt Reparatur | nein | läuft/wartet/eingereiht + Restzeit. **Getestet** (Quelltext/Logik), Anzeige: Nutzerabnahme |
| Kennzeichnung zuletzt | nein | `thalassoiden aporia 24` live markiert („★ zuletzt repariert · Thalassoiden 24 · 00:29“). **Getestet** (API live) |
| Ressourcenwarten | Schleife mit Versuchen | still wartend, ein Ereignis, Wartestufen. **Getestet** |
