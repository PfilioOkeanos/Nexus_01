# APORIA Songserie · Abschlussbericht vom 13. Dezember 2026

[Zum Bauplan](../SV_SONGSERIE_VORABTEXT_TON_VORGABEN_BAUPLAN_2026-12-13.md) · [Implementierung und Tests](Songserie.patch)

## Bedienung

1. **Aufträge → Neuer Auftrag** öffnen und bei Bedarf **Eigener Liedtext vorab** aufklappen. Der erste Titel erhält diesen Text.
2. Unter **Songtext → Auftrag und Lied** einen weiteren Titel auswählen, Text einfügen und **Vorab-Text speichern** drücken. Das Häkchen „Eigenen Text bei Neu machen behalten“ erhält die Vorlage. Fertige Lieder in anderen Aufträgen lassen sich hier lesen. Zum Bearbeiten den Auftrag aktivieren.
3. Unter **Eingreifen** den nächsten Song oder alle folgenden Songs wählen. Gesangsstimme und Klangvorgaben setzen und **Vorgaben übernehmen** drücken. Bei Neuvertonungen gibt es eine eigene Stimmenauswahl.
4. Eine neue Chatnachricht kann mit „Hier ist mein Songtext“ und einem mehrzeiligen Text beginnen. Auch ein einzelner Abschnitt wie [Refrain] wird erkannt. [Ende] trennt den Text von weiteren Anweisungen.

## Änderungen

- SV1 berücksichtigt eigene Liedtexte vor der Produktion und bei getrennten Speziesaufträgen. Der Songwriter und die Textprüfung werden für den Nutzertext übersprungen. Regieanweisungen werden für den Gesang bereinigt, Abschnittsmarken normalisiert.
- SV2 normalisiert Kompositionsdaten, darunter Stil-Listen, verschachtelte Musikdaten, Tempo und Zeitangaben. Nach einer kurzen Reparaturanfrage folgen das konfigurierte lokale JSON-Ersatzmodell und bei Bedarf eine Komposition aus Klangwissen. Folgeaufträge geben vor der Vertonung Grafikspeicher frei. Vorübergehende Ausfälle und beanstandete Aufnahmen erhalten einen begrenzten Wiederholungsversuch. Die direkte Neuvertonung nutzt die lokale Studio-Prüfung. Bei anhaltenden Fehlern bleibt eine Fehlermeldung sichtbar.
- SV3 übernimmt Klang, Länge, Tempo, Stimme, Textplan, Übergang, Regeln und Betriebseinstellungen in wartende Folgeaufträge. Die ausdrückliche Auswahl hat Vorrang vor der Stapelreihenfolge. Eigene abweichende Vorgaben bleiben bestehen. Die Zufallsauswahl füllt freie Felder.
- Acht Gesangsprofile stehen zur Wahl. Männlich, Bariton, Tenor, Weiblich, Alt, Sopran, Duett und gemischter Chor. Dazu kommen automatische Auswahl und Zufall pro Lied. Die Profile steuern die Klangbeschreibung von ACE-Step. Eine exakte Sängeridentität oder Tonlage ist damit nicht garantiert.

## Abnahme

19 Testreihen bestanden. Die neue Suite songserie_sv_test.py umfasst zehn Tests, darunter Vorabtexte, Grenzen, Ersatzmodell, Stimmen, Vererbung, Stille und Verbindungsfehler. Bestehende Erwartungen zu M5, Stilkombination und Textformat wurden an den Bauplan angepasst. Die Klangbaustein-Regression erkannte einen ungültigen Eintrag im Format einer einfachen Zeichenkette. Nach dem Abgleich solcher Angaben mit dem Klangkatalog waren alle 45 Prüfungen grün.

| Live-Test in getrennter Ablage | Länge | Tempo-Vorgabe | Gesangsprofil | RMS-Stichprobe |
| --- | ---: | ---: | --- | ---: |
| Morgen | 60 s | 102 BPM | Alt | 0,135 |
| Abend | 60 s | 102 BPM | Alt | 0,145 |

Beide Aufträge liefen nacheinander mit jeweils eigenem Vorabtext durch. Beide WAV-Dateien enthielten ein Signal. Die direkte Studio-Prüfung wurde zusätzlich mit einer der erzeugten Dateien geprüft. Die Werte für Tempo und Stimme stammen aus der Komposition. Die akustische Übereinstimmung wurde nicht bewertet.

Open WebUI meldet die beiden Pipes und das Musikwerkzeug aktiv. Alle drei gespeicherten Quelltexte stimmen mit dem lokalen Stand überein. Der Steuerdienst wurde neu geladen. Ausgelieferte Bedienelemente und JavaScript-Syntax wurden geprüft. Kein manueller Klicktest in der EXE. Die geänderte Zeitgrenze für einen hängenden ACE-Worker gilt ab dem nächsten Start der Musik-API. Ein echter Timeout wurde nicht erzwungen.

## Umfang des veröffentlichten Patches

Der Patch enthält die Änderungen an neun Betriebsdateien und vier Testdateien gegenüber den lokalen Sicherungen vor Stimmenauswahl und SV. Er ist für die vorhandene Installation mit den Unterordnern VERwaltungs_Zentrale und Musik_Pipeline vorgesehen. Der Patch wurde mit git apply --check und anschließend durch Anwendung auf Testkopien geprüft. Alle 13 reproduzierten Dateien stimmen nach Normalisierung der Zeilenenden mit dem Endstand überein. Auf der aktualisierten Installation muss der Patch nicht noch einmal angewendet werden.

Die Sicherungen bleiben lokal. Private Aufträge, Liedtexte aus Nutzeraufträgen, Audio, Modelle und Zugangsdaten sind nicht Bestandteil der Veröffentlichung.
