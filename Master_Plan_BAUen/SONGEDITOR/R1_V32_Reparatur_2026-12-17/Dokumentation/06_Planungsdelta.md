> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 06 Planungsdelta – Abweichungen vom Plan

| Plan | Umsetzung | Grund |
|---|---|---|
| Plan-Dokument zusätzlich unter `Master_Plan_BAUen\NEXUS_R1_V32_...md` | nur im Ordner `SONGEDITOR\R1_V32_Reparatur_2026-12-17\` | keine Doppelablage |
| Masterplan-Stand am Ende von `MASTERPLAN_..._V3.2.md` committen | lokal ergänzt, **nicht committet** | Datei wurde vom Nutzer nach `ZUsammenfassung_masterPlan_deltas\` verschoben (unversionierter Ordner = laufende Umorganisation des Nutzers) |
| Ring mit allen Songs im HUD | Stapelleiste je Auftrag (ein Feld je Song, Farbe = Zustand) + Zähler; Serien-Ring unverändert | geringeres Risiko für die bestehende Ring-Animation |
| Abbrechen einer LAUFENDEN Reparatur im HUD | nicht angeboten | Musik-Handler prüft `abbruch_angefordert()` während der Vertonung nicht – kein Scheinknopf |
| Fairness Serie ↔ Reparatur (§6.4) | Stufe 2 | Serie hält die GPU für ihren ganzen Lauf; Reparaturen warten still (K06, ohne Budgetverbrauch) |
| 2-h-Dauertest | nicht ausgeführt | Zeit; ersetzt durch 20-Prozess-Parallel- und Absturztests (ehrlich als Ersatz gekennzeichnet) |
| Feed-forward automatisch im Handler | nur abrufbar (Tool „details“, `kern.erfahrung.empfehlung`) | Stufe 3 |
| `neu_laden` ohne Anmeldung | Ausnahme `OHNE_ANMELDUNG={"neu_laden"}` | bereits verteilte Fenster-EXE kennt kein Token; Quelltext sendet ab jetzt Bearer, EXE-Neubau offen |
| Konsolenfenster: 4 Stellen | alle 21 gefundenen Aufrufe | Plan unterschätzte Umfang (A8) |
