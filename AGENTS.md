# Guide for agents changing this repository

`SKILL.md` and `references/` are the product. Everything else reads them.

## Rules

- `references/` is the single source of truth. After editing it, run `python3 dev/build_web.py` and `python3 dev/build_integrations.py`.
- Patterns are numbered §1 to §40 without gaps. If you add or renumber one, update `detect.NAMES`, the lexicon ids, the README table and every § reference, then run `python3 dev/validate.py`.
- A new tell earns a pattern only when no existing pattern covers it; prefer adding it to an existing pattern's "Watch for" list or to a language or mode file.
- Keep `SKILL.md` under 5,500 words and `references/compact.md` under 8,000 characters.
- Change the version only with `python3 dev/bump_version.py X.Y.Z` (or `major`, `minor`, `patch`): it updates every file that carries it.
- The skill description in `SKILL.md` is one quoted line of 200 characters or less (Claude.ai's upload limit). The release ZIP must hold exactly one `SKILL.md`.
- Release with `python3 dev/package.py`, which validates and writes `dist/humanizer-omni-vX.Y.Z.zip`. On GitHub, `.github/workflows/release.yml` does this by itself: a push to main whose `VERSION` has no release yet runs the tests, builds the ZIP and publishes release `vX.Y.Z` with notes from `CHANGELOG.md`.
- The engine uses only the Python standard library (python-docx is optional for Word files). The detector in `dev/web/index.template.html` mirrors `detect.py`; keep them in step and check with the browser parity test.
- Regexes in `lexicon.json` must compile in Python and JavaScript: flags go in the `flags` field, no inline flags, no named groups.
- Write in plain language and follow the skill's own rules: no em dashes, no stock words, no bold labels on every bullet.

## Checks before publishing

```bash
python3 -m pytest -q tests
python3 dev/validate.py
python3 dev/check_parity.py                                 # browser detector matches Python
python3 scripts/hz.py score README.md --mode technical
python3 dev/make_assets.py && python3 dev/record_demo.py
python3 dev/make_social.py                                  # assets/social-preview.png for GitHub link shares   # when the README art or web pages change
python3 dev/package.py
```
