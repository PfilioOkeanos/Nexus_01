> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 10 Fähigkeitsdelta – was Agenten und Nutzer jetzt können

| Vorher | Jetzt |
|---|---|
| Zweite Reparatur → „AU02 Bitte den laufenden Song abwarten“ | beliebig viele Reparaturen einreihen; Worker arbeitet sie nacheinander ab (Platz in der Warteschlange sichtbar) |
| keine Sammelreparatur | „Alle Fehler reparieren“ (HUD) / `musik_reparatur aktion=alle` (Chat) |
| Reparatur ohne Fortschritt | Phase, Schritt, Versuch/Budget, Grund je Auftrag; Verlauf der Ergebnisse |
| Absturz während Reparatur = unklarer Zustand | Recovery prüft Manifest → Eigentümer → Zielrevision → Prüfsummen → Metadaten → Fachprüfung und entscheidet fortsetzen/zurückrollen/blockieren |
| Agenten im Chat konnten nicht reparieren | Open-WebUI-Aktion `musik_reparatur` mit Rollenprüfung und Bestätigungsdialog |
| Lernsystem nicht an Produktion angebunden | Fehler werden automatisch, dedupliziert ins fehlerbuch übertragen; ab 3 Vorfällen Lernvorschlag; Empfehlung abrufbar |
| Neue Abteilung = neuer Spezialcode | neue Abteilung = JSON + Handler (Probe-Abteilung beweist es) |
| Konsolenfenster bei Hintergrundläufen | keine (alle Aufrufe umgestellt, Wächter verhindert Rückfall) |
