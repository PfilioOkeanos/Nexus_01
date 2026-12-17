> **Baustein R1.1-A – Reparatur sichtbar und erreichbar** · 18.12.2026 · **Status: R1.1-A GETESTET – NICHT ABGENOMMEN · R1.1-B (Planner) OFFEN**

# 03 Bestandsaufnahme (vor der Änderung, 18.12.2026 00:05–00:30)

| ID | Befund (lesend belegt) | Fundstelle |
|---|---|---|
| U1 | `SERIE_RE` kennt nur `\bsongserie\b`; „songserien“, „reparatur/reperatur“ ohne Regel → APORIA-Planer. Route `songserie` erlaubt nur `{"songserie"}` | `Agenten\auto_modell_pipe.py` |
| U1b | Zusätzlich (bei der Umsetzung gefunden): Frage mit Songbezug + Fragewort gilt als „Songgespräch“ → Werkzeugmodus wird vor der Route auf None gesetzt | `pipe()`: `songbezug/gespraech` |
| U2 | Knopf nur bei `offen.length>1 && !a.laeuft`, nur je Auftrag; EXE lädt die Seite live (Port 8790, `no-store`) | `Agenten\songserie_hud.html` |
| U3 | Banner korrekt gesetzt, aber nur am Serientext; Open WebUI liest Banner nur beim Laden | `songserie_steuerung.py: banner()` |
| U4 | Ring hängt nur am Serienzustand (Serie „fertig“ → ruht) | `zustandText()` |
| U5 | `_beanspruchen` prüfte RAM nicht → Beanspruchen, 15 s warten, zurückgeben; ~26 Versuche „K06 RAM fehlt (≈2 GB frei, braucht 2 + 6)“ von 23:58–00:04, je 5 Ereignisse | `NEXUS\kern\arbeiter.py` |
| U6 | Planer-Katalogeintrag nur APORIA; RAG-Vorlage ohne `{{QUERY}}` war schon im Original (`NEXUS\rag_vorlage.vorAP0304b.txt`) → nicht geändert | Modellkatalog |
| B00-U | `Python\Python312`: open-webui **0.14.1**; `.venv`: **0.13.5**; Server `/api/version` = **0.13.5** (Start über `__PYVENV_LAUNCHER__` lädt die venv-Pakete) | `Launcher\_start_openwebui.bat` |
| Live | Warteschlange 8 Aufträge (Thalassoiden 19–26); während der Arbeit liefen 19–24 erfolgreich durch; danach vom Nutzer pausiert (25, 26 warten) | `/api/reparatur` |
