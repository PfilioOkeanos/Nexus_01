# Abschlussbericht – Musik-Agentenkette (Songwriter + Komponist) und Chatverlauf im Arbeitsgedächtnis

**Datum:** 11.12.2026 · **Grundlage:** AGENTENNETZ_BERICHT_2026-12-11.md (Commit db7af70) · **Masterplan:** V3.2, Abschnitt „ABGLEICH 11.12.2026“, Zeilen „Musik-Pipeline“ und „Chatkontext ins Arbeitsgedächtnis“.

**Nachweisstufe:** Implementiert und getestet. Offline: 47/47 und 24/24. Live per API: drei Läufe mit dem Pyrokariden-Auftrag des Nutzers. **Nicht abgenommen.** Die Abnahme im Browser macht der Nutzer.

## 1. Was gebaut wurde (innerhalb der bestehenden Architektur)

### 1.1 Musik-Agentenkette

Die Kette läuft im vorhandenen Team-Ablauf `aporia_team_pipe.py` (Netz-Modus, Form `song`). Es gibt keine zweite Pipeline.

1. **Auftrag erkennen.** Die Bedeutungsliste hat ein neues Feld `song` (Antwortform). In „Automatisch“ gilt `song_auftrag(frage)`: Antwortform `song` + Universumssignal → Weg `universum`, Netz-Formen `["song"]`. Ein Songauftrag wird damit als **Arbeitsanweisung** behandelt, nicht mehr als Liedtext.
2. **Rechercheur.** Der Hauptname kommt zuerst aus der Titelzeile, dann aus den Routing-Namen. Gesucht wird zum Ereignis aus dem Titel, zum Überblick und zur Heimatwelt, je bis zu 4500 Zeichen und zusammen bis zu 13 500 Zeichen. Die Ausgabe hat zwei Abschnitte: „Belegte Dossierdaten“ und „Abgleich des Auftrags“, also jede Behauptung im Auftrag als belegt, nicht in den Dateien oder widerspricht. Findet der Rechercheur nichts Belegtes, endet die Kette vor dem Songwriter.
3. **Songwriter `aporia-songwriter`** (neu, qwen3:14b, Temperatur 0.8). Er schreibt nur aus Dossierdaten. Abschnittsmarken sind `[verse]`, `[chorus]` usw.
4. **Prüfer `aporia-pruefer-gruendlich`** (32b). Er prüft streng Zeile für Zeile: Fakten nur aus Dossierdaten, jeden Punkt der Vermeide-Liste, Pflichtabschnitte und Pflichtbegriffe. Neu ist eine **deterministische Code-Prüfung der Vermeide-Liste** (`_vermeide_staemme`, `_vermeide_treffer`): Ein Verstoß macht aus BESTANDEN ein MÄNGEL. So bestätigt kein Modell seine Arbeit allein. Danach gibt es höchstens eine Nachbesserung durch den Songwriter.
5. **Komponist `aporia-komponist`** (neu, Temperatur 0.3). Er liefert JSON mit Stil (englische Tags), BPM, Länge von 60 bis 240 s, Lyrics und Arrangement-Tabelle. Werte außerhalb der Grenzen werden begrenzt. Ungültiges JSON ergibt M5 und genau einen zweiten Versuch.
6. **Musik & Sound.** Das vorhandene `musik_erzeugen` (ACE-Step) wird **nur nach BESTANDEN** aufgerufen. Das Werkzeugergebnis `(Player, Text)` wird ausgewertet.

### 1.2 Chatverlauf im Arbeitsgedächtnis

- `arbeitsgedaechtnis.chat_ablegen` und `chat_lesen` legen ab: `KI_Projekte\ArbeitsGedächnis\Chats\<chat_id>\verlauf.md` + `manifest.json`.
- Erfasst werden nur **neue** Chats, also solche mit genau einer Nutzernachricht beim ersten Ablegen. Alte Chats ergeben AG12.
- Geheimnisse (Datenfilter P02) werden nie abgelegt. Fällt der Filter aus, kommt AG13.
- Fehlercodes: AG11 ungültige ID, AG14 unbekannter Chat, AG15 zu groß.
- Der globale Filter `themen_router_filter.py` legt in inlet und outlet ab. `local:`-Chats werden übersprungen.
- Das Werkzeug `nexus_steuerung.chatverlauf_lesen` (Version 1.7.0, 21 Funktionen) lässt lokale Modelle **nur den eigenen Chat** nachlesen, auch abschnittsweise und mit Suche. Der Text bleibt damit nicht dauerhaft im Modellkontext.

## 2. Geänderte und neue Dateien

| Datei | Sicherung |
|---|---|
| `Agenten\aporia_team_pipe.py` (1.7, Song-Kette, Code-Prüfung, Grenzwerte) | `.vorAgentennetz.bak`, `.vorSongFix.bak` |
| `Agenten\auto_modell_pipe.py` (song_auftrag, universum_vorher) | `.vorAgentennetz.bak` |
| `Agenten\modellkatalog.json` (team.songwriter, team.komponist) | `.vorAgentennetz.bak` |
| `Assistenten\assistenten_einrichten.py` + neu `aporia-songwriter.md`, `aporia-komponist.md` | `.vorAgentennetz.bak` |
| `NEXUS\bedeutungen.json` (Feld `song`), `bedeutungen.py` (`entfernen`) | `.vorAgentennetz.bak` |
| `NEXUS\arbeitsgedaechtnis.py` (Chat-Ablage) | `.vorAgentennetz.bak` |
| `Agenten\themen_router_filter.py` (inlet/outlet-Ablage) | `.vorAgentennetz.bak` |
| `Agenten\nexus_steuerung_tool.py` (chatverlauf_lesen) + Installer | `.vorAgentennetz.bak` |
| Tests: `agentennetz_test.py` (S01–S25), `chat_arbeitsgedaechtnis_test.py` | `.vorSongFix.bak` |

