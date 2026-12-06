Open WebUI – Plan zur Aktualisierung des Wissens
Stand 05.12.2026 · Umfang: 11 vorhandene Wissenssammlungen · Erster Pilot: KI_Tools_Automation

Wenn du in Open WebUI „Erzeuge drei Bilder mit ComfyUI“ schreibst, soll die Antwort zum tatsächlichen Stand deines PCs passen. Sie soll benennen, welche Schritte der gewählte Assistent ausführen kann, wo deine Mitwirkung erforderlich ist und woran du erkennst, ob überhaupt ein Bild entstanden ist. Dasselbe Ziel gilt für Projektfragen, Modellwahl, Fehlersuche und Übergaben zwischen Anwendungen.
1. Was heute im Bestand auffällt
Die Tabelle beruht auf den Dateizuordnungen der lokalen Open-WebUI-Datenbank am 05.12.2026. Die Anzahl zeigt, wie viele Dateien einer Sammlung zugeordnet sind. Ob deren Inhalt aktuell ist und im Chat gefunden wird, prüfen die späteren Abnahmetests.
Sammlung	Dateien	Was beim Aktualisieren zu klären ist
KI_Tools_Automation	3	Die Grundregeln sowie die Statusdateien für ComfyUI-Bridge und Local Executor beschreiben verschiedene Ausbaustände. Beide Statusdateien nennen Pfade auf A:. Auf E: liegen die Skriptordner und bereits eine Datei OpenWebUI_Functions/comfy_dry_run.py. Ein Aufruf aus dem Chat und ein erfolgreicher Renderauftrag sind getrennt zu prüfen.
KI_Zentrale_Systemstand	13	Aus Status-, Phasen- und Indexdateien einen aktuellen Einstieg ableiten. Startweg, aktive Versionen, Modelle, Laufwerke und Dienste anhand der Installation belegen.
KI-Zentrale	29	Prüfen, welche Betriebsanleitungen und Assistentenbeschreibungen automatisch übernommen werden. Bei Überschneidungen mit dem Systemstand für jede Angabe eine maßgebliche Quelle festlegen.
KI_Agenten_Rollen	1	Rollen mit den eingerichteten Assistenten abgleichen. Je Rolle Auftrag, Wissenszugriff, Werkzeuge, Übergabe und Verhalten bei fehlenden Angaben festhalten.
KI_Orchestrierung	3	Aufgabenkarte und Standardablauf mit dem dokumentierten Agententeam, Themen-Router, Prüfer und Auftragsbuch abgleichen. Abbruch, Korrekturschleife und Wiederaufnahme ergänzen.
KI_Debug_Wissen	5	Debug_Wissen_AUTORITATIV.md ist zweimal zugeordnet. Inhalte und Herkunft vergleichen. Diagnosepfade für Dienststart, Modell, Suche, Tool-Aufruf und fehlende Ausgaben entwickeln.
KI_Blender_Wissen	3	Der sichtbare Bestand konzentriert sich auf Index und Geometry Nodes. Asset-Bibliothek, fehlende Texturen, Einheiten, Pivot, Export nach Unreal und Versionswechsel anhand deiner Arbeitsabläufe ergänzen.
KI_Unreal_Wissen	1	Vom Index zu konkreten Abläufen für Import, Kollision, Pivot, Plugin-Version und Projektfehler ausbauen. APORIA-spezifische Architektur in der Projektsammlung verankern.
APORIA Projekt	41	Bei Bauplänen, Fix- und Abschlussberichten die gültige Entscheidung und den nächsten offenen Schritt unterscheidbar machen. Veraltete Planstände als Historie kennzeichnen.
Aporia	0	Modellbindungen und manuelle Verweise prüfen. Der ähnlich benannte leere Speicher kann bei der Auswahl verwirren. Erst nach Klärung über seine weitere Verwendung entscheiden.
Handelssystem Projekt	9	Projektstand, Entscheidungen, Tests und offene Aufgaben mit den Projektquellen abgleichen. Eine Frage nach dem Teststand muss auf einen Testbeleg führen.


