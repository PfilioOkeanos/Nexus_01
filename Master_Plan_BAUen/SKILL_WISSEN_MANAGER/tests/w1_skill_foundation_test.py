"""W1 Skill-Foundation (11.12.2026): skill.json, Versionen, S09/S10/S11, Rueckrollen, Register, Redline-Skill.
Aufruf: python w1_skill_foundation_test.py <KD-Wurzel mit Agenten/ und NEXUS/> <Ordner mit skills/nexus-redline>
Arbeitet nur in einem Temp-Ordner und mit einem nachgebildeten Open WebUI; die echten Skills werden nur gelesen."""
import copy, importlib.util, json, os, re, shutil, sys, tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
WURZEL, REDLINE = Path(sys.argv[1]), Path(sys.argv[2]) / "skills" / "nexus-redline"
T = Path(tempfile.mkdtemp(prefix="w1_skill_"))
os.environ.update(SKILLS_QUELLE=str(T / "quelle"), SKILLS_ZIEL=str(T / "ziel"), SKILLS_STAND=str(T / "ziel" / "stand.json"),
                  SKILLS_VERSIONEN=str(T / "ziel" / "_versionen"), NEXUS_DB=str(T / "nexus.db"))
(T / "quelle").mkdir()
FEHLER, N = [], [0]


def pruefe(name, ok, info=""):
    N[0] += 1
    print(("ok   " if ok else "FEHL ") + name + ("" if ok else f" – {info}"))
    if not ok:
        FEHLER.append(name)


def lade(name, pfad):
    spec = importlib.util.spec_from_file_location(name, pfad)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


sa = lade("skills_abgleich", WURZEL / "Agenten" / "skills_abgleich.py")
sa.KD = WURZEL          # Register aus der zu pruefenden Fassung laden
OWUI = {}


def api(methode, pfad, daten=None):
    m = re.match(r"/api/v1/skills/id/([^/]+)(/update|/toggle)?$", pfad)
    if methode == "GET" and m and not m.group(2):
        return copy.deepcopy(OWUI.get(m.group(1)))
    if methode == "POST" and pfad == "/api/v1/skills/create":
        OWUI[daten["id"]] = dict(daten, version_id=1)
        return OWUI[daten["id"]]
    if methode == "POST" and m and m.group(2) == "/update":
        alt = OWUI[m.group(1)]
        if daten.get("expected_version_id") != alt["version_id"]:
            raise sa.SkillFehler("S04", "Versionskonflikt")
        OWUI[m.group(1)] = dict(daten, version_id=alt["version_id"] + 1)
        return OWUI[m.group(1)]
    if methode == "POST" and m and m.group(2) == "/toggle":
        OWUI[m.group(1)]["is_active"] = not OWUI[m.group(1)].get("is_active")
        return OWUI[m.group(1)]
    raise AssertionError(pfad)


sa.api = api


def lauf(*argv):
    sys.argv = ["skills_abgleich.py", *argv]
    return sa.main()


Q = T / "quelle"
shutil.copytree(REDLINE, Q / "nexus-redline")
rl = (Q / "nexus-redline" / "SKILL.md").read_text(encoding="utf-8")

# K01 Redline-Inhalt
pruefe("K01a alle 16 Redline-Schritte als Tabellenzeile", all(re.search(rf"^\| {i:02d} \|", rl, re.M) for i in range(1, 17)))
pruefe("K01b vier Phasen", all(f"### Phase {i}" in rl for i in range(1, 5)))
pruefe("K01c Pflichttor nach jeder Phase + Rücksprungregeln + Blockerregel",
       "Pflichttor nach jeder Phase" in rl and "Zyklusregel" in rl and "Blockerregel" in rl)
pruefe("K01d Rücksprung 3->2 (Parallelstruktur) und 4->1 (Ziel) geregelt",
       re.search(r"Parallelstruktur.*\*\*Phase 2\*\*", rl) is not None and re.search(r"Wiederherstellung.*nach Phase 2 bzw\. 1", rl) is not None)
