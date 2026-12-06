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
