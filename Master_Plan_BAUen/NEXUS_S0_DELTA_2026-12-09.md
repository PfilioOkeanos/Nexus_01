# NEXUS S0 · Übergabedelta vom 9. Dezember 2026

**Status (aktualisiert 10.12.2026): V0a technisch weitgehend belegt, noch nicht abgenommen.** Der aktuelle Stand steht im letzten Abschnitt „KOL-F02 · V0a-Abschluss“. Ältere Abschnitte bleiben als Historie unverändert; dort genannte offene Punkte (T120, Live-Nachweis, Übergabe an NEXUS) sind durch spätere Abschnitte überholt.

*Ursprünglicher S0-Status vom 9.12.: TEILWEISE BESTÄTIGT. Lokaler Test mit persistentem Index erfolgreich. Übergabe an NEXUS und Abruf durch einen anderen berechtigten Benutzer waren offen.*

| Punkt | Befund |
|---|---|
| Untersuchte Komponenten | Wissensabgleich `main` und `sha` in `Wissen/_Werkzeuge/openwebui_wissen_einspielen.py`, Empfangsfunktion `_finden` in `Agenten/wissen_tool.py`, Chroma, Lernbuchgrenze und OpenWebUI-HTTP-Verfügbarkeit. |
| Ausgangszustand | Leere isolierte Chroma-Sammlung und gültiges leeres Sync-Manifest. Basis des Projektstands ist der Audit vom 8. Dezember, Commit `47644d3`. Der genau benannte Masterplan V3.2 war an den gezielt geprüften Ablageorten nicht auffindbar. Die Abschnitte 03.00 und 21.03–21.05 konnten daher nicht abgeglichen werden. |
| Basisrevision | R0 enthielt `S0-Farbe=bernstein`. Upload und Add wurden je einmal über den Testadapter aufgerufen. Die Empfangsfunktion las den exakten Text aus Chroma. Bestand 1. |
| Delta | R1 änderte den Wert auf `petrol`. Remove, Upload und Add wurden je einmal über den Testadapter aufgerufen. Der einzige verbliebene Treffer war R1. Bestand 1. |
| Identische Wiederholung | Der Hashvergleich übersprang die Datei. Null Schreibaufrufe und weiterhin genau ein Wissenseintrag. Der geprüfte Pfad startet keinen Lernauftrag. Die produktive Lernwarteschlange und mögliche Hintergrundauslöser waren außerhalb dieses Teiltests. |
| Isolierter Neustart | Ein separater Python-Prozess öffnete denselben Indexspeicher und rief R1 ohne erneuten Upload ab. Bestand 1. Anschließend wurde das temporäre Testverzeichnis bereinigt. |
| Prüfgrenze | Der Test führte bestehende Sync- und Empfangsfunktionen aus. Der HTTP-Transport und die Sammlungsauflösung liefen über einen Testadapter, Chroma speicherte und suchte tatsächlich mit einem festen Testvektor. Die OpenWebUI-Authentifizierung und ein zweiter berechtigter Benutzer wurden nicht geprüft. |
| Änderungen und Grund | Projektabdruck und Ist-Stand ergänzt. Dieses Delta liegt neben dem vollständigen bekannten Projektstand als lokale Übergabe für den späteren Import. |
| Offene Fehler und Blocker | Der lokale OpenWebUI-Health-Endpunkt auf Port 8080 verweigerte die Verbindung. Daher gab es keine reale Übermittlung des Berichts. Der frühere Auditbefund F01 zum fälschlich quittierten Remove-Fehler bleibt offen. Ein projektübergreifender Empfangsbeleg ist noch nicht nachgewiesen. |
| Kleinster nächster Schritt | Bei laufender OpenWebUI dieselbe Basisrevision und dasselbe Delta über die vorhandenen Wissensendpunkte in einer isolierten Testsammlung ablegen. Mit einem zweiten berechtigten Konto abrufen, die identische Wiederholung prüfen und die Sammlungs-ID sowie den belegten Abruf festhalten. Falls der Empfänger die Revision nicht eindeutig zuordnen und quittieren kann, genügt als kleinste Erweiterung ein Empfangsbeleg mit Projekt-ID, Revision und Wissenseintrag-ID am bestehenden Pfad. |

Zur Übergabe gehören der [aktualisierte Ist-Stand](NEXUS_IST_STAND_2026-12-08.md), der [Projektabdruck](NEXUS_SYSTEMABDRUCK_2026-12-08.json) und der [bisherige Architekturbericht](NEXUS_ARCHITEKTURAUDIT_2026-12-08.md). Ablage bedeutet zur Übergabe bereit. In NEXUS importiert und vom Empfänger abgerufen wurde das Paket bislang nicht.

## Nachtrag nach Freigabe der laufenden OpenWebUI

Maßgeblich ist NEXUS Masterplan V3.2 aus masterplanGemeinsames_lernen.md auf G:, Abschnitte 03.00, 21.03–21.05 und KOL-F01. Der frühere Hinweis zur fehlenden Planquelle ist damit überholt.

Die reale OpenWebUI nahm die synthetischen Testrevisionen über das vorhandene Sync-Skript in einer privaten temporären Wissenssammlung an. Die Retrieval-API lieferte für R0 genau einen korrekten Treffer (bernstein), für R1 genau einen korrekten Treffer (petrol). Die identische Wiederholung löste keine Upload-, Add- oder Remove-Aufrufe aus und lieferte weiterhin genau einen Treffer. Abruf erfolgte mit dem vorhandenen berechtigten API-Zugang. Die temporäre Sammlung wurde erfolgreich gelöscht. Eine Datei war beim anschließenden Aufräumen bereits nicht mehr vorhanden (404), die andere wurde erfolgreich gelöscht. Ein Dienstneustart war für diesen Live-Nachweis nicht erforderlich. Der frühere isolierte Neustartnachweis gilt weiter.

Die synthetische Testübergabe wurde übernommen und abgerufen. Der vollständige Bericht mit Delta bleibt lokal vorgemerkt. Der Dateiabgleich belegt Hash-Idempotenz bei erhaltenem Manifest. Für die automatisierte Übergabe gemäß 21.04–21.05 fehlen Nachweise zur Bindung von Übergabe-ID, Basisrevision, Inhalt und Zielreferenz, zur Wiederholung nach verlorenem Beleg und zum Abruf mit einer getrennten Rolle. Ein erfolgreicher Dateiabgleich belegt keinen Lernimport.

## KOL-F01 · Delta für V0a

| Arbeitspaket | Weiterverwenden | Entscheidende Lücke und kleinster Nachweis |
|---|---|---|
| AP01 · Stand und Entwicklungsnachweis | Bestehender Projektabdruck, Audit F01/F05 und Live-S0 | Dieser Nachtrag ergänzt die Belege. Übergabe NEXUS-S0-20261209-LIVE, Basis NEXUS-20261208-01, lokale Revision des bisherigen S0-Deltas. |
| AP02 · Zuständigkeiten | Projektdateien für den Quellstand, Auftragskern für Fachstatus, OpenWebUI Knowledge für Wissenszugriff, Chroma für Abruf, Lernbuch für Lernstatus | Einen realen Vertrag für Empfang und Übernahme nach 21.04 im vorhandenen Auftragsweg nachweisen. Audit F05 zeigt, warum der Fachstatus allein dafür ungeeignet ist. |
| AP03 · Wiederverwendung | Live getesteter Sync und Retrieval, bestehende Modell- und Rollenregister | Bestehende Datenfelder zuerst auf nutzbare Übergabe-ID und Referenz prüfen. Kleinste Ergänzung bei bestätigter Lücke ist ein Übernahmebeleg am bestehenden Pfad mit Basisrevision, Inhaltsfingerabdruck und Zielreferenz. |
| AP04 · Fehler und Pilotgrenzen | Isolierte Reproduktion von Audit F01 und F05 sowie vorhandene Lastmessung | Fehlschlag beim Entfernen und fehlendes Ergebnis müssen als offene Zustände erhalten bleiben. Der erfolgreiche Live-Test prüfte den Normalpfad. |
| AP05 · Pilotabnahme | Nachweise für fachlichen Abschluss, Wissensaufnahme und Lernstatus getrennt bewerten | Unabhängige Prüfung und isolierte V0a-Freigabe stehen aus. Nächster kleinster Prüffall ist ein vorhandener Übergabevertrag mit Wiederholung nach ausgebliebenem Beleg. |

KOL-F01 ist mit dem aktuellen Nachweisstand fortgeschrieben. KOL-F02/V0a wartet auf die Prüfung des Übergabevertrags und die Pilotabnahme.

## V0a · Vorbereitung und isolierter Komponentenpilot

**Ziel setzen und Abnahme planen.** Masterplan V3.2, 03.02 und AP06–AP10, verlangt den Weg vom belegten Fehler über einen automatisch erzeugten Kandidaten, unabhängige Prüfung und Freigabe bis zur Verwendung bei einem neuen Auftrag nach Neustart. Der reproduzierbare Einstieg ist nexus_v0a_pilot.py im bestehenden Projektverzeichnis.

**Verstehen, ordnen und strukturieren.** Der Auftrag bleibt im Auftragskern. Das Fehlerbuch erhält eine Fehlerreferenz, das Lernbuch den Kandidaten und Freigabestatus. Die bereits live geprüfte Knowledge-Synchronisation lässt sich für Wissensaufnahme verwenden. Der Auftragsschlüssel dedupliziert im Pilot den wiederholten Auftrag. Einen Übernahmebeleg für Projektbericht und Delta mit Revision und Inhaltsprüfung ersetzt er nicht. Der erste Lauf zeigte, dass der vorhandene Vertragsvalidator eine frei gewählte Testprojekt-ID ablehnt. Der Pilot verwendet deshalb die zulässige ID KIZ ausschließlich in einer temporären SQLite-Datenbank.

**Umsetzen und prüfen.** Ein JSON-String im Feld anzahl scheiterte am objektiven Validator, die Korrektur zur Ganzzahl bestand. Die Pilotsteuerung übergab die aus diesem Test formulierte Regel mit Fehlerreferenz an das echte Lernbuch. Vor Freigabe war sie nicht abrufbar. Die vorhandene Freigabefunktion verweigerte eine leere Bestätigung. Nach simulierter Testfreigabe und Prozesswechsel las der Verbraucher die Regel aus derselben temporären Datenbank. Die neue Eingabe 37 scheiterte ohne Regel als String. Mit der Regel bestand die deterministische Verarbeitung als Ganzzahl. Dieser Test prüft Bausteine und kontrollierte Anwendung. Automatische Regelbildung durch Reflexion oder Lehrer sowie Anwendung durch eine zweite authentifizierte Agentenrolle sind offen.

**Absichern, erhalten und lernen.** Die interne Lernbuchfunktion blendete den Eintrag bei fremder Projekt-ID und bei abweichender Rolle aus. Bei leerer Rolle und passender Projekt-ID lieferte sie den rollengebundenen Eintrag dennoch. Ursache ist die Bedingung für Rollenvergleich in korrekturen_fuer. Der Widerruf wirkte nachweislich. Der interne Test belegt keine Erreichbarkeit über eine externe Schnittstelle. Der Editor fordert ausdrücklich allgemeine Korrekturen ohne Projekt und Rolle an. Seine globalen Einträge sind bei einer späteren Korrektur als eigener Regressionstest zu erhalten.

**Nächster kleinster Änderungsschritt.** Im isolierten Pilot die Auswahl so korrigieren, dass ein rollengebundener Eintrag nur bei übereinstimmender Rolle erscheint. Danach gleiche, fremde und fehlende Rolle sowie globale Regeln und Widerruf erneut prüfen. Parallel den realen Zugangspfad auf eine vertrauenswürdige Projekt- und Rollenauflösung prüfen. Der Projektbericht samt Delta bleibt lokal vorgemerkt. Produktive Freigabe und vollständige V0a-Abnahme stehen aus.
Die vorgeschlagene Rollenprüfung wurde anschließend in einer temporären Kopie des Lernbuchs getestet. Der vollständige Komponentenpilot bestand. Fehlende und fremde Rollen erhielten keine rollengebundene Regel. Globale Regeln blieben beim rollenlosen Editor-Aufruf abrufbar. Der Widerruf wirkte weiterhin. Die Änderung ist als geprüfter Vorschlag dokumentiert und noch nicht produktiv übernommen.

## Zwischenbericht · V0a AP08–AP09 · Editorpfad und Freigabe

**Ziel und Planung.** Nach V3.2, 03.02 und AP08, soll der vorhandene Editor einen tatsächlich beobachteten Fehler in einen Lernkandidaten überführen. Wiederverwendet werden Editor, Fehlerbuch, Lernbuch und administrativer Bestätigungsdialog.

**Verstehen und umsetzen.** Ein isolierter Komponententest führte den vorhandenen Editor-Lernpfad und die unveränderte Freigabemethode mit temporärer SQLite-Datenbank aus. Ein Python-Prozess verwarf den JSON-String im Feld anzahl. Ein korrigierter Lauf mit Ganzzahl bestand. Der Editor erzeugte automatisch einen Lernvorschlag. Die Freigabemethode wies einen Benutzer ohne Adminrolle sowie eine abgelehnte Dialogbestätigung ab. Nach simulierter Adminbestätigung war die Regel über das Lernbuch für eine andere übergebene Rollen-ID abrufbar. Die Identität wurde im Test übergeben. Ein authentifizierter OpenWebUI-Dialog und eine zweite interaktive Sitzung sind noch nachzuweisen. Der erste Lauf meldete nach den funktionalen Prüfungen einen Windows-Dateisperrfehler beim Aufräumen, das Pilotverzeichnis wurde nach Prozessende bereinigt.

