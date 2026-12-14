---
name: client-one-pager-writer
description: "Turn a product decision with several options (a Slack thread plus a Figma prototype file) into one client-facing one-pager per option, built in Figma with Cohere branding: navy header with the Cohere Health logo, a one-line summary, what's new with a cropped prototype screenshot, why, the impact on provider staff, and what we need from the client. Use when a teammate asks for a client-facing explanation of proposed functionality, a one pager for each approach, or wants to put options in front of a health-plan client before anything is built, especially when the user shares a reference one-pager image to match."
version: 1.0.0
author: Divy Sharma
license: MIT
---

# Client One-Pager Writer

One page per option, same template, plain English. This skill never posts to Slack or shares the file. The PM decides that.

## Get these first

- Where the options live: a Slack permalink (or pasted thread text) and a Figma file URL with the prototypes.
- A reference one-pager image, if the user has one. Match its layout.
- What the teammate asked for. In the session this came from: "what we are doing, how it impacts provider experience, and why."

## Steps

1. **Read the thread.** Permalink `/archives/<CHANNEL>/p<digits>`: the timestamp is the digits with a dot before the last 6 (`p1700000000123456` is `1700000000.123456`). Read the replies, then the last ~40 channel messages for background. If the Slack tools will not load, ask the user to run `/mcp`, or have them paste the text.
2. **Read the Figma file.** `create_session`, `get_metadata` for the pages, then a read-only `use_figma` that dedupes and truncates every text string (the return limit is 64,000 bytes). Facts come only from the thread and this file.
3. **Write the copy** for each option using the template below. Anything unknown becomes a question in "What we need from the client". Never fill a gap with a guess.
4. **Create the Figma file.** `whoami`, use the organization plan (a starter team plan is view-only), `create_new_file`, `create_session`.
5. **Build one page, render it, fix it, then build the rest.** `search_design_system` for "Cohere Logos" to get the logo component set key. Paste `scripts/build-one-pagers.js` into `use_figma` with `CONFIG` and `OPTS` filled in.
6. **Add screenshots.** `get_screenshot` of the one node that shows the change (the pop-up or the card, not the whole form). Download with `curl`, crop with `sips`, read every crop, then `upload_assets` with `nodeIds` set to the slot rectangles and POST the PNG bytes.
7. **Render every page and read it.** Check for clipped text, the wrong screen in a slot, and any name that should not be there.
8. **Hand off.** Give the links, say what to remove before sending, and say nothing was posted.

## Page template (same order on every option)

1. Navy header: small eyebrow, "Option N: <plain title>", Cohere Health logo.
2. One-line summary in bold.
3. "Where things stand today": identical on every page.
4. "What's new?": 3 to 5 bullets with a cropped sample screen beside them (or below, if it is wide).
5. "Why this option".
6. "What is the impact for providers?" (yellow box): extra steps and clicks, what shows on screen, what could go wrong.
7. "What we need from <client>" (blue box): only questions the client can answer.
8. Footer: status line and links to the other options.

## Rules

- Plain English. Expand every term on first use, in the sentence.
- Same order and tone on every option. No option reads as the favorite unless the user asks for a "recommended" tag.
- Sample data only. Made-up names, IDs and dates of birth, and say so in the caption.
- No other clients' names and no ticket keys on the page.
- Impact is in steps and clicks, not engineering terms.
- No em dashes.
- If someone in the thread said to wait until a decision is certain, say so in the handoff.

## Gotchas

- `sips -c <height> <width> --cropOffset <Y> <X>`: Y comes first. Swapping them crops the wrong area.
- Set `layoutSizing` to FILL only after `appendChild`. Wrapping text needs `textAutoResize = 'HEIGHT'`.
- Figtree weights are named `SemiBold`, not `Semi Bold`.
- Upload URLs are single-use and expire in 10 minutes. Screenshot URLs are short-lived.
- The Slack token lives in memory. A restarted server means `/mcp` again, not new config.
- Colors in the script are hex. If the design library has matching variables, bind to them instead.

## Degrades honestly

- No Slack tools: work from pasted thread text.
- No `sips` (not macOS): crop with any image tool, or use the full-frame screenshot and say so.
- No reference image: use the template above.
