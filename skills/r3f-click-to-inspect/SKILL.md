---
name: r3f-click-to-inspect
description: "Click a part of a React Three Fiber model to fly the camera to it and open a detail panel with real data, then return to the scroll story. Use for buildings, products or machines where users should 'click on a part and zoom on it to see it clearer with details'. Covers hit metadata from instanced meshes, focus pose from the hit point and side, camera blending against a scroll-driven path, a surface reticle, hover labels, scroll lock with Lenis, and exit by Escape/wheel/click-away."
---

# Click to inspect a part of a 3D model

Works on top of a scroll-driven camera (see `scroll-built-3d-story`) or orbit controls.

## Data flow

```
mesh handlers ──► PickProvider (context) ──► SceneApi { pick, hover, miss } ──► DOM (panel, tooltip)
                     │ focusRef (pose) ◄─────────────────────────────── close()
                     └ markerRef (reticle position/normal/mode)
```

- `SceneApi` is created once with `useMemo` and passed to a `memo`'d canvas component, so hover-state changes in the DOM never re-render the 3D tree.
- The focused pose lives in a ref (`focusRef.current = { pos, look } | null`) read by the camera rig every frame.

## Hit metadata

One hook gives each part its handlers:

```ts
function usePick(part: PartId, extra?: (e) => Partial<PartHit>) {
  const api = useContext(PickCtx);
  return useMemo(() => ({
    onClick: (e) => {
      if (!api.allowed() || !e.object.visible || e.delta > 6) return;  // ignore drags
      e.stopPropagation();
      const n = worldNormal(e), hit = makeHit(part, e.point, extra?.(e));
      api.select(hit, focusPose(hit, e.point, n), e.point.clone(), n);
    },
    onPointerMove: (e) => { if (!api.allowed() || !e.object.visible) return; e.stopPropagation(); api.hoverOn(key(e), makeHit(part, e.point, extra?.(e)), e.nativeEvent.clientX, e.nativeEvent.clientY, e.point, worldNormal(e)); },
    onPointerOut: (e) => api.hoverOff(key(e)),
  }), [api, part, extra]);
}
```

- `makeHit` derives semantic context from the world point: level from `y`, facade side from `x/z`, core vs wing. Per-instance type comes from `items[e.instanceId]` (e.g. window type F1/P1).
- Three's raycaster ignores `visible`; check `e.object.visible` yourself, and do not `stopPropagation` for hidden objects so the next hit gets the event.
- World normal of an instanced hit: `normalMatrix` of `instanceMatrix × matrixWorld`.
- Reset `instancedMesh.boundingSphere = null` whenever instance matrices change, or picks fail on instances that grew after the first raycast.
- Gate picking to the part of the story where the model is the subject (`allowed = () => p > 0.11 && p < 0.93`).

## Focus pose

```ts
const d = DIST[hit.part];                     // window 9 m, wall 26, roof 34 ...
if (normal.y > 0.6 || hit.part === "roof") pos = p + (0.25d, 0.8d, 0.6d);  // look down at flat parts
else {
  const h = facadeElement ? SIDE_NORMAL[hit.side] : horizontal(normal);  // rotated louvers have sideways normals
  pos = p + h*d + perp(h)*0.3d + up*0.2d;  pos.y = max(pos.y, 1.6);
}
look = p;
```

Using the facade side instead of the face normal for thin rotated elements keeps the camera outside the building.

## Camera blend

```ts
s.f = damp(s.f, focus.current ? 1 : 0, 3.2, dt);
const k = easeInOut(s.f);
camPos.lerpVectors(pathPos, lastFocus.pos, k);   // lastFocus keeps the pose while blending back
camLook.lerpVectors(pathLook, lastFocus.look, k);
```

## While inspecting

- Lock page scroll: `lenis.stop()` (or `overflow: hidden` without Lenis); `lenis.start()` on close and on unmount.
- Exit on Escape, on wheel/touch movement over the canvas (accumulate > 60 px, ignore events inside the panel so it can scroll), on `onPointerMissed`, and on the panel's "Retour" button. Focus the close button when the panel opens.
- Reticle: ring + dot meshes, `depthTest: false`, oriented with `lookAt(position + normal)`, pulsing in focus mode, static on hover. They have no handlers, so R3F does not raycast them.
- Hover label: a fixed DOM pill moved with `transform` from `clientX/Y` in the handler (no React state per move except the label text). Drop the hover whenever scroll progress changes, since the camera moved under the cursor.

## Panel content

Generate it from project data, per part: kicker (level, facade), title, 2-line description, facts with provenance marks, a layer stack for envelope parts (thickness, R, share of total R as a bar), the source drawing, and one action ("Modifier l'isolant", which closes and scrolls to the simulator section). Use live simulation output (e.g. max indoor temperature of the room behind a window) so the panel reflects the user's current settings.

## Verify

Playwright: scroll to a phase, `mouse.move` then check the hover label, `mouse.click`, wait 2.5 s, assert `[role=dialog] h2`, press Escape, assert the dialog is gone. Repeat at several points; a click should succeed every time the hover label shows.
