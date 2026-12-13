#!/usr/bin/env python3
"""Build the release ZIP: dist/humanizer-omni-vX.Y.Z.zip

    python3 dev/package.py

The ZIP holds one folder, humanizer-omni/, with exactly one SKILL.md at its root:
the layout Claude, ChatGPT and Gemini skill uploads expect. Files get normal
permissions (some uploaders reject owner-only files). Runs validate.py first.
"""
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "humanizer-omni"
SKIP_DIRS = {"__pycache__", ".pytest_cache", ".git", "build", "dist", "out", ".venv", "node_modules"}
SKIP_FILES = {".DS_Store"}
EXECUTABLE = {"install.sh", "install.py", "scripts/hz.py"}
MAX_FILES, MAX_BYTES = 500, 50 * 1024 * 1024


def files():
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if p.is_dir() or any(part in SKIP_DIRS for part in rel.parts) or p.name in SKIP_FILES or p.suffix == ".pyc":
            continue
        if rel.parts[0] == "dist" or p.name.endswith((".egg-info", ".bak")):
            continue
        yield p, rel


def main() -> int:
    if subprocess.run([sys.executable, str(ROOT / "dev" / "validate.py")]).returncode:
        return 1
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    out = ROOT.parent / "dist" / f"{NAME}-v{version}.zip"
    out.parent.mkdir(exist_ok=True)
    items = list(files())
    skills = [r for _, r in items if r.name == "SKILL.md"]
    if len(skills) != 1 or str(skills[0]) != "SKILL.md":
        print(f"expected exactly one SKILL.md at the root, found {skills}")
        return 1
    if len(items) > MAX_FILES:
        print(f"{len(items)} files; ChatGPT allows {MAX_FILES}")
        return 1
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p, rel in items:
            info = zipfile.ZipInfo(f"{NAME}/{rel.as_posix()}", date_time=(2026, 1, 1, 0, 0, 0))
            mode = 0o755 if rel.as_posix() in EXECUTABLE else 0o644
            info.external_attr = (0o100000 | mode) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes())
    size = out.stat().st_size
    if size > MAX_BYTES:
        print(f"{size} bytes is over the 50 MB upload limit")
        return 1
    print(f"wrote {out} ({len(items)} files, {size / 1024 / 1024:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
