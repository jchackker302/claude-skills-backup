---
name: magnific-space-builder
description: Build SMALL node-based workflows (≤10 nodes) inside a Magnific/Freepik Space via Playwright, eyes-open and verified at every step. Spec-driven — write workflow.json FIRST. Trigger: "inject workflow", "build me a Space", "FREEPIK AGENTS build", "gawa ka ng workflow sa Space". For reels needing >10 shots, use CAR REELS METHOD 1 instead (no Space).
---

# Magnific Space Builder — Eyes-Open, Verified

**This skill was rewritten 2026-05-16 after a 41-node build failed catastrophically.**
The old method ("blind UI-event injection, no screenshots, 5 tool calls any size")
produced contaminated canvases every single time. Read the AUDIT below before doing
anything.

---

## THE AUDIT — why the old method failed (do not repeat)

The old skill drove the canvas BLIND with simulated keypresses. Three rules were the
disease:

1. **Keyboard node-creation (`n` key).** Magnific's canvas has single-key shortcuts:
   `n` = node picker, `s` = sticky note, `c` = comment, etc. Playwright cannot know
   where keyboard focus is. Every stray keystroke — every letter of a typed prompt
   that lands when focus is not in a text field — becomes a node-creation event.
   This created sticky-notes, stickers, comments as JUNK NODES.
2. **"No screenshots between primitives."** The skill ran blind. Junk accumulated
   unseen. By the time `flow.nodes` was read, 55 nodes existed when 41 were wanted.
3. **"5 tool calls any size."** 41 nodes forced into one unsupervised loop. No
   checkpoints. Drift ran for 41 iterations before detection.
4. **Self-correcting delete loops made it WORSE.** They "fixed" junk by pressing
   more keys → more junk. Net-negative (55 → 47, not 55 → 41).

**Verdict:** a large graph cannot be built reliably by blind UI automation on this
canvas. There is NO non-UI injection path (`flow.addNodes()` vanishes on reload;
Liveblocks WS is read-only; no REST node-create endpoint; no import).

---

## HARD RULES (non-negotiable)

1. **≤10 nodes per space.** Refuse anything bigger. A bigger reel = CAR REELS
   METHOD 1 (plain Image Generator + Video Generator pages, no Space). Tell Jayson.
2. **Eyes open.** Screenshot + `flow.nodes` read AFTER EVERY node creation. Never
   proceed to the next step without seeing the result.
3. **Never press `n`.** Never use a single-key canvas shortcut. Node creation =
   click the on-screen Add / "+" toolbar button via a Playwright locator, then pick
   the type from the menu via locator text. A stray locator click cannot make junk;
   a stray `n` can.
4. **Never `type()` blind.** Before ANY `keyboard.type()`, assert
   `document.activeElement` is the intended contenteditable / input. If not focused
   → abort the step, screenshot, STOP. Never type hoping focus is right.
5. **Fail-stop, not fail-continue.** On ANY unexpected node-count delta → STOP,
   screenshot, report to Jayson. Delete NOTHING automatically. Auto-delete =
   keystrokes = more junk.
6. **Short locator timeouts.** Every `locator` action gets `{ timeout: 4000 }`. On
   timeout → screenshot + STOP. Never leave a 30s locator hanging — that is what
   navigated the page away last time.
7. **Checkpoint per phase.** After each phase: read + screenshot + confirm vs spec.
   Drift → STOP.
8. **JS = READ + viewport only.** `flow.nodes` / `flow.edges` reads and
   `flow.fitView()` / `flow.setViewport()` are safe. Mutation does not sync.

---

## STEP 0 — BEFORE EVERY RUN

1. Read `learnings.jsonl` (same folder). Obey every non-superseded entry.
2. Confirm the spec is ≤10 nodes. If not → STOP, recommend CAR REELS METHOD 1.
3. Write `workflow.json` FIRST. Browser opens AFTER the spec is complete.
4. On ANY failure → STOP, screenshot, report. Do not thrash. Do not auto-correct.
5. After build → append findings to `learnings.jsonl`.

---

## [1] SPEC — write workflow.json first

When used inside the FREEPIK AGENTS pipeline: save as
`~/.claude/freepik-agents/builds/{job-id}-workflow.json` (read job-id from
`~/.claude/freepik-agents/state.md` first).
When used standalone: save as `~/.claude/skills/magnific-space-builder/workflow.json`.
The JSON structure below is the schema — not a live spec path.

```json
{
  "meta": { "space": "Space name", "description": "One-line description" },
  "nodes": [
    { "key": "n00", "type": "image-generator", "name": "00 · Master Reference",
      "prompt": "Full prompt text", "aspect": "16:9" },
    { "key": "n01", "type": "image-generator", "name": "01 · Scene 1",
      "prompt": "Full prompt text", "aspect": "16:9" },
    { "key": "n02", "type": "video-generator", "name": "02 · Video 1",
      "prompt": "Camera-movement text" }
  ],
  "edges": [
    { "from": "n00", "fromHandle": "output", "to": "n01", "toHandle": "reference" },
    { "from": "n01", "fromHandle": "output", "to": "n02", "toHandle": "first-frame" }
  ]
}
```

| Field | Required | Notes |
|---|---|---|
| `key` | yes | Unique spec ID (not the Magnific node ID) |
| `type` | yes | See NODE-TYPE MAP |
| `name` | yes | `NN · Role Name` format. No "Untitled". |
| `prompt` | no | Full text for nodes that take a prompt |
| `aspect` | no | image-gen only. Default `16:9`. |
| `edges` | yes | Every connection, explicit. `fromHandle`→`toHandle`. |

---

## [2] READ — current canvas state

