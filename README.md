# NSMB2 · Wii Power-Ups

[![Source tests](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/actions/workflows/tests.yml/badge.svg)](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/actions/workflows/tests.yml)
[![License](https://img.shields.io/badge/license-MIT-007b65)](LICENSE)
[![Release](https://img.shields.io/github/v/release/lerouxarvelo-alt/nsmb2-wii-powerups?color=176bc3)](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/latest)

Freeze a Goomba, carry it up a hill and throw it through a line of enemies. Skim across water in the Penguin Suit or launch out of a wall jump with the Propeller Mushroom. This mod adds three Wii-style power-ups, spin jumps and a touch-screen picker to **New Super Mario Bros. 2 Gold Edition**.

**USA digital Gold · `0004000000137E00` · Solo Play**

## Install on your 3DS

You need **USA digital Gold Edition** installed on a modded 3DS, [Universal-Updater](https://universal-team.net/projects/universal-updater), [GodMode9](https://github.com/d0k3/GodMode9/releases/tag/v2.2.3), [Luma3DS](https://github.com/LumaTeam/Luma3DS/wiki/Optional-features) and 40 MiB free on the SD card. **No Wii files or computer needed.** The download contains only the mod. The regular cartridge, other regions, co-op and Coin Rush are unsupported.

<a href="https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/download/v1.1.1/NSMB2-QR.png"><img src="3ds/NSMB2-QR.svg" width="294" height="294" alt="Scan in Universal-Updater to add the NSMB2 Wii Power-Ups store"></a>

1. In **Universal-Updater**, open **Settings → Select UniStore → +**. Tap the QR icon and scan the code above.
2. Open **NSMB2 Wii Power-Ups**, choose **Download 3DS patch** and wait for the queue to finish.
3. Power off. Hold **START** while powering on to launch **GodMode9**. Pick it from the menu if prompted. Press **HOME → Scripts → NSMB2-Wii**. Confirm and wait for **Wii Power-Ups installed!**
4. Power off with **R + START** in GodMode9. Hold **SELECT** while powering on to open Luma3DS. Check **Enable game patching**, then press **START** to save. Open Gold and try **Solo Play → 1-1**.

[Full-size QR](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/download/v1.1.1/NSMB2-QR.png) · [Manual SD download](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/download/v1.1.1/NSMB2-Wii-PowerUps-1.1.1-3DS.zip) · [Install help and removal](docs/INSTALL.md)

The installer builds a separate Luma folder from your installed game. It checks all 11 files before activating them and leaves existing mods and saves alone. Already playing the verified 1.1 build? The gameplay is identical.

## In the game

In **1-1**, walk left from the start to find the two suit pickups. Tap **Power-Ups** below the three Star Coins to change forms. Try switching from Penguin to Propeller, then tap the reserve box and catch the Penguin Suit.

| Move | Default 3DS controls |
| --- | --- |
| Shoot ice | Tap **X** or **Y** with Ice or Penguin. Two shots can travel at once. |
| Carry and throw | Hold **X** or **Y** beside a liftable frozen enemy. Walk, turn or jump while holding it. Release to throw. |
| Ride ice | Freeze a fish and stand on the rising block. On land, ground-pound a block to break it. |
| Spin | Tap **L** or **R** on the ground for a spin jump or in the air for a twirl. Propeller uses these buttons for flight. |
| Penguin | Run at full speed to slide, or press **Down** while moving. Tap **A** for a short hop or hold it for more height. Slide onto water to skim. Steer in eight directions underwater. |
| Propeller | Tap **L** or **R** to launch. Tap again on descent to glide. Press **Down** to drill. Hold toward a wall while falling and press **A** or **B** to kick away. |

The three custom forms share the native Fire slot. The mod tracks the suit and reserve in memory, including on the world map. Closing the game or loading a save can bring them back as Fire. Choose the suit again from the picker. The mod adds no new save IDs.

## Build something with it

A C++17 compiler and Python 3.9+ are enough for the first checks. Run these from the repository root.

```sh
python3 -B tools/test.py
python3 -B tests/Source.py
python3 -B tests/Installer.py
```

To change the mod, see the [developer build guide](docs/BUILDING.md) and [contribution guide](CONTRIBUTING.md). Rebuilding the assets from source has separate requirements.

Try the [five-minute example](docs/ARCHITECTURE.md#first-change-in-five-minutes) to make ice last seven seconds. Start with [IceCore.hpp](src/IceCore.hpp) for freezing, [SuitCore.hpp](src/SuitCore.hpp) for movement or [Reserve.hpp](src/Reserve.hpp) for item swaps. The [code map](docs/ARCHITECTURE.md) explains how those parts reach the game. Forks, ports, experiments and pull requests are welcome.

## What has been tested

The 1.1 gameplay build worked on a physical 3DS. The v1.1.1 patch reproduced [all 11 installed files](manifests/usa-gold.json) byte for byte in local tests with [GodMode9’s patch reader](https://github.com/d0k3/GodMode9/blob/v2.2.3/arm9/source/game/bps.c). The new QR-to-install process still needs a physical 3DS test. Azahar testing covered [90 ordered form switches](tests/Switches-1.1.csv), 100 map round trips and underwater changes with both characters. The [enemy table](tests/Playtest.csv) covers 103 profiles including variants and immune hazards.

An earlier version occasionally froze during a change or map transition without an error screen. This release fixes several model and timing problems. A full campaign and every possible hardware timing remain unverified. [Read the test notes](tests/Validation-1.1.md) or [report a freeze](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/issues/new/choose).

## License and credits

The original code is available under the [MIT License](LICENSE). You can use it, change it, redistribute it and build your own projects with it. Keep the copyright and license notice with copies or substantial portions.

This is an unofficial fan project. Nintendo owns its games, characters and assets. The source tree contains no game files. The release patch includes adapted resources for the mod and requires your installed game. Nintendo content is outside the MIT license. See [credits and third-party notices](docs/CREDITS.md).
