# Caribou PT1.5 in SolidCraft

[Download the complete aircraft](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-assemblies-v1/sha256/59a6169727c10d079522c4421594e391924417a31eb39ac24a03e47ac6deaffa?download=Caribou-PT15-Full.sc) (83 MB). Use **File > Open** in desktop SolidCraft. This is one self-contained assembly with nine internal sections. The full file does not use the schematic markers below. Use the model tree to hide or activate sections. Save changes to a separate file. This is a snapshot, not a live link to the repository or a single-section draft.

The complete model is large enough to exceed browser storage or model cache limits. Opening it can take a while because SolidCraft has to rebuild it. Use the [lightweight layout](#lightweight-layout-reference) for a quick look.

| Section | Closed solids | Sheet bodies |
| --- | ---: | ---: |
| 01 Frame | 63 | 0 |
| 02 Propulsion | 1,086 | 6 |
| 03 Power | 5,988 | 8,568 |
| 04 Avionics | 2,523 | 295 |
| 05 Sensors | 20 | 0 |
| 06 Mounts and guides | 20 | 0 |
| 07 Landing gear | 43 | 0 |
| 08 Harness | 1,940 | 0 |
| 09 Fasteners | 1,270 | 0 |
| **Total** | **12,953** | **8,869** |

The model is the 17 Dec 2026 baseline: Julius's STEP export of the build site's state (see [the CAD README](../README.md#source-the-17-dec-2026-baseline-the-last-import-from-fusion)), with the editable 126-body airframe and its shared part definitions, and all six CBC systems with the updated heatsink plate and heatsink (18 Dec). Propulsion, avionics, sensors and harness are the same sections as in the 15–16 Dec release. All six batteries are shown. Section 10, Longshot (the Longshot test battery pack, 856 bodies), was removed on 18 Dec 2026 at Julius's request: it sat in the bay where the sixth Tattu pack is shown now, and his STEP has no Longshot. Parts supplied by others are included within this assembly, not as a separate library. This download does not grant new rights in third-party designs.

This file is the 17 Dec release with the Longshot section and its records taken out; every other part of it is unchanged, and the six native sections split from it byte for byte as before. Verified with SolidCraft 0.65.0 and 0.67.1: all 21,822 bodies reopened, each the same as in the 17 Dec file. Placed solid positions and volumes were checked against the STEP (OpenCascade; in Power, apart from the five CBC heatsink sets updated on 18 Dec). The imported geometry does not restore Fusion history, constraints or material specifications. Existing import warnings and overlap flags remain. **For design review, not a manufacturing or flight release.**

SHA-256 of the complete file: `59a6169727c10d079522c4421594e391924417a31eb39ac24a03e47ac6deaffa`. The 17 Dec release with Longshot (`7ff1754f8b2b0ff3c3cb8053e908b7ba4cf0998a199d453a1357c1287bc69c1d`, 22,678 bodies) and the 15–16 Dec release (`d6b85169ed3b3230012ad8705862fff5f37db8cb23ec5bb912ff138e3a4e5819`, 22,742 bodies) stay available for older revisions.

## Lightweight layout reference

[Open the reference model in SolidCraft](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/678f28e8643cbb2097a28f0fa5df2e1a51a941f9c4850b54b09105c4dc274dca?download=Caribou-PT15-Layout-REF.sc) by downloading the file and using **File > Open**. If your browser uses the object hash for the filename, rename the file to `Caribou-PT15-Layout-REF.sc`. This is not a replacement for a section in Shared CAD.

The lightweight file contains 173 original airframe bodies and **35 schematic markers** in four independent components. Turn the components named **REF** on or off in the model tree. All new solids are boxes, cylinders or rings, not vendor geometry. The CSV also covers the remaining two layers, harness and fasteners, which can be generated on demand.

| Layer | Rows | What is shown |
| --- | ---: | --- |
| Propulsion | 42 | Six nominal 63-inch rotor rings, motor markers and drive controller boxes. Extension leads are in the CSV only. |
| Power | 11 | Six controller groups and the five pack positions visible in the source. The hidden sixth pack is excluded. |
| Avionics | 1 | One box for the central assembly. |
| Sensors | 5 | Two GPS units, camera, altimeter and lead. |
| Harness | 174 | Optional centre markers for cable groups, retainers and connectors, not wire paths. |
| Fasteners | 1,222 | Optional centre markers, not hole axes or drill locations. |

### Layout data source and limits

[placements.csv](placements.csv) comes from the saved PT1.5 Fusion v42 full assembly, revision 2, not a mix of newer part revisions. It predates the 17 Dec baseline: landing gear, fastener and battery positions there are the earlier ones. The 1,456 rows summarized 13,700 visible solids outside the airframe; the Longshot pack's row was removed with section 10 on 18 Dec, leaving 1,455. Surfaces and hidden parts are excluded. This is a snapshot, not a survey of the physical build. Do not combine the coordinates with those in a different tracker revision.

All measurements use the original assembly coordinates in mm. Each group is the union of the axis-aligned bounds of its visible solids. XYZ denotes the centre of that box, not the centre of mass or a mounting point. The last three fields are the box spans. Values are rounded to 0.01 mm. Indexes are local to each kind, not part numbers. The motor symbols, ring thickness and optional marker sizes are illustrative. The rings indicate nominal diameter, not tested clearance.

**For orientation only.** Do not use the boxes or markers for interference checks, routing, mass, fabrication, flight or ordering parts. They can overlap each other. This layout does not contain or grant rights to the original supplier models.

### Build a lightweight copy

Run from this directory with Python 3.9 or later and SolidCraft CLI (tested with 0.65.0). The first command builds markers alone. For the combined file, download the [unaltered 173-body airframe](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/81606ebb482f8c429a0f91a6a33cca0429c46189def4071bcdfa0206973bbed8?download=Caribou-PT15-Airframe-173.sc) as `airframe.sc`. Its checksum is verified before use.

```sh
python3 layout.py markers.sc
python3 layout.py overview.sc --airframe airframe.sc
python3 layout.py harness.sc --layers harness --count 174
python3 layout.py detail.sc --airframe airframe.sc --layers fasteners --start 1 --count 60
```

Use `--cli PATH` for a local executable. Harness and fastener ranges apply within each selected layer in CSV order. Request up to 200 markers at a time and advance the start for the next batch. The program checks for closed solids and expected names on reopen. It never overwrites a file or contacts the network.
