---
name: solution-options-designer
description: "Turn one product problem that has several possible fixes into a Figma decision file a team can pick from in one meeting. Builds, in one run, a 'Final Design Options' page with a current vs proposed workflow diagram and a Jira ticket card, every approach as a row of real screens with numbered steps and pro/con chips, a colour-coded tradeoff matrix, and a weighted 1 to 5 scoring table with a 'what would change the winner' table, plus a 'Research' page holding the building-block components. Uses the Cohere Design System so screens look like the real portal. Use when asked to design or prototype solution options, compare approaches with UI, build a proposal or tradeoff view in Figma, score approaches with a product framework, or 'put UI for all the approaches so we can talk tradeoffs'. Not for a single final design (use figma-generate-design) or a written PRD-style doc (use product-roadmap-scoping)."
version: 1.0.0
author: Divy Sharma
license: MIT
metadata:
  requires: ["Figma MCP (use_figma, search_design_system, create_new_file, get_screenshot, whoami)", "figma-use and figma-generate-design skills (MCP resources)", "Full seat on the Cohere Health org Figma plan"]
  optional: ["Jira REST token (ticket card fields)", "Fellow MCP (meeting decision)", "Slack MCP (thread comments)", "slack-question-writer (the share message)"]
---

# Solution Options Designer

One problem with several fixes in, one Figma file out that a PM, a designer and an engineer can
use to pick an approach in a single call. The bar is the MMO family member ID file (temp ID
association, CX-3262 and COH-8702): four approaches, real screens, a matrix and a scoring table.

## When to use it

The problem is real, the outcome is agreed, and the *how* is not. Signals:

- Two or more people have proposed different fixes in Slack, Figma or a call.
- Engineering wants the easy build and product or the client wants the friendly one.
- Someone asks "can you put UI for all the approaches" or "score them".

Skip it when there is one obvious fix, or when the outcome itself is still disputed (scope it
first with `product-roadmap-scoping`).

## Inputs (ask once, then build)

1. **The problem** in 2 to 3 lines, and the ticket key if there is one.
2. **The approaches**: 2 to 5, each with a one-line mechanism and who proposed it.
3. **The screen** the change lives on (for example the temp member form).
4. **The scenarios**: the cases the fix must handle (S0 no match, S1 one person, ...).
5. **Scoring weights**, or accept the defaults in [REFERENCE.md](REFERENCE.md#scoring).

Missing input with a sensible guess: make the guess, label it DRAFT on the canvas, keep going.

## Workflow

Copy this checklist and tick it off.

```
- [ ] 1. Gather: ticket (Jira REST), meeting decision (Fellow), comments (Slack, Figma)
- [ ] 2. whoami, then create_new_file in the org plan. Never edit someone else's file
- [ ] 3. create_session, load figma-use and figma-generate-design
- [ ] 4. Build components on the Research page (base screen, one component per state)
- [ ] 5. Build the four Final sections in order (table below)
- [ ] 6. Run scripts/score.py, paste its numbers into the scoring section
- [ ] 7. Screenshot each section once, fix, screenshot once more
- [ ] 8. Report: file link, what is DRAFT, what needs whose sign-off
```

## Output: the two pages

| # | Page | Section | What it shows |
|---|---|---|---|
| 1 | Final Design Options! | Proposal Diagram | Current workflow (today's blocked screen) vs proposed, pink connectors from the action button, IF/THEN notes, Jira ticket card |
| 2 | Final Design Options! | "New Proposed workflow" heading | One giant pink word-mark above the next section |
| 3 | Final Design Options! | Final tradeoffs: all approaches side by side | Matrix of pills (green, amber, red), then each approach as a row of 1440px screens with numbered step badges and a chip strip |
| 4 | Final Design Options! | Scoring: product framework (draft) | Weighted 1 to 5 score card, totals, "what would change the winner" table, a 3-line takeaway |
| 5 | Research | Building blocks + early sections | Every component the screens use, plus any exploration sections |

Build details, sizes, keys and copy rules: [REFERENCE.md](REFERENCE.md).
Errors already hit and their fixes: [GOTCHAS.md](GOTCHAS.md). Read it before the first script.

## Rules

- **Less text, proper labels.** Steps get a 2 to 4 word badge. Pros and cons are chips, not
  paragraphs. Paragraphs live only in IF/THEN notes.
- **Real screens, not boxes.** Every screen is an instance of a design-system-built component.
- **One state, one component.** Never toggle hidden layers per screen (see GOTCHAS).
- **Scores come from the script.** Never add weighted totals by hand.
- **Mark guesses.** Any score, owner or wording not confirmed by a person says DRAFT.
- **No PHI.** Fake names (Jane Doe), fake IDs (900000001), fake dates only.
- **Plain English**: no em dashes, acronyms spelled out once per section.

## Checklist before reporting

- [ ] Final page has exactly the four sections, in order, nothing overlapping
- [ ] Every matrix cell matches its approach's screens (re-check after any edit)
- [ ] `score.py` totals match the score card, and the leader row says "(tied)" within 1 point
- [ ] Table text is 28px or larger next to 1440px screens
- [ ] No real member data anywhere
