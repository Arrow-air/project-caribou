# PT1.5 installed layout reference

[Open the reference model in SolidCraft](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/39b4321216157690e759f3e7513a30d4e1bc19fc26859b2a02b1f1d2b370171c?download=Caribou-PT15-Layout-REF.sc) by downloading the file and using **File > Open**. If your browser uses the object hash for the filename, rename the file to `Caribou-PT15-Layout-REF.sc`. This is not a replacement for a section in Shared CAD.

The model contains 173 original airframe bodies and **36 schematic markers** in five independent components. Turn the components named **REF** on or off in the model tree. All new solids are boxes, cylinders or rings, not vendor geometry. The CSV also covers the remaining two layers, harness and fasteners, which can be generated on demand.

| Layer | Rows | What is shown |
| --- | ---: | --- |
| Propulsion | 42 | Six nominal 63-inch rotor rings, motor markers and drive controller boxes. Extension leads are in the CSV only. |
| Power | 11 | Six controller groups and the five pack positions visible in the source. The hidden sixth pack is excluded. |
| Avionics | 1 | One box for the central assembly. |
| Sensors | 5 | Two GPS units, camera, altimeter and lead. |
| Harness | 174 | Optional centre markers for cable groups, retainers and connectors, not wire paths. |
| Fasteners | 1,222 | Optional centre markers, not hole axes or drill locations. |
| Longshot | 1 | Separate pack reference at its saved position. |

## Data source and limits

[placements.csv](placements.csv) comes from the saved PT1.5 Fusion v42 full assembly, revision 2, not a mix of newer part revisions. The 1,456 rows summarize 13,700 visible solids outside the airframe. Surfaces and hidden parts are excluded. This is a snapshot, not a survey of the physical build. Do not combine the coordinates with those in a different tracker revision.

All measurements use the original assembly coordinates in mm. Each group is the union of the axis-aligned bounds of its visible solids. XYZ denotes the centre of that box, not the centre of mass or a mounting point. The last three fields are the box spans. Values are rounded to 0.01 mm. Indexes are local to each kind, not part numbers. The motor symbols, ring thickness and optional marker sizes are illustrative. The rings indicate nominal diameter, not tested clearance.

**For orientation only.** Do not use the boxes or markers for interference checks, routing, mass, fabrication, flight or ordering parts. They can overlap each other. This layout does not contain or grant rights to the original supplier models.

## Build a copy

Run from this directory with Python 3.9 or later and SolidCraft CLI (tested with 0.65.0). The first command builds markers alone. For the combined file, download the [unaltered 173-body airframe](https://supabase.arrowair.com/storage/v1/object/public/sa-cad-pt15-public-v1/sha256/81606ebb482f8c429a0f91a6a33cca0429c46189def4071bcdfa0206973bbed8?download=Caribou-PT15-Airframe-173.sc) as `airframe.sc`. Its checksum is verified before use.

```sh
python3 layout.py markers.sc
python3 layout.py overview.sc --airframe airframe.sc
python3 layout.py harness.sc --layers harness --count 174
python3 layout.py detail.sc --airframe airframe.sc --layers fasteners --start 1 --count 60
```

Use `--cli PATH` for a local executable. Harness and fastener ranges apply within each selected layer in CSV order. Request up to 200 markers at a time and advance the start for the next batch. The program checks for closed solids and expected names on reopen. It never overwrites a file or contacts the network.
