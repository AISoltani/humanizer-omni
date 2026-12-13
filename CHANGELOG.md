# Changelog

## 1.1.1 (2026-12-13)

- Fact check: contractions such as I'd, I'm, We'll and It's no longer show up as possible new names; a possessive such as Sarah's counts as the name Sarah, and real new names are still flagged
- Rewrite notes are shorter and in plain sentences: tells are named in words, and § numbers appear only in audits or when the full process is asked for
- Two new tests (48 in total)

## 1.1.0 (2026-12-13)

- Automatic context detection: the genre (academic, professional, technical, social, legal, medical, creative, email, resume, interface text, informal) is chosen from the text; aliases such as --professional and --paper
- One-command installer for Claude Code, Codex, Gemini CLI, Cursor, OpenCode, Copilot and Windsurf, with MCP registration
- Upload-ready ZIP for Claude, ChatGPT and Gemini skill pages; skill description shortened to Claude.ai's 200-character limit
- 3D Human Signal visualizer that reacts to text as you type
- Logo, redesigned README, version bump script, hz context command
- GitHub ready: releases publish themselves with the ZIP attached (`.github/workflows/release.yml`), a Download section and a thank-you section in the README, a `.gitignore`, a social preview card (`dev/make_social.py`)

## 1.0.0 (2026-12-13)

First release. Merges 19 humanizer projects into one package:

- Skill with 40 numbered patterns, 13 modes and 13 languages.
- Offline detector (`score`, `audit`), fact-lock (`facts`, `compare`), safe cleaner (`clean`).
- Rewrite pipeline for Markdown, LaTeX, plain text and Word, with 20+ providers.
- MCP server, local web app and JSON API, copy-paste integrations, CI and pre-commit gates.
