# Scroll-built story checklist

- [ ] References looked at (frames extracted), signature move named.
- [ ] Real assets used: site plan, floor plan(s), facade, render. Each appears at a phase where it explains something.
- [ ] Footprint traced in metres from a plan crop with a recorded px→m scale; plan texture sits under the extrusion at the same scale.
- [ ] Extruded solids have caps (zero-bevel workaround on three r175).
- [ ] One ScrollTrigger, progress in a ref; no React state per scroll frame.
- [ ] Canvas `frameloop="never"` off screen; DPR capped (`dpr={[1, 1.75]}`).
- [ ] Every phase has a visible change in the first 30 % of its range.
- [ ] Phase panel facts come from project data, with provenance marks.
- [ ] Subject framed clear of the HUD with `setViewOffset` (desktop: left of the panel; mobile: above the bottom sheet).
- [ ] Parallax off while parts are clickable.
- [ ] Finale wipe to the real render; daylight before the wipe.
- [ ] `prefers-reduced-motion`: no Lenis, panel transitions instant.
- [ ] Desktop and mobile screenshots at each phase reviewed.
