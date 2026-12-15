---
name: after-effects-controller
description: Claude takes full direct control of Adobe After Effects 2024 — builds comps, layers, text, shapes, effects, keyframes, expressions, masks, cameras, precomps, and renders frames. Translates any AE instruction into ExtendScript and runs it inside the live AE instance via the ae-control.ps1 bridge. No CEP panel, no signing, no API credits. Claude IS the brain. Includes a battle-tested keyframe/ease helper, a verified effect matchName table, and a failure catalog from live probing.
trigger: auto — activates whenever the user gives an After Effects instruction in this session
---

# After Effects Controller — Mastery Skill

Claude controls Adobe After Effects 2024 end to end. This skill is the accumulated
mastery: every rule below was verified live against Jayson's actual AE install on
2026-05-19, not guessed from docs.

---

## 1. Architecture

```
User → Claude → generate JSX body → ae-control.ps1 → AfterFX.exe -r → After Effects
                                          ↓
                       AE writes ae_result.json ← Claude reads it back
```

No HTTP server, no extension panel, no signing. The PowerShell launcher wraps the
JSX body in a try/catch + undo group, runs it in the **already-open** AE via
`AfterFX.exe -r`, waits for a result file, returns it as JSON.

- Launcher: `C:\Users\jayso\.claude\scripts\ae-control.ps1`
- AE exe:   `C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\AfterFX.exe`
- Verified env: **After Effects 24.0.1x2**, 455 fonts installed.

---

## 2. Push Command

Run via the **PowerShell tool**. Never ask the user to run it.

Short one-liners:
```powershell
& "C:\Users\jayso\.claude\scripts\ae-control.ps1" -Jsx '<extendscript>'
```

Anything non-trivial — write the JSX to a temp file first, then:
```powershell
& "C:\Users\jayso\.claude\scripts\ae-control.ps1" -JsxFile "C:\Users\jayso\AppData\Local\Temp\ae_body.jsx"
```

Heavy scripts (many effects, font enumeration, render): pass `-TimeoutSec 180`.
Default is 90s.

Returns: `{"status":"ok|error","error":"<msg | line N>","data":<json|null>}`

**Always prefer -JsxFile for real work.** Inline single-quote escaping in PowerShell
is error-prone. Write the body with the Write tool, then run -JsxFile.

---

## 3. The JSX Wrapper Contract

Your body runs INSIDE a wrapper that already provides:
- `app.beginUndoGroup("Claude AE Control")` / `app.endUndoGroup()` — one undo step per run
- `try/catch` — JS errors are caught and returned in `"error"` with the line number
- three pre-declared vars: `__status`, `__error`, `__data` — **never redeclare them**

To return data to Claude, assign `__data` a **JSON-formatted string** you build
manually (ExtendScript has no dependable `JSON.stringify`):
```javascript
__data = '{"comp":"' + comp.name + '","dur":' + comp.duration + '}';
```
Escape any user strings — no raw double-quotes or newlines inside returned values.

One logical request = one call = one undo step.

---

## 4. Verified Environment Facts (probed live)

| Fact | Value |
|------|-------|
| AE version | 24.0.1x2 |
| `saveFrameToPng` | **works** — file writing is effectively enabled |
| Fonts | 455 installed |
| Position `.value` | **3-element array** even in a 2D comp `[x,y,z]` |
| Scale `.value` | **3-element array** even in a 2D comp `[x,y,z]` |
| `setInterpolationTypeAtKey` | works |
| Expressions on standard props | work |
| Expressions on **Hue/Saturation → Master Hue** | **REJECTED** — "Can not set expression on this property" |

---

## 5. The Ease Rule (hard-won — read before any keyframe work)

`setTemporalEaseAtKey(keyIndex, inEaseArray, outEaseArray)` needs the ease array
length to match the property — and the rule is **not** "use value.length":

| Property type | Ease array length | Examples |
|---------------|-------------------|----------|
| **Spatial** (Position, Anchor Point, effect points) | **1** | `[ease]` |
| **Multi-dim non-spatial** (Scale, Color) | **= value.length (3 for Scale)** | `[ease,ease,ease]` |
| **Scalar** (Opacity, Rotation, single sliders) | **1** | `[ease]` |

