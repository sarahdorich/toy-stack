"""Check every toy before it goes in the repo.

    python scripts/check.py

Prints one line per problem and exits with 1 if there are any.
"""

import re
import subprocess
import sys
from pathlib import Path

import trimesh
import yaml

ROOT = Path(__file__).resolve().parent.parent
BED = {"wide": 70, "deep": 80, "tall": 90}  # x, y, z of the Toybox in mm
SLACK = 0.01
NEEDED = ["README.md", "toy.yml", "finished.jpg"]
LICENSE = {False: "CC BY-NC 4.0", True: "All Rights Reserved"}  # by paid


def check_mesh(stl, plate):
    mesh = trimesh.load(stl, force="mesh")
    if not mesh.is_watertight:
        yield "not watertight"
    # a hidden slot inside a part is a shell with negative volume, not another piece
    pieces = sum(shell.volume > 0 for shell in mesh.split(only_watertight=False))
    if pieces != 1 and not plate:
        yield f"{pieces} separate pieces, expected 1 (or set plate: true)"
    for size, (word, limit) in zip(mesh.extents, BED.items()):
        if size > limit + SLACK:
            yield f"{size:.1f} mm {word}, the limit is {limit}"
    bottom = mesh.bounds[0][2]
    if abs(bottom) > SLACK:
        yield f"bottom is at z = {bottom:.2f}, it should be 0"


def check_listing(toy):
    if not toy.get("name"):
        yield "no name"
    if not toy.get("description"):
        yield "no description"
    if not toy.get("alt"):
        yield "no alt text for the finished picture"
    for key in ("printed", "paid"):
        if not isinstance(toy.get(key), bool):
            yield f"{key} should be true or false"
    # the Toybox form needs these too, see docs/toybox-upload.md
    steps = str(toy.get("special_instructions") or "")
    for words in ("100% size", "Support set to None", "Not for children under 3"):
        if words not in steps:
            yield f"special_instructions should say '{words}'"
    if not toy.get("original_source"):
        yield "no original_source"
    license = LICENSE.get(toy.get("paid"))
    if license and toy.get("license") != license:
        yield f"license should be {license} when paid is {str(toy['paid']).lower()}"
    tags = toy.get("tags") or []
    if not 5 <= len(tags) <= 8:
        yield f"{len(tags)} tags, there should be 5 to 8"
    for tag in tags:
        if not re.fullmatch(r"[a-z0-9]+", str(tag)):
            yield f"tag '{tag}' should be one lowercase word"


def check_toy(folder, in_git):
    for name in NEEDED:
        if not (folder / name).exists():
            yield folder, f"missing {name}"
    if not (folder / "toy.yml").exists():
        return
    toy = yaml.safe_load((folder / "toy.yml").read_text())
    for problem in check_listing(toy):
        yield folder / "toy.yml", problem

    parts = {folder / p["file"]: p for p in toy.get("parts") or []}
    if not parts:
        yield folder / "toy.yml", "no parts"
    for stl, part in parts.items():
        if not stl.with_suffix(".jpg").exists():
            yield stl, "no picture with the same name"
        if stl.exists():
            for problem in check_mesh(stl, part.get("plate", False)):
                yield stl, problem
        elif not toy.get("paid"):
            yield stl, "listed in toy.yml but the file is missing"

    for stl in sorted(folder.rglob("*.stl")):
        # these folders hold files nobody should print
        if not {"assembled", "old-ramp"} & set(stl.parts) and stl not in parts:
            yield stl, "not listed in toy.yml"

    # paid can't be missing by accident: check_listing makes sure it's there
    if toy.get("paid"):
        for path in in_git:
            if folder in path.parents and path.suffix.lower() == ".stl":
                yield path, "this toy is marked paid, so its STLs can't be in git"


def find_toys(toys):
    for folder in sorted(f for f in toys.iterdir() if f.is_dir()):
        # a folder of toys, like toy-figurines
        if any(folder.glob("*/toy.yml")):
            yield from sorted(f for f in folder.iterdir() if f.is_dir())
        else:
            yield folder


def main():
    listed = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True)
    in_git = [ROOT / name for name in listed.stdout.split("\0") if name]
    problems = []

    main_readme = (ROOT / "README.md").read_text()
    folders = list(find_toys(ROOT / "toys"))
    for folder in folders:
        problems += check_toy(folder, in_git)
        if f"]({folder.relative_to(ROOT).as_posix()}" not in main_readme:
            problems.append((folder, "not in the main README table"))

    for path in sorted((ROOT / "toys").rglob("*")):
        if path.name not in ("README.md", ".DS_Store") and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*(\.[a-z]+)?", path.name):
            problems.append((path, "names should be lowercase with dashes"))

    toy_files = [*(ROOT / "toys").rglob("README.md"), *(ROOT / "toys").rglob("toy.yml")]
    for path in [ROOT / "README.md", *sorted(toy_files)]:
        if "[SARAH:" in path.read_text():
            problems.append((path, "still has a [SARAH: ] note"))

    for path, problem in problems:
        print(f"{path.relative_to(ROOT)}: {problem}")
    if problems:
        sys.exit(1)
    print(f"{len(folders)} toys, no problems")


if __name__ == "__main__":
    main()
