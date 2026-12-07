# shortform-skills

Claude skills for people who make short-form video (Reels, TikTok, Shorts).

Each skill is a plain markdown file that tells Claude how to do one creator job well, and does it the same way every time:

| Skill | What it does |
|---|---|
| [`hook-analyzer`](skills/hook-analyzer/SKILL.md) | Breaks down the first 3 seconds of a video: spoken hook, on-screen text, visual, and which hook pattern it uses. Scores it and suggests rewrites. |
| [`title-card-reader`](skills/title-card-reader/SKILL.md) | Pulls frames from a local video with ffmpeg and reads the on-screen title card and captions, the part most transcript tools miss. |
| [`script-structurer`](skills/script-structurer/SKILL.md) | Turns a rough idea or brain dump into a timed short-form script: hook, setup, payoff, CTA, with on-screen text for each beat. |
| [`reel-breakdown`](skills/reel-breakdown/SKILL.md) | Full teardown of a video you made or one you admire: structure, pacing, retention risks, and what to copy or avoid. |

No API keys, no accounts, no external services. The only optional dependency is `ffmpeg` for reading frames from video files.

## Install

### As a Claude Code plugin

```bash
/plugin marketplace add pkdpkd123123-cpu/shortform-skills
/plugin install shortform-skills@shortform-skills
```

### As loose skills (Claude Code, or Claude.ai / Desktop)

Copy any folder from `skills/` into `~/.claude/skills/` (Claude Code), or zip the folder and upload it under **Settings → Capabilities → Skills** in Claude apps.

```bash
git clone https://github.com/pkdpkd123123-cpu/shortform-skills
cp -r shortform-skills/skills/* ~/.claude/skills/
```

## Usage

Just ask in plain language. Claude picks the skill from its description.

```
Analyze the hook of ./clips/morning-routine.mp4
Read the title card from this reel: ./downloads/reel.mp4
Turn this into a 30 second script: <paste your idea>
Break down this video and tell me why it worked: <paste transcript or attach file>
```

See [`examples/`](examples/) for sample inputs and the output each skill produces.

## The title-card helper script

`title-card-reader` ships a small Python script that needs only the standard library and `ffmpeg`:

```bash
python3 skills/title-card-reader/scripts/extract_frames.py path/to/video.mp4 --out frames/
```

It saves frames at fixed early timestamps (where title cards live) plus frames at scene changes, and prints a JSON list of the saved files so Claude can look at them.

## Design principles

- **One job per skill.** Small, readable, easy to fork.
- **Structured output.** Every skill ends in a fixed format so results can be compared across videos or pasted into a sheet.
- **No hype.** Skills are told to say "I can't tell" instead of guessing at things like view counts or audience.

## Contributing

New skills, better hook patterns and fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
