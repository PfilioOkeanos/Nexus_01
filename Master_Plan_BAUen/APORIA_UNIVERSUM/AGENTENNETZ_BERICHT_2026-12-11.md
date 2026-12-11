# Abschlussbericht – Agentennetz für Universumsfragen (KOL AP16/AP17, vorgezogen)

**Datum:** 11.12.2026, Beginn 18:31 Uhr Berliner Zeit (Auftrag des Nutzers: „um 18.31 uhr … implementieren das agentennetz ziehe es vor“)
**Nachweisstufe:** Implementiert · Getestet (offline 22/22, live 6 Fälle über die API) · **nicht abgenommen**: Die Browserabnahme in „Automatisch“ macht der Nutzer.
**Masterplan:** V3.2, Abschnitt „ABGLEICH 11.12.2026“. Die Zeile „Agentennetz“ steht jetzt auf „vorgezogen, implementiert, getestet“. Dazu kommen zwei neue Zeilen: Musik-Pipeline und Chatkontext im Arbeitsgedächtnis.

## 1. Was gebaut wurde – keine zweite Architektur

Eine Universumsfrage in „Automatisch“ läuft jetzt über drei **verschiedene** Agenten im vorhandenen Team-Ablauf (`aporia_team_pipe`, neuer Netz-Modus):

| Glied | Agent | Aufgabe | Grundlage |
|---|---|---|---|
| 1 | `aporia-rechercheur` (qwen3:14b) | gibt die belegten Daten mit Dateipfad wieder, vollständig, ohne Ergänzungen | Quelltext aus `diagnose.aporia_suchen`: dieselbe Funktion wie das Werkzeug, nur lesend, vom Code aufgerufen |
| 2 | `aporia-gestalter` (qwen3:14b, **neue Rolle**) | formt die Antwortform: Zusammenfassung, Ideen, Bild-, Video-, Sound- oder 3D-Vorlage | nur die Übergabe des Rechercheurs, keine Werkzeuge, kein Wissen |
| 3 | `aporia-pruefer-gruendlich` (qwen3:32b) | prüft das Ergebnis gegen die belegten Daten und einen Auszug aus dem Original; Urteil BESTANDEN oder MÄNGEL | anderes Modell als der Erzeuger (Grundsatz: kein Modell bestätigt sich selbst) |

- **Antwortform:** „Automatisch“ erkennt sie allein über die Bedeutungsliste (`antwortformen`) und übergibt sie als `body["netz"]`. Der Team-Ablauf hat keine eigene Erkennung.
- **Ohne Antwortform:** Rechercheur → Prüfer.
- **Bei MÄNGELN:** genau eine Nachbesserung durch den Erzeuger (`NETZ_NACHBESSERUNGEN = 1`).
- **Registriertes Ergebnis:** Jedes Glied steht im Auftragsbuch (`Agenten\Auftragsbuch\<Zeit>.md`, Abschnitt „Verlauf“). Der Lauf ist ein Auftrag im NEXUS-Auftragskern (`_nexus_start`/`_nexus_ende`, Warteschlange).
- **Ausfälle werden wahrheitsgemäß gemeldet:**
  - Fällt der Rechercheur aus oder liefert die Suche nichts, startet kein weiterer Agent.
  - Fällt der Gestalter aus, erscheinen die belegten Daten mit Warnung.
  - Fällt der Prüfer aus, steht das Ergebnis als „UNGEPRÜFT … unter Vorbehalt“ da.
- **Suchtext:** Wörter der Antwortform („fasse es stichpunktartig zusammen“) und Auftragswörter („erstelle“) nimmt die neue Funktion `bedeutungen.entfernen()` aus dem Suchtext. Bleibt nur der Name übrig, liefert die Suche den Überblick (`allgemein.md`).
- **Medienvorlagen:** Für Bild, Video, 3D und Sound holt der Rechercheur gezielt Merkmale (Körperbau, Größe, Oberflächen …).
- **Folgefragen:** Folgefragen wie „und ihre Technologien?“ suchen ohne eigenen Treffer mit der vorigen Frage als Bezug. „Automatisch“ erkennt eine Folgefrage nach einer Agentenkette an der gemeinsamen Marke `## Agentenkette (APORIA-Universum)`.
- **Rückweg:** Im Modellkatalog `"agentennetz_v1": false` setzen. Dann beantwortet der Rechercheur wie bisher allein (Werkzeugschleife im Browser).

## 2. Geänderte und neue Dateien (alle mit Sicherung `*.vorAgentennetz.bak`)

