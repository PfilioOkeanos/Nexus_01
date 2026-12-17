> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 13 Entscheidungsregister (Baustein R1 V3.2)

| # | Entscheidung | Begründung | Wer |
|---|---|---|---|
| E1 | Umsetzung R1 V3.2 inkl. H1–H5 | „auftrag erteilt … solange du hierfür auch eine Lösung hast“ | Nutzer |
| E2 | Dokumentstruktur mit 19 Pflichtdokumenten | „benutze für den nexus die struktur“ | Nutzer |
| E3 | `auftraege.status` führend, `warteschlange.status` Spiegel | ein Schreibweg in einer Transaktion (H2) | Plan, Nutzer beauftragt |
| E4 | Eine Ressourcenwahrheit in nexus.db; Dateisperre nur innerhalb | keine zweite Sperre `.gpu.lock` (H3) | Plan |
| E5 | Kern zuerst, Musik als Adapter; Probe-Abteilung als Generalitätsnachweis | Wiederverwendbarkeit für andere Systeme | Plan (Nutzerziel) |
| E6 | Verwaiste llm32b-Reservierungen + 8 hängende Aufträge abgebrochen (nicht neu gestartet) | hätten jede Musik blockiert; Neustart alter Agentenläufe wäre ungewollt | Claude, im Bericht offengelegt |
| E7 | Klick auf gescheitertes Lied im HUD = bewusste Wiederholung | Nutzerabsicht eindeutig | Claude |
| E8 | Kein Abbrechen-Knopf für laufende Reparatur | Handler kann nicht kooperativ abbrechen – keine Scheinfunktion | Claude |
| E9 | `neu_laden` vorerst ohne Anmeldung | sonst wäre die verteilte EXE ausgesperrt | Claude, offen bis EXE-Neubau |
| E10 | musik-studio mit R2 | Regel E6 (ordnerfreigaben ⇒ ≥ R2); Chat-Werkzeug bietet trotzdem nur R1-Aktionen | Claude |
| E11 | Masterplan im verschobenen Ordner nicht committen | Umorganisation des Nutzers nicht vermischen | Claude |
