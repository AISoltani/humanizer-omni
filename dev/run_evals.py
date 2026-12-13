#!/usr/bin/env python3
"""Run the eval cases through `rewrite` with a provider and check the boundaries."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from humanizer_omni import facts, pipeline  # noqa: E402
from humanizer_omni.providers import CallOptions  # noqa: E402
from humanizer_omni.text import detect_lang  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", required=True)
    ap.add_argument("--model")
    ap.add_argument("--cases", default=str(ROOT / "evals" / "cases.en.json"))
    a = ap.parse_args()
    cases = json.loads(Path(a.cases).read_text(encoding="utf-8"))
    out_dir = ROOT / "evals" / "out" / a.provider
    out_dir.mkdir(parents=True, exist_ok=True)
    failures = 0
    for c in cases:
        text = c["input"]
        lang = c.get("lang") or detect_lang(text)
        opts = pipeline.Options(mode=c.get("mode", "general"), lang=lang, force=c.get("expect") != "unchanged",
                                call=CallOptions(provider=a.provider, model=a.model))
        res = pipeline.rewrite_text(text, opts)
        out = res["text"]
        fc = facts.compare(text, out, lang)
        missing = [k for k in c.get("must_keep", []) if k not in out]
        unchanged_ok = c.get("expect") != "unchanged" or out.strip() == text.strip()
        ok = fc["ok"] and not missing and unchanged_ok
        failures += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {c['id']:<20} " + ("" if ok else f"missing={missing} facts_ok={fc['ok']} unchanged_ok={unchanged_ok}"))
        (out_dir / f"{c['id']}.json").write_text(json.dumps({"case": c, "output": out, "facts": fc,
                                                             "report": res["report"]}, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(f"\n{len(cases) - failures}/{len(cases)} passed the automatic checks. Read the outputs in {out_dir}.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
