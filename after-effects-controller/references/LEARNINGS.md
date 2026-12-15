# LEARNINGS (auto-written by auto-learn-log; newest last; read this BEFORE doing the work)

Kinds: RULE = what Jayson said to always/never do. LESSON = a problem hit and how it was fixed. AVOID = a trap. HOWTO = a working recipe to redo.

### [2026-11-18] HOWTO: AE 2027 launcher + speed-up comp 35s to 25s
- Source: Jayson: gamitin mo sa after effects palitan ang mga majlis at pergola; imbes na 35 gawin lang 25s
- What: ae-control.ps1 hardcoded AE 2026 exe; this PC runs AE 2027. Scene1_Jets scroll is driven by time*250 expressions, not keys
- Fix: Launcher now uses the running AfterFX.exe path. Speed-up: replace time*250 with time*350 in expressions (k=35/25), re-key all keyframes at t*25/35 keeping ease/interp, comp duration 25. Swap footage via item.replace(File) with alpha-cropped PNG, keep old width via scale=oldW/newW*100 and proportional anchor
- Avoid: Do not use instanceof; read result JSON with utf-8-sig (BOM)

### [2026-11-18] HOWTO: AE 2027: bridge wrapper times out; run JSX direct
- Source: Jayson session 2026-11-18
- What: ae-control.ps1 wrapper timed out on AE 2027 (ExecutionPolicy + a wrapper error dialog). Working route: write JSX that logs to a txt file, run AfterFX.exe -r file.jsx, poll the txt. Any uncaught error = modal popup that blocks every later script: wrap everything in try/catch. Evaluating .value of a layer with a broken expression throws 'invalid numeric result'. activeItem stays the old comp after openInViewer: find comps by name. saveFrameToPng is async: wait for the last PNG.

### [2026-11-18] LESSON: Shape layer stacking: first group renders on top
- Source: Jayson: dapat parang ganito pero 10s each pero satin jet
- What: In AE shape layers, groups added earlier render ABOVE later ones; a band added first hid the white diamonds added after it. Add the band group LAST (bottom). Shape-vertices diamonds were invisible; use Rect groups rotated 45 deg. bg.moveTo() on a vector group threw 'Object is invalid' and aborted the multi-comp build.
- Fix: Create diamonds first, then the band group last; no moveTo.
- Avoid: Do not use group.moveTo in build scripts; wrap per-comp work in try/catch and log to txt.

### [2026-11-18] LESSON: AE lag diagnosis: memory + duplicated comps + expression confetti
- Source: Jayson: bakit malag ang after effectrs?
- What: AE hit 26.7 GB of 64 GB (Illustrator 6 GB, RTX 3060 4 GB VRAM). Cause: 5 comps duplicated from Scene1 (big PNGs, expressions), per-frame expression confetti, 2320x1740 shadow PNG, old comps open in viewer.
- Fix: Purge All Memory & Disk Cache, close unused comp tabs, viewer at Half/Third, save+restart AE, close Illustrator, delete obsolete comps (with approval).

### [2026-11-18] RULE: Elastic tool must apply to ALL selected layers and override keys
- Source: Jayson: dapat kahit ilang layer ang nakaselect maaaplayan lahat, ioverride ang keyframe
- What: Ducon_Elastic.jsx APPLY button processes every selected layer (selected props, else Scale), removes existing keys/expression, writes 2 clean linear keys + elastic expression with Speed/Freq/Decay slider effects. Earlier version skipped layers without 2+ keys.
- Avoid: Never filter selection by existing keyframe count.

### [2026-11-18] RULE: Confetti precomp: full-frame scatter, red/black/green only, transparent
- Source: Jayson: ganito wag gagalawin ang iba transparent / green black red confetti
- What: CONFETTI_PRECOMP = one shape layer, 90 small pieces (rect + trimmed arc) scattered across whole 1080x1920 frame, slow drift/sway/rotate, staggered fade-in 0-1.4s and fade-out, opacity 60-85, transparent bg. Colours ONLY red (.84,.2,.18), black (.1), green (.23,.6,.31). Not a point burst. Touch only that comp.
- Redo: Run conf3.jsx (Temp) via AfterFX.exe -r; verify with saveFrameToPng over a flat colour.
- Avoid: Do not alter other comps/layers; do not use burst-from-point or extra colours (grey/salmon/gold) unless asked.

### [2026-11-18] RULE: Confetti: pop in place at scattered spots, never burst from one point
- Source: Jayson: ang style parin is pop up, surprise / wag kalat na agad mula sa isang point
- What: Confetti pieces sit at random positions across the whole frame and each elastic-pops 0>100 in place with staggered delays (0.1-1.1s), tiny sway/fall after; fades at end. Do NOT fly out from a single origin.
- Avoid: No center-point explosion.

### [2026-11-18] RULE: Confetti = pop-ups in place, near-simultaneous
- Source: Jayson: parang pop ups / Pop sa pwesto, sabay-sabay
- What: All confetti pieces elastic pop 0>100 in place across the frame within ~0.12s of each other (T0 random 0.1-0.22), not staggered over a second, not a point burst. Style = pop-ups/surprise.

### [2026-11-18] RULE: Confetti = party popper: one point, narrow cone, spreads over time
- Source: Jayson: dapat katulad ng party poppers galing sa iisang point wag wide agad
- What: Confetti shoots from ONE point (540,1500) in a narrow upward cone (+-0.5 rad), fast then strong drag, then flutter-fall with sway + tumble (scale-y cos flip); NOT wide immediately, NOT in-place pop, NOT 360 radial. Red/black/green, transparent.
- Avoid: No wide spread at start; no scattered-in-place.