**Prüfen, verbessern und absichern.** Der Editor zeigte einen Kandidaten vor Freigabe über seine interne Fehlerhilfe als Beispiel an. Zusammen mit dem früheren Befund zum Abruf ohne Rollen-ID ergibt sich die Änderung in NEXUS_V0A_FREIGABEGRENZEN.patch. Die Korrektur nutzt für die Editorhilfe die vorhandene freigegebene Sicht des Lernbuchs und verlangt für rollengebundene Hinweise eine passende Rollen-ID. Die temporäre Kopie bestand die Prüfungen für zurückgehaltene Vorschläge, freigegebene globale Regeln, passende, abweichende und fehlende Rollen-ID sowie Widerruf. Der Patch ist zur unabhängigen Prüfung hinterlegt. Die produktive Registrierung der Editor-Tools und die produktive Lernkonfiguration wurden nicht geändert.

**Status und nächste Aktion.** Kandidatenerzeugung durch einen bestehenden NEXUS-Erzeuger ist im Komponententest bestätigt. Fachliche Prüfung des Pilotartefakts erfolgte deterministisch. Ausstehend sind ein unabhängiger Durchlauf, eine authentifizierte Freigabe, der Aufgabenlauf eines zweiten berechtigten Verbrauchers und die automatische Übernahme dieser Übergabe mit Revisionsbeleg. Der Editor erzeugt derzeit allgemeine Vorschläge und hält das Paar aus Fehler und Korrektur vorläufig im Prozessspeicher. Der Pilot kann daher weder projektbezogene Aufnahme noch Wiederaufnahme vor der Kandidatenerstellung bestätigen. Für den nächsten Lauf nur synthetische, freigabefähige Daten im isolierten Projekt verwenden. Der V0a-Stand bleibt teilweise bestätigt. Übergabe-ID NEXUS-V0A-20261209-EDITOR, lokal zur Übernahme vorgemerkt. Basisrevision des Projektberichts ist 9b541bf.

## Zwischenbericht · AP09 · Wiederaufnahme und erneute Patchprüfung

**Ziel und Planung.** Den Neustart vor der Kandidatenerzeugung prüfen und den bereits vorhandenen Freigabe-Patch gegen den aktuellen Quellstand erneut testen. Grundlage sind Masterplan V3.2, 03.04, AP09 und 21.05.

**Verstehen und prüfen.** Derselbe JSON-Pilot wurde mit dem bestehenden Editorpfad in drei getrennten Python-Prozessen und mit gemeinsamer temporärer SQLite-Datenbank ausgeführt. Nur der dritte Lauf führte Fehler und Korrektur im selben Prozess aus.

| Probe | Kandidaten | Beobachtung |
|---|---:|---|
| Prozess 1 · Fehler | 0 | Der Fehler wurde erfasst. |
| Prozess 2 · Nach Neustart korrigiert | 0 | Der korrekte Lauf wurde dem vorherigen Fehler nicht zugeordnet. |
| Kontrolllauf · Fehler und Korrektur im selben Prozess | 1 | Der bestehende Pfad erzeugte den Kandidaten. |

Der Editor korreliert Dateipfad, Fehlerzeile und vorherigen Inhalt über OFFEN im Prozessspeicher. Die gespeicherte Fehlerreferenz stellt diese Zuordnung nicht wieder her. Das ist der bestätigte Blocker für die Wiederaufnahme vor der Kandidatenerzeugung. Bereits gespeicherte Kandidaten waren im früheren Pilot nach einem Prozesswechsel abrufbar.

**Verbessern und absichern.** Der vorhandene Freigabe-Patch wurde in einer temporären Kopie des aktuellen Quellstands angewendet. Auf Windows benötigte die Kontextprüfung wegen der unterschiedlichen Zeilenenden die Git-Option für tolerante Leerraumprüfung. Der Funktionslauf bestätigte, dass Editorhilfe nur freigegebene Regeln liefert, globale Regeln weiterhin verfügbar bleiben, Rollen- und Projektgrenzen greifen und ein Widerruf wirksam ist. Die Testdaten wurden mit den temporären Verzeichnissen bereinigt.

**Kleinste nächste Änderung.** Im vorhandenen Auftragsweg einen wiederaufnehmbaren Bezug von Fehler-ID und freigegebener Arbeitskopie zur Korrektur speichern. Vor Kandidatenanlage die Basisrevision, aktuelle Berechtigung und Validatorbelege prüfen. Wiederholungen anhand derselben Fehler- und Korrekturreferenz erkennen. Der vorgeschlagene Nachweis umfasst Neustart zwischen Fehler und Korrektur, zweimalige Zustellung, Verwechslung zweier Projekte und widerrufenen Zugriff. Eine neue Datenbank oder Speicherung ungeprüfter Quelltexte wurde für diesen Schritt nicht angesetzt.

**Übergabestatus.** NEXUS-V0A-20261209-RESTART, Basis 9b541bf, lokal vorgemerkt. V0a bleibt teilweise bestätigt. Die Änderung zur Wiederaufnahme ist entworfen. Produktive Freigabe, unabhängige Abnahme und der authentifizierte zweite Verbraucher sind weiterhin offen.

## Zwischenbericht · AP09 · Dauerhafter Fehlerbezug im V0a-Pilot

**Ziel, Planung und Struktur.** Der erweiterte Pilot nutzt den bestehenden Auftrags-Checkpoint für Fehlerbuch-ID, Referenz auf eine isolierte Arbeitskopie und SHA-256 der fehlerhaften Basisrevision. Das Lernbuch speichert die Herkunft aus Auftrag, Fehler und korrigierter Revision. Diese Herkunft dient im seriellen Pilot als Empfangsreferenz. Es gibt keine zusätzliche Datenbank.

**Umsetzung und Prüfung.** Prozess 1 validierte die fehlerhafte JSON-Datei und schrieb die Belege in den dauerhaft gespeicherten Auftrag. Prozess 2 lud Auftrag und Referenzen aus derselben temporären Datenbank, prüfte die Basis und validierte die korrigierte Datei. Zwei identische Zustellungen lieferten dieselbe Kandidaten-ID. Das Lernbuch enthielt genau einen Vorschlag. Prozess 3 las die nach simulierter Freigabe gespeicherte Regel, wendete sie auf eine neue Eingabe an und prüfte den Widerruf. Alle drei Prozesse liefen erfolgreich. Die temporären Daten wurden bereinigt.

**Grenzen und nächster Schritt.** Der Pilot verwendet feste Testidentitäten. Die Produktionsintegration muss aktuelle Berechtigungen aus dem authentifizierten Auftragskontext beziehen und die Deduplizierung atomar machen. Der serielle Herkunftsabgleich ist kein Nachweis für konkurrierende Zustellung. Die produktive Editorfunktion verwendet weiterhin ihren flüchtigen Fehlerzustand. Der frühere Befund zum Abruf ohne Rollen-ID bleibt im unveränderten Bestand sichtbar und ist durch den vorbereiteten Patch gesondert abgesichert.

**Übergabe.** NEXUS-V0A-20261209-CHECKPOINT, Basis 9b541bf, lokal vorgemerkt. Nächster Abnahmeschritt ist die Integration am tatsächlichen Editor-Auftrag mit authentifizierter Rolle und atomarer Wiederholung, anschließend unabhängiger Durchlauf.

## Zwischenbericht · AP09 / T118 · Gleichzeitige Zustellung

**Ziel und Umsetzung.** Im bestehenden Lernbuch eine optionale, stabile Übergabe-ID prüfen. Der Entwurf verwendet die vorhandene SQLite-Tabelle und das Feld herkunft. Eine unmittelbare SQLite-Schreibtransaktion sperrt die Prüfung und Kandidatenanlage gemeinsam. Gleiche ID und gleicher Inhalt geben die bestehende Kandidaten-ID zurück. Gleiche ID und geänderter Inhalt ergeben einen Konflikt. Der bisherige Aufruf bleibt ohne Übergabe-ID verfügbar.

**Prüfergebnis.** Sechs getrennte Python-Prozesse starteten über eine gemeinsame Testschranke und übermittelten dieselbe Korrektur an eine temporäre Kopie des Lernbuchs. Alle erhielten dieselbe Kandidaten-ID. Die Datenbank enthielt einen Kandidaten. Eine erneute Zustellung nach simulierter Freigabe gab ebenfalls dieselbe ID zurück. Abweichender Inhalt mit derselben ID wurde abgewiesen. Die temporären Daten wurden bereinigt.

**Einordnung und nächste Aktion.** T118 ist für die Kandidatenanlage teilweise nachgewiesen. Die neue Schnittstelle ist als NEXUS_V0A_ATOMARE_UEBERGABE.patch abgelegt. Für die Abnahme fehlt der Aufruf durch den tatsächlichen Editor-Auftrag mit serverseitig bestimmter Projekt- und Rollenidentität und dauerhaftem Übernahmebeleg. Der Konflikttest umfasst die Lernbuchoperation. Berichtimport, Einbettung und Wiederanlauf während der Indexierung sind noch offen. Übergabe NEXUS-V0A-20261209-ATOMIC, Basis 9b541bf, lokal vorgemerkt.

## Zwischenbericht · AP08/AP09 · Integrierter Lernbuch- und Auftragsnachweis

**Ziel und Umsetzung.** Der vorhandene Pilot wendet jetzt beide geprüften Patches auf eine temporäre Kopie des aktuellen NEXUS-Quellstands an. Die serielle Abfrage des Lernbuchs vor der Kandidatenanlage wurde durch den atomaren Aufruf mit stabiler Übergabe-ID ersetzt. Die ID bindet Auftrag und Fehler. Der Validatornachweis enthält die Prüfsumme der Korrektur. Der vorhandene Auftrags-Checkpoint führt Übergabeinhalt und Kandidaten-ID als Übernahmebeleg. Der Status des Fachauftrags wird dabei nicht als fachlich abgeschlossen gesetzt.

**Geprüft.** Drei getrennte Prozesse führten Fehlererfassung, Wiederaufnahme mit Kandidatenanlage, simulierte Freigabe und Folgeauftrag aus. Der dritte Prozess las den Übernahmebeleg aus SQLite. Die identische Übergabe ergab dieselbe freigegebene Kandidaten-ID. Ein geänderter Nachweis mit derselben ID wurde abgewiesen. Die neue Eingabe bestand den Validator mit Lernregel. Abruf aus einem fremden Projekt, mit abweichender Rolle und ohne Rolle blieb leer. Nach Widerruf war die Regel auch für die berechtigte Rolle nicht mehr abrufbar.

**Abnahme und Restarbeit.** Projekt und Rollen wurden im Pilot vorgegeben. Der tatsächliche Editor prüft die Benutzerbestätigung vor Ausführung und übergibt bisher nur Projektnamen, Datei, Laufresultat und Modell-ID an seine Lernfunktion. Nächste Integration ist die Bindung an einen serverseitig bestimmten Auftrag und dessen Projekt- und Rollenidentität. Außerdem ist die Wiederaufnahme bei einem Ausfall zwischen Kandidatenanlage und Schreiben des Übernahmebelegs gesondert abzunehmen. Freigabe über OpenWebUI, zweiter authentifizierter Verbraucher und automatischer Projektberichtimport bleiben offen. Übergabe NEXUS-V0A-20261209-INTEGRATED, Basis 9b541bf, lokal vorgemerkt.

## Zwischenbericht · AP09 / T118 · Abbruch vor dem Übernahmebeleg

**Ziel und Durchführung.** Der erweiterte Pilot beendet den zweiten Kindprozess gezielt mit Exitcode 73, nachdem das Lernbuch den Kandidaten dauerhaft gespeichert hat und bevor der Auftrags-Checkpoint für den Übernahmebeleg geschrieben wird. Der Prozess für die Wiederaufnahme prüft, dass nur der ursprüngliche Fehler-Checkpoint vorhanden ist, und übermittelt dieselbe validierte Korrektur erneut.

**Ergebnis.** Die wiederholte Übermittlung lieferte denselben Kandidaten mit Status bereits uebernommen. Das Lernbuch enthielt weiterhin einen einzigen Vorschlag. Der neue Prozess schrieb den fehlenden Übernahmebeleg und prüfte anschließend die simulierte Freigabe. Ein weiterer Prozess las den Beleg, prüfte Wiederholung und Inhaltskonflikt, verwendete die Regel für eine neue Eingabe und bestätigte den Widerruf. Alle vier erwarteten Prozessausgänge wurden geprüft. Der Pilot arbeitet mit temporärer SQLite-Datenbank und den beiden vorbereiteten Patches.

