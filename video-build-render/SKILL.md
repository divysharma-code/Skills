---
name: video-build-render
description: Build a LOCKED storyboard into a real MP4 with HyperFrames (HeyGen's open-source tool that renders HTML, CSS and GSAP animation to video) and FFmpeg. Builds scene by scene, checks still frames before any full render, renders a draft, takes the user's notes, then renders the final file plus optional cutdowns (9:16, 1:1, 15 s). Step 4 of 4 in the launch-video pipeline (brief, inspiration board, concept and storyboard, build and render). Use when the user says "build the video", "animate the storyboard", "edit the video", "render it", "make the final MP4", "make a vertical version", or asks for motion graphics with HyperFrames, GSAP or Remotion.
version: 1.0.0
author: Divy Sharma
license: MIT
metadata:
  requires:
    - "Node.js 22+ and npm (HyperFrames README asks for 22.19+)"
    - "ffmpeg + ffprobe (brew install ffmpeg)"
    - "Google Chrome (HyperFrames renders in headless Chrome)"
    - "optional: the HyperFrames Claude Code plugin, for its deeper motion, audio and captions skills. Without it this skill still works with the CLI alone."
---

# Video Build and Render

Turns `storyboard.md` into `out/final.mp4`. Each scene is a timed HTML element, animated with
GSAP (GreenSock Animation Platform, a JavaScript animation library), and HyperFrames records it
frame by frame at 30 fps (frames per second) by default. The rule that keeps the cost down:
**look at still frames before rendering, and render a draft before the final.**
Re-rendering a whole video to fix one scene is the slow, expensive loop.

## Gate (check before anything else)

1. `~/video-projects/<slug>/storyboard.md` exists **and** says `status: LOCKED`.
   If not: stop. Say so, and offer to run `video-concept-storyboard`. Do not build from a draft.
2. Every asset in the storyboard's Asset list is HAVE. If some are missing, list them and ask
   whether to use placeholders (labelled PLACEHOLDER on screen) or wait.
3. Tools: `node -v` (22+), `ffmpeg -version`. If Node is missing, stop and say so. Run
   `npx hyperframes doctor` if anything looks off.

## Steps

1. **Scaffold** (once per project; the size comes from the brief's shape):
   ```bash
   cd ~/video-projects/<slug>
   npx hyperframes init comp --example blank --non-interactive --skip-skills --resolution square
   ```
   Presets: `landscape` (1920x1080), `portrait` (1080x1920), `square` (1080x1080).
   `--skip-skills` stops init from installing skills globally. The plugin is the user's choice (bottom of this file).
2. **Copy assets** into `comp/assets/`. Set brand colours and fonts once in `:root` (the blank
   example already has `--ground`, `--ink`, `--font-display` placeholders).
3. **Build scenes in order**, 2 or 3 at a time. Each storyboard row becomes one timed element:
   `data-start` and `data-duration` = the row's time. Its motion goes on the paused GSAP timeline
   (format below). Search the registry before hand-building a common effect:
   `npx hyperframes catalog`, then `npx hyperframes add <block>`.
4. **Check, then look** (after each batch of scenes):
   ```bash
   cd comp && npx hyperframes check
   npx hyperframes snapshot --at 0,3,6.5     # one time per scene you just built
   ```
   Read the snapshot PNGs. Compare each against its storyboard row. Fix, and repeat.
   Fix every `check` error. Read every warning (for example `first_frame_empty` means frame 0,
   the thumbnail, is blank).
5. **Live preview** for the user (optional): `npx hyperframes preview --background`, send the link;
   `npx hyperframes preview --stop` when done.
6. **Draft render** and show it:
   ```bash
   npx hyperframes render --quality draft --output ../out/draft-v1.mp4
   ```
   Make a contact sheet of the draft (the `video-inspiration-board` script works on any folder,
   e.g. `out/`) and ask for notes **per scene number**. Change only the scenes named. Next draft = `draft-v2.mp4`.
7. **Final render** once the user approves the draft:
   ```bash
   npx hyperframes render --quality high --output ../out/final.mp4
   ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 ../out/final.mp4
   ```
   Confirm the duration, size and fps match the brief before saying it is done.
8. **Cutdowns** (optional): another shape is **not** a resize. Re-lay out the scenes in a copy of
   the composition (e.g. `comp-9x16/`, made with `--resolution portrait`), then render it. A shorter
   cut = drop scenes in the storyboard first (as `storyboard-15s.md`), then build.

## Composition format (verified with HyperFrames 0.10.23)

```html
<div id="root" data-composition-id="main" data-start="0" data-duration="30"
     data-width="1080" data-height="1080">
  <h1 id="s1" class="clip" data-start="0" data-duration="3">Monday. Again.</h1>
  <audio src="assets/music.mp3" data-start="0" data-duration="30"
         data-volume="0.6" data-fade-out="1.5"></audio>
</div>
<script>
  const tl = gsap.timeline({ paused: true });          // must be paused
  tl.from("#s1", { opacity: 0, y: 40, duration: 0.6 }, 0.4);
  window.__timelines["main"] = tl;                     // key = data-composition-id
  tl.seek(0);
</script>
```

- Timing lives in `data-start` and `data-duration` (seconds). Paint order = CSS `z-index`, not `data-track-index`.
- Audio: `<audio>` with `data-volume` (1 = normal level), `data-fade-in`, `data-fade-out`, `data-media-start` (trim).
- A screen recording: `<video src="assets/demo.mp4" muted ...>` with the same timing attributes.
- More: `npx hyperframes docs data-attributes | audio | gsap | rendering | troubleshooting`.

## Common mistakes

| Mistake | What happens | Do instead |
|---|---|---|
| Building before the storyboard is locked | Story changes force rebuilds of finished scenes | Gate step 1 |
| Full render after every small edit | Slow, and burns tokens on waiting and re-reading | `snapshot` the changed seconds |
| Hook animates in from nothing at 0 s | Blank thumbnail on social feeds | Hook already visible at frame 0 |
| Resizing 16:9 into 9:16 | Text falls off screen, layout breaks | A separate layout per shape |
| Reference footage, music or logos in the video | Copyright risk | Own assets only. References are for study |
| Real customer, patient or internal data on screen | Privacy and confidentiality risk | Mock data |

## Optional: the HyperFrames plugin (deeper motion, sound, captions)

These run in the user's terminal. Do not install them yourself; offer the commands:

```bash
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```

Then start a new session. It adds `/hyperframes:hyperframes` (the main HyperFrames skill) plus
skills for the CLI, the block registry, and media (music, voiceover, sound effects). Without it,
say "built with the CLI only, no plugin skills" in the final report.

## Finish

Report: the path to `out/final.mp4`, its duration, size and fps (from `ffprobe`), each draft
version and what changed in it, and any PLACEHOLDER still on screen.
