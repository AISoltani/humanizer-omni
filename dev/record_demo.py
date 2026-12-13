#!/usr/bin/env python3
"""Record the README screenshots and the Human Signal demo GIF.

Needs Playwright with Chromium and ffmpeg:  python3 dev/record_demo.py
The 3D page is filmed by stepping its clock, so every recording is identical.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "scripts" / "humanizer_omni" / "web"
A = ROOT / "assets"
GL = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]


def editor(pg) -> None:
    pg.set_viewport_size({"width": 1360, "height": 860})
    pg.goto((WEB / "index.html").as_uri())
    pg.click("#btnSample")
    pg.wait_for_timeout(400)
    pg.click("#btnMark")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(A / "editor.png"))


def signal(pg, frames_dir: Path) -> None:
    pg.set_viewport_size({"width": 1200, "height": 680})
    pg.goto((WEB / "signal.html").as_uri() + "?capture")
    pg.wait_for_timeout(1500)
    script = [  # (frames, action before the run)
        (3, "HS.setText('', true)"),
        (34, "HS.setText(HS.samples.AI_SAMPLE, false)"),
        (18, None),
        (40, "HS.setText(HS.samples.HUMAN_SAMPLE, false)"),
        (24, None),
    ]
    n = 0
    for count, action in script:
        if action:
            pg.evaluate(action)
        for _ in range(count):
            pg.evaluate("for (let i = 0; i < 3; i++) HS.step(1/36); HS.render();")
            pg.screenshot(path=str(frames_dir / f"f{n:04d}.jpg"), type="jpeg", quality=92)
            n += 1
    pg.evaluate("HS.setText(HS.samples.AI_SAMPLE, true); HS.S.morph = 0.62; for (let i=0;i<6;i++) HS.step(0.02); HS.S.morph = 0.62; HS.render();")
    pg.screenshot(path=str(A / "signal.jpg"), type="jpeg", quality=86)


def main() -> int:
    if not shutil.which("ffmpeg"):
        print("ffmpeg is required")
        return 1
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        b = p.chromium.launch(args=GL)
        pg = b.new_page()
        editor(pg)
        signal(pg, Path(tmp))
        b.close()
        pal = Path(tmp) / "pal.png"
        vf = "fps=10,scale=720:-1:flags=lanczos"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "12", "-i", f"{tmp}/f%04d.jpg", "-vf", vf + ",palettegen=max_colors=96:stats_mode=diff", str(pal)], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "12", "-i", f"{tmp}/f%04d.jpg", "-i", str(pal), "-lavfi",
                        vf + "[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle", "-loop", "0", str(A / "signal.gif")], check=True)
    for f in ("editor.png", "signal.jpg", "signal.gif"):
        print(f"assets/{f}: {(A / f).stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
