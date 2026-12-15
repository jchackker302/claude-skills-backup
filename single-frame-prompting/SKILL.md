---
name: single-frame-prompting
description: Turn a short bracket-plus-change request into ONE full still-image prompt, or a still plus a video prompt that animates that same frame when video is asked. Use when the user writes "/[base scene] change instructions", says "single frame prompting", "single frame prompt", "for video", "animate", or gives a scene in brackets and asks for an edit to it. Built for Ducon outdoor and landscape stills and clips (pavers, pergolas, furniture, planting). Prompts are pasted in full.
user-invocable: true
---

# Single Frame Prompting

Input: `/[Base scene in brackets]` followed by plain-language changes.
Output: ONE finished still-image prompt, pasted in full in a fenced code block. Nothing else.

Example input:
`/[Garden with the sofa under the tree]` Move it under the shade, build a proper seating area with Ducon paver, and link it to the patio with stepping stones.

## Step 1: Split the request (LAW 4)

Silently sort every part of the input into four slots:

| Slot | Source | Rule |
|---|---|---|
| BASE | text in [brackets] | Everything in it stays unless a CHANGE overrides it. |
| CHANGE | the words after the brackets | Each verb becomes one explicit edit. |
| LOCKED | everything in BASE not changed, plus the project's fixed rules | Hold all at once. |
| FORMAT | defaults below, or what the user states | One still, one prompt. |

Defaults when the user says nothing: 16:9 landscape, eye-level or 3/4 view, daylight, Dubai-style warm sun. Use 9:16 only if the user says reel, story or vertical.

If BASE is missing or empty, ask one question. Do not guess the base scene.

## Step 2: Turn vague changes into exact placement

Never pass a loose verb into the prompt. Convert each CHANGE to a position, size, material and light condition.

| User words | Exact prompt wording |
|---|---|
| "move it under the shade" | Sofa relocated under the tree canopy, centered on the shaded zone, back to the house, dappled light and shadow falling across the cushions. Tree stays where it is. |
| "build a proper seating area with Ducon paver" | Level paved seating zone in Ducon pavers, about 4 x 3 m, paver units 8 cm high with slight colour variation per unit, matte finish, joints slightly uneven in width, sofa and one armchair on the paving, low coffee table. |
| "link it to the patio with stepping stones" | Row of 4 to 5 Ducon stepping stones, same material and colour as the seating zone, set flush in the lawn, running in a gentle curve from the patio edge to the seating zone, about 60 cm stride between stones. |
| "make it nicer / modern / cosy" | Name the concrete items: materials, colours, planting, lighting. No mood words alone. |

Any CHANGE with no exact wording: choose the most plausible reading, state it in one line, and build it. Do not stop to ask.

## Step 3: Write the prompt

One paragraph, target format: final output, exact change, what stays, format.

Order inside the prompt:
1. Output: one photorealistic still image, single frame, no motion, no text overlay.
2. BASE scene, kept: the garden, tree, house, lighting and palette from the brackets.
3. CHANGE, each as an explicit placed item (from Step 2).
4. LOCKED: what must not change (tree species and position, house, plant palette, camera height).
5. Realism line (below).
6. FORMAT: aspect ratio, lens feel, time of day.

Use "tall portrait canvas, frames taller than wide" only for vertical outputs. Never use the words "cinematic", "widescreen", "landscape" or "film" in a prompt unless the user asks for them.

### Realism line (Ducon outdoor rule set, from anti-ai-look-outdoor-landscaping)
Include in every outdoor still:
- Pavers and stones show slight colour variation per unit, micro-dust in joints, edges with slight wear, joints with uneven width.
- Matte surfaces, only a faint sheen on sealed areas.
- Warm amber sunlight, cool blue sky fill in the shadows, soft shadow edges.
- Plants asymmetric, not evenly spaced; backlit leaves glow at their thin edges.
- Slight haze in the distance, subtle lens vignette.

### Negative block (append to every outdoor prompt)
`plastic, CGI, 3D render, too clean, uniform colour, perfect symmetry, mirror reflection, sterile, over-sharpened, no dust, equal spacing, perfect edges, flat lighting, text, watermark`

## Step 4: Check before sending (pass/fail)

- [ ] Every CHANGE from the input appears in the prompt as a placed, sized item. Any missing one is FAIL.
- [ ] Every BASE element still appears. Any dropped one is FAIL.
- [ ] Paver height written as 8 cm wherever pavers appear. Any other height is FAIL.
- [ ] No motion words, no camera move, no "cinematic" or "widescreen".
- [ ] No text in the image unless the user supplied exact copy.
- [ ] Realism line and negative block present for outdoor scenes.
- [ ] Exactly one prompt in the reply.

## Step 5: Output

Still only (default):
1. One line: the reading you took, only if a CHANGE needed interpretation.
2. The full prompt in one fenced code block.

No file links, no extra variants, no option lists, no closing remarks (OUTPUT SCOPE GATE). If the user asks for variants, write them only then.

## Video mode (input says "video", "animate", "clip", "reel", or asks for video too)

The still is the first frame of the clip. Write two prompts, each in its own code block, still first:
1. **Still prompt**: Step 3 as written.
2. **Video prompt**: animates that exact frame. Same locks, same objects, same light at frame 0.

Video prompt rules (Gemini Omni Flash: duration 3 to 15 s, default 10 s; 16:9 or 9:16; 720p default):
- Open with the frame: "Starting from the exact still: [one-line frame description]."
- Motion in time order: 0-3 s, 3-7 s, 7-10 s, up to the chosen duration. Only motion that is physically plausible: leaves move in the breeze, light patches drift across the cushions, a bird may cross if the user wants one. Nothing new appears, nothing is removed.
- Hold every item the still locked: sofa, pavers, stepping stones, tree, house, palette.
- Camera: default "static, locked camera, eye level". If the user asks for movement, one move only, eased in and out, stated as a start and end framing. No sudden zoom.
- Ends on a clean hold of the last 1 to 2 s so the clip can be cut.
- Duration: 10 s unless the user states one. Add "Keep everything else the same" when editing an existing clip.
- Run the Step 4 checklist on both prompts. Video prompts add: no camera move unless asked, no motion that changes the layout.

## Done when
- The prompt (or still plus video prompt) is pasted in full in the reply.
- Every CHANGE is placed and sized; every BASE element is kept.
- The checklist in Step 4 passes on every prompt delivered.
