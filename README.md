<div align="center">

<img src="assets/banner.svg" alt="Humanizer Omni: write like a person, keep every fact" width="100%">

<p>
<a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.1.1-8750ff?style=for-the-badge" alt="Version 1.1.1"></a>
<a href="#install-in-30-seconds"><img src="https://img.shields.io/badge/works%20with-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Gemini-04beff?style=for-the-badge" alt="Works with Claude, ChatGPT and Gemini"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-3ddc97?style=for-the-badge" alt="MIT license"></a>
<img src="https://img.shields.io/badge/tests-48%20passing-2ea44f?style=for-the-badge" alt="48 tests passing">
<a href="https://github.com/AISoltani/humanizer-omni/stargazers"><img src="https://img.shields.io/github/stars/AISoltani/humanizer-omni?style=for-the-badge&color=f5b700" alt="GitHub stars"></a>
</p>


<h3>Make AI drafts read like you wrote them. Every fact stays where it was.</h3>

<p>
<a href="#download"><b>Download</b></a> ·
<a href="#install-in-30-seconds"><b>Install</b></a> ·
<a href="#see-it-work"><b>See it work</b></a> ·
<a href="#it-reads-the-context-first"><b>Context</b></a> ·
<a href="#works-with-every-model"><b>Models</b></a> ·
<a href="#how-it-works"><b>How it works</b></a> ·
<a href="INSTALL.md"><b>Install guide</b></a> ·
<a href="README.fa.md"><b>فارسی</b></a>
</p>

</div>

<br>

Humanizer Omni finds the habits that give machine writing away and rewrites them out without touching a name, a number or a claim. Think of "it's not just X, it's Y" contrasts, one-line morals, a dash in every sentence and the usual stock words. It reads the context first: a paper keeps its hedges and citations, a contract keeps its defined terms, a caption keeps its slang.

We studied 19 of the most popular open-source humanizers and kept only the ideas that held up in testing. Then we added our own: automatic context detection, a fact-lock that also catches invented numbers, and a 3D view of how human your text reads.

## Download

One ZIP file installs Humanizer Omni everywhere you write:

- In Claude, ChatGPT and Gemini, you upload it once on the Skills page and then ask in plain words, such as "humanize this".
- In Claude Code, Codex, Gemini CLI, Cursor and Copilot, you unzip it and run one command that installs it in all of them.
- Scoring runs offline on your own computer. Rewriting uses whichever model you already work with.
- Every name, number, link and citation is checked after each rewrite, so nothing in your text changes meaning.

<p align="center">
<a href="https://github.com/AISoltani/humanizer-omni/releases/latest/download/humanizer-omni-v1.1.1.zip"><img src="https://img.shields.io/badge/Download-humanizer--omni--v1.1.1.zip-04beff?style=for-the-badge&logo=github&logoColor=white" alt="Download humanizer-omni-v1.1.1.zip" height="44"></a>
</p>

<p align="center"><sub>Free and MIT licensed. Every version is on the <a href="https://github.com/AISoltani/humanizer-omni/releases">Releases page</a>. Next step: <a href="#install-in-30-seconds">install in 30 seconds</a>.</sub></p>

<br>

<p align="center"><img src="assets/before-after.svg" alt="Before: score 95, Saturated, five kinds of tells. After: score 0, Clean, every number kept." width="100%"></p>

<br>

## What's inside

