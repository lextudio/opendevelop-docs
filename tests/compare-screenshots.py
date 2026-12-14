#!/usr/bin/env python3
"""Shows which screenshots changed, after tests/take-screenshots.py replaced them.

  tests/compare-screenshots.py [--baseline FOLDER]

It compares the pictures in the images folders with the committed ones, or with a copy of the repository's images in
FOLDER. Pixels in the rectangles of tests/screenshot-masks.json (text that differs on every run, such as times and temporary
paths) are not compared. A changed picture gets a copy with the differences in red in tmp/screenshot-diff/. Needs Pillow.

A difference only says that the picture is not the same as before. Look at it to decide whether that is right.
"""
import argparse, io, json, pathlib, subprocess, sys

from PIL import Image, ImageChops, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDERS = ("manual/images", "ui-framework/images")
MASKS = ROOT / "tests" / "screenshot-masks.json"
OUTPUT = ROOT / "tmp" / "screenshot-diff"
CHANNEL = 32      # a smaller difference of a color channel is antialiasing
PIXELS = 50       # this many pixels may differ; two runs of one build differ in nothing outside the masks


def committed(name):
    result = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{name}"], capture_output=True)
    return Image.open(io.BytesIO(result.stdout)) if result.returncode == 0 else None


def compare(old, new, masks):
    """The number of pixels that differ outside the masks, and a picture that shows them."""
    old, new = old.convert("RGB"), new.convert("RGB")
    difference = ImageChops.difference(old, new)
    red, green, blue = difference.split()
    changed = ImageChops.lighter(ImageChops.lighter(red, green), blue).point(lambda value: 255 if value > CHANNEL else 0)
    draw = ImageDraw.Draw(changed)
    for x0, y0, x1, y1 in masks:
        draw.rectangle((x0, y0, x1 - 1, y1 - 1), fill=0)
    count = changed.histogram()[255]
    marked = new.copy()
    marked.paste((255, 0, 0), mask=changed)
    shade = ImageDraw.Draw(marked, "RGBA")
    for x0, y0, x1, y1 in masks:
        shade.rectangle((x0, y0, x1 - 1, y1 - 1), fill=(128, 128, 128, 96))
    return count, marked


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--baseline", type=pathlib.Path, help="compare with the images under this folder instead of HEAD")
    baseline = parser.parse_args().baseline
    masks = json.loads(MASKS.read_text()) if MASKS.exists() else {}
    OUTPUT.mkdir(parents=True, exist_ok=True)
    changed = 0
    names = sorted(str(path.relative_to(ROOT)) for folder in FOLDERS for path in (ROOT / folder).glob("*.png"))
    for name in names:
        if baseline:
            old = Image.open(baseline / name) if (baseline / name).exists() else None
        else:
            old = committed(name)
        new = Image.open(ROOT / name)
        if old is None:
            print(f"new      {name}")
        elif old.size != new.size:
            print(f"resized  {name}: {old.size[0]}x{old.size[1]} -> {new.size[0]}x{new.size[1]}")
        else:
            count, marked = compare(old, new, masks.get(name, []))
            if count <= PIXELS:
                continue
            marked.save(OUTPUT / name.replace("/", "-"))
            print(f"changed  {name}: {count} pixels")
        changed += 1
    print(f"{changed} of {len(names)} pictures differ.")
    sys.exit(1 if changed else 0)


if __name__ == "__main__":
    main()
