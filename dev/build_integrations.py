#!/usr/bin/env python3
"""Generate the copy-paste instruction files in integrations/ from references/.

Run after editing references/:  python3 dev/build_integrations.py
dev/validate.py fails if these files are out of date.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from humanizer_omni.prompts import build_system  # noqa: E402

COMPACT = (ROOT / "references" / "compact.md").read_text(encoding="utf-8")

FILES = {
    "integrations/chatgpt/custom-gpt-instructions.md": COMPACT,
    "integrations/gemini/gem-instructions.md": COMPACT,
    "integrations/universal/system-prompt.md": build_system("general", "en"),
    "integrations/cursor/humanizer.mdc": "---\ndescription: Edit prose so it reads like a person wrote it, keeping every fact. Use when asked to humanize, de-slop or check AI-sounding text.\nalwaysApply: false\n---\n\n" + COMPACT,
    "integrations/copilot/humanizer.instructions.md": "---\napplyTo: \"**/*.md,**/*.txt,**/*.mdx\"\ndescription: Humanizer Omni editing rules for prose\n---\n\n" + COMPACT,
    "integrations/windsurf/humanizer.md": "---\ntrigger: model_decision\ndescription: Edit prose so it reads like a person wrote it, keeping every fact.\n---\n\n" + COMPACT,
    "integrations/codex/AGENTS-snippet.md": "## Writing style: Humanizer Omni\n\nWhen you write or edit prose (docs, READMEs, PR descriptions, commit messages), follow these rules. If the `humanizer-omni` skill is installed, use it instead; it adds a local detector (`python3 <skill>/scripts/hz.py score FILE`).\n\n" + COMPACT.split("\n", 2)[2],
}


def render() -> dict:
    return {k: v if v.endswith("\n") else v + "\n" for k, v in FILES.items()}


def main() -> None:
    for rel, content in render().items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        print(f"wrote {rel} ({len(content):,} chars)")


if __name__ == "__main__":
    main()
