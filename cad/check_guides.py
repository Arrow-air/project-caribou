"""Check that a temporary edit reaches all six ST-MOUNT-004 guides and nothing else."""
import argparse
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from restore import restore


GUIDE = "ST-MOUNT-004-BatGuide_v4_B"
FACTOR = 1.01


def inspect(cli, model):
    report = model.with_suffix(".json")
    subprocess.run([cli, "eval", model, "--quiet", "--json-out", report], check=True)
    data = json.loads(report.read_bytes())
    if any(item["error"] for item in data["timeline"]):
        raise ValueError("Model failed to rebuild")
    bodies = {b["name"]: b for b in data["bodies"]}
    if len(data["bodies"]) != 20 or len(bodies) != 20 or not all(b["closed"] for b in bodies.values()):
        raise ValueError("Expected 20 distinct closed bodies")
    return bodies


def check(cli, objects, work):
    base, edited = work / "base.sc", work / "edited.sc"
    restore("mounts-and-guides", base, objects)
    with ZipFile(base) as package:
        doc = json.loads(package.read("document.json"))
    body, = [key for key in doc["body_components"] if key.startswith(GUIDE)]
    component = doc["body_components"][body]
    places = [o for o in doc["occurrences"] if o["component"] == component]
    if len(places) != 6 or not all(p["name"].startswith(GUIDE) for p in places):
        raise ValueError("Expected one guide definition with six placements")
    # Exercise a rotated placement, not the original body.
    front, = [p for p in places if "[BatGuide_LF_P]" in p["name"]]
    commands = work / "commands.json"
    commands.write_text(json.dumps([
        {"command": "component.activate", "params": {"component": component, "occurrence": front["id"]}},
        {"command": "solid.scale", "params": {"bodies": [body], "factor": FACTOR, "about": "centre"}},
    ]))
    before = inspect(cli, base)
    subprocess.run([cli, "run", commands, "--in", base, "--save", edited, "--quiet"], check=True)
    after = inspect(cli, edited)
    if before.keys() != after.keys() or sum(name.startswith(GUIDE) for name in before) != 6:
        raise ValueError("Expected the same bodies, including six guides, after reopening")
    for name, old in before.items():
        new = after[name]
        if name.startswith(GUIDE):
            expected = old["volume_mm3"] * FACTOR ** 3
            if not math.isclose(new["volume_mm3"], expected, rel_tol=1e-7):
                raise ValueError(f"Edit not propagated to {name}")
        else:
            for key in ("volume_mm3", "area_mm2", "bbox", "center_of_mass", "faces", "edges", "vertices"):
                if old[key] != new[key]:
                    raise ValueError(f"Unexpected change to {name}: {key}")
    print("Pass: 6 guides changed, 14 other bodies unchanged after save and reopen.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="solidcraft-cli", help="SolidCraft CLI executable")
    parser.add_argument("--objects", type=Path, help="Offline directory of objects by digest")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        check(args.cli, args.objects, Path(directory))
