# Caribou PT1.5 — mechanical CAD beta

Open [SolidCraft](https://cad.arrowair.com) and load a restored section, or edit it in Arrow Shared CAD once the beta is enabled. This is a design review baseline, **not** a complete assembly or manufacturing release.

| Section | Baseline bodies | Contents |
| --- | ---: | --- |
| [Frame](solidcraft/frame.json) | 63 | Plates, tubes, clamps and adapters |
| [Mounts and guides](solidcraft/mounts-and-guides.json) | 20 | Mounts, battery guides and latches |

The source is Arrow's PT1.5 Fusion assembly, exported as STEP in common coordinates (mm). These imports retain assembly placement, not Fusion's feature history. New SolidCraft features are editable. The other eight sections are excluded pending review of supplier geometry and source provenance. Some imported material labels (e.g. `Stahl`) are placeholders. Do not use them as material specifications or for mass estimates. See the [repository licence](../LICENSE).

## Restore without an Arrow account

From the repository root, with Python 3.9 or later:

```sh
python3 cad/restore.py frame frame.sc
python3 cad/restore.py mounts-and-guides mounts.sc
```

The [manifest](assembly.json) pins the byte count and SHA-256 of each STEP file. The script reads only the selected object from [Arrow Storage](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/c5a1d0c437955ef766d64c6729257f6b61f31ecc9c8479a875f72e888a6e7286) and verifies it before creating a new file. For offline use, save each object under its digest (no extension) in one directory and pass `--objects PATH`. The base URL is in [restore.py](restore.py); append the digest for the desired section.

## Contribute

Work on one section at a time. Keep the original import, file name, placement and blob reference intact. Add features on top, check the result in the editor, and propose the changed JSON in a PR. Describe the reason for the change and the checks you ran. Do not commit STEP payloads, generated packages or caches. Replacement imports need a separate source and redistribution review.

## Linked battery guides

In **Mounts and guides**, the six `ST-MOUNT-004-BatGuide_v4_B` placements share one component. Activate the guide component at any placement before adding a feature. A component edit affects all six guides, including the three rotated placements on the other side. The assembly still has 20 bodies. Linking changes neither the STEP object nor the cable path.

If your draft predates the link, download it before starting a fresh copy. Reapply the feature to the shared component; old drafts still refer to the separate definitions.

To check this baseline with SolidCraft CLI (tested with 0.65.0), run:

```sh
python3 -B cad/check_guides.py
```

Use `--cli PATH` for a local executable or `--objects PATH` for offline use. The check scales a guide by 1% in a temporary copy, saves and reopens it, and verifies that only the six guides changed. It never writes the test edit to the source.