| Datei | Änderung |
|---|---|
| `KI_Daten\Agenten\aporia_team_pipe.py` | Version 1.6: `_netz()`, `NETZ_FORMEN`, `NETZ_MERKMALE`, `NETZ_MARKE`; Valves `GESTALTER`, `NETZ_NACHBESSERUNGEN`; Rolle `team.gestalter` aus dem Katalog. Ohne `body["netz"]` läuft unverändert der alte Ablauf (Arbeiter → Prüfer → Auswerter). |
| `KI_Daten\Agenten\auto_modell_pipe.py` | Universum + Schalter → `team` mit `netz` {art, formen}; Regel bleibt fest (kein Klassifikator, kein Cloud-Wechsel); keine Werkzeuge an das Team; `universum_vorher()` für Folgefragen. |
| `KI_Daten\Agenten\modellkatalog.json` | `rollen["team.gestalter"] = "aporia-gestalter"`, `agentennetz_v1: true`, `agentennetz_info`. |
| `KI_Daten\Assistenten\aporia-gestalter.md` (neu) + `assistenten_einrichten.py` | neue Rolle: qwen3:14b, Temperatur 0.4, Kontext 16384, max. 4096 Token, keine Werkzeuge. Angelegt in Open WebUI. |
| `KI_Daten\NEXUS\bedeutungen.py` | neue Funktion `entfernen(text, bereich)`; Fehler → Text unverändert. |
| `KI_Daten\NEXUS\bedeutungen.json` | 3dmodell: Umschreibungen „3d vorlage“, „vorlage fuer ein 3d modell“, „3d asset vorlage“. |
| `KI_Daten\NEXUS\tests\agentennetz_test.py` (neu) | 22 Offline-Tests (N01–N22). |
| `KI_Daten\NEXUS\tests\agentennetz_live.py` (neu) | Live-Nachweis über die API; der Schlüssel wird nur aus der Datei gelesen. |

Eingespielt mit `assistenten_einrichten.py` („angelegt: APORIA-Gestalter (Agent)“), `pipe_installieren.py` und `auto_einrichten.py --kein-standard`.

## 3. Tests

**Offline** (`agentennetz_test.py`, Python aus `OpenWebUI\app\.venv`): **22/22**, Protokoll in `messwerte/agentennetz_test_2026-12-11.txt`.

| Art | Fälle |
|---|---|
| Positiv | N01 Reihenfolge R→G→P · N02 Prüfer ≠ Erzeuger · N03 Ergebnis/Marke/Prüfbericht · N04 Quelltext an den Rechercheur, keine Planungssammlung · N05 Gestalter bekommt belegte Daten und Form · N06 Auftragsbuch · N07 ohne Form kein Gestalter |
| Negativ | N08 Rechercheur fällt aus → Abbruch ohne weitere Agenten · N09 keine Treffer → kein Agent · N10 „NICHT IN DEN DATEIEN“ → Kette endet |
| Fehlerinjektion | N11 Suche wirft eine Ausnahme · N12 Gestalter fällt aus · N13 Prüfer fällt aus (UNGEPRÜFT) · N14 MÄNGEL zweimal → genau eine Nachbesserung durch den Erzeuger |
| Grenzwerte | N15 unbekannte Form wird ignoriert; Bildsuche ehrlich als „geplant (T128)“ · N16 Folgefrage mit Bezug |
| Sicherheit / Rückweg | N17 ohne `netz` bleibt der alte Team-Ablauf · N18/N19 Folgefrage-Erkennung nur mit Netzmarke · N20 gleiche Marke in beiden Pipes · N21 Katalog · N22 Rückweg über den Schalter |

**Live** über die API (Team-Ablauf mit `netz` wie aus „Automatisch“), Rohausgaben in `messwerte/agentennetz_live_2026-12-11.txt`:

| Frage | Form | Dauer | Ergebnis |
|---|---|---|---|
| wie sehen die Pyrokariden aus? fasse es stichpunktartig zusammen | Zusammenfassung | 63 s | R 24 s → G 7 s → P 32 s, BESTANDEN. Inhalt = Abschnitt „Anatomische Grundform“ aus Biologie.md (siehe Einschränkung 1) |
| Welche Technologien haben die Aerothanen? Gib mir Ideen … | Ideen | 111 s | R 59 s → G 14 s → P 38 s, BESTANDEN; belegte T-Einträge und „Vorschlag (nicht in den Dateien)“ getrennt |
| erstelle einen Bildprompt für die Grundform der Pyrokariden | Bildprompt | 59 s | englischer Prompt + Datengrundlage mit Pfad, BESTANDEN |
| erstelle eine 3D Vorlage der Pyrokariden | 3D | 166 s | zwei Hauptbeine, vier Arme, 80–250 m, keramisch-biologische Schichten (allgemein.md); Farben „nicht in den Dateien“, eigene Farbvorschläge getrennt; BESTANDEN |
| erzähl mir was über die Glitzerkatzen | – | 91 s | „NICHT IN DEN DATEIEN“, Gestalter und Prüfer nicht gestartet (nichts erfunden) |

