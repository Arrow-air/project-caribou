# Caribou PT1.5 — mechanical CAD beta

[Download the complete aircraft · 21,822 bodies · 83 MB](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-assemblies-v1/sha256/59a6169727c10d079522c4421594e391924417a31eb39ac24a03e47ac6deaffa?download=Caribou-PT15-Full.sc) · [Lightweight layout](layout/) · [Open Shared CAD](https://app.arrowair.com/#/caribou/overview/cad)

The complete download is a fixed release. The nine editable sections below share its coordinates.
For the latest changes, restore the relevant section at the Git revision you want.

[Download the 126-body airframe baseline](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/170429d1f8744f9c8f1b77fab3201a5c2e60aeee2f8f9e554453ec052070e9b5?download=Caribou-PT15-Airframe-126.sc) (3.9 MB, SolidCraft .sc) or [open Arrow Shared CAD](https://app.arrowair.com/#/caribou/overview/cad). The download combines the three imports in one editable document. It is a fixed snapshot, not a live copy of later changes to these sections. This is a design review baseline, **not** a complete assembly or manufacturing release.

| Section | Baseline bodies | Contents |
| --- | ---: | --- |
| [Frame](solidcraft/frame.json) | 63 | Plates, tubes, clamps and adapters |
| [Mounts and guides](solidcraft/mounts-and-guides.json) | 20 | Mounts, battery guides and latches |
| [Landing gear](solidcraft/landing-gear.json) | 43 | Corner plates, legs, seats, tees, skid tubes and foam, wire ropes, sleeves and end caps |
| [Propulsion](solidcraft/propulsion.json) | 1092 | 02 Propulsion (including 6 sheets) |
| [Power](solidcraft/power.json) | 14556 | 03 Power (including 8568 sheets) |
| [Avionics](solidcraft/avionics.json) | 2818 | 04 Avionics CMAIN (including 295 sheets) |
| [Sensors](solidcraft/sensors.json) | 20 | 05 Sensors |
| [Harness](solidcraft/harness.json) | 1940 | 08 Harness |
| [Fasteners](solidcraft/fasteners.json) | 1270 | 09 Fasteners |

These imports retain assembly placement (common coordinates, mm), not Fusion's feature history. New SolidCraft features are editable. Some imported material labels (e.g. `Stahl`) are placeholders. Do not use them as material specifications or for mass estimates. See the [repository licence](../../LICENSE).

### Source: the 17 Dec 2026 baseline (the last import from Fusion)

From 17 Dec 2026 the sections here are the source of truth for Caribou PT1.5; changes are made in SolidCraft (Arrow Shared CAD or desktop) and proposed as pull requests, not in Fusion.

They come from Julius's STEP export of the build site's state: `Caribou_PT1.5_full_assembly.step` (AP214, mm, names and colors; SHA-256 `4ae0e24164b16f76572ecc30df941844731102377898d65a72e3eda8d683688b`, 299,500,569 bytes; shared as `Caribou_PT1.5_full_assembly_step_2026-12-17.zip`, SHA-256 `04fc23622e506119d3971833977f28496b8964ab73f66a8383c7576601361ffc`). His notes: the v4.2h STEP of 27 Oct with every part number that differs from the build site (v4.2i of 24 Nov, the fixes after it and the skid foam of 17 Dec) brought to the site's state:

- **Landing gear:** ST-LG-008 TPU pads removed; ST-LG-028 skid foam new (closed-cell pipe insulation ID 40 / OD 80, four pieces of 846.6 mm); ST-LG-009 legs 464.7 mm with square ends; ST-LG-011 seats and ST-LG-012 tees as the PH S14 and PH S1 vendor models; ST-LG-015 three wire ropes through the tees' leg cross holes (was six with turnbuckles, now along the bottom); ST-LG-017 six sleeves at the outer cross-hole mouths; ST-LG-014 turnbuckles and ST-LG-016 thimbles removed. The old top wire anchors went with them: ST-LG-007 lugs and ST-LG-013 clamp blocks.
- **Frame:** ST-ADAPT-003 folding adapters as the PH S18 vendor model (three solids).
- **Mounts:** ST-MOUNT-004 battery guide B: lead window, open at the bracket end.
- **Power:** EL-PASSIVE-001 heatsink plate 0.187 in (4.75 mm) with countersunk holes and EL-PASSIVE-003 heatsink with the two M3 holes, in all six CBC systems. The export updated only one of them; at Julius's request (18 Dec) the other five placements use that system's definition, so all six are the same. The sixth battery, hidden in Fusion before, is shown.
- **Fasteners:** removed ST-FAST-016, -017, -020 and -026 (and the M4x12, M6x35, nyloc M6 and DIN 125 M6 parts of the old wire anchors); new ST-FAST-052 M4x16 (24), -053 M4x35 (12), -054 BHCS M8x15 (12), -058 disc spring M8 (12), -059 FHCS M4x14 (24); -001, -019, -021 and -024 moved; -029 nyloc M4 now 36. The new fasteners are drawn from outlines (head and shank, no thread) and the ropes as 3.2 mm rods.

Propulsion, avionics, sensors and harness are unchanged (byte-identical documents and geometry).

**Section 10 removed (18 Dec 2026):** at Julius's request, the Longshot section (the Longshot test battery pack, 856 bodies) is no longer part of the model. It sat in the battery bay where the sixth Tattu pack is now shown, and Julius's STEP has no Longshot: the section had been carried over from the 15–16 Dec release. The complete download is a new release without it; nothing else changed. The 17 Dec release with it (`7ff1754f8b2b0ff3c3cb8053e908b7ba4cf0998a199d453a1357c1287bc69c1d`, 22,678 bodies) stays available for older revisions.

Each section was imported with SolidCraft CLI 0.65.0, as the earlier sections were, and checked against the STEP with OpenCascade (every solid's position and volume; in Power, apart from the five CBC heatsink sets updated on 18 Dec) and with the SolidCraft 0.67.0 that Arrow runs. Two kinds of solids in Power can't be read closed as the export encodes them, so the earlier encoding of the same unchanged parts is used: nine package bodies on the CBC boards (102 placements; their shapes match within 0.005 mm) from the Fusion export of 15 Dec, and the battery from its 15 Dec re-expression (placed six times). Everything else is the export's own geometry.

### Baseline review notes

The first three sections make up the 126-solid airframe. The complete model contains 12,953 closed bodies and 8,869 sheets. SolidCraft reports the export's tolerance warnings as import warnings in each section. An interference check of the airframe (SolidCraft 0.67.0) found 16 overlapping pairs **within** the landing gear (each rope in its sleeve, the foam on the skid tubes, each seat on its base plate), four between frame and mounts and three within the frame (two of them the new folding adapter against the mid adapter). 26 rope-to-tee pairs could not be checked: the boolean fails where the ropes, drawn as rods, pass through the tees' cross holes. No landing-gear part overlapped the frame or mounts. These are observations about the source model, not a clearance or fit certification.

## Restore without an Arrow account

From the repository root, with Python 3.9 or later:

```sh
python3 pt1.5/cad/restore.py frame frame.sc
python3 pt1.5/cad/restore.py mounts-and-guides mounts.sc
python3 pt1.5/cad/restore.py landing-gear landing-gear.sc
python3 pt1.5/cad/restore.py sensors sensors.sc
```

The six native sections (propulsion, power, avionics, sensors, harness, fasteners)
reference records in the complete release, not a second library of parts. Restore verifies the archive
and the selected record. For offline restore, name the downloaded aircraft after its SHA-256
(`59a6169727c10d079522c4421594e391924417a31eb39ac24a03e47ac6deaffa`) in the `--objects` directory.

For the three airframe sections: The [manifest](assembly.json) pins the byte count and SHA-256 of each STEP file. The script reads only the selected object from [Arrow Storage](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/0f66c4162ffb75825a98ced725011976f0fee678287e9e15fbf3417a78bedb00) and verifies it before creating a new file. For offline use, save each object under its digest (no extension) in one directory and pass `--objects PATH`. The base URL is in [restore.py](restore.py); append the digest for the desired section.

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
| Frame | `ST-ADAPT-003` folding arm adapter (its three vendor solids together) | 6 |
| Frame | `ST-PLATE-001` top plate (rear turned over) | 2 |
| Frame | `ST-PLATE-003` bottom plate (rear rotated 180° in plane) | 2 |
| Frame | `ST-TUBE-001` long frame tube | 2 |
| Frame | `ST-TUBE-002` cross tube | 2 |
| Mounts and guides | `ST-MOUNT-004-BatGuide_v4_B` battery guide | 6 |
| Landing gear | `ST-LG-009` leg, `ST-LG-011` seat, `ST-LG-012` tee, `ST-LG-017` sleeve | 6 each |
| Landing gear | `ST-LG-028` skid foam | 4 |

The landing gear's are as the STEP places one part several times. Other repeated parts (adapters, beams, clamps, guides A, latch clips) are shared the same way.

**Bottom plate change:** The front plate is the reference. The rear now uses its hole pattern, shifting six rear hole centers by 0.01 mm compared with the raw import. Diameters are unchanged. The table uses assembly coordinates (mm) and signs for both sides of the centerline.

| Diameter | Original rear (X, Y) | Linked rear (X, Y) |
| ---: | --- | --- |
| 4.5 | (−335, −865) | (−335, −864.99) |
| 4.5 | (−226.99, −973) | (−227, −973) |
| 4.1 | (−72.88, −602) | (−72.87, −602) |
| 4.1 | (72.87, −602) | (72.88, −602) |
| 4.5 | (227, −973) | (226.99, −973) |
| 4.5 | (335, −864.99) | (335, −865) |

If your draft predates these links, download it before starting a fresh copy. Reapply your feature to the shared component; old drafts still refer to separate definitions. A draft made on the earlier (16 Dec) imports doesn't apply to these: start a fresh copy and reapply the edit.

### Verify linked edits

From the repository root, with SolidCraft CLI (tested with 0.65.0 and 0.67.0):

```sh
python3 -B pt1.5/cad/check_links.py
```

Use `--cli PATH` for a local executable, `--objects PATH` for offline use or `--section frame` to check only the frame. It scales one body per shared definition by 1% in temporary copies, then saves and reopens them. Expect 14 changed frame bodies (one per adapter, both pairs of plates and both pairs of tubes), six changed guides and 22 landing-gear bodies (six legs, seats and tees, four foam pieces); every other body measures as before (to 1e-9). It does not edit the source or test manufacturing fit.