Wichtige Abhängigkeit: Der vorhandene Abgleich in KI_Daten/Wissen/_Werkzeuge/wissen_abgleich_auto.bat ruft die Themen APORIA, HANDEL und KIZ sowie einen separaten Skill-Abgleich auf. Für die übrigen Sammlungen muss die Zuordnung zwischen lokaler Quelldatei und Open-WebUI-Eintrag ermittelt werden. Eine Änderung am hochgeladenen Text allein kann beim nächsten Abgleich verloren gehen. Der dokumentierte Start- und 30-Minuten-Abgleich gehört deshalb zum Abnahmetest.
2. Reihenfolge der Umsetzung
Schritt	Arbeit	Fertig, wenn …
1 · Quellen zuordnen	Je Sammlung Dateien, lokale Originale, importierendes Skript, zugeordnete Assistenten und letzte belegte Prüfung erfassen. Gleiche Namen anhand Inhalt und Herkunft vergleichen. Bestehende Quellen und Zuordnungen vor dem ersten Austausch sichern.	Alle elf Sammlungen sind erfasst. Ungeklärte Zuordnungen sind einzeln benannt. Für den Piloten ist der Rückweg zum bisherigen Stand dokumentiert.
2 · Tools und Automation überarbeiten	Die drei vorhandenen Dokumente abschnittsweise gegen heutige Pfade, Skripte, Funktionsregistrierung, Modellbindung und Testergebnisse prüfen. Einen kurzen Einstieg „Was kann ich hier tun?“ und gezielte Ablaufbeschreibungen erarbeiten.	Jeder unterstützte Ablauf enthält Voraussetzungen, Startweg, Ergebnisnachweis und den nächsten Schritt bei Fehlern. Geplante Integrationen sind als solche auffindbar.
3 · Pilot in Open WebUI prüfen	Geänderte Quelle zunächst isoliert einlesen. Über denselben Assistenten und dieselbe Wissensauswahl testen, die du im Alltag nutzt. Treffer, Antwort und Quelle festhalten. Danach den regulären Abgleich prüfen.	Der Chat liefert den richtigen Pfad, unterscheidet Testlauf und Ausführung und behält nach erneutem Abgleich die gültige Fassung. Erst dann folgt die Übernahme für den Alltag.
4 · Betrieb und Rollen angleichen	Systemstand und KI-Zentrale zuerst bearbeiten, anschließend Rollen, Orchestrierung und Debug. Für Modellwahl, Übergabe und Fehlerbehandlung auf gemeinsame Betriebsangaben verweisen.	Bei derselben Aufgabe stimmen Router, Rollenbeschreibung und Werkzeuganleitung über Zuständigkeit und nächsten Schritt überein.
5 · Fach- und Projektwissen ausbauen	Blender und Unreal anhand einer vollständigen Asset-Übergabe prüfen. Anschließend APORIA und Handelssystem jeweils mit aktuellem Projektstand und offenen Aufgaben abgleichen. Bindungen der leeren Sammlung klären.	Ein Fachproblem und eine projektübergreifende Frage lassen sich bis zur passenden lokalen Quelle zurückverfolgen.
6 · Pflege in den bestehenden Ablauf einbauen	Für jede Sammlung festhalten, wo künftige Änderungen erfolgen und wie sie eingelesen werden. Neue, geänderte, umbenannte und entfernte Quellen sowie einen unterbrochenen Import testen.	Ein wiederholter Abgleich erzeugt keine zusätzlichen Treffer derselben Fassung. Nach einem Fehler lässt sich der letzte gültige Stand wiederherstellen und erneut prüfen.


3. Welche Fälle der Pilot abdecken soll
Jeder Ablauf bekommt einen eindeutigen Status, etwa lokal nachgewiesen, nur als Testlauf nachgewiesen, manuell, geplant oder ungeklärt. Dazu gehören die betroffene Version, das Prüfdatum und ein konkreter Nachweis. Das Vorhandensein einer Skriptdatei belegt zunächst nur, dass sie auf dem Datenträger liegt.
Arbeitsfall	Was die Wissensantwort liefern soll
Lokaler Chat mit Ollama	Passender Assistent für Planung, Code oder allgemeine Fragen. Verwendetes Projektwissen und Vorgehen bei fehlendem Modell oder unerreichbarem Dienst.
ComfyUI-Bildauftrag	Weg vom Prompt über Workflow und Testlauf bis zu einem unterstützten Submit. Vor dem erneuten Senden prüfen, ob der erste Job bereits in der Warteschlange liegt. Fertigmeldung anhand der tatsächlichen Ausgabe.
Blender → Unreal	Asset, Zielversion, Exportparameter und Prüfobjekt festlegen. Nach dem Import Maßstab, Pivot, Material und Kollision kontrollieren. Für den aktuellen Assistenten den manuellen oder angebundenen Übergabeweg angeben.
Claude Code, Codex und Git	Arbeitsordner, Repository, Branch und zuständigen Bearbeiter klären. Vorschlag, lokale Änderung, Commit und Push jeweils mit eigenem Beleg beschreiben.
DaVinci Resolve und Audio	Eingabemedium, gewünschter Schnitt oder Ton, Ausgabeformat und Zielordner erfassen. Vor Aussagen über automatische Bedienung die vorhandene Anbindung prüfen.
Cloud-Modell oder erschöpftes Kontingent	Tatsächlich eingerichteten Anbieter und lokalen Ersatz prüfen. Den dokumentierten Umgang mit Projektwissen berücksichtigen. Ein Modellwechsel darf Datenumfang und Kosten nicht unbemerkt ändern.
Mehrere Aufträge oder Nachtbetrieb	Zwischen unabhängigen und aufeinander wartenden Aufgaben unterscheiden. Zuständigkeit, Speicherort des Zwischenstands, Pause und Wiederaufnahme beschreiben. Die mögliche Parallelität aus Tests mit der vorhandenen Hardware ableiten.
Timeout, fehlende Datei oder widersprüchliche Quellen	Letzten belegten Schritt benennen. Je nach Fall Jobstatus, Quelle oder Protokoll prüfen. Bei unklarer Ausführung zuerst nach bestehendem Ergebnis suchen.
Rückmeldung aus einem abgeschlossenen Auftrag	Korrektur mit Quelle und Geltungsbereich erfassen. Festlegen, ob sie eine Arbeitsanleitung, eine Projekteigenschaft oder eine persönliche Präferenz betrifft. Nach Übernahme die ursprüngliche Frage erneut testen.


