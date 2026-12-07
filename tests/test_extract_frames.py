import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "title-card-reader", "scripts", "extract_frames.py")
HAS_FFMPEG = shutil.which("ffmpeg") is not None


def run(*args):
    out = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)
    return out.returncode, json.loads(out.stdout)


class ExtractFramesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_missing_video(self):
        code, data = run(os.path.join(self.tmp, "nope.mp4"), "--out", self.tmp)
        self.assertNotEqual(code, 0)
        self.assertIn("error", data)

    @unittest.skipUnless(HAS_FFMPEG, "ffmpeg not installed")
    def test_extracts_fixed_and_scene_frames(self):
        video = os.path.join(self.tmp, "clip.mp4")
        # 4s clip: 2s red then 2s blue, so there is one hard scene change at 2s.
        subprocess.run([
            "ffmpeg", "-v", "error", "-y",
            "-f", "lavfi", "-i", "color=c=red:s=320x568:d=2:r=30",
            "-f", "lavfi", "-i", "color=c=blue:s=320x568:d=2:r=30",
            "-filter_complex", "[0][1]concat=n=2:v=1[v]", "-map", "[v]",
            "-pix_fmt", "yuv420p", video,
        ], check=True)
        out_dir = os.path.join(self.tmp, "frames")
        code, data = run(video, "--out", out_dir, "--times", "0.2,1,10")
        self.assertEqual(code, 0, data)
        fixed = [f for f in data["frames"] if f["kind"] == "fixed"]
        scene = [f for f in data["frames"] if f["kind"] == "scene"]
        self.assertEqual([f["t"] for f in fixed], [0.2, 1.0])  # 10s is past the end
        self.assertEqual(len(scene), 1)
        self.assertAlmostEqual(scene[0]["t"], 2.0, delta=0.1)
        for f in data["frames"]:
            self.assertTrue(os.path.getsize(f["file"]) > 0)

    @unittest.skipUnless(HAS_FFMPEG, "ffmpeg not installed")
    def test_bad_times(self):
        code, data = run(SCRIPT, "--out", self.tmp, "--times", "a,b")
        self.assertNotEqual(code, 0)
        self.assertIn("error", data)


if __name__ == "__main__":
    unittest.main()
