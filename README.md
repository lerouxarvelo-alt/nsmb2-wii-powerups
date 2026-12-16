# NSMB2 · Wii Power-Ups

[![Source tests](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/actions/workflows/tests.yml/badge.svg)](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/actions/workflows/tests.yml)
[![License](https://img.shields.io/badge/license-MIT-007b65)](LICENSE)
[![Release](https://img.shields.io/github/v/release/lerouxarvelo-alt/nsmb2-wii-powerups?color=176bc3)](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/latest)

Freeze a Goomba, carry it up a hill and throw it through a line of enemies. Skim across water in the Penguin Suit or launch out of a wall jump with the Propeller Mushroom. This mod adds three Wii-style power-ups, spin jumps and a touch-screen picker to **New Super Mario Bros. 2 Gold Edition**.

**USA digital Gold · `0004000000137E00` · Solo Play**

The regular cartridge, other regions, co-op and Coin Rush are outside the supported setup.

[Try the offline demo](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/latest/download/Ice-Flower-Test.html) · [Build and install](docs/BUILDING.md) · [Explore the code](docs/ARCHITECTURE.md) · [Contribute](CONTRIBUTING.md)

## Try it

**For the ice mechanics**, download [Ice-Flower-Test.html](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/latest/download/Ice-Flower-Test.html) and open it in a browser. Choose Ground, Air or Water. Press **Z** to shoot, hold **X** beside a frozen target, then release to throw. There are touch controls too. The demo runs the same C++ ice simulation against simple test targets. It needs no game files.

**For the full mod**, follow the [build guide](docs/BUILDING.md). The release includes source and tools. A playable overlay requires files from your own USA Gold and New Super Mario Bros. Wii USA Rev 2 copies. Use the generated overlay locally.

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
```

Try the [five-minute example](docs/ARCHITECTURE.md#first-change-in-five-minutes) to make ice last seven seconds. Start with [IceCore.hpp](src/IceCore.hpp) for freezing, [SuitCore.hpp](src/SuitCore.hpp) for movement or [Reserve.hpp](src/Reserve.hpp) for item swaps. The [code map](docs/ARCHITECTURE.md) explains how those parts reach the game. Forks, ports, experiments and pull requests are welcome.

## What has been tested

The player confirmed v1.1.0 working on a physical 3DS. A clean rebuild matched [all 11 installed files](manifests/usa-gold.json) byte for byte. Azahar testing covered [90 ordered form switches](tests/Switches-1.1.csv), 100 map round trips and underwater changes with both characters. The [enemy table](tests/Playtest.csv) covers 103 profiles including variants and immune hazards.

An earlier version occasionally froze during a change or map transition without an error screen. This release fixes several model and timing problems. A full campaign and every possible hardware timing remain unverified. [Read the test notes](tests/Validation-1.1.md) or [report a freeze](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/issues/new/choose).

## License and credits

The original code is available under the [MIT License](LICENSE). You can use it, change it, redistribute it and build your own projects with it. Keep the copyright and license notice with copies or substantial portions.

This is an unofficial fan project. Nintendo owns its games, characters and assets. The repository includes no ROMs, extracted models, animation tracks, audio samples or playable game binaries. See [credits and third-party notices](docs/CREDITS.md).
