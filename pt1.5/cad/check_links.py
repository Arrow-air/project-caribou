"""Verify linked component edits after a temporary save and reopen."""
import argparse
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from restore import restore


FACTOR = 1.01
# Part prefix -> (placement count, bodies in each definition).
SECTIONS = {
    "frame": (63, {
        "ST-ADAPT-003-": (6, 3),
        "ST-PLATE-001-": (2, 1),
        "ST-PLATE-003-": (2, 1),
        "ST-TUBE-001-": (2, 1),
        "ST-TUBE-002-": (2, 1),
    }),
    "mounts-and-guides": (20, {"ST-MOUNT-004-BatGuide_v4_B": (6, 1)}),
    "landing-gear": (43, {
        "ST-LG-009-": (6, 1),
        "ST-LG-011-": (6, 1),
        "ST-LG-012-": (6, 1),
        "ST-LG-028-": (4, 1),
    }),
}


def same(a, b):
    """Equal measurements: counts exactly; lengths, areas and volumes within 1e-9 (relative or
    absolute). A save and reopen can move a bound by about 1e-13 mm from one run to the next."""
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
    return a == b


def inspect(cli, model, count):
    report = model.with_suffix(".json")
    subprocess.run([cli, "eval", model, "--quiet", "--json-out", report], check=True)
    data = json.loads(report.read_bytes())
    if any(item["error"] for item in data["timeline"]):
        raise ValueError("Model failed to rebuild")
    bodies = {b["name"]: b for b in data["bodies"]}
    if len(data["bodies"]) != count or len(bodies) != count or not all(b["closed"] for b in bodies.values()):
        raise ValueError(f"Expected {count} distinct closed bodies")
    return bodies


def check(cli, objects, work, section):
    count, groups = SECTIONS[section]
    base, edited = work / "base.sc", work / "edited.sc"
    restore(section, base, objects)
    with ZipFile(base) as package:
        doc = json.loads(package.read("document.json"))
    root, = [o["name"] for o in doc["occurrences"] if o["parent"] == 0]
    before = inspect(cli, base, count)
    steps = []
    expected = set()
    for prefix, (quantity, size) in groups.items():
        names = [n for n in doc["body_components"] if n.startswith(prefix)]
        components = {doc["body_components"][n] for n in names}
        if len(names) != size or len(components) != 1:
            raise ValueError(f"Expected one shared definition for {prefix}")
        component, = components
        places = [o for o in doc["occurrences"] if o["component"] == component]
        if len(places) != quantity or not all(p["name"].startswith(prefix) for p in places):
            raise ValueError(f"Expected {quantity} placements of {prefix}")
        # Edit through the last placement, not the original. The adapter has
        # three bodies; only the first one should change in each placement.
        body = min(names, key=len)
        targets = {n for n in before if n == body or n.startswith(f"{body} ({root}/")}
        if len(targets) != quantity or sum(n.startswith(prefix) for n in before) != quantity * size:
            raise ValueError(f"Unexpected bodies for {prefix}")
        expected.update(targets)
        steps.extend([
            {"command": "component.activate", "params": {"component": component, "occurrence": places[-1]["id"]}},
            {"command": "solid.scale", "params": {"bodies": [body], "factor": FACTOR, "about": "centre"}},
        ])
    commands = work / "commands.json"
    commands.write_text(json.dumps(steps))
    subprocess.run([cli, "run", commands, "--in", base, "--save", edited, "--quiet"], check=True)
    after = inspect(cli, edited, count)
    if before.keys() != after.keys():
        raise ValueError("Bodies changed identity after reopening")
    for name, old in before.items():
        new = after[name]
        if name in expected:
            if not math.isclose(new["volume_mm3"], old["volume_mm3"] * FACTOR ** 3, rel_tol=1e-7):
                raise ValueError(f"Edit not propagated to {name}")
        else:
            for key in ("volume_mm3", "area_mm2", "bbox", "center_of_mass", "faces", "edges", "vertices"):
                if not same(old[key], new[key]):
                    raise ValueError(f"Unexpected change to {name}: {key}")
    print(f"{section}: {len(expected)} changed, {count - len(expected)} unchanged after save and reopen.")


def main(default=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="solidcraft-cli", help="SolidCraft CLI executable")
    parser.add_argument("--objects", type=Path, help="Offline directory of objects by digest")
    parser.add_argument("--section", choices=SECTIONS, default=default, help="By default check all three sections")
    args = parser.parse_args()
    sections = [args.section] if args.section else SECTIONS
    for section in sections:
        with TemporaryDirectory() as directory:
            check(args.cli, args.objects, Path(directory), section)


if __name__ == "__main__":
    main()
