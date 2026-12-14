# Reference

Everything [SKILL.md](SKILL.md) points to. Values come from the MMO family member ID build
(Figma file `ggMAXIAEh5CvFSLPMh9rgo`, December 2026). Re-check keys with `search_design_system`
if an import fails: libraries get republished.

## Contents

1. Setup
2. Design system keys
3. Layout constants
4. Section specs
5. Scoring
6. Copy rules

## 1. Setup

| Step | Call | Notes |
|---|---|---|
| Who am I | `whoami` | Need a **Full** seat on `organization::1024304550762530083`. The personal team plan is View only |
| New file | `create_new_file` with that `planKey`, `editorType: "design"` | Name it `<Client> <Problem> - Solution options` |
| Session | `create_session` with the new file key | Reuse the UUID on every file call |
| Skills | read `skill://figma/figma-use/SKILL.md` and `skill://figma/figma-generate-design/SKILL.md` | Pass `skillNames: "resource:figma-use,resource:figma-generate-design"` |
| Pages | rename page 1 to `Final Design Options!`, add page `Research` | Switch page once per `use_figma` call |

The Cohere Design System library auto-attaches to new org files.

## 2. Design system keys

Import with `figma.importComponentSetByKeyAsync(key)`, then pick a variant by exact name.

| Component | Key | Variants used | Text property |
|---|---|---|---|
| Main Button | `48e723266b36a6c7a218db577b0ef2e8107d450c` | `Type=Primary, State=Default, Purpose=Primary, Size=48px`; `Type=Primary, State=Disabled, Purpose=Primary, Size=48px`; `Type=Secondary, State=Default, Purpose=Warning, Size=48px` (Cancel) | `Label#13146:0` |
| Single-Line Text Field | `cfb1e6de2138f7371aefc84babc2b02c6df1f9ea` | `State=Default, Filled=True` / `False`; `State=Disabled, Filled=True` (grey read-only); `State=Error, Filled=True` | `Label#19426:0`, `Value#19426:7` |
| Status Tag | `464fef5ffbb0cdc308fbc39c07160cda1f767bf7` | `Color=Primary, Emphasis=Subtle, State=Default, Size=Small (24)` (also Neutral) | `Status#22307:192` |
| Radio Button | `a931e686612833f2d74c3c517f75942b62b9f0ba` | `Selected=True, State=Default` / `Selected=False, ...` | the property whose name starts `Label#` |
| close | `f9eeb22bef5675bc14f92a307b57ae95a77dc371` | `size=24` | none |
| Cohere Logos | `9520b94fff533b21aa649f0f0ba8dc1742deef44` | default `Logo=Cohere Health` | none |
| Notes (Utilities) | `823791969242c93c52b6087776a6e0ba73841eee` | `Border=True` | the one TEXT layer |
| Section Titles (Utilities) | `14ac953a3f9b249f65b1c4ecef9a3a66162552bd` | `Meta Data=On, Type=Medium` (section header); `Meta Data=Off, Type=Small` (sub-tags) | layers `Section Title`, `[Designer]`, `month YYYY` |

Variables (`figma.variables.importVariableByKeyAsync`, bind text fills with `setBoundVariableForPaint`):

| Variable | Key | Use |
|---|---|---|
| Font/Primary | `8421fe89291b76fc2970fc6b756d2d7d9374888c` | Titles, body, table text |
| Font/Secondary | `5d3c2f2a7fb5657a7b69058aeb061fdf87ed793d` | Helper text |
| Font/Link | `c8ebc73413decc52cc115e8384717243cbcad401` | Cancel, Copy ID, links |
| Borders/Primary | `c2ba0a71dff9e57b6eff4301d6f3cc52104f5ef6` | Table and list strokes |
| Modal Scrims/Overlay | `a94764519ca716db2de82106375bed726d432f87` | Full-screen scrim behind a pop-up |

Effect style `Shadows/Level 4` = `175c8318afe1a89e35db7198012e6008b18ce7c1` (modals, via
`importStyleByKeyAsync`, set `effectStyleId`).

Fonts, exactly: `{family:"Gilroy-SemiBold", style:"☞"}`, `{family:"Gilroy-Medium", style:"☞"}`,
`{family:"Figtree", style:"Regular"}`, `{family:"Figtree", style:"SemiBold"}`,
`{family:"Figtree", style:"Black"}` (big heading). The ticket card uses Inter.