**Nächste Abnahmegrenze.** Die laufende OpenWebUI enthält den Editor und genau ein eingerichtetes Konto mit Adminrolle. Der Editor fordert für die Ausführung derzeit Adminrechte und verwendet die Modell-ID als Rollenparameter. Eine zweite Agentenrolle unter demselben Konto ist vom Test mit einem getrennten berechtigten Konto zu unterscheiden. Für den realen Zugriffspfad muss der Editor den bereits freigegebenen Lauf mit einer serverseitig bestimmten Auftrags-ID, Projektzuordnung und Rolle verknüpfen. Der Funktionsnachweis des Piloten allein prüft diese Bindung nicht. Der nächste Live-Durchlauf braucht einen isolierten Editor-Arbeitsbereich und eine echte Bestätigung im OpenWebUI-Dialog.

**Übergabe.** NEXUS-V0A-20261209-RECOVERY, Basis 9b541bf, lokal vorgemerkt. Der Teilfall Verlust des Übernahmebelegs ist bestanden. Vollständiges T118, Projektberichtimport und V0a-Live-Abnahme bleiben offen.

## Zwischenbericht · Live-Abnahme AP07/AP10

**Bestätigt.** OpenWebUI meldete HTTP 200 am Health-Endpunkt. Knowledge- und Tool-Listen antworteten ohne Zugang mit 401 und mit dem vorhandenen berechtigten Zugang mit 200. Der vorhandene Wissensadapter übermittelte Kopien des aktuellen Ist-Stands und Deltas in eine private temporäre Sammlung. Beide Dokumente wurden anhand ihrer jeweiligen Testmarkierung über die reguläre Retrieval-API tatsächlich wiedergefunden. Die Sammlung wurde erfolgreich gelöscht und die Uploads wurden bereinigt. Dies belegt die Live-Übertragung und den Abruf beider Berichte über den vorhandenen Adapter. Die automatische Auslösung nach Fachabschluss und der dauerhafte Übernahmebeleg sind damit noch nicht belegt.

**Blocker für AP10.** Der registrierte Editor stimmt im AST mit der installierten Quelldatei überein. Beide verwenden für Fehler und Korrektur weiterhin OFFEN im Prozessspeicher. Die atomare Übergabe aus dem Pilot ist im laufenden Lernbuch nicht vorhanden. Es existiert nur ein Administratorkonto. Daher fehlen der laufende Editor-Auftrag mit dauerhaftem Übergabevertrag, die echte Freigabe und der Abruf durch einen zweiten authentifizierten Empfänger.

**Fortsetzung nach V3.2.** Zuerst den Editor-Auftrag an den geprüften Checkpoint und die atomare Lernbuchübergabe anbinden. Dann die Rücknahme der Installation und die negative Zugriffsprüfung mit einer isolierten Testidentität prüfen. AP10 bleibt offen. Die nachfolgenden Phasen setzen laut Masterplan die bestätigte Foundation voraus. Übergabe NEXUS-V0A-LIVE-REPORT, Basis 9b541bf, Live-Abruf bestätigt und Prüfbericht lokal fortgeschrieben.

## Zwischenbericht · AP09 · Bestehende Editoraufrufe und Übergabe-IDs

Der Kompatibilitätstest prüft die alte und neue Kandidatenanlage am selben Fehlermuster. Der bisherige Editoraufruf bündelt weiterhin eigene Vorschläge. Er verändert jetzt keinen Kandidaten, der an einen V0a-Übernahmebeleg gebunden ist. Wiederholung über die V0a-ID lieferte dieselbe ID und ließ die Kandidatenzahl unverändert. Anschließend bestand der vollständige isolierte Vier-Prozess-Pilot erneut, einschließlich Abbruch vor dem Beleg, Wiederaufnahme und Widerruf.

Veröffentlichungsstand: Zwischenberichte, beide geprüften Patches und wiederholbarer Pilot. Übergabe NEXUS-V0A-20261209-COMPAT, Basis 9b541bf. Die Patches liegen zur Integration vor. Das installierte Editor-Tool besitzt weiterhin keinen autoritativen Auftragsbezug für seinen Lernhook. Der nächste Live-AP verlangt diese Bindung und danach einen echten Bestätigungsdialog sowie einen zweiten authentifizierten Empfänger.

## Abschlussauftrag V0a · Integrationsprüfung und Korrekturen F01/F05

Der unabhängige Abgleich bestätigte die Anwendbarkeit der beiden früheren Patches und die Übereinstimmung des registrierten Editors mit der installierten Datei. Im bestehenden Editor ist der Projektname ein Eingabewert, der auf einen freigegebenen Ordner aufgelöst wird. Er ist noch keine kanonische Projekt-ID des Auftragsvertrags. Die Modell-ID ist noch keine an den authentifizierten Auftrag gebundene Rollenidentität. Der produktive Auftragsbestand war bei der lesenden Prüfung leer. OpenWebUI hatte ein Konto.

**Integrationsentscheidung.** Die bereits freigegebene Arbeitskopie serverseitig einer kanonischen Projekt-ID zuordnen und die Rolle am bestehenden Auftrag mit aktueller Freigabe prüfen. Der Auftragskern hält Fehlercheckpoint und Übernahmebeleg. Das Lernbuch verantwortet Kandidat und Freigabe. Knowledge und Chroma verantworten Abrufbarkeit. Validator und unabhängige Prüfung müssen vor Freigabe konkrete Ergebnisreferenzen prüfen. Die unabhängige Prüfung fand zusätzlich konkurrierende Read-Modify-Write-Pfade bei Checkpoints und Freigabe. Checkpoints brauchen eine atomare Aktualisierung, Freigabe einen bedingten Statuswechsel. Eine Änderung der Python-Datei allein aktualisiert keine gespeicherte OpenWebUI-Toolregistrierung.

**F01.** Der vorbereitete Patch meldet fehlgeschlagenes Entfernen als Fehler, erhält die Datei-ID und unterbindet nach einem fehlerhaften Abgleich die automatische Neuindexierung aus dem Selbsttest. Im isolierten Test lieferten fehlgeschlagene Löschung und fehlgeschlagener Austausch jeweils Exitcode 1, ließen die alte ID im Manifest und starteten keinen Upload. Vollständig wiederaufnehmbare Aktualisierung bei Ausfall nach erfolgreichem Remove bleibt separat zu prüfen.

**F05.** Der vorbereitete Patch reicht Erfolg nur bei positivem Prüfurteil und gespeichertem Auftragsbuch weiter. Isoliert geprüft wurden positives Urteil mit Referenz, Mängel mit Referenz und positives Urteil ohne Referenz. Nur der erste Fall meldete Erfolg. Ein Auftragsbuch ist ein Protokoll und ersetzt die objektive fachliche Artefaktprüfung nicht.

**Status und Rückrollweg.** Die Änderungen liegen als NEXUS_V0A_F01.patch und NEXUS_V0A_F05.patch zur Prüfung vor. Im laufenden System wurden sie noch nicht eingespielt. Vor produktiver Integration Quellversion und gespeicherte Tool- und Pipe-Registrierung sichern und dieselbe Version im Rückrollfall wiederherstellen. F04 bleibt für den rollenbezogenen Lernpfad offen. Der nächste vollständige Schritt ist der serverseitig gebundene Editor-Auftrag mit atomarem Checkpoint, Validatorbeleg und echter Freigabe. V0a ist teilweise bestätigt. Übergabe NEXUS-V0A-20261209-CLOSURE, Basis 5f154b4, zur Übernahme vorgemerkt.

## Integration in die laufende OpenWebUI · autorisierter Rollout

**Sicherung und Rollout.** Vor dem Rollout wurden konsistente lokale SQLite-Sicherungen von OpenWebUI und NEXUS erstellt und mit quick_check geprüft. Die vier betroffenen Quelldateien und die beiden registrierten Modulversionen liegen in derselben lokalen Sicherung. Auf diesen Stand lassen sich die Module über die Update-API und die Quelldateien zurücksetzen. Die Sicherung enthält private Betriebsdaten und bleibt lokal.

**Installiert und verifiziert.** F01, F05, Freigabegrenzen und atomare Lernübergabe wurden auf die installierten Dateien angewendet. Der registrierte Editor und die registrierte Team-Pipe wurden über die OpenWebUI-Update-API neu geladen. Die anschließend aus der laufenden WebUI gelesenen Codefassungen stimmen im Syntaxbaum mit den installierten Dateien überein. Das bestätigt die aktive Registrierung. Die fachlichen Negativfälle stammen aus den isolierten Regressionen.

**Konkurrenzschutz.** Auftragsstatus samt Checkpoints und Lernstatus-Übergänge wurden gegen konkurrierendes Lesen und Schreiben abgesichert. Im isolierten Test blieben alle 24 parallel gespeicherten Checkpoints erhalten. Von zwei konkurrierenden Übergängen Freigeben und Ablehnen konnte genau einer den Vorschlag verändern. Dieselben geprüften Quelldateien wurden anschließend installiert und die unmittelbar vorherigen Fassungen separat gesichert.

**Zweite Testidentität.** Ein separates Konto mit Benutzerrolle meldete sich erfolgreich an. Die laufende OpenWebUI verweigerte diesem Konto die Anlage weiterer Konten und das Ändern der Team-Pipe. Das Konto erhielt keine administrativen Freigaben. Der Nachweis eines berechtigten Lernabrufs mit diesem Konto steht aus.

**Nächster Integrationstest.** Der registrierte Editor muss den Lernvorgang noch mit einem serverseitig bestimmten Auftrag und der autorisierten Projekt-/Rollenidentität verbinden. Danach kann er den Kandidaten aus dem tatsächlichen Lauf erzeugen und einen echten Freigabedialog anzeigen. Bis ein solcher Kandidat bereitsteht, ist keine persönliche Freigabe anzufordern. V0a bleibt teilweise abgenommen. Automatischer Berichtimport und zweiter authentifizierter Lernabruf bleiben offen. Übergabe NEXUS-V0A-20261209-ROLLOUT, Basis 8becce7, zur Übernahme vorgemerkt.

## Produktive Integration · Knowledge-Wiederaufnahme nach bestätigtem Remove

Die installierte Synchronisation speichert die bestätigte Entfernung einer alten Revision jetzt vor dem nächsten Upload im bestehenden Manifest. Manifeständerungen ersetzen die Datei atomar. Die vorige Quelldatei ist lokal gesichert. Rückrollweg ist die Wiederherstellung dieser Quelldatei nach Abgleich des aktuellen Manifests mit Knowledge.

**Live geprüft.** In einer privaten temporären OpenWebUI-Sammlung wurde die alte Revision real entfernt. Danach wurde der Upload gezielt unterbrochen. Der nächste Abgleich lud die neue Revision einmal hoch, und eine identische Wiederholung ließ den Eintrag unverändert. Die reguläre Retrieval-API lieferte genau einen Treffer mit der neuen Revision. Die Testsammlung wurde bereinigt. Der gezielte Fehler lag nach bestätigtem Remove und gespeichertem Manifest. Antwortverlust während Remove oder nach Add, konkurrierende Autoren, veraltete Basisrevision und ein automatischer Übernahmebeleg sind noch offen.

**Editor und Freigabe.** Der produktive Editor verwendet weiterhin einen flüchtigen Fehlerbezug. Sein Ordnerresolver prüft den Dateizugriff. Er bindet den Lauf bisher nicht an einen serverseitig bestimmten kanonischen Auftrag. Es wurde deshalb kein neuer Lernkandidat zur persönlichen Freigabe vorgelegt. Nächster Gate ist die Editor-Bindung mit unabhängigem Validatornachweis. V0a bleibt teilweise abgenommen. Übergabe NEXUS-V0A-20261209-KNOWLEDGE-RECOVERY, Basis 30091c0.

## Priorität Editor · authentifizierter Auftragskontext

Der OpenWebUI-Server filtert Modellargumente anhand des Tool-Schemas. Interne Parameter werden aus der Serveranfrage ergänzt. __user__ stammt vom authentifizierten Benutzer. __model__ bezeichnet das gewählte Profil. Der bestehende Editor prüft Adminrecht und Pfadfreigabe, übergibt an den alten Lernhook aber nur Projektname, Arbeitsdatei, Ausführungsausgabe und Modell-ID. Dadurch fehlen Benutzerbindung, kanonische Projekt-ID und Auftrag.

Der neue Editor-Patch bindet den synthetischen JSON-Typvalidator an einen serverseitig konfigurierten Einzelfall mit exaktem Pfad, Benutzer, Modellprofil, Agentenrolle und kanonischer Projekt-ID. Auftrag und Fehlerbezug bleiben in den bestehenden Tabellen. Der isolierte Komponententest mit echten Auftrags-, Fehler- und Lernbuchmodulen erzeugte nach einem Prozesswechsel automatisch einen Kandidaten. Ein identischer dritter Lauf lieferte dieselbe ID. Ein anderes Profil, fehlendes Adminrecht und eine fremde Arbeitsdatei wurden als Lernkontext abgelehnt. Projektzuordnung und Rechteentscheid wurden im Test vorgegeben.

Die unabhängige Prüfung identifizierte Rennen bei der ersten Anlage und bei Übernahmebelegen sowie ein Wiederanlaufproblem zwischen Fehlerbuch und Checkpoint. Der Entwurf wurde daraufhin um atomare Checkpoints, Wiederfinden eines bereits gespeicherten Fehlers und erneutes Lesen nach einem konkurrierenden Auftragseintrag ergänzt. Diese Revision erhielt eine Syntax- und Patchkontextprüfung. Eine erneute unabhängige Funktionsprüfung steht aus.

