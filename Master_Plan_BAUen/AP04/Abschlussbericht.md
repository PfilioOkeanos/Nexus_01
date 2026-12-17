# NEXUS AP04 – Abschlussbericht

**Stand 06.12.2026 · Bauabnahme offen**

| Teil | Vorhandener Nachweis |
| --- | --- |
| Musik | Lokale Statusabfrage und OpenAPI-Schema geprüft. Ein neuer Audioauftrag aus Open WebUI wurde noch nicht abgenommen. |
| Blender | Das lokale Testmodell wurde als BLEND und GLB exportiert. Der GLB-Reimport ergab ein Mesh mit 12 Flächen. Die Chat-Anbindung und Vorschauerzeugung stehen aus. |
| Unreal | Editor-Versionen und MCP-Konfiguration gefunden. Aktiver Editor, Exporter, Import und Build sind noch zu testen. |

## Zur späteren Abnahme

- [ ] Alle Abnahmetests aus dem [Bauplan](Bauplan.md) mit Datei-, Job- oder Build-Nachweisen eintragen.
- [ ] Qualitätsprofile und Lizenzstatus der übergebenen Artefakte dokumentieren.
- [ ] Abgenommene Ausgaben für AP05 und AP06 referenzieren.

## Planungsstand 06.12.2026 (Agenten- und Modellrouting)

Nur Planung, keine Implementierung und keine Abnahme. Planabnahme durch den Nutzer offen. Details: [Planprüfung](../NEXUS_AGENTEN_MODELLROUTING_PLANPRUEFUNG.md).

- AP04.06 und AP04-T07 geplant.

## AP04.06 · Fachliche Qualitätsprofile (06.12.2026, Nachweisstufe: getestet)

`NEXUS/qualitaet.py`, nur vorhandene Werkzeuge (ffprobe/ffmpeg 9.1, Blender 5.3 im Hintergrund):
- **Audio** QA01–QA06: Datei/lesbar, Format, Dauer, Abtastrate/Kanäle, Übersteuerung (Spitze > −0,1 dB), Stille (Mittel < −60 dB).
- **Blender** QB01–QB07: Import/Wiederimport, Flächenbudget, nicht-mannigfaltige Kanten, Maße, Material, UV, Pivot; verständliche Meldung, wenn Blender fehlt.
- **Unreal** QU01–QU03: Kompilierfehler, Build ohne Erfolgsbeleg, fehlgeschlagene Automation-Tests.

| Test (AP04-T07) | Ergebnis |
| --- | --- |
| Audio: sauber, übersteuert, still, zu kurz/falsche Rate, fehlt, kaputt, MP3 | 7/7 |
| Blender: Würfel ok, offenes Mesh ohne Material/UV, Budget, Maßstab, fehlt, Blender fehlt | 6/6 |
| Unreal-Protokolle: Erfolg, Kompilierfehler, Test fehlgeschlagen, leer | 4/4 |
| Benchmark `qualitaet_v0` (Lauf 10) | 5/5 (Audio, Video, Blender, Unreal, ComfyUI) |

Offen: Anbindung an die Fachadapter AP04.01–AP04.05 (Prüfung nach jedem Export), Unreal-Build im Editor.

---

## AP04.01 Musik & Sound über Open WebUI – Stand 06.12.2026 (Zwischenstand, nicht abgenommen)

**Ziel (Nutzer):** In Open WebUI schreiben „generiere mir einen Sound …“ → Datei wird lokal erzeugt und abgelegt. Leistung nur bei Bedarf.

**Umgesetzt**
| Datei | Änderung | Sicherung |
|---|---|---|
| `KI_Daten\Agenten\musik_tool.py` | neues Open-WebUI-Werkzeug „Musik & Sound“ (id `musik_sound`): sound_erzeugen, musik_erzeugen, stimme_erzeugen, sound_anpassen, sounds_suchen, letzte_sounds, modelle_entladen. Erzeugen = R1, Ablegen in Freigabe = R2 (Bestätigung). Autostart der Musik-API, wenn sie nicht läuft | `musik_tool.py.vorAutostartFix.bak` |
| `KI_Daten\Agenten\musik_installieren.py` | Installationsskript (prüft 7 Funktionen) | neu |
| `KI_Daten\Assistenten\musik-studio.md` + `assistenten_einrichten.py` | Assistent „Musik-Studio“ (qwen3:14b); `musik_sound` an allen lokalen Chat-Modellen und – Nutzerentscheidung – an `cloud.auto`, `:smart`, `:fast` (nur dieses Werkzeug, keine anderen PC-Werkzeuge) | `.vorAP0401.bak` |
| `KI_Daten\Agenten\auto_werkzeuge_einrichten.py` | „Automatisch · Werkzeuge“ bekommt `musik_sound` | `.vorAP0401.bak` |
| `Musik_Pipeline\04_Skripte\musik_api.py` | Modelle entladen nach 9 Min. (vorher 10); API beendet sich selbst nach 9 Min. ohne Anfrage und ohne geladenes Modell (`MUSIK_BEENDEN_MIN`, 0 = aus). Grund: API belegt im Leerlauf ~1,4 GB RAM | `.vorAP0401.bak` |
| `KI_Daten\NEXUS\tests\ap0401_musik_tool_test.py` | Werkzeugtest M-T0…M-T10 | neu |