## 3. Tests

- `agentennetz_test.py`: **47/47.** Darin Netz N01–N22 und Song S01–S25: Kette, Auftrag als Anweisung, Ausfälle, JSON-Grenzen, Hauptname aus der Titelzeile, „nichts Belegtes“, Vermeide-Code-Prüfung samt Grenzfällen, Tupel-Ergebnis des Werkzeugs.
- `chat_arbeitsgedaechtnis_test.py`: **24/24.** Darin nur neue Chats, Geheimnis, Filterausfall, Größe, ungültige ID, nur eigener Chat, nur lokale Modelle.
- Regression (Python aus `OpenWebUI\app\.venv`): universum_zugriff 32/32, universum_route 0 Fehler, arbeitsgedaechtnis 32/32, dateiwerkzeuge 19/19, b1_diagnoseweg 79/79, ap0406_0507 31/31, ap0604_0605 25/25, v0a_ram_schutz 6/6.
  - Ein Sammellauf mit der falschen Python zeigte 26/28 und 1. Mit der richtigen Python bestehen beide.
  - Schon vorher offen: `ap0403_aufnahme` (pyloudnorm fehlt), `v0a_entwicklungsuebergabe` (IndexError).

### Live-Läufe (API, Auftrag „SONGPRODUKTION – PYROKARIDEN: KREISLAUFSTILLSTAND“)

| Lauf | Ergebnis | Befund und Behebung |
|---|---|---|
| 1 (1264 s) | Prüfer UNGEPRÜFT, Komponist TimeoutError | Ursache war **kein** Prompt-Überlauf: Einzelmessung 8194 Token in 41 s. Die Agenten warteten auf die GPU, die ein anderer Auftrag belegte. Zweiter Fehler: Der Hauptname war das Ordnerwort „besonderheiten“, deshalb wurde das falsche Dossier gelesen. **Behoben** (Titelzeile, Routing-Namen). |
| 2 (276 s) | Alle vier Agenten erledigt, WAV erzeugt | Der Prüfer gab BESTANDEN trotz „Herz aus Asche“ und „ewigem Feuer“ (Vermeide-Liste). **Behoben** durch die Code-Prüfung. Die Tabelle zeigte fälschlich „Fehler“, weil das Werkzeug ein Tupel liefert. **Behoben.** |
| 3 (657 s) | Code-Prüfung findet Verstöße → Nachbesserung → Runde 2 weiter MÄNGEL → nicht vertont | Richtiges Verhalten: Ohne BESTANDEN wird nicht vertont. Die Prüfrunde 1 dauerte 457 s, weil wieder auf die GPU gewartet wurde (qwen3:14b und 32b wechseln sich auf 24 GB ab). |

## 4. Ehrliche Einschränkungen

- Die Code-Prüfung arbeitet mit Wortstämmen. „Nicht nur Feuer“ zählt als Treffer, auch wenn es verneint ist. „Wie Flammen“ wird nicht erkannt, weil das Wort nicht in der Liste steht.
- Der Prüfer (32b) neigt zu Lob und BESTANDEN. Die harten Grenzen setzt deshalb der Code.
- Laufzeit: Jeder Wechsel zwischen 14b und 32b lädt ein Modell neu. Wenn der Nutzer parallel arbeitet, verlängern sich die Zeiten stark.
- Die Vertonung ist ACE-Step allein. LMMS ist noch nicht beteiligt (siehe 6).

## 5. Nutzertest im Browser (offen)

- Den Songauftrag in „Automatisch“ senden.
- Einen neuen Chat anlegen und fragen: „was habe ich am Anfang geschrieben?“ (`chatverlauf_lesen`).

## 6. Nächste Bausteine (Nutzeraufträge 11.12. abends)

1. **Songserie:**
   - Ein Hintergrundauftrag erzeugt für jede APORIA-Spezies einen Song (68 Spezies).
   - Je Song ein Ordner `Musik_Pipeline\06_Ausgabe\APORIA_Songs\<Gruppe>\<Spezies> – <Titel>`.
   - Stopp, Fortsetzen und Stand per Chat.
   - Bis zu zwei Nachbesserungen. Danach lernt das System aus dem Fall, fragt den Nutzer und schlägt Lösungen vor.
   - Die **Bewertung des Nutzers** steuert das Lernen: Gutes wird automatisch dauerhaft gespeichert, Schlechtes wird überarbeitet oder ersetzt.
2. **LMMS + Generierung gemeinsam:**
   - Ein Stück entsteht aus KI-Generierung **und** LMMS-Komposition, nicht mehr entweder/oder.
   - Der Agent bekommt mehr LMMS-Wissen und eine genauere Steuerung, auch für starke Klangveränderungen.