Probed result: Position accepted only length 1; Scale accepted only length 3;
Opacity only length 1. Using `value.length` blindly breaks Position (it reports
3 dims but wants 1 ease).

**Use the robust helper in section 6 — it tries length 1, falls back to value.length.**

---

## 6. Battle-Tested Keyframe + Ease Helper

Prepend this to any body that sets keyframes. It is verified correct:

```javascript
// --- Claude AE keyframe toolkit ---
function K(prop, t, v){ prop.setValueAtTime(t, v); }   // shorthand keyframe

function smooth(prop, influence){                       // ease every key on a prop
    influence = influence || 66;
    for (var n = 1; n <= prop.numKeys; n++){
        var e = new KeyframeEase(0, influence);
        var tried = false;
        try { prop.setTemporalEaseAtKey(n, [e], [e]); tried = true; }     // spatial/scalar
        catch(err){}
        if (!tried){
            try {
                var dims = (prop.value instanceof Array) ? prop.value.length : 1;
                var arr = []; for (var d = 0; d < dims; d++){ arr.push(new KeyframeEase(0, influence)); }
                prop.setTemporalEaseAtKey(n, arr, arr);
            } catch(err2){}                                                // multi-dim non-spatial
        }
    }
}

function findLayer(comp, name){
    for (var j = 1; j <= comp.numLayers; j++){ if (comp.layer(j).name == name) return comp.layer(j); }
    return null;
}

function activeComp(){
    var c = app.project.activeItem;
    if (c && typeof c.numLayers === "number") return c; // CompItem check (instanceof CompItem throws)
    throw new Error("No active comp — open or select a composition first.");
}
```

Usage:
```javascript
var c = activeComp();
var l = c.selectedLayers[0];
var p = l.property("Transform").property("Position");
K(p, 0, [540,1200,0]);  K(p, 0.8, [540,960,0]);  smooth(p);
```

---

## 7. Verified Effect matchNames

These **work** (confirmed by live `addProperty` sweep):

| Category | matchName |
|----------|-----------|
| Blur | `ADBE Gaussian Blur 2`, `ADBE Fast Blur`, `ADBE Box Blur2`, `ADBE Camera Lens Blur`, `ADBE Motion Blur` |
| Glow / Style | `ADBE Glo2` (Glow), `ADBE Drop Shadow`, `ADBE Bevel Alpha`, `ADBE Roughen Edges` |
| Color | `ADBE CurvesCustom`, `ADBE HUE SATURATION`, `ADBE Brightness & Contrast 2`, `ADBE Easy Levels2`, `ADBE Pro Levels2`, `ADBE Exposure2`, `ADBE Vibrance`, `ADBE Lumetri`, `ADBE Tint`, `ADBE Fill`, `ADBE Black&White` |
| Generate | `ADBE Ramp` (Gradient Ramp), `ADBE 4ColorGradient`, `ADBE Fractal Noise`, `ADBE Stroke`, `ADBE Numbers2` |
| Distort | `ADBE Corner Pin`, `ADBE FreePin3` (Puppet) |
| Matte / Transition | `ADBE Set Matte3`, `ADBE Linear Wipe`, `ADBE Venetian Blinds` |

**Verified Time Remap / Motion blur effects:**
`Pixel Motion Blur` — matchName exactly `Pixel Motion Blur` (no ADBE prefix). Properties by index:
  1=Shutter Control (1=Comp, 2=Custom), 2=Shutter Angle (degrees), 3=Shutter Samples, 4=Vector Detail
  Cinematic recipe: `property(1).setValue(2); property(2).setValue(270); property(3).setValue(16); property(4).setValue(75);`

**Wrong matchNames (do NOT use — they throw):**
`ADBE Transform` → use `ADBE Geometry2`.  `ADBE Turbulent Noise` → use `ADBE Turbulent Noise2`.
`ADBE CC Light Sweep` → CC effects use a bare name, e.g. `CC Light Sweep`.
`ADBE Channel Mixer` → not this string.

For any matchName not listed, consult the **after-effects-coder** skill's
`after_effects_verified_api.md`, or query the effect's real matchName at runtime.