<table>
<tr>
<td width="33%" valign="top"><img src="assets/icons/context.svg" width="40" alt=""><br><b>Reads the context</b><br>Detects twelve genres and thirteen languages from the text itself, then applies that genre's rules. Academic, professional, legal and social text each keep what they need.</td>
<td width="33%" valign="top"><img src="assets/icons/patterns.svg" width="40" alt=""><br><b>40 named tells</b><br>Every pattern has a number, a fix and a "leave it alone when" rule, so real lists of three and deliberate emphasis survive.</td>
<td width="33%" valign="top"><img src="assets/icons/lock.svg" width="40" alt=""><br><b>Fact-lock</b><br>Numbers, dates, links, citations, quotes and code are checked after every rewrite. A lost or invented fact sends the text back, or keeps your original.</td>
</tr>
<tr>
<td valign="top"><img src="assets/icons/languages.svg" width="40" alt=""><br><b>13 languages</b><br>English, Persian, Chinese, Arabic, Spanish, French, German, Portuguese, Russian, Turkish, Japanese, Korean and Italian, each with its own tells and its own typography rules.</td>
<td valign="top"><img src="assets/icons/models.svg" width="40" alt=""><br><b>Any model</b><br>Claude, GPT, Gemini, OpenRouter, Azure, Groq, DeepSeek, Mistral, local Ollama and LM Studio, or the Claude Code and Codex logins you already have.</td>
<td valign="top"><img src="assets/icons/mcp.svg" width="40" alt=""><br><b>MCP server</b><br>Claude Desktop, Cursor, VS Code and Gemini CLI get score, audit, clean and fact-check tools. Your own model does the writing; no extra key.</td>
</tr>
<tr>
<td valign="top"><img src="assets/icons/signal.svg" width="40" alt=""><br><b>Human Signal 3D</b><br>A particle bust that turns into voxels when your text reads machine-made and breathes when it reads human, live as you type.</td>
<td valign="top"><img src="assets/icons/gauge.svg" width="40" alt=""><br><b>Offline detector</b><br>A 0 to 100 score from five signals you can inspect, every finding with its line, and a warning when a rewrite overshoots into choppy or slangy text.</td>
<td valign="top"><img src="assets/icons/install.svg" width="40" alt=""><br><b>One-step install</b><br>Upload the ZIP to Claude, ChatGPT or Gemini, or run one command to install it into every coding agent on your machine.</td>
</tr>
</table>

## See it work

<p align="center"><img src="assets/signal.gif" alt="Human Signal: an AI paragraph turns the bust into voxels with sparks for each tell; the rewrite makes it breathe" width="100%"></p>

<p align="center"><sub>Human Signal. The AI paragraph turns the bust into voxels and throws a spark for each tell; the rewrite makes it breathe again. Open <code>scripts/humanizer_omni/web/signal.html</code>, or run <code>hz serve</code> and visit <code>/signal.html</code>.</sub></p>

<details>
<summary><b>The editor</b>: live score, inline markup, clean, rewrite, prompt export</summary>
<br>
<p align="center"><img src="assets/editor.png" alt="The Humanizer Omni editor with tells underlined and the score panel" width="100%"></p>
Open <code>scripts/humanizer_omni/web/index.html</code> in any browser. It scores as you type and nothing leaves the page unless you press Rewrite.
</details>

## Install in 30 seconds

