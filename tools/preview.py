#!/usr/bin/env python3
"""Build an offline, self-contained WebAssembly version of the ice test range."""
import argparse
import base64
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, nargs="?", default=ROOT / "build/Ice-Flower-Test.html")
    args = parser.parse_args()
    zig = shutil.which("zig")
    if not zig:
        parser.error("Zig is required for the browser preview. See docs/BUILDING.md.")
    if args.out.exists() or args.out.is_symlink():
        parser.error("Choose a new output file. Existing files are left intact.")
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "mechanics.wasm"
        env = dict(os.environ, ZIG_GLOBAL_CACHE_DIR=tmp + "/cache", ZIG_LOCAL_CACHE_DIR=tmp + "/obj")
        subprocess.run([zig, "c++", "-target", "wasm32-freestanding", "-std=c++17",
                        "-fno-exceptions", "-fno-rtti", "-nostdlib", "-Wl,--no-entry",
                        "-Wl,--export=reset", "-Wl,--export=tick", "-Wl,--export=readState",
                        "-Wl,--export=freezeDuration",
                        "-Wl,--export-memory", "-O3", "-s", ROOT / "preview/Bindings.cpp",
                        "-o", target], env=env, check=True)
        encoded = base64.b64encode(target.read_bytes()).decode("ascii")
    page = (ROOT / "preview/Range.html.in").read_text(encoding="utf-8")
    notice = (ROOT / "LICENSE").read_text(encoding="utf-8")
    if page.count("__WASM__") != 1:
        parser.error("The template must have exactly one WebAssembly placeholder.")
    page = page.replace("__WASM__", encoded).replace("<html ", "<!--\n" + notice + "-->\n<html ", 1)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("x", encoding="utf-8") as output:
        output.write(page)
    print("Preview built", args.out)


if __name__ == "__main__":
    main()
