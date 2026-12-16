"""Restore a Caribou section from Git and a verified, public STEP object."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
STORE = "https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/"


def restore(name, target, objects):
    manifest = json.loads((ROOT / "assembly.json").read_bytes())
    section, = [s for s in manifest["sections"] if s["id"] == name]
    if section["source"] != f"solidcraft/{name}.json":
        raise ValueError("Unexpected source path")
    source = (ROOT / section["source"]).read_bytes()
    doc = json.loads(source)
    feature, = [f for f in doc["features"] if f["type"] == "import"]
    key, size = section["sha256"], section["bytes"]
    if not re.fullmatch("[0-9a-f]{64}", key) or not 0 < size <= 16 * 1024**2:
        raise ValueError("Invalid object metadata")
    path = f"blobs/{key}.step"
    if (feature.get("step_blob") != path or feature.get("step") != ""
            or feature.get("records") is not None or feature.get("records_blob")):
        raise ValueError("Geometry does not match the manifest")
    if objects:
        stream = (objects / key).open("rb")
    else:
        stream = urllib.request.urlopen(STORE + key, timeout=60)
    with stream:
        data = stream.read(size + 1)
    if len(data) != size or hashlib.sha256(data).hexdigest() != key:
        raise ValueError("Object length or SHA-256 mismatch")
    with zipfile.ZipFile(target, "x") as package:
        for entry, content in ((path, data), ("document.json", source),
                                ("container.json", b'{"format":"solidcraft-container/1"}')):
            package.writestr(zipfile.ZipInfo(entry), content, zipfile.ZIP_DEFLATED)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("section", choices=["frame", "mounts-and-guides", "landing-gear"])
    cli.add_argument("output", type=Path, help="New .sc file (never overwritten)")
    cli.add_argument("--objects", type=Path, help="Offline directory of objects by digest")
    args = cli.parse_args()
    restore(args.section, args.output, args.objects)