**Tests**
- Werkzeugtest (Stand vor Autostart/Cloud): **10/10 bestanden** (Sound erzeugt 2 s, F02 außerhalb Freigabe, Ablegen abgelehnt/ohne Dialog → nichts kopiert, mit Bestätigung abgelegt, Grenzwerte 1–30 s / 5–240 s / bpm, M1 bei API aus, M2 bei fehlender Datei, Entladen).
- Live-Tests der API (vorher): /stimme OK, /musik 10 s OK (106 s), /sfx OK (**RAM sank auf 3,3 GB frei** – Risiko), /anpassen OK, /analyse OK (BPM unzuverlässig).
- Zuweisung der Werkzeuge per API geprüft (qwen3:14b/32b, coder, cloud.auto*, musik-studio, projekt-assistent, aporia-coder).
- **Nicht getestet:** Autostart aus Open WebUI (erster Versuch: Nutzer meldete rotes Fenster „Musik-API nicht gefunden“, 4×; Ursache vermutlich Pfad-Quoting im `start`-Aufruf → korrigiert, ungeprüft). Selbstbeenden nach 9 Min. ungeprüft. Testlauf M-T0 (Autostart) wurde abgebrochen.
- Aufruf im Chat durch den Nutzer: offen.

**Offen**
1. Nutzertest in Open WebUI (Modell „Musik-Studio“ oder Cloud-Modell): „Generiere mir einen Soundeffekt: Holztür knarrt, 3 Sekunden“.
2. Autostart + Selbstbeenden nachweisen (Test ap0401 erneut, API vorher aus).
3. MOSS-TTS als Stimme in die API (Worker nach Muster `worker_moss_sfx.py`; Upstream-API `/api/generate-stream/start` geprüft).
4. RAM bei SFX (3,3 GB frei) – mit Blender parallel kritisch.
5. Wunsch Nutzer: Cloud-Modelle mit Free-Limit bevorzugen (FreeLLMAPI), später stärkere Modelle für Sounddesign.

### Nachtrag 06.12.2026 16:50 – Sound bearbeiten im Chat
- Nutzerbefund: Erzeugen klappt (SFX „Alien“, 2 Musik-Loops), aber „Piepton entfernen, Stille raus“ ging nicht → Funktion fehlte. Nutzer will **keine Spurtrennung**.
- Neu: API `POST /bearbeiten` (nur ffmpeg/CPU, kein Modell, ~1 s): piepton_entfernen (automatische Suche schmaler Spitzen 1,5–16 kHz, 90. Perzentil, ≥ 9 dB), stille_entfernen, Tiefpass/Hochpass, zuschneiden, ein-/ausblenden, Lautstärke, Normalisieren. Sicherung `musik_api.py.vorBearbeiten.bak`.
- Neu: Werkzeugfunktion `sound_bearbeiten` (ohne Datei = zuletzt erzeugte Datei), Werkzeug v1.2.0, 8 Funktionen; Musik-Studio-Systemtext ergänzt.
- Getestet am Alien-Loop: Stille entfernen 30,0 → 20,58 s ✔; Tiefpass+Blenden auf neuester Datei ✔; Zuschneiden 5–15 s, −6 dB ✔. **Piepton-Suche fand im Alien-Loop keinen schmalen Ton** (auch nach Umstellung Median → 90. Perzentil) → Werkzeug gibt Hinweis auf hohe_toene_ab_hz=5000. Wirksamkeit am Gehör: Nutzer prüft.
- Entscheidung Nutzer: Dateizugriff der Modelle (auch Cloud) entscheidet der Nutzer selbst im Einzelfall, keine harte Grenze – Umsetzung zurückgestellt („erstmal Sound bearbeiten“).
- Wunsch offen: „Automatisch · Werkzeuge“ als Standard mit Cloud-Route (Free-Limit) und allen Werkzeugen.


## AP04.02 – Stand am 07.12.2026 nach der Übergabe

- Der Quellstand 2.0.0 für Blender 5.3 auf E: bleibt Grundlage. Syntaxprüfung der sechs beteiligten Python-Dateien und Abgleich aller 15 Werkzeugfunktionen mit dem Installer bestanden. Textursuche mit lokalen Testdaten korrigiert und geprüft.
- OpenWebUI enthält nachweislich noch acht Funktionen. Für Version 2.0.0 muss der Installer in einer normalen lokalen PowerShell ausgeführt werden. Blender vor den Live-Tests benutzerseitig speichern und neu starten. Die Tests aus der Übergabe (34/34 und 44/44) stammen aus Claudes Hintergrundläufen.
- Live-Messungen der Brücke, Chat-Nachweis für Cloud und `qwen3:14b`, Hintergrundfunktionen über den Chat, Unreal-Import und die Wissenssammlung sind offen. Testausgaben sind im Übergabestand vorhanden und bleiben bis zum Live-Nachweis erhalten. Die offene Szene wurde nicht verändert.
