"""Offline smoke test with a transient state and non-chronological selections."""
import copy
import json
import subprocess
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

from PIL import Image

from recording import scan, extract
from render import normalize, build


class RecordingTest(unittest.TestCase):
    def test_roundtrip(self):
        example = Path(__file__).resolve().parents[1] / "references/example.json"
        spec = json.loads(example.read_text(encoding="utf8"))
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            args = Namespace(video=root / "短片.mp4", work=root / "review", fps=6,
                             out=root / "result", manifest=root / "manifest.json")
            subprocess.run([
                "ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=white:s=360x800:d=3:r=6",
                "-vf", "drawbox=color=red:t=fill:enable='between(n,2,4)'",
                "-c:v", "mpeg4", str(args.video)
            ], check=True)
            scan(args)
            meta = json.loads((args.work / "meta.json").read_text())
            self.assertEqual(meta["count"], 18)
            self.assertTrue((args.work / "brief-00000.jpg").exists())
            invalid = copy.deepcopy(spec)
            invalid["paths"][0][1][0][0] = 17
            with self.assertRaises(ValueError):
                normalize(invalid, meta)
            spec["groups"][0]["items"].reverse()
            spec["groups"][0]["summary"] = "</script><b>test</b>"
            args.manifest.write_text(json.dumps(spec), encoding="utf8")
            build(args, meta, extract)
            self.assertEqual(len(list(args.out.iterdir())), 2)
            with Image.open(next(args.out.glob("*.jpg"))) as image:
                self.assertEqual(image.size, (5664, 3318))
            page = next(args.out.glob("*.html")).read_text(encoding="utf8")
            self.assertNotIn("</script><b>", page)
            self.assertNotIn("%%", page)
            assets = json.loads(page.split('id="assets">')[1].split("</script>")[0])
            self.assertEqual(len(assets), 5)
            doc, _ = normalize(spec, meta)
            self.assertEqual(doc["paths"][0][1][0][0], "005")
            with self.assertRaises(FileExistsError):
                build(args, meta, extract)


if __name__ == "__main__":
    unittest.main()
