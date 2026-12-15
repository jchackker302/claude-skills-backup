# CAR REELS METHOD 1

> ⚠️ **SUPERSEDED by `car-reels-method-2`** (2026-07-31). Method 2 is the
> Hollywood-level cinematic pipeline (narrative, sound design, color science,
> lens variety, loop engineering) and is the default for new reels. Keep this
> file for reference only — the shot-category checklist here is still useful
> for fast/low-effort reels or when Method 2's full pipeline is overkill, but
> do not load this as the primary method without checking Method 2 first.

**Jayson's exact workflow for generating car portfolio reels on Magnific AI**

---

## WHAT THIS IS

One car + one environment = full reel of 15–30 shots.
Every shot = 1 image (Nano Banana 2, unlimited) + 1 video (Kling 2.5, unlimited).
Zero credits used. Pure Premium+ plan.

Platform: **Magnific AI** (magnific.com)
Tools: Image Generator → Video Generator (Kling 2.5)

---

## THE SHOT STRUCTURE (6 CATEGORIES)

Generate shots in this order. Each category = 3–5 shots minimum.

### 1. CONCEPT SHOTS
Symbolic imagery that represents the car brand — not the car itself.
- Lamborghini → bull silhouette, charging motion
- Jeep → eagle, rocky terrain, freedom
- Ferrari → horse, speed blur
> These open the reel. Sets the tone before car appears.

### 2. ENVIRONMENT SHOTS (no car)
Establish the location. Desert, dunes, road, golden hour sky.
- Wide aerial dune shot
- Empty desert road vanishing point
- Sand ripple texture macro
- Sunset sky horizon
- Dust cloud atmosphere
> These are B-roll. 3–5 shots. All animated (slow drift, breeze).

### 3. MACRO / DETAIL SHOTS (car only, extreme close)
Logo, badge, body line, headlight, grille, wheel.
- Badge/emblem (front)
- Headlight (dramatic angle)
- Grille texture
- Side body crease line
- Wheel + brake caliper
> Camera move: slow push-in or creep pan.

### 4. MEDIUM SHOTS (car, 3/4 view)
Front 3/4, rear 3/4, side profile. Car fully in frame.
- Front 3/4 low angle
- Rear 3/4 golden hour
- Side profile silhouette
> Camera move: slow dolly or orbit.

### 5. WIDE / HERO SHOTS (car in environment)
Car + full environment. Epic scale.
- Car on empty desert road, wide
- Car cresting sand dune
- Car silhouette vs sunset
> Camera move: slow push toward car OR pullback reveal.

### 6. MOTION / ACTION SHOTS
Car moving. Dust, speed, drama.
- Driving shot (car passes camera, dust trail)
- Tracking shot (car fills frame, motion blur)
- Dust cloud burst

---

## PROMPT FORMULA

```
[SHOT TYPE LABEL] — CAMERA MOVEMENT: [movement description].
[Vehicle: exact color + finish + key details]. 
[Environment: location + time of day + atmosphere].
[Style: photorealistic, cinematic, 4K, dramatic lighting].
Negative: no blur, no distortion, no watermark, no people unless specified.
```

### EXAMPLE PROMPTS

**Concept shot:**
```
CONCEPT SHOT — CAMERA MOVEMENT: slow push-in, subject fills frame.
Silhouette of a charging bull against a blazing desert sunset sky, dust rising around hooves, epic dramatic backlight, golden orange atmosphere.
Photorealistic, cinematic, 4K, high contrast.
Negative: no cartoon, no logo, no text.
```

**Environment shot:**
```
ENVIRONMENT SHOT — CAMERA MOVEMENT: slow drift right, subtle parallax.
Empty desert highway vanishing into sand dunes, golden hour light, heat haze shimmering, no vehicles, vast open sky.
Photorealistic, cinematic, ultra wide, 4K.
Negative: no people, no buildings, no power lines.
```

**Macro shot:**
```
MACRO SHOT — CAMERA MOVEMENT: slow creep push-in, ultra close.
Lamborghini Urus front grille texture, matte black satin finish (non-reflective), extreme close-up, dramatic side lighting creating deep shadows in grille channels, dust particles floating.
Photorealistic, cinematic, 4K, high detail.
Negative: no reflections that reveal environment, no motion blur.
```

