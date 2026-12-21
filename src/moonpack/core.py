"""Core image processing for MoonPack.

Everything here is pure Pillow and runs anywhere Python runs,
so the whole pipeline can be verified in CI without a desktop.
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

STATES = ["idle", "thinking", "working", "waiting", "done", "error", "click"]

DEFAULT_LINES = {
    "click": ["嗯？", "我在呢"],
    "done": ["搞定啦！"],
    "error": ["出错了，看看我…"],
    "waiting": ["等你确认哦"],
}


def trim_transparent(img: Image.Image, padding: int = 8) -> Image.Image:
    """Crop fully transparent borders, keeping a small padding."""
    img = img.convert("RGBA")
    bbox = img.getchannel("A").getbbox()
    if bbox is None:
        return img
    left = max(bbox[0] - padding, 0)
    upper = max(bbox[1] - padding, 0)
    right = min(bbox[2] + padding, img.width)
    lower = min(bbox[3] + padding, img.height)
    return img.crop((left, upper, right, lower))


def split_grid(img: Image.Image, cols: int, rows: int) -> list[Image.Image]:
    """Split a sprite sheet / three-view sheet into equal cells, row-major."""
    if cols < 1 or rows < 1:
        raise ValueError("cols and rows must be >= 1")
    img = img.convert("RGBA")
    cell_w, cell_h = img.width // cols, img.height // rows
    cells = []
    for r in range(rows):
        for c in range(cols):
            cells.append(
                img.crop((c * cell_w, r * cell_h, (c + 1) * cell_w, (r + 1) * cell_h))
            )
    return cells


def make_pack(
    images: list[Path],
    out_dir: Path,
    name: str,
    author: str = "",
    scale: float = 1.0,
) -> Path:
    """Build a character pack folder from state images.

    The first image becomes ``idle``; the rest map onto STATES in order.
    Missing states are omitted from the manifest so runtimes can fall
    back to ``idle.png``.
    """
    if not images:
        raise ValueError("at least one image is required")
    out_dir.mkdir(parents=True, exist_ok=True)

    states: dict[str, str] = {}
    for state, src in zip(STATES, images):
        with Image.open(src) as img:
            trimmed = trim_transparent(img)
            filename = f"{state}.png"
            trimmed.save(out_dir / filename)
            states[state] = filename

    manifest = {
        "name": name,
        "author": author,
        "version": "1.0.0",
        "scale": scale,
        "states": states,
        "lines": DEFAULT_LINES,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return manifest_path


def validate_pack(pack_dir: Path) -> list[str]:
    """Return a list of problems with a pack; empty list means valid."""
    problems: list[str] = []
    manifest_path = pack_dir / "manifest.json"
    if not manifest_path.exists():
        return ["manifest.json missing"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"manifest.json is not valid JSON: {e}"]

    if not manifest.get("name"):
        problems.append("manifest.name is empty")
    states = manifest.get("states") or {}
    if "idle" not in states:
        problems.append("states.idle is required")
    for state, filename in states.items():
        if state not in STATES:
            problems.append(f"unknown state: {state}")
        path = pack_dir / filename
        if not path.exists():
            problems.append(f"missing image for {state}: {filename}")
            continue
        try:
            with Image.open(path) as img:
                if img.mode != "RGBA":
                    problems.append(f"{filename} should be RGBA, got {img.mode}")
        except Exception as e:  # noqa: BLE001 - report any unreadable image
            problems.append(f"{filename} is not a readable image: {e}")
    return problems


def make_preview(pack_dir: Path, out_path: Path, cell: int = 160) -> Path:
    """Render all state images side by side on a checkerboard."""
    manifest = json.loads((pack_dir / "manifest.json").read_text(encoding="utf-8"))
    states = [s for s in STATES if s in manifest.get("states", {})]
    width = max(len(states), 1) * cell
    preview = Image.new("RGBA", (width, cell), (44, 46, 82, 255))
    for i, state in enumerate(states):
        with Image.open(pack_dir / manifest["states"][state]) as img:
            thumb = img.convert("RGBA")
            thumb.thumbnail((cell - 16, cell - 16))
            x = i * cell + (cell - thumb.width) // 2
            y = cell - thumb.height - 8
            preview.alpha_composite(thumb, (x, y))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    preview.save(out_path)
    return out_path
