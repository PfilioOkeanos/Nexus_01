# AP27 – Broker- und Trading-Intelligence: Bestandsaufnahme und Architekturplan (FIN0)

Stand: 11.12.2026 · Nachweisstufe: **Geplant**.

Es gibt keinen Code, keine Konten und keine Netzverbindung zu Brokern. Echtgeld ist nicht Teil dieses Auftrags.

Einordnung: siehe `Master_Plan_BAUen/NEXUS_PLAN_AP26_AP27_2026-12-11.md`, Abschnitte K5/K6 und Blöcke B4/B5. AP27 ersetzt den Platzhalter „zweiter Fachpilot“ aus V3.2. Dessen Abnahmekriterien gelten für den Simulationspiloten FIN2.

## 1. Bestandsaufnahme

| Bestand | Ort | Befund |
|---|---|---|
| Projektgedächtnis Handelssystem | `G:\VS_code_ordner\Planung\Handelssystem` (Spiegel: Wissen „Handelssystem“, 9 Dateien) | Seit 04.12.2026 nur das Zielbild. Kein AP, keine Architekturentscheidung, kein Code-Ort. Entscheidungen H-001 (Ablage) und H-002 (Backtest → Papierhandel → Echtgeld nur nach ausdrücklicher Freigabe). |
| Zielbild | `HANDEL_VISION.md` | Viele kleine Transaktionen auf Basis von Wahrscheinlichkeiten (Kursverlauf, Politik, Kaufkraft, Katastrophen, Wetter). Offene Fragen: Märkte, Betrag, Broker, Kostenmodell, Datenquellen, Recht. |
| Projektregeln | `Handel_Projektregeln_CLAUDE.md` | Keine echten Trades durch KI, keine persönlichen Anlageempfehlungen. Gebühren, Spreads, Steuern und Slippage sind Pflicht. Getrennte Trainings- und Testzeiträume. Keine Zugangsdaten in Dateien. |
| Modellwahl | Katalogeintrag `projekt` (projekt-assistent, qwen3:14b) | Die Regeln erkennen Handelssystem, Aktie, Backtest, Paper Trading, Broker, Depot, Börse. Fragen zum Handel landen also schon lokal beim Projekt-Assistenten. |
| Auftragsvertrag | `NEXUS\vertraege\auftrag.schema.json` | `projekt_id` kennt bereits `HANDEL`. |
| Richtlinie | `NEXUS\richtlinie.py` | Stufen R0–R5, Modi, Not-Aus, Vorabfreigaben, Rollengrenzen. |
| Recherchewerkzeuge | Werkzeugfamilie `wissen` (internet_suchen, seite_lesen, wissen_ausbauen) | Vorhanden, nur lesend. |
| MT5, Broker-APIs, Marktdaten | – | Nicht vorhanden. Nicht geprüft, ob MetaTrader 5 installiert ist. Das wird in B5 lesend festgestellt. |

