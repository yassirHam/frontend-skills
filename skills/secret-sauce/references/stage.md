# Rendering and input

## A coherent optical pass

Use this technique when text or projected media must remain legible through a moving object.

1. Render the backdrop and the actual wordmark into a separate color target. Size it in drawing-buffer pixels. Wait for the intended font, measure glyph bounds, and refresh the texture after font loading. Preserve a readable HTML heading.
2. Draw the target to the screen, then render the bevelled foreground mesh while sampling that target. Never read and write the same attachment simultaneously. Use one color-space conversion at output. A second conversion washes out the blacks.
3. In view space, compute the refraction vector from the normalized normal and eye. Sample a small, aspect-corrected offset. A little channel separation at grazing edges suggests dispersion. Fine bevels catch narrow highlights. Broad faces need dark reflections too.
4. A panoramic screen can be procedural. Map rays onto a cylinder with angular horizontal coordinates and perspective-compressed height. Separate broad illumination from panel seams, then fade subpixel detail with derivatives. Test at the actual device pixel ratio.
5. Move the pointer across the whole silhouette. Reflections should travel across the surface while the environment remains stable. For a drag control, capture the pointer, release on cancellation, and keep manual rotation separate from idle motion so reset is repeatable.

A screen-space approximation cannot reveal off-screen scenery. Keep offsets bounded, inspect grazing views, and use a separate environment map if those views are important.

## Use the same camera for the gallery

Place planes on a shallow arc with a hint of the next chapter visible. Project the corners at the maximum pointer tilt. Reserve clear space for captions, including the tallest translated line. For a frontal plane at distance d, the available height is 2 × d × tan(vertical FOV / 2). Multiply that by the fraction of the viewport allocated to art, then use the art aspect ratio to obtain the width.

Keep the meaning in data. For a comparison bar, its length is available width × value / shared maximum. For a deadline marker, its horizontal position is elapsed time / total axis span. Reuse the same scale and source for text, marks and accessible summaries. Use moving light along the route to communicate direction. A decorative scan across every chart can imply a false live feed.

## Avoid two competing controllers

Let scroll position be the source of truth. Read progress continuously and update the DOM on chapter changes. Use time-correct damping for continuous effects.

```ts
const ease = reduced ? 1 : 1 - Math.exp(-9 * Math.min(dtSeconds, 0.075))
shown += (target - shown) * ease
```

If native snapping sends small wheel ticks back to the same scene, test a scoped gesture accumulator. Normalize line and page deltas, distinguish momentum from a fresh gesture, and release scrolling at the boundaries of embedded sections. Keep modifier keys, form controls and horizontal gestures intact. Route keyboard and panel controls through the same chapter selection function.

Use a capped drawing buffer. Defer heavy gallery work until after the first frame and avoid synchronous work on first input. Suspend idle rendering on hidden tabs. On unmount, cancel animation, disconnect observers and dispose targets, geometries, materials, textures and audio. In reduced motion mode redraw on changes, including resize, asset load and user input.
Use the displayed value for both captions and highlights. For equally spaced scenes, set the active index to `Math.round(shown)` only when it changes. Use the target for input destinations. On a rapid reversal, verify that each caption still describes the visible subject. With WebGL unavailable, derive the index from native scroll instead.

## Turn a gallery panel into a short film

Choose a time-based demonstration when the important fact is a change. Keep its controls outside the moving surface so the text and buttons stay sharp under perspective.

- Write a deterministic drawing function of source data and normalized time. Scrubbing backward must reconstruct the same frame. Use a stable random seed for decorative strands. Separate measured endpoints from interpolated movement. Show a scan or an order in flight during a transition and reveal the actual value on arrival.
- Let the viewer see the problem before the intervention. For a forecast, reveal the estimate before the recorded outcome. For a queue, keep the old and new rules on one scale. For a proposed policy, distinguish alternate branches from events that actually happened.
- For fixed data, render the timeline to a seekable MP4 with frequent keyframes. Use the same drawing function for the resting frames. For changing data, render to a canvas texture and upload only changed frames.
- Use one muted, inline video element for the active panel. Map its VideoTexture in sRGB to the selected surface. Keep a still on the neighbors. Switch after current frame data is ready and stop the previous clip on chapter change. Do not compound color conversion or sample the last clip under a new title.
- Use the media clock for progress. Let playback finish on a readable result. Expose pause, replay and keyboard-accessible seeking. Pause on tab hide and only resume if previously playing. With reduced motion, start on the result and allow deliberate playback. Show the video directly if WebGL is unavailable.
- Test a cold load, a mid-clip seek, replay from the end, skipping two chapters, reversing during transition, and navigating away while rendering. Stop animation before accessing detached DOM nodes. Release the media source, textures, listeners and callbacks on exit.