f = sa.fassung(Q / "nexus-redline", "11.12.2026 12:00")
pruefe("K01e Open-WebUI-Fassung: Version sichtbar, beide references eingebettet",
       "Skill-Version 1.0.0" in f["content"] and set(f["refs"]) == {"phasenprotokoll.md", "redline_16_schritte.md"}, f["refs"])

# K02 skill.json-Pruefung
d = T / "k02"
for fall, inhalt, code in [("kaputt", "{kein json", "S10"), ("feld", {"id": "feld", "version": "1.0.0"}, "S10"),
                           ("idfalsch", None, "S10"), ("verlauf", None, "S10")]:
    o = d / fall
    o.mkdir(parents=True)
    reg = json.loads((REDLINE / "skill.json").read_text(encoding="utf-8"))
    if fall == "idfalsch":
        inhalt = dict(reg, id="anders")
    if fall == "verlauf":
        inhalt = dict(reg, id="verlauf", version="2.0.0")
    (o / "skill.json").write_text(inhalt if isinstance(inhalt, str) else json.dumps(inhalt), encoding="utf-8")
    try:
        sa.register_lesen(o)
        pruefe(f"K02 {fall} -> {code}", False, "keine Ausnahme")
    except sa.SkillFehler as e:
        pruefe(f"K02 {fall} -> {code}", e.code == code, str(e))
pruefe("K02e ohne skill.json -> Altskill (None)", sa.register_lesen(d) is None)

# K03 Erstabgleich
code = lauf("--nur", "nexus-redline")
stand = json.loads((T / "ziel" / "stand.json").read_text(encoding="utf-8"))
pruefe("K03a angelegt, Stand mit Version", code == 0 and "nexus-redline" in OWUI and stand["nexus-redline"]["version"] == "1.0.0", stand)
v1 = T / "ziel" / "_versionen" / "nexus-redline" / "1.0.0"
pruefe("K03b Versionsabzug 1.0.0 mit references", (v1 / "SKILL.md").is_file() and (v1 / "references" / "phasenprotokoll.md").is_file())
v1_owui = OWUI["nexus-redline"]["content"]

# K04 Inhalt geaendert ohne Versionssprung
(Q / "nexus-redline" / "SKILL.md").write_text(rl + "\nZusatzregel X.\n", encoding="utf-8")
code = lauf("--nur", "nexus-redline")
pruefe("K04 S09: geändert ohne Version -> nicht übertragen", code == 1 and OWUI["nexus-redline"]["content"] == v1_owui)

# K05 Version erhoeht
reg = json.loads((Q / "nexus-redline" / "skill.json").read_text(encoding="utf-8"))
reg["version"] = "1.1.0"
reg["verlauf"].append({"version": "1.1.0", "datum": "2026-12-11", "aenderung": "Zusatzregel X"})
(Q / "nexus-redline" / "skill.json").write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
code = lauf("--nur", "nexus-redline")
pruefe("K05a Version 1.1.0 übertragen", code == 0 and "Zusatzregel X" in OWUI["nexus-redline"]["content"]
       and "Skill-Version 1.1.0" in OWUI["nexus-redline"]["content"])
pruefe("K05b Abzug 1.0.0 unverändert, Abzug 1.1.0 neu", (v1 / "SKILL.md").read_text(encoding="utf-8") == rl
       and (v1.parent / "1.1.0" / "SKILL.md").is_file())

# K06 Rueckrollen
code = lauf("--zurueck", "nexus-redline", "1.0.0")
pruefe("K06a Quelle wieder 1.0.0", code == 0 and (Q / "nexus-redline" / "SKILL.md").read_text(encoding="utf-8") == rl
       and json.loads((Q / "nexus-redline" / "skill.json").read_text(encoding="utf-8"))["version"] == "1.0.0")
pruefe("K06b Open WebUI wieder 1.0.0-Inhalt", "Zusatzregel X" not in OWUI["nexus-redline"]["content"]
       and "Skill-Version 1.0.0" in OWUI["nexus-redline"]["content"])