## 3. Layout constants

| Thing | Value |
|---|---|
| Section | fill `#1E232C`, stroke `#14AE5C` 8px, content inset 160 |
| Screen | 1440 wide, height = the component's height, fill `#F8FBFC`, gap 120 |
| Modal | 560 to 640 wide, padding 48 top / 40 sides and bottom, spacing 20, radius 8, Shadows/Level 4 |
| Scrim | rectangle the size of the screen, Modal Scrims/Overlay fill |
| Table | white, radius 12, header `#F4F4F5`, first column `#F8FBFC`, cells padding 28/26, text **28px** or more |
| Pill | good `#04B86C` white text; warn `#F5A524` `#212936` text; bad `#E53935` white; info `#E6EEF2` `#212936` |
| Score pill | 76x76 circle, 44px; 4 to 5 green, 3 amber, 1 to 2 red |
| Step badge | white capsule, pink `#EA1D63` 52px number circle, 40px label |
| Chip | capsule, 32px text, padding 28/14, radius 40, gap 24, same colours as pills |
| Connector | `#EA1D63`, 3px, an 18px dot at the start, a 16px triangle at the end |
| Big heading | Figtree Black ~344px, fill `#ED1562`, above the tradeoffs section |
| Ticket card | 440 wide, white, radius 12, padding 24, drop shadow 25% black |

## 4. Section specs

**Research page first.** Build these as components in a `Building blocks` section:
the base screen (for example `Temp ID form`), then **one component per state** each approach
needs (empty, filled, linked, error), and each pop-up as its own component.

**1. Proposal Diagram.** Two Small sub-tags: `Current workflow`, `Proposed workflow`.
Current row: base screen, then a connector to the blocked screen with the red error in place.
Proposed row: base screen, one dot on the action button, connectors to each outcome screen.
A Notes box under or beside every screen, written IF ... THEN .... Ticket card on the right:
breadcrumb, title, Assignee, Priority, Team, Due Date, Status lozenge, Design, then the
description sections from Jira (Problem, Solution, Acceptance Criteria, Open Questions).

**2. Final tradeoffs.** Header tag (`Meta Data=On, Type=Medium`, designer and month filled).
Matrix: first column = criterion, then one column per approach, every cell a pill of 1 to 4 words.
Default rows: Extra step for staff, Names on screen (PHI), Hard cases (name them), Needs clean
data, Build size, Edge case, Compliance sign-off, Who leans here. Add a colour key chip under it.
Then one sub-tag per approach `A1  <short name>`, a row of its screens, a numbered step badge
over each, and a chip strip of 3 to 5 pros and cons under the row.

**3. Scoring.** Header tag. A Notes box "HOW TO READ" (scale, formula, DRAFT, why not RICE if
reach and impact are equal). Score card: Criterion (name + 1-line hint), Weight, one column per
approach (score pill + 2 to 4 word reason), Who confirms. Totals row: big number, "Leader" or
"Behind by N", leader cell tinted `#D9F4E6`. Sensitivity table from `score.py`: Scenario, a
column per approach, Leader. Close with a Notes box, 3 numbered takeaways.

## 5. Scoring

Default criteria (change weights per problem, they must sum to 100):

| Key | Criterion | Weight | 5 means |
|---|---|---|---|
| cf | Client friendly | 25 | No extra step for the user |
| eb | Easy to build | 25 | Backend only or a config flag |
| rp | Right person / right result | 20 | Wrong outcome is impossible or visible |
| cc | Covers real cases | 15 | Handles every named scenario |
| cp | Compliance and PHI | 15 | No new data shown |

Total = sum(weight x score) / 5, out of 100. Totals within 1 point are a tie.
Always add scenarios for: each stakeholder's favourite scored their way, the build-first and
client-first weightings, and the riskiest assumption turning out false. Run
`python3 scripts/score.py scores.json` (shape in `scripts/example-scores.json`).

## 6. Copy rules

- Badge and chip: 2 to 5 words, verb or outcome ("Pick the person", "No extra step").
- Matrix pill: 1 to 4 words. Never a sentence.
- Notes: `IF <condition>` line, `THEN <result>` line, blank line between pairs.
- Name each approach once (`A1`..`A4` + a 2 to 3 word name) and never renumber it.
- Fake data only: `Jane Doe`, `Baby Doe`, member ID `900000001`, dates `03/14/1975`.
