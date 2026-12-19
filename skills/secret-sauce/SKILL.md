---
name: secret-sauce
description: "Design and verify immersive WebGL product stories where an interactive brand object, typography, light, and evidence share a scene. Use for reference-led landing pages, cinematic Three.js reveals, or galleries that must explain a product without opening its dashboard. Skip routine dashboard styling and literal construction sequences."
---

# Secret Sauce

Give visitors something worth touching and a reason to keep following it. They should be able to explain the product and one consequential decision before leaving the page.

## Study motion before choosing a look

When a live reference is provided, inspect it at the requested viewport. Capture the opening, the settled composition, pointer response, first scroll, midpoint and destination. For supplied video, use the sibling design-reference-intake skill if available. If recording fails, say which states you saw.

Write down what physically changes between frames. Check which layers occlude the letters, what the material reflects, whether the background has depth, and how the next scene enters. Translate those relationships into original geometry and behavior for this brand. Keep approved design choices intact. Treat the user’s scope, including desktop-only work, as intentional.

## Make the story work with the app closed

1. Pick a concrete subject from the product's own inputs. Follow it through a decision. A single order, recording or sensor reading is easier to track than a tour of feature names.
2. Give each chapter a question, an observable change and a consequence. Put the answer in the scene and its caption. Keep the primary explanation visible without clicks, hover, audio or login.
3. Check evidence against the underlying data. Distinguish sample observations, model outputs, simulations and proposed actions. Use the correct denominator, time span and comparison baseline. If the scope shifts from one item to a population, say so. Avoid invented precision and label illustrative graphics.
4. Draw the mechanism. Route events in timestamp order, place a forecast against its deadline, or compare scenarios on one scale. Keep identifiers, units and color roles stable. When a label changes, change the geometry with it.
5. Keep chapter navigation local. Side panels can advance the story, and the central panel can reveal a detail or simply remain still. Reserve navigation away from the scene for an explicit destination.

## Build one coherent space

Start with a readable silhouette and a recognizable material. Give typography a spatial role. For a glass object, render the actual lettering and environment into the refracted texture. For an opaque object, use cast shadows, rim light or occlusion to connect the layers. See [Rendering and input](references/stage.md) when implementing a real-time hero or a staged gallery.

Let a single timeline drive object rotation, camera, light, gallery and caption. Budget a readable pause at each destination. Stage the entrance once, then let user input take priority. Preserve browser zoom and shortcuts. Provide keyboard equivalents, meaningful static content, and a reset for direct manipulation. Sound starts off.

## Judge the running page

- Record a short pass through the actual implementation. Compare the same moments and viewport as the reference. Inspect intermediate frames as well as resting frames. Look for missing depth, false reflections, illegible type, jumps and dead time.
- Use a small physical wheel tick, a trackpad burst, reverse scroll, chapter links and keyboard arrows. Assert the expected chapter after each. Confirm that clicking an illustration never unexpectedly launches the app.
- Test with reduced motion and WebGL disabled. Keep the story available in the DOM. Re-enter the route and verify that only one animation loop and one set of listeners remain.
- Check the production build and report the preview, measured limitations, and what still needs device testing. A fixed-step recording shows choreography. Measure frame rate independently on the target hardware.