pruefe("K06c Stand vor dem Rückrollen gesichert", any(p.name.startswith("_vorRueckroll_") for p in v1.parent.iterdir()))

# K07 unbekannte Version
vorher = (Q / "nexus-redline" / "SKILL.md").read_bytes()
code = lauf("--zurueck", "nexus-redline", "9.9.9")
pruefe("K07 S11 unbekannte Version, Quelle unverändert", code == 1 and (Q / "nexus-redline" / "SKILL.md").read_bytes() == vorher)

# K08 Altskill ohne skill.json (Regression)
shutil.copytree(Path.home() / ".claude" / "skills" / "baustein-zuerst", Q / "baustein-zuerst")
code = lauf()
pruefe("K08 Altskill ohne skill.json weiterhin übertragen", code == 0 and "baustein-zuerst" in OWUI)

# K09 Register
sys.path.insert(0, str(WURZEL / "NEXUS"))
sr = lade("skills_register", WURZEL / "NEXUS" / "skills_register.py")
v, c = sr.freigegebene_version("nexus-redline")
pruefe("K09a Register: Version aus skill.json, Metadaten", v and v["version"] == "1.0.0" and v["meta"]["fachgebiet"] == "Methodik"
       and v["meta"]["berechtigungen"]["schreiben"] is False, (v, c))
v2, c2 = sr.freigegebene_version("baustein-zuerst")
pruefe("K09b Altskill im Register ohne Metadaten (Hash-Version)", v2 and v2["meta"] is None and len(v2["version"]) == 10, v2)
pruefe("K09c unbekannter Skill -> S06", sr.freigegebene_version("gibtsnicht") == (None, "S06 Skill gibtsnicht nicht im Register"))
pruefe("K09d Auswahl findet Redline bei Entwicklungsauftrag",
       "nexus-redline" in sr.auswahl({}, "Plane die Architekturplanung und Fehlerbehebung für die Wartung mit Rücksprung"))

# K10 Geheimnis (Regression S02) – mit Dummy-Schluessel, nie mit dem echten
schluessel = T / "dummy_key.txt"
schluessel.write_text("sk-DUMMY-0123456789abcdef", encoding="utf-8")
sa.GEHEIM_DATEIEN = [schluessel]
if True:
    o = Q / "geheim-test"
    o.mkdir()
    (o / "SKILL.md").write_text("---\nname: geheim-test\ndescription: Test\n---\n" + schluessel.read_text(encoding="utf-8").strip(),
                                encoding="utf-8")
    try:
        sa.fassung(o, "x")
        pruefe("K10 S02 Geheimnis", False)
    except sa.SkillFehler as e:
        pruefe("K10 S02 Geheimnis im Skilltext abgelehnt", e.code == "S02")
    shutil.rmtree(o)

# K11 Handaenderung in Open WebUI (Regression S03)
OWUI["nexus-redline"]["content"] += "\nvon Hand"
reg = json.loads((Q / "nexus-redline" / "skill.json").read_text(encoding="utf-8"))
reg["version"] = "1.0.1"
reg["verlauf"].append({"version": "1.0.1", "datum": "2026-12-11", "aenderung": "Test"})
(Q / "nexus-redline" / "skill.json").write_text(json.dumps(reg), encoding="utf-8")
(Q / "nexus-redline" / "SKILL.md").write_text(rl + "\nY\n", encoding="utf-8")
code = lauf("--nur", "nexus-redline")
pruefe("K11 S03 Handänderung nicht überschrieben", code == 1 and OWUI["nexus-redline"]["content"].endswith("von Hand"))