Produktiver Rollout bleibt offen. Der effektive Rollenvertrag muss Werkzeugberechtigung und erneute Freigabe am kanonischen Kontext belegen. Außerdem muss der administrative Freigabepfad vor einer Bestätigung den unabhängigen Prüfbeleg für den Kandidaten erzwingen. Es gibt keinen produktiven Kandidaten zur Freigabe. AC-Übergabe NEXUS-V0A-20261209-EDITOR-CONTEXT, Basis 02506b4.

## Architekturprüfung ab 90074dd · Auftrag vor Werkzeugausführung

Der bisherige Editor-Patch ist ein Pilot. Er erzeugt den Auftrag im Lernhook nach dem Lauf, bindet eine einzelne Datei an ein festes JSON-Schema und ersetzt die allgemeine Fehlerhilfe. Mehrere Aufträge derselben Benutzer-/Dateikombination sind damit nicht zuverlässig unterscheidbar. Ein Hash vor und nach Ausführung erkennt keine zwischenzeitlich ausgetauschte und zurückgetauschte Datei. Die direkte Checkpoint-SQL-Operation im Tool dupliziert Zuständigkeit des Auftragskerns. Dieser Entwurf wurde nicht produktiv aktiviert.

Die installierte Funktion auftraege.anlegen wurde nach Sicherung aktualisiert. Suche nach vorhandenem Schlüssel und Anlage liegen nun in derselben SQLite-Schreibtransaktion. Acht gleichzeitig gestartete Prozesse mit gleichem Schlüssel erhielten in der isolierten Prüfung dieselbe Auftrags-ID. Der Schlüssel dient der Wiederaufnahme und ist kein Berechtigungsnachweis. Die vorherige Quelldatei ist lokal gesichert.

**Erforderlicher Ablauf.** Vor dem Werkzeugaufruf authentifizierten Benutzer und serverseitig bestimmtes Rollenprofil auflösen. Das Rollenregister muss die konkrete Werkzeugoperation zulassen. Der Arbeitsbereich muss über eine autoritative Zuordnung im Projekt auflösbar sein. Auftrag vor Ausführung anlegen oder laden und bei Wiederaufnahme alle Berechtigungen erneut prüfen. Pro Ausführung eine eigene Referenz und die ausgeführte Artefaktrevision erfassen. Validator-ID und Version stammen aus dem Auftragsvertrag. Ein unabhängiger Prüfer muss sein Ergebnis an Kandidateninhalt und Artefaktrevision binden. Erst bei übereinstimmendem Beleg darf die Lernbuch-Freigabe wirksam werden. Allgemeine Editorhilfe und dokumentierte Fachvalidatoren sollen erhalten bleiben.

**Offener Live-Nachweis.** Der operative Bestand enthält keine aktiven Aufträge, keine Rolle mit code_editor und keine Vorabfreigabe. Die vorhandene Richtlinie prüft Risikostufen; sie liefert kein allgemeines rollenbezogenes Werkzeuggrant. Der registrierte Editor reicht diese Identitäten bisher nicht vor _lauf an den Auftragskern. Der angeforderte unabhängige Review des neuen Plans wurde durch das Nutzungslimit der Prüfinstanz unterbrochen. Der vorherige Review gilt für den alten Pilotpatch. Der aktuelle Stand enthält keinen neuen produktiven Kandidaten und keine ausstehende persönliche Freigabe.

## V0a · Erster Lernkandidat im laufenden Auftragskern

Masterplan 03.01/03.02 erlaubt den Auftragskern als Erzeuger und eine zweite berechtigte Rolle mit demselben lokalen Modell. Der allgemeine Editor bleibt ein eigener Integrationsauftrag. Der synthetische KIZ-Test legte den Auftrag vor der R1-Validierung an. Die operative Richtlinie erlaubte die Aktion. Der bestehende Auftragsvalidator wies den numerischen Wert für ziel ab. Fehlerbuch und Checkpoint hielten Fehler und Revision fest. Ein neuer Prüfprozess las den Auftrag, validierte die korrigierte Zeichenkette und erzeugte automatisch einen offenen L1-Kandidaten für KIZ und aporia-coder. Dieselbe Übergabe lieferte dieselbe Kandidaten-ID. Vor Freigabe war die Regel im normalen Lernbuchabruf verborgen.

Die erste lokale Modellprüfung verwechselte die Ablehnung der Zahl mit deren Annahme. Der getrennte Prüfaufruf mit eindeutigem Negativ- und Positivbefund bestätigte die Regel anhand des Schemas. Ein deterministischer Abgleich bestätigte Typ, Mindestlänge, Kandidateninhalt und korrigierte Revision. Der Prüfbeleg ist mit Inhaltsfingerabdruck und Revision im Auftrag gespeichert. Eine administrative Freigabe wurde nicht ausgeführt. Der reguläre OpenWebUI-Dialog und die Anwendung durch die zweite Rolle sind die verbleibenden Abnahmeschritte. Der Testprozess wurde neu gestartet. Ein Neustart des gesamten Dienstes sowie die spätere Anwendung stehen aus.

## V0a · Erster vollständiger Lerntransfer

Kandidat 4 ist im produktiven Lernbuch freigegeben. Projekt KIZ und Rolle aporia-coder stimmen mit den erwarteten Grenzen überein. Der Inhaltsfingerabdruck stimmt mit dem gespeicherten PASS-Prüfbeleg überein. Fremdes Projekt, abweichende Rolle und fehlende Rolle erhielten die Regel nicht. Der administrative Editor-Dialog und seine Erfolgsmeldung wurden auf den tatsächlichen Geltungsbereich umgestellt und die aktive Registrierung wurde geprüft.

Vor dem kontrollierten Neustart waren die laufenden OpenWebUI-Tasks und aktiven NEXUS-Aufträge leer. Beide Datenbanken wurden mit SQLite gesichert und geprüft. Der OpenWebUI-Prozess wurde über den vorhandenen Starter ersetzt. Danach war der Kandidat über die Lernbuch-Anbindung der registrierten APORIA-Team-Pipe abrufbar. Docker und Ollama waren für diese Persistenzprobe weiter verfügbar.

Der kontrollierte Vergleich verwendete zwei frische authentifizierte Modellanfragen an das existierende APORIA-Coder-Profil über die Agentenfunktion der registrierten Pipe. Der Testprompt enthielt nur die Daten für das neue Ticket 73628. In der Baseline lieferte das Modell ziel als Zahl und der Auftragsvalidator meldete ziel: kein Text. Im zweiten Lauf rief der bestehende Lernbuchpfad Kandidat 4 für KIZ und aporia-coder ab und ergänzte dessen Hinweis. Das Modell lieferte ziel als Zeichenkette, der Auftragsvalidator meldete keine Fehler. Die Laufzeiten lagen bei 14,18 und 4,14 Sekunden. Diese zwei Einzelmessungen vergleichen die fachlichen Ergebnisse.

Damit ist der kleinste V0a-Lernkreislauf aus Masterplan V3.2, 03.01/03.02, einmal am laufenden System nachgewiesen. Die Transferprobe rief die beiden vorhandenen Teilfunktionen der Pipe auf. Die interaktive Gesamt-Pipe, die allgemeine Editor-Anbindung und die vollständige Abnahme des automatischen Berichtimports sind getrennte verbleibende Punkte.

### Berichtimport mit Übernahmebeleg

Die veröffentlichte Berichtsrevision 7259cb1 wurde über die vorhandene Wissens-API in eine private Sammlung importiert. Die reguläre Suche fand das neue Transferticket. Im bestehenden KIZ-Auftag A-db9b6fabb59a speichert der Checkpoint den bestätigten Abruf, die Übergabe-ID, die Basis- und Zielrevision, den SHA-256 des Git-Inhalts und die Zielreferenzen. Ein separater Prozess las den Beleg und verifizierte den Fingerabdruck erneut. Der Lauf wurde gezielt gestartet. Eine automatische Auslösung bei jedem abgeschlossenen Fachauftrag sowie die Abnahme bei verlorenen API-Antworten und konkurrierenden Importen stehen noch aus.

## V0a · Abnahmeprüfung AP06–AP10 ab 4a09667

Der erste interne Lerntransfer nach Neustart bleibt bestätigt. Für Kandidaten mit V0a-Übergabe-ID verlangt das installierte Lernbuch vor dem Statuswechsel jetzt einen zum Kandidateninhalt und zur Ergebnisrevision passenden PASS-Beleg aus dem verknüpften Projektauftrag. Fehlende und revisionsfremde Belege wurden im isolierten Test abgewiesen. Ein passender Beleg bestand. Kandidat 4 stimmt auch im installierten Lernbuch weiterhin mit seinem gespeicherten Beleg überein. Das prüft die Belegbindung. Die Authentizität des Prüfers hängt weiterhin vom vertrauenswürdigen Auftrags- und Prüfpfad ab.

Der bestehende Beleg A-db9b6fabb59a verweist in der laufenden Knowledge-Sammlung genau auf eine indexierte Berichtsdatei. Die Überprüfung verwendete nur den Leseendpunkt. Der unabhängige Abgleich ergab einen konkreten T118-Fehlerpfad. OpenWebUI erkennt bei erneutem Add die vorhandene Zuordnung, startet aber trotzdem process_file. Der Synchronisierer persistiert die Datei-ID erst nach der Add-Antwort. Ein verlorener Beleg kann deshalb beim nächsten Lauf erneuten Upload und erneute Einbettung verursachen. Vor automatischer Aktivierung muss der Import die Datei-ID vor Add sichern und nach unklarer Antwort die Zuordnung und den tatsächlichen Abruf abgleichen. Der fachliche Auftrag darf dabei abgeschlossen bleiben.

AP06 ist nachgewiesen. Der kleinste AP08-Lerntransfer ist nachgewiesen. AP07, AP09 und AP10 bleiben für die automatische Entwicklungsbeobachtung offen. T117 ist für den gezielt ausgelösten Import belegt. T118 ist für die Kandidatenanlage belegt. T119 ist für den bestätigten Remove mit anschließendem Fehler belegt. T120 bleibt für Widerruf einer konkreten Wissensrevision und ihrer Abhängigkeiten offen. T121 ist für unveränderte Dateien im Abgleich teilweise belegt. T122 bleibt für die automatische Übergabe aus einem Fachabschluss und den nachfolgenden berechtigten Entwicklungsauftrag offen. Die allgemeine Editor-Anbindung ist ein eigenes Arbeitspaket.

### Vollständige APORIA-Team-Pipe

Der erste authentifizierte Live-Aufruf mit Ticket 80471 lief in KIZ als aporia-rechercheur. Der Parser wählte diese Rolle, weil der Prompt kein passendes Signal seines Code-Musters enthielt. Der Lauf belegt die Gesamt-Pipe, aber nicht den Lerntransfer an aporia-coder. Mit einem eindeutigen Code-Signal lief Ticket 80472 bis zum Auftragsbuch unter KIZ und aporia-coder. Der erwartete Datentyp wurde eingehalten. Der objektive Validator wies jedoch das zusätzliche Feld ticket zurück, obwohl der Teamstatus erledigt war. Das zeigt, warum ein positives Prüferurteil und ein persistiertes Auftragsbuch die objektive Validierung vor einem automatischen Entwicklungsimport nicht ersetzen.

Der Folgelauf mit Ticket 81503 begrenzte das Ausgabeobjekt auf die sechs angegebenen Felder. Er lief über denselben produktiven Chat-Endpunkt und die vollständige registrierte Pipe. Der Auftragskern bestätigte KIZ und aporia-coder. Im Lernbuch war Kandidat 4 für genau diese Eingabe und Rolle verfügbar und die aktive Pipe ergänzt dieses Ergebnis vor dem Arbeiteraufruf. Der Nutzerprompt enthielt keine Typregel. Die Ausgabe enthielt ziel als Zeichenkette und bestand den unabhängigen Auftragsvalidator ohne Fehler. Der Auftrag wurde als erledigt gespeichert.

## T118 · Live-Wiederaufnahme bei verlorener Add-Antwort

Der vorhandene Synchronisierer persistiert den Upload-Versuch und danach die zurückgegebene Datei-ID atomar im bestehenden Manifest, bevor er Add aufruft. Nach unklarer Add-Antwort erfolgt kein erneutes Add. Der nächste Lauf muss dieselbe Datei-ID sowohl in der Sammlungsansicht als auch in den Metadaten des regulären Retrievals finden. Bei fehlender eindeutiger Evidenz bleibt die Übergabe ausstehend. Ein Upload-Versuch ohne zurückgegebene Datei-ID bleibt ebenfalls ausstehend. Die automatische Zuordnung nach verlorenem Upload-Beleg wurde in diesem Schritt noch nicht implementiert.

Der Live-Test verwendete eine private temporäre OpenWebUI-Sammlung. Die Add-Anfrage erreichte die reale API und wurde serverseitig abgeschlossen. Der Test verwarf ihre Antwort. Im nächsten Lauf wurde die gespeicherte ID zugeordnet und per Retrieval bestätigt. Ein dritter identischer Lauf nahm keine Schreiboperation vor. Insgesamt erfolgten genau ein Upload und ein Add. Die temporären OpenWebUI-Artefakte wurden bereinigt. Der geprüfte Synchronisierer wurde anschließend installiert. Die zuvor installierte Quelldatei ist lokal gesichert und kann nach Abgleich ausstehender Manifest-Einträge zurückgespielt werden.

