#!/usr/bin/env python3
"""Build the web pages: embed the shared detector core, lexicon, references, logo and version.

Run after editing references/, the lexicon, dev/web/*.js or a template:  python3 dev/build_web.py
"""
import base64
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "references"
WEB_SRC = ROOT / "dev" / "web"
OUT = ROOT / "scripts" / "humanizer_omni" / "web"
LEX = ROOT / "scripts" / "humanizer_omni" / "data" / "lexicon.json"
PAGES = {"index.html": "index.template.html", "signal.html": "signal.template.html"}


def safe(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def version() -> str:
    init = (ROOT / "scripts" / "humanizer_omni" / "__init__.py").read_text(encoding="utf-8")
    return re.search(r'__version__ = "([^"]+)"', init).group(1)


def data_uri(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def render_all() -> dict:
    refs = {str(p.relative_to(REFS)).replace("\\", "/"): p.read_text(encoding="utf-8") for p in sorted(REFS.rglob("*.md"))}
    lex = json.loads(LEX.read_text(encoding="utf-8"))
    core = (WEB_SRC / "core.js").read_text(encoding="utf-8")
    subs = {"__LEXICON__": safe(lex), "__REFS__": safe(refs), "__VERSION__": version(),
            "__LOGO__": data_uri(ROOT / "assets" / "logo-128.png"), "__FAVICON__": data_uri(ROOT / "assets" / "logo-64.png")}
    out = {}
    for name, tpl in PAGES.items():
        html = (WEB_SRC / tpl).read_text(encoding="utf-8").replace("/*__CORE__*/", core)
        for k, v in subs.items():
            html = html.replace(k, v)
        out[str((OUT / name).relative_to(ROOT))] = html
    return out


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for rel, html in render_all().items():
        (ROOT / rel).write_text(html, encoding="utf-8")
        print(f"wrote {rel} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
