#!/usr/bin/env python3
"""Check the package before publishing: skill metadata, references, catalog numbering,
lexicon, versions, generated files and prompt sizes.  python3 dev/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "dev"))

errors = []


def err(msg):
    errors.append(msg)


def main() -> int:
    from humanizer_omni import __version__, detect, prompts

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if not m:
        err("SKILL.md has no YAML front matter")
        return report()
    fm = m.group(1)
    name = re.search(r"^name:\s*(\S+)", fm, re.M)
    if not name or not re.fullmatch(r"[a-z0-9-]{1,64}", name.group(1)) or re.search(r"claude|anthropic", name.group(1)):
        err("skill name must be kebab-case, at most 64 characters, without 'claude' or 'anthropic'")
    desc = re.search(r'^description:\s*"([^"\n]*)"\s*$', fm, re.M)
    desc_text = desc.group(1) if desc else ""
    if not desc_text or len(desc_text) > 200 or "<" in desc_text or ">" in desc_text:
        err(f"description must be a one-line quoted string of 1 to 200 characters (Claude.ai's limit), no angle brackets (now {len(desc_text)})")
    if (ROOT / "references" / "SKILL.md").exists() or len(list(ROOT.rglob("SKILL.md"))) != 1:
        err("the package must contain exactly one SKILL.md (ChatGPT, Gemini and Claude uploads require it)")
    words = len(skill.split())
    if words > 5500:
        err(f"SKILL.md is {words} words; keep it under 5,500")
    ver = re.search(r'version:\s*"([^"]+)"', fm)
    versions = {"SKILL.md": ver.group(1) if ver else None, "__init__": __version__}
    for rel in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json"):
        versions[rel] = json.loads((ROOT / rel).read_text())["version"]
    versions["pyproject"] = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(), re.M).group(1)
    versions["CHANGELOG"] = re.search(r"^## (\S+)", (ROOT / "CHANGELOG.md").read_text(), re.M).group(1)
    versions["VERSION"] = (ROOT / "VERSION").read_text().strip()
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if f"version-{__version__}-" not in readme or f"humanizer-omni-v{__version__}.zip" not in readme:
        err("README.md shows an old version: run dev/bump_version.py")
    if len(set(versions.values())) != 1:
        err(f"versions differ: {versions}")

    for ref in set(re.findall(r"`(references/[\w./-]+\.md)`", skill)):
        if not (ROOT / ref).exists():
            err(f"SKILL.md mentions missing file {ref}")
    for mode in detect.MODES:
        if not (ROOT / "references" / "modes" / f"{mode}.md").exists():
            err(f"missing mode file {mode}.md")
    for lang in prompts.LANGS:
        if not (ROOT / "references" / "languages" / f"{lang}.md").exists():
            err(f"missing language file {lang}.md")

    pat = (ROOT / "references" / "patterns.md").read_text(encoding="utf-8")
    nums = [int(n) for n in re.findall(r"^### §(\d+)\.", pat, re.M)]
    if nums != list(range(1, 41)):
        err(f"patterns.md headings must run §1 to §40 without gaps (found {nums[:5]}...{nums[-3:]})")
    titles = dict((int(n), t) for n, t in re.findall(r"^### §(\d+)\. (.+?) ·", pat, re.M))
    if set(titles) != set(detect.NAMES):
        err("detect.NAMES and patterns.md disagree on pattern numbers")

    lex = json.loads((ROOT / "scripts/humanizer_omni/data/lexicon.json").read_text(encoding="utf-8"))
    for p in lex["patterns"]:
        if not 1 <= p["id"] <= 40:
            err(f"lexicon pattern id out of range: {p['id']}")
        try:
            re.compile(detect._py_regex(p["regex"]), re.I)
        except re.error as e:
            err(f"bad regex for §{p['id']}: {e}")
    for code, items in lex["languages"].items():
        if code not in prompts.LANGS:
            err(f"lexicon language {code} has no language file")
        for it in items:
            if not 1 <= it["id"] <= 40:
                err(f"{code}: phrase id out of range: {it}")

    compact = (ROOT / "references" / "compact.md").read_text(encoding="utf-8")
    if len(compact) > 8000:
        err(f"compact.md is {len(compact)} characters; ChatGPT custom GPT instructions allow 8,000")

    import build_integrations
    for rel, content in build_integrations.render().items():
        p = ROOT / rel
        if not p.exists() or p.read_text(encoding="utf-8") != content:
            err(f"{rel} is out of date: run python3 dev/build_integrations.py")
    import build_web
    for rel, html in build_web.render_all().items():
        p = ROOT / rel
        if not p.exists() or p.read_text(encoding="utf-8") != html:
            err(f"{rel} is out of date: run python3 dev/build_web.py")
    return report()


def report() -> int:
    if errors:
        print("Validation failed:")
        for e in errors:
            print("  - " + e)
        return 1
    print("Validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
