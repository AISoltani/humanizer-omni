import glob
import os
import unittest

from helpers import FIX
from humanizer_omni import detect, pipeline
from humanizer_omni.context import detect_mode, normalize_mode, resolve_mode
from humanizer_omni.providers import CallOptions


class ContextTests(unittest.TestCase):
    def test_every_genre_sample_is_detected(self):
        files = sorted(glob.glob(os.path.join(FIX, "contexts", "*")))
        self.assertGreaterEqual(len(files), 14)
        for f in files:
            want = os.path.basename(f).split(".")[0].replace("persian_", "")
            with open(f, encoding="utf-8") as fh:
                got = detect_mode(fh.read())["mode"]
            self.assertEqual(got, want, f)

    def test_aliases(self):
        self.assertEqual(normalize_mode("professional"), "business")
        self.assertEqual(normalize_mode("--paper"), "academic")
        self.assertEqual(normalize_mode("CV"), "resume")
        self.assertEqual(normalize_mode("nonsense"), "auto")
        self.assertEqual(resolve_mode("legal", "anything")[0], "legal")

    def test_analyze_auto_reports_detection(self):
        with open(os.path.join(FIX, "contexts", "academic.txt"), encoding="utf-8") as fh:
            r = detect.analyze(fh.read(), "auto")
        self.assertEqual(r["mode"], "academic")
        self.assertEqual(r["mode_detected"]["mode"], "academic")

    def test_pipeline_resolves_auto(self):
        with open(os.path.join(FIX, "contexts", "legal.txt"), encoding="utf-8") as fh:
            res = pipeline.rewrite_text(fh.read(), pipeline.Options(dry_run=True, call=CallOptions(provider="anthropic")))
        self.assertEqual(res["report"]["mode"], "legal")


if __name__ == "__main__":
    unittest.main()
