# Install Humanizer Omni

One ZIP works everywhere. Pick the place you write.

Get [`humanizer-omni-v1.1.0.zip`](https://github.com/AISoltani/humanizer-omni/releases/latest/download/humanizer-omni-v1.1.0.zip) from the project's [Releases page](https://github.com/AISoltani/humanizer-omni/releases). The Download ZIP button under GitHub's green Code menu makes a folder called `humanizer-omni-main`, and Claude rejects a skill whose folder name differs from its name.

## Upload the ZIP (no terminal)

| App | Where | Steps |
|---|---|---|
| Claude (claude.ai and Claude Desktop) | Customize, then Skills | Add, upload `humanizer-omni-v1.1.0.zip`, turn it on. Code execution must be on in Settings, Capabilities |
| ChatGPT | Skills | Create, then Upload from your computer, choose the ZIP |
| Gemini (web, Mac and mobile apps) | Skills | Create, then Upload, choose the ZIP |
| Gemini in Chrome | `chrome://skills` | Create, then Upload file, choose the ZIP |
| Gemini Enterprise | Skills | Add, upload the ZIP |

Then ask in any chat: "humanize this", "audit my draft", "make this abstract sound less like AI".

The ZIP holds one `humanizer-omni` folder with one `SKILL.md`, which is the layout all of these apps expect. If your workspace has skills or uploads turned off, an admin can turn them on.

## One command (coding agents)

Unzip, then run:

```bash
bash install.sh                                           # macOS and Linux
powershell -ExecutionPolicy Bypass -File install.ps1      # Windows
python3 install.py                                        # anywhere with Python 3.8+
```

It finds Claude Code, OpenAI Codex, Gemini CLI, Cursor, GitHub Copilot and OpenCode on your computer and installs or upgrades the skill in each. Options:

| Option | What it adds |
|---|---|
| `--mcp` | registers the MCP server in Claude Desktop, Claude Code, Cursor and Gemini CLI (a backup of each config is kept) |
| `--cli` | an `hz` command for the terminal |
| `--all` | installs for every supported agent, even ones not found yet |
| `--list` | shows the plan and changes nothing |
| `--uninstall` | removes everything the installer added |

Running it again with a newer ZIP upgrades every copy.

## Other ways

- Claude Code plugin: `/plugin marketplace add AISoltani/humanizer-omni`, then `/plugin install humanizer-omni@humanizer-omni`.
- Any agent that reads skills: `npx skills add AISoltani/humanizer-omni -g`.
- Python package: `pip install ./humanizer-omni` gives the `hz` command.
- Editors with rule files (Cursor rules, Copilot instructions, Windsurf, AGENTS.md): copy the file from `integrations/`.
- Custom GPT or a plain chat: paste `integrations/chatgpt/custom-gpt-instructions.md` as instructions.

---

## For AI assistants reading this ZIP

If a person gave you this ZIP or folder in a chat and asked you to install it or to use it:

1. If your app has a Skills page (Claude, ChatGPT, Gemini), tell the person to upload this ZIP there; that installs it permanently. Give them the steps from the table above for their app.
2. Meanwhile, use it in this conversation: read `humanizer-omni/SKILL.md` and follow it, together with `references/patterns.md` and the mode and language files it names.
3. If you can run code, use the tools: `python3 humanizer-omni/scripts/hz.py context FILE` (detect the genre), `score`, `audit`, `clean`, `facts ORIGINAL REWRITE`. They need only Python 3.8 and never use the network.
4. If you run on the person's computer with a shell (Claude Code, Codex, Gemini CLI, Cursor), offer to run `python3 install.py` from the unzipped folder, which installs it for every agent on the machine. Ask before running it.