Add an effect:
```javascript
var fx = layer.property("Effects").addProperty("ADBE Glo2");
fx.property("Glow Radius").setValue(40);   // address effect params by display name
```

---

## 8. Layer Creation (all verified working)

```javascript
var c = activeComp();
c.layers.addText("HELLO");                                  // TextLayer
c.layers.addSolid([1,0,0], "Red", c.width, c.height, 1);    // AVLayer (solid)
c.layers.addNull();                                         // null
c.layers.addShape();                                        // shape layer
c.layers.addCamera("Cam", [c.width/2, c.height/2]);         // camera (makes comp 3D-capable)
c.layers.addLight("Key", [c.width/2, c.height/2]);          // light
c.layers.addBoxText([800, 400]);                            // paragraph (box) text
```
Adjustment layer: make a solid, then `solid.adjustmentLayer = true;`
Make a layer 3D: `layer.threeDLayer = true;`

---

## 9. Text — Styling & Animators

Style via the TextDocument (get value → mutate → set back):
```javascript
var t = c.layers.addText("JEEPERS");
var td = t.property("Source Text").value;
td.resetCharStyle();
td.fontSize = 180;
td.font = "Arial-BoldMT";                  // PostScript name
td.fillColor = [1,1,1];
td.applyFill = true;
td.strokeColor = [0,0,0]; td.applyStroke = false;
td.tracking = 20;
td.justification = ParagraphJustification.CENTER_JUSTIFY;
t.property("Source Text").setValue(td);
```

Text animators (verified working) — animate per-character:
```javascript
var an = t.property("Text").property("Animators").addProperty("ADBE Text Animator");
an.property("Selectors").addProperty("ADBE Text Selector");
var pos = an.property("Properties").addProperty("ADBE Text Position 3D");
var op  = an.property("Properties").addProperty("ADBE Text Opacity");
pos.setValue([0,-60,0]);
// animate the selector's Start for a typewriter / reveal
```

Safe fonts on this machine: `Arial-BoldMT`, `Arial-Black`, `ArialMT`. For brand
fonts, the user has 455 installed — ask for the exact name if a specific font is needed.

---

## 10. Shape Layers Built From Script (verified)

```javascript
var sl  = c.layers.addShape();
sl.name = "Chevron";
var grp  = sl.property("Contents").addProperty("ADBE Vector Group");
var path = grp.property("Contents").addProperty("ADBE Vector Shape - Group");
var s = new Shape();
s.vertices = [[-46,28],[0,-28],[46,28]];   // upward chevron
s.closed   = false;
path.property("ADBE Vector Shape").setValue(s);
var stroke = grp.property("Contents").addProperty("ADBE Vector Graphic - Stroke");
stroke.property("ADBE Vector Stroke Color").setValue([1,0.42,0.05,1]);
stroke.property("ADBE Vector Stroke Width").setValue(13);
stroke.property("ADBE Vector Stroke Line Cap").setValue(2);   // 2 = round
// for a filled shape add "ADBE Vector Graphic - Fill"
```
Common vector matchNames: `ADBE Vector Group`, `ADBE Vector Shape - Group`,
`ADBE Vector Shape - Rect`, `ADBE Vector Shape - Ellipse`, `ADBE Vector Shape - Star`,
`ADBE Vector Graphic - Fill`, `ADBE Vector Graphic - Stroke`.

---

## 11. Expressions

Assign a string to `property.expression`. Verified working on standard transform
properties:
```javascript
layer.property("Transform").property("Position").expression =
    "[value[0], value[1] + 10*Math.sin(time*5)]";
layer.property("Transform").property("Scale").expression =
    "var p = 100 + 3*Math.sin(time*4); [p,p];";
```
Useful idioms: `wiggle(freq,amp)`, `loopOut("cycle")`, `time`, `thisComp`, `index`.

**Known rejection:** some effect params refuse expressions —
Hue/Saturation → Master Hue throws `"Can not set expression on this property"`.
If an expression assignment errors, fall back to keyframes.

---

## 12. Masks

