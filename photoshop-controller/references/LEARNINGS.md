# LEARNINGS (auto-written by auto-learn-log; newest last; read this BEFORE doing the work)

Kinds: RULE = what Jayson said to always/never do. LESSON = a problem hit and how it was fixed. AVOID = a trap. HOWTO = a working recipe to redo.

### [2026-11-09] HOWTO: Remove blur in Photoshop: Smart Sharpen Lens Blur, moderate
- Source: Jayson: gusto ko alisin mo ang kahit anong blur sa image sa photoshop
- What: Deblur of perspective-corrected slab photo; 160%/1.4px/NR12 amplified camera NR worm artifacts
- Fix: Smart Sharpen lensBlur 110%/1.0px/NR25 on a duplicate doc; check 100% crops centre/edge/corner before saving _DEBLUR copy
- Avoid: Oversharpening stone grain; editing the original doc

### [2026-11-17] HOWTO: Smart Sharpen on open grey-concrete 4096px photo (MistyF_S60-013)
- Source: Jayson: use smart sharpen to this image properly (open Smart Sharpen dialog was Motion Blur -44, 200%, 15px)
- What: The open dialog settings were too aggressive for a texture; the old Motion Blur was not a real photo blur.
- Fix: Duplicate doc, smartSharpen useLegacy false, lensBlur, Amnt 110%, Rds 1.0px, NR 25%, DialogModes.NO; save PSD + JPG q12 to Documents as `_SHARP`. Source doc untouched.
- Avoid: Applying the dialog's 200%/15px values; saving over the source.
