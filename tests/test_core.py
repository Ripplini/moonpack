import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from moonpack.cli import main
from moonpack.core import make_pack, make_preview, split_grid, trim_transparent, validate_pack


def make_sprite(path: Path, color=(255, 0, 0, 255), size=(100, 100), box=(30, 20, 70, 80)):
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    for x in range(box[0], box[2]):
        for y in range(box[1], box[3]):
            img.putpixel((x, y), color)
    img.save(path)
    return path


class TrimTest(unittest.TestCase):
    def test_trims_transparent_border_with_padding(self):
        img = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
        for x in range(30, 70):
            for y in range(20, 80):
                img.putpixel((x, y), (255, 0, 0, 255))
        out = trim_transparent(img, padding=8)
        self.assertEqual(out.size, (56, 76))

    def test_fully_transparent_unchanged(self):
        img = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
        self.assertEqual(trim_transparent(img).size, (10, 10))


class SplitTest(unittest.TestCase):
    def test_split_three_view(self):
        img = Image.new("RGBA", (300, 100), (0, 0, 0, 255))
        cells = split_grid(img, cols=3, rows=1)
        self.assertEqual(len(cells), 3)
        self.assertTrue(all(c.size == (100, 100) for c in cells))

    def test_split_rejects_zero(self):
        with self.assertRaises(ValueError):
            split_grid(Image.new("RGBA", (10, 10)), cols=0, rows=1)


class PackTest(unittest.TestCase):
    def test_make_and_validate_pack(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            idle = make_sprite(tmp / "a.png")
            done = make_sprite(tmp / "b.png", color=(0, 255, 0, 255))
            pack = tmp / "pack"
            manifest_path = make_pack([idle, done], pack, name="水水", author="水水喵")
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["name"], "水水")
            self.assertEqual(manifest["states"], {"idle": "idle.png", "thinking": "thinking.png"})
            self.assertEqual(validate_pack(pack), [])
            preview = make_preview(pack, tmp / "preview.png")
            self.assertTrue(preview.exists())

    def test_validate_catches_missing_idle(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = Path(tmp)
            (pack / "manifest.json").write_text(
                json.dumps({"name": "x", "states": {}}), encoding="utf-8"
            )
            self.assertTrue(any("idle" in p for p in validate_pack(pack)))

    def test_cli_pack_and_validate(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            idle = make_sprite(tmp / "idle.png")
            pack = tmp / "pack"
            rc = main(["pack", str(idle), "-o", str(pack), "--name", "demo"])
            self.assertEqual(rc, 0)
            self.assertEqual(main(["validate", str(pack)]), 0)


if __name__ == "__main__":
    unittest.main()
