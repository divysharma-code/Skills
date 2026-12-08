---
name: video-concept-storyboard
description: Turn a video brief and inspiration notes into 3 genuinely different concept directions, then a scene-by-scene storyboard (time, what is on screen, on-screen text, voiceover, motion, asset) that is checked for timing and locked before anything is animated. Step 3 of 4 in the launch-video pipeline (brief, inspiration board, concept and storyboard, build and render). Use when the user says "give me concepts", "write the story", "storyboard this", "script my launch video", "plan the scenes", or has a brief and references and wants the story decided before editing.
version: 1.0.0
author: Divy Sharma
license: MIT
metadata:
  requires: []
---

# Video Concept and Storyboard

The story is where a video is decided. Without a concept, an AI build tool falls back to
basic, generic animation. And story changes made **after** animating are the expensive
kind, because every changed scene gets rebuilt. So this skill ends with a **lock**:
the build skill will not start until `storyboard.md` says `status: LOCKED`.

## Steps

1. **Read** `~/video-projects/<slug>/brief.md` and `inspiration-notes.md`.
   No brief: stop and run `video-prompt-optimizer`. No notes: carry on, but say the concepts
   are not grounded in references.
2. **Write 3 concepts** into `concept.md`. Make them different on purpose (different story
   shape or different hook), not 3 versions of one idea. Each concept:
   name, one-line idea, **hook** (exactly what frame 0 and the first 2 seconds show),
   story shape (table below), which inspiration pattern it borrows, main risk.
3. **Recommend one** and ask the user to pick. One question, nothing else.
4. **Write `storyboard.md`** for the chosen concept (template below).
5. **Run the checks** (below). Fix what fails, then show the storyboard.
6. **Lock.** When the user approves, set `status: LOCKED` and add the date. Any later change to
   the story = set it back to `DRAFT`, save the old one as `storyboard-v<n>.md`, and say so.

## Story shapes that fit short product videos

| Shape | Flow | Good when |
|---|---|---|
| Problem, Agitate, Solve | the pain, why it gets worse, the product fixes it | The viewer feels the problem every week |
| Before, After, Bridge | life today, life with it, the product is the bridge | The result is easy to show side by side |
| Demo first | show the product working in 2 s, then explain | The product looks impressive on screen |
| One-line magic | one prompt, one result, repeated 3 times, faster each time | The product is one simple action |

## Storyboard template

```md
# Storyboard - <project> - concept: <name>
status: DRAFT | LOCKED (<YYYY-MM-DD>)   shape: <1:1 | 16:9 | 9:16>   length: <s>   captions: yes/no

| # | Time | On screen (what the viewer sees) | Text on screen | Voiceover | Motion (enter, exit, timing) | Asset |
|---|------|---|---|---|---|---|

## Asset list
| Asset | File in assets/ | Status: HAVE / TO MAKE / NEED FROM USER |

## Sound
music: <feel, or file> | voiceover: <yes/no, voice> | key sync moments: <time, what hits>
```

## Checks (run every one before showing the user)

| Check | Rule |
|---|---|
| Thumbnail | Scene 1 has the hook **on screen at 0.0 s**. Frame 0 is the thumbnail on social players |
| Timing | Scene times add up to the brief's length, within 1 s. No gaps, no overlaps |
| One idea per scene | If a row needs "and", split it |
| Readable text | Roughly 7 words or fewer at once (rule of thumb). Each line held at least 0.5 s + 0.3 s per word; the last line at least 2 s (the same rule HyperFrames' `check` enforces) |
| Proof | Every claim is backed by an asset in the Asset list, or marked `[NEED PROOF]` |
| Assets | Every row's asset is HAVE, or listed as TO MAKE or NEED FROM USER |
| CTA | The last scene shows the call to action for at least 2.5 s |
| Muted viewing | If the platform plays muted, every voiceover line is also on screen as a caption |
| Data | Mock data only on screen. No real customer, patient or internal data |

## Example (first rows, 30 s LinkedIn, Problem-Agitate-Solve)

| # | Time | On screen | Text on screen | Voiceover | Motion | Asset |
|---|---|---|---|---|---|---|
| 1 | 0.0-3.0 | A chat window, cursor blinking | "Monday. Explaining my job to Claude. Again." | none | text already on screen at 0 s, cursor blinks | mock chat (TO MAKE) |
| 2 | 3.0-6.5 | The same long prompt pasted 3 times, stacking | "Same context. Every chat." | none | copies stack in, 0.3 s apart | mock prompt (TO MAKE) |
| 3 | 6.5-10.0 | Stack collapses into one file: SKILL.md | "Write it once." | none | scale down into a file icon, 0.6 s | file icon (TO MAKE) |
| ... | | | | | | |
| 9 | 27.0-30.0 | Repo link and logo | "Claude Skills for PMs. Link below." | none | fade in, hold 3 s | logo (NEED FROM USER) |

## Finish

Show the storyboard, the check results, and the asset list's NEED FROM USER items.
Ask: "Lock it, or change something?" After the lock, the next skill is `video-build-render`.
