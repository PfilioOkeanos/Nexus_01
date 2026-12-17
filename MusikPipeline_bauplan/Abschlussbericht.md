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

## Nachtrag 06.12.2026, 20:15 Uhr: Aufnahme im Chat, Drag-and-drop, Klangqualität

**Status:** Getestet, nicht abgenommen.

| Neu | Umsetzung |
|---|---|
| Eigene Stimme im Chat aufnehmen | Chat-Funktion `stimme_aufnehmen`, `04_Skripte\studio_aufnahme.py`. Nur der Klick des Nutzers startet. Neun Klänge, Startsekunde wählbar, eigene Spur. |
| Audiodateien in den Chat ziehen | `sound_ins_projekt`, `sound_bearbeiten` und `sound_anpassen` finden Anhänge. Arbeitskopie in `05_Eingang\Chat`. |
| Aufbereitung und Master | `04_Skripte\studio_klang.py`: Obertöne, Raum, Breite je Spur; Master mit -15 LUFS und höchstens -1 dBTP. |
| Echte Aufnahmen zuerst | `/studio/echt`: Geräusche kommen aus `E:\Musik_master`, wenn Name und Klang passen, sonst von der KI. |
| Veredeln | Chat-Funktion `stueck_veredeln`: ACE-Step spielt das LMMS-Stück neu ein. |

Sicherungen: `*.vorAufnahme.bak`, `*.vorKlang.bak`.

| Messung | Ergebnis |
|---|---|
| Aufnahmeknopf, simuliertes Mikrofon (`ap0403_aufnahme_test.py`) | 16/16 |
| Chat mit `cloud.auto`: MP3-Anhang in neues Projekt, Aufnahmeknopf angefordert | richtig ausgeführt, 12 s und 8 s |
| Testmix „episch“ vor und nach dem Veredeln, Anteil 2 bis 6 kHz | -19,9 dB und -14,8 dB |
| Derselbe Testmix, Links-rechts-Korrelation (1 = mono) | 0,84 und 0,42 |
| Harmonie-Ähnlichkeit veredelt zu Vorlage | 0,72 (erste Einstellung: etwa Zufall, verworfen) |
| Veredeln | 38 s (erste Einstellung: 96 s); dort frei mindestens 9,4 GB RAM und 2,4 GB Windows-Speicherzusage |

**Nicht geprüft:** Aufnahme mit dem echten Mikrofon, Bedienung des Knopfs im Browser des Nutzers, Klang nach Gehör. Grenze: Grundlage der LMMS-Instrumente bleibt der einfache SoundFont GeneralUser GS.

**Datenschutz:** Open WebUI schreibt angehängte Sprache lokal mit. Bei einem Cloud-Modell kann diese Abschrift an das Modell gehen; die Audiodatei selbst bleibt lokal. Aufnahmen über den Knopf werden nicht abgeschrieben.

**Terminal-Anhänge:** Ist im Chat das Terminal gewählt, legt Open WebUI Aufnahmen im Container `kiz-open-terminal` ab. Das Werkzeug (v2.4.0) liest Audiodateien dort aus `/home/user` sowie aus freigegebenen Ordnern. Geprüft durch direkten Werkzeugaufruf mit einer echten Nutzeraufnahme; der Weg aus dem Chat steht aus.

**Regression:** `ap0401` 11/11. `ap0402` zuletzt 11/12: S10 erwartete bei D-Moll die falsche Oktave (Soll 293,66 Hz, gemessen 292,8 Hz). Erwartung berichtigt, Test danach nicht wiederholt.

**Vorfall:** Der Studio-Test lief parallel zum Nutzer und legte eine Teststimme in dessen Projekt „Funky Voice Beat“. Sie ist entfernt. `ap0402` nur laufen lassen, wenn niemand das Studio benutzt, denn es nutzt dasselbe aktive Projekt.
