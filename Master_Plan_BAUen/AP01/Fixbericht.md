# NEXUS AP01 – Fixbericht

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| Alter Hinweis auf auslaufende Windows-Evaluation | Überholt | Windows 11 Home und Aktivierung belegt. Im Inventar den aktuell geprüften Stand führen. |
| ERR-001 und ERR-002 · Gemini-Verlauf und Groq-Fehler | Offen | Modell-, Verlauf- und Eingabelimits getrennt prüfen. Simulierte und reale Fehler unterscheiden. |
| ERR-003 · Modellwahl beim ersten Versuch | Offen | Möglichen Kaltstart des Klassifikators messen und Wiederholbarkeit dokumentieren. |
| ERR-006 · Feste Wartezeit und Startabfolge | Offen | Bereitschaft je Dienst prüfen. Kaltstart, zweiter Start und fehlende Abhängigkeit gemäß AP01-T01/T02 testen. |
| Kontingentsperren derzeit nur im Speicher | Offen | Dauerhafte Sperren und Wartezeiten mit Neustart gemäß AP01-T03 prüfen. |

Je Korrektur werden betroffene Version, Änderung, Test und gegebenenfalls Rückweg ergänzt.

## Planänderungen 06.12.2026 · Agenten- und Modellrouting

| Problem | Planstelle | Bisherige Regelung | Neue Regelung | Begründung | Auswirkung |
| --- | --- | --- | --- | --- | --- |
| W1 Datenregel widersprach AP01-T04 | AP01-T04 | Projektprompt bleibt lokal | Projektprompt an freigegebene Modelle, persönliche Daten nie in die Cloud | Nutzerentscheidung 06.12. | AP02.01b ist Voraussetzung, Schalter erst danach |
| Schwierigkeit zu grob | AP01.03 | leicht/mittel/schwer | D0–D4 plus Fähigkeitsprüfung | Auftrag verlangt mehrdimensionales Profil | AP03.09a liefert D, AP03.10 misst je D |
| Kein Bootstrap vor Messwerten | AP01.03 | Router setzte implizit Messwerte voraus | AP01.03a Bootstrap, AP01.03c erst mit Messwerten | Zyklus AP01↔AP03 vermeiden | Bau-Reihenfolge Schritte 4 und 11 |
| Ungeprüfte Modelle könnten nach Score gewählt werden | AP01.03 | nicht geregelt | Status `kandidat` ist harter Ausschluss | Keine erfundenen Leistungswerte | AP01.03b, AP01-T04/T09 |
| Mehrere Vertragsbeschreibungen drohten | gesamter Plan | Verträge in mehreren Paketen erwähnt | Vertragsverzeichnis mit genau einem Eigentümer | Doppelte Schnittstellen vermeiden | alle AP verweisen statt beschreiben |

## Umsetzung 06.12.2026 · B11-Abschluss und AP01.02

Betroffene Dateien liegen in `KI_Daten/Launcher`. Sicherungen: `START_KI_ZENTRALE_SAFE.bat.vorAP0102.bak`, `kiz_open_terminal.py.vorAP0102.bak`, `kiz_dienste.py.vorRessourcen.bak`. Rückweg: Sicherung zurückkopieren.

| Befund | Status | Korrektur und Nachtest |
| --- | --- | --- |
| ERR-006 · Feste Wartezeit (`timeout 8` und `timeout 45`) und Doppelstart möglich | Behoben, getestet | Neu `kiz_dienste.py` (`pruefen`/`warten`). Der Launcher startet jeden Dienst nur, wenn er nicht läuft (Exit 10). Bei fremd belegtem Port meldet er S01 mit Prozessname und startet den Dienst nicht. Der Browser öffnet erst bei `/health` true, sonst S02. Nachtest AP01-T01/T02 bestanden (siehe Abschlussbericht). |
| Launcher: Python-Pfad mit Leerzeichen ohne Anführungszeichen in `DIENST` | Behoben vor dem ersten Lauf | `set DIENST="%PY%" "%~dp0kiz_dienste.py"`. |
| B11 · Beenden per Fenstertitel schloss alle Windows-Terminal-Fenster des Nutzers | Behoben (B11), Nachtest bestanden | Eigene Dienste werden nur an der Befehlszeile ihrer Startdatei erkannt. Fremdes Ollama, Lockvogel-Fenster und Windows Terminal überlebten den Stopp. |
| B11 · Speichergrenze 4 GiB wirkungslos (Docker setzt Swap auf 8 GiB) | Behoben (B11), Nachtest bestanden | `--memory-swap 4g`. Eine 5-GB-Anforderung endet mit rc 137, 1 GB läuft. |
| B11 · Wissenskopie scheiterte (Laufwerk H: entfallen) | Behoben | Pfad H: → G: in beiden Kopierskripten. Voller Abgleich lief: APORIA 40, HANDEL 9, KIZ 4, Selbsttests ok. |
| Wächter beendete 4 min später als der eingestellte Leerlauf (12:47 → 12:54 bei 180 s) | Teilweise: Diagnose ergänzt, Ursache unbelegt | Verzögerung in sicherer Richtung. Unlesbares netstat wird jetzt protokolliert, bei unbekannter Verbindungszahl beginnt die Leerlaufzählung neu. Beim nächsten Auftreten Log auswerten. |
| Wächter zählt jede Verbindung zu 8080 als Nutzung (auch Skripte und API-Clients) | Bewusst so belassen | Code-Editoren und Agenten, die Open WebUI über die API nutzen, halten die Zentrale damit ebenfalls am Laufen. |
| FreeLLMAPI aus: Modellauswahl zeigt `cloud.auto:*` aus dem Zwischenspeicher weiter an | Offen (Anzeige) | Die Pipe überspringt das Glied und zeigt „Rückfall nach: cloud.auto:smart: HTTP 500“. Open WebUI hat zusätzlich direkte Anbieterverbindungen, Cloud-Antworten bleiben daher möglich. Eine vorausschauende Kennzeichnung ist offen (Kandidat für AP06.04). |
| Eigene Testfehler | Behoben | PowerShell-Warteschleife brach bei fehlender Logdatei sofort ab, und eine cmd-Umleitung war falsch gequotet. Beide Tests wurden in Python wiederholt, die Ergebnisse im Abschlussbericht stammen aus den Wiederholungen. |