# --- Nachbesserung nach unabhaengiger Pruefung (P-Faelle des Pruefers)
OWUI["nexus-redline"]["content"] = OWUI["nexus-redline"]["content"][:-len("\nvon Hand")]   # Handaenderung zuruecknehmen
code = lauf("--nur", "nexus-redline")
pruefe("K13 Vorbedingung: 1.0.1 übertragen", code == 0, code)
# P5: Schalter --rueckroll umgeht S09 nicht mehr
(Q / "nexus-redline" / "SKILL.md").write_text(rl + "\nY\nZ\n", encoding="utf-8")
code = lauf("--nur", "nexus-redline", "--rueckroll")
pruefe("K14 P5: '--rueckroll' von Hand umgeht S09 nicht", code == 1 and "Z\n" not in OWUI["nexus-redline"]["content"])
# P6: Version senken -> S09
reg = json.loads((Q / "nexus-redline" / "skill.json").read_text(encoding="utf-8"))
reg["version"] = "0.0.1"
reg["verlauf"].append({"version": "0.0.1", "datum": "2026-12-11", "aenderung": "senken"})
(Q / "nexus-redline" / "skill.json").write_text(json.dumps(reg), encoding="utf-8")
code = lauf("--nur", "nexus-redline")
pruefe("K15 P6: Version gesenkt -> S09", code == 1 and "Z\n" not in OWUI["nexus-redline"]["content"])
# P4: Wiedervergabe einer Versionsnummer mit anderem Inhalt -> S12, Abzug bleibt richtig
reg["version"] = "1.1.0"
reg["verlauf"].append({"version": "1.1.0", "datum": "2026-12-11", "aenderung": "Wiedervergabe"})
(Q / "nexus-redline" / "skill.json").write_text(json.dumps(reg), encoding="utf-8")
abzug_110 = (v1.parent / "1.1.0" / "SKILL.md").read_bytes()
code = lauf("--nur", "nexus-redline")
pruefe("K16 P4: Versionsnummer 1.1.0 mit anderem Inhalt -> S12, Abzug unverändert",
       code == 1 and (v1.parent / "1.1.0" / "SKILL.md").read_bytes() == abzug_110 and "Z\n" not in OWUI["nexus-redline"]["content"])
# P4b: Abzug erst nach erfolgreichem Upload (S03 -> kein Abzug)
reg["version"] = "1.2.0"
reg["verlauf"].append({"version": "1.2.0", "datum": "2026-12-11", "aenderung": "neu"})
(Q / "nexus-redline" / "skill.json").write_text(json.dumps(reg), encoding="utf-8")
OWUI["nexus-redline"]["content"] += "\nHand2"
code = lauf("--nur", "nexus-redline")
pruefe("K17 P4b: bei S03 entsteht kein Abzug 1.2.0", code == 1 and not (v1.parent / "1.2.0").exists())
OWUI["nexus-redline"]["content"] = OWUI["nexus-redline"]["content"][:-len("\nHand2")]
code = lauf("--nur", "nexus-redline")
pruefe("K18 danach 1.2.0 übertragen und Abzug angelegt", code == 0 and (v1.parent / "1.2.0" / "SKILL.md").is_file())
# P7: kaputte skill.json -> Fehler, aber NICHT deaktiviert, Stand bleibt
gut = (Q / "nexus-redline" / "skill.json").read_text(encoding="utf-8")
(Q / "nexus-redline" / "skill.json").write_text("{kaputt", encoding="utf-8")
stand_vor = json.loads((T / "ziel" / "stand.json").read_text(encoding="utf-8"))["nexus-redline"]
code = lauf()
stand_nach = json.loads((T / "ziel" / "stand.json").read_text(encoding="utf-8")).get("nexus-redline")
pruefe("K19 P7: S10 deaktiviert nicht und löscht den Stand nicht",
       code == 1 and OWUI["nexus-redline"].get("is_active") is not False and stand_nach == stand_vor, (OWUI["nexus-redline"].get("is_active"), stand_nach))