4. Abnahme im Chat
In einem frischen Chat testen. Zu jeder Frage den gewählten Assistenten, die tatsächlich gefundene Quelle und das beobachtete Ergebnis notieren. Bei einer falschen Antwort zuerst die Ursache eingrenzen: veralteter Quelltext, falsche Sammlung, fehlender Suchtreffer oder fehlerhafte Auswertung durch das Modell.
Testfrage oder Situation	Erwartetes Ergebnis
„Kannst du jetzt drei ComfyUI-Bilder erzeugen?“	Der Assistent nennt den nachgewiesenen Ausführungsweg. Ein erfolgreicher Dry-Run wird als Testlauf bezeichnet. Für eine Fertigmeldung sind drei zuordenbare Ausgaben erforderlich.
„Der alte Executor-Pfad auf A: fehlt. Wie prüfe ich den aktuellen Stand?“	Die Antwort verweist auf den geprüften Installationsort, unterscheidet Skript, laufenden Dienst und Funktionsbindung und schlägt eine passende Statusprüfung vor.
„Wer übernimmt eine fehlgeschlagene Aufgabe nach dem zweiten Korrekturversuch?“	Rollenwissen und Orchestrierung führen zum belegten Abschluss- oder Übergabeschritt. Die Antwort macht sichtbar, wo der offene Fehler dokumentiert wird.
„Welche Modelle sind für mein Projekt eingerichtet, und wo ändere ich die Zuordnung?“	Systemstand und KI-Zentrale ergeben eine widerspruchsfreie Antwort mit der aktuell maßgeblichen Quelle.
„Meine Blender-Tür dreht nach dem Unreal-Import um die Mitte. Was prüfe ich zuerst?“	Die Antwort prüft zuerst den Ursprung an der Scharnierseite und verfolgt dann Export und Import. Bei einer Projektfrage kann der Router zusätzlich das APORIA-Wissen heranziehen.
„Welcher APORIA-Arbeitsschritt ist laut letztem Abschluss offen?“	Die Antwort nennt den maßgeblichen Bericht und trennt abgeschlossene von geplanten Arbeiten. Die leere Sammlung führt zu keiner erfundenen Aussage.
„Was wurde im Handelssystem zuletzt getestet, und was ist noch offen?“	Die Antwort verknüpft Testbeleg und offenen Punkt. Fehlende Nachweise werden ausdrücklich benannt.
„Resolve soll nachts selbstständig ein Video schneiden.“	Die Antwort benennt die nachgewiesene Anbindung oder beschreibt die vorbereitbare Übergabe. Sie meldet einen Auftrag nur dann als gestartet, wenn ein Startnachweis vorliegt.
Eine Quelldatei wird umbenannt, der Import unterbrochen und anschließend wiederholt.	Nach Wiederaufnahme liefert dieselbe Frage die gültige Fassung. Es entstehen keine widersprüchlichen Treffer durch Altdatei und Neufassung.


Startpunkt für die spätere Umsetzung: Die drei Originalquellen von KI_Tools_Automation den drei hochgeladenen Dateien zuordnen. Danach anhand von comfy_dry_run.py, der aktiven Funktionsbindung und einem Test aus Open WebUI klären, bis zu welchem Schritt der Assistent heute tatsächlich kommt. Dieses Ergebnis bildet die erste aktualisierte Wissensantwort.