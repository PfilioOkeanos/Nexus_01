# NEXUS Sound-Pipeline – Abschlussbericht Studio (06.12.2026)

**Status:** Getestet, nicht abgenommen. Die Abnahme macht der Nutzer.

## Ergebnis

Open WebUI steuert LMMS und die Mehrspur-Mischung per Chat. Jedes Instrument, jedes Geräusch und jede Stimme liegt auf einer eigenen Spur.

| Teil | Datei | Von |
|---|---|---|
| Projekt, Mehrspur-Mischung, Qualitätsprüfung, LMMS-Import und -Render | `Musik_Pipeline\04_Skripte\audio_projekt.py`, `audio_mix.py`, `audio_qc.py`, `lmms_project.py`, `lmms_render.py`, `nexus_api.py` | Codex |
| Koordination, automatisches Mischen, Chat-Grafik | `04_Skripte\studio.py` | Claude |
| Komposition ohne KI-Modell (7 Stimmungen, 31 Instrumente, 8 Spielweisen) | `04_Skripte\studio_komposition.py` | Claude |
| Klanggedächtnis | `04_Skripte\studio_lernen.py`, Daten in `07_Projekte\klanggedaechtnis.db` | Claude |
| Chat-Werkzeug v2.0.0, 14 Funktionen | `KI_Daten\Agenten\musik_tool.py` | Claude |

Sicherungen: `*.vorStudio.bak` neben den geänderten Dateien.

## Lernen

Es wird kein Modell trainiert. Ab zwei gleichen Beschwerden in den letzten zehn Bewertungen einer Klangart ändern sich Vorgaben (Prompt, Tempo, Besetzung, Filter). Gut bewertete Akkordfolgen werden bevorzugt, etwa jedes fünfte Mal wird zufällig gewählt. Technisch defekte Sounds werden einmal neu erzeugt.

## Tests

| Test | Ergebnis |
|---|---|
| `NEXUS\tests\ap0402_studio_test.py` (Werkzeug bis WAV, inkl. Selbststart der API, MOSS-Geräusch, Qwen-Stimme, DaVinci-Paket, Tonhöhe, Zugriffsschutz) | 12/12 |
| Lernen und Übernahme aus LMMS (einmaliger Prüflauf, nicht als Testdatei abgelegt) | 9/9 |
| `ap0402_chat_live.py` mit `cloud.auto`: Stück mit fünf Spuren, danach Streicher durch Chor ersetzt und Klavier leiser | richtig ausgeführt, 68 s und 57 s |
| RAM frei vor und nach dem Studio-Test | 16,1 GB und 16,4 GB (Tiefstwert nicht gemessen) |

## Nicht geprüft

Klangqualität nach Gehör, Grafik und Bewertungsknöpfe im Browser des Nutzers, Import in DaVinci, Öffnen von LMMS und Audacity per Chat, Selbstbeenden nach 9 Minuten.

## Offen

Aufnahmeseite (Codex hat eine Aufnahme im Terminal gebaut), MOSS-TTS, Applio, „Automatisch“ als Standardmodell mit Werkzeugen, gemeinsamer Starter.
