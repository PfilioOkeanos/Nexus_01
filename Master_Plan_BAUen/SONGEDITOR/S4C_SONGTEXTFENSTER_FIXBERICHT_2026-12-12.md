# S4c Songtext-Fenster – Fixbericht (12.12.2026)
| Nr. | Fehler | Behebung |
|---|---|---|
| F1 | `text_halt_setzen`: „nicht warten“ schaltete das Warten **ein**, weil „warten“ vor „nicht“ geprüft wurde | Aus-Wörter zuerst prüfen (aus…, nein, nicht, kein…). Test E1e, E1f, E1g |
| F2 | Chat-Antwort zeigte „geprueft“ statt des neuen Stands (nur_pruefen liefert keinen Text) | Die Änderung wird auf einer Kopie angewendet, die Antwort nennt „an/aus (höchstens N min)“. Test E2a |
| F3 | Die Chat-Aktion texthalt fehlte, die Bearbeitung brach ab, weil Codex die Datei gleichzeitig änderte | Nachgetragen, nachdem Codex fertig war. Test E2a–E2d |
| F4 | Der Stand im Chat kannte den Entwurfsstatus nicht | `songserie.stand()` liefert `entwurf` (ohne Text). Test E2c |
| Abweichung | Bauplan V2 „Vorab-Text leer → SF02“ | Bewusst geändert: Ein leerer Vorab-Text entfernt den gespeicherten Text. Leere *Freigabe* bleibt SF02 |