### [2026-11-18] RULE: Party-popper confetti: more random scatter
- Source: Jayson: good pero mas random ang pagkalat
- What: Per-piece random: 30% wide cone (1.2 rad) vs 70% narrow (0.5), biased angle, speed 250-2600 x random, own drag 1.8-4.2, own fall speed 180-420, own sway, tiny start delay 0-0.1s. Still ONE point origin.

### [2026-11-18] RULE: Confetti: circular radial burst, not a gun cone
- Source: Jayson: mas ok kung circular ang pagkalat wag parang baril
- What: Final confetti = one point (540,1150), full 360 radial burst with random speed (sqrt-biased, filled circle), per-piece drag, then gentle flutter-fall; starts small and grows. Not a directional cone.
- Avoid: No upward gun-cone.

### [2026-11-18] RULE: Confetti origin raised (y=760)
- Source: Jayson: iangat ang confetti masyadong nasa baba
- What: Radial confetti burst origin moved up from y=1150 to y=760 (frame 1920 tall) because it sat too low.

### [2026-11-18] RULE: Confetti precomp duration x2 = 6s
- Source: Jayson: gawin x2 ang haba ng duration
- What: CONFETTI_PRECOMP comp duration doubled 3s -> 6s; fade-out start moved to 4.2s (fade 1.6s) so the confetti lives twice as long.

### [2026-11-18] LESSON: AE script popup blocks all later -r scripts; project may change under you
- Source: Jayson: 8 seconds lang lahat diba / nakita mo ang 3 scenes?
- What: An AE error modal (line 5 Object of type Error...) made every later AfterFX -r script silently not run (no output file). The user also swapped projects (scene 1/2.1/3.1), so name-based scripts hit stale names.
- Fix: Screenshot AE, ask user to click OK, re-list comp names before editing; never rely on old comp names.

### [2026-11-18] RULE: ND55 scenes: 3D 55 + different textured floor per scene
- Source: Jayson: dapat yung flooring sa 3 scenes ibaiba ok at may texture katulad sa image na to
- What: Official 3D 55 = brand PDF page 53 image (navy). Each scene floor (desert layer 1081x1341) gets Tint + Fractal Noise grain overlay (alpha-matted), different color per scene (terracotta/teal/ochre) like brand p14/p30 grain texture

### [2026-11-18] AVOID: Simple color change = Fill effect, no slow frame renders
- Source: Jayson: lalagyan mo lang ng fill color / ang 55 dapat kakulay ng arabic logo walang white
- What: Floor color per scene: just add ADBE Fill on the floor layer. Do not use Tint experiments, footage.replace, or saveFrameToPng on heavy comps (AE 15+ GB, scripts hang -> 'no run', minutes lost). Use mainSource.reload() for updated PNGs. 55 must match Arabic logo color (16,25,33), no white faces.

### [2026-11-21] AVOID: Shape layer default position is comp centre
- Source: Jayson: jets smoke trails appeared shifted
- What: addShape layers start at Position = comp centre, so paths drawn in comp coords land offset
- Fix: set Position and Anchor Point to [0,0] right after addShape

### [2026-11-21] AVOID: Property handle invalid after addProperty on same group
- Source: Jayson: build 4 jets with smoke trails
- What: Setting an expression on a Vector Shape - Group after adding the Stroke throws Object is invalid
- Fix: set the path expression first, then add stroke; refetch via group.property('Contents').property(1)

### [2026-11-21] AVOID: 3D layers vanish into a 3D White BG
- Source: Jayson: make the 4 jets look like flying
- What: Rotated or Z-bobbing 3D layers get cut where they pass behind a 3D solid at z=0
- Fix: make the background solid a 2D layer at the bottom of the stack

### [2026-11-21] HOWTO: Minimal workspace by menu command
- Source: Jayson: workspace for landscape, dont show unimportant tabs then save
- What: Closing panels one by one just focuses them; switch whole workspace instead
- Redo: app.executeCommand(app.findMenuCommandId('Minimal')) (id 3575 in AE 2027), then app.project.save(new File(path))

### [2026-11-21] AVOID: Set child position after layer.parent
- Source: Jayson: 4 separate precomps spinning
- What: Assigning layer.parent in script shifts the child, so earlier Position values no longer match
- Fix: assign parent first, then set Position

### [2026-11-21] RULE: Jet smoke = flat puffs from the tail
- Source: Jayson: hindi nakaalign sa pwet ng tail ng jet / gusto ko parang usok
- What: Smoke trail must start exactly at the jet tail/nozzle and look like puffy smoke (overlapping circles growing and flowing back), flat colour, not a thin ribbon
- Redo: one shape layer per jet: 18 ellipses in one group + one Fill; per ellipse u=(time*0.9+i/N)%1, size grows 28->98 and shrinks at end, position [d,w] along local x; layer Z Rotation = fuselage angle

### [2026-11-21] AVOID: toComp NaN on 3D layers with camera
- Source: Jayson: hindi parin nakaalign sa tail ng jet ang mga usok
- What: J.toComp(L.toComp(p)) on 3D precomp layers in a camera comp gave invalid numeric result (divide by zero) and the smoke vanished
- Fix: compute world offset by hand: world = jetPos + (imgPoint - anchor) * scale (add inner precomp layer offset); position expr = thisComp.layer('jet n').transform.position + offset

