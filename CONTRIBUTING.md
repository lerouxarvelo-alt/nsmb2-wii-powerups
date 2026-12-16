# Contributing

You can fork this project and build your own version without opening a pull request. If you want a change included here, keep it focused and explain what a player or developer will notice.

## First run

Use a local checkout and run the following with Python 3.9+ and a C++17 compiler. These commands test the mechanics, importer, data and installer. The last one enables memory and undefined-behavior checks on supported compilers.

```sh
python3 -B tools/test.py
python3 -B tests/Source.py
python3 -B tests/Installer.py
CXX=clang++ python3 -B tools/test.py --sanitize
```

GitHub runs the source checks on Linux with GCC and Clang. It never needs your game files. The [build guide](docs/BUILDING.md) covers the optional transition, ARM and full overlay tests.

## Where to start

- For **gameplay**, make a small failing example in [Mechanics.cpp](tests/Mechanics.cpp) or [Suits.cpp](tests/Suits.cpp). Keep simulation changes separate from the game adapter where possible.
- For **enemy behavior**, record the profile ID and the observed interaction on land and in water. The [profile table](tests/Playtest.csv) distinguishes a short stun from a solid block.
- For **visuals or sound**, check a normal form, a custom form and a transition between them. Include the level, character, renderer or console, and frame or audio behavior you saw.
- For **installer changes**, test cancellation, damaged downloads, incompatible games, a clean install and an existing mod. Keep the download limited to a patch and script.
- For **ports**, verify the new executable and its symbols independently. Gold offsets are specific to one revision.

## Before opening a pull request

1. Keep original game files, generated headers, binaries, private build folders, saves, captures with personal data and dumps out of Git. Keep local inputs outside the checkout.
2. Stage only the files you intend to contribute. Run `git diff --cached --check`, `python3 -B tools/check_source.py` and `git diff --cached`. The checker reads the Git index. Review the diff yourself as well.
3. Describe how to reproduce the old behavior, what changed, and which tests you ran. Mention any cases you could not test. A contribution to the standalone engine does not require a 3DS.
4. Only submit work you have permission to share under the [MIT License](LICENSE). Retain applicable third-party notices.

For a lockup, [open a bug report](https://github.com/lerouxarvelo-alt/nsmb2-wii-powerups/issues/new/choose) with the last two forms, reserve item, level and final input. An error screen is optional. Please keep console identifiers, IP addresses, memory dumps and private builds out of issues.
