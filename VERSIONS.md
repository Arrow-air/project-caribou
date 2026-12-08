# Caribou Versions

Caribou is built in prototype iterations (PT). Each iteration has its own top-level folder, so you can see exactly what made up a given aircraft.

| Iteration | Folder | Status | What it is |
|---|---|---|---|
| PT1 | [`pt1/`](pt1/) | In progress, not frozen | First proof-of-concept airframe. Goal: validate the structure and the HV power architecture with a stable tethered hover. |
| PT1.5 | [`pt1.5/`](pt1.5/) | In progress, not frozen | US build. New carbon-fiber frame; same electronics as PT1. |
| PT2 | [`pt2/`](pt2/) | **Active** | Current iteration: new frame size, all-new PCBs, new CNC parts. |

## What changed

| | PT1 | PT1.5 | PT2 |
|---|---|---|---|
| Frame | Welded steel tube frame, aluminum motor arms | CF plates and tubes | New frame size |
| CNC parts | PT1 | Aluminum CNC adapters (new) | New |
| CBC | PT1 | Same as PT1 | New |
| CMAIN | PT1 | Same as PT1 | New |
| C90D | PT1 | Same as PT1 | New |
| PCB enclosures | PT1 | Same as PT1 | _TBD_ |

_TBD cells are filled in by the Caribou team as files are added._

When a board is unchanged between iterations, it's copied into each iteration folder (for example CBC, CMAIN and C90D are in both `pt1/` and `pt1.5/`), so every folder is complete on its own.

## Rules

- **New work goes into `pt2/`.** That's the current iteration.
- **Frozen folders are read-only.** When an iteration is frozen it gets a git tag (`pt1`, `pt1.5`, ...) and a GitHub Release with the manufacturing outputs (gerbers, BOM, STEP) attached. Fixes after that go into the next iteration, not the frozen folder.
- **Starting the next iteration:** copy the current folder (for example `pt2/` to `pt3/`) and keep going. Git stores identical files only once, so copies don't bloat the repo.
- **Cross-version material** (architecture, ADRs, meeting notes, progress reports) lives in [`docs/`](docs/).
