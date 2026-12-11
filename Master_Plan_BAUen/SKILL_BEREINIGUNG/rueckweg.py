"""Rueckweg der Skill-Bereinigung vom 11.12.2026 (reversibel in beide Richtungen).

  python rueckweg.py --zurueck   alter Zustand: 5 alte Skills aktiv + alte Zuordnungen, 2 neue inaktiv,
                                 alte Skripte/Stand aus *.vorSkillBereinigung.bak, neue Claude-Skills ins Archiv
  python rueckweg.py --vor       Bereinigung wieder herstellen (aus dem Ordner neu/)
  python rueckweg.py --zeigen    nur Zustand anzeigen

Nichts wird geloescht: Dateien werden nur zwischen Betrieb und diesem Archiv kopiert bzw. verschoben,
Skills in Open WebUI nur aktiviert/deaktiviert, Modelle nur im Feld meta.skillIds geaendert.
Der API-Schluessel wird nur gelesen und nie ausgegeben.
"""
import json
import shutil
import sys
import urllib.parse
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ARCHIV = Path(__file__).resolve().parent
KD = ARCHIV.parents[1]
NEU_DIR = ARCHIV / "neu"
CLAUDE = Path.home() / ".claude" / "skills"
KEY = (KD / "Wissen" / "_Werkzeuge" / "openwebui_api_key.txt").read_text(encoding="utf-8").strip()
ALT = ["ki-zentrale-pflege", "baustein-zyklus", "aporia-sitzungsstart", "context7-mcp", "baustein-zuerst"]
NEU = ["arbeitsweisea1skill", "nexusmanagerskill"]
NEU_ORDNER = ["ArbeitsweiseA1Skill", "NEXUSManagerSkill"]
DATEIEN = ["Agenten/skills_abgleich.py", "Assistenten/assistenten_einrichten.py", "Skills/skills_stand.json",
           "NEXUS/skills_register.py"]


def register_einlesen():
    """NEXUS-Skill-Register (Tabelle skills in nexus.db) an den jeweiligen Zustand anpassen."""
    import subprocess
    r = subprocess.run([sys.executable, str(KD / "NEXUS" / "skills_register.py"), "einlesen"], capture_output=True,
                       text=True, encoding="utf-8", cwd=str(KD / "NEXUS"))
    print("Register:", (r.stdout or r.stderr).strip().splitlines()[0] if (r.stdout or r.stderr) else r.returncode)
AKTIV = KD / "Skills" / "skills_aktiv.json"


def ruf(m, p, d=None):
    r = urllib.request.Request("http://127.0.0.1:8080" + p, method=m,
                               data=json.dumps(d).encode() if d is not None else None,
                               headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    b = urllib.request.urlopen(r, timeout=60).read()
    return json.loads(b) if b.strip() else None


def skill_schalten(sid, an):
    s = ruf("GET", f"/api/v1/skills/id/{sid}")
    if s and bool(s.get("is_active")) != an:
        ruf("POST", f"/api/v1/skills/id/{sid}/toggle")


def modell_skills(mid, ids):
    q = urllib.parse.quote(mid, safe="")
    f = ruf("GET", f"/api/v1/models/model?id={q}")
    f["meta"]["skillIds"] = ids
    ruf("POST", f"/api/v1/models/model/update?id={q}", f)


def alle_eintraege():
    """Alle Modell-Eintraege (eigene + Grundmodell-Eintraege) ueber die API; die DB-Datei wird nicht gelesen (WAL)."""
    return ruf("GET", "/api/v1/models/all") or []


def modelle_mit(ids):
    return [m["id"] for m in alle_eintraege() if set(ids) & set(((m.get("meta") or {}).get("skillIds")) or [])]


def zurueck():
    NEU_DIR.mkdir(exist_ok=True)
    # 1) aktuelle (neue) Fassungen sichern, dann alte Dateien zurueck
    for rel in DATEIEN:
        q = KD / rel
        shutil.copy2(q, NEU_DIR / q.name)
        shutil.copy2(q.with_name(q.name + ".vorSkillBereinigung.bak"), q)
    if AKTIV.is_file():
        shutil.move(str(AKTIV), str(NEU_DIR / AKTIV.name))
    # 2) neue Claude-Skills aus Claude Code nehmen (ins Archiv verschieben)
    for o in NEU_ORDNER:
        if (CLAUDE / o).is_dir():
            ziel = NEU_DIR / "claude" / o
            if ziel.exists():
                shutil.rmtree(ziel)
            ziel.parent.mkdir(exist_ok=True)
            shutil.move(str(CLAUDE / o), str(ziel))
    # 3) Open WebUI: alte an, neue aus
    for sid in ALT:
        skill_schalten(sid, True)
    for sid in NEU:
        skill_schalten(sid, False)
    # 4) Zuordnungen: 15 Assistenten exakt aus der Sicherung, Grund-/Cloud-Eintraege wieder mit der alten Liste
    export = {m["id"]: m for m in json.loads((ARCHIV / "owui_modelle_export.json").read_text(encoding="utf-8"))}
    for mid, m in export.items():
        modell_skills(mid, (m.get("meta") or {}).get("skillIds") or [])
    for mid in modelle_mit(NEU):
        if mid not in export:
            modell_skills(mid, list(ALT))
    register_einlesen()
    print("Rueckweg ausgefuehrt: alter Skill-Zustand wiederhergestellt.")


def vor():
    for rel in DATEIEN:
        q = KD / rel
        shutil.copy2(NEU_DIR / q.name, q)
    shutil.copy2(NEU_DIR / AKTIV.name, AKTIV)
    for o in NEU_ORDNER:
        if (NEU_DIR / "claude" / o).is_dir() and not (CLAUDE / o).exists():
            shutil.copytree(NEU_DIR / "claude" / o, CLAUDE / o)
    for sid in NEU:
        skill_schalten(sid, True)
    for sid in ALT:
        skill_schalten(sid, False)
    gesichert = {m["id"]: m["skillIds"] for m in json.loads((NEU_DIR / "modelle_skillids.json").read_text(encoding="utf-8"))}
    for mid, ids in gesichert.items():
        modell_skills(mid, ids)
    register_einlesen()
    print("Bereinigung wieder hergestellt.")


def zeigen():
    sk = ruf("GET", "/api/v1/skills/")
    sk = sk if isinstance(sk, list) else sk.get("items", [])
    print("aktive Skills:", sorted(s["id"] for s in sk if s.get("is_active")))
    print("Modelle mit alten Skills:", len(modelle_mit(ALT)), "· mit neuen:", len(modelle_mit(NEU)))
    print("Claude-Skills:", sorted(p.name for p in CLAUDE.iterdir() if (p / "SKILL.md").is_file()))
    print("Freigabedatei skills_aktiv.json:", AKTIV.is_file())


if __name__ == "__main__":
    if "--zurueck" in sys.argv:
        # Zuordnungen der Bereinigung festhalten, damit --vor sie exakt wiederherstellen kann
        NEU_DIR.mkdir(exist_ok=True)
        stand = [{"id": m["id"], "skillIds": (m.get("meta") or {}).get("skillIds")} for m in alle_eintraege()
                 if (m.get("meta") or {}).get("skillIds") is not None]
        (NEU_DIR / "modelle_skillids.json").write_text(
            json.dumps([{"id": s["id"], "skillIds": s["skillIds"]} for s in stand], ensure_ascii=False, indent=1),
            encoding="utf-8")
        zurueck()
    elif "--vor" in sys.argv:
        vor()
    zeigen()
