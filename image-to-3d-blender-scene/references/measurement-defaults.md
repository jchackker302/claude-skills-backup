# Real-world dimension defaults for scale calibration

When a reference image gives no explicit scale (no ruler, no person, no known
object), anchor the scene's metric scale to whichever element in the image
matches one of these standard real-world sizes. Pick the most confidently
identifiable object first, measure its pixel size, and use that pixel:meter
ratio for every other object in the same image.

## Hardscape / landscaping
| Element | Typical real size |
|---|---|
| Paver/slab thickness | 40-80mm (60mm most common) |
| Paver/slab face size | 300-600mm per side, or 200x400/400x400/600x600mm |
| Standard concrete block (CMU) | 390x190x190mm |
| Brick paver | 200x100x60mm |
| Curb/edging height | 100-150mm |
| Base course (compacted aggregate) depth | 150-300mm |
| Bedding sand layer | 20-40mm |
| Jointing sand gap | 2-5mm |
| Low garden wall height | 400-600mm |
| Standard door height (if visible) | ~2000-2100mm |
| Standard step riser | 150-180mm |
| Standard step tread depth | 280-300mm |

## Drainage / infrastructure
| Element | Typical real size |
|---|---|
| Domestic soakaway/French drain pipe diameter | 100-160mm |
| Inspection chamber access lid | 150-450mm square/round |
| Channel drain width | 100-200mm |
| Manhole cover | 600mm diameter/square (standard) |
| Drainage gravel/aggregate piece size | 10-40mm |

## General reference objects (if visible in frame)
| Object | Typical real size |
|---|---|
| Standard brick | 215x102.5x65mm |
| A4 paper sheet | 210x297mm |
| Human hand span | ~180-200mm |
| Adult shoulder height standing | ~1400-1500mm |
| Car tire diameter | ~600-700mm |
| Standard chair seat height | ~450mm |

## How to apply

1. Identify the single most confidently-sized object in the reference image
   (a standard paver is more reliable than "looks like a wall," since paver
   sizes cluster tightly around known values).
2. Measure that object's pixel width/height in the image.
3. Compute `meters_per_pixel = known_real_size_m / measured_pixel_size`.
4. Measure every other object's pixel bounding box and multiply by
   `meters_per_pixel` to get its real-world dimensions for the scene plan.
5. If two anchor objects give conflicting scale ratios (off by more than
   ~15%), the image likely has slight perspective distortion or the two
   objects aren't actually the same distance from camera — average them or
   prefer whichever anchor is closest to the main subject of the diagram.
6. When genuinely nothing in frame has a knowable size, default to a
   plausible mid-range value from the tables above and say so explicitly in
   the plan rather than presenting a guess as a measurement.
