"""Build a PT1.5 layout reference using only a CSV and SolidCraft primitives.

The marker dimensions are illustrative. Never use this file to cut parts,
check clearance, estimate mass, or infer routing or swept volumes.
"""
import argparse
import csv
import json
import math
from pathlib import Path
import subprocess
import tempfile

CSV = Path(__file__).with_name("placements.csv")
LAYERS = {"propulsion": "02 Propulsion", "power": "03 Power",
            "avionics": "04 Avionics", "sensors": "05 Sensors",
            "harness": "08 Harness", "fasteners": "09 Fasteners",
            "longshot": "10 Longshot"}
DEFAULT = ("propulsion", "power", "avionics", "sensors", "longshot")
AIRFRAME_SHA = "81606ebb482f8c429a0f91a6a33cca0429c46189def4071bcdfa0206973bbed8"


def layout(layers, start=1, count=60):
    steps = []

    def add(command, **params):
        steps.append({"command": command, "params": params})

    with CSV.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))

    for layer in layers:
        data = [r for r in rows if r["section"] == layer]
        detail = layer in ("harness", "fasteners")
        if detail:
            data = data[start - 1:start - 1 + count]
        if not data:
            raise ValueError("No locations selected for " + layer)
        add("component.create", parent=0, name="REF - " + LAYERS[layer])
        for row in data:
            kind = row["kind"]
            if kind == "extension":
                continue  # Cable bounds are in the CSV, not a cable route.
            x, y, z, dx, dy, dz = [float(row[k + "_mm"]) for k in ("x", "y", "z", "dx", "dy", "dz")]
            if not all(math.isfinite(v) for v in (x, y, z, dx, dy, dz)) or min(dx, dy, dz) <= 0:
                raise ValueError("Invalid placement")
            label = f"REF {kind} {int(row['index']):02d}"
            attrs = dict(name=label, body_name=label, operation="new")
            if kind == "rotor":
                # Nominal 63-inch diameter. Ring thickness is just for visibility.
                radius = 63 * 25.4 / 2
                add("solid.cylinder", radius=radius, height=6, base=[x, y, z - 3], **attrs)
                add("solid.cylinder", radius=radius - 10, height=10, base=[x, y, z - 5],
                    operation="cut", targets=[label], name=label + " opening")
            elif kind == "motor":
                add("solid.cylinder", radius=80, height=dz, base=[x, y, z - dz / 2], **attrs)
            else:
                if detail:
                    dx = dy = dz = 6 if layer == "harness" else 4
                add("solid.box", center=[x, y, z], length=dx, width=dy, height=dz, **attrs)
        add("component.activate", component=0)
    return steps


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("out", type=Path, help="New .sc file (will not overwrite)")
    ap.add_argument("--cli", default="solidcraft-cli")
    ap.add_argument("--airframe", type=Path, help="Optional unedited 173-body baseline")
    ap.add_argument("--layers", nargs="+", choices=LAYERS, default=DEFAULT)
    ap.add_argument("--start", type=int, default=1, help="First marker per detail layer (1-based)")
    ap.add_argument("--count", type=int, default=60, help="Markers per detail layer (1 to 200)")
    args = ap.parse_args()
    if args.out.suffix != ".sc" or args.out.exists():
        ap.error("Choose an unused .sc filename")
    if args.start < 1 or not 1 <= args.count <= 200 or len(set(args.layers)) != len(args.layers):
        ap.error("Choose a valid range and distinct layers")
    steps = layout(args.layers, args.start, args.count)
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        script = folder / "reference.json"
        script.write_text(json.dumps(steps), encoding="utf-8")
        cmd = [args.cli, "run", str(script), "--param-check", "strict", "--quiet"]
        if args.airframe:
            import hashlib
            raw = args.airframe.read_bytes()
            if hashlib.sha256(raw).hexdigest() != AIRFRAME_SHA:
                ap.error("Expected the original, unmodified three-section baseline")
            baseline = folder / "Airframe.sc"
            baseline.write_bytes(raw)
            cmd.extend(["--in", str(baseline)])
        result = folder / args.out.name
        subprocess.run(cmd + ["--save", str(result)], check=True)
        report = folder / "check.json"
        subprocess.run([args.cli, "eval", str(result), "--quiet", "--json-out", str(report)], check=True)
        data = json.loads(report.read_bytes())
        expected = {s["params"]["body_name"] for s in steps if "body_name" in s["params"]}
        bodies = data["bodies"]
        if (any(t.get("error") or t.get("rolled_back") for t in data["timeline"])
                or any(not b["closed"] for b in bodies)
                or not expected.issubset({b["name"] for b in bodies})
                or len(bodies) != len(expected) + (173 if args.airframe else 0)):
            raise ValueError("Unexpected geometry after reopen")
        with args.out.open("xb") as dest:
            dest.write(result.read_bytes())
        print(f"{args.out}: {len(expected)} reference markers, {len(bodies)} total bodies")


if __name__ == "__main__":
    main()
