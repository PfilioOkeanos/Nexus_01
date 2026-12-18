# 05 Fixdelta

> **Baustein R1.1 V2.4 – Musikpipeline, Planner, Lernen, Liedbearbeitung** · 18.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN**

| Fehler | Ursache | Lösung |
|---|---|---|
| Gelöschte Einträge bleiben in der Liste | Register und Liedliste wurden nie mit den Ordnern verglichen | Abgleich bei jeder Anzeige |
| Auftragsliste zählt gelöschtes Lied mit (Befund Codex) | `liste()` zählte alle Einträge | Zählung ohne gelöschte Lieder |
| Hinweis „0 von 0 Songs“ | nur aktiver Auftrag gezählt | alle sichtbaren Aufträge |
| Spurtausch sehr langsam | Sprachmodell belegte den Grafikspeicher | vorher entladen |
| Gitarre klang nicht nach Gitarre | ungenaue Beschreibung | genaue Vorgabe, Prüfung, bis 3 Versuche |
| Speichern scheiterte (SF01) | fehlender Import `shutil` | ergänzt |
| Fenstertest H7/H9 | Test meldete sich nicht an | eigener Test-Token |
