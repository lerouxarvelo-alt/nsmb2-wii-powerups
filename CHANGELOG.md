# Changelog

## v1.1.1 · On-console installer

- Add a [Universal-Updater QR](README.md#install-on-your-3ds) and a [manual SD option](docs/INSTALL.md). Players only need their own installed USA digital Gold game on a modded 3DS.
- Build the Luma overlay from a multi-file patch in GodMode9. Check the download, each game input and all 11 outputs. Leave existing title folders alone.
- Preserve the tested 1.1 gameplay files byte for byte. No reinstall is needed for that build.

## v1.1.0 · First public source release

This version corresponds to the 1.1 build tested on a physical 3DS.

### Gameplay

- Ice Flower with bouncing iceballs, enemy-specific responses and frozen blocks that can be lifted, thrown, shattered or ridden underwater.
- Penguin Suit with automatic full-speed sliding, a variable-height slide jump, water skimming and directional swimming.
- Propeller Mushroom with a boost, glide, drill and wall kicks. The fixed camera no longer sets the boost ceiling. Solid ceilings still stop the player.
- Spin jumps, midair twirls, a touch-screen picker and in-session map and reserve icons for custom forms.

### Changes from the private 1.0 build

- Native model restores respect the original vertex counts. Mesh switches wait for submitted draws and validate the current rig.
- The menu holds one pending request, waits through transformations and lets the native Mega shrink complete before applying the next form.
- Penguin suppresses dry slide skid clouds and uses revised slide audio. Ordinary dash effects remain active.
- See [validation notes](tests/Validation-1.1.md) for the measured results and limits.

### For contributors

The source release includes native tests, a local Wii asset importer, the 3DS build tools and a read-only overlay verifier. The public archives contain no game files.
