# Evaluations

These cases test editing boundaries, not authorship detection. A good edit removes tells and keeps every fact, hedge, condition and quote.

- `cases.en.json`: English and Persian edge cases written for this project: invented metrics, hedges, plans versus done work, real lists of three, informal text that should stay unchanged, negation scope, quotes, prompt injection, Persian register and code.
- `cases.zh.json`: 18 Chinese edit-boundary cases (MIT; notice in CREDITS.md), unchanged.

Run them with any provider:

```bash
python3 dev/run_evals.py --provider anthropic            # or openai, gemini, ollama, ...
python3 dev/run_evals.py --provider openai --cases evals/cases.zh.json
```

The runner rewrites each case, runs the fact check, checks `must_keep` strings, and writes everything to `evals/out/<provider>/` for a human to read. Automatic checks catch lost numbers and broken quotes; they can't judge voice or whether a sentence now says something subtly different, so read the outputs.

A blind check works best: show a reader the original and the rewrite in random order and ask which reads more like a person wrote it, and whether anything changed meaning.
