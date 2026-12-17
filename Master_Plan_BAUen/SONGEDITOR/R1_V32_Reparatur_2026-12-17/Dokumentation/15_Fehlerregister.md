> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 15 Fehlerregister (bekannt / offen)

| # | Fehler | Status | Wirkung | Nächster Schritt |
|---|---|---|---|---|
| E1 | `stems_test` TypeError (None-stdout / UnicodeDecodeError 0xe4) | vorbestehend, offen | Test rot | Kodierung im Stems-Aufruf festlegen |
| E2 | `ap0301b_test` 35/38: E2 Rollen aporia-gestalter/-songwriter/-textlektor/-komponist fehlen im Register; E3 Modell/Skills von 9 Rollen weichen von `assistenten_einrichten.py` ab; E4 Werkzeuge von 5 Rollen | vorbestehend (vorher brach der Test schon bei E2 mit KeyError ab); musik-studio ergänzt | Test rot | Register mit `assistenten_einrichten.py` abgleichen (eigener Baustein) |
| E3 | `v0a_entwicklungsuebergabe_test` braucht Argumente | vorbestehend | nicht als Einzeltest lauffähig | Aufruf dokumentieren |
| E4 | Fenster-EXE sendet noch kein Bearer (alter Build) | offen | `neu_laden` ohne Anmeldung | `hud_exe\bauen.bat` |
| E5 | Eine DB-Verbindung hängt in einem Referenzzyklus (wird erst vom GC geschlossen) | offen, gering | Dateisperre bis GC (Tests) | Ursache suchen (Kandidat: Ausnahmepfad in kontextverwalteter Transaktion) |
| E6 | Laufende Musikreparatur nicht kooperativ abbrechbar | offen | nur Pause (nach laufendem Auftrag) | Abbruchprüfung im Erzeuger |
| E7 | Serie hält GPU für ganzen Lauf; Reparaturen warten | bekannt (Stufe 2) | Wartezeit | Fairness §6.4 |
| E8 | HUD-Darstellung nicht vom Nutzer gesehen | offen | – | Nutzerabnahme |
