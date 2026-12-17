> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 19 Wirksamkeitsbericht (Lernprozess)

**Messgrundlage:** Ereignisse `erfahrung` je Auftragstyp (Erfolg, Klasse, Strategie, angewendete Regeln) in `nexus.db`; Auswertung `kern.erfahrung.wirksamkeit(regel_id, auftragstyp)` (mindestens 10 Fälle je Seite, sonst kein Urteil).

**Stand 17.12.2026:** In der Produktion liegen noch **keine** musik.reparatur-Erfahrungen vor (keine reale Reparatur seit Umstellung). Es wurde **keine Lernregel automatisch angewendet**. Urteil: **zu wenige Fälle – keine Aussage**.

**Nachgewiesen (Test, nicht Produktion):** Outbox überlebt Ausfall des Lernsystems (D01), Übertragung ohne Dubletten (D02/D04/D05), genau ein Lernvorschlag ab 3 Vorfällen (D03), Empfehlung mit Strategien und Fallen (D06), Wirksamkeit unter MIN_N ehrlich ohne Urteil (D07).

**Nächste Messung:** nach den ersten 10 realen Reparaturen `empfehlung("musik.reparatur")` und – sobald eine Regel freigegeben und angewendet wurde – `wirksamkeit()`.