Der automatische Trigger aus einer objektiv bestätigten Fachaktion ist noch offen. Ticket 80472 bleibt der Negativnachweis: Der vorhandene Teamabschluss akzeptierte das textliche Prüfurteil, der objektive Validator verwarf das Zusatzfeld. Für den nächsten Schritt muss die Team-Pipe vor Ausführung eine Validator-Version im Auftrag binden und den tatsächlichen Ergebnisinhalt vor Fachabschluss prüfen. Konkurrierende Manifestläufe, Revisionskonflikte und die vollständige AP10-Abnahme bleiben offen.

## Objektiver fachlicher Abschluss · Stand ab 40148dd

Für den ausdrücklich ausgewählten Auftragsvertrag bindet die registrierte Team-Pipe vor dem Modellaufruf den Validator nexus.auftragsvertrag/1, das erwartete JSON-Objekt und die Abnahmekriterien. Der Auftragskern prüft das vollständige gespeicherte Ergebnis. Die Warteschlange setzt Fachstatus, Beleg und Reservierungen in einer SQLite-Schreibtransaktion. Der Beleg enthält Auftrag, Ergebnisreferenz, SHA-256, Validatorversion, Prüfer und Fehlerliste. Ein negatives objektives Ergebnis verhindert Erfolg auch bei positivem Modellurteil. Ohne objektiven Validator bleibt der Fachprüfstatus ausdrücklich ungeprüft. Wissensimport und Lernstatus werden durch diesen Abschluss nicht gesetzt.

Im isolierten Test bestanden korrektes Ergebnis, Ablehnung von Zusatzfeld und falschem Typ, fehlendes Ergebnis, falsche Validatorversion, negatives Modellurteil, regulärer Chat und konkurrierender Abschluss. Die direkte Status-API lehnte das Abschließen eines gebundenen Auftrags ohne den Warteschlangenpfad ab. Nach einem Prozesswechsel prüfte die Wiederaufnahme das Artefakt erneut. Der intakte Befund wurde abgeschlossen, die zwischenzeitlich ungültig geänderte Datei abgelehnt. Die Entscheidung verwendet den zum Abschluss gelesenen Inhalt und speichert dessen Prüfsumme. Eine nach Abschluss geänderte Datei muss vor späterer Wissensübernahme erneut gegen diesen Beleg geprüft werden.

Installiert wurden der Auftragskern, die Warteschlange und die Team-Pipe. Die registrierte OpenWebUI-Fassung stimmt im Syntaxbaum mit der installierten Datei überein. Vor dem Rollout wurden beide SQLite-Datenbanken, die drei Quelldateien und die Registrierung gesichert. Rückrollweg sind die gesicherten Quellfassungen und die gesicherte Pipe-Registrierung. Bereits erzeugte Auftragsbelege sind beim Rückrollen gesondert zu berücksichtigen.

Die erste Live-Probe legte ein korrekt gespeichertes Windows-Artefakt an, blieb aber wegen des im WebUI-Prozess gecachten Auftragsmoduls ohne Abschlussbeleg. Der Auftragskern wird aus der Warteschlange jetzt vom aktuellen Quellstand geladen. Die Prüfung normalisiert CRLF für JSON-Codeblöcke und berechnet den Fingerabdruck weiterhin aus den Originalbytes. Nach der Korrektur liefen beide Proben über den regulären OpenWebUI-Chat-Endpunkt. A-c6bcad04e970 endete mit fehlgeschlagen und Feld unbekannt: ticket. A-d75dc7e90421 endete mit erledigt und leerer Fehlerliste. Beide Entscheidungen sind im Auftragskern persistent. Dadurch wird der falsche Erfolg aus Ticket 80472 im ausdrücklich objektiv validierten Pfad verhindert. Der automatische Berichtimport wurde für diesen Meilenstein nicht angeschlossen. Die versionierte Validator-ID ist explizit gebunden und muss bei späteren Änderungen am Validator oder Schema mitversioniert werden.

## T118 · Verlorene Upload-Antwort und Manifestkonkurrenz

Der Synchronisierer persistiert vor dem Upload eine eindeutige Referenz im Manifest und verwendet sie im Upload-Dateinamen. Geht die Antwort verloren, sucht der nächste Lauf ausschließlich in den Dateien des authentifizierten Upload-Kontos nach exakt diesem Namen. Bei genau einem Treffer lädt er dessen Originalinhalt lesend und vergleicht SHA-256. Erst nach Übereinstimmung übernimmt er die Datei-ID und setzt den bestehenden Add-Pfad fort. Fehlende, mehrdeutige oder inhaltlich abweichende Treffer bleiben offen. Historische ausstehende Uploads ohne Referenz bleiben ebenfalls offen. Eine Windows-Dateisperre serialisiert vollständige Läufe desselben Manifests.

Die Live-Probe verwendete eine private temporäre OpenWebUI-Sammlung. Der Upload lief serverseitig durch und die Antwort wurde im Test verworfen. Der nächste Lauf fand die vorhandene Datei und bestätigte ihren Hash. Der abschließende Abruf enthielt dieselbe Datei-ID. Insgesamt gab es einen Upload und ein Add. Ein identischer dritter Lauf blieb unverändert. Ein Lauf bei bereits gehaltener Manifestsperre führte keine Aktionen aus. Sammlung und Dateien wurden bereinigt. Der geprüfte Adapter ist installiert. Die vorangegangene Fassung wurde lokal gesichert. Rückrollweg ist die Wiederherstellung der Quelldatei nach Abgleich der ausstehenden Manifestreferenzen.

Vor dem Test waren rund 18,1 GiB RAM frei und 2.266 von 24.564 MiB VRAM belegt. Das sind Momentaufnahmen. Der frühere M02 MemoryError wurde in diesem Lauf nicht untersucht. Es wurde kein neuer Hintergrunddienst eingerichtet.

Der Entwicklungsimport nach Auftragsabschluss bleibt offen. Der belegte Auftragsvalidator bestätigt das JSON-Schema. Für eine automatische Entwicklungsübernahme fehlt im produktiven Abschluss der gebundene Nachweis über die fachliche Entwicklungsänderung, erlaubte Berichtsartefakte sowie Basis- und Zielrevision. Konkurrierende Projektrevisionen, Widerruf, automatischer Agentenabruf und unabhängige Gesamtabnahme stehen aus.

## Automatische Entwicklungsübergabe · Vertrag und Vormerkung

Die unabhängige Prüfung bestätigte einen Checkpoint in derselben SQLite-Transaktion wie den fachlichen Abschluss. Eine autoritative Bindung muss vorab Projekt, Rolle, Basis- und Zielrevision, Berichts- und Deltareferenz einschließlich Fingerabdrücken sowie das autorisierte Knowledge-Ziel festlegen. Der fachliche Entwicklungsbeleg muss zur tatsächlich geprüften Revision passen. Ein bloß strukturell gültiger Auftragsvertrag darf keine Übergabe auslösen.

Der Entwurf NEXUS_V0A_ENTWICKLUNGS_VORMERKUNG.patch erzeugt die ausstehende Wissensübergabe ausschließlich im bestätigten Abschlusszweig der vorhandenen Warteschlange. Die isolierte Bedingungsprüfung bestätigte den passenden Beleg und wies fremdes Projekt, abweichenden Ergebnisfingerabdruck, ungeprüften Fachstatus und gewöhnlichen Auftrag ab. Der Feldname entwicklungsbindung ist ausschließlich intern vorgesehen. Der öffentliche Auftragsvertrag nimmt ihn nicht an. Es existiert noch kein vertrauenswürdiger Erzeuger dafür. Daher wurde der Entwurf nicht installiert. Ein selbst eingetragener Prüfername oder eine manuell umgangene Vertragsschranke wäre kein Abnahmenachweis.

Der nächste vollständige Integrationsschritt bleibt ein autorisierter Erzeuger dieser Bindung und ein Import über den bereits vorhandenen Adapter mit derselben Projektsperre für alle konkurrierenden Revisionen. Vor der Übernahme ist die aktuelle Basis unter der Sperre zu vergleichen. Nach der Übernahme müssen die publizierten Projektverweise ausschließlich auf die beiden nachgewiesen abrufbaren Artefakte zeigen. Bis dahin sind automatische Auslösung, Widerruf, Folgeagent und V0a-Gesamtabnahme offen. Die vorhandenen produktiven Remove-, Add- und Upload-Nachweise gelten weiter.

## Autorisierte Entwicklungsbindung · Prüfung ab 6d2a3a2

Der unabhängige Review identifizierte Tools.vorab_freigeben in der bestehenden NEXUS-Steuerung als Referenz für den authentifizierten Einstieg. OpenWebUI liefert die Benutzeridentität und der vorhandene Dialog bestätigt die konkrete Aktion. Die Methode erteilt derzeit nur Freigaben für Dateioperationen. Sie stellt keine Entwicklungsabsicht aus. Aporia-planer und aporia-coder besitzen das Steuerungswerkzeug. Ap​oria-pruefer besitzt keine entsprechende Werkzeugberechtigung. Der öffentliche Auftragsvertrag weist interne Bindungen weiterhin ab.

Die vorhandene Änderungsverwaltung bot bestandene Tests und einen menschlichen Freigabestatus, aber keine Inhaltsbindung zwischen Test und Einspielen. Sie konnte zuvor eine nach dem Test veränderte Entwurfsdatei verwenden. Das Änderungsjournal speichert nun SHA-256 der tatsächlich getesteten Entwurfsdateien. Die Freigabe und das Einspielen prüfen den Teststand erneut. Änderungen vor Freigabe und nach Freigabe wurden in einer isolierten Betriebswurzel abgewiesen. Unveränderte Dateien bestanden den Ablauf. Die geprüfte Fassung ist installiert und die vorige Quelle für den Rückrollfall gesichert. Bereits angelegte Änderungen ohne Fingerabdruck benötigen einen neuen Testlauf. Die Tests ersetzen keinen Workflow mit unabhängiger Prüferidentität.

**Offene Schnittstellen.** Die Steuerung muss eine eigene Entwicklungsabsicht mit stabiler Benutzer-ID, Rolle, Projekt, Basisrevision und autorisiertem Ziel ausstellen. Eine getrennte berechtigte Prüfoperation muss danach an dieselbe Auftrags-ID die tatsächlich gebundene Artefaktrevision und das Prüfergebnis übergeben. Weder vorab_freigeben noch aenderungen.freigeben stellt diesen Nachweis bereits aus. Der vollständige Live-Auftrag samt automatischer Übernahme und Folgeabruf ist offen. Der frühere Vormerkungspatch bleibt bis zu einer autorisierten Bindung ohne produktiven Aufrufer.

## Autorisierte Entwicklungsabsicht und getrennte Prüfoperation · ab 2eb5304

Die beiden offenen Schnittstellen sind implementiert, isoliert und gegen den laufenden Server geprüft, unabhängig begutachtet und installiert. Der Patch NEXUS_V0A_ENTWICKLUNGSFREIGABE.patch enthält den installierten Stand gegenüber der Sicherung. Codex hatte nach Ausgangscommit 2eb5304 nur einen ungetesteten Entwurf im Staging begonnen und wurde vom Nutzungslimit gestoppt. Der Entwurf wurde übernommen, vervollständigt und korrigiert.

**Entwicklungsabsicht.** Die NEXUS-Steuerung hat die neue Methode entwicklung_freigeben. Wie bei vorab_freigeben liefert OpenWebUI die authentifizierte Benutzer-ID und der vorhandene Browserdialog bestätigt die konkrete Aktion. Aufrufen dürfen nur Administratoren im Modell aporia-coder. Der Auftragskern legt einen synthetischen KIZ-Auftrag an. Erst nach ausdrücklicher Zustimmung entsteht eine Freigabe. Sie bindet Benutzer-ID, Agentenrolle, Auftrags-ID, Projekt KIZ, Git-Basisrevision, die drei erlaubten Ergebnis- und Berichtsbereiche, die Prüfverfahren nexus.auftragsvertrag/1 und nexus.kiz-entwicklungspruefung/1, die Prüferrolle, die private Knowledge-Sammlung aus dem Vorbeleg A-db9b6fabb59a und die stabile Übergabe-ID knowledge:KIZ:<Auftrag>. Gültigkeit und Widerruf laufen über die vorhandene Tabelle vorabfreigaben mit dem eigenen Werkzeugnamen nexus.kiz_entwicklung, 120 Minuten und genau diesem Auftrag. Not-Aus und vorab_widerrufen beenden die Freigabe. Ohne Dialog oder bei Ablehnung entsteht nichts. Eine Freigabe für Dateischreiben oder eine pauschale Berechtigung entsteht ebenfalls nicht. Der öffentliche Auftragsvertrag lehnt interne Bindungsfelder weiterhin ab.

**Ausführung.** Die Methode entwicklung_ausfuehren erzeugt Ergebnis, Bericht und Delta deterministisch im vorhandenen Änderungsjournal und testet sie dort isoliert. Der Auftrag wird dabei nicht abgeschlossen. Vor jedem Schritt prüft der Kern Freigabe, Widerruf, Projekt, Rolle und unveränderte Basisrevision. Mit entwicklung_abbrechen lässt sich ein offener Auftrag beenden. Abgelaufene oder widerrufene Aufträge blockieren keinen neuen Auftrag mehr.