**Regression:** universum_zugriff 32/32, universum_route 0 Fehler, bedeutungen 21/21, wissen_hinzufuegen 14/14, diagnose 58/58.
`ap0103d_test`: dieselben 7 Fehlschläge wie vor dem 11.12. (K1, 4× M14-Hinweis, R4, R5). Sie bestanden schon vorher und sind kein neuer Befund.

## 4. Aufgetretene Fehler und Behebung

1. **Antwortform verfälschte die Suche.** „fasse es stichpunktartig zusammen“ wurde als Stichwort gesucht. Behoben mit `bedeutungen.entfernen(…, "antwortform")`.
2. **Ideen-Prüfung ergab „UNKLAR“.** Der 32b-Prüfer hat ohne Zeile `URTEIL:` geantwortet. Behoben: Der Prüfauftrag schreibt das Format jetzt fest vor. Im Nachlauf: BESTANDEN.
3. **3D-Vorlage ergab „NICHT IN DEN DATEIEN“.** Der Suchtext „erstelle eine Vorlage“ traf keinen Abschnitt. Behoben:
   - Auftragswörter fliegen aus dem Suchtext (Bereich werkzeug);
   - bleibt nur der Name übrig, liefert die Suche den Überblick;
   - für Medienformen bekommt der Rechercheur gezielte Merkmale.
   Im Nachlauf: korrekte Vorlage.
4. **Ein Patch-Skript scheiterte an `ast.parse`.** Es wurde dadurch nichts geschrieben. Die Änderung wurde danach mit dem Edit-Werkzeug eingetragen.

## 5. Ehrliche Einschränkungen

1. **„Grundform“ wird wörtlich genommen.** In Biologie.md heißt der Abschnitt über die Wärmeabgabeorgane am Rücken „Anatomische Grundform“. Wer nach „Grundform“ oder „Aussehen“ fragt, bekommt diesen Abschnitt; das ist richtig, steht aber nur in diesem Teil der Datei. Den allgemeinen Körperbau (zwei Beine, vier Arme) liefert die Kette, sobald nur der Name übrig bleibt oder eine Medienform verlangt ist. Eine Zusammenführung beider Stellen ist eine mögliche Verbesserung der Abschnittssuche.
2. **Dauer:** 60–170 s je Frage, weil der 32b-Prüfer mit den 14b-Modellen den Grafikspeicher tauscht. Der Rechercheur allein brauchte 7 s.
3. **Fortschrittsanzeige:** Die Statusmeldungen des Team-Ablaufs erreichen den Browser nicht, weil „Automatisch“ das Team über die API aufruft. Bis zur Antwort sieht der Nutzer nur „→ APORIA-Team“.
4. **Kein Auswerter im Netz-Modus**, aus Zeitgründen. Der alte Team-Ablauf behält ihn.
5. **Noch offen:** Bildsuche mit Anzeige (T128) und echte Medienerzeugung aus den Vorlagen (T129). Die Bildsuche wird im Ergebnis ehrlich als „geplant“ gekennzeichnet.
6. **Nicht im Browser geprüft:** Die Live-Fälle liefen über die API, nicht in „Automatisch“ im Browser.

## 6. Nutzertest im Browser (offen)

In „Automatisch“ mit eingeschaltetem Werkzeug „Ordnerfreigaben“:
- „wie sehen die Pyrokariden aus? fasse es stichpunktartig zusammen“
- „Welche Technologien haben die Aerothanen? Gib mir Ideen was noch fehlen könnte“
- „erstelle eine 3D Vorlage der Pyrokariden“

Erwartet: Kopfzeile `↪ team`, am Ende die Tabelle „Agentenkette (APORIA-Universum)“ mit drei verschiedenen Agenten.

## 7. Nächste Bausteine (Nutzeraufträge vom 11.12., in dieser Reihenfolge)

1. **Musik-Pipeline:**
   - Songaufträge richtig deuten: Der Auftragstext ist eine Arbeitsanweisung, kein Liedtext.
   - Neue Agenten **Songwriter** (nur Dossierdaten) und **Komponist** (Stil, Tempo, Länge und aufbereiteter Liedtext für das vorhandene `musik_erzeugen`).
   - Beide arbeiten in derselben Agentenkette.
   - Testfall: der Songauftrag „Pyrokariden – Kreislaufstillstand“.
2. **Chatkontext ins Arbeitsgedächtnis:** Neue Chats legen ihren vollständigen Verlauf in `KI_Projekte\ArbeitsGedächnis` ab. Modell und Agent lesen dort bei Bedarf nach, statt alles im Kontext zu halten. Umsetzung als Erweiterung von `NEXUS\arbeitsgedaechtnis.py`, ohne zweite Ablage.