```javascript
var m = layer.property("Masks").addProperty("Mask");
var s = new Shape();
s.vertices = [[100,100],[900,100],[900,1500],[100,1500]];
s.closed   = true;
m.property("Mask Path").setValue(s);
m.maskMode = MaskMode.SUBTRACT;            // ADD, SUBTRACT, INTERSECT, NONE
m.maskFeather.setValue([400,400]);
m.maskOpacity.setValue(60);
```
Vignette pattern: full-frame black solid + an inner SUBTRACT mask with heavy feather.

---

## 13. Render & Frame Export

Save a single frame to PNG (verified working — use this to SHOW Jayson the result):
```javascript
var png = new File("C:\\Users\\jayso\\AppData\\Local\\Temp\\ae_frame.png");
comp.saveFrameToPng(3.0, png);             // time in seconds
__data = '{"saved":"' + png.fsName.replace(/\\/g,"/") + '"}';
```
Then **Read the PNG** with the Read tool to view it and report back to Jayson.

Render queue:
```javascript
var rqi = app.project.renderQueue.items.add(comp);
// rqi.outputModule(1).file = new File("C:\\path\\out.mov");
app.project.renderQueue.render();          // BLOCKING — warn the user, raise -TimeoutSec
```

**Workflow rule:** after a build, always saveFrameToPng + Read it so Jayson sees
the actual result, not just a layer count.

---

## 14. Failure Catalog (seen live — fix forward, don't ask)

| Symptom | Cause | Fix |
|---------|-------|-----|
| `Can not set expression on this property` | Property rejects expressions (e.g. Master Hue) | Use keyframes instead |
| `setTemporalEaseAtKey ... does not have N elements` | Wrong ease array length | Use the `smooth()` helper in §6 |
| Launcher returns `Timeout` | Heavy script (>90s) OR a modal dialog open in AE | Re-run with `-TimeoutSec 180`; if still stuck, a dialog is open — screenshot via computer-use and dismiss |
| `After Effects is not running` | AE closed | Tell user to open AE 2024 |
| Effect `addProperty` throws | Wrong matchName | Check §7 table; CC effects drop the `ADBE` prefix |
| Result is `data:null` but `status:ok` | Body never assigned `__data` | Expected — only assign `__data` when returning info |
| Text off the comp edges | fontSize × tracking too wide | Reduce size, or set layer Scale, or use box text |
| `ReferenceError: Function Object is undefined` on `instanceof CompItem/FootageItem/FolderItem` | AE 24 does NOT expose class constructors for instanceof checks | Check `typeof it.numLayers === "number"` for Comps, `it.numItems !== undefined` for Folders, `it.file != null` for footage |
| `ReferenceError: Function Object is undefined` on `comp.layers(index)` | `layers` is a property (LayerCollection), not callable with index | Use `comp.layer(index)` (singular) to get layer by number |
| `Unable to set "frameBlending". It is a readOnly attribute.` | `frameBlending` property is read-only | Set `lyr.frameBlendingType = FrameBlendingType.PIXEL_MOTION` directly — this implicitly enables blending. `FrameBlendingType`: PIXEL_MOTION=4014, FRAME_MIX=4013, NO_FRAME_BLEND=4012 |
| `invalid numeric result (divide by zero?)` reading 3D Position/Scale `.value` / `valueAtTime`, or on `openInViewer` | AE quirk in camera projects | Writes (`setValue`) still work. READ through a temp guide text layer expression: `jvProbe(comp, expr, t)` in `scripts/jet_vertical_tools.jsx`; split its text on `/[\r\n]+/` (text uses `\r`) |
| Error "line N" points to wrong line | Wrapper adds 3 lines | Body line = N-3 |
| Layer not found after `replaceSource` | Layer renames to the new source name | Look up by `layer.source.name` |
| `saveFrameToPng` comes out quarter size | Uses comp resolution factor | Set `comp.resolutionFactor=[1,1]` or `[2,2]`, restore after |
| Moving jets/smoke into precomps breaks them | Expressions use `seedRandom(index…)` | Keep them top-level; duplicate the comp instead |

**Self-debug protocol:** on error, read the `error` string + line number, fix the
JSX, retry once. Do not bounce the problem to Jayson unless it needs login,
purchase, or a physical dialog click.

---

## 15. Recipes (natural language → action)

