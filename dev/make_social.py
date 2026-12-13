#!/usr/bin/env python3
"""Render assets/social-preview.png (1280x640), the image GitHub shows when the repo link is shared.

    python3 dev/make_social.py      # needs Playwright with Chromium and Pillow

Upload the result in the repo's Settings, General, Social preview.
The card text lives in dev/web/social-card.html; the bust comes from assets/signal.jpg.
"""
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    from PIL import Image
    from playwright.sync_api import sync_playwright

    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        shutil.copy(ROOT / "dev" / "web" / "social-card.html", t / "card.html")
        shutil.copy(ROOT / "assets" / "logo-256.png", t / "logo-256.png")
        Image.open(ROOT / "assets" / "signal.jpg").crop((440, 0, 866, 600)).save(t / "bust.jpg", quality=92)
        out = ROOT / "assets" / "social-preview.png"
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1280, "height": 640})
            pg.goto((t / "card.html").as_uri())
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(out))
            b.close()
    Image.open(out).convert("RGB").save(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
