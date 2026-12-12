# UE1 Auftragsübersicht über alle Agenten – Abschlussbericht (12.12.2026)

**Nachweisstufe:** Getestet, eingespielt.
**Nicht abgenommen:** Die Nutzerprobe im Chat steht aus.

**Bezug zum Masterplan:** MASTERPLAN_NEXUS_COLLABORATION_LEARNING_V3.2
- 17.08 Manager: Aufgabenzerlegung, Agentenauswahl, Ergebniszusammenführung. Er nutzt den vorhandenen Auftragskern und führt **keine zweite Auftragswahrheit**.
- AP16 (Rollenregister, Agentenauswahl, Anbindung des Managers) und AP17 (Ergebnisabgleich). UE1 ist ein Teilnachweis, keine Abnahme dieser APs.
- Der Vermittler ist laut Abgleich vom 11.12. „Automatisch“.

## Nutzerwunsch
„zeige mir alle aktuellen aufträge an“ soll funktionieren, und zwar so:
1. Der Manager gibt die Anfrage an den Vermittler weiter.
2. Der Vermittler fragt die Agenten.
3. Jeder Agent prüft, ob es bei ihm Aufträge gibt, und meldet den Status zurück.
4. Der Manager zeigt das Ergebnis an.

## Umsetzung
| Datei | Änderung | Sicherung |
|---|---|---|
| `NEXUS/auftragsuebersicht.py` (neu) | `MELDER`: je Agentenrolle eine Meldefunktion, die nur liest (siehe Tabelle unten). `einsammeln()` ist der **Vermittler**: Er fragt alle Melder gleichzeitig mit Zeitlimit 10 s; fällt eine Quelle aus, laufen die anderen weiter. `anzeigen(text)` ist der **Manager**: Tabelle Zustand, Agent, Auftrag, seit, Hinweis, darunter „Rückmeldung an den Manager“ je Quelle mit ✓ oder ⚠. Filter aus dem Satz: aktive, geplante, abgebrochene, hängende, fehlgeschlagene, wartende, offene. `vermerken()` schreibt die **Lernspur** `Logs/Auftragsuebersicht.jsonl` (nur Zahlen und Befunde, keine Inhalte). Befehle „hängende Aufträge (anzeigen/abschließen)“ und „Abschließen bestätigen“ | – |
| `Agenten/musikauftraege.py` | „Aufträge …“ führt zur Übersicht aller Agenten, „Musikaufträge“ zur Detailliste. Neu: „lösche alle Song-Aufträge (und die Ordner dazu)“ in zwei Stufen mit „Löschen bestätigen“. Die Erkennung lässt freie Sätze zu („zeige mir alle aktuellen aufträge an“, „welche aufträge gibt es?“) | `.vorListeFix.bak`, `.vorUE1.bak` |
| `Agenten/aporia_team_pipe.py` | **Fehlerbehebung Auftragskern:** Die Songkette schließt ihren Eintrag jetzt immer ab: bei „Serie vorgemerkt“ (`SERIE_VORGEMERKT`) und bei einem Absturz oder Abbruch des Aufrufs (`AUSNAHME …`, fehlgeschlagen) | `.vorUE1.bak` |
| `Wissen/_Werkzeuge/openwebui_wissen_einspielen.py` | Nie hochgeladene Einträge zu Dateien, die es nicht mehr gibt, werden verworfen statt bei jedem Lauf als Fehler gemeldet (Nachtrag MA2) | `.vorMA2.bak` |
| `NEXUS/tests/songserie_s4_test.py` | Eine feste Testvorlage statt der echten Floranoiden-Datei; der Nutzer hat `APORIA_Songs` gelöscht | `.vorMA1.bak` |

### Melder: wer welche Quelle prüft
| Agent | Rolle | Quelle |
|---|---|---|
| Team/Manager | aporia-manager | Auftragskern `nexus.db` |
| Musik-Agentenkette | aporia-komponist | Musikaufträge |
| Prüfer | aporia-pruefer | Prüfaufträge im Arbeitsgedächtnis |
| Lehrer | lehrer | Training: laufender Job über das Steuerfenster, sonst gespeicherter Stand; Regelvorschläge und A/B-Vergleiche, die auf dich warten |

