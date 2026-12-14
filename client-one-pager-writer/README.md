# client-one-pager-writer

A Claude Code skill that turns "we have a few options and a prototype" into **one clean, client-facing one-pager per option**, built in Figma with Cohere branding.

## The problem this skill solves

**The situation.** A team debates several ways to build something. The designer finishes prototypes and scores the options in Figma. A teammate who owns the client relationship says: "Can we get a client-facing explanation? I want to put it in front of the client and make sure they don't push back."

**Why it is slow today.**

| What happens | Why it hurts |
|---|---|
| The facts are split across a Slack thread and a Figma file with many frames | Someone has to read both and stitch them together |
| The Figma file is written for the team (scores, ticket keys, internal names) | A client cannot read it |
| Each option gets written differently | The client compares unlike things, so one option looks like the favorite |
| Open questions hide in a long thread | The client is never asked the one question that decides it |
| Pages get built by hand in Figma | An hour or more per option, and the layout drifts |

**What you get instead.** Same layout, same tone, same order for every option. Each page says what changes, why, what it means for the client's staff, and exactly what we need them to answer. Nothing gets posted or shared until you decide.

**Think of it like this.** A restaurant gives every dish the same menu card: a photo, a plain description, and the allergens. The client can compare dishes without reading the kitchen's notes.

## The workflow: the steps we followed

This is what actually happened in the session this skill came from. The skill repeats the same path.

```
Slack thread  ->  Figma prototypes  ->  Plain-English copy  ->  New Figma file
      ->  Build page 1 and look at it  ->  Build the rest  ->  Add screenshots  ->  Check every page  ->  Hand off
```

| # | Step | What we did | Why this order |
|---|---|---|---|
| 1 | **Read the thread** | Took the channel and timestamp from the Slack link, read every reply, then the recent channel messages | The ask and the open questions are in the replies, not the first post |
| 2 | **Read the prototype file** | Listed the pages, then pulled every text string (deduplicated, truncated) from the options page | Facts come from the file, never from memory |
| 3 | **Write the copy** | Wrote the same eight blocks for every option (below). Anything unknown became a question for the client | A guess in a client document is worse than a question |
| 4 | **Create the Figma file** | Used the organization plan, because a starter team plan is view-only | Saves a failed write later |
| 5 | **Build one page, then look at it** | Built Option 1, rendered it, and fixed what was wrong before building the rest | Our first page was too tall and had an empty screenshot box. Fixing it once beat fixing four |
| 6 | **Build the rest** | Ran the same build code for all options with the copy filled in | Same layout, no drift |
| 7 | **Add screenshots** | Took a screenshot of the one pop-up or card that shows the change, cropped it, **opened the crop to check it**, then uploaded it into the slot | One crop was the wrong part of the screen, and only looking caught it |
| 8 | **Check every page** | Rendered all pages and read them | Caught clipped text and a wrong crop |
| 9 | **Hand off** | Gave the links and a list of things to review before sending. Posted nothing | The PM decides what the client sees |

**The eight blocks on every page**

1. Navy header with the Cohere Health logo
2. One-line summary
3. Where things stand today (the same on every page)
4. What's new, with a cropped sample screen
5. Why this option
6. What is the impact for providers? (yellow box)
7. What we need from the client (blue box)
8. Footer with status and links to the other options

**Real mistakes the skill now avoids**

- Cropping with the X and Y offsets swapped, which grabbed the wrong part of the screen
- Putting the screenshot below the bullets, which made a "one-pager" nearly two pages tall
- Showing another client's name on a page meant for one client
- Sending a page to the client while a teammate had said to wait for one open answer

## How this helps PMs write their own skill with `write-a-skill`

This skill was written **from the session itself**, not from scratch. You can do the same with any task you repeated more than once.

**The idea.** After a task goes well, you do not start a blank page. You tell Claude: "turn what we just did into a skill." Claude already has the steps, the mistakes and the fixes in front of it.

**The recipe.**

| # | You do | Claude does |
|---|---|---|
| 1 | Finish a task you would do again. Say what went right and what you had to fix | Remembers the whole path |
| 2 | Ask: "Use `write-a-skill` to build a skill from what we just did" | Loads `write-a-skill` and follows its process |
| 3 | Answer what it asks: what the skill is for and what the trigger phrases are | Drafts the `SKILL.md` (steps and rules) and moves repeated code into `scripts/` |
| 4 | Tell it what the README must say. Here: the problem, then the workflow, then how to write your own | Writes a README a teammate can read in two minutes |
| 5 | Read the draft. Cut anything that is only true for your project | Removes client names, IDs and keys |
| 6 | Install it and run it once on a new example | Fixes what broke |

**What goes where**

| File | Job | Rule of thumb |
|---|---|---|
| `SKILL.md` | The steps Claude follows | Short. Steps, rules, gotchas |
| `scripts/` | Code that would be regenerated every time | Fill in the config, leave the rest alone |
| `README.md` | For humans: the problem, the path, how to install | Plain English first |

**Tips that made this one better**

- Capture mistakes as rules ("check the crop before uploading"), not as stories
- Say what the skill does when something is missing, so it fails honestly
- Keep it generic if the repo is public: sample data only, no client names, IDs or keys
- Put the trigger phrases in the description. That is the only part Claude sees when deciding to load the skill

## Install

```bash
git clone https://github.com/divysharma-code/Skills.git ~/code/Skills
cp -r ~/code/Skills/client-one-pager-writer ~/.claude/skills/client-one-pager-writer
```

## What you need

| Need | Required | If missing |
|---|---|---|
| Figma MCP (Model Context Protocol, the connector that lets Claude edit Figma), signed in to a plan where you can edit | Yes | The skill stops. It cannot build pages |
| Slack MCP | No | Paste the thread text instead |
| `sips` (built into macOS) | No | Crop with any image tool, or use the full screenshot |
| A reference one-pager image | No | The skill uses the eight-block template |

## Use

Ask Claude: "client one-pager for each option in this thread", "make the options client-facing", or share a Slack link, a Figma file and a reference image.

## Reference

- `SKILL.md`: the steps, page template, rules and gotchas
- `scripts/build-one-pagers.js`: paste into `use_figma` after filling the `CONFIG` and `OPTS` blocks at the top
