"""MoonPack command line interface."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image

from . import __version__
from .core import make_pack, make_preview, split_grid, trim_transparent, validate_pack


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="moonpack",
        description="Turn character artwork into desktop-pet character packs.",
    )
    parser.add_argument("--version", action="version", version=f"moonpack {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("pack", help="build a character pack from state images")
    p.add_argument("images", nargs="+", type=Path, help="idle first, then other states")
    p.add_argument("-o", "--out", type=Path, required=True, help="output pack folder")
    p.add_argument("--name", required=True, help="character name")
    p.add_argument("--author", default="", help="author name")
    p.add_argument("--scale", type=float, default=1.0)

    p = sub.add_parser("split", help="split a sprite/three-view sheet into cells")
    p.add_argument("image", type=Path)
    p.add_argument("--cols", type=int, required=True)
    p.add_argument("--rows", type=int, default=1)
    p.add_argument("-o", "--out", type=Path, required=True)

    p = sub.add_parser("trim", help="trim transparent borders of one image")
    p.add_argument("image", type=Path)
    p.add_argument("-o", "--out", type=Path, required=True)
    p.add_argument("--padding", type=int, default=8)

    p = sub.add_parser("validate", help="validate a character pack folder")
    p.add_argument("pack", type=Path)

    p = sub.add_parser("preview", help="render a preview strip for a pack")
    p.add_argument("pack", type=Path)
    p.add_argument("-o", "--out", type=Path, default=Path("preview.png"))

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "pack":
        manifest = make_pack(args.images, args.out, args.name, args.author, args.scale)
        print(f"pack created: {manifest}")
        problems = validate_pack(args.out)
        if problems:
            print("validation problems:", *problems, sep="\n  - ")
            return 1
        print("validation: ok")
        return 0

    if args.command == "split":
        args.out.mkdir(parents=True, exist_ok=True)
        with Image.open(args.image) as img:
            cells = split_grid(img, args.cols, args.rows)
        for i, cell in enumerate(cells):
            path = args.out / f"cell-{i}.png"
            trim_transparent(cell).save(path)
            print(path)
        return 0

    if args.command == "trim":
        with Image.open(args.image) as img:
            trim_transparent(img, args.padding).save(args.out)
        print(args.out)
        return 0

    if args.command == "validate":
        problems = validate_pack(args.pack)
        if problems:
            print("invalid pack:", *problems, sep="\n  - ")
            return 1
        print("pack is valid")
        return 0

    if args.command == "preview":
        print(make_preview(args.pack, args.out))
        return 0

    return 2


if __name__ == "__main__":
    sys.exit(main())
