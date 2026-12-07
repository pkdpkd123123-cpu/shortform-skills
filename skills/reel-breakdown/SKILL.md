---
name: reel-breakdown
description: Do a full teardown of a short-form video (Reel, TikTok, Short): hook, structure, pacing, retention risks, on-screen text, CTA, and lessons to reuse. Use when the user asks why a video worked or flopped, wants to study a creator's video, or wants feedback on their own video before or after posting.
---

# Reel Breakdown

A structured teardown of one short-form video. The goal is lessons the user can apply to their next video, not a grade.

## Inputs

Best to worst:
1. A local video file: run `title-card-reader` for on-screen text and frames, and use a transcript if the user has one.
2. A transcript plus on-screen text plus a description of the visuals.
3. A transcript only. Say clearly that the visual and on-screen text analysis is missing.

Performance numbers (views, likes, saves, shares, retention) are optional. Use them only if the user provides them. Never estimate or invent them, and don't attribute performance to a single cause. Say "likely contributed", not "caused".

## Steps

1. **Hook.** Run the `hook-analyzer` method on the first ~3 seconds (layers, pattern, scores). Summarize it in 3 lines here; don't paste the whole analysis.
2. **Beat map.** Split the video into beats with timestamps. Give each a role: hook, setup, value, proof, turn, payoff, CTA, filler.
3. **Pacing.** Note the cut or visual change frequency if you can see it, the words per second if you have a transcript, and any stretch over ~4 seconds with no new information or visual change. Those stretches are the **retention risks**.
4. **Open loops.** List each question the video raises and where (or whether) it answers it. A loop left open on purpose for a comment CTA is fine; one left open by accident is a flaw.
5. **On-screen text.** Is it readable (size, contrast, time on screen)? Does it add information, or only repeat speech?
6. **CTA.** What does it ask for, and does that fit the content?
7. **Lessons.** 3 things to reuse and 2 things to avoid, each specific enough to act on in the next video.

## Output format

```
REEL BREAKDOWN: <title or file>
Inputs used: <video | transcript | on-screen text | metrics>   Missing: <...>

Hook: <pattern>, <total>/25. <one-line verdict>

Beat map
| Time | Beat | What happens |
|---|---|---|

Retention risks
- <time>: <why>

Open loops
- "<question>" opened <t>, closed <t | never>

On-screen text: <assessment>
CTA: <assessment>

Reuse
1. ...
2. ...
3. ...
Avoid
1. ...
2. ...

Metrics read (only if provided): <what the numbers suggest, hedged>
```