### Wege in Open WebUI
- „Automatisch“ und „APORIA-Manager“ antworten direkt ohne Modell.
- Der Planer antwortet über sein Werkzeug (`songserie`, Aktion `auftraege`).

### Zustände
| Zustand | Bedeutung |
|---|---|
| aktiv | läuft |
| wartet auf dich | braucht eine Entscheidung |
| geplant | angelegt, noch nicht gestartet |
| abgebrochen | gestoppt |
| hängt | im Kern „läuft“, aber über 3 h ohne neuen Stand |
| fehlgeschlagen | nur die letzten 7 Tage |
| fertig | wird nur gezählt |

## Fehlercodes
| Code | Bedeutung |
|---|---|
| UE01 | kein Melder |
| UE02 | Quelle ausgefallen oder Zeitlimit |
| UE03 | Quelle liefert eine unerwartete Antwort |
| UE04 | Abschluss nicht bestätigt oder abgelaufen |

## Tests
`NEXUS/tests/ue1_auftragsuebersicht_test.py`: **38/38**, mit einer **Kopie** von `nexus.db` und einer Temp-Ablage.
- **Vermittler:** Zusammenführung, Sortierung, Ausfall, Zeitlimit, Unsinn, kein Melder.
- **Manager:** Tabelle, Filter, offene Aufträge.
- **Lernspur:** ohne Inhalte.
- **Auftragskern-Kopie:** hängt nach 3 h, alte Fehlschläge ausgeblendet, frischer Auftrag aktiv.
- **Abschließen in zwei Stufen:** 10-Minuten-Ablauf, Kern und Warteschlange stehen auf „abgebrochen“ (nichts gelöscht), ein frischer Auftrag bleibt, unbekannte ID.
- **Echte Melder:** Musik, Training ohne Fenster, Prüfer; alle vier Quellen antworten.
- **Chat:** Übersicht, „Musikaufträge“, Automatisch, Manager.
- **Songkette:** schließt nach einem Absturz ab.

Weitere Testläufe:
- `ma3_auftraege_test`: **65/65**, mit „alle löschen“, Pfade außerhalb der Ablage bleiben bei AU03.
- **Regression:** alle bisherigen Tests grün, darunter `b1` 79/79, `songserie_s4` 46/46, Training 61/61.
- **Live:** Die Übersicht lief gegen die echten Quellen; alle vier antworten ✓. Der Auftragskern meldet 14 offene Aufträge (davon 3 „hängt“, 7 fehlgeschlagen, 2 geplant) und 30 fertige.

## Befunde
1. **Songläufe ließen Einträge im Auftragskern offen**, weil der Eintrag vor der Serienerkennung angelegt wurde und Abbrüche oder Abstürze ihn nie abschlossen. Das ist behoben; wirksam für neue Läufe. Die vorhandenen Einträge zeigt die Übersicht als „hängt“ an; der Nutzer kann sie mit „hängende Aufträge abschließen“ aufräumen. Zwei Einträge von 12:41 und 12:47 stehen noch als „aktiv“, bis sie 3 h alt sind.
2. **Löschung von `APORIA_Songs` um 13:35:** Der Nutzer hat sie bestätigt. Vorher hatte er im Chat „lösche alle song aufträge und die ordner dazu“ geschrieben; das verstand das System damals nicht. Jetzt ist es ein Befehl. Der Ordner liegt im Papierkorb, 934 MB.
3. In der Sammlung „KI-Zentrale“ meldet die Datei `KIZ_Baustein_T1c_Trainingsgedaechtnis_Bauplan.md` beim Einlesen einen Fehler. Das ist nicht Teil dieses Bausteins und noch offen.

## Einschränkungen
- **Lernen:** Die Lernspur hält die Abfragen und Befunde fest; das ist die Grundlage für AP08. Ein **selbstständiges Lernen der Agenten aus dieser Spur gibt es noch nicht**. Das sind laut Masterplan AP08 und AP21–AP25.
- Der Manager führt keine eigene Auftragsliste. Neue Agenten erscheinen erst, wenn sie einen Melder in `MELDER` bekommen.

## Nächster Baustein
MA4: Klangrezept, Klangbausteine je Abschnitt und Genre gezielt wählen.