### [2026-11-21] AVOID: Measure attach points in world, not screen
- Source: Jayson: hindi nakaalign sa pwet ng tail ng jet
- What: Camera zoom 2666 at distance 4453 shrinks world to 0.6 on screen, so screen-measured offsets miss the tail
- Fix: read jet anchor/position/scale + camera, measure nozzle on the source PNG (jet_dark18_28 nozzle ~[612,280], fuselage dir ~[0.86,-0.5]), scale smoke layer by 1/0.6

### [2026-11-21] RULE: Random speed variation = small (about 20%)
- Source: Jayson: wag sobra ang gap sa bilis kung baga sa 100% 20% lang
- What: When Jayson asks for uneven/random speed between copies, keep the spread small: about 20% of the base (e.g. 3s base -> 2.7-3.3s, delays 0-0.3s), not wildly different

### [2026-11-21] HOWTO: Forward-motion illusion = looping ground props
- Source: Jayson: add palm trees na parang dadaanan nila random pero marami
- What: To make flying objects look like they travel, scroll many random ground props (palms) opposite the flight direction and wrap them
- Redo: 60 3D layers, per-layer seedRandom(fixed,true); a=((a0+v*time)%L)-L/2 along flight-back dir, b random across; z=1+(2600-y)*0.003 so lower props sort in front, BG pushed to z=20, jets at z=0 stay on top

### [2026-11-21] RULE: Scattered props = zero collisions
- Source: Jayson: trees lessen by 20% zero collisions
- What: Random scattered props (trees) must never overlap each other, including while looping
- Redo: place in JSX with rejection sampling: AABB per prop (image box x scale) checked against all others incl. torus wrap copies (a+-Lg, b+-W); bake a0,b,scale as constants in the expressions; same scroll speed keeps them apart forever

### [2026-11-21] HOWTO: Natural speed-up = power curve, not easeIn
- Source: Jayson: more ntural speeding
- What: easeIn(7,9,0,dist) exit looked unnatural; use distance = A*u^2.5 (u=time-start) so speed builds from zero and keeps rising like a real jet
- Redo: E=A*Math.pow(max(0,time-start),2.5), A~540-640 world units, start 7s +0-0.2 random; added along flight dir

### [2026-11-21] RULE: Old Dubai house = Etihad ShaabiHouse asset, no tents
- Source: Jayson: add few old dubai house sa ground yung provided ng etihad wag mga tent
- What: When Jayson asks for old Dubai houses use the Etihad-provided 07_Houses_ShaabiHouse.png (Downloads/Ducon_EE55_backup_2026-11-17/scene_assets), never tents/DesertCamping; place with the same zero-collision placer as the palms

### [2026-11-21] HOWTO: Smoke cut: trail stays behind, jet leaves
- Source: Jayson: mapuputol ang usok na sa 7 to 8 - maiiwan ang mga usok aabante ang mga jet
- What: Puff smoke layer Position replicates the jet's seedRandom exit sequence, freezes at tm=min(time,tc) and subtracts exit offset E; Slider 'Cut'=tc per jet (7.3+S2*2); each ellipse Size: if(time-u/0.3>tc)s=0 (no new puffs after cut). Old puffs drift back at ground speed = left in the air.

### [2026-11-21] RULE: Use every asset variant provided
- Source: Jayson: 3 kinds yan ah
- What: When an asset pack has several kinds (e.g. 3 Etihad houses), use all kinds, not one repeated.

### [2026-11-21] HOWTO: Walking people on scrolling ground
- Source: Jayson: add some local people ... nag lalakad lalo na may dalang flag
- What: People Position = ground scroll with (v-walk)*time, walk 50-70, bob -4*abs(sin(t*6+i)), Z rot 2*sin(t*6+i); zero-collision placement uses swept box over comp duration.

### [2026-11-21] HOWTO: Slow camera stop on scrolling ground
- Source: Jayson: titigil na ang pag andar ng camera pero slow... tapos lalabas na ang mga logo at text
- What: Warp time in every ground-prop expression: T=t1+D*(u-u^3+u^4/2), u=clamp((time-t1)/D) (velocity eases 1->0 smoothly); replace v*time with v*T (walkers: v*T-wk*time). Pick D by scanning stop time so the end composition has a clear spot for the hero (55) and logo zones.

### [2026-11-21] HOWTO: Eid Al Etihad 55 year mark source
- Source: Jayson: add yung 55 na yan sa bandang dulo
- What: 55 mark is not in Logo.zip; it is in Brand Guidelines PDF page 17 (Codex\2026-11-12\...\Eid_Al_Etihad_55_Brand_Guidelines_2026_Updated.pdf, xref 210 flat, xref 208 perspectives). Built 3D ground version Documents\Jet_logos\55_iso.png (iso affine + extrusion). Eid logo = header image of logo PDF page 2, extracted to Jet_logos\eid_al_etihad_logo.png.

### [2026-11-21] HOWTO: Collect AE project to Desktop + zip without dialog
- Source: Jayson: ending.ai ito gusto ko ending ... then save sa desktop at zip
- What: JSX: copy every footage item.file into Desktop\<name>\footage, item.replace(newFile), app.project.save(new File(folder/Jet.aep)); verify no item.file outside the folder; then PowerShell Compress-Archive. Also: when Jayson provides his own designed ending (.ai), use it as the ending instead of my built one; import .ai via ImportAsType.COMP_CROPPED_LAYERS.