**Prüfoperation.** Das neue Werkzeug nexus_entwicklungspruefung mit der einzigen Methode entwicklung_pruefen ist ausschließlich dem Modell aporia-pruefer zugeordnet. Im Rollenregister hat aporia-pruefer weiterhin das Recht R1 und als einziges Werkzeug diese Prüfoperation, also keine Editor-, Steuerungs- oder Administratorrechte. Die Prüfung verwendet keine Angaben des ausführenden Agenten. Sie liest den Journaleintrag, vergleicht die getesteten Dateihashes, Herkunft, Basis und das gebundene Prüfverfahren und prüft die Artefakte inhaltlich. Mit dem objektiven Validator berechnet sie Zielrevision und Ergebnisfingerabdruck neu. Erst dann bindet sie den Prüfbeleg mit Revision, Bericht- und Deltareferenz samt SHA-256, Journal-ID, Journaltest und Fachbeleg an den Auftrag. Die Warteschlange berechnet diese Bindung im Abschluss erneut und vergleicht sie vollständig. Fachabschluss und Übergabevormerkung entstehen in derselben SQLite-Transaktion. Ein Entwicklungsauftrag ohne gültige Vormerkung wird nicht erledigt. Ein selbst eingetragener PASS-Beleg wurde abgewiesen.

**Übernahme und Folgeabruf.** Nach dem Abschluss ruft die Prüfoperation automatisch entwicklungsimport.verarbeiten auf. Unter einer Projektsperre prüft der Import Freigabe, Widerruf, Basis, Vormerkung und alle Fingerabdrücke erneut. Er verwendet den vorhandenen Knowledge-Adapter im Einzelimport mit eigenem Manifest je Auftrag. Danach weist er hochgeladene Inhalte per SHA-256, Sammlungsansicht und Retrieval nach. Vor dem Übernahmebeleg wird der Widerruf noch einmal geprüft. Scheitert ein Nachweis, nimmt der Import die Dateien wieder aus der Sammlung, und die Übergabe bleibt ausstehend. Ein erneuter Prüfaufruf setzt sie fort. Die Steuerungsmethode entwicklungsstand_abrufen liefert einem anderen berechtigten Agenten (aporia-planer) den jüngsten übernommenen Stand mit einem tatsächlichen Retrieval-Auszug. Alle Kernaufrufe der Werkzeuge laufen über asyncio.to_thread unter einer gemeinsamen Sperre, weil der Import per HTTP mit demselben OpenWebUI-Prozess spricht. Es gibt keine neue Datenbank, keine zweite Auftragsverwaltung und keine zusätzliche Lernpipeline.

**Nachweise.** Der isolierte Integrationstest NEXUS/tests/v0a_entwicklungsuebergabe_test.py bestand 50 von 50 Fällen auf dem Staging- und auf dem installierten Stand. Abgedeckt sind fehlender und abgelehnter Dialog, falsche Rolle, Nicht-Admin, fremder Benutzer, fremdes Projekt, Prüfer ohne Werkzeug, manipuliertes Ergebnis und manipulierter Bericht vor der Prüfung, manipuliertes Delta vor dem Import, selbst eingetragener PASS-Beleg, Widerruf vor Ausführung, vor Prüfung, nach Abschluss und während des Uploads, abweichende Basisrevision vor Ausführung und vor Import, belegte Projektsperre, Adapterausfall mit Fortsetzung ohne Doppelupload, fehlender Retrieval-Nachweis mit Rücknahme, Not-Aus, Abbruch und Neuanlage sowie ein ansprechbarer Eventloop während Prüfung und Import. Der Echttest NEXUS/tests/v0a_entwicklungsuebergabe_echt.py lief mit isolierter NEXUS-Datenbank gegen den laufenden OpenWebUI-Server und eine temporäre private Sammlung. Ergebnis: Fachabschluss erledigt, Übernahme mit genau zwei Dateien, Abruf durch aporia-planer, Wiederholung ohne erneuten Upload. Sammlung und Dateien wurden danach gelöscht. Im Echttest ersetzt ein direkter Funktionsaufruf in der Wegwerfdatenbank den Dialog. Er ersetzt nicht die persönliche Bestätigung. Die Regressionstests ap0203 (35/35), ap0205_0206 (32/32) und ap0604_0605 (25/25) blieben unverändert. ap0301b bricht vor und nach der Änderung gleich mit KeyError musik-studio ab. Vor dem Test waren rund 16,7 GiB RAM frei und 1,3 GiB VRAM belegt.

**Unabhängige Prüfung.** Ein getrennter Prüfagent mit reinem Lesezugriff fand zunächst einen Blocker: Synchrone Anfragen an den eigenen Server im Eventloop hätten OpenWebUI bis zum Timeout eingefroren. Dazu kamen Sackgassen nach Ablauf oder Widerruf, ein fehlender Widerrufsabgleich während des Uploads und kleinere Härtungen. Alle Punkte wurden behoben. Die Nachprüfung ergab „freigabefähig für Installation: ja“. Ihre zwei Restempfehlungen sind ebenfalls eingebaut: Rücknahme bei Teilerfolg des Adapters und eine gemeinsame Sperre für den Modulcache.

**Installation.** Gesichert wurden die Quelldateien, nexus.db und die Registrierungen von nexus_steuerung und aporia-pruefer in KI_Daten\NEXUS\Sicherung_V0aEntwicklung_20261210_215044 und _215312. Installiert sind die Kernmodule, die erweiterte Steuerung (12 Funktionen), das neue Prüfwerkzeug, das Rollenregister und die Werkzeugzuordnung von aporia-pruefer. Die registrierten Fassungen beider Werkzeuge stimmen im Syntaxbaum mit den installierten Dateien überein. Rückrollweg: Quelldateien und Registrierung aus der Sicherung zurückspielen, das Werkzeug nexus_entwicklungspruefung entfernen und das Rollenregister erneut einspielen.

**Offen.** Der Live-Nachweis mit persönlicher Bestätigung steht aus. Zwischen Freigabe und Übernahme darf kein Commit im Planungsrepository erfolgen, weil die Basisrevision gebunden ist. Die im Dialog genannten Bereiche unter Wissen\V0a_KIZ sind die vorgesehenen Zielpfade. Die Artefakte selbst liegen bis zur Übernahme im Änderungsjournal. T120 (Widerruf einer bereits übernommenen Wissensrevision) bleibt offen.

## Erster Live-Versuch, RAM-Schutz und Ablauf über „Automatisch“ · ab 99d15f7

**Befund aus dem Live-Versuch.** Der erste Versuch des Nutzers lief nicht im Assistenten aporia-coder. Er lief einmal über die Pipe „Automatisch“, die an ein Cloud-Modell weiterleitete, und einmal im Grundmodell qwen2.5-coder:14b. Dieses rief zudem entwicklung_ausfuehren statt entwicklung_freigeben auf. Der Kern lehnte beide Aufrufe richtig ab, weil die Rolle damals an der Modell-ID des Chats hing. Die Meldung „Kein passender eigentümergebundener KIZ-Entwicklungsauftrag“ war jedoch irreführend. Es entstand weder eine Freigabe noch eine Änderung. Der Assistent aporia-coder ist in der Oberfläche ausgeblendet. Der Nutzer arbeitet bewusst nur über „Automatisch“ (Nutzerentscheidung 10.12.2026).

**M02 war kein Speicherfehler.** Die Statusmeldung „M02 Klassifikator ausgefallen (MemoryError)“ stammte aus einem eigenen Schutz der Pipe. Bei Werkzeuganfragen und weniger als 16 GiB freiem RAM löste sie einen künstlichen MemoryError aus. Das galt auch, wenn der Klassifikator qwen3:14b bereits geladen war und keinen zusätzlichen Speicher brauchte. Bei 32 GiB RAM griff dieser Schutz fast immer, die Anfrage ging ohne Auftragsprofil an die Cloud. Der Schutz rechnet jetzt mit dem tatsächlichen Bedarf:
- Ein bereits geladenes Modell braucht 0 GiB zusätzlich.
- Sonst gilt die Modellgröße laut Ollama plus 6 GiB Reserve, für qwen3:14b also etwa 14,6 GiB.
- Ist Ollama nicht abfragbar, gilt weiterhin die feste Schwelle von 16 GiB.
- Greift der Schutz, lautet die Meldung „M02 RAM-Schutz (X GB frei, braucht Y GB)“. Der Stichwortrückfall C03 bleibt unverändert.

Der Schutz für parallel laufende Blender-Arbeit bleibt erhalten.

**Rollen vergibt NEXUS.** Unter „Automatisch“ ist die Modell-ID immer auto. Deshalb weist die Steuerung die Rollen jetzt im Code fest zu:
- ausführend aporia-coder,
- prüfend aporia-pruefer über die vorhandene Prüfoperation entwicklungspruefung.pruefen mit Rollenregister R1,
- abrufend aporia-planer.

Ein Modell kann sich keine Rolle geben. Erlaubt sind die Chatmodelle auto und aporia-coder, weiterhin nur für Administratoren. In jedem anderen Modell erklärt die Antwort, dass der Ablauf über „Automatisch“ läuft. Die Unabhängigkeit der Prüfung beruht auf der deterministischen Nachrechnung von Revision, Hashes, Journaltest und Fachbeleg aus dem Journal, nicht auf einem zweiten Chatfenster. Die Modellprüfung im separaten Werkzeug nexus_entwicklungspruefung ist damit nur noch eine Bedienhilfe.

**Eine Zustimmung, ganze Kette.** Der Bestätigungsdialog sagt jetzt ausdrücklich, was nach dem „Ja“ geschieht. Nach der Zustimmung laufen automatisch nacheinander:
1. Ausführung,
2. unabhängige Prüfung mit Abschluss, Übergabe, automatischem Knowledge-Import und Empfangsbeleg,
3. Abruf durch aporia-planer.

Jeder Schritt prüft Freigabe, Widerruf, Basis und Fingerabdrücke selbst. Ein Fehler stoppt die Kette mit einer kurzen Meldung, entwicklung_ausfuehren setzt sie fort. Ohne Dialog oder bei Ablehnung entsteht nichts. Ruft ein Modell versehentlich entwicklung_ausfuehren auf, erscheint derselbe Dialog. An das Chatmodell, das ein Cloud-Modell sein kann, gehen nur Kennungen, Kurzrevisionen und Zählwerte, kein Berichtsinhalt.

**Berichtscommits erlaubt.** Die gebundene Basis bleibt gültig, solange zwei Bedingungen gelten:
- Der aktuelle Stand ist ein Nachfahre der Basis, die Historie wurde also nicht umgeschrieben.
- Seitdem wurden nur diese Berichtsdateien geändert: Master_Plan_BAUen/NEXUS_S0_DELTA_*.md, NEXUS_SYSTEMABDRUCK_*.json und NEXUS_V0A_*.patch.

Jede andere Änderung macht die Freigabe ungültig, auch ein gemischter Commit. Ist Git nicht feststellbar, gilt das Ergebnis als unbekannt: Die Freigabe bleibt bestehen, wird aber nicht verwendet. Ein offener Auftrag wird nach einem Berichtscommit weiterverwendet, statt eine neue Generation anzulegen. Damit kann nach jedem Schritt ein Bericht auf GitHub erscheinen, ohne den laufenden Auftrag zu brechen.

**Nachweise.**
- Der isolierte Integrationstest bestand 68 von 68 Fällen auf dem Staging- und auf dem installierten Stand. Davon sind 18 Fälle neu: falsches Chatmodell, übersprungener erster Schritt, abgelehnter Dialog unter „Automatisch“, ganze Kette in einem Durchlauf, kein Berichtsinhalt in der Antwort, Abruf als aporia-planer, Dialogtext, Berichtscommit vor der Ausführung, echte und gemischte Projektänderung, leerer Commit, umgeschriebene Historie und Git-Ausfall.
- Der Echttest gegen den laufenden Server mit temporärer Sammlung bestand und hat Sammlung und Dateien danach gelöscht.
- Der neue RAM-Schutztest bestand 6 von 6 Fällen. Die vorhandenen Pipe-Tests ap0103a (26), ap0103b (11), ap0103c (5), ap0201b (11) und ap0309b (4) bestanden mit der geänderten Pipe.
- Ein getrennter Prüfagent mit reinem Lesezugriff fand keinen Blocker. Seine Hinweise sind eingebaut: Dialogtext, vollständige Fehlerbehandlung, Git-Vergleich vor der Schreibsperre, kein Abbruch bei Git-Fehlern, neuester Auftrag zuerst, Pfadprüfung mit -z und knappere Ausgaben.

**Installation.** Gesichert ist der Stand vor der Änderung in KI_Daten\NEXUS\Sicherung_V0aBedienung_20261210_221238 und Sicherung_V0aAutomatisch_20261210_222221 (Quelldateien, nexus.db, Registrierungen). Installiert sind die Pipe auto (Standardmodell unverändert), die Steuerung 1.3.0 mit 12 Funktionen und das Prüfwerkzeug. Die registrierten Fassungen stimmen im Syntaxbaum mit den Dateien überein. Der Patch NEXUS_V0A_AUTOMATISCH.patch lässt sich auf die Sicherungen anwenden. Rückweg: Dateien und Registrierungen aus den Sicherungen zurückspielen.

