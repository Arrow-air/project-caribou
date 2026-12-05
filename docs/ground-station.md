---
title: Ground Station & System Unit
sidebar_label: Ground Station & System Unit
sidebar_position: 4
description: How Caribou Hub (ground station) and the Caribou System Unit (onboard companion computer) work together, and how to install them
---

# Ground Station & System Unit

Caribou's software side has two parts, each with its own repository:

| Part | Runs on | Role | Repository |
|---|---|---|---|
| **Caribou Hub** | Operator laptop or a local server (Linux or Windows) | Ground station: live telemetry, cameras, logs and firmware updates, mission planning, drone and key management | [Pan-Robotics/Arrow-Caribou-Hub](https://github.com/Pan-Robotics/Arrow-Caribou-Hub) |
| **Caribou System Unit (CSU)** | Raspberry Pi CM5 inside the airframe | Onboard companion computer: collects flight controller, ESC and battery data and serves it to Hubs | [Pan-Robotics/Caribou-System-Unit](https://github.com/Pan-Robotics/Caribou-System-Unit) |

Both are open source. The Hub is a fork of the [Quiver Hub](https://github.com/Pan-Robotics/Arrow-Quiver-Hub) adapted for Caribou's six-arm airframe; the two Hubs share features but talk to different onboard systems.

:::note
This page describes the software as of Caribou Hub **v0.7.0** and the CSU `main` branch (December 2026). The ground station is not part of the flight-critical path: the aircraft flies on ArduPilot alone, and QGroundControl or Mission Planner remain the primary GCS.
:::

## How It Fits Together

```text
 AIRCRAFT                                               GROUND
 ------------------------------------------            ------------------------
 Pixhawk 6X (ArduPilot)
   |  MAVLink over Ethernet (192.168.144.0/24)
   v
 Caribou System Unit (CM5, 192.168.144.15)
   - csu.service       MAVLink + ESC + BMS  --------->  Caribou Hub
                       HubLink server :8765   (Hub      - telemetry HUD,
   - camera stack      go2rtc (WebRTC)         dials      per-arm view, map
   - logs-ota          FC logs, firmware       in)      - camera feeds
   - mission-planner   mission jobs                     - logs & OTA
   |                                                    - mission planner
 6 x Hobbywing X15 ESC  --DroneCAN can0-->               - drone config
 6 x arm battery (BMS)  --DroneCAN can1-->
                                <==== Tailscale over 4G ====>
```

- **The drone is the server.** Drones and Hubs are almost never on the same network (the CSU uplinks over 4G), so every Hub and drone joins one [Tailscale](https://tailscale.com) network. The CSU runs a WebSocket service called **HubLink** on port 8765; each Hub dials in and pulls telemetry at 10 Hz. Several operators can watch the same drone at once.
- **One operator commands at a time.** Commands go through a **control lease** held by the CSU: one Hub at a time, renewed by heartbeat, and revoked automatically if that Hub drops off the network.
- **The drone says what it can do.** Each CSU advertises a capability manifest (its payloads and their typed commands); the Hub renders those as forms and rejects anything not in the manifest.
- **Three security layers.** Tailscale access rules decide which Hubs can reach a drone, a per-drone API key decides which drone's data a Hub may read, and the lease decides who may command.

## Caribou System Unit (Onboard)

**Hardware:** Raspberry Pi CM5 on a Waveshare dual-Ethernet 4G/5G carrier, a Waveshare 2-channel CAN HAT, and a SIM7600 4G modem, in a 3D-printed enclosure. The Pixhawk 6X connects over Ethernet (FC at `192.168.144.10`, CM5 at `192.168.144.15`).

**Core service (`csu.service`)** runs four workers:

| Module | Reads | Notes |
|---|---|---|
| `MAVLink.py` | Flight controller over UDP `:14540` | Attitude, position, GPS, battery, flight mode, heading |
| `Hobbywing.py` | ESC status on DroneCAN `can0` | Per-arm RPM, voltage, current, ESC and motor temperature (ESC nodes 20–25) |
| `TattuBMS.py` | Battery info on DroneCAN `can1` | Per-arm voltage, current, state of charge, temperature (BMS nodes 10–15) |
| `HubLink.py` | — | Serves the combined telemetry, lease and manifest to Hubs |

The two DroneCAN bridges join their buses as nodes 112 and 113 and report themselves as operational, so the flight controller's DroneCAN pre-arm check passes when it shares those buses.

**Optional stacks** install alongside the core service and do not affect telemetry if removed. Each needs its own MAVLink stream from the Pixhawk:

| Stack | MAVLink link | What it adds | Installer |
|---|---|---|---|
| Camera | — | Any RTSP camera to WebRTC (go2rtc), registered with the Hub | `Installation/camera/` in the CSU repo |
| Logs & OTA | UDP `:14550` | Download `.BIN` logs, flash firmware remotely, system diagnostics, live service logs | `Installation/logs-ota/` in the CSU repo |
| Mission Planner | UDP `:14560` | Executes Hub missions: upload, arm, start, pause, RTL | `install_mission_planner.sh` in the Hub repo's `companion_scripts/` |

## Caribou Hub (Ground)

A self-contained local app: no cloud account, no login and no database server (embedded SQLite and local file storage). It runs on Linux or Windows and opens like a desktop app.

| App | What it does |
|---|---|
| **Flight Telemetry** | Cockpit HUD (horizon, heading dial, speed and altitude tapes, average battery) and a top-down six-arm view with per-arm RPM, temperatures, voltage, current and state of charge |
| **Camera Feed** | Several WebRTC camera streams side by side |
| **Logs & OTA** | List and download flight controller logs, upload and flash firmware, system health, live service logs |
| **Flight Analytics** | Charts and GPS track from `.BIN` logs, with comparison between flights |
| **Mission Planner** | Waypoints, geofences and rally points on a map; survey, perimeter, orbit and spiral patterns; QGroundControl `.plan` and ArduPilot `.waypoints` import and export; upload, arm, start, pause and RTL |
| **Drone Configuration** | Register drones, issue API keys, set each drone's connection (Tailscale name and port), test connectivity |
| **App Builder** | Build custom payload apps: a Python parser plus a drag-and-drop dashboard |

**Mission safety rules.** The plan shown on screen is the plan that flies: an upload is verified by reading the mission back from the flight controller, Arm and Start run only if the FC holds that exact plan, both expire after 15 seconds and are never retried, Start is refused unless the vehicle is armed, and Pause and RTL jump the queue.

## Installation

### 1. Ground station (Ubuntu or Windows)

Prerequisites: [Node.js 22+](https://nodejs.org) and pnpm (`corepack enable`). Download the package for your platform from the [Caribou Hub releases](https://github.com/Pan-Robotics/Arrow-Caribou-Hub/releases), then:

```bash
# Ubuntu / Linux
tar xzf caribou-hub-<version>-linux.tar.gz && cd caribou-hub-<version>-linux
pnpm install --prod      # installs dependencies, builds the SQLite driver
pnpm app:install         # adds "Caribou Hub" to the app launcher
pnpm app                 # or start it from the terminal
```

On Windows, extract `caribou-hub-<version>-windows.zip` and run the same `pnpm install --prod` and `pnpm app:install` in PowerShell; this adds Start Menu and Desktop shortcuts.

The Hub serves on `http://localhost:3000` and listens on all interfaces. To reach drones in the field, join the Hub machine to the tailnet with `infra/tailscale/setup-hub-tailscale.sh` from the Hub repository.

### 2. System Unit (on the aircraft)

On a fresh CM5, following the [CSU README](https://github.com/Pan-Robotics/Caribou-System-Unit#deploying-a-fresh-drone):

```bash
git clone https://github.com/Pan-Robotics/Caribou-System-Unit.git ~/Caribou-System-Unit
cd ~/Caribou-System-Unit
sudo ./Installation/enable_uart_spi.sh    # one time: SPI and CAN overlays, reboots
./Installation/bootstrap_drone.sh         # Tailscale, Python env, CAN, csu.service
```

The bootstrap asks for the drone ID, the drone's API key (created in the Hub first, see below) and a Tailscale auth key. It ends by printing the drone's Tailscale name and port.

### 3. Connect them

1. In the Hub, open **Drone Configuration**, register the drone (e.g. `caribou_001`) and generate an API key; use that key in step 2.
2. Set the drone's **Data Plane** to **Pull**, with the Tailscale name printed by the bootstrap and port 8765.
3. Telemetry appears in **Flight Telemetry** within seconds. The Hub's address *as seen from the drone* (its Tailscale name first) is shown in Drone Configuration; use it when installing the optional stacks.

### Flight controller settings

| Parameter | Value | Needed for |
|---|---|---|
| `NET_P2_TYPE` / `NET_P2_PORT` / `NET_P2_IP0..3` | `2` / `14550` / the CM5 | Logs & OTA link |
| `NET_P3_TYPE` / `NET_P3_PORT` / `NET_P3_IP0..3` | `2` / `14560` / the CM5 | Mission Planner link |
| `SCR_ENABLE`, `FWPULL_ENABLE`, `WEB_ENABLE` | `1` | Remote firmware updates and HTTP log download (see the CSU OTA guide) |
| `AUTO_OPTIONS` | includes `2` | Missions started from the Hub (take off in AUTO without raising throttle) |

## Status

| Area | Status |
|---|---|
| Telemetry over Tailscale (MAVLink + per-arm ESC and BMS) | Working end to end on the bench drone (CM5 + Pixhawk) |
| Multi-operator monitoring and control lease | Verified on the bench with two Hubs |
| Per-arm ESC and BMS listeners | Deployed; waiting for production ESC and BMS hardware on the buses |
| Camera streaming | Installer ready; for drones fitted with an RTSP camera |
| Logs & OTA | Installer ready; needs the second MAVLink link and the FC Lua scripts |
| Mission Planner | Tested against a simulated flight controller only; needs a bench test on a real Caribou before field use |
| Windows and Linux Hub releases | Published from v0.7.0; each package is install-tested in CI on its own OS |

## Further Reading

- [Caribou Hub README](https://github.com/Pan-Robotics/Arrow-Caribou-Hub/tree/dev#readme): features, REST and WebSocket reference, configuration
- [CSU Architecture](https://github.com/Pan-Robotics/Caribou-System-Unit/blob/main/Docs/Architecture.md): threading, CAN setup, security, open questions
- [HubLink wire protocol](https://github.com/Pan-Robotics/Caribou-System-Unit/blob/main/Docs/HubLink_Implementation_Spec.md): frames, lease and manifest
- [Tailscale network architecture](https://github.com/Pan-Robotics/Arrow-Caribou-Hub/blob/dev/docs/architecture/Tailscale_Network_Architecture.md): topology, access rules, addressing
- Tracking issues: [Caribou Hub V1 (#10)](https://github.com/Arrow-air/project-caribou/issues/10), [System Unit (#12)](https://github.com/Arrow-air/project-caribou/issues/12)
