#!/usr/bin/env python3
"""Check that the browser detector (dev/web/core.js) scores exactly like detect.py.

    python3 dev/check_parity.py        # needs Playwright with Chromium

Run after any change to detect.py, context.py, core.js or the lexicon.
"""
import glob
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from humanizer_omni.context import detect_mode  # noqa: E402
from humanizer_omni.detect import analyze  # noqa: E402


def main() -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright is not installed; skipping (pip install playwright && playwright install chromium).")
        return 0
    files = sorted(glob.glob(str(ROOT / "tests" / "fixtures" / "**" / "*.*"), recursive=True))
    files += [str(ROOT / "examples" / "before.md"), str(ROOT / "examples" / "after.md")]
    bad = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto((ROOT / "scripts" / "humanizer_omni" / "web" / "index.html").as_uri())
        for f in files:
            if f.endswith(".json"):
                continue
            t = Path(f).read_text(encoding="utf-8")
            js = pg.evaluate("([t]) => { const r = analyze(t, 'auto', null); return [r.score, r.mode, r.lang]; }", [t])
            py = analyze(t, "auto")
            ok = abs(js[0] - py["score"]) <= 1 and js[1] == py["mode"] and js[2] == py["lang"]
            bad += not ok
            print(f"{'ok ' if ok else 'BAD'} {Path(f).name:<24} python {py['score']:>3} {py['mode']:<10} {py['lang']}   browser {js[0]:>3} {js[1]:<10} {js[2]}")
        b.close()
    if errors:
        print("page errors:", errors)
    print("parity OK" if not bad and not errors else f"{bad} mismatches")
    return 1 if bad or errors else 0


if __name__ == "__main__":
    sys.exit(main())
