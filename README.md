# Project Caribou 🦌

![Project Caribou PT1](docs/images/caribou_photo.jpg)

**An open-source heavy-lift hexacopter for cargo logistics and precision agriculture.**

Project Caribou is a ~200 kg MTOW hexacopter with ~100 kg payload capacity, 18–24S power architecture, and ArduPilot firmware. Designed for ruggedness, field repairability, and cost-effective manufacturing. Built on lessons from Project Feather and Project Quiver.

Developed by [Arrow Air](https://arrowair.com) and released under the CERN Open Hardware Licence.

## Key Features

- **Heavy lift** — ~100 kg payload for cargo delivery or 80L liquid spraying
- **Hybrid material airframe** — welded steel/aluminum core with detachable CF or aluminum motor arms
- **High-voltage architecture** — 18–24S (60–100V) with external HV kill switch and redundant power supply
- **Redundant avionics** — triple-redundant IMU, GPS, and compass
- **ArduPilot firmware** — standard QGroundControl/Mission Planner compatibility
- **Field serviceability** — modular arms for transport, replaceable components

## Repository Structure

```
project-caribou/
├── VERSIONS.md             # PT1 / PT1.5 / PT2 overview and freeze rules
├── pt2/                    # CURRENT iteration, new work goes here
│   ├── cad/                # build123d CAD, reference geometry, exports
│   ├── electronics/pcbs/   # PT2 KiCad PCB projects
│   ├── flight-controller/  # ArduPilot parameters
│   └── docs/               # BOM, build guide, test notes
├── pt1.5/                  # US build: CF frame, same electronics as PT1
│   ├── cad/                # Shared CAD beta: frame, mounts and guides
│   ├── electronics/pcbs/   # CBC_PCB (+ firmware), CMAIN_PCB, C90D_PCB
│   └── flight-controller/
├── pt1/                    # First proof-of-concept
│   ├── electronics/pcbs/   # CBC_PCB, CMAIN_PCB, C90D_PCB (same as PT1.5)
│   └── docs/               # Engineering report, manufacturing & user guides
├── docs/                   # Cross-version: architecture, electronics overview, reports
└── CONTRIBUTING.md
```

Not sure which folder you need? Check [`VERSIONS.md`](VERSIONS.md). Each `ptX/` folder has its own README.

## Community

- **Discord** — [discord.gg/arrow](https://discord.gg/arrow) — `#project-caribou-general`
- **DAO Forum** — [dao.arrowair.com](https://dao.arrowair.com)

## License

Everything in this repository is licensed under the **[CERN Open Hardware Licence Version 2 - Strongly Reciprocal (CERN-OHL-S v2)](LICENSE)**: the hardware design (CAD files, schematics, PCB layouts, manufacturing files and documentation) and the CBC firmware under `pt*/electronics/pcbs/CBC_PCB/firmware/`. The licence requires that derivative works remain open source under the same terms.

Source location: <https://github.com/Arrow-air/project-caribou>
