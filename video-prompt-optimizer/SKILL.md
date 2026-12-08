---
name: video-prompt-optimizer
description: Turn a rough video idea into a tight brief (one audience, one problem, one takeaway, one call to action, platform, length) plus a paste-ready hand-off prompt, and create the project folder the other video skills read from. Step 1 of 4 in the launch-video pipeline (brief, inspiration board, concept and storyboard, build and render). Use when the user says "start a video project", "write the prompt for my video", "optimise my video prompt", "launch video brief", "make a video for X", or has a vague video idea that needs sharpening before any design or animation.
version: 1.0.0
author: Divy Sharma
license: MIT
metadata:
  requires: []
---

# Video Prompt Optimizer

Turns "make a cool launch video" into a brief Claude can build from without guessing.
A vague prompt is the most expensive thing in video work: every wrong guess means
re-doing scenes, and re-doing scenes is where the time and tokens go.

## The 4-step pipeline (this is step 1)

```text
 1 BRIEF            2 INSPIRATION          3 CONCEPT + STORYBOARD     4 BUILD + RENDER
 video-prompt-      video-inspiration-     video-concept-             video-build-
 optimizer          board                  storyboard                 render
 brief.md     ───►  inspiration-notes ───► storyboard.md (LOCKED) ──► out/final.mp4
```

All four skills share one folder, so nothing is pasted between steps:

```text
~/video-projects/<slug>/
  brief.md                 step 1
  inspirations/  _sheets/  step 2 (reference videos + contact sheets)
  inspiration-notes.md     step 2
  concept.md  storyboard.md  step 3
  assets/                  logos, screenshots, music, voiceover
  comp/                    step 4 (the animation project)
  out/                     step 4 (drafts and the final MP4)
```

## Steps

1. **Pick a slug** (kebab-case, e.g. `skills-for-pms-launch`) and create the folder:
   `mkdir -p ~/video-projects/<slug>/{inspirations,assets,out}`.
   If `brief.md` already exists, do not overwrite it. Save the new one as `brief-v2.md` and say so.
2. **Fill the brief from what you already have**: the user's message, plus any README,
   landing page or doc they point to. Tag every field `GIVEN` or `ASSUMED`.
3. **Ask only what is missing and would change the video.** Maximum 3 questions, one per turn,
   each with your recommended default. Priority: the one problem, then the audience,
   then platform and length, then the call to action.
4. **Lint the brief** against the table below. Fix, do not just report.
5. **Write `brief.md`** (template below) and print the hand-off prompt.

## Prompt lint (the "optimise" part)

| Rough-prompt habit | Why it hurts | Fix |
|---|---|---|
| "Make a cool launch video" | No target, so Claude fills the gap with the most generic video | Write the one sentence the viewer should repeat afterwards |
| Five features in one video | Becomes a feature tour; nobody remembers any | One problem per video. Extra features become separate short cutdowns |
| Style adjectives ("modern, punchy, clean") | Not testable, means something different every run | Name something checkable: "white background, one accent colour #xxxxxx, a cut every 2s" or point to a reference in step 2 |
| Numbers or testimonials nobody can source | Credibility risk the moment someone asks | Use only proof the user owns. Otherwise write `[NEED PROOF]` |
| No platform or length | Wrong pacing and wrong shape (16:9 vs 9:16 vs 1:1) | Choose both now (defaults below) |
| No call to action (CTA, the one thing you want viewers to do next) | Views with no result | One action, one destination |
| Real customer, patient or internal data on screen | Privacy and confidentiality risk | Use mock data. Write `no real names, IDs or ticket data on screen` in Must-never |

## Defaults when the user has no preference (mark `ASSUMED`)

| Platform | Shape | Length |
|---|---|---|
| LinkedIn feed | 1:1 or 4:5, captions burned in (most people watch muted) | 30 to 45 s |
| X / Twitter | 16:9 | 20 to 40 s |
| Reels / Shorts / TikTok | 9:16 | 15 to 30 s |
| Website hero or launch page | 16:9 | 45 to 60 s |

These are rules of thumb, not measured facts. Say so if the user asks.

## brief.md template

```md
# <Project name> - brief
status: DRAFT | READY        date: <YYYY-MM-DD>

- **Product:** <what it is, one line>
- **Viewer:** <who, and what they already believe or do today>
- **The ONE problem:** <in the viewer's words>
- **Takeaway (one sentence the viewer repeats):** <...>
- **CTA:** <one action> -> <one destination>
- **Platform / shape / length:** <...>
- **Tone:** <3 words, each with a checkable example>
- **Brand:** colours <hex>, font <name>, logo <path in assets/>
- **Proof we own:** <screenshots, real numbers, quotes, with file paths>
- **Voice:** voiceover yes/no, music yes/no, captions yes/no
- **Must-never:** <incl. no real customer, patient or internal data on screen>
- **Success looks like:** <what a good result is>

Every field above ends with (GIVEN) or (ASSUMED).

## Hand-off prompt
<paste-ready block, see below>
```

## Hand-off prompt (print this at the end)

```text
Project folder: ~/video-projects/<slug>. Read brief.md first.
Next: run video-inspiration-board. Reference videos go in inspirations/.
Do not design or animate anything until storyboard.md is marked LOCKED.
```

## Example (before and after)

**Rough:** "make a launch video for my claude skills for PMs"

**Optimized brief, key lines:**

- Viewer: product managers (PMs) who already use Claude but re-explain their job in every chat (ASSUMED)
- The ONE problem: "Every Monday I explain my job to Claude again." (ASSUMED)
- Takeaway: "A skill teaches Claude one PM task my way, once." (ASSUMED)
- CTA: install the skills pack -> the repo link (GIVEN, link needed)
- Platform: LinkedIn, 1:1, 30 s, captions burned in (ASSUMED)
- Must-never: no real Jira tickets, customer names or patient data on screen. Use mock data.

## Finish

Tell the user: where `brief.md` is, which fields are still `ASSUMED`, and the next skill to run.
Ask one thing only: "Anything in the ASSUMED lines that is wrong?"