**Medium shot:**
```
MEDIUM SHOT — CAMERA MOVEMENT: slow orbit left to right, low angle.
Lamborghini Urus front three-quarter view, olive green matte paint, sitting on packed sand, golden hour backlight, rim of light on roofline and hood, long shadow forward.
Photorealistic, cinematic, 4K.
Negative: no distracting background elements.
```

**Hero shot:**
```
HERO SHOT — CAMERA MOVEMENT: slow push toward vehicle, low angle ground level.
Lamborghini Urus on crest of massive sand dune, silhouetted against blazing orange sunset sky, dust drifting from wheels, vast dune field behind.
Cinematic, photorealistic, epic scale, 4K.
Negative: no lens flare, no vignette.
```

**Motion shot:**
```
ACTION SHOT — CAMERA MOVEMENT: tracking shot, camera matches vehicle speed, slight shake.
Lamborghini Urus driving across flat desert floor, rooster tail of dust rising 10 meters behind, golden light hitting driver side, desert blurred in background.
Photorealistic, cinematic, motion energy, 4K.
Negative: no cartoon motion blur, keep vehicle sharp.
```

---

## GENERATION WORKFLOW (step by step)

### STEP 1: PLAN SHOT LIST
Before generating anything, list all shots by category:
```
CONCEPT: 2 shots
ENVIRONMENT: 4 shots  
MACRO: 4 shots
MEDIUM: 3 shots
HERO: 3 shots
ACTION: 3 shots
TOTAL: 19 shots
```

### STEP 2: GENERATE IMAGES (Nano Banana 2)
- Go to magnific.com/app/ai-image-generator
- Model: Google Nano Banana 2 (∞ Unlimited)
- Resolution: 1K
- Aspect ratio: 16:9 (for video landscape) or 1:1 for detail shots
- AI prompt: ON
- Generate all images first before animating

### STEP 3: ANIMATE EACH IMAGE (Kling 2.5)
- Go to magnific.com/app/ai-video-generator
- Model: Kling 2.5 (∞ Unlimited)
- Duration: 5 seconds
- Resolution: 720p
- Upload image as Start Image (required — Kling 2.5 is image-to-video)
- Prompt: describe the camera movement only (from the CAMERA MOVEMENT line)
- Negative prompt: `jerky motion, unstable camera, unrealistic physics, overcranked, speed ramp, dramatic slow motion, sudden stops`

### STEP 4: DOWNLOAD ALL
Download every video. Bring into Premiere Pro for edit.

---

## VIDEO PROMPT (animation only)

When animating in Kling 2.5, the prompt describes MOVEMENT only:

```
Slow cinematic [movement type], camera [direction], smooth and controlled, 
linear motion, no speed ramp, no sudden changes, realistic physics.
```

Examples:
- `Slow push-in, camera moves steadily forward, smooth and controlled, linear motion.`
- `Slow orbit left, camera tracks around subject, smooth circular path, no speed ramp.`
- `Slow drift right with subtle parallax, atmospheric and calm.`

**ALWAYS add this negative prompt for video:**
```
jerky motion, unstable, unrealistic physics, speed ramp, sudden stop, 
shaky cam, overcranked, dramatic slow motion
```

---

## VISUAL STYLE RULES

- **Color palette**: warm golden tones, deep shadows, high contrast
- **Time of day**: golden hour (1 hour before sunset) or blue hour
- **Vehicle finish**: matte preferred (non-reflective = cleaner renders)
- **Environment**: UAE desert = sand dunes, flat desert roads, dust haze
- **Camera**: always low angle (ground level or slightly above wheel height)
- **Atmosphere**: always add dust, heat haze, or golden light particles

---

## SCALE GUIDE

| Reel Length | Shots Needed | Est. Time |
|-------------|-------------|-----------|
| 30-second reel | 10–12 shots | ~2 hours |
| 1-minute reel | 20–25 shots | ~4 hours |
| 2-minute reel | 35–45 shots | ~8 hours |

All unlimited = generate as many as needed, no credit cost.

---

## TRIGGER

Invoke this skill when Jayson says:
- "car reel method 1"
- "gawa tayo ng reel" + specific car brand
- "method 1"
- any request for automotive portfolio video content on Magnific