**Offen.** Die persönliche Bestätigung über „Automatisch“ steht aus. Testauftrag ist A-a203e748b066 (neu, ohne Freigabe, Basis gültig). T120 bleibt offen.

## Live-Nachweis mit persönlicher Bestätigung · A-a203e748b066

Am 10.12.2026 um 22:37 hat der Nutzer im Modell „Automatisch“ entwicklung_freigeben für A-a203e748b066 aufgerufen und den Bestätigungsdialog selbst bestätigt. Der Auftrag wurde nicht manuell in der Datenbank bearbeitet und der Import nicht von Hand ausgelöst.

**Ablauf.** Die Pipe leitete den Aufruf an cloud.auto:smart weiter. Das Modell rief die NEXUS-Steuerung auf. Nach der Zustimmung entstand die Vorabfreigabe Nr. 1: Werkzeug nexus.kiz_entwicklung, nur dieser Auftrag, Projekt KIZ, 120 Minuten. Danach lief die Kette automatisch:
1. Ausführung (aporia-coder): Journaleintrag U-20261210223740-822e9e, isoliert getestet.
2. Unabhängige Prüfung (aporia-pruefer): PASS für Revision 31b70f65470b.
3. Fachabschluss mit Übergabe, Knowledge-Import mit Empfangsbeleg.
4. Abruf durch aporia-planer.

Die Antwort an das Chatmodell enthielt nur Kennungen und Zählwerte.

**Unabhängige Nachprüfung.** Die Nachprüfung lief um 22:39, außerhalb des Chats:
- Der Auftrag ist erledigt.
- Die Freigabe bindet aporia-coder, die Prüferrolle aporia-pruefer, Basis 99d15f7 und die Übergabe knowledge:KIZ:A-a203e748b066.
- Die Checkpoints lauten gestartet, fachpruefung, wissensuebergabe und abruf_bestaetigt.
- Der Journaleintrag ist getestet, sein Teststand ist unverändert.
- Die Prüfbindung wurde unabhängig neu berechnet und ist identisch mit der gespeicherten.
- Bericht und Delta liegen laut Empfangsbeleg in der privaten KIZ-Sammlung.
- Ein erneuter Abruf als aporia-planer liefert Auftrag und Revision mit einem Retrieval-Auszug, der den Auftrag nennt.
- Die Basis gilt nach dem Berichtscommit b78fe60 weiter.

Gesichert sind das Protokoll und ein Datenbankabzug in KI_Daten\NEXUS\Nachweise. Damit ist Auftragsschritt 6 erfüllt: Ausführen, unabhängig prüfen, Nachweis sichern, Abschluss und Übergabe, automatischer Import, Abruf und Empfangsbeleg sowie Abruf durch einen anderen Agenten.

**Beobachtungen.** Der Klassifikator lief diesmal lokal und brauchte 17,1 s, weil qwen3:14b erst geladen werden musste. Ein M02-Rückfall trat nicht auf. Das Modell openai/gpt-oss-120b wurde übersprungen, weil der Verlauf 39 640 Zeichen über der Grenze von 16 000 lag. Das galt schon in einem neuen Chat, vermutlich wegen der langen System- und Skilltexte. Das ist ein Folgepunkt für die Modellwahl, kein Fehler des Entwicklungsablaufs. Die Vorabfreigabe Nr. 1 läuft um 00:37 ab. Sie wirkt nur auf den bereits erledigten Auftrag. T120 bleibt offen.

## KOL-F02 · V0a-Abschluss · T120, T121/T122, AP10-Prüfung (Masterentwicklungsauftrag ab cab47a6)

Grundlage ist der Masterentwicklungsauftrag vom 10.12.2026, Teil B. Bauplan und Abschlussbericht liegen in KI_Daten\Agenten\KOL_F02_Bauplan.md und KOL_F02_Abschlussbericht.md. Nachweisstufe: getestet, installiert, unabhängig geprüft. Die Abnahme vergibt der Nutzer.

**T120 umgesetzt.** Eine übernommene Wissensrevision lässt sich jetzt widerrufen oder durch eine neuere Revision korrigieren. Die Steuerungsmethode wissen_widerrufen arbeitet nur für Administratoren, in den Chatmodellen auto und aporia-coder und nach Bestätigung im Browserdialog.

Ablauf unter der Projektsperre:
1. Zuerst entsteht der dauerhafte Checkpoint widerruf_vorgemerkt. Die Revision gilt damit sofort als gesperrt.
2. In derselben Transaktion werden die abgeleiteten Lernbucheinträge gesperrt. Der Status gesperrt ist endgültig und nicht wieder freigebbar.
3. Danach werden die Dateien aus der Knowledge-Sammlung entfernt.
4. Sammlungsansicht und Retrieval müssen belegen, dass die Datei-IDs nicht mehr vorkommen. Erst dann entsteht der Checkpoint widerrufen.

Scheitert das Entfernen, bleibt die Revision gesperrt (WR03), und eine Wiederholung schließt den Widerruf ab. Aus einer widerrufenen Übergabe entstehen keine neuen Lerneinträge. stand_abrufen liefert nur gültige Revisionen. Prüfbeleg, Belege und Journal bleiben als autorisierte Historie lesbar, aber nur für berechtigte Rollen und den Eigentümer. Open WebUI 0.13.5 löscht beim Entfernen die Vektoren der Sammlung und standardmäßig das Dateiobjekt. Das spätere Löschen ergab im Echttest 404. Der Patch NEXUS_V0A_WISSENSWIDERRUF.patch lässt sich auf die Sicherung anwenden.

**Nachweise auf der installierten Fassung.**
- Integrationstest: 92 von 92, neu sind T69–T91.
- Echttest gegen den laufenden Server: Nach dem Widerruf gab es 0 Retrieval-Treffer, die Sammlung war leer und der Abruf gesperrt.
- Regression: ap0306 46/46, ap0203 35/35, ap0205_0206 32/32, ap0604_0605 25/25.
- Rückrollweg: Der gesicherte Vorstand besteht seinen eigenen Test mit 68 von 68.
- Eine unabhängige Prüfung ohne Schreibzugriff fand keinen Blocker. Ihre vier Befunde sind behoben:
  - Ableitungen nach dem Widerruf,
  - Wiederaufnahme mit Ersatzrevision,
  - fehlgeschlagenes Entfernen wird als WR03 gemeldet,
  - robustere Werkzeugausgabe.

Sicherung: KI_Daten\NEXUS\Sicherung_KOLF02_20261210_230343.

**T121 im frühen Umfang.**
- Belegt:
  - Unveränderte Inhalte werden per Hash übersprungen.
  - Eine Wiederholung erzeugt keinen Upload und kein Add (live).
  - Drei unveränderte Folgeaufrufe erzeugen 0 Uploads (T89).
  - Die Größengrenze greift genau: 200 000 Byte zulässig, 200 001 Byte abgewiesen (T90/T91).
  - Die Kette ruft kein Modell auf.
- Offen für AP26: Embeddings direkt in Open WebUI zählen, Größengrenze im Knowledge-Adapter selbst.

**T122 teilweise.** Live entstand genau ein Übernahmebeleg. Berichtscommits lösen nichts aus, und es entstanden keine neuen Lerneinträge. Im Test laufen drei Revisionen nacheinander mit je genau einer Übergabe. Es fehlt ein zweiter realer Entwicklungsauftrag, den ein anderer Agent auf dem übernommenen Stand fortsetzt. Alternativ kann der Nutzer den Umfang „synthetischer KIZ-Auftragstyp“ ausdrücklich festschreiben.

**Unabhängige AP10-Gesamtprüfung.** Sie lief ohne Schreibzugriff. Urteil: noch nicht abnahmebereit.

| Bereich | Bewertung |
|---|---|
| AP06, AP08 | bestanden |
| AP07 | bestanden im V0a-Umfang |
| AP09 | weitgehend bestanden |
| AP10 | offen |
| T103–T106, T116–T119 | bestanden |
| T120 | bestanden im V0a-Umfang |
| T101, T102, T107, T111, T113–T115, T121, T122 | teilweise |
| T108–T110 (AP25), T112 (nach AP10) | für V0a nicht anwendbar |

Seither erledigt sind Dokumentation und Systemabdruck, der T121-Negativtest, die Frage nach Dateiobjekt und Vektoren sowie die unabhängige T120-Prüfung.

**Einschränkungen.**
- Im Produktivbestand wurde kein Widerruf ausgeführt.
- Ein Gegentest mit einem zweiten Open-WebUI-Konto fehlt.
- T69b setzt eine Vorbedingung per SQL in der isolierten Test-DB.
- Die Entwicklungsbeobachtung ist nur für den synthetischen KIZ-Auftragstyp aktiv.

**Nächster Schritt.** Der Nutzer entscheidet über T122: entweder ein zweiter realer Entwicklungsauftrag mit eigener Zustimmung oder die Festschreibung des Umfangs. Danach folgt die Nutzerabnahme von V0a. KOL-F03 (AP11–AP15) beginnt erst danach.

## T122 · Bestandsaufnahme für den zweiten echten Entwicklungsauftrag (ab 61ce864)

**Übernommener Stand.** A-a203e748b066 hat Bericht und Delta übergeben. Beide sind deterministisch erzeugt und beschreiben nur ein synthetisches Ergebnis: Auftrag, Basis- und Zielrevision und einen Satz zum Ergebnisschema. Sie enthalten keinen Projektbedarf und keinen nächsten Arbeitsschritt. Ein Folgeagent kann daraus allein keinen sinnvollen nächsten Schritt ableiten.

**Ausführungspfad.** entwicklungsausfuehrung._entwurf erzeugt fest drei synthetische Dateien unter Wissen/V0a_KIZ/<Auftrag>. Ein Agent kann über diesen Pfad keine echte Änderung an einer Projektdatei erzeugen, und die Prüfoperation validiert nur dieses Schema. Für eine echte Entwicklungsleistung fehlt eine Auftragsart, in der ein Agentenmodell eine Änderung an freigegebenen Projektdateien vorbereitet. Den vorhandenen Weg dafür gibt es: das Änderungsjournal mit Manifest, Testlauf, Hashbindung, Freigabe und Einspielen.

**Reale, dokumentierte Folgebedarfe (klein, prüfbar, rückrollbar).**
1. Größengrenze im Knowledge-Adapter selbst. Sie ist im KOL-F02-Bericht als offener Rest von T121 dokumentiert. openwebui_wissen_einspielen._abgleichen nimmt bisher Dateien jeder Größe an. Die Änderung betrifft eine Datei und lässt sich mit einer Datei an der Grenze, einer Datei darüber und den vorhandenen Tests prüfen.
2. ap0301b bricht seit vor V0a mit KeyError musik-studio ab, weil Assistentenliste und Rollenregister auseinanderlaufen. Die Korrektur berührt das Rollenregister, also eine Berechtigungsgrenze. Sie eignet sich deshalb nicht als selbstständiger Agentenauftrag.

**Entscheidung nötig.** Ein echter T122-Nachweis verlangt eine begrenzte Erweiterung: einen realen Änderungsauftrag über das vorhandene Änderungsjournal. Ausführen soll ihn ein lokales Agentenmodell, weil Projektcode ohne datenregel_v2 nicht in die Cloud darf. Dazu kommen der vorhandene Prüfer mit echten Tests, die Zustimmung im Dialog sowie Bericht und Delta aus dem tatsächlichen Diff. Ohne diese Entscheidung wird nichts gebaut.

## Diagnosewerkzeuge für lokale Agenten · datei_lesen, git_untersuchen, quellcode_suchen (11.12.2026, getestet, nicht installiert)

**Auftrag.** Qwen3:14B konnte Projektdateien bisher nur auflisten. Dem Agenten fehlten Lesezugriff, Git-Analyse und Quellcodesuche.

**Umsetzung.**
- Neuer Lesekern `NEXUS\diagnose.py`. Die drei Methoden hängen am vorhandenen Werkzeug `ordnerfreigaben` (Version 1.3.0). Eine neue Werkzeugverwaltung gibt es nicht.
- Die Werkzeuge lesen ausschließlich und starten keine Shell.
- Zugriff haben nur Administratoren. Die Richtlinie sperrt bei Not-Aus, im LOCKDOWN-Modus und an der Rollengrenze.
- Lesebereich: die Ordnerfreigaben plus eine feste, rein lesende Quellenliste aus `KI_Daten\NEXUS`, `KI_Daten\Agenten` und dem Planungsrepository.
- Gesperrt sind Schlüsseldateien, `.env`, Datenbanken, Logs, Sicherungen und Dateien mit Geheimnissen im Inhalt.

**Unabhängige Prüfung: ein Blocker und vier wichtige Befunde, alle behoben.**
1. Eine präparierte Repo-Konfiguration konnte Programme starten (`filter.*.clean`, `gpg.program` mit `log.showSignature`). Behoben so:
   - Repo-Einstellungen sind nur noch über eine Positivliste zugelassen.
   - Globale und Systemkonfiguration werden nicht geladen.
   - `include.path` und `info/attributes` werden abgewiesen.
   - Das Git-Verzeichnis muss im Lesebereich liegen.
   - Signaturanzeige und Submodule sind abgeschaltet.
