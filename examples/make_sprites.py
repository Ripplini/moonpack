"""Generate the example sprites and pack (no binary assets in git).

Usage:
    python examples/make_sprites.py
    moonpack pack examples/sprites/idle.png examples/sprites/thinking.png \
        examples/sprites/working.png examples/sprites/waiting.png \
        examples/sprites/done.png examples/sprites/error.png \
        examples/sprites/click.png \
        -o examples/shuishui-pack --name 水水 --author 水水喵
"""
from pathlib import Path

from PIL import Image, ImageDraw

STATES = {
    "idle": ((138, 115, 100), "o o"),
    "thinking": ((120, 130, 180), "- -"),
    "working": ((90, 160, 120), "> <"),
    "waiting": ((180, 160, 90), "o -"),
    "done": ((255, 180, 80), "^ ^"),
    "error": ((200, 90, 90), "x x"),
    "click": ((220, 140, 180), "* *"),
}


def main() -> None:
    out = Path(__file__).parent / "sprites"
    out.mkdir(parents=True, exist_ok=True)
    for name, (color, eyes) in STATES.items():
        img = Image.new("RGBA", (200, 240), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rectangle([60, 30, 140, 110], fill=color + (255,))
        d.rectangle([75, 60, 125, 105], fill=(255, 227, 194, 255))
        d.text((88, 78), eyes, fill=(30, 30, 30, 255))
        d.rectangle([95, 15, 115, 30], fill=(255, 209, 102, 255))
        d.rectangle([55, 110, 145, 210], fill=(245, 245, 245, 255))
        d.rectangle([95, 125, 105, 135], fill=(255, 209, 102, 255))
        img.save(out / f"{name}.png")
        print(out / f"{name}.png")


if __name__ == "__main__":
    main()
