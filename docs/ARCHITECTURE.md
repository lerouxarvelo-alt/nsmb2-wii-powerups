# Working on Wii Power-Ups

The portable code is in [IceCore.hpp](../src/IceCore.hpp), [SuitCore.hpp](../src/SuitCore.hpp) and [Reserve.hpp](../src/Reserve.hpp). The 3DS adapter is [NSMB2.cpp](../src/NSMB2.cpp). The browser [test range](../preview/Range.hpp) supplies a tiny world and target objects to the same ice simulation.

## First change in five minutes

Try making a normal frozen block last seven seconds instead of five. This example needs no game assets.

1. Open [IceCore.hpp](../src/IceCore.hpp). Near the top, change `lifetime=300` to `lifetime=420`. Leave `warning=60` alone. The simulation runs 60 ticks per second, so the final second still warns the player.
2. Run `python3 -B tools/test.py`. The freeze and thaw test in [Mechanics.cpp](../tests/Mechanics.cpp) advances the clock to the warning, then checks that the enemy returns.
3. With [the demo tools](BUILDING.md#browser-demo) available, run the commands below. The final line should say `PASS Ground ice lifetime 420 ticks`.

```sh
python3 -B tools/preview.py build/longer.html
node tests/Preview.cjs build/longer.html
```

Open `build/longer.html`, choose Ground, shoot once and wait without picking the block up. The timing bar reads the C++ value directly. Ordinary floating blocks use a separate rule, so test the timing on land. Restore `300` to return to the release balance.

## Where a change belongs

| If you want to change… | Start here | Test here |
| --- | --- | --- |
| Iceball bounce, freezing, lift or throw timing | [IceCore.hpp](../src/IceCore.hpp) and [Terrain.hpp](../src/Terrain.hpp) | [Mechanics.cpp](../tests/Mechanics.cpp) |
| The reaction of a specific enemy | [FreezeRules.hpp](../src/FreezeRules.hpp) maps profiles to ice behavior | [Playtest.csv](../tests/Playtest.csv) and [ARM.py](../tests/ARM.py) |
| Slide speed, jump height, flight or spin | [SuitCore.hpp](../src/SuitCore.hpp) | [Suits.cpp](../tests/Suits.cpp) |
| Reserve swaps, drops or catches | [Reserve.hpp](../src/Reserve.hpp) and the `pocket` call sites in [NSMB2.cpp](../src/NSMB2.cpp) | [Suits.cpp](../tests/Suits.cpp) and [Switches-1.1.csv](../tests/Switches-1.1.csv) |
| Hold poses, turns, pipes or swimming | [CarryPose.hpp](../src/CarryPose.hpp), [SuitPose.hpp](../src/SuitPose.hpp) and [PoseBlend.hpp](../src/PoseBlend.hpp) | [Transitions.cpp](../tests/Transitions.cpp) |
| Model switching, eye meshes or the rotor | [Outfit.hpp](../src/Outfit.hpp) and [DynamicGfx.hpp](../src/DynamicGfx.hpp) | [Graphics.py](../tests/Graphics.py) and [Assets.py](../tests/Assets.py) |
| Ice effects or sounds | [ShotArt.hpp](../src/ShotArt.hpp), [ice_fx.py](../tools/ice_fx.py), [SuitAudio.hpp](../src/SuitAudio.hpp) and [sound.py](../tools/sound.py) | [Assets.py](../tests/Assets.py) |
| Touch picker and reserve artwork | [make.cjs](../ui/make.cjs), [inventory.cjs](../ui/inventory.cjs), [hud.py](../tools/hud.py) and [stock.py](../tools/stock.py) | [Assets.py](../tests/Assets.py), then check the map, a drop and a catch |

## How a suit change reaches the screen

1. The player taps the picker. `selectPower` in [NSMB2.cpp](../src/NSMB2.cpp) keeps one pending choice while the previous change finishes. A newer choice can supersede it. Course exit and cutscenes clear stale requests.
2. The game sees its native power ID. Fire uses ID 2. A separate in-memory `Form` distinguishes ordinary Fire (0), Ice (1), Penguin (2) and Propeller (3). See [SuitCore.hpp](../src/SuitCore.hpp). The same distinction lets the reserve and map show the right item without extending the save format.
3. [Outfit.hpp](../src/Outfit.hpp) selects model data. The renderer may still be using an earlier draw. A stream’s allocation can be larger than its native payload. Restore only the actual vertices and initialize the unused space safely. Release resources only after the last draw has finished.
4. The pose code checks the current skeleton. Native moves such as entering a pipe must take precedence over free movement. The rotor update is shared at frame submission.
5. To check a change, compare the ability, body, reserve, map and next room. Start with Mega → Propeller → Penguin → Fire. Then repeat while a reserve item is falling.

## Adding another form

Start by writing a failing control sequence in [Suits.cpp](../tests/Suits.cpp). Define how the form enters, moves and exits on land, in water, during forced animations and on damage. Keep native IDs legal and decide which existing power owns the form. Search for `Propeller` across the repository to find the corresponding branches in the picker, rendering, reserve, movement, sound, map and pickup code. Check fixed-size arrays and capacities before extending an enum.

Keep existing test records intact as release evidence. Add tests for each ordered transition into and out of the new form. Include duplicate pickups, a full reserve, timed Star, both characters, a pipe, a map return and reloading a normal save. Document what persists. For new art or sound use original, licensed material or local inputs that stay outside Git.

## How the build works

[The importer](../tools/wii_inputs.py) verifies eight extracted files and prepares local resources. [The audio reader](../tools/wii_audio.py) selects the sound data from that local archive. [The build](../tools/build.py) validates the Gold inputs and stages a pinned SDK in a temporary folder. It generates the atlas, motion, mesh, item and wind headers there, runs Magwi, checks the hook destinations and normalizes the order of the pre-hook stubs. This makes repeated reference builds comparable.

The full build adds a private RomFS overlay to the executable and extended header. [The verifier](../tools/verify.py) compares that result with the reference release. Neither the inputs nor the resulting playable files belong in a public Git tree.