```js
const app = document.querySelector('[data-v-app]').__vue_app__;
const flow = [...app.config.globalProperties.$vueFlowStorage.flows.values()][0];
const nodes = flow.nodes.value || flow.nodes;
const edges = flow.edges.value || flow.edges;
flow.fitView({ padding: 0.1 }); // safe, view-only
```

If the canvas is not empty at the start of a build → STOP, report, ask Jayson
whether to nuke. Never silently build on top of existing nodes.

---

## [3] BUILD — one verified step at a time

**Each node is its own checkpoint.** Create one node → screenshot → read
`flow.nodes` → confirm count went up by exactly 1 and no junk type appeared →
only then continue. If the count is wrong → STOP.

### Node creation — toolbar button, NOT the `n` key

```js
// 1. Open the Add menu via the on-screen toolbar button (locator, 4s timeout).
const addBtn = page.locator('button[aria-label*="Add" i], button[title*="Add" i]').first();
await addBtn.click({ timeout: 4000 });
await page.waitForTimeout(600);

// 2. Pick the node type from the menu by visible text (locator, 4s timeout).
await page.locator('[role="menuitem"], li, button')
  .filter({ hasText: 'Image Generator' }).first()
  .click({ timeout: 4000 });
await page.waitForTimeout(1800);

// 3. VERIFY: read flow.nodes, confirm +1 node, confirm its type. Screenshot.
//    Wrong count or unexpected type → STOP.
```

If the Add button selector does not resolve in 4s → screenshot, STOP, report. Do
NOT fall back to the `n` key.

### Setting a prompt — focus-checked typing

```js
// 1. Center viewport on the target node (view-only, safe).
// 2. Click the node's [contenteditable] field via its bounding box.
// 3. ASSERT focus before typing:
const focused = await page.evaluate(({ nid }) => {
  const el = document.querySelector(`.vue-flow__node[data-id="${nid}"] [contenteditable]`);
  return document.activeElement === el;
}, { nid: nodeId });
if (!focused) { /* screenshot + STOP — do not type */ }
// 4. Only if focused: Control+a, then type the prompt.
// 5. VERIFY: read boardElement.data.prompt length > 0. Screenshot.
```

### Renaming a node

`page.mouse.dblclick` is dead (vue-flow__pane overlay intercepts). Use
`dispatchEvent` on the title span:

```js
span.dispatchEvent(new MouseEvent('dblclick',
  { bubbles: true, cancelable: true, clientX, clientY }));
// input appears ~800ms later; assert document.activeElement is that input
// before typing the name.
```

### Edges — explicit wiring

For each `edges[]` entry: center viewport so both nodes are visible → find the
source OUTPUT handle and target INPUT handle by `data-handleid` → drag source→target
→ read `flow.edges`, confirm exactly +1 edge with the right endpoints. Wrong → STOP.

Do NOT rely on drag-create auto-wiring. It connects to "whatever input is nearby"
and produced the 152-edge disaster. Create nodes UNCONNECTED, then wire explicitly.

---

## [4] LAYOUT

```js
await page.evaluate(() => {
  const app = document.querySelector('[data-v-app]').__vue_app__;
  const flow = [...app.config.globalProperties.$vueFlowStorage.flows.values()][0];
  flow.fitView({ padding: 0.15 });
});
```

UI Flow-layout is optional and fragile. If used: `Ctrl+A` to select, then click the
layout menu via locator with a 4s timeout. On timeout → screenshot + STOP, leave the
graph as-is. A working un-laid-out graph beats a navigated-away page.

---

## [5] VERIFY

```js
const liveNodes = flow.nodes.value || flow.nodes;
const liveEdges = flow.edges.value || flow.edges;
// Compare counts, names, edge endpoints vs spec. All must match.
// Confirm no sticky-note / stickers / comment nodes exist.
```

All match + zero junk = build complete. One final screenshot.

---

## MODELS — no fixing needed

`imagen-nano-banana-2` and Kling 2.5 (`mode:"25"`) are `cost.isUnlimited:true` =
FREE. Toolbar-created nodes inherit the default models. Never run a model-fix loop.

---

## FAILURE HANDLING

Any step misbehaves → STOP → screenshot → report to Jayson with the failing step,
the symptom, and the current `flow.nodes` count. Do NOT auto-correct. Do NOT thrash.
Do NOT dispatch a troubleshooter to "fix the script in a loop" — that pattern is
what produced 50 learnings entries of symptom-patches.

---

## NODE REFERENCE

### image-generator
handles: IN `reference`, `prompt` ; OUT `output` — model `imagen-nano-banana-2` (free)

### video-generator (Kling 2.5)
handles: IN `first-frame`(image), `prompt`(text) ; OUT `output`, `start-frame`,
`end-frame`, `audio-output`. NO `references` handle — identity lock = `first-frame`.
model: Kling 2.5 `mode:"25"` (free)

### list / prompt-generator / panel / video-combiner
Multi-input. Only build these if the spec genuinely needs them AND total ≤10 nodes.

---

## NODE-TYPE MAP — menu label per spec `type`

| spec `type` | menu label |
|---|---|
| `image-generator` | Image Generator |
| `video-generator` | Video Generator |
| `text` | Text |
| `prompt-generator` | Assistant |
| `list` | List |
| `video-combiner` | Video Combiner |
| `panel` | Group |

Unknown type → STOP, do not guess.

---

## LOCKED RULES (Jayson)

- Image = Nano Banana 2, Video = Kling 2.5. Both free. Never paid.
- Every node has a name — `NN · Role Name`. No "Untitled".
- Never trigger paid generation. Building a graph ≠ running it.
- ≤10 nodes per space. Bigger = CAR REELS METHOD 1, not a Space.
- Eyes open: screenshot + verify after every node. Fail-stop, never thrash.
