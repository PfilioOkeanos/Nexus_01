# NEXUS AP05 – Abschlussbericht

**Stand 06.12.2026 · Bauabnahme offen**

- ComfyUI-Dateien und Modellgewichte gefunden. Der vorhandene Platzhalter belegt keinen vollständigen Render-Workflow.
- FFmpeg 9.1 und DaVinci Resolve 21.2.0.6 sind installiert. Edition, Timeline-Skripting und Export sind noch zu prüfen.
- Bild-, Clip-, Alpha- und Schnittaufträge aus Open WebUI haben noch keine Abnahmenachweise.

## Zur späteren Abnahme

- [ ] Alle Abnahmetests aus dem [Bauplan](Bauplan.md) mit Workflow-Version, Hardwaremessung, Testdatei und Auftrags-ID erfassen.
- [ ] Unterstützte Formate und belegte Grenzen aufführen.
- [ ] Verwendbare Medienartefakte für AP06 referenzieren.

## Planungsstand 06.12.2026 (Agenten- und Modellrouting)

Nur Planung, keine Implementierung und keine Abnahme. Planabnahme durch den Nutzer offen. Details: [Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md).

- AP05.07 und AP05-T08 geplant.

## AP05.07 · Fachliche Qualitätsprofile (06.12.2026, Nachweisstufe: getestet)

- **Video** QV01–QV07 (ffprobe): Ergebnisdatei vorhanden, Bildrate, Auflösung, Dauer, Alphakanal (pix_fmt mit Alpha bzw. WebM `alpha_mode`), Ton synchron, Codec. „Keine fertige Datei ohne Prüfnachweis“: fehlende Datei = QV01.
- **ComfyUI** QC01–QC05 vor dem Start: unbekannter/nicht freigegebener Knoten, fehlender Pflichteingang, Verbindung ins Leere, Porttyp passt nicht, Seed nicht fest.

| Test (AP05-T08) | Ergebnis |
| --- | --- |
| Video: ok, falsche Bildrate, Alpha ok, Alpha fehlt, Ton asynchron, Datei fehlt, Auflösung/Codec | 7/7 |
| ComfyUI-Graph: gültig, Porttyp, Pflichteingang, unbekannt, nicht freigegeben, ins Leere, Seed | 7/7 |

Offen: Prüfung gegen das echte `/object_info` bei laufendem ComfyUI; zwei Läufe mit festem Seed (Reproduzierbarkeit) brauchen ComfyUI und den exklusiven GPU-Platz.

## AP05.01/AP05.03 · Bild und Video im Chat, ComfyUI-Live-Steuerung (06.12.2026, Nachweisstufe: getestet)

- `Agenten/bild_video_tool.py` 1.3.0 und `BildStudio/`: eigene ComfyUI-Instanz (127.0.0.1:8190), startet bei Bedarf. Ergebnis erscheint im Chat mit Einstellkarte.
- **Live-Steuerung:** Das Modell sucht Nodes, baut um und rechnet; ein offenes ComfyUI-Fenster zeigt jeden Schritt, Änderungen von Hand werden zurückgelesen. Nicht freigegebene Nodes und falsche Verbindungen werden abgewiesen (B09/B10).
- **Bewertung** (`werk_pruefen`): sehendes Cloud-Modell prüft gegen Auftrag, Wissensbank und Geschmack des Nutzers. Werke mit Startbild gehen nicht in die Cloud (B12).

| Test | Ergebnis |
| --- | --- |
| Live-Kopplung Fenster ↔ Chat (anzeigen, umbauen, zurücklesen) | bestanden |
| Unerlaubte Umbauten | 4/4 abgewiesen |
| „Automatisch“: Bild spiegeln per Node-Umbau | bestanden, 48 s, eigener Fehler selbst korrigiert |
| Bewertung | falsches Motiv erkannt |
| Bild 1024² / Bild und 3-s-Video / transparentes Video | 23 s / 25–33 s / 269 s |

Behoben: Beim Live-Umbau übernahm das Werk die Beschreibung des vorigen (Nr. 7 und 8 tragen noch den falschen Text). Offen: Nachweis der Abschaltung nach 9 Minuten; beim Laden fiel der freie zugesicherte Speicher auf 0,2 GB (Auslagerungsdatei vergrößern empfohlen); Musik wird nur technisch und durch den Nutzer bewertet.