**[Download humanizer-omni-v1.1.1.zip](https://github.com/AISoltani/humanizer-omni/releases/latest/download/humanizer-omni-v1.1.1.zip)**, or pick any version on the [Releases page](https://github.com/AISoltani/humanizer-omni/releases). Use that file rather than the Download ZIP button under the green Code menu: Claude only accepts a ZIP whose folder is named `humanizer-omni`.

| You use | Do this |
|---|---|
| **Claude** (claude.ai, Desktop) | Turn on Code execution in Settings, Capabilities. Then Customize, Skills, Add: upload the ZIP |
| **ChatGPT** | Skills, then Create, then Upload from your computer: choose the ZIP |
| **Gemini** (web, Mac, mobile, Chrome) | Skills, then Create, then Upload: choose the ZIP |
| **Claude Code, Codex, Gemini CLI, Cursor, Copilot, OpenCode** | Unzip, open a terminal in the folder and run `bash install.sh` (Windows: `powershell -ExecutionPolicy Bypass -File install.ps1`). Add `--mcp --cli` for the MCP server and the `hz` command |
| **Terminal and CI** | `pip install ./humanizer-omni`, then `hz score draft.md` |

Then ask in plain words: *humanize this*, *audit my README*, *make this abstract sound less like AI*, *rewrite this caption in my voice* (paste a sample of your writing).

Running the installer again with a newer ZIP upgrades every copy. [INSTALL.md](INSTALL.md) covers plugins, rule files for editors, and custom GPTs.

## It reads the context first

Most humanizers apply one style to everything. Humanizer Omni detects the genre and keeps what that genre needs. Run `hz context file.txt` to see what it picked and why, or override it with `--mode professional`, `--mode academic` or a plain request.

| Genre | Recognized by | What it protects |
|---|---|---|
| Academic | citations, *et al.*, "we propose", p-values | evidence-tied hedges ("suggests"), "we", every number and citation |
| Grant proposal | Specific Aims, Intellectual Merit | the bold long-term goal, run-in labels reviewers skim |
| Professional | quarters, revenue, stakeholders | figures, owners and deadlines; the decision moves to the top |
| Email | a greeting and a sign-off | one thanks, the polite formulas your culture expects |
| Technical | code, commands, file names | code, flags and step order, byte for byte |
| Social media | hashtags, handles, emoji | your slang, your hook, emoji at the end of a line |
| Legal | *shall*, defined terms, section numbers | shall, may and must; every condition and cross-reference |
| Medical | doses, patients, side effects | doses, warnings, "is associated with" stays that way |
| Creative | dialogue, "she said" | your style, plot, names and order of events |
| Resume | Experience, Education, "Led..." bullets | employers, dates and numbers; asks for results instead of inventing them |
| Interface text | `{placeholders}`, button words | variables and length limits |
| Informal | *lol*, *tbh*, lowercase | usually nothing, because it already reads human |

## Works with every model

`hz rewrite` uses only the Python standard library.

| Provider | Flag | Key |
|---|---|---|
| Anthropic Claude | `--provider anthropic` | `ANTHROPIC_API_KEY` |
| OpenAI GPT | `--provider openai` | `OPENAI_API_KEY` |
| Google Gemini | `--provider gemini` | `GEMINI_API_KEY` |
| OpenRouter (hundreds of models) | `--provider openrouter` | `OPENROUTER_API_KEY` |
| Azure OpenAI, Groq, DeepSeek, Mistral, xAI, Together, Fireworks, Perplexity | `--provider <name>` | `<NAME>_API_KEY` |
| Ollama, LM Studio, llama.cpp, vLLM (private, local) | `--provider ollama` | none |
| Any OpenAI-compatible gateway | `--provider custom --base-url URL` | `HUMANIZER_API_KEY` |
| Claude Code, Codex CLI or Gemini CLI login | `--provider claude-cli` | your existing login |

Without `--provider`, it uses the first key it finds. Model names change often, so `--model` or `HUMANIZER_MODEL` overrides any default.

## How it works

```mermaid
flowchart LR
    A[Your text] --> B{Genre and language}
    B --> C[Score: 40 tells, rhythm, typography]
    C -->|already reads human| D[Left alone]
    C -->|tells found| E[Protect code, math, links, citations]
    E --> F[Rewrite with your model]
    F --> G{Fact-lock}
    G -->|a fact was lost or invented| F
    G -->|every fact kept| H[Score again and report]
```

Sections that already read human are skipped, because editing human writing makes it worse. Headings, tables, code and equations never reach the model, so they come back byte for byte. If a model breaks a fact twice, that section keeps your original.

<details>
<summary><b>The 40 tells</b></summary>
<br>

| Group | Patterns |
|---|---|
| Leftovers from the chat | §1 chatbot residue · §2 knowledge-limit disclaimers · §3 writing about the document |
| Staging instead of stating | §4 not X but Y · §5 one-line morals · §6 sayings that sound deep · §7 staged run-ups · §8 arguing with no one · §9 stock openers and closers |
| Inflation | §10 stock vocabulary · §11 inflated significance · §12 sales language · §13 borrowed authority · §14 -ing tails · §15 vague association · §16 avoiding is and has · §17 filler · §18 claims stronger than the evidence |
| Rhythm by rule | §19 forced triads · §20 dashes · §21 stacked connectives · §22 repeated openings · §23 metronome rhythm · §24 clause-stacked sentences · §25 synonym cycling · §26 false ranges · §27 stacked qualifiers · §28 hyphenated pairs · §29 hidden actors · §30 adjective pileups |
| Shape of the piece | §31 over-tidy argument · §32 missing anchors · §33 metaphor saturation · §34 unrelieved earnestness · §35 stock body language · §36 writing for the wrong reader |
| Formatting by rule | §37 bold labels · §38 decorative headings · §39 emoji bullets and bait · §40 invisible characters and typography |

Each one, with examples and its "leave it alone when" rule, is in [references/patterns.md](references/patterns.md).

</details>

<details>
<summary><b>Command cheat sheet</b></summary>
<br>

```bash
hz context draft.md                  # which genre and language, and why
hz score draft.md                    # 0-100, lower is cleaner, with a fix-first list
hz audit draft.md                    # every tell with its § number and line
hz clean draft.md -o clean.md        # invisible characters, dashes, quotes (safe, mechanical)
hz facts original.md rewrite.md      # fails if a fact was lost or invented
hz compare original.md rewrite.md    # before and after, plus the fact check
hz rewrite paper.tex --passes 2      # full pipeline with your model; also .md .txt .docx
hz prompt --text-file draft.md       # a system prompt for any chat app, tuned to the draft
hz serve                             # editor and 3D page on http://127.0.0.1:8765
hz mcp                               # MCP server over stdio
hz score docs/*.md --fail-above 40   # CI gate
```

Without installing: `python3 scripts/hz.py <command>`.

</details>

## Honest about limits

Humanizer Omni edits for human readers. It doesn't promise to get past AI detectors, it never adds typos or random words to fool them, and it doesn't change whether you owe anyone a disclosure about AI help. The score is a writing aid: people use every one of these patterns sometimes, and no score proves who wrote a text.

## Versions

The current release is **1.1.1** ([changelog](CHANGELOG.md)). Versions follow semantic versioning: patch releases fix things, minor releases add patterns, genres, languages or providers, and a major release would only come with renumbered patterns or a changed output format. `hz --version` prints the installed version.

<details>
<summary><b>Project layout</b></summary>
<br>

| Path | Contents |
|---|---|
| `SKILL.md` | The skill every agent reads first |
| `references/` | The 40 patterns, 13 genre files, 13 language files, voice guide, prompts. The single source of truth |
| `scripts/hz.py`, `scripts/humanizer_omni/` | The engine: detector, context, fact-lock, cleaner, rewrite pipeline, providers, MCP and web server, web pages |
| `install.py`, `install.sh`, `install.ps1` | One-command installer |
| `integrations/` | Copy-paste files for custom GPTs, Cursor, Copilot, Windsurf, AGENTS.md; MCP setup; CI gate |
| `tests/`, `evals/` | 48 automated tests and edit-boundary cases in English, Persian and Chinese |
| `dev/` | Build, validation, release and asset scripts |

</details>

## Contributing

Patterns, genres and languages live in plain Markdown under `references/`; the lexicon in `scripts/humanizer_omni/data/lexicon.json` is meant to be edited. Run `python3 -m pytest -q tests` and `python3 dev/validate.py` before a pull request. [AGENTS.md](AGENTS.md) has the rules for AI agents working on this repository.

## Thanks

Humanizer Omni would not exist without the open-source humanizer community. Thank you to the authors of
[blader/humanizer](https://github.com/blader/humanizer),
[op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh),
[Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill),
[AIScientists-Dev/academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer),
[gencharitaci/humanize-skills](https://github.com/gencharitaci/humanize-skills),
[Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill),
[brandonwise/humanizer](https://github.com/brandonwise/humanizer),
[Dodaios/ste80-humanizer](https://github.com/Dodaios/ste80-humanizer),
[tonyexpo/the-less-ai-like-writing-skill](https://github.com/tonyexpo/the-less-ai-like-writing-skill),
[harshaneel/humanize](https://github.com/harshaneel/humanize) and
[jpeggdev/humanize-writing](https://github.com/jpeggdev/humanize-writing),
to the editors of Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing),
and to everyone whose project we read along the way. Licenses and notices are in [CREDITS.md](CREDITS.md).

<br>

<div align="center">
<img src="assets/logo-128.png" width="56" alt="">
<p><sub>MIT licensed. Built on the shoulders of the open-source projects listed in <a href="CREDITS.md">CREDITS.md</a>.</sub></p>
</div>
