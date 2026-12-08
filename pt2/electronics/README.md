# Electronics (PT2)

PT2 PCB projects go here, one self-contained folder per board under `pcbs/`, using the same layout as PT1.5:

```
pcbs/<BOARD>_PCB/
├── kicad/        # KiCad project + kicad/libs/ for project-local symbols/footprints
├── firmware/     # if the board has an MCU
├── manufacturing/
├── docs/
└── images/
```

A contributor should be able to download one board folder and open it in KiCad without missing libraries.

PT1.5 boards are in [`../../pt1.5/electronics/`](../../pt1.5/electronics/). If a PT2 board starts from a PT1.5 design, copy that board folder here and continue.
