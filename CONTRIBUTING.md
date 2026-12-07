# Contributing

Thanks for helping. This repo stays small and readable on purpose.

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter. The description decides when Claude uses the skill, so say what it does **and** when to use it.
2. One job per skill. If it needs "and also", it's probably two skills.
3. End with a fixed output format in a code block.
4. Tell Claude what to do when input is missing. Never let it invent numbers, quotes or on-screen text.
5. Add an example to `examples/` showing the input and the expected output.
6. Scripts go in `skills/<skill-name>/scripts/`, use only the Python standard library (plus ffmpeg if needed), and get a test in `tests/`.

## Improving a skill

Open a PR with a before/after: the same input, the old output, the new output, and why the new one is better.

## Running tests

```bash
python3 -m unittest discover -s tests -v
```

The frame-extraction tests are skipped if ffmpeg isn't installed.
