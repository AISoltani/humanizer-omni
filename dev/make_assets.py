#!/usr/bin/env python3
"""Draw the README artwork: animated banner, feature icons, before/after card.

    python3 dev/make_assets.py

The before/after card is scored by the real detector, so it stays true when the
examples change. Screenshots and the demo GIF come from dev/record_demo.py.
"""
import base64
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from humanizer_omni import __version__, detect  # noqa: E402

A = ROOT / "assets"
CYAN, VIOLET = "#04beff", "#8750ff"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
SERIF = "Georgia,'Iowan Old Style','Times New Roman',serif"


def logo_uri(size: int = 256) -> str:
    return "data:image/png;base64," + base64.b64encode((A / f"logo-{size}.png").read_bytes()).decode()


def banner() -> str:
    dots = "".join(
        f'<circle class="p p{i % 4}" cx="{x}" cy="{y}" r="{r}" fill="{CYAN if i % 2 else VIOLET}"/>'
        for i, (x, y, r) in enumerate([(420, 60, 2), (520, 360, 1.6), (690, 40, 1.8), (860, 380, 2.2), (980, 70, 1.5),
                                        (1110, 330, 2), (1210, 120, 1.7), (760, 210, 1.2), (600, 300, 1.4), (1160, 250, 1.3)]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 440" width="1280" height="440" role="img" aria-label="Humanizer Omni: write like a person, keep every fact">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#070a1c"/><stop offset="1" stop-color="#170c33"/></linearGradient>
<radialGradient id="g1" cx="0.18" cy="0.45" r="0.45"><stop offset="0" stop-color="{CYAN}" stop-opacity=".30"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx="0.85" cy="0.2" r="0.5"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".35"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<linearGradient id="brand" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
<linearGradient id="meter" x1="0" x2="1"><stop offset="0" stop-color="#ff4d6d"/><stop offset=".5" stop-color="#ffb020"/><stop offset="1" stop-color="#3ddc97"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="card"><rect width="1280" height="440" rx="28"/></clipPath>
</defs>
<style>
.logo{{animation:float 6s ease-in-out infinite;transform-origin:200px 220px}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-10px)}}}}
.p{{animation:drift 9s ease-in-out infinite}} .p1{{animation-delay:-2s}} .p2{{animation-delay:-4s}} .p3{{animation-delay:-6s}}
@keyframes drift{{0%,100%{{transform:translate(0,0);opacity:.35}}50%{{transform:translate(14px,-18px);opacity:1}}}}
.ai{{animation:ai 8s ease-in-out infinite}} .hu{{animation:hu 8s ease-in-out infinite}}
@keyframes ai{{0%,30%{{opacity:1}}42%,92%{{opacity:0}}100%{{opacity:1}}}}
@keyframes hu{{0%,36%{{opacity:0}}48%,86%{{opacity:1}}98%,100%{{opacity:0}}}}
.strike{{stroke-dasharray:560;stroke-dashoffset:560;animation:strike 8s ease-in-out infinite}}
@keyframes strike{{0%,12%{{stroke-dashoffset:560}}28%,100%{{stroke-dashoffset:0}}}}
.needle{{animation:needle 8s ease-in-out infinite}}
@keyframes needle{{0%,30%{{transform:translateX(0)}}48%,86%{{transform:translateX(330px)}}100%{{transform:translateX(0)}}}}
.scan{{animation:scan 4s linear infinite}}
@keyframes scan{{0%{{transform:translateY(-40px);opacity:0}}20%{{opacity:.5}}100%{{transform:translateY(440px);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.hu{{opacity:1}}.ai{{opacity:0}}}}
</style>
<g clip-path="url(#card)">
<rect width="1280" height="440" fill="url(#bg)"/><rect width="1280" height="440" fill="url(#g1)"/><rect width="1280" height="440" fill="url(#g2)"/>
<rect class="scan" x="0" y="0" width="1280" height="2" fill="{CYAN}" opacity=".4"/>
{dots}
<g class="logo" filter="url(#glow)"><image href="{logo_uri()}" x="80" y="100" width="240" height="240"/></g>
<text x="390" y="150" font-family="{FONT}" font-size="76" font-weight="800" fill="#ffffff" letter-spacing="-1.5">Humanizer <tspan fill="url(#brand)">Omni</tspan></text>
<text x="394" y="200" font-family="{FONT}" font-size="27" fill="#c9d2ff">Write like a person. Keep every fact.</text>
<rect x="390" y="232" width="820" height="92" rx="16" fill="#0b1030" stroke="#2a3370"/>
<g class="ai"><text x="414" y="288" font-family="{SERIF}" font-size="25" fill="#ff9fb0">It&#8217;s not just a tool &#8212; it&#8217;s a paradigm shift.</text>
<line class="strike" x1="412" y1="279" x2="972" y2="279" stroke="#ff4d6d" stroke-width="3"/></g>
<g class="hu"><text x="414" y="288" font-family="{SERIF}" font-size="25" fill="#9ff0c9">It drafts the email; you decide what it says.</text></g>
<text x="1188" y="262" text-anchor="end" font-family="{FONT}" font-size="13" fill="#8f9ad0">live rewrite</text>
<rect x="390" y="350" width="360" height="8" rx="4" fill="url(#meter)"/>
<rect class="needle" x="392" y="343" width="5" height="22" rx="2" fill="#ffffff"/>
<text x="390" y="388" font-family="{FONT}" font-size="14" fill="#8f9ad0">machine</text>
<text x="750" y="388" text-anchor="end" font-family="{FONT}" font-size="14" fill="#8f9ad0">human</text>
<text x="1210" y="370" text-anchor="end" font-family="{FONT}" font-size="16" fill="#c9d2ff">Claude · ChatGPT · Gemini · local models</text>
<text x="1210" y="396" text-anchor="end" font-family="{FONT}" font-size="14" fill="#8f9ad0">v{__version__} · 40 patterns · 13 genres · 13 languages · fact-lock</text>
</g>
</svg>
'''


ICONS = {
    "context": '<circle cx="24" cy="24" r="15"/><circle cx="24" cy="24" r="7"/><circle cx="24" cy="24" r="1.5" fill="url(#i)"/><path d="M24 3v6M24 39v6M3 24h6M39 24h6"/>',
    "patterns": '<rect x="6" y="6" width="14" height="14" rx="3"/><rect x="28" y="6" width="14" height="14" rx="3"/><rect x="6" y="28" width="14" height="14" rx="3"/><path d="M28 35h14M35 28v14"/>',
    "lock": '<rect x="9" y="21" width="30" height="21" rx="5"/><path d="M15 21v-6a9 9 0 0 1 18 0v6"/><path d="M24 29v6"/>',
    "languages": '<circle cx="24" cy="24" r="17"/><path d="M7 24h34M24 7c6 6 6 28 0 34M24 7c-6 6-6 28 0 34"/>',
    "models": '<rect x="13" y="13" width="22" height="22" rx="4"/><path d="M19 7v6M29 7v6M19 35v6M29 35v6M7 19h6M7 29h6M35 19h6M35 29h6"/><circle cx="24" cy="24" r="4"/>',
    "mcp": '<circle cx="10" cy="24" r="5"/><circle cx="38" cy="11" r="5"/><circle cx="38" cy="37" r="5"/><path d="M15 22l18-9M15 26l18 9"/>',
    "signal": '<path d="M30 42V34a11 11 0 1 0-15-10l-4 7h4v4a4 4 0 0 0 4 4h3"/><path d="M36 17a8 8 0 0 1 0 12M40 13a14 14 0 0 1 0 20"/>',
    "gauge": '<path d="M8 32a16 16 0 1 1 32 0"/><path d="M24 32l8-10"/><circle cx="24" cy="32" r="2.5" fill="url(#i)"/>',
    "install": '<path d="M24 6v22M15 20l9 9 9-9"/><path d="M8 32v6a4 4 0 0 0 4 4h24a4 4 0 0 0 4-4v-6"/>',
}


def icon(body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48">'
            f'<defs><linearGradient id="i" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient></defs>'
            f'<g fill="none" stroke="url(#i)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>\n')


def wrap_marked(text: str, spans, width: int):
    """Split text into lines of words; each word knows whether it sits inside a tell."""
    words, out, line, n = [], [], [], 0
    for m in re.finditer(r"\S+", text):
        tell = any(s <= m.start() < e for s, e in spans)
        words.append((m.group(0), tell))
    for w, t in words:
        if n + len(w) + (1 if line else 0) > width and line:
            out.append(line)
            line, n = [], 0
        line.append((w, t))
        n += len(w) + (1 if len(line) > 1 else 0)
    if line:
        out.append(line)
    return out


def before_after() -> str:
    before = (ROOT / "examples" / "before.md").read_text(encoding="utf-8").strip()
    after = (ROOT / "examples" / "after.md").read_text(encoding="utf-8").strip()
    rb, ra = detect.analyze(before, "auto"), detect.analyze(after, "auto")
    spans = [(h["start"], h["end"]) for h in rb["hits"] if h["strength"] != "weak"]
    ids = sorted({h["id"] for h in rb["hits"] if h["strength"] != "weak"})
    lb, la = wrap_marked(before, spans, 58), wrap_marked(after, [], 56)
    rows = max(len(lb), len(la))
    h = 170 + rows * 30 + 70

    def column(x: int, lines, tell_col: str, base_col: str) -> str:
        parts = []
        for i, line in enumerate(lines):
            y = 170 + i * 30
            spans_ = " ".join(
                f'<tspan fill="{tell_col if t else base_col}"{" text-decoration=\"underline\"" if t else ""}>{escape(w)}</tspan>' for w, t in line)
            parts.append(f'<text x="{x}" y="{y}" font-family="{SERIF}" font-size="19" xml:space="preserve">{spans_}</text>')
        return "".join(parts)

    def badge(x: int, score: int, verdict: str, col: str) -> str:
        return (f'<rect x="{x}" y="64" width="176" height="64" rx="14" fill="{col}" fill-opacity=".14" stroke="{col}"/>'
                f'<text x="{x + 20}" y="108" font-family="{FONT}" font-size="34" font-weight="800" fill="{col}">{score}</text>'
                f'<text x="{x + 84}" y="92" font-family="{FONT}" font-size="13" fill="#c9d2ff">AI-tell score</text>'
                f'<text x="{x + 84}" y="112" font-family="{FONT}" font-size="15" font-weight="700" fill="{col}">{verdict}</text>')

    tells = " ".join(f"§{i}" for i in ids)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 {h}" width="1280" height="{h}" role="img" aria-label="Before and after: score {rb['score']} to {ra['score']}, every fact kept">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0d22"/><stop offset="1" stop-color="#140c2c"/></linearGradient>
<linearGradient id="brand" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient></defs>
<style>.arrow{{animation:pulse 2.4s ease-in-out infinite}}@keyframes pulse{{0%,100%{{opacity:.5}}50%{{opacity:1}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="1280" height="{h}" rx="24" fill="url(#bg)"/>
<text x="40" y="44" font-family="{FONT}" font-size="15" font-weight="700" fill="#ff8aa0" letter-spacing="1">BEFORE</text>
<text x="680" y="44" font-family="{FONT}" font-size="15" font-weight="700" fill="#7ee8b5" letter-spacing="1">AFTER</text>
{badge(40, rb['score'], rb['verdict'], '#ff4d6d')}
<text x="236" y="92" font-family="{FONT}" font-size="14" fill="#c9d2ff">tells found</text>
<text x="236" y="114" font-family="{FONT}" font-size="15" fill="#ff9fb0">{escape(tells)}</text>
{badge(680, ra['score'], ra['verdict'], '#3ddc97')}
<text x="876" y="92" font-family="{FONT}" font-size="14" fill="#c9d2ff">fact check</text>
<text x="876" y="114" font-family="{FONT}" font-size="15" fill="#9ff0c9">every number kept, nothing invented</text>
{column(40, lb, '#ff8aa0', '#d8dcf5')}
{column(680, la, '#ffffff', '#e8fff3')}
<g class="arrow"><circle cx="640" cy="{170 + rows * 15}" r="22" fill="url(#brand)"/><path d="M632 {170 + rows * 15 - 9}l10 9-10 9" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
<text x="40" y="{h - 28}" font-family="{FONT}" font-size="13" fill="#8f9ad0">Scored by the built-in detector (hz compare examples/before.md examples/after.md). Underlined: AI tells.</text>
</svg>
'''


def main() -> None:
    (A / "icons").mkdir(parents=True, exist_ok=True)
    (A / "banner.svg").write_text(banner(), encoding="utf-8")
    for name, body in ICONS.items():
        (A / "icons" / f"{name}.svg").write_text(icon(body), encoding="utf-8")
    (A / "before-after.svg").write_text(before_after(), encoding="utf-8")
    print("wrote assets/banner.svg, assets/before-after.svg and", len(ICONS), "icons")


if __name__ == "__main__":
    main()
