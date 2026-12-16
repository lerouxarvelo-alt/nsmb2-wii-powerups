# Developer build guide

**Want to play?** [Scan the QR on your 3DS](../README.md#install-on-your-3ds) or follow the [player guide](INSTALL.md). Only developers rebuilding the resource files need the Wii inputs below.

Run commands from the root of this repository. The examples use a POSIX shell. The reference build ran on Apple silicon macOS with Python 3.9.6. Keep private files and build output in sibling directories. The scripts never fetch a game or a tool.

## Choose a target

| Goal | Requirements |
| --- | --- |
| [Work on the simulation](../CONTRIBUTING.md) | Python 3.9+ and a C++17 compiler. No game files. |
| [Build the 3DS overlay](#full-build) | The toolchain below, ten extracted USA Gold files and eight extracted USA Wii Rev 2 files. |
| [Exercise compiled ARM code](#extra-checks) | The full toolchain, prepared Wii inputs and [Unicorn 2.1.4](https://pypi.org/project/unicorn/2.1.4/). The test uses a blank executable fixture. |

## Full build

### 1. Set up the tools

Use Git and Python 3.9 or later. Keep assertions enabled by leaving `PYTHONOPTIMIZE` unset. Put these programs on `PATH`.

- [Magwi 0.1.4](https://github.com/RicBent/magwi/releases/tag/v0.1.4) as `magwi`
- [Arm GNU Toolchain 13.3.Rel1](https://developer.arm.com/downloads/-/arm-gnu-toolchain-downloads) for `arm-none-eabi`. The compiler reports GCC 13.3.1. Use the complete toolchain, including binutils.
- [Node.js](https://nodejs.org/) with npm. The reference build used Node 22 and [resvg-js 2.6.2](https://github.com/thx/resvg-js).

The following commands obtain the [pinned SMBNext headers](https://github.com/SMBNext/nsmb2-headers/tree/c4ad331052eb1014b6d442f5162d4e8815f0e811) in a separate Git checkout and install the locked UI dependency. If you already have that revision, point `NSMB2_HEADERS` at its clean checkout.

```sh
git clone https://github.com/SMBNext/nsmb2-headers.git ../nsmb2-headers
git -C ../nsmb2-headers checkout --detach c4ad331052eb1014b6d442f5162d4e8815f0e811
export NSMB2_HEADERS="$(cd ../nsmb2-headers && pwd)"
npm ci --ignore-scripts
```

Run `export NSMB2_HEADERS=...` again when you start a new shell. The SDK check reads the Git commit. A downloaded snapshot without `.git` cannot pass this check.

### 2. Arrange your own extracted inputs

Supply the extracted files themselves. Paths are case sensitive. The importer checks the [Wii file sizes and hashes](../manifests/wii-usa-r2.json). The builder checks the [USA Gold hashes](../manifests/usa-gold.json). Only the files below are read. The Wii, 3DS and output folders must be separate.

```text
../gold-exefs/
    code.bin                  (decompressed executable)
    exheader.bin              (extended header)
../gold-romfs/
    Effect/Common_Ctr.ptcl
    Layout/MapSceneTop.arc
    Layout/PlaySceneInfoMeter.arc
    Layout/StockIcon.arc
    Model/Item/I_fireflower.bcres
    Model/Player/Luigi.bcres
    Model/Player/Mario.bcres
    Sound/BigRedSound.bcsar
../wii-files/
    Effect/effect_wnmario.breft
    Layout/stockItem/stockItem.arc
    Object/I_penguin.arc
    Object/I_propeller.arc
    Object/Luigi.arc
    Object/Mario.arc
    Object/P_rcha.arc
    Sound/wii_mj2d_sound.brsar
```

Use **New Super Mario Bros. 2 Gold Edition, USA digital** (`0004000000137E00`) and **New Super Mario Bros. Wii, USA revision 2**. The Wii root is the directory that contains `Object`, `Effect`, `Layout` and `Sound`. No separate sound rip is needed. Other releases can have different executable layouts even if their menus look the same. Never bypass the input checks to force another revision.

### 3. Prepare, build and verify

Use **new** directories for `../prepared-wii` and `../local-mod`. Rendered UI files, converted tracks and compiled objects are generated in temporary storage. The importer creates a reusable private directory with 65 clips, four models, two inventory icons, six effects and the sound data.

```sh
python3 -B tools/wii_inputs.py ../wii-files --out ../prepared-wii

python3 -B tools/build.py \
  --input ../gold-exefs --romfs ../gold-romfs \
  --wii-source ../prepared-wii --out ../local-mod

python3 -B tools/verify.py ../local-mod
python3 -B tests/Assets.py ../gold-romfs ../local-mod --wii-source ../prepared-wii
```

The output contains 11 files. Both custom pickups start from the same native item file, so the original game supplies only ten distinct inputs. The verifier checks the release digests, title ID, executable segments, space for the RomFS path and six reference regions used for LayeredFS compatibility. The asset tests also inspect meshes, animation data, menus, sound and effects.

For a changed build, choose a fresh `--out` directory. Add `--modified` to the two verification commands to skip only the release output digests. All other structural and asset expectations still apply. Toolchain differences can affect the binary. Investigate a mismatch on an unmodified checkout before using it on hardware.

### 4. Install or remove the overlay

Back up your save and any previous title-specific mod folder first. Close the game before changing files. Keep one version of the overlay active at a time. Keep the prepared inputs, patched files and converted assets private.

| Target | Copy the **contents** of `../local-mod` here |
| --- | --- |
| Luma3DS, tested with 13.5 | SD card `/luma/titles/0004000000137E00/` |
| Azahar, tested with 2127.1.1 | The active user profile’s `load/mods/0004000000137E00/` |

```text
0004000000137E00/
    code.bin
    exheader.bin
    romfs/
        Effect/
        Layout/
        Model/
        Sound/
```

For a mounted card, run `python3 -B tools/verify.py /path/to/SD/luma/titles/0004000000137E00` to check the copy. The verifier only reads files. On Luma3DS, turn on [Enable game patching](https://github.com/LumaTeam/Luma3DS/wiki/Optional-features) and fully restart the console. This setting also enables patches for other titles.

Start the digital Gold game from a fresh boot and enter 1-1 in Solo Play. **Power-Ups** should appear below the Star Coins. If you still see Score, check the title ID, patching option and folder depth. If the game locks up, use the [hardware checklist](../tests/Validation-1.1.md#repeating-the-hardware-check) and [issue form](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/issues/new/choose).

To roll back, close the game and move this mod’s title folder out of the active patch directory. Restore your previous folder if you had one. Leave your save and unrelated titles alone. Boot the game fresh.

## Reproduce the player patch

For an unchanged release build, use a fresh output directory and the same inputs as above.

```sh
python3 -B tools/installer.py \
  --exefs ../gold-exefs --romfs ../gold-romfs \
  --mod ../local-mod --out ../player-release
python3 -B tests/Installer.py
```

The packager verifies the original and final hashes, writes a multi-file BPM patch, checks the generated GodMode9 script and UniStore against [3ds/](../3ds/), and makes a manual SD ZIP. The BPM uses only directory creation and BPS modifications of known files. The two extra item names use copies of Gold’s Fire Flower as their local inputs. The installer reads the installed title on the console, builds the overlay on SD and activates it only after all 11 hashes pass.

[Installer tests](../tests/Installer.py) use generated data, a separate [patch reader](../tests/ReadPatch.py) and an in-memory model of the script. They do not emulate the 3DS firmware. The tracked QR encodes the raw UniStore URL on `main`. For a fork, change `REPO` in [installer.py](../tools/installer.py), generate a QR for your own `STORE_URL` and verify it before distribution. Increment the UniStore revision for new releases.

## Extra checks

```sh
python3 -B tools/test.py --headers "$NSMB2_HEADERS" --sanitize
python3 -B tools/build.py --rehearse --arm-test --wii-source ../prepared-wii
```

The first command adds the five pose and sound transition checks. The second builds against disposable ARM instructions and exercises the hooks with stand-in game services. Install the optional Python package `unicorn==2.1.4` in your own environment to run the CPU tests. Plain `--rehearse` only checks assembly and linking. Neither rehearsal creates a playable mod.

To regenerate the project’s button text after editing labels, use `node ui/make.cjs --write-lettering > ../lettering.svg`. Check the text, then replace `ui/lettering.svg` deliberately. This step uses locally available fonts, originally Arial Rounded MT Bold. The cached SVG contains only text pixels and makes normal builds independent of local fonts. The two inventory pictures are always generated from the private inputs.
