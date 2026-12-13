# Using Humanizer Omni everywhere

One set of rules (`references/`), many ways in. Pick the place you write.

| Where | What to use | Needs |
|---|---|---|
| Claude Code, Codex, Cursor, Gemini CLI, Copilot, OpenCode, Windsurf, pi | the skill (`SKILL.md` + `references/` + `scripts/`) | nothing |
| Claude.ai and Claude Desktop | upload the release ZIP on the Skills page | nothing |
| ChatGPT | upload the release ZIP on the Skills page, or a custom GPT | nothing |
| Gemini app and Gemini in Chrome | upload the release ZIP on the Skills page | nothing |
| Any MCP client | `hz mcp` ([setup](mcp/README.md)) | Python 3.8+ |
| Terminal, scripts, CI | `hz` CLI | Python 3.8+, a model key for `rewrite` |
| Browser | `scripts/humanizer_omni/web/index.html`, or `hz serve` | a browser |

## Agent skill (Claude Code, Codex, Cursor, Gemini CLI and 70+ others)

```bash
npx skills add AISoltani/humanizer-omni -g          # pick your agents from the menu
```

Or copy the folder into the agent's skills directory, for example `~/.claude/skills/humanizer-omni`, `~/.codex/skills/humanizer-omni`, `.cursor/skills/humanizer-omni`, `~/.gemini/skills/humanizer-omni` or `~/.config/opencode/skills/humanizer-omni`.

Claude Code plugin (adds the MCP server too):

```text
/plugin marketplace add AISoltani/humanizer-omni
/plugin install humanizer-omni@humanizer-omni
```

Then ask: "humanize this", "/humanizer-omni --academic", "audit this post", "make my cover letter sound like me, --resume --calibrate".

## Claude.ai and Claude Desktop

Upload the release ZIP under Customize, then Skills, then Add. Claude runs the local detector in its own sandbox.

Without skills: create a Project and paste `integrations/universal/system-prompt.md` into the project instructions.

## ChatGPT

**Skills (recommended):** Skills, then Create, then Upload from your computer, and choose the release ZIP.

**Custom GPT:** Explore GPTs, then Create, then Configure.

1. Instructions: paste `integrations/chatgpt/custom-gpt-instructions.md` (about 5,300 characters; the limit is 8,000).
2. Knowledge: upload `references/patterns.md`, `references/structural-pass.md`, `references/voice.md`, and the mode and language files you need.
3. Optional: turn on Code Interpreter and upload a ZIP of `scripts/`. The GPT can then run `python3 scripts/hz.py score file.txt` to score drafts.

**Project:** paste the same instructions into the project instructions and add the same files.

**Plain chat:** run `hz prompt --mode academic --lang fa` (any mode and language) and paste the output as your first message.

## Gemini

**Skills (recommended):** in the Gemini app or at `chrome://skills`, choose Create, then Upload, and pick the release ZIP. Skills are replacing Gems.

**Gem (older accounts):** open Gems, then New Gem. Paste `integrations/gemini/gem-instructions.md` and add the reference files as knowledge.

**Gemini CLI:** install as a skill (above), or paste `integrations/codex/AGENTS-snippet.md` into `GEMINI.md`.

## Editors without skills

| Editor | File |
|---|---|
| Cursor rules | copy `integrations/cursor/humanizer.mdc` to `.cursor/rules/` |
| GitHub Copilot | copy `integrations/copilot/humanizer.instructions.md` to `.github/instructions/` |
| Windsurf | copy `integrations/windsurf/humanizer.md` to `.windsurf/rules/` |
| Codex, Jules, Amp, Aider (AGENTS.md readers) | paste `integrations/codex/AGENTS-snippet.md` into your `AGENTS.md` |

## Model APIs from the command line

```bash
pip install "git+https://github.com/AISoltani/humanizer-omni"     # or run python3 scripts/hz.py
export ANTHROPIC_API_KEY=...        # or OPENAI_API_KEY, GEMINI_API_KEY, OPENROUTER_API_KEY, ...
hz rewrite draft.md                 # picks the first provider with a key
hz rewrite draft.md --provider openai --model gpt-6.2-sol
hz rewrite draft.md --provider gemini
hz rewrite draft.md --provider ollama --model qwen3:14b              # fully local
hz rewrite draft.md --provider custom --base-url https://my-gateway/v1 --model my-model
hz rewrite draft.md --provider claude-cli                            # uses your Claude Code login
hz providers                                                         # the full list
```

## CI and pre-commit

- GitHub Actions: copy `integrations/ci/humanizer-gate.yml`.
- pre-commit: this repo ships `.pre-commit-hooks.yaml` with the `humanizer-score` hook.
