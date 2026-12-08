---
name: video-inspiration-board
description: Collect reference videos (Pinterest, Dribbble, X, YouTube, product launch videos) into one project folder, turn each into a contact sheet (a grid of frames Claude can see) plus measured facts (length, cut count, average shot length), and write inspiration-notes.md listing the patterns worth borrowing, never the pixels. Step 2 of 4 in the launch-video pipeline (brief, inspiration board, concept and storyboard, build and render). Use when the user says "add inspirations", "analyse these reference videos", "read this video frame by frame", "make a contact sheet", "what can I steal from these ads", or drops videos into a video project's inspirations/ folder.
version: 1.0.0
author: Divy Sharma
license: MIT
metadata:
  requires:
    - "ffmpeg + ffprobe (brew install ffmpeg)"
    - "optional: yt-dlp for downloading from a link (brew install yt-dlp). Without it the user downloads files by hand."
---

# Video Inspiration Board

Claude cannot watch a video. It can look at images. So every reference video becomes
**one contact sheet** (16 frames spread evenly across the video, read left to right,
top to bottom), plus a **cuts sheet** (one frame per scene change) and a facts file with
the numbers. Claude reads those and writes down what to borrow.

## Steps

1. **Find the project.** `~/video-projects/<slug>/` from `video-prompt-optimizer`. If there is
   no `brief.md`, say so and offer to run step 1 first (references are judged against the brief).
2. **Get the videos into `inspirations/`.** Two ways:
   - The user drops files in (any Pinterest or video downloader site works).
   - If the user gives links and `yt-dlp` is installed:
     `yt-dlp -o "inspirations/%(title).60s.%(ext)s" "<url>"`. If it fails for a site, say so
     and ask for the file instead. Do not install `yt-dlp` without asking.
   - Aim for 3 to 8 references. More than 8 makes the patterns blur.
3. **Make the sheets:**
   `bash <this-skill-dir>/scripts/contact_sheet.sh ~/video-projects/<slug>/inspirations`
   Optional arguments: frame count (default 16), cut sensitivity (default 0.3; lower finds more cuts).
   Output goes to `inspirations/_sheets/`: `<name>.sheet.png`, `<name>.cuts.png`, `<name>.facts.txt`.
4. **Look at every sheet** (Read the PNGs) and read its facts file.
5. **Write `inspiration-notes.md`** (template below). Describe patterns, not copies.
6. **Finish:** list the 3 to 5 patterns you would use for this brief, and the next skill to run.

## What to look for in each sheet

| Look for | Where it shows |
|---|---|
| **Hook**: what is on screen in the first frame and first 2 seconds | Cell 1 and 2 of the sheet |
| **Pacing**: how fast it cuts | `avg_shot_length_s` in facts, cuts sheet |
| **Text style**: size, how many words at once, where it sits | Any cell with text |
| **Motion**: how things enter and leave (slide, scale, mask, type-on) | Change between neighbouring cells |
| **Colour and type**: background, accent colour, font feel | Whole sheet |
| **Ending**: how the call to action (CTA) is shown and how long it stays | Last 2 to 3 cells |

## Honest limits (say these, do not hide them)

- Sound is **not** analysed. Only whether the file has an audio track. Ask the user about music or voice feel.
- A contact sheet misses what happens between frames. For a fast moment, re-run with
  32 frames, or cut that part out first:
  `ffmpeg -ss 3 -t 2 -i in.mp4 -c copy part.mp4`.
- Cut detection misses slow fades, misses text swaps on a plain background, and counts flashes
  as cuts. Treat the numbers as rough and trust the sheet over the count.

## Rules

- References are **for study only**. Never put a reference's footage, music, logo or exact layout
  in the final video. Borrow the pattern ("type-on headline over a dark background"), not the asset.
- Keep each reference's source link in the notes, so anyone can see where an idea came from.

## inspiration-notes.md template

```md
# Inspiration notes - <project>
brief: brief.md (<status>)    references: <n>

## <ref name>   (source: <url or "dropped in by user">)
- length <s> | cuts <n> | avg shot <s> | audio yes/no
- hook: <what frame 0 to 2 s shows>
- borrow: <pattern, one line>
- avoid: <what does not fit our brief, and why>

## Patterns to use (3 to 5, ranked)
1. <pattern> - seen in <refs> - fits the brief because <reason>

## Pacing target
<e.g. "about a 2 s average shot, like refs A and C, slower than B">
```