**Folgerung:** AP27 baut auf dem Handelssystem-Gedächtnis und der NEXUS-Foundation auf. Es gibt keine zweite Auftrags-, Lern-, Wissens- oder Agentenverwaltung. Der Fachbereich bekommt Fachmodule unter `NEXUS\handel\`, sobald B4 beginnt.

## 2. Sicherheitsstufen FIN0–FIN3 auf der vorhandenen Richtlinie

Es gibt keine eigene Freigabelogik. Jede Fachaktion ruft `richtlinie.entscheide(werkzeug, aktion, risiko, …)` mit fester Zuordnung auf:

| Stufe | Inhalt | Richtlinie | Netz | Automatisch freigebbar |
|---|---|---|---|---|
| FIN0 | Offline-Recherche, Strategieentwurf, Kosten- und Kapitalrechnung | R0/R1 | nur `wissen`-Werkzeuge (lesend) | ja |
| FIN1 | lesende Marktdaten, später lesender Kontostand | R1 | nur kostenlose, dokumentierte Datenquellen; Kontozugriff erst mit Credential-Verwaltung | Marktdaten ja, Konto nur nach Nutzerentscheidung |
| FIN2 | Simulation, Backtest, Papierhandel im eigenen Simulator | R2 (reversibel, lokal) | keins | ja, im Rahmen einer Vorabfreigabe |
| FIN3 | Broker-Sandbox und Schnittstellentest | R3 (Einzelbestätigung) | nur Sandbox-Endpunkte | nein |
| Echtgeld | reale Orders | R5 = **gesperrt** im Code | – | nie (außerhalb dieses Auftrags) |

Harte Regeln, unabhängig vom Modell:
- Ein Sprach- oder Chatbefehl erzeugt nie eine Order.
- Der Adapter für Echtgeld existiert nicht.
- Zugangsdaten liegen nur in der Windows-Anmeldeinformationsverwaltung (Credential Manager), nie in Prompts, Logs, Wissen oder `nexus.db`. Der Datenfilter (P02) und die Geheimnisprüfung des Diagnosekerns gelten zusätzlich.

## 3. Komponenten und Verträge

| # | Komponente (AP) | Vertrag | Abhängigkeit |
|---|---|---|---|
| 1 | **Kostenmodell** (AP27.04) | `kosten(order, markt, broker_profil) -> {spread, slippage, finanzierung, gebuehr, ausfuehrung, sonstige, summe, annahmen[]}`. Jede Annahme mit Quelle und Datum. Eine Strategie gilt nur als wirtschaftlich, wenn der erwartete Nettoertrag nach `summe` positiv ist und die Unsicherheit ausgewiesen ist. | – |
| 2 | **Kapitalverwaltung** (AP27.07) | Getrennte Konten `handelbar` und `reserve`. Grundlage nur realisierte Nettowerte (nach allen Kosten). Konfigurierbare Meilensteinliste, Verlustgrenzen (Tag, Woche, maximaler Rückgang vom Höchststand des handelbaren Kapitals) und Handelsstopp. Diese Grenzen gelten unabhängig von der Strategie. | 1 |
| 3 | **Broker-Abstraktion** (AP27.02) | Schnittstelle `BrokerAdapter`: `marktdaten`, `historie`, `konto`, `positionen`, `order_pruefen`, `order_senden`, `order_status`, `gebuehren`. Jeder Adapter meldet seine Stufe (FIN1–FIN3). `order_senden` gibt es nur bei Simulations- und Sandbox-Adaptern. Erster Adapter: **Simulator** (FIN2, lokal). | 1, 2 |
| 4 | **Simulation und Backtest** (AP27.05/.06) | Strikte Trennung Training / Validierung / unbekannter Test (zeitlich, ohne Überlappung). Walk-forward. Kennzahlen nach Kosten: Trefferquote, Gewinnfaktor, maximaler Rückgang, Sharpe, Anzahl Trades. Ein Bericht „Überanpassung“ ist Pflicht (Parameteranzahl, Stabilität über Zeiträume). | 1–3 |
| 5 | **Rechercheagent** (AP27.01/.03) | Über die vorhandene Werkzeugfamilie `wissen`. Ergebnisse als Wissensdossier mit getrennten Spalten: Anbieterangabe, unabhängige Quelle, Backtest, Live-Beleg, Gebühren, Rückgang, Verdacht auf Überanpassung. Kein Erfolgsbericht ohne prüfbare Daten wird übernommen. | – |
| 6 | **MT5-Anbindung** (AP27.05) | Erst Bestandsaufnahme (installiert? Python-Paket `MetaTrader5`? Demo-Konto?). Lesend historische Kurse aus einem **Demo**-Terminal, Strategietester für vorhandene EAs. Keine Live-Konten. | 3, 4 |
| 7 | **Lernanschluss** (AP27.06) | Ergebnisse als Lernkandidaten im vorhandenen Lernbuch. Freigabe wie bei allen Skills. | KOL-F05 abgenommen |

## 4. Kapitalverwaltung: Beispielkonfiguration des Nutzers

Konfiguration (Beispiel, änderbar): `start = 100 €`, `meilensteine = [(100 € Nettogewinn → 100 € sichern), (weitere 200 € Nettogewinn → weitere 200 € sichern)]`.

**Auslegung** (zur Bestätigung):
- Der Gewinn zählt jeweils seit dem letzten Meilenstein.
- Beim Erreichen wird der Sicherungsbetrag von `handelbar` nach `reserve` umgebucht.

| Ereignis (realisierte Nettowerte) | handelbar | reserve |
|---|---|---|
| Start | 100 | 0 |
| +100 Nettogewinn → Meilenstein 1 | 200 → 100 | 100 |
| +200 weiterer Nettogewinn → Meilenstein 2 | 300 → 100 | 300 |
| −80 Verlust | 20 | 300 (unberührt) |

Ein Verlust wird nie aus der Reserve ausgeglichen. Das Erreichen einer Verlustgrenze stoppt den Handel. Der Stopp wird nur durch den Nutzer aufgehoben.

## 5. Priorisierte Reihenfolge

1. **B4 (FIN0/FIN2, lokal, ohne Netz):** Kostenmodell, Kapitalverwaltung, Broker-Abstraktion mit Simulator, Tests (Grenzwerte, Rundung, Verlust nie aus der Reserve, Stopp unabhängig von der Strategie).
2. **B5 (FIN0/FIN1):**
   - Recherche Broker und Plattformen: offizielle Seiten, API, MT5, Paper-Trading und Sandbox, Gebühren, Auszahlung, Region.
   - Recherche Strategien und EAs, kritisch bewertet.
   - Kostenlose Marktdaten lesend.
   - Kosten und API-Grenzen dokumentiert.
3. **B6:** MT5-Bestandsaufnahme und Demo-Strategietester. FIN2-Pilot mit mehreren Agenten und Modellen (alte AP27-Kriterien).
4. **Erst nach KOL-F05:** selbstlernende Strategien, Verteilung an andere Agenten.

## 6. Offene Nutzerentscheidungen

1. Märkte: Aktien, ETFs, Devisen, Rohstoffe oder Krypto? Das bestimmt Broker und MT5-Eignung.
2. Bestätigung der Meilenstein-Auslegung (Abschnitt 4). Was gilt nach dem letzten Meilenstein: wiederholen, verdoppeln oder nichts?
3. Verlustgrenzen: Werte für Tag, Woche und maximalen Rückgang.
4. Wie viel Steuerberechnung ist gewünscht (Abgeltungsteuer)? Das berührt die Pflichtkosten im Handelsregelwerk.