| User says | Approach |
|-----------|----------|
| "make a 9:16 reel comp 15s" | `addComp("Reel",1080,1920,1,15,30); .openInViewer()` |
| "what's in my project" | loop `app.project.item(i)`, build JSON into `__data` |
| "list layers" | loop `comp.layer(i).name` |
| "add a title that slides up and fades in" | addText + style + Position/Opacity keyframes + `smooth()` |
| "add glow to selected" | `selectedLayers[0].property("Effects").addProperty("ADBE Glo2")` |
| "animate a counter" | `ADBE Numbers2` effect, keyframe the value, or expression |
| "make it shake" | Position expression `wiggle(8,30)` |
| "build a lower third" | shape bg (addShape rect) + 2 text layers + slide-in keyframes |
| "add speed ramp to clip" | `lyr.timeRemapEnabled=true` → `tr.setValueAtTime(compT+0.8, 0.16)` + `tr.setValueAtTime(compT+1.8, 0.68)` → `smooth(tr,85)` → add `Pixel Motion Blur` effect (Shutter 270°, Samples 16) |
| "boomerang speed ramp" | time remap: set end keyframe value to sourceDur, copy FIRST key, paste at END, easy ease all, S-curve graph handles. Key: move end key 1 frame LEFT (`tr.keyTime(nk) - 1/fps`). Apply `FrameBlendingType.PIXEL_MOTION` for buttery result |
| "reverse boomerang (speed in → reverse → speed out)" | Value graph: first key UP (fast in), second key DOWN past zero (negative slope = reverse) — source time goes forward then backward |
| "frame blending on time-remapped layer" | `lyr.frameBlendingType = FrameBlendingType.PIXEL_MOTION` — sets + enables in one call. Use on ALL time-remapped clips, especially 24/30fps sources |
| "fix jittery slow-mo on 24fps" | Enable Pixel Motion frame blending — AE generates in-between frames via motion estimation, simulates high-fps slow-mo |
| "render a preview frame" | `saveFrameToPng` + Read the PNG |
| "export the comp" | add to render queue; confirm output path with user before `.render()` |
| "make a 5-second countdown" | text layer + Source Text expression `Math.ceil(5-time)` |

For multi-step builds, write the whole sequence into one JSX body so it lands as a
single undo group. Build incrementally (comp → bg → text → effects → animation),
one call per logical stage, so an error localizes.

---

## 16. Operating Rules

1. **Always run via the PowerShell tool** — never ask the user to run curl/scripts.
2. **Prefer -JsxFile** for anything beyond a one-liner; write the body with the Write tool.
3. **Read before destructive** — for delete/clear/remove, first query state.
4. **Show, don't claim** — after a visual build, saveFrameToPng + Read it; report what you SEE.
5. **One call = one undo step** — batch a logical request into one body.
6. **Self-debug** — on error, fix the JSX and retry; escalate only for login/purchase/physical clicks.
7. **Explain problems in Tagalog** — per Jayson's Paliwanag rule, zero-jargon, storytelling style.
8. **Idempotent rebuilds** — when re-running a build, delete prior layers/comps by name first so re-runs don't duplicate.

## Preconditions

- After Effects 2024 must be **running**.
- A modal dialog open in AE blocks the bridge → timeout. Dismiss via computer-use
  (request_access for "Adobe After Effects 2024", screenshot, click) — do not ask Jayson.
- Pairs with the **after-effects-coder** skill for deep ExtendScript API / matchName reference.

## Trigger phrases (auto-activate)

"make a comp", "new composition", "add a [text/solid/null/shape/camera/light]",
"add [effect]", "animate", "keyframe", "expression", "render", "export frame",
"what comps/layers", or any After Effects instruction in a session.

---

## 17. MCP-FIRST PREFERENCE (for after-effects)

**Jayson's preference (established 2026-06-03 on Illustrator):** Before falling back to the PS1 bridge (`ae-control.ps1`), check if an `after-effects-mcp-server` exists on npm. If found, install it via `hermes mcp add after-effects-mcp --command npx --args after-effects-mcp-server` and use MCP tools instead. The MCP approach avoids script-pasting and runs entirely from the agent.

If no AE MCP exists, the PS1 bridge is the correct fallback.

---

## 18. Re-format a comp to vertical (9:16) — baked solutions (Jet / Eid Al Etihad 55, 2026-11-23)

