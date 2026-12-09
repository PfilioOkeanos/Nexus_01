# NEXUS S0 · Übergabedelta vom 9. Dezember 2026

**Status: TEILWEISE BESTÄTIGT.** Lokaler Test mit persistentem Index erfolgreich. Übergabe an NEXUS und Abruf durch einen anderen berechtigten Benutzer sind offen.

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
