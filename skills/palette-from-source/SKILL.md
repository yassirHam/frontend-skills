---
name: palette-from-source
description: "Build a site palette from the subject's own imagery (architect render, product photo, brand asset) and snap it to tested Radix Colors steps, instead of picking a default accent. Use when the user rejects a palette, asks for colours 'from a GitHub repo that helps choose a palette', or when a project has a hero image whose colours the UI should belong to."
---

# Palette from the source image

A palette chosen "by taste" drifts to the usual defaults (near-black + one acid accent, cream + terracotta). A palette sampled from the subject belongs to it. Radix Colors (`github.com/radix-ui/colors`, npm `@radix-ui/colors`) then gives each sampled hue a 12-step scale with known contrast behaviour.

## Procedure

1. Pick the most characteristic image of the subject (the render of the building, the product shot).
2. Sample it:

   ```bash
   npm i -D @radix-ui/colors
   pip install opencv-python-headless pillow numpy
   python scripts/palette_from_image.py public/hero.webp --k 10
   ```

   Output: each k-means cluster, its pixel share, and the two nearest Radix steps.

3. Assign roles from the clusters, not from habit:

   | Role | Take from | Example (residence render) |
   |---|---|---|
   | page background | darkest large cluster, mapped to a Radix *dark* step 1–2 | foliage shadow `#151d11` → `lime-dark-1 #11130c` |
   | surfaces / rules | same family, steps 2, 3, 6, 7 | `olive-dark` 3, 6, 7 |
   | body text / muted text | the light neutral cluster → step 12 / 11 / 9 | concrete → `olive-dark-11 #afb5ad` |
   | primary accent | the material that defines the subject | timber louvers `#bba37d` → `gold-dark-10/11` |
   | secondary accent | a small but distinct cluster | running track `#337a9d` → `sky-dark-8/11` |
   | semantic (heat, alert) | a Radix scale close to the subject's warm tone | `tomato-dark-10/11` |

4. Write the tokens once (Tailwind v4 `@theme`, or CSS variables) with a comment naming the sampled colour and the Radix step, and keep the script in the repo so the choice is reproducible.

5. Charts use the same tokens. Give each quantity one hue for the whole site (heating = tomato, cooling = sky, sun = gold) and never reuse a hue for a different quantity.

## Checks

- Text on background: step 12 on step 1–2 and step 11 on step 1–2 both pass WCAG AA in Radix dark scales; step 9 is for large text or decoration only.
- Do not let the accent become a background fill for large areas; use it for the active state, the primary button and one data series.
- Look at a screenshot next to the source image. They should feel like the same place.