### [2026-11-23] RULE: People height = head-top to feet, ignore flags/hands
- Source: Jayson: pantay ang ulo ang tangkad, hindi sa nakataas na kamay o flag
- What: Equalize all people by head-top-to-feet height (scale=K/hh), never by raised hand/flag/pole; measure head top on body columns

### [2026-11-23] RULE: Equal people height: edit the source PNG, never per-layer scale
- Source: Jayson: dapat pantay ang taas ng tao eedit ang actual real reference image then wag maglagay ng random scale sa mismong after effects video
- What: All people must have the same head-top-to-feet height. Fix it by resizing the real source image (new _eq file, originals kept) so every person has identical head-to-feet px, then keep EVERY person layer at the same Scale (100). Never set random per-layer scale to equalize height. Head top = top of head (ghutra/hijab), not flag/hand/pole.
- Avoid: per-layer scale values like 106/118/125 to fake equal height

### [2026-11-23] HOWTO: Heavy expression layers: bake to alpha video
- Source: Jayson: yung confeti irender mo na as transparent video at irepalce ang animation sa timeline kasi malag; sand background add noise maliit lang
- What: Laggy expression layers (confetti): copyToComp into temp comp, render 'Lossless with Alpha' (AVI raw BGRA, no ProRes template in AE), ffmpeg -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le to small mov, import and place at start time, disable old layer. TIFF template has NO alpha. Sand grain = 2D solid 50% grey + ADBE Noise ~30% color, Overlay 45%, placed directly above White BG.

### [2026-11-23] LESSON: Precomp breaks index-based expressions; verify by frame diff
- Source: Jayson: siguro separate layers per type dapat naka pre compose bawat type ng assets tao, tree, buildings
- What: Before pre-composing, grep expressions for index / thisComp.layer(name). Layers with seedRandom(index*..) change look when moved (jets+smoke): leave them top-level. People/houses/palms precomp (3D + collapse transformations, copy the 'ending map' null into each precomp for opacity expressions) gave pixel-identical frames. Always save a backup .aep first, render frames before/after and diff (wait for files to flush). copyToComp does not guarantee the copy is layer(1).

### [2026-11-23] RULE: Ending logos+confetti start at 0:00:11:16 (11.533s @30fps)
- Source: Jayson: 0:00:11:16 dito palang dapat ng labasan na ang mga logo at ang mga confetti
- What: Logo, EID AL ETIHAD text and confetti begin at 11:16. Logo/text Scale AND Opacity expressions used hard-coded 11.8: replace both; confetti video startTime = 11.533-0.1 (burst is 0.1s into the clip).

### [2026-11-23] RULE: Logo pop = elastic 1.2s with bounce
- Source: Jayson: gawin elastic ang logo pop up, may bounce, tatagal ng 1.2s
- What: Logo/text pop-in expression: k=1-exp(-4.5t)*cos(2*pi*2.2*t), t from 11.533, clamp to 1 at t>=1.2s (overshoot ~138%, rebounds 87%, 104%, settles by 1.2s)

### [2026-11-23] HOWTO: Vertical 1080x1920 version of a 3D-camera comp
- Source: Jayson: NOW SAVE THEN MAKE A VERTICAL VERSION!
- What: comp.duplicate(), set width/height (3D camera keeps POI centred), lower Camera zoom (x0.52 to fit wide ending), re-centre+scale 2D layers to cover, duplicate the ground solid and scale 2500pct so sand covers the taller view. Reading 3D layer/camera Position/Scale via script throws divide-by-zero in this project - use setValue or duplicate() instead of reading. saveFrameToPng renders at comp resolution setting (quarter).

### [2026-11-23] LESSON: People vanishing: check layer outPoint and hide-window expressions
- Source: Jayson: ifix ang mga tao nawawala nalang bigla / remove any time limit sa mga tao
- What: Top-level People precomp layer had outPoint 6.53 so all bg people vanished. Bg props also hide inside a window (960*s/540*s +250) around ending map; for a taller/wider comp duplicate the precomp and widen the window (1100*s/1900*s) then replaceSource (layer gets renamed to the new comp name).

### [2026-11-23] HOWTO: Match a layout .ai exactly: template-match parts + probe toComp
- Source: Jayson: vertical.ai ito ang set up naman sa ending sa vertical / same framing same scale ok
- What: .ai from Illustrator is PDF-compatible: render with PyMuPDF, cv2.matchTemplate (alpha mask) each part PNG at scale 1.0 to get target positions; AE: temp text layer with expression using L.toComp([0,0]) and read via sourceText.valueAtTime (split on \r), iterate setValue on Position (3D reads via .value throw). Camera zoom != linear with scale (k=zoom/(d+z)); measure k from toComp([100,0]).

### [2026-11-23] RULE: Whole project follows ending people scale
- Source: Jayson: hindi mo iscale same scale ang buong project ... sundan ang scale ng mga tao sa ending
- What: Ending people (133px source, map-child) must appear the same screen size as ground people (170px source). Measure k via toComp([100,0])-toComp([0,0]); ground k=0.4589 at zoom 2013, ending k=1.0 (map scale 218%). Fix: scale camera zoom by R=(133/170)/k_ground and map Scale by 1/R, then re-solve ending positions. Result zoom 3430, map scale 128%.

