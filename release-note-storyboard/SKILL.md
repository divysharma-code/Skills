---
name: release-note-storyboard
description: Turn a product release note and its raw screenshots into one annotated storyboard PNG, with numbered step panels, highlight boxes, redaction for patient data, and short captions, ready to paste into Slack or Confluence. Use when Divy asks for a storyboard, a screenshot walkthrough, or screenshots for a release note, or pastes a release note and wants its screens grouped and annotated. Also use to sort a folder of raw screenshots with a numbered contact sheet.
version: 1.0.0
author: Divy Sharma
license: MIT
metadata:
  optional: ["Google Chrome, Chromium, or Microsoft Edge (required: the script renders the layout headlessly; set CHROME_PATH if it is installed somewhere unusual)", "release-notes-writer skill (writes the note text this skill annotates)"]
---

## Changelog

| Version | Date | Changes |
|---|---|---|
| **v1.0.0** | **2026-12-16** | Initial version, built and tested on a four-screen product release note: three columns, with one column stacking two panels. Python standard library only; headless Chrome draws the PNG. |

---

# Release Note Storyboard

Builds the walkthrough image that sits under a release note. Each screen gets a
numbered-step title, a red outline around the thing that changed, and a one-line
caption taken from the note's own rules. The output is a PNG on disk, optionally
copied to the clipboard. Nothing gets posted.

## Workflow

1. **Collect inputs.** Get the release note text (pasted, or from release-notes-writer) and the raw screenshots, as files or one folder. If the note describes a step with no screenshot, say so and leave that step out. Never invent a panel.
2. **Plan panels from the note.** One panel per user action, in the order the note lists them. Title = the action in the note's words ("Click 'Discharge patient'"). Caption = the guardrail or result the note states. Only make claims the note makes.
3. **Sort the screenshots.** Run `python3 scripts/storyboard.py sheet <folder> -o contact.png`, read the sheet, and match its numbers to steps. To put two screens in one column, make that column a list of two panels.
4. **Measure the boxes.** Run `python3 scripts/storyboard.py grid <image>`, then zoom with `--region x,y,w,h` for precision. Boxes are `[x, y, w, h]` in the original file's pixels.
5. **Redact.** Protected health information (PHI: patient names, dates of birth, member IDs, NPIs, provider names) gets a `redact` box. Check every screenshot before rendering. Redact real-looking person data even in test environments unless Divy confirms it is synthetic.
6. **Write the spec and render.** Spec format is in REFERENCE.md. Run `python3 scripts/storyboard.py render spec.json --copy`, then read the PNG and check: highlights sit on the right element, nothing is cut off, captions are readable. Fix and re-render, up to three passes.
7. **Hand back** the PNG path and whether it is on the clipboard, with one line per panel saying what it shows.

## Rules

- Captions: plain English, no em dashes, two lines at most. Expand any acronym on first use, because the readers are Ops and CX staff.
- Output is a file. Posting it to Slack or Confluence needs Divy's confirmation first.
- Chrome is required. If the script reports no browser, stop and tell Divy. Do not fall back to a plain crop, since the highlights and captions would be lost.
- Known limit: screenshots are matched to steps by reading the contact sheet, not automatically. Automatic grouping is the planned next step.

## Advanced

See [REFERENCE.md](REFERENCE.md) for the spec format, every command, and the warnings the script prints.
