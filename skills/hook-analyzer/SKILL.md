---
name: hook-analyzer
description: Analyze the hook (first ~3 seconds) of a short-form video, Reel, TikTok or YouTube Short. Use when the user asks to analyze, score, critique or rewrite a hook, or asks why a video's opening works or doesn't. Works from a transcript, a description of the opening, frames, or a local video file.
---

# Hook Analyzer

Analyze the opening of a short-form video and say plainly whether it earns the next 3 seconds.

## Inputs

Accept any of:
- the spoken words of the first few seconds (or a full transcript; use only the opening)
- the on-screen text / title card
- a description of the first frame and the first movement
- a local video file. If one is given and the `title-card-reader` skill is available, use it first to get frames and on-screen text.

If you only have part of the hook (say, words but no visual), analyze what you have and list what's missing. Never invent the missing parts.

## Step 1: separate the three layers

A hook has three layers that work together or against each other:

1. **Spoken hook**: the first sentence said out loud.
2. **Text hook**: the on-screen title card or caption in the first frame.
3. **Visual hook**: what the viewer sees: framing, motion, a prop, a surprising setting.

Write each one down exactly. Then note whether they **repeat**, **complement** or **contradict** each other. Text that repeats the spoken line word for word is a missed chance to add a second reason to stay.

## Step 2: name the pattern

Match the hook to the closest pattern. If none fits, say "other" and describe it.

| Pattern | Shape | Example |
|---|---|---|
| Contrarian | Challenges a common belief | "Posting every day is killing your account." |
| Curiosity gap | Opens a loop the video closes | "I found the one setting nobody turns on." |
| Result first | Shows the outcome, then how | "This took me from 200 to 20k followers." |
| Callout | Names exactly who it's for | "If you film on your phone, watch this." |
| Mistake | Points at an error the viewer makes | "You're lighting your face wrong." |
| Story open | Drops into a moment | "Three years ago I got fired on a Tuesday." |
| Demonstration | Starts doing the thing immediately | Hands already on the tool in frame one |
| Question | Asks something the viewer wants answered | "Why do some reels get 10x the views?" |

## Step 3: score it

Score each 1–5 and give one sentence of reason for each:

- **Clarity**: Could a stranger say what the video is about after 2 seconds?
- **Specificity**: Concrete nouns and numbers, or vague claims?
- **Tension**: Is there a reason to keep watching (a gap, a stake, a contradiction)?
- **Speed**: How many words or seconds before the point lands? Filler like "so", "hey guys", "in this video" costs points.
- **Layer fit**: Do spoken, text and visual pull the same way?

Do not predict views. Hook quality is one factor among many and you can't see the audience, timing or distribution.

## Step 4: rewrite

Give 3 rewrites that keep the creator's topic and voice, each using a different pattern. For each, give the spoken line and the on-screen text separately.

## Output format

```
HOOK ANALYSIS
Spoken:   "<exact words or 'not provided'>"
Text:     "<exact on-screen text or 'not provided'>"
Visual:   <one line or 'not provided'>
Layers:   repeat | complement | contradict: <why>
Pattern:  <pattern name>

Scores
- Clarity      x/5: <reason>
- Specificity  x/5: <reason>
- Tension      x/5: <reason>
- Speed        x/5: <reason>
- Layer fit    x/5: <reason>
Total: xx/25

Biggest fix: <one sentence>

Rewrites
1. [<pattern>] Say: "..."  |  Text: "..."
2. [<pattern>] Say: "..."  |  Text: "..."
3. [<pattern>] Say: "..."  |  Text: "..."

Missing inputs: <list, or 'none'>
```