2. Ein Cloud-Modell konnte als lokal durchgehen. Behoben: Geprüft wird nur noch das wirksame Zielmodell. Es muss `owned_by=ollama` haben und darf kein `-cloud`-Modell sein und keinen `remote_host` nutzen.
3. `B11_verbindung_vorher.json` mit einem Schlüsselfeld war lesbar. Behoben: Jede Ausgabe läuft vorher durch eine Inhaltsprüfung (Datenfilter P02/P03 und Schlüsselfelder in JSON).
4. UNC-, Geräte- und Datenstrompfade werden jetzt vor jedem Zugriff abgewiesen.

Zusätzlich gibt es eine Zeitgrenze und eine Ordnergrenze für die Suche, und die Suche verlässt den Lesebereich nicht über Junctions.

**Test:** 58 von 58 bestanden. Geprüft wurden:
- Pfade: Traversal, Junction, UNC, Datenströme.
- Geheimnisse: Namen und Inhalte.
- Grenzen: 2 MB, Binärdateien, Trefferzahl.
- Git: reguläres, fehlendes und verschachteltes Repository, fehlendes Git.
- Angriffe: präparierte Konfiguration (fsmonitor, Diff, textconv, Filter, gpg), `include`, Verweis per `gitdir:`. Kein Befehl wurde ausgeführt.
- Modelle: Cloud, Automatisch, Täuschung über das Basismodell, `-cloud`, lokal.
- Not-Aus und Nicht-Admin.
- Keine Schreiboperation.

**Offen.**
- Der Nutzer muss die feste Quellenliste bestätigen.
- Architekturbefund: Wechselt der Nutzer im selben Chat zu einem Cloud-Modell, geht der Verlauf mit den gelesenen Inhalten ungefiltert dorthin. Das kann das Werkzeug selbst nicht verhindern.
- Danach folgen Installation, Test auf der installierten Fassung, Rückwegnachweis und die erneute Architekturprüfung durch Qwen3:14B.

### Nachtrag 11.12.2026: Diagnosewerkzeuge installiert

- **Freigabe:** Der Nutzer hat am 11.12. die feste Quellenliste bestätigt: `KI_Daten\NEXUS`, `KI_Daten\Agenten` und das Planungsrepository.
- **Installation:**
  - Sicherungen `*.vorDiagnose.bak` plus die Registrierung als JSON.
  - `ordnerfreigaben` 1.3.0 ist mit sechs Funktionen registriert; der registrierte Inhalt ist gleich der Datei.
- **Installierte Fassung getestet:** 58 von 58 bestanden.
- **Rückweg nachgewiesen:** Danach war wieder 1.2.0 mit drei Funktionen registriert, identisch mit der Sicherung. Anschließend wurde neu installiert.
- **Qwen3:14B auf echte_aenderung:**
  - Qwen forderte alle sechs Aufrufe korrekt an.
  - Ergebnis mit echten Inhalten und SHA-256 (README 55 Byte, main.py 38 Byte), echtem Git-Status, DG06 für das Projekt ohne Repository und `entscheide` in richtlinie.py:194.
  - Ausgeführt wurde mit dem registrierten Werkzeugcode über eine Prüfschleife, weil Open WebUI Werkzeuge über die API ohne Chat nicht selbst ausführt.
  - Der Integrationsplan bleibt dünn: Das Modell hörte nach einer Runde auf, und die Suche nach `auftragsart` fand nichts.
- **Offen:**
  - Der Nutzer prüft im Browser-Chat.
  - Entscheidung zwischen einem stärkeren lokalen Modell und einer Vorgabe für mehrere Werkzeugrunden.
- Weiterhin keine Schreibwerkzeuge.
- Bericht: `KI_Daten\Agenten\KOL_Diagnosewerkzeuge_Abschlussbericht.md`.

## AP26/AP27 Block B1 (11.12.2026): Diagnose über „Automatisch“, Ressourcenabdruck, Benchmark, AP27-Plan. Installiert und getestet.

- **Plan:** `NEXUS_PLAN_AP26_AP27_2026-12-11.md` mit Kreislaufprüfung K1–K8. Es wird kein zweites Benchmark-, Routing- oder Lernsystem gebaut. L6 bleibt ein isolierter Versuch. AP27 ersetzt den Platzhalter „zweiter Fachpilot“. Selbstverbesserung bleibt gesperrt bis KOL-F05.
- **Diagnose über „Automatisch“:**
  - Leseaufträge gehen fest an den lokalen Weg `diagnose`.
  - Dort arbeitet qwen3:32b mit Pflichtrunden; qwen3:14b ist Rückfall.
  - Ein serverseitiger Wegbeleg pro Nachricht bindet die Werkzeuge an lokale Modelle.
  - Cloudschutz: Platzhalter, nur lokale Fortsetzung, Siegel „🔒 lokal-diagnose“.
- **Modellwahl nach vorab festgelegter Regel:** qwen3:32b 12/12 gegen qwen3:14b 9/12, Median 139 s gegen 13 s.
- **Ressourcenabdruck:** RTX 4090 24 GB. qwen3:32b bei 4k vollständig auf der GPU (42 tok/s), bei 16k zu 8 % auf der CPU (16,5 tok/s). Kandidat für B3: KV-Cache-Quantisierung.
- **Tests:** B1 79/79, diagnose 58/58, Pipe-Regression grün (ap0103d ist ein Altfehler).
- **Live über `auto`:** Weg `diagnose` → qwen3:32b, `git_untersuchen` angefordert, Beleg lokal. Das Werkzeug liest mit Beleg; ohne Beleg kommt DG10.
- **Unabhängige Prüfung in drei Runden:** Blocker (Cloud-Rückfall) und alle HOCH-Befunde geschlossen.
- **Rückweg:** über `.vorAP26B1.bak` nachgewiesen.
- **AP27:** Bestandsaufnahme und Architekturplan (FIN0); kein Code, keine Konten.
- **Berichte:** `AP26_AP27/`.
- **Offen:**
  - Prüfung im Browser durch den Nutzer.
  - 4 Entscheidungen zu AP27.
  - B2 (Benchmark mit 10 Bereichen), B3 (KV-Cache), B4 (Kosten und Kapital).

## Skill-, Wissens- und Manager-Foundation W1 (11.12.2026): Bühnenfassung getestet, unabhängig geprüft, **nicht installiert**

- **Aufträge:** „Skill- und Wissensfoundation“ (A–J) und „Manager-, Prüf- und Lernarchitektur“ (1–14), zusammengeführt in `SKILL_WISSEN_MANAGER/NEXUS_PLAN_SKILL_WISSEN_2026-12-11.md`.
- **Ist-Stand der Skills:** 5 Skills, alle synchron. Vorhanden sind der Adapter `skills_abgleich` (Baustein 8) und das Register `skills_register` (AP03.03b); beide werden erweitert, nicht neu gebaut.
- **Doppelung:** `baustein-zyklus` und die Redline beschreiben dasselbe. Vorschlag: `baustein-zyklus` 2.0 als reine Projektregeln.
- **APORIA:**
  - Die Weltquelle ist `D:\Aporia_BauListe\Github\Aporia\Aporia\Info_material` mit 1 417 Dossiers. Die OWUI-Sammlung „APORIA Projekt“ enthält davon nichts.
  - Die Dateien tragen keinen Status (Entwurf/geprüft/Kanon).
  - Der Synchronisierer kann bereits SHA-Abgleich, Wiederaufnahme und Entfernen. Es fehlen Dossier-ID, Revision, Metadaten und Unterordner.
- **`nexus-redline` 1.0.0:** 4 Phasen, alle 16 Schritte mit Pflichtnachweis, Pflichttor, 6 Tor-Entscheidungen mit Vorrang, Eskalation, kein Phasenabschluss bei Blocker.
  - Verhaltenstest qwen3:14b und 32b: 20/20, darunter die Rücksprünge 3→2 und 4→1.
  - Der erste Lauf lag bei 6/8 und deckte eine Lücke im Skill auf. Daraufhin Rücksprung nach Phase 2 und Nachbesserung.
- **`skills_abgleich` 2.0:** skill.json-Register (Teil B), S09–S12, Versionsabzüge erst nach erfolgreichem Upload, `--zurueck`, Register-Aktualisierung. Test 41/41; `ap0312` 29/29.
- **Unabhängige Prüfung:** 0 BLOCKER, 4 HOCH, 10 MITTEL. Alle HOCH-Befunde sind behoben und mit Tests belegt. Restpunkte M7, M9 und M10 sind im Plan dokumentiert.
- **Manager:** Zuordnung auf die vorhandenen Module (auftraege, richtlinie, router_v2, leistungsbuch, fehlerbuch, lernbuch, schule, rollen). Lücken als M1–M5; M4 = AP26 B2.
- **Offen:**
  - Freigabe der Installation W1.
  - Entscheidungen E1–E4 (SSOT, Standardstatus, Austausch baustein-zyklus, Gerüste).
  - Danach W2 (APORIA-Sync) und M1–M5.

## Open-WebUI-Skill-Bereinigung (11.12.2026): zwei zentrale Skills installiert und getestet

- **Aktiv:** In Open WebUI sind nur noch `ArbeitsweiseA1Skill` 1.1.0 und `NEXUSManagerSkill` 1.0.0 aktiv. Quelle ist `~/.claude/skills`, die Texte stehen wörtlich wie im Auftrag. Die Freigabeliste `Skills/skills_aktiv.json` steuert den Abgleich und das NEXUS-Register.
- **Alt:** Die 5 alten Skills (`baustein-zyklus`, `aporia-sitzungsstart`, `baustein-zuerst`, `ki-zentrale-pflege`, `context7-mcp`) sind deaktiviert, nicht gelöscht. Kein Verweis mehr. Archiv und Rückweg: `Skills/_archiv_vorSkillBereinigung_20261211/rueckweg.py`.
- **Tests:**
  - Verwaltung 26/26.
  - Rückweg in beide Richtungen bestanden.
  - Regression AP03.12 29/29.
  - Verhalten lokaler Modelle 13/20. Sicher sind Redline, Rücksprünge, Nachweis und Prüfergrenzen. Zu vorsichtig sind die Modelle bei V6/V7: Sie halten zu viel an und fragen zu oft.
- **Offen:**
  - 32b-Prüfer ohne Skills, weil der Kontext bei 4 098 Token kappt.
  - Positiver Datei-Schreibtest im Browser.
  - Fallstrick: `assistenten_einrichten.py` überschreibt Einstellungen von `modelle_ordnen.py`.
- **W1-Entwurf** (`nexus-redline`, `baustein-zyklus` 2.0): durch diesen Auftrag überholt, nicht installiert.
- Bericht: `Master_Plan_BAUen/SKILL_BEREINIGUNG/SKILL_BEREINIGUNG_BERICHT_2026-12-11.md`

## APORIA-Prüfer arbeitsfähig (11.12.2026): Kontext 16K, KV q8_0, Arbeitsgedächtnis

- **Prüfer:** `aporia-pruefer-gruendlich` (qwen3:32b) arbeitet jetzt mit 16K Kontext und KV-Cache q8_0 (Flash Attention, dauerhaft im Launcher). Das Modell liegt ganz im VRAM und antwortet mit etwa 35 tok/s. Beide Skills A1 und Manager kommen ungekürzt an (OWUI-Livetest: 10 374 Token, 5/6).
- **Arbeitsgedächtnis:** `NEXUS/arbeitsgedaechtnis.py` mit Ablage in `KI_Projekte/ArbeitsGedächnis`. Es sichert Originale mit SHA, erzeugt Übersichten mit Fundstellen und prüft lange Quellen in mehreren Durchläufen. Es kann nachladen, nach Abbruch weitermachen (live nach `taskkill`), erkennt veraltete Quellen (AG06) und prüft Belege ohne Modell (AG09). Stilles Kürzen ist ausgeschlossen (AG01/AG10). Bedienung über NEXUS-Steuerung 1.6.0 `pruefauftrag_*`.
- **Messung:** f16 lagert ab 16K aus. q8_0/16K findet 8/9 eingebaute Fehler, q4_0/32K nur 6/9 (R5 nie). Fehlalarm je 1 in 3 Läufen.
- **Nutzerwünsche:** `E:\AI Programms` ist für lokale Modelle lesbar, Geheimnisse und KI_Konfig bleiben gesperrt. Neue Werkzeuge: `ordner_anzeigen`, `ordner_oeffnen`, `ordner_erstellen`, `datei_bearbeiten` (Bestätigung im Browser oder Vorabfreigabe, `.bak`).
- **Tests:** 32/32, 19/19, 58/58, 79/79. Rückweg des Prüfer-Eintrags in beide Richtungen geprüft.
- **Offen:**
  - Browserabnahme der Schreibwege und von `pruefauftrag_starten`.
  - Prüfung der Prüfer gegen Fehlalarme.
  - Verhaltenstest der übrigen Modelle unter q8_0.
  - KI_Konfig-Entscheidung.
- Bericht: `Master_Plan_BAUen/PRUEFER_KONTEXT/PRUEFER_KONTEXT_BERICHT_2026-12-11.md`
