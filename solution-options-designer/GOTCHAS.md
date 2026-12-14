# Gotchas

Every one of these was hit while building the MMO family member ID file. Read before the first
`use_figma` call.

| # | Symptom | Cause | Fix |
|---|---|---|---|
| 1 | "Operation attempted to modify the file while in read-only mode", even on a read-only probe | The file belongs to someone else and you only have view access | Never build in the designer's file. `whoami`, then `create_new_file` in the org plan and copy their style |
| 2 | Notes boxes look empty | The Notes component's text is white | Give every section the dark fill `#1E232C` |
| 3 | `findOne` returns null on an instance for a layer you know exists | Hidden layers are not reachable on instances | Make one component per state (empty, linked, error). Do not toggle `visible` per screen |
| 4 | Right after `clone()`, nested text is not found | The search stops at an inner instance | Find by structure: parent frame, then the child after the heading, then its instance |
| 5 | "Failed to convert path. Invalid command at H" | Vector paths reject `H` and `V` | Use `M` and `L` only, with full x and y |
| 6 | An edit lands on the wrong element | Targeted by y-position, and two rows matched | Target by section id or by the row's own id. Re-screenshot after |
| 7 | Table cells have white gaps under short cells | Cells hug their own content | Set `layoutSizingVertical = "FILL"` on every cell after building |
| 8 | Tables unreadable next to screens | 16px text on a 3000px table | Use 28px or more for table text, 32px for pills |
| 9 | `search_design_system` result too big to read (84KB to 178KB) | Many queries in one call | One or two queries per call, then parse the saved file |
| 10 | A matrix cell contradicts its own screen (for example "No names" when the screen shows "Linked to Jane Doe") | Matrix written before the screens | Fill the matrix last, reading each approach's screens |
| 11 | "Caleb" in the notes | A meeting transcript misheard "Callum" | Check every name against Slack or Figma profiles, never the transcript |
| 12 | A failed script partly ran | It did not: failed `use_figma` calls roll back | Re-run after fixing. Check for a stray clone only if the error came after a `clone()` |
| 13 | `figma.currentUser` throws | Not supported in this runtime | Use the `whoami` tool |
| 14 | Wrong totals in the score card | Added by hand | Use `scripts/score.py` and paste its output |