### [2026-11-23] RULE: Match world props to the ending set, not only people
- Source: Jayson: wrong ngayong mas malaki ang the rest kesa sa ending
- What: When equalizing scale between world and ending: ground palms were sprites 398x441 at 154-220pct, so after people matched they were 1.9x the ending palms (390 vs 206 px frond width). Measure a shared prop (palm frond width via green-pixel bbox on a full-res frame) and scale world palms by ending/world ratio, keeping each palm's own variation. Check palms, houses, jets against the ending after any scale change.
- Cause: Only people were matched; props used different source sizes

### [2026-11-23] LESSON: Vertical conveyor world: redistribute by (a0,b), keep ending hole, no static hide
- Source: Jayson: naging kaunti ang tao sa start at before ending / may cut ang puno / 9:12 kaunti ang tao at puno idistribute ng tama
- What: Jet world = conveyor: each item pos from a0 (along track, mod 6400, v=900) and b (cross offset). Items had b for the horizontal frame, so the vertical frame looked empty. Fix: re-spread all items in V precomps evenly (a0 stratified, b in +-1100 golden-ratio), then shift a0 of any item whose final position (t=12 and 15) lands inside the ending frame (+sprite margin) so the ending matches the .ai with no popping. Static/oversized hide windows (stale 'ending map' copy scale in precomp) hid almost everyone; hide only with the true ending frame rect that moves with the set. Cropped ending PNG (palm_b cut crown) -> swap source to a full palm and set anchor so trunk base stays. Also shrink jets/smoke/houses by same K as palms (smoke 4 had different offsets [94,-214]).

### [2026-11-23] RULE: Jet vertical: buildings 1.5x of palm-matched scale, pergola untouched
- Source: Jayson: x1.5 ang mga building maliban sa pergola
- What: Houses V scale = original x(206/390) x1.5 (102,102,101,92). Pergola (ending) never scaled with world props. After any world-prop scale-up, re-check the item stays out of the ending frame (bigger margin) by shifting a0.

### [2026-11-23] HOWTO: Jet vertical: thin props by % and add landmarks
- Source: Jayson: -30% trees -30% house -40% tao, add 20% landmarks
- What: Reduce counts by disabling layers (enabled=false, never delete), picked evenly along a0 order so spacing stays even: palms 29->20, houses 4->3, people 23->14. Landmarks = D:/Jet folder/official_assets/08_Monuments_Landmarks_*.png (6, no Sharjah), added into Houses V by duplicating a house layer + replaceSource (keeps conveyor/opacity expr), width ~0.65 of house width, spread evenly in a0 with houses, b alternating +-750/0, pushed out of ending hole (margin 380). Then shift any palm/person within 380 (a0,b) of a building.