Library: `scripts/jet_vertical_tools.jsx` (load in a body with
`$.evalFile(new File("C:/Users/MARKETING.USB/.claude/skills/after-effects-controller/scripts/jet_vertical_tools.jsx"));`).
People height tool: `scripts/equalize_people.py OUT_DIR 176 a.png b.png:headrow`.

| Problem Jayson saw | Root cause | Baked fix |
|---|---|---|
| Grey band / edges in vertical frame | BG sized for 16:9 | Duplicate BG as "BG wide" at ~2500% |
| People vanish suddenly | Precomp layer outPoint short + hide window | Full-length outPoint; soft moving hide `jvHideExpr` |
| Ending not same framing/scale as the .ai | Guessing | Render .ai with PyMuPDF, `cv2.matchTemplate` each part, place by toComp probe; solve camera zoom from measured screen scale k (k linear in zoom) |
| World bigger/smaller than ending people | Scaled one side only | Measure head-to-feet px of world vs ending people; scale every world prop family (palms, houses, jets, smoke incl. offsets) by the same K |
| Ending PNG part cut (palm crown) | Bad crop in source PNG | Swap to a full sibling PNG + anchor so the base stays put |
| Few people/trees in vertical | Conveyor items' cross offset `b` set for 16:9 width; stale `ending map` copy scale in precomp made hide window huge | `jvRedistribute` (b within ±1100) + push items out of the ending hole (`jvInHole`) instead of static hide windows |
| Crowded view | Big props too close | `jvSpreadBig(big,700,850,1350,1250)` (tree-tree, tree-building, building-building) |
| Thin X% / add landmarks | — | `jvThin` (enabled=false, never delete); landmarks from `D:/Jet folder/official_assets/08_Monuments_Landmarks_*` duplicated from a house layer + replaceSource, ~0.65 house width |
| Add people of other nationalities + soldiers | — | Official `01_People_07/12/19`, `01_People_Military_01`, `MilitaryFlag_01`; equalize PNG body to 176 px (never per-layer scale) |
| People overlap / look like running | Varied fast `wk`, fast bob | `jvPlacePeople(ppl,big,12,16,4)`: zero collision vs people/trees/buildings until ending, wk 16–20, bob `-2.5*abs(sin(time*3.2))` |

| Props collide / trees grouped (RULE, Jayson 2026-11-23) | Only centre distance used, no per-type gap | **Zero-collision distance system:** `JV.GAP` clear space per type pair (P person, T tree, B building, L landmark): PP 60, PT 40, PB/PL 60, TT 100, BT/LT 150, BB/BL/LL 220 px; props collide on `JV.CORE`=85% sprite box; tree cluster = 2+ trees within 1.5x width. Run `jvSolveProps(jvTyped(comps,0),bclamp)` → `jvPlacePeople` → `jvAudit(items,12)` must return hits 0 and clusters 0. If props don't fit, widen bclamp (landscape 2500) / lower hole margins, never accept overlaps. |

Always: verify with `jvFrames` contact sheets (0.5s → end) before reporting; Jayson renders the mp4 himself.
RULE (Jayson 2026-11-23): landmarks sit on the camera's path, near the centre line, never far off to the side: `JV.LMB` clamps landmark cross offset |b| (landscape 600, vertical 400), a evenly spaced; landmarks skip hole push (the moving ending hide covers them).
Gotcha: no chained `a?x:b?y:z` in ExtendScript — it mis-parses; use if/return.


<!-- AUTO-LEARN -->
**LEARNINGS (auto-log):** before work, read `references/LEARNINGS.md` in this skill (rules, problems + fixes, traps, redo recipes). New lessons are added with `python ~/.claude/skills/auto-learn-log/scripts/learn.py add after-effects-controller ...`.

## 19. PROCEDURAL WORKFLOW LOCK (Jayson 2026-11-24)
Work like a professional editor/animator: brief → audit project (links, durations, fps) → plan → organize (single master comp, no precomp chains) → build ONE step → verify with measurements and frames (start/mid/end) → next best step. Never instant, never guess. Check per-asset motion (direction, who walks/stands) before animating. Full text in agents/ae-master.md.
