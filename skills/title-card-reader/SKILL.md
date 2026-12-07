---
name: title-card-reader
description: Read the on-screen title card, captions and text overlays from a local short-form video file (Reel, TikTok, Short, MP4/MOV). Use when the user wants the on-screen text of a video, says a transcript is missing the title or hook text, or asks what a video's text overlay says. Requires ffmpeg.
---

# Title Card Reader

Transcripts only capture speech. On short-form video, the hook is often in the **on-screen text**, so a transcript-only analysis misses it. This skill gets that text.

## Step 1: extract frames

Run the bundled script on the video (the path is relative to this skill's folder):

```bash
python3 scripts/extract_frames.py "<video path>" --out "<temp folder>"
```

Options:
- `--times 0.2,0.8,1.5,3` sets the fixed timestamps in seconds. Defaults cover the first 3 seconds, where title cards almost always appear.
- `--scene 0.3` sets the scene-change sensitivity (0–1, lower = more frames).
- `--max-scene 12` caps how many scene-change frames are kept.

The script prints JSON: `{"video": ..., "duration": ..., "frames": [{"file": ..., "t": ..., "kind": "fixed"|"scene"}]}`.

If `ffmpeg` is not installed, tell the user to install it (`brew install ffmpeg`, `apt install ffmpeg`, or `winget install ffmpeg`) and stop. Don't guess the text.

## Step 2: look at the frames

Open each frame image and read it. For each piece of on-screen text, record:
- the exact text, keeping line breaks and emoji
- the timestamp of the first frame it appears in
- its role: **title card** (large, persistent, usually in the first frame), **caption** (subtitle of speech), **label** (names an object or step), or **CTA** (follow / comment / link)

Platform interface elements (like counts, usernames, the progress bar) are not part of the video. Ignore them, but mention it if they cover the title card.

If text is cut off or unreadable, write what you can read and mark the rest `[unreadable]`. Never fill gaps with a likely guess.

## Step 3: report

```
ON-SCREEN TEXT: <file name>
Duration: <s>

Title card (t=<s>): "<exact text>"
  Position: top | center | bottom    Persists until: ~<s> or 'whole video'

Other text
- t=<s> [caption|label|CTA]: "<text>"
- ...

Notes: <readability problems, text covered by interface, etc.>
```

Then, if the user wants a hook or full breakdown, hand the title card text to `hook-analyzer` or `reel-breakdown`.

## Cleanup

Frames are written to the `--out` folder. Delete it when done unless the user wants to keep them.
