"""Restore a Caribou section from Git and the verified public geometry."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
STORE = "https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/"


ARCHIVE = '75aab957b69cd4ed6b333f31ec34f9d86c1812713623c168615ce31038a7d559'
ASSEMBLIES = 'https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-assemblies-v1/sha256/'
EMPTY = hashlib.sha256(b"").hexdigest()


def aircraft_record(key, size, objects):
    if objects:
        stream = (objects / ARCHIVE).open("rb")
    else:
        stream = urllib.request.urlopen(ASSEMBLIES + ARCHIVE, timeout=120)
    with stream:
        data = stream.read(90577025)
    if len(data) != 90577024 or hashlib.sha256(data).hexdigest() != ARCHIVE:
        raise ValueError("Aircraft length or SHA-256 mismatch")
    with zipfile.ZipFile(io.BytesIO(data)) as package:
        member = f"blobs/{key}.records"
        if package.getinfo(member).file_size != size:
            raise ValueError("Unexpected record length")
        return package.read(member)


def restore(name, target, objects):
    manifest = json.loads((ROOT / "assembly.json").read_bytes())
    section, = [s for s in manifest["sections"] if s["id"] == name]
    if section["source"] != f"solidcraft/{name}.json":
        raise ValueError("Unexpected source path")
    source = (ROOT / section["source"]).read_bytes()
    doc = json.loads(source)
    feature, = [f for f in doc["features"] if f["type"] == "import"]
    key, size = section["sha256"], section["bytes"]
    detail = section.get("kind") == "records"
    if not re.fullmatch("[0-9a-f]{64}", key) or not 0 < size <= (144 if detail else 16) * 1024**2:
        raise ValueError("Invalid object metadata")
    path = f"blobs/{key}.records" if detail else f"blobs/{key}.step"
    if (feature.get("step_blob") != (f"blobs/{EMPTY}.step" if detail else path) or feature.get("step") != ""
            or feature.get("records") is not None or feature.get("records_blob") != (path if detail else None)):
        raise ValueError("Geometry does not match the manifest")
    if detail:
        data = aircraft_record(key, size, objects)
    else:
        stream = (objects / key).open("rb") if objects else urllib.request.urlopen(STORE + key, timeout=60)
        with stream:
            data = stream.read(size + 1)
    if len(data) != size or hashlib.sha256(data).hexdigest() != key:
        raise ValueError("Object length or SHA-256 mismatch")
    with zipfile.ZipFile(target, "x") as package:
        if detail:
            package.writestr(zipfile.ZipInfo(f"blobs/{EMPTY}.step"), b"")
        for entry, content in ((path, data), ("document.json", source),
                                ("container.json", b'{"format":"solidcraft-container/1"}')):
            package.writestr(zipfile.ZipInfo(entry), content, zipfile.ZIP_DEFLATED)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("section", choices=[s["id"] for s in json.loads((ROOT / "assembly.json").read_bytes())["sections"]])
    cli.add_argument("output", type=Path, help="New .sc file (never overwritten)")
    cli.add_argument("--objects", type=Path, help="Offline directory of objects by digest")
    args = cli.parse_args()
    restore(args.section, args.output, args.objects)
