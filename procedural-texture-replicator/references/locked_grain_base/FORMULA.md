# LOCKED GRAIN BASE FORMULA — Jayson, 2026-10-22

> "ITO ANG GUSTO KONG TEXTURE! TAMA NA ITO! WALA KANA BABAGUHIN ILOCK MO!" — Jayson, 2026-10-22
> Built by Jayson in Blender (his own node tree, "Material.002"). Recorded exactly. **Nothing here may be changed.**

## Files (all in this folder)
| File | What it is |
|---|---|
| `LOCKED_GrainBase_MASTER_2026-10-22.blend` | Master copy of the approved scene (also read-only on the Desktop project folder) |
| `../../scripts/locked_grain_base.py` | Rebuilds the material **pixel-identical** (verified: max difference 0.0) |
| `approved_render_50mm.png` | Approved look: 50 mm window, top camera, Sun 1.0, world 0.15 |
| `formula_dump.json` | Raw dump of every node, value and link |

## What the formula is (in plain words)
1. **Coordinates:** Texture Coordinate **UV** → Mapping (default, scale 1). The slab is a 600 × 600 mm plane whose UV runs 0–1, so **UV 1.0 = 600 mm**.
2. **Grains (the aggregates):** Voronoi **Distance to Edge**, 3D, Euclidean, **Scale 350**. On a 600 mm slab that is **1.71 mm per grain**.
3. **Clouds (the patchy tone):** Noise, 3D, fBM, Normalize on, **Scale 7.9**, Detail 15, Roughness 1.0, Lacunarity 2, Distortion 0. That makes clouds about 76 mm wide. They go through **Color Ramp A** (Linear): 0.40 = dark grey 0.1425 → 0.5636 = white.
4. **One signal for everything:** **Mix (Color, Mix, Factor 0.8917)** with A = cloud ramp and B = Voronoi distance. Most of it is grains (89%) and some of it is clouds (11%).
5. **That one Mix result drives both:**
   - **Height → Bump** (Strength 1.0, Distance 1.0, Filter Width 1.0, **Invert ON**). So the grain border is the high part and the centre is low. That gives the sharp, angular, chiselled grains.
   - **Colour → Color Ramp B** (Linear): 0.0409 = black → 0.0955 = dark grey 0.257 → 0.2455 = very light, slightly cool white (0.908, 0.914, 1.0). → Base Color.
6. **Principled BSDF:** default Blender 5.2 values (Roughness 0.5, Specular IOR Level 0.5, IOR 1.5, Metallic 0, Multiscatter GGX, Random Walk).

## Links (11, exact)
```
Texture Coordinate.UV      -> Mapping.Vector
Mapping.Vector             -> Voronoi Texture.Vector
Mapping.Vector             -> Noise Texture.Vector
Noise Texture.Fac          -> Color Ramp.Fac
Color Ramp.Color           -> Mix.A (Color)
Voronoi Texture.Distance   -> Mix.B (Color)
Mix.Result (Color)         -> Bump.Height
Mix.Result (Color)         -> Color Ramp.001.Fac
Color Ramp.001.Color       -> Principled BSDF.Base Color
Bump.Normal                -> Principled BSDF.Normal
Principled BSDF.BSDF       -> Material Output.Surface
```

## Exact values (full precision, as stored in Blender)
| Node | Setting | Value |
|---|---|---|
| Noise | Scale / Detail / Roughness / Lacunarity / Distortion | 7.899999618530273 / 14.999999046325684 / 1.0 / 2.0 / 0.0 |
| Color Ramp (A) | stop 1 | pos 0.39999982714653015, colour 0.14248673617839813 (grey) |
| Color Ramp (A) | stop 2 | pos 0.5636367201805115, colour 1.0 (white) |
| Voronoi | feature / Scale / Detail / Roughness / Lacunarity / Randomness | Distance to Edge / 350.0 / 0.0 / 0.5 / 2.0 / 1.0 |
| Mix | type / blend / Factor | Color (RGBA) / Mix / 0.8916666507720947, clamp factor on |
| Color Ramp.001 (B) | stop 1 | pos 0.040909089148044586, colour 0.0 |
| Color Ramp.001 (B) | stop 2 | pos 0.09545464813709259, colour 0.2570433020591736 |
| Color Ramp.001 (B) | stop 3 | pos 0.2454541027545929, colour (0.9082849025726318, 0.9137758612632751, 1.0) |
| Bump | Strength / Distance / Filter Width / Invert | 1.0 / 1.0 / 1.0 / ON |
| Principled | Roughness / Specular IOR Level / IOR / Metallic | 0.5 / 0.5 / 1.5 / 0.0 |

## Approved scene / light / render
| Item | Value |
|---|---|
| Slab | plane 600 × 600 mm (`SLAB_596x596`), UV 0–1 |
| Camera | `CAM_Top_AGG`, Orthographic, ortho scale 0.6 (whole slab), at (0, 0, 1 m), looking straight down |
| Sun | Strength **1.0**, angle 0.0092 rad (0.53°), rotation (−0.4412, −0.6242, −0.0079) rad, location (−0.614, 0.473, 0.428) |
| World | white, Strength **0.15** (was 1.0: that washed out the Sun's shadows; Jayson approved 0.15 on 2026-10-22) |
| Render | Cycles, 32 samples, no denoise, View Transform **Standard**, Look None, exposure 0, gamma 1, 3000 × 3000 |
| Tiling | **Use Tiling OFF and Tile Size 8192** = renders the whole frame at once (Jayson: "buo, hindi per tile") |

## Rules (gate G-TX7 in SKILL.md)
1. **Never edit** the formula, the values, the links, the light or the render settings above. They are Jayson's approved look.
2. To use it, **rebuild it** with `locked_grain_base.py` (`build_locked_grain_base()` + `setup_locked_scene()`), or append the material from the master .blend. Never "improve" it.
3. Anything new (colour per shade, variations, wash) goes on **new layers or copies**. The locked material stays untouched. A variation needs Jayson's OK first.
4. After any rebuild, prove it: render the same view from the master and the rebuild; the pixel difference must be **0**.
5. Do not render from a Python timer inside the live GUI Blender: that crashed Blender on 2026-10-22 (`ccl::BlenderSession::render`, access violation). Verify in a **background** Blender (`blender -b`).

## How we got here (history, for context only)
- My own versions (Voronoi F1 dome, broken crevices, asphalt "TUT" set) were rejected or replaced. Jayson built this node tree himself from the TheDucky3D "procedural asphalt" short (youtube.com/shorts/6ViYbD3Tvyo) idea: Noise → ramp, Voronoi → bump. He mixed both into one signal that drives colour and height.
- Light fix the same day: the Sun was drowned by the white world at 1.0. World was lowered to 0.15; Sun stays 1.0.