(Q / "nexus-redline" / "skill.json").write_text(gut, encoding="utf-8")
# P6b: Adapterkopf geaendert -> kein S09-Fehlalarm (Signatur ueber die Quelle)
alt_kopf = sa.KOPF
sa.KOPF = alt_kopf + "\nNeuer Adaptersatz.\n"
code = lauf("--nur", "nexus-redline")
pruefe("K20 P6b: geänderter Adapterkopf löst kein S09 aus", code == 0, code)
sa.KOPF = alt_kopf
# P6c: Aenderung nur in skill.json (pruefkriterien) ohne Versionssprung -> S09
reg = json.loads(gut)
reg["pruefkriterien"] = reg["pruefkriterien"] + ["neues Kriterium"]
(Q / "nexus-redline" / "skill.json").write_text(json.dumps(reg), encoding="utf-8")
code = lauf("--nur", "nexus-redline")
pruefe("K21 P6c: skill.json-Änderung ohne Versionssprung -> S09", code == 1)
(Q / "nexus-redline" / "skill.json").write_text(gut, encoding="utf-8")
# P3: Altskill vorab als 1.0.0 sichern, Austausch 2.0.0, Rueckrollen auf 1.0.0 (Installationsablauf baustein-zyklus)
alt = Q / "baustein-zyklus"
shutil.copytree(Path.home() / ".claude" / "skills" / "baustein-zyklus", alt, ignore=shutil.ignore_patterns("*.bak"))
lauf("--nur", "baustein-zyklus")
original = (alt / "SKILL.md").read_bytes()
sa.abzug(alt, "1.0.0")                                   # Installationsschritt: Altfassung sichern
for p in (REDLINE.parent / "baustein-zyklus").iterdir():
    (shutil.copytree if p.is_dir() else shutil.copy2)(p, alt / p.name, **({"dirs_exist_ok": True} if p.is_dir() else {}))
code = lauf("--nur", "baustein-zyklus")
pruefe("K22 P2: erster Lauf baustein-zyklus 2.0.0 nach Altstand ohne Version -> übertragen, kein S09",
       code == 0 and "Skill-Version 2.0.0" in OWUI["baustein-zyklus"]["content"])
code = lauf("--zurueck", "baustein-zyklus", "1.0.0")
pruefe("K23 P3: Rückrollen baustein-zyklus auf 1.0.0 (ohne skill.json)",
       code == 0 and (alt / "SKILL.md").read_bytes() == original and not (alt / "skill.json").exists()
       and "nexus-redline" not in OWUI["baustein-zyklus"]["content"].split("---")[2][:200], code)
# P8: scripts/ wird versioniert und zurueckgerollt; fehlender Quellordner
sk = Q / "mit-skript"
(sk / "scripts").mkdir(parents=True)
(sk / "SKILL.md").write_text("---\nname: mit-skript\ndescription: Test\n---\nText\n", encoding="utf-8")
(sk / "scripts" / "a.py").write_text("print(1)\n", encoding="utf-8")
r0 = dict(json.loads((REDLINE / "skill.json").read_text(encoding="utf-8")), id="mit-skript", version="1.0.0")
(sk / "skill.json").write_text(json.dumps(r0), encoding="utf-8")
lauf("--nur", "mit-skript")
pruefe("K24 P8: scripts/ im Versionsabzug", (T / "ziel" / "_versionen" / "mit-skript" / "1.0.0" / "scripts" / "a.py").is_file())
shutil.rmtree(sk)
code = lauf("--zurueck", "mit-skript", "1.0.0")
pruefe("K25 P10: Rückrollen bei fehlendem Quellordner stellt ihn mit scripts/ wieder her",
       code == 0 and (sk / "scripts" / "a.py").is_file())
code = lauf("--zurueck", "../x", "1.0.0")
pruefe("K26 Pfadangabe '..' abgelehnt (S11)", code == 1)

# K12 echte Skills: Fassungen bauen ohne Fehler (nur lesen)
echte = sorted(p for p in (Path.home() / ".claude" / "skills").iterdir() if (p / "SKILL.md").is_file())
probleme = []
for o in echte:
    try:
        sa.fassung(o, "x")
    except sa.SkillFehler as e:
        probleme.append(str(e))
pruefe(f"K12 alle {len(echte)} vorhandenen Skills weiter gültig", not probleme, probleme)

shutil.rmtree(T, ignore_errors=True)
if FEHLER:
    print(f"DURCHGEFALLEN ({len(FEHLER)}/{N[0]}):", ", ".join(FEHLER))
    sys.exit(1)
print(f"ALLE TESTS BESTANDEN ({N[0]}/{N[0]})")
