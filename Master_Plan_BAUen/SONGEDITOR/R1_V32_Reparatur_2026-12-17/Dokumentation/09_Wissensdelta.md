> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 09 Wissensdelta – neue Erkenntnisse

1. **Zwei Statusfelder sind eine Fehlerquelle**, solange sie getrennt geschrieben werden; eine Transaktion mit führendem Feld + Spiegel + Ereignis beseitigt das (Abgleich erkennt Verfälschung, A21/A22).
2. **Verwaiste Reservierungen** aus abgebrochenen Agentenläufen bleiben ohne Prozessbezug ewig stehen. Mit PID+Startzeit je Reservierung und Lease je Worker sind sie eindeutig erkennbar.
3. **Recovery muss den Auftrag auch bei unlesbarem Manifest finden** – sonst läuft er still erneut (F7). Die Ablagestruktur `<job>\<versuch>` ist dafür die zweite Quelle.
4. **Eine 1-KB-Nullbyte-„WAV“ besteht keine echte Audioprüfung** – frühere Tests bestanden nur, weil nichts geprüft wurde.
5. **Wiederholung gleicher Zielrevision:** erledigt → K05 (nichts zu tun), fehlgeschlagen → nur bewusst (`erneut`); eine neue Zielrevision ist ein neuer Auftrag.
6. **Konsolenfenster** entstehen in Hintergrundprozessen (pythonw) bei jedem subprocess-Aufruf ohne `CREATE_NO_WINDOW` – auch ffmpeg/taskkill/netstat. Ein AST-Wächter findet sie zuverlässiger als Textsuche.
7. **Benchmark-Hinweis:** `diagnose_bench` F6 erwartet die projekt_id-Werte aus `auftrag.schema.json`; sie stehen dort weiter als `beispiele` (Wissen „KI-Zentrale“ ggf. abgleichen).
8. Tests ohne `NEXUS_DB`, die `musiklauf_sperre` nutzen, legen jetzt kurzzeitig Reservierungszeilen in der Produktions-DB an (werden sofort freigegeben).
