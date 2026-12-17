> **Baustein R1 V3.2 – Generischer Produktionskern + Musikreparatur** · 17.12.2026 · **Status: GETESTET – NICHT ABGENOMMEN (Abnahme nur durch Nutzer)**

# 11 Sicherheitsdelta – Rechte, Schutz, Risiken

**Neu geschützt:**
- Steuerung (Port 8790): jede schreibende Aktion braucht CSRF (nur in der same-origin ausgelieferten Steuerseite, nicht in der Chat-Werkbank) **oder** Bearer-Token aus `NEXUS\.steuerung_token` (ACL nur Benutzer, nie geloggt). Origin/Host-Prüfung bleibt zusätzlich. Getestet: 28/28.
- Rollenrechte je Aktion (`kern.berechtigung`): lesen/details R0, einreihen/erneut/entfernen R1, pause/fortsetzen/prio R2; unbekannte Rolle höchstens R1; Agenten entfernen nur eigene Reparaturen (sonst R2).
- Rolle `musik-studio` angelegt: Recht R2 (Pflicht wegen Werkzeug ordnerfreigaben, Regel E6), Werkzeuge musik_sound + ordnerfreigaben, Grenzen: keine Reparatur ohne Bestätigung, keine R2-Aktionen über Chat (Tool bietet sie nicht an).
- Pfadprüfung im Adapter über `commonpath` + `realpath` statt `startswith`.
- Fencing-Token: alter Worker kann weder Fortschritt melden noch abschließen noch fremde Reservierungen freigeben (K20/K21/K11).

**Bekannte Restrisiken:**
- `neu_laden` bleibt ohne Anmeldung (nur Origin), bis die Fenster-EXE neu gebaut ist (`hud_exe\bauen.bat`).
- Steuerung lädt `startswith`-Prüfungen an anderen Stellen (Verzeichnis, oeffnen) weiterhin – nicht Teil von R1, unverändert.
- Lokaler Prozess mit Benutzerrechten kann das Token lesen (gewollt: gleiche Vertrauensgrenze wie der Nutzer).
