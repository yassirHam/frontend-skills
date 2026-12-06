---
name: design-reference-intake
description: "Turn the user's design references (reel videos, screen recordings, source PDFs, renders) into concrete, checkable design decisions before writing UI code. Use when a brief says 'make it look like this video', ships reference .mp4 files, or provides PDFs/plans/photos that must appear in the site. Covers frame extraction, PDF plan rasterising and cropping, and writing down what each reference actually shows."
---

# Design reference intake

Agents that skip this step produce a generic page and the user says "the design is bad, look at the video". Looking at the references is the first task, not an optional one.

## 1. Videos: extract frames and look at them

You cannot watch an .mp4. Extract frames and read them as images.

```bash
pip install opencv-python-headless
python scripts/extract_video_frames.py path/to/references 12 tmp_frames
```

Read at least 4 frames per video spread over its duration (start, 1/3, 2/3, end). Social reels have a caption band and a phone/laptop frame: ignore those and describe only the site on screen.

For each video, write one line per observation, as mechanics, not adjectives:

| Seen | Mechanic to build |
|---|---|
| wireframe object turns solid as the page scrolls | scroll-scrubbed progress drives ghost edges → solid mesh (see `scroll-built-3d-story`) |
| dark UI, thin left index of sections, small mono labels | phase rail with active line, low-contrast inactive items |
| big photo appears behind type at the end | finale: clip-path wipe from 3D to the real image |
| curved wall of cards | cylinder layout, not a grid |

Then state which observation is the signature move. Build that one first and best.

## 2. PDFs and plans: rasterise, then crop the parts you need

```python
import pymupdf  # pip install pymupdf
d = pymupdf.open("plan.pdf")
p = d[0]
p.get_pixmap(matrix=pymupdf.Matrix(0.3, 0.3)).save("preview.png")   # look first
print(p.get_text()[:300])                                           # sheet title, legends
for im in p.get_images():                                           # embedded renders/photos
    x = d.extract_image(im[0]); print(im[2], im[3], x["ext"])
```

- Architectural sheets often embed the perspective render as a raster image; extract it instead of re-rendering the page.
- Crop each drawing (floor plan, facade, site plan) into its own file at a known pixel size. Record the crop box and scale (px → metres) in a script so geometry can be traced from it later.
- A line drawing becomes a night-time "blueprint" texture by mapping darkness to alpha:
  `alpha = clip((1 - gray) * 1.6, 0, 1)`, colour = paper white. Save as PNG with transparency.
- A light site plan reads on a dark page with CSS `filter: invert(1) hue-rotate(180deg)` plus `mix-blend-mode: screen`.

## 3. Write the intake down

Before code, a short list in the task note:

- References seen (file → 1-line summary).
- Signature move and where it lives on the page.
- Real assets to use (render, plans, photos) and where each appears.
- Facts that must be visibly correct (areas, counts, units) and their source file.

## 4. Verify against the references after building

Screenshot your page at the same moments the reference shows (top, mid-scroll, end) with Playwright and compare side by side. If the reference's signature move is not visible in your screenshots, the work is not done.
