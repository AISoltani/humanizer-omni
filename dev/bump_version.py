#!/usr/bin/env python3
"""Set the version everywhere at once and open a changelog entry.

    python3 dev/bump_version.py 1.2.0            # explicit
    python3 dev/bump_version.py minor            # 1.1.0 -> 1.2.0  (also: major, patch)
    python3 dev/bump_version.py patch --note "Fix model name for Gemini"

Updates VERSION, SKILL.md, the Python package, both plugin manifests, the marketplace
file, pyproject.toml, package.json, the lexicon, and adds a dated heading to CHANGELOG.md.
Then rebuilds the web pages so they show the new number.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def current() -> str:
    return (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def next_version(cur: str, part: str) -> str:
    if re.fullmatch(r"\d+\.\d+\.\d+", part):
        return part
    major, minor, patch = (int(x) for x in cur.split("."))
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise SystemExit("version must be X.Y.Z, major, minor or patch")


def sub(path: str, pattern: str, repl: str, count: int = 1) -> None:
    p = ROOT / path
    text = p.read_text(encoding="utf-8")
    new, n = re.subn(pattern, repl, text, count=count, flags=re.M)
    if n == 0:
        raise SystemExit(f"could not find the version in {path}")
    p.write_text(new, encoding="utf-8")


def set_json(path: str, setter) -> None:
    p = ROOT / path
    data = json.loads(p.read_text(encoding="utf-8"))
    setter(data)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("version")
    ap.add_argument("--note", action="append", default=[], help="a changelog line (repeatable)")
    a = ap.parse_args()
    old = current()
    new = next_version(old, a.version)
    (ROOT / "VERSION").write_text(new + "\n", encoding="utf-8")
    sub("SKILL.md", r'^  version: "[^"]+"', f'  version: "{new}"')
    sub("scripts/humanizer_omni/__init__.py", r'^__version__ = "[^"]+"', f'__version__ = "{new}"')
    sub("pyproject.toml", r'^version = "[^"]+"', f'version = "{new}"')
    for path in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", "package.json"):
        set_json(path, lambda d: d.__setitem__("version", new))
    set_json(".claude-plugin/marketplace.json", lambda d: [pl.__setitem__("version", new) for pl in d["plugins"]])
    set_json("scripts/humanizer_omni/data/lexicon.json", lambda d: d.__setitem__("version", new))
    for doc in ("README.md", "INSTALL.md", "assets/banner.svg"):
        p = ROOT / doc
        if p.exists():
            t = p.read_text(encoding="utf-8")
            for a_, b_ in ((f"version-{old}-", f"version-{new}-"), (f"v{old}.zip", f"v{new}.zip"), (f"**{old}**", f"**{new}**"), (f"Version {old}", f"Version {new}"), (f"v{old}", f"v{new}")):
                t = t.replace(a_, b_)
            p.write_text(t, encoding="utf-8")
    log = ROOT / "CHANGELOG.md"
    text = log.read_text(encoding="utf-8")
    if f"## {new}" not in text:
        notes = "\n".join(f"- {n}" for n in a.note) or "- (describe the changes)"
        entry = f"## {new} ({datetime.date.today().isoformat()})\n\n{notes}\n\n"
        text = text.replace("# Changelog\n\n", "# Changelog\n\n" + entry, 1)
        log.write_text(text, encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "dev" / "build_web.py")], check=True)
    print(f"{old} -> {new}. Next: fill in CHANGELOG.md, run tests and dev/validate.py, then dev/package.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
