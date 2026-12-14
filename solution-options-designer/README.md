# Solution Options Designer

Turns one product problem with several possible fixes into a Figma decision file: current vs
proposed workflow, every approach as real Cohere portal screens, a tradeoff matrix, and a
weighted scoring table that shows what would change the winner.

## Install

```bash
git clone https://github.com/divysharma-code/Skills.git /tmp/divy-skills
cp -R /tmp/divy-skills/solution-options-designer ~/.claude/skills/
```

Needs the Figma MCP and a Full seat on the Cohere Health org Figma plan.

## The problem it solves

A team agrees on the outcome but argues about the how. Fixes get proposed across Slack threads,
Figma comments and calls, each in words. Nobody can see the options side by side, so the
meeting re-debates the same points. This skill puts every option on one canvas, as screens,
with the tradeoffs and a score, so the team picks in one call.

## How it works

1. Reads the problem, the proposed approaches and who proposed them.
2. Creates a new Figma file in the org plan (never edits someone else's file).
3. Builds the screen as design-system components, one component per state, on a Research page.
4. Lays out the Final page: workflow diagram with ticket card, side-by-side tradeoffs, scoring.
5. Computes the scores with `scripts/score.py`, so totals and sensitivity rows are exact.
6. Screenshots each section, fixes, and reports what is DRAFT and who must sign off.

## How it was built

Extracted from one real build: the MMO family member ID proposal (December 2026), which went
from one pop-up design to four approaches, a feedback log, a matrix and a score card over four
days. The build steps, design-system keys and the 14 errors hit along the way were pulled from
that session's transcript and written into REFERENCE.md and GOTCHAS.md.

See [SKILL.md](SKILL.md) for the workflow and checklists.
