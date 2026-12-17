# Caribou PT1.5 — mechanical CAD beta

[Download the complete aircraft · 22,742 bodies · 99 MB](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-assemblies-v1/sha256/d6b85169ed3b3230012ad8705862fff5f37db8cb23ec5bb912ff138e3a4e5819?download=Caribou-PT15-Full.sc) · [Lightweight layout](layout/) · [Open Shared CAD](https://app.arrowair.com/#/caribou/overview/cad)

The complete download is a fixed release. The ten editable sections below share its coordinates.
For the latest changes, restore the relevant section at the Git revision you want.

[Download the 173-body airframe baseline](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/81606ebb482f8c429a0f91a6a33cca0429c46189def4071bcdfa0206973bbed8?download=Caribou-PT15-Airframe-173.sc) (8.5 MB, SolidCraft .sc) or [open Arrow Shared CAD](https://app.arrowair.com/#/caribou/overview/cad). The download combines the three imports in one editable document. It is a fixed snapshot, not a live copy of later changes to these sections. This is a design review baseline, **not** a complete assembly or manufacturing release.

| Section | Baseline bodies | Contents |
| --- | ---: | --- |
| [Frame](solidcraft/frame.json) | 63 | Plates, tubes, clamps and adapters |
| [Mounts and guides](solidcraft/mounts-and-guides.json) | 20 | Mounts, battery guides and latches |
| [Landing gear](solidcraft/landing-gear.json) | 90 | Corner plates, tubes, seats, tees and end caps |
| [Propulsion](solidcraft/propulsion.json) | 1092 | 02 Propulsion (including 6 sheets) |
| [Power](solidcraft/power.json) | 14555 | 03 Power (including 8568 sheets) |
| [Avionics](solidcraft/avionics.json) | 2818 | 04 Avionics CMAIN (including 295 sheets) |
| [Sensors](solidcraft/sensors.json) | 20 | 05 Sensors |
| [Harness](solidcraft/harness.json) | 1940 | 08 Harness |
| [Fasteners](solidcraft/fasteners.json) | 1288 | 09 Fasteners |
| [Longshot](solidcraft/longshot.json) | 856 | 10 Longshot |

The source is Arrow's PT1.5 Fusion assembly, exported as STEP in common coordinates (mm). These imports retain assembly placement, not Fusion's feature history. New SolidCraft features are editable. The other seven sections are excluded pending review of supplier geometry and source provenance. Some imported material labels (e.g. `Stahl`) are placeholders. Do not use them as material specifications or for mass estimates. See the [repository licence](../../LICENSE).

### Baseline review notes

The first three sections make up the 173-solid airframe. The complete model contains 13,873 closed bodies and 8,869 sheets. SolidCraft 0.65.0 reports two existing import warnings (frame and mounts), none for the landing gear. An interference check found 22 overlapping pairs **within** the landing gear and five in the existing frame and mounts. No landing-gear part overlapped the other two sections in that check. These are observations about the source model, not a clearance or fit certification.

## Restore without an Arrow account

From the repository root, with Python 3.9 or later:

```sh
python3 pt1.5/cad/restore.py frame frame.sc
python3 pt1.5/cad/restore.py mounts-and-guides mounts.sc
python3 pt1.5/cad/restore.py landing-gear landing-gear.sc
python3 pt1.5/cad/restore.py sensors sensors.sc
```

The seven native sections (propulsion, power, avionics, sensors, harness, fasteners, longshot)
reference records in the complete release, not a second library of parts. Restore verifies the archive
and the selected record. For offline restore, name the downloaded aircraft after its SHA-256
(`d6b85169ed3b3230012ad8705862fff5f37db8cb23ec5bb912ff138e3a4e5819`) in the `--objects` directory.

For the three airframe sections: The [manifest](assembly.json) pins the byte count and SHA-256 of each STEP file. The script reads only the selected object from [Arrow Storage](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/c5a1d0c437955ef766d64c6729257f6b61f31ecc9c8479a875f72e888a6e7286) and verifies it before creating a new file. For offline use, save each object under its digest (no extension) in one directory and pass `--objects PATH`. The base URL is in [restore.py](restore.py); append the digest for the desired section.

## Contribute

Work on one section at a time. Keep the original import as it is: its file name, blob reference, imported bodies and their STEP offsets. On top of it you can add features, add parts and move parts. Check the result in the editor and propose the changed JSON in a PR. Describe the reason for the change and the checks you ran. Do not commit STEP payloads, generated packages or caches. A replacement or additional import needs a separate source and redistribution review.

Julius and Alperen review CAD pull requests (Thomas is the backup) and aim to respond within 3 days. A first-time contributor's checks start after a maintainer approves them.

### New parts and moves

The CAD check accepts these changes, made in [Arrow Shared CAD](https://app.arrowair.com/#/caribou/overview/cad) (Edit a copy) or desktop SolidCraft:

- **New part:** New Component in the section, then sketch, extrude and other features. Name it with its part number (`ST-MOUNT-006-Bay_Plate`); a color and part properties are fine. Its geometry comes from SolidCraft features: no new imports, files or links.
- **Move:** move or drag any placement, imported parts included: a plain move and turn, no scale or mirror. Frame, Mounts and guides and Landing gear hold their imported parts in one rigid group: choose **Unlock Contents** on the section first. The PR summary names the unlocked group.
- **Another placement:** Copy (paste as an instance) of a part with its own bodies, such as a seventh battery guide, or of a new part.
- **Joints:** a joint or Rigid Group that attaches a new part.
- **Make this one independent** in Arrow Shared CAD, as before.

Deleting parts or placements, renaming or re-parenting existing ones and new rigid groups are refused. The PR's change summary lists new parts, moves (mm and degrees) and added placements. Check them with Review in 3D before approving. Limits per PR: 64 new parts, 256 new placements, 256 new joints.

## Linked components

Activate the component at the placement you want to edit before adding a feature. An edit to a shared definition affects every placement. The original STEP objects stay intact. The editable documents determine which imported bodies to reuse and how to place them.

| Section | Shared definition | Placements |
| --- | --- | ---: |
| Frame | `ST-ADAPT-003` folding arm adapter (three bodies together) | 6 |
| Frame | `ST-PLATE-001` top plate (rear turned over) | 2 |
| Frame | `ST-PLATE-003` bottom plate (rear rotated 180° in plane) | 2 |
| Frame | `ST-TUBE-001` long frame tube | 2 |
| Frame | `ST-TUBE-002` cross tube | 2 |
| Mounts and guides | `ST-MOUNT-004-BatGuide_v4_B` battery guide | 6 |

**Bottom plate change:** The front plate is the reference. The rear now uses its hole pattern, shifting six rear hole centers by 0.01 mm compared with the raw import. Diameters are unchanged. The table uses assembly coordinates (mm) and signs for both sides of the centerline.

| Diameter | Original rear (X, Y) | Linked rear (X, Y) |
| ---: | --- | --- |
| 4.5 | (−335, −865) | (−335, −864.99) |
| 4.5 | (−226.99, −973) | (−227, −973) |
| 4.1 | (−72.88, −602) | (−72.87, −602) |
| 4.1 | (72.87, −602) | (72.88, −602) |
| 4.5 | (227, −973) | (226.99, −973) |
| 4.5 | (335, −864.99) | (335, −865) |

If your draft predates these links, download it before starting a fresh copy. Reapply your feature to the shared component; old drafts still refer to separate definitions.

### Verify linked edits

From the repository root, with SolidCraft CLI (tested with 0.65.0):

```sh
python3 -B pt1.5/cad/check_links.py
```

Use `--cli PATH` for a local executable, `--objects PATH` for offline use or `--section frame` to check only the frame. This test covers the frame and mounts, not the landing gear. It scales one body per shared definition by 1% in temporary copies, then saves and reopens them. Expect 14 changed frame bodies (one per adapter, both pairs of plates and both pairs of tubes) and six changed guides. It does not edit the source or test manufacturing fit.
