---
name: scroll-built-3d-story
description: "Scroll-scrubbed 3D story where an object is built piece by piece from its real plans (site plan → drawing on the ground → slab → structure → walls → openings → roof → finish), ending on the real photo or render. Use for construction, architecture, product assembly or 'watch it come together' landing pages with React Three Fiber + GSAP ScrollTrigger + Lenis. Covers phase timing, camera spline, ghost-to-solid elements, instanced stagger, HUD framing so panels never hide the subject, and the photo handoff."
---

# Scroll-built 3D story

Reference feel: as the user scrolls, an unfinished wireframe object finishes itself, and the camera moves around it. Scroll only drives time. Everything below is one pinned section.

## Architecture

```
<section style="height: 1100vh">            // scroll track
  <div class="sticky top-0 h-dvh">          // stage
    <Canvas frameloop={visible ? "always" : "never"}>  // 3D, reads progressRef
    <img site plan>   <div render wipe>      // DOM layers driven by the same progress
    <HUD pointer-events-none> rail, %, panel // only controls get pointer-events-auto
```

- One `ScrollTrigger.create({ trigger, start: "top top", end: "bottom bottom", onUpdate })` writes `progress.current` (a ref, not state). The canvas reads the ref in `useFrame`; DOM layers are painted imperatively in `onUpdate`. React state changes only when the phase index changes.
- Lenis drives the GSAP ticker: `lenis.on("scroll", ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0)`. Skip Lenis under `prefers-reduced-motion`.
- `IntersectionObserver` on the track sets `frameloop="never"` once the story is off screen.

## Phases

Define phases as data `{ id, name, title, body, facts[], doc, start, end }` with `start/end` in 0..1. Every visual element derives its own local progress from the global one:

```ts
const seg = (p, a, b) => clamp01((p - a) / (b - a));
const stagger = (t, k, spread = 0.6) => clamp01((t - k * spread) / (1 - spread)); // k = 0..1 order key
```

Typical timeline for a building: site plan zoom 0–0.10 · plan drawn on ground 0.06–0.20 · slab 0.20–0.30 · columns + floors per level 0.30–0.46 · walls 0.46–0.58 (brick colour, then render colour) · openings 0.58–0.68 · roof layers 0.68–0.78 · shading/louvers 0.78–0.88 · dusk → day, landscaping 0.84–0.95 · wipe to real render 0.935–0.99.

Facts in each phase panel come from the project data and carry a provenance mark (given / computed / assumed).

## Geometry from real plans

- Crop the plan PNG at a known scale (e.g. 1 px = 0.05 m), trace the footprint as rounded rectangles in metres, centre at the image centre. The same plan image lies on the ground at that scale, so the extrusion lands exactly on its drawing.
- Extrude floor plates with `ExtrudeGeometry` and rotate `-PI/2` on X.
- **three r175 gotcha:** `ExtrudeGeometry` with `bevelEnabled: false` produced no cap faces (open shells, slabs looked hollow). Use a zero bevel: `{ bevelEnabled: true, bevelThickness: 0, bevelSize: 0, bevelOffset: 0, bevelSegments: 1 }`. Verify by counting normals with `y > 0.9`.
- Repeated parts (columns, windows, louvers, panels, trees) are one `InstancedMesh` each. Placement data carries `order` (0..1 along the building) and `level`, which drive the stagger.

## Ghost → solid

```tsx
const g = easeOut(seg(p, ghostA, ghostB)), s = easeOut(seg(p, solidA, solidB));
lines.material.opacity = g * (1 - s * 0.85);  // EdgesGeometry outline appears first
mesh.visible = s > 0.001; mesh.scale.y = Math.max(0.001, s); // then the solid rises
```

Instances: write matrices only when progress changed (`if (Math.abs(p - last) < 1e-5) return`), set `mesh.visible = any`, and after updating set `mesh.boundingSphere = null` so raycasts are not culled by a sphere computed when every instance was scaled to zero.

## Camera

- Keyframes `{ p, pos, look }`, two `CatmullRomCurve3` ("centripetal"), evaluate at `u = (i + easeInOut(local)) / (n - 1)` so each segment eases between its own keys.
- Damp progress (`THREE.MathUtils.damp(s.p, progress, 6, dt)`) for weight.
- Pointer parallax only in the opening. Once parts are clickable it must be off, or the object moves under a still cursor and hover/click targets drift.

## Keep the HUD off the subject

A side panel over a full-bleed canvas hides part of the object. Shift the projection instead of moving the camera:

```ts
const desk = size.width >= 768, hud = p > 0.05 && p < 0.94;
s.sx = damp(s.sx, hud && desk ? size.width * 0.09 : 0, 4, dt);   // pushes the subject left of the panel
s.sy = damp(s.sy, hud && !desk ? size.height * 0.17 : 0, 4, dt);  // pushes it up above a bottom sheet
s.zoom = damp(s.zoom, hud ? 0.85 : 1, 4, dt);                      // a little more room
cam.setViewOffset(w, h, s.sx, s.sy, w, h); cam.zoom = s.zoom; cam.updateProjectionMatrix();
```

Also: keep the phase panel short (title + 3 facts), body text hidden on mobile, plan thumbnail behind a "Voir la planche" toggle, and a collapse button. The HUD container is `pointer-events-none` so the canvas stays clickable around it.

## Opening and finale with real images

- Opening: the real site plan as an `<img>` above the canvas, `transform: translate(...) scale(1 → 6)` toward the building's pixel position, fading out as the 3D plan takes over at the same spot.
- Finale: the real render in a div with `clip-path: inset(0 X% 0 0)` wiping left to right, a 1 px light edge following the wipe, a slight `scale(1.08 → 1)` on the image, then one closing line of display type.
- Day comes up just before the wipe (sky and fog colour lerp, sun intensity 0 → 2.8, environment intensity up) so the model's light matches the photo.

## Verify

Screenshot at ~13 progress points (Playwright, `--use-angle=swiftshader`), plus mobile 390×844. Check: each phase shows a visible change, nothing important is behind the panel, the last 3D frame resembles the render it wipes to.

See `references/checklist.md`.
