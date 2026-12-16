# Install Wii Power-Ups on a 3DS

You need your own installed **New Super Mario Bros. 2 Gold Edition, USA digital** (`0004000000137E00`). The mod works in Solo Play. The regular cartridge and other regions have different game code. No Wii files, PC, game dump or developer tools are required for the QR install.

Use a modded 3DS with [Luma3DS](https://github.com/LumaTeam/Luma3DS/wiki/Optional-features), [GodMode9](https://github.com/d0k3/GodMode9/releases/tag/v2.2.3) and [Universal-Updater](https://universal-team.net/projects/universal-updater). This guide targets GodMode9 2.2.3. Leave at least 40 MiB free on the SD card. Close the game and back up your save and any existing Gold mod before starting.

## 1. Download

![Scan in Universal-Updater](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/download/v1.1.1/NSMB2-QR.png)

1. Open **Universal-Updater** on the 3DS. Go to **Settings → Select UniStore → +** and tap the QR icon. Use the scanner inside Universal-Updater. FBI and the HOME Menu camera cannot install this patch.
2. Scan the code, accept the store and select **NSMB2 Wii Power-Ups**. Open its entry and choose **Download 3DS patch**. Confirm and let the queue finish before exiting.
3. If scanning fails, enlarge the [QR image](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/download/v1.1.1/NSMB2-QR.png) or enter this UniStore URL using the same **+** menu.

```text
https://raw.githubusercontent.com/lerouxarvelo-alt/nsmb2-wii-powerups/main/3ds/NSMB2.unistore
```

**Manual SD option** — Skip the QR step. Download [NSMB2-Wii-PowerUps-1.1.1-3DS.zip](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/releases/download/v1.1.1/NSMB2-Wii-PowerUps-1.1.1-3DS.zip), extract it and merge its `gm9` folder into the root of the SD card. Preserve your other scripts. Both download methods put the same two files on the card.

```text
/gm9/in/NSMB2-Wii/NSMB2-Wii-1.1.1.bpm
/gm9/scripts/NSMB2-Wii.gm9
```

## 2. Apply the patch

1. Power off. Hold **START** as you turn on the 3DS. Choose **GodMode9** if a menu appears.
2. Press **HOME**, open **Scripts…**, select **NSMB2-Wii** and confirm the install. If you also see **Lua scripts**, stay with **Scripts…**. Acknowledge the patch success prompt and wait for the final **Wii Power-Ups installed!** message before restarting.
3. The script checks the patch, reads your installed game and creates a separate folder on the SD card. It checks all 11 results before activating the mod. It never needs permission to write to NAND. Leave your console powered on until the script finishes.

## 3. Play

Once the installer finishes, [hold **R** and press **START**](https://3ds.hacks.guide/godmode9-usage.html) to turn off the system from GodMode9. Hold **SELECT** while turning it back on. Check **Enable game patching** in Luma3DS and press **START** to save and reboot. This setting also activates any patches you have for other titles.

Open **Gold Edition → Solo Play → 1-1**. Look for the blue **Power-Ups** button below the Star Coins. Walk left at the start for the two suits. If your 1.1 build already works, you have the same gameplay files.

## If something goes wrong

- **Gold already has a Luma folder** — The script refuses to merge mods. Back up and move the existing `/luma/titles/0004000000137E00/` folder outside `/luma/titles/` before trying again. If all 11 files already match, it reports that and stops.
- **Missing or damaged patch** — Download again and let the queue finish. Check that both paths above exist on the same SD card.
- **USA digital Gold was not found** — Confirm the installed USA Gold game launches on this console. A cartridge, add-on data or an installer file on the SD card alone will not work.
- **Verification failed** — Check the game edition, free space and SD card. The installer uses a fresh `/gm9/out/NSMB2-YYMMDD-HHMMSS/` directory while working. An interrupted run may leave private game data there. Keep it private. The script does not touch older work folders.
- **The game still shows Score** — Fully restart with game patching enabled. Check that the title folder contains `code.bin`, `exheader.bin` and `romfs/` directly.
- [Report an installer error](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/issues/new/choose) with the exact message and your GodMode9 version. Please keep game files, saves, serial numbers and console keys private.

## Remove the mod

Close the game. Move only this mod’s `/luma/titles/0004000000137E00/` folder outside `/luma/titles/` and restore any prior Gold folder you backed up. You can remove the two installer files listed above. Leave the installed game, saves and other titles alone. Restart the console.

The patch contains the changes for Wii Power-Ups, including adapted resources. The original project code is MIT licensed. Nintendo retains ownership of its content. [Credits and notices](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/blob/main/docs/CREDITS.md).