### [2026-11-23] RULE: Jet vertical: big items need breathing room, people may cluster
- Source: Jayson: add 20% people pati ibang nationality at mga sundalo; more distance sa malalaking bagay; tao ok lang mag tabi
- What: Min spacing in conveyor (a0,b) space via repulsion loop: palm-palm 700, palm-building 850, building-building 1350, b clamped +-1250, ending hole as repulsor. People may sometimes bunch (OK). People mix must include other nationalities (official 01_People_07/12/19, families SouthAsian/Western) and soldiers (01_People_Military_01, MilitaryFlag_01). New people PNGs: equalize body height to 176 px into D:/Jet folder/people_equal/*_eq.png (measure cap-to-feet, ignore flag) instead of layer scale. +20% people = 14->17.

### [2026-11-23] RULE: Jet people: ZERO collision + slow walk (except ending)
- Source: Jayson: no zero collision dapat sa mga tao maliban sa ending; mabagal lang ang kilos wag tumatakbo
- What: People must never overlap or stand side-by-side touching other people, palms or buildings (ending set excepted). Walk slow, never run: wk 16-20 units/s (was ~60), bob -2.5*abs(sin(time*3.2)) (was -4*abs(sin(time*6))). Placement: simulate t=0..12 step 0.2 in conveyor (a0,b) space with sprite boxes (source size x scale, people +40 pad), compare vs palms/buildings (static) and placed people (own wk); search a0 step 61, b in +-1250, fallback +-1500; also keep out of ending hole.

### [2026-11-23] RULE: Bake job solutions into the skill
- Source: Jayson: bake solutions sa mga problema sa skill
- What: When a job's problems are solved, turn the fixes into reusable code in the skill (scripts/jet_vertical_tools.jsx, scripts/equalize_people.py) plus a SKILL.md section (problem -> root cause -> baked fix) and Failure Catalog rows, then verify the library loads in AE (read-only test).

### [2026-11-23] LESSON: Jet landscape ending hole
- Source: Jet landscape 2026-11-23
- What: Landscape pass let a house and palms into the ending; palms clumped
- Cause: toComp of the collapsed People precomp gave a wrong hole centre (371,-561); spacing 1150/1400/2200 too big for density
- Fix: Use the precomp's own 'ending map' copy (s218.4, rests at 960,540 for t>=12): HOLE [960,540,2097,1179] BC 0; hide expr reads thisComp.layer('ending map') halfsizes 2105x1189; spread 800/1000/1500
- Avoid: Never derive the hole from toComp of a collapsed precomp; probe the precomp map copy

### [2026-11-23] HOWTO: Edit AE workspaces by XML
- Source: Jet workspaces 2026-11-23
- What: Workspaces live in %APPDATA%\Adobe\After Effects\<ver>\ModifiedWorkspaces + OriginalUserWorkspaces\UserWorkspace_N.xml (UserName key). Splitter Orient true = side by side, Place = Sub1 fraction; reuse existing Frame nodes. Switch via app.executeCommand(app.findMenuCommandId('<workspace name>')).
- Cause: AE keeps workspaces in memory and rewrites the XML on project close or quit; app.quit, Exit and CloseMainWindow did not quit from the bridge
- Fix: Save project, back up XML, Stop-Process AE (nothing unsaved), rewrite XML while AE is closed, relaunch AfterFX.exe with the .aep. Tell Jayson first that AE restarts and the comp view resets.

### [2026-11-23] HOWTO: Add more nationalities to Jet crowd
- Source: Jet landscape 2026-11-23
- What: Landscape people 11 -> 22: equalize new official_assets 01_People_01/03/05/08/11/18/20/22, Military_02, Families SouthAsian_01/Western_01 to 176 px, duplicate an enabled person, replaceSource, spread a0 evenly, then jvPlacePeople (zero collision, slow walk). Skip MilitaryFlag_02/03 unless headrow is measured (flag above head).

### [2026-11-23] RULE: Zero-collision distance system per type
- Source: Jayson: zero collisions sa mga tao, destribute trees properly not sama sama, zero collision sa building, system sa distance per type
- What: People, trees, buildings, landmarks never collide; trees spread one by one, never grouped. Per-type gap table JV.GAP (PP 60, PT 40, PB/PL 60, TT 100, BT/LT 150, BB/BL/LL 220 px, props on 85% box). jvSolveProps -> jvPlacePeople -> jvAudit must be hits 0, clusters 0.
- Cause: Landscape palms are ~800px; full-box gaps 260-450 did not fit in the track and never converged
- Fix: Collide props on 85% core box, smaller gaps, landscape bclamp 2500 + hole margins MT 200 MB 500
- Avoid: Chained ?: in ExtendScript mis-parses (all types came out B); use if/return

### [2026-11-23] RULE: Landmarks on the camera path
- Source: Jayson: landmarks position sa madadaanan ng camera wag sa malayo, wag sobrang layo sa center ng camera
- What: Landmarks must pass through/near the camera centre, never far to the side. Clamp landmark cross offset |b| <= JV.LMB (landscape 600, vertical 400), spread a evenly (LG/n), skip hole push for landmarks (moving ending hide covers them), then jvSolveProps -> jvPlacePeople -> jvAudit 0.
- Fix: Also: saveFrameToPng writes async; wait a few seconds before ffmpeg reads the frames

### [2026-11-23] RULE: Landmark 3x diameter, tree 2x height, even spread
- Source: Jayson: x3 kabuuhan ng diameter ng landmark... puno x2 ng taas... halos evenly distribute
- What: Landmark-landmark centre distance >= 3x landmark width; tree to nearest tree >= 2x tree height; props spread evenly over the camera path (props on Lg 12800, jvLayoutProps), landmarks alternate sides of the path
- Fix: jvTyped2 -> jvLayoutProps -> jvLayoutPeople -> jvAudit2 must be 0 (landscape lmb 1800 bclamp 3600 br 2600; vertical lmb 950 bclamp 1250 br 1250; JV.SEENT 11.4)

### [2026-11-23] RULE: People never under a tree
- Source: Jayson: avoid puting people under the tree / nadadaganan ng puno ang mga tao
- What: People must not overlap any part of a palm (trunk or fronds); palms are layered above people so they cover them
- Fix: JV.PTG=80: person vs palm uses FULL palm sprite box + 80px, not the 85% core

### [2026-11-23] AVOID: World people smaller than ending people
- Source: Jayson: wala nanaman ang uniform height ng mga tao / ganito dapat ang tamang taas at laki ng tao
- What: Landscape world people were 80 px vs ending people 136 px
- Cause: People precomp scale chain smaller in landscape; never compared with the ending
- Fix: Uniform scale 168.7 on all landscape person layers; check with toComp probe (ph.jsx) x inner scale = ending height after any change

### [2026-11-23] AVOID: Collision math ignored precomp offset and anchor
- Source: Jayson: wala na gbago s aproject dami parain nadaganan
- What: Audit said 0 but trees still covered people in the real project
- Cause: People precomp in Jet sits at +590,+1102 vs Palms; sprites anchored at the feet/trunk base (canopy above), box was centred on position; top-level 'palm 22' in the main comp was skipped
- Fix: jvTyped2(comps,offs): p.ox/p.oy = sprite-centre offset from anchor x scale + precomp layer (Position-Anchor); include the main comp; people centred on the visible band (jvSeen)
- Redo: Always check precomp layer transforms + layer anchors before any cross-precomp collision; then look at frames, not just the audit number

### [2026-11-23] RULE: Landmarks never cut by the frame
- Source: Jayson: bawal icut ang mga landmark dapat nakapasok sa frame
- What: Every landmark must pass fully inside the frame (whole sprite + 40px) for at least 0.4 s; never only graze the edge
- Fix: jvMapLoad(main,'Houses..') loads real precomp->frame map; jvFull() gate in jvLayoutProps; JV.FULLS 0.4 (vertical frame too narrow for longer)

### [2026-11-23] AVOID: Probe layer shifts layer indices
- Source: debug of landmark in-frame mapping
- What: jvProbe/addText puts the probe layer at index 1, so thisComp.layer(ip) found BEFORE adding points at the wrong layer
- Fix: Find the index after adding the probe layer, or use ip+1; toComp(p,t) with a time arg ignored the camera, probe AT each time instead

### [2026-11-23] RULE: 20% of world people hold flags
- Source: Jayson: sa mga tao change 20% of them randomly ng taong may flag
- What: Randomly turn 20% of the plain (non-flag) world people into flag holders, using only body-176 _eq flag sprites (MilitaryFlag_01, HoldingFlag_01/02/04); anchor at feet (w/2, h*0.958); re-place people zero-collision after

### [2026-11-23] AVOID: Misread 'lumiit' as an order
- Source: Jayson: yung mga building lumit / bakit lumiit
- What: Jayson wrote 'yung mga building lumit' (complaint: buildings got smaller) and I shrank them 75%
- Cause: Read a complaint as a command; building scale was never changed, the people were scaled up 168.7% so buildings only LOOK smaller
- Fix: Reverted to original scale (landscape 129/129/127, vertical 102/102/101)
- Avoid: Short Taglish state words (lumiit, lumaki, nawala) are reports of a problem: diagnose first, change nothing until clear; when scaling one class, check the size ratio vs the other classes

### [2026-11-23] HOWTO: AE scene to Illustrator for manual arranging
- Source: Jayson: stop gawin mo yung nasa after effects ilagay mo sa isang illustrator file ako ang mag aarange mismo
- What: Illustrator 2027 COM works here: New-Object -ComObject Illustrator.Application; .DoJavaScriptFile(jsx). Export AE layers (file, on-screen size via precomp map scale, ending bbox via toComp probe at 14.5) to a txt, then AI jsx places+embeds them per layer, ending at exact position on its artboard, world assets in labelled rows below
- Fix: scratchpad exp.jsx + ai_build.jsx; output D:/Jet folder/Jet_arrange.ai

### [2026-11-23] RULE: Never group assets in precomps; each asset its own draggable layer
- Source: Jayson: wag mo na igroup separately ang mga assets... hindi maiangat kasi nakagroup
- What: Every world asset (people, palms, houses, landmarks, ending items) lives as a separate 2D layer in the main comp. Its Position value is the world coordinate at the final frame, and the expression only adds the camera scroll (+walk/bob), so the asset can be dragged and restacked freely
- Cause: In People/Palms/Houses precomps and expression-driven a0/b, Jayson could not lift or restack individual assets
- Fix: Measure anchor screen pos+scale at the reference time via probe toComp, world = screen - scroll(t), copyToComp, make 2D, unparent, scale=d*100, Position=value+[0.25759*a,-0.14978*a] with a=900*(T-10.65), stack by bottom y, disable precomp layers

### [2026-11-24] RULE: AE work goes to dedicated agent ae-master
- Source: Jayson: i want a dedicated agent na mag hahandle ng project ko sa after effects, an after effects master pro
- What: Dedicated agent agents/ae-master.md owns all After Effects tasks in Jayson's open project: inspect first, bridge via ae-control.ps1, verify with frames, no renders, no save-over without go.

### [2026-11-24] HOWTO: Jet trail colors: smoke 1-4 = green, red, blue, white
- Source: Jayson: gawin ang blue color make na dark grey
- What: In Jet and Jet_Vertical comps, layers smoke 1..4 are shape layers, Contents/Group 1/Contents/Fill 1 color: smoke1 green (0.18,0.62,0.30), smoke2 red (0.86,0.16,0.20), smoke3 blue (0.15,0.40,0.92), smoke4 white (0.91,0.92,0.94). Recolor trail = setValue on that Fill color in BOTH comps. Blue changed to dark grey 0.26,0.27,0.29 on 2026-11-24. Jets Formation comp is unused (also has a Jet 4 Blue Trail).

### [2026-11-24] HOWTO: Fix people overlaps: move only the hit people
- Source: Jayson: ang mga tao make sure no overlapping sa mga tao
- What: Load jet_vertical_tools.jsx, set JV.HOLE/BC/BR per comp (landscape [960,540,2097,1179],0,2050; vertical [960,540,692,1230],0,1250), jvTyped2([People,Palms,Houses]), audit every pair with a P via jvPairBad; for each person with a hit search new a0/b (k*61 step, b within BC+-BR, jvSeen, not jvHoleV2) vs ALL other items, keep wk, jvSet2. 2026-11-24: landscape had 20 hits (PP, PL, PB), moved 14 people, 0 left; vertical already 0. Landscape Palms comp has only 1 palm enabled (21 thinned off), so tree overlap is not an issue there.

### [2026-11-24] HOWTO: Apply .ai world arrangement to AE (landscape)
- Source: Jayson: just get the landscape format, practical and fast, dont complicate
- What: Measure live toComp boxes at each item best time; target = AI box minus Camera-frame origin; iterate a0/b shift + Scale via regex on Position expr (6 passes converge <3px). Off-frame items: retarget to a visible frame time. Backup originals first.

### [2026-11-24] RULE: Illustrator people scale is final
- Source: Jayson: wag babaguhin ang scaling ng mga tao sa illustrator ok na yuun
- What: In Jet_world_map.ai the people scaling is approved; never change it. AE adapts to the .ai (scale people up to match).

### [2026-11-24] RULE: One precomp only, check timing and completeness
- Source: Jayson: wag gawin puro pre compose ... nasa iisang precompose lang lahat
- What: AE project must hold everything in a single precomp (no nested precomp chains); verify correct timing/duration and that the video is complete (layers span full duration).

### [2026-11-24] RULE: People walk a little
- Source: Jayson: make sure ang mga tao gumagalaw rin ng para silang nag lalakad ng kaunti
- What: World people must move slightly (small walk drift + bob) in the animation, built inside the world comp itself.

### [2026-11-24] RULE: Use landscape.ai as-is, animate in its own comp
- Source: Jayson: ito gamitin para sa landscape dont over do it no alteration iaanimate mo nalang
- What: Desktop\landscape.ai is the landscape layout: no alteration, import as comp and animate there (scroll + walking), not rebuild via precomps.

### [2026-11-24] RULE: AE agent works procedurally, pro-style
- Source: Jayson: dapat ang agent ko sa after effects is gagawin ang project procedurally wag instant wag hula hula ... ilock sa skill
- What: Locked: brief, audit, plan, organize, build one step, verify, then next best step; never instant or guess.

### [2026-11-24] RULE: People walk direction per sprite
- Source: Jayson: hindi sila lahat is pababa ang lakad suriin ang mga assets
- What: Not all people walk down; check each sprite (facing, walking vs standing) and give its own direction.

### [2026-11-24] LESSON: Colour bars = missing footage; relink, never probe mainSource
- Source: Jayson: jet (image) / fix it
- What: Jets showed AE colour bars because jet_dark18_28.png lived on unplugged drive D:
- Cause: Footage path on removable drive with no media
- Fix: List missing items by name only, find the same filename on Desktop/other folders, relink with replace(), then saveFrameToPng at 0/mid/end and view
- Avoid: Reading mainSource.file on missing items hangs AE

### [2026-11-24] RULE: Import .ai as Composition - Retain Layer Sizes
- Source: Jayson: iexport mo ang ai illustrator file as composition ... hindi mo neretain ang layers size / lahat ng object is isa isang buong screen
- What: Import Illustrator files with ImportAsType.COMP_CROPPED_LAYERS so each layer is cropped to its own object; plain COMP makes every layer full-screen
- Fix: Re-import with COMP_CROPPED_LAYERS, replaceSource on the parent layer, reapply expressions; layer names stay 'Layer N'

### [2026-11-24] LESSON: Walk direction from each sprite's facing, 4 iso directions
- Source: Jayson: meron ako nakitang mga hindi gumagalaw at papaatras ang lakad
- What: Some people walked backwards and some barely moved
- Cause: Guessed directions from small crops, only used SW/NE; back-view people (hair/ghutra back, no face) were set SW or NE; standers had a 0.9 px bob, which looks frozen
- Fix: Crop each person at full res using its layer bounds (retain-layer-sizes import). Face visible = front = SW (-0.866,0.5); back of head = away = NW (-0.866,-0.5). Flag-holders walk slowly (7 px/s) instead of standing. Verify each layer's displacement with valueAtTime(5) vs valueAtTime(6): the sign must match the facing

### [2026-11-24] LESSON: Layer 52 (purple-shirt woman) walks SE, not NW
- Source: Jayson: Layer 52 ito abante mag lakad dapat (sa landscape)
- What: Long hair hides her face; Jayson says she walks forward toward the lower right
- Fix: Layer 52 vector [0.866,0.5]. When the face is hidden, do not assume a back view; ask about or flip only the layer Jayson flags

### [2026-11-24] AVOID: saveFrameToPng is async: never loop several frames in one call
- Source: Jet precompose check 2026-11-24
- What: Several saveFrameToPng calls in one script mix layers from different times, so two renders of the same frame differ (the world looks shifted, stray jet fragments appear)
- Fix: One frame per script call, wait a few seconds, then read it

### [2026-11-24] AVOID: AE closed with unsaved work after renders on a precomposed 3D jets comp
- Source: Jet session 2026-11-24 ~08:58
- What: After Effects stopped running while I was saving single frames of Jet with the new Jets + Smoke precomp. The last auto-save was 50 minutes older than the work.
- Fix: Rebuild from the step scripts in the scratchpad (ae_imp2, ae_walk2, ae_walk3, ae_l52b, ae_del, ae_precj + flat). Ask Jayson to Save As a working copy before heavy steps such as precomposing 3D layers.

### [2026-11-24] RULE: People never vanish
- Source: Jayson: lahat ng tao hindi mag lalaho kahit matapos pa ang duration ng video
- What: No person may disappear or fade at any time up to the end of the video
- Fix: In every comp: people layers have no Opacity expressions or keys (opacity 100), and their in/out points cover the whole comp; script ae_nohide.jsx

### [2026-11-24] HOWTO: Swap a low-res ending part with the high-res file from the .ai, keeping placement
- Source: Jayson: palitan ang nasa after effects ng high res mula sa illustrator file (pergola at 55, nothing else)
- What: Get the source path of the placed item through Illustrator COM (placedItems[i].file.fsName). Measure the alpha bbox of the old and new images. replaceSource, then set Scale = old * wo/wn and Anchor = cn - (wn/wo)*(co - Ao).
- Redo: scratchpad ae_e2.jsx
- Avoid: Do not read L.source.mainSource.file in AE: it hung the bridge again
