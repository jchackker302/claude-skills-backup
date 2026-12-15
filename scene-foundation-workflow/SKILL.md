---
name: scene-foundation-workflow
description: Build the world/location FIRST, before adding any character, to keep AI-generated film/music-video scenes consistent across angles, rooms, and time of day. Use whenever generating a multi-shot AI film, drama, or music video location (a house, a set, an environment) that needs to hold together across many different shots — not just a single hero image. Trigger phrases -- "generate another angle and everything changes", "scene consistency", "location keeps changing between shots", "build the set/location first", "foundation shots".
---

# Scene Foundation Workflow

Reverse-engineered from a filmmaker's tutorial on solving AI-generated scene inconsistency (Danny, AI filmmaker, Higgsfield/Nano Banana/Seedream 4.0 workflow). Source: transcript walkthrough building an AI horror film location.

## The core insight

Character consistency is a solved problem (reference sheets, locked Subject blocks). **Location consistency is not**, if you generate a character shot first and then ask for "another angle" — the model has no data for what's off-frame, so it invents new walls, doors, and furniture instead of extending the real ones. Anchor the world before you populate it, not after.

**Fix:** generate the environment first, from every angle and room you will need, with NO character in it. Only once the world exists as a locked set of reference images do you insert a character into those already-generated plates. This gives the image model real pixels to extend from instead of guessing what's behind the camera.

## The workflow (in order)

### 1. Foundational image
Generate one image of the location's defining exterior view (e.g. house front). This is the anchor everything else branches from.

### 2. Branch outward from the anchor, one room/side at a time
Feed the foundational image (not a text description) back into the model with a prompt for the next adjacent view:
- Front → back exterior (same prompt-and-reference pattern)
- Front/back exterior → first interior room (state which exterior view it's "looking back toward," e.g. "inside the house, looking back at the sliding door seen in the back exterior")
- That room → next connected room (hallway, bedroom, bathroom) using "reverse the shot" prompts to walk backward through doorways
- Empty rooms → ask the model to add furniture into the same generated room if it reads as too bare

Each new shot is generated FROM the previous shot's image, not from scratch — this is what keeps windows, doors, and layout aligned.

### 3. Continuity check between exterior and interior
Cross-check every opening (door, window) that appears in both an exterior shot and its matching interior shot. Mismatches happen easily (e.g. an interior shows a window that doesn't exist on the matching exterior plate). When one is caught:
- Use the more literal/precise edit model for structural fixes (in this workflow, Seedream/"Cream" model) rather than the more generative one (Nano Banana) — it follows "remove this window" / "remove this door" instructions more literally instead of improvising a replacement feature.
- Expect 2-3 edit passes to fully resolve one mismatch; if a fix introduces a new inconsistency, feed that result back in for another correction rather than starting over.

### 4. New angles of already-locked rooms
Once every room/exterior side has one locked reference image, generate NEW camera angles of those SAME rooms by feeding the existing room image back in with an angle prompt (aerial, overhead, low angle, etc.) — never generate a new angle from a blank prompt. The room reference is what keeps the new angle's layout, wall colors, and furniture identical.

### 5. Time-of-day variants
Feed each locked room/exterior image back in asking for a different time of day (afternoon, night). Note a real model-behavior gap: a purely generative model may render "night" as merely darker daytime lighting rather than true midnight; if that happens, switch to the more literal edit model and ask again — it tends to commit harder to the actual lighting change. Once you have day/afternoon/night versions of every locked shot, you can progress story time naturally without any location drifting.

### 6. Organize before it gets away from you
The number of reference images multiplies fast (every room × every angle × every time of day). Use a visual board/workspace tool (drag-and-drop images with notes) as a running digital storyboard — don't rely on scrolling through a flat generation history.

### 7. Only now, insert the character
With the full location set locked:
1. Generate the character on a plain/white background first (base reference).
2. Generate wardrobe/outfit variants of that same character (for different scenes/temperature/mood) using the base reference.
3. Combine ONE locked room image + ONE character/outfit image in a single prompt to place the character inside that already-consistent environment.
4. From that combined shot, you can now push further edits that stay consistent because the environment is already locked: turn a visible TV/lamp on, shift to nighttime, or change the camera angle — each edit inherits the location's established consistency instead of re-rolling it.

## Why this ordering matters (the mechanism)

Generating "character first, then ask for another angle" gives the model only the character as anchor data — everything outside the character's silhouette is unconstrained and gets re-imagined per generation. Generating "location first, fully mapped, then insert character" gives the model a real, already-rendered set of walls/furniture/light as anchor data for every subsequent shot — the character becomes the only new variable per generation instead of the whole scene.

## Practical notes
- Two-model split observed in the source workflow: a more generative/creative model for first-pass generation and natural progressions (new angle, new time of day, adding a character) vs. a more literal/edit-precise model for corrective fixes (removing/adding a specific feature, committing hard to a lighting change). If your tool offers both a "generate" and an "edit" mode/model, default to generate for expansion and switch to edit for surgical fixes.
- Budget for the foundation phase being slow — mapping every room/angle/time-of-day of one location is the expensive part. Once it's done, inserting characters and generating new combination shots is fast because the model is now extending locked data, not guessing.
- This complements, not replaces, character-consistency practice (reference sheets, locked Subject blocks) — see `proper_reference_sheet_rule` memory and `cinematic-director`/`first-frame-cinematography` skills for that side. Scene Foundation solves the other half: the world the character stands in.
