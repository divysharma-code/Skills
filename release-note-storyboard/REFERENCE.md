# Storyboard Reference

## Commands

Run all commands from the skill folder, or give the full path to `scripts/storyboard.py`.

| Command | What it does |
|---|---|
| `render SPEC.json [-o OUT.png] [--copy]` | Builds the storyboard from a spec. Default output is the spec's name with a `.png` extension, in the same folder. `--copy` puts the PNG on the macOS clipboard. |
| `grid IMAGE [--region x,y,w,h] [--step N] [-o OUT.png]` | Overlays a pixel grid with coordinate labels. Step size scales with the image (50, 100, or 200 px) unless `--step` is set. |
| `sheet FILE_OR_DIR... [--cols N] [-o OUT.png]` | Numbered contact sheet of screenshots (default 3 columns). Use it to pick and group screens. |

## Spec

```json
{
  "heading": "Feature name from the release note",
  "subheading": "One line on what the user does",
  "widths": [1, 1, 1],
  "columns": [
    {"image": "screen-1.png", "crop": [34, 42, 545, 556],
     "highlights": [[350, 157, 125, 36]],
     "title": "Click \"Button name\"",
     "caption": "Where the button appears, in the note's words"},
    {"image": "screen-2.png", "crop": [695, 42, 500, 556],
     "highlights": [[711, 231, 475, 342]],
     "redact": [[750, 280, 100, 28]],
     "title": "Fill in the details, Save",
     "caption": "The rule the note states, for example a date limit"},
    [
      {"image": "screen-3.png", "crop": [1310, 42, 563, 304],
       "highlights": [[1316, 193, 210, 55]],
       "title": "Status updated",
       "caption": "What did not change, if the note says so"},
      {"image": "screen-4.png", "crop": [1310, 476, 563, 322],
       "highlights": [[1344, 538, 520, 88]],
       "title": "History updated",
       "caption": "Where the change is logged"}
    ]
  ]
}
```

A column is either one panel object, or a list of panel objects that stack in one column.

### Top-level keys

| Key | Default | Meaning |
|---|---|---|
| `columns` | required | The columns, left to right. More than 4 prints a warning, since it gets hard to read in Slack. |
| `widths` | equal | Relative column widths, one number per column. |
| `width` | 1400 | Page width in CSS pixels. |
| `scale` | 2 | Pixel density of the PNG. 2 is sharp on retina screens. |
| `highlight_color` | `#d6336c` | Outline color for highlight boxes. |
| `heading`, `subheading` | none | Optional header lines above the grid. |
| `background` | `#ffffff` | Page background. |
| `font` | system font | CSS font stack. |
| `google_font` | none | Google Fonts family name, for example `Figtree`. |

### Panel keys

| Key | Default | Meaning |
|---|---|---|
| `image` | required | Path relative to the spec file. PNG, JPEG, GIF, or WebP. |
| `crop` | whole image | `[x, y, w, h]` in source pixels. |
| `highlights` | none | Outlined boxes, `[x, y, w, h]`. |
| `redact` | none | Solid grey boxes, same format. Use these for PHI. |
| `title` | none | Bold line under the panel. |
| `caption` | none | Smaller line under the title. |

Highlight and redact boxes use the original image's pixels, not the crop's. The script shifts them into place. Highlight outlines are drawn 6 px outside the box, so the element inside stays readable.

## Warnings and errors

| Message | Fix |
|---|---|
| `crop [...] runs past the image; clamped` | The crop was trimmed to the image edge. Check the numbers against `grid` output. |
| `highlights box [...] is outside the crop, so it won't show` | Move the box, or widen the crop to include it. |
| `image not found` | Fix the path. It is relative to the spec file. |
| `boxes must be [x, y, w, h]` | Each box needs exactly four numbers. |
| `no Chrome/Chromium/Edge found` | Install Chrome, or set `CHROME_PATH=/path/to/browser`. |

## Text sizing

Title and caption sizes come from the narrowest column, so a narrow panel does not get tiny text. Sizes stay between 16 and 30 px for titles.
