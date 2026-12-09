"""Run the V0a component pilot against an isolated copy of the NEXUS SQLite state."""
import argparse
import hashlib
import json
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile


def validate(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return set(data) == {"anzahl"} and type(data["anzahl"]) is int


def write(path, value):
    path.write_text(json.dumps({"anzahl": value}), encoding="utf-8")


def run(nexus, root, phase):
    os.environ["NEXUS_DB"] = str(root / "pilot.sqlite")
    sys.path.insert(0, str(nexus))
    import auftraege
    import fehlerbuch
    import lernbuch

    project = "KIZ"
    consumer = "aporia-coder"
    output = root / "ergebnis.json"
    if phase == "prepare":
        request = dict(ziel="JSON Anzahl als Ganzzahl schreiben", projekt_id=project,
                       rolle="aporia-planer", quelle="v0a-pilot", schluessel="v0a-json-01")
        job, error = auftraege.anlegen(request)
        assert job and not error, error
        duplicate, error = auftraege.anlegen(request)
        assert duplicate["auftrag_id"] == job["auftrag_id"] and error.startswith("J04")
        write(output, "12")
        assert not validate(output)
        failure, _ = fehlerbuch.erfassen("v0a-pilot", "Programmfehler",
                                          "anzahl has JSON type string; integer required",
                                          auftrag_id=job["auftrag_id"])
        assert failure
        evidence = {
            "failure_id": failure,
            "base_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
            "artifact": output.name,
        }
        _, error = auftraege.status_setzen(
            job["auftrag_id"], job["status"], checkpoint=evidence)
        assert not error, error
        print("Fehlerreferenz und Basisrevision dauerhaft im Auftrag gespeichert", flush=True)
    elif phase in ("interrupt", "resume"):
        job, = auftraege.liste()
        evidence = job["checkpoints"][-1]["stand"]
        assert evidence["artifact"] == output.name
        # The isolated pilot uses a server-selected fixture identity.
        assert (job["projekt_id"], job["rolle"]) == (project, "aporia-planer")
        assert hashlib.sha256(output.read_bytes()).hexdigest() == evidence["base_sha256"]
        assert not validate(output)
        corrected = root / "korrigiert.json"
        write(corrected, 12)
        assert validate(corrected)
        revision = hashlib.sha256(corrected.read_bytes()).hexdigest()
        receipt = f'v0a:{job["auftrag_id"]}:{evidence["failure_id"]}'
        payload = {
            "stufe": "L1", "muster": "JSON anzahl Ganzzahl",
            "nachher": "anzahl muss als JSON-Ganzzahl geschrieben werden.",
            "vorher": "anzahl als String", "test": f"Validator bestanden; SHA-256 {revision}",
            "projekt": project, "rolle": consumer, "uebergabe_id": receipt,
        }
        candidate, status = lernbuch.vorschlagen(**payload)
        assert candidate, status
        if phase == "interrupt":
            assert not status and len(job["checkpoints"]) == 1
            print(f"Kandidat {candidate} gespeichert, Abbruch vor dem Übernahmebeleg", flush=True)
            os._exit(73)
        assert status == "bereits uebernommen"
        assert len(job["checkpoints"]) == 1
        assert candidate and lernbuch.vorschlagen(**payload)[0] == candidate
        assert len(lernbuch.liste("vorschlag")) == 1
        assert not lernbuch.korrekturen_fuer(project, consumer, "JSON anzahl")
        assert lernbuch.freigeben(candidate, "").startswith("F01")
        _, error = auftraege.status_setzen(
            job["auftrag_id"], job["status"],
            checkpoint={"uebergabe": payload, "kandidat": candidate})
        assert not error, error
        assert not lernbuch.freigeben(candidate, "simulierte Pilotfreigabe")
        print("Fehler, Korrektur, Kandidat und simulierte Freigabe belegt", flush=True)
    else:
        job, = auftraege.liste()
        receipt = job["checkpoints"][-1]["stand"]
        assert lernbuch.vorschlagen(**receipt["uebergabe"])[0] == receipt["kandidat"]
        changed = dict(receipt["uebergabe"], test="andere korrigierte Revision")
        candidate, error = lernbuch.vorschlagen(**changed)
        assert candidate is None and "abweichendem Inhalt" in error
        print("Übernahmebeleg nach Prozesswechsel gelesen, Wiederholung und Konflikt geprüft")
        query = "JSON anzahl"
        assert not lernbuch.korrekturen_fuer("FREMDPROJEKT", consumer, query)
        assert not lernbuch.korrekturen_fuer(project, "aporia-auswerter", query)
        correction = lernbuch.korrekturen_fuer(project, consumer, query)
        assert "JSON-Ganzzahl" in correction
        write(output, "37")
        assert not validate(output)
        write(output, int("37") if "JSON-Ganzzahl" in correction else "37")
        assert validate(output)
        entries = lernbuch.liste("freigegeben")
        assert len(entries) == 1
        anonymous = bool(lernbuch.korrekturen_fuer(project, "", query))
        print("Neuer Prozess: Baseline fehlerhaft, deterministische Anwendung bestanden")
        assert not anonymous
        assert not lernbuch.zuruecknehmen(entries[0][0])
        assert not lernbuch.korrekturen_fuer(project, consumer, query)
        print("Widerruf wirksam")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nexus", type=Path)
    parser.add_argument("--root", type=Path)
    parser.add_argument("--phase", choices=("prepare", "interrupt", "resume", "consume"))
    options = parser.parse_args()
    if options.phase:
        if not options.root or not (options.root / ".v0a-test").is_file():
            parser.error("isolated pilot directory required")
        run(options.nexus.resolve(), options.root, options.phase)
    else:
        with tempfile.TemporaryDirectory(prefix="nexus-v0a-") as directory:
            root = Path(directory)
            (root / ".v0a-test").touch()
            nexus = root / "NEXUS"
            nexus.mkdir()
            for name in ("auftraege.py", "fehlerbuch.py", "lernbuch.py", "datenfilter.py"):
                shutil.copyfile(options.nexus / name, nexus / name)
            shutil.copytree(options.nexus / "vertraege", nexus / "vertraege")
            (root / "Agenten").mkdir()
            shutil.copyfile(options.nexus.parent / "Agenten/editor_tool.py", root / "Agenten/editor_tool.py")
            for name in ("NEXUS_V0A_ATOMARE_UEBERGABE.patch", "NEXUS_V0A_FREIGABEGRENZEN.patch"):
                patch = Path(__file__).resolve().with_name(name)
                subprocess.run(["git", "apply", "--ignore-space-change", str(patch)], cwd=root, check=True)
            for phase in ("prepare", "interrupt", "resume", "consume"):
                result = subprocess.run(
                    [sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()),
                     str(nexus), "--root", directory, "--phase", phase], timeout=30)
                expected = 73 if phase == "interrupt" else 0
                if result.returncode != expected:
                    raise SystemExit(f"{phase}: Exitcode {result.returncode}, erwartet {expected}")
