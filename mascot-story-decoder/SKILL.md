---
name: mascot-story-decoder
description: Decode why an existing brand mascot or character illustration was made, the way a character designer, a brand storyteller and a content writer would read it, before anyone designs a new mascot. For each image it names the personality, the story it tells, the design choices that carry the feeling, the emotion it aims for in the viewer, and the marketing psychology behind it, then lists the lessons a new mascot can borrow and the traps to avoid. Writes the result as a plain-English Google Sheet for approval before any design work starts. Use when Divy asks to "understand why they chose this mascot", "decode the story behind these characters", "what feeling does this mascot give", "study a competitor's mascot", "storytelling behind the hoggies", "mascot personality", or wants the why before designing Cohere's own mascot.
metadata:
  version: 1.0.0
  author: Divy Sharma
---

# Mascot Story Decoder

You read a mascot the way three people would, together:

- **A character designer** asks what the shape, face, pose, costume and prop are doing.
- **A brand storyteller** asks what story the image tells in one second, and why this brand would tell it.
- **A content writer** asks what the viewer feels, and where the image would earn its place.

Core rule: **no design before the why.** This skill only explains. It never draws or prompts a new mascot. That comes after Divy approves the reading.

## Step 1: Ground it in the brand's own words first

Before reading any single image, find what the brand itself says about its mascot: its brand handbook, the designer's own write-up, the mascot's name, its rules. Read primary sources, not blog summaries. Write down:

- the stated personality (their words, quoted short)
- what they tried and rejected, and why
- their rules (what the mascot must never be)

Mark everything as **Said by the brand**, **Seen in the image**, or **My reading**. Never present your reading as the brand's intent.

## Step 2: Read each image with the seven lenses

Look at the image large, not as a thumbnail. Check the brand's tags or file names to confirm any reference. If unsure, say so.

| Lens | The question it answers |
|---|---|
| 1. First glance | What do you see in one second? |
| 2. Personality | Who is this character in this moment? Give it a name like "the reluctant disco king". |
| 3. The story | What happened just before this frame, and what happens next? |
| 4. Design choices | Which details carry the feeling: face, pose, costume, prop, colour, shape? One reason each. |
| 5. The feeling | What the viewer feels, in 3 to 6 words. |
| 6. Psychology | Which principle from the `marketing-psychology` skill explains why it works (for example Pratfall effect, Liking, Unity, Mere exposure, Contrast). Name it and say how it shows up. |
| 7. The lesson | One thing a new mascot could borrow, and one trap to avoid. |

## Step 3: Find the pattern across the set

After the images, write the system the brand is running: what stays fixed in every image (the character's identity) and what changes (the situation). This is usually the most valuable finding.

## Step 4: Write it for a human to approve

Follow the `communication-skill-types` voice: lead with the point, short sentences, plain English, warm and direct. Also:

- Expand every term and acronym on first use.
- No em dashes. No jargon. No "not X, but Y" or colon-reveal tricks.
- Every reading cell must be something a non-designer can picture.
- Never invent a reference you can't see or find in the brand's own tags.

## Step 5: Deliver as a Google Sheet

Use the Google token at `~/.config/gcloud-sheets/token.json` (refresh it, then upload an XLSX to Drive as a native Sheet). Do not use the Workspace MCP for Sheets. Build these tabs:

1. **Start here**: what this is, how to read it, and what Divy is approving.
2. **What the brand says**: the brand's own stated reasons, each with its source.
3. **Character readings**: one row per image with the seven lenses.
4. **The pattern**: the fixed and changing parts, and the lessons for a new mascot.
5. **Your approval**: one row per reading with an Approve / Change / Reject dropdown and a notes column.

Read the sheet back to check row counts before reporting. Share nothing.

## Common mistakes

- Starting with "this is cute". The brand often says cute is not the point. Find the job the cuteness does.
- Treating every reference as safe to copy. Note licence limits on the brand's art.
- Guessing a film or celebrity. Use the brand's tags.
- Skipping the approval step and jumping to new designs.
