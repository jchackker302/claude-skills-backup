---
name: ig-post-analyzer
description: Analyzes Instagram posts (images and videos) from a URL. Downloads via Instaloader, reads images with Claude vision, extracts video frames via ffmpeg. Outputs structured analysis: visual content, caption, hashtags, color mood, design elements, content strategy insights. For competitor research, content inspiration, learning from viral posts.
metadata:
  tags: instagram, analysis, vision, image, video, content, competitor-intel, social-media
---

# IG POST ANALYZER

Analyzes Instagram posts — images AND videos — from a URL. Downloads media, then Claude reads and analyzes it visually.

## Triggers

- "analyze this IG post [URL]"
- "analyze this instagram post"
- "what's in this post [URL]"
- "analyze instagram video [URL]"
- "/ig-analyze"
- "i-analyze ang IG post na ito"
- "basahin mo ito" + Instagram URL
- Any Instagram URL (reel, post, photo) pasted with intent to analyze

## How This Works

1. Take a URL — OR locate videos online by account / hashtag / topic
2. Download media to a temp folder using Python + Instaloader
3. For images → Read directly with Claude vision
4. For videos → DEEP READ: 1 frame/sec extraction + Whisper audio transcript → understand what the video is ABOUT scene-by-scene (like Gemini)
5. Output a full structured analysis card (caption + summary + video breakdown + visual observation + camera angles + transitions + grade + % attribution + psychology + production reconstruction)
6. SAVE the analysis to the permanent archive — every analysis is recorded, never just printed

---

## Step-by-Step Execution

### STEP 0 — Pick Input Mode

Two ways the user gives a target:

**Mode A — Direct URL.** User pastes one or more Instagram URLs. Skip to STEP 1.

**Mode B — Locate online.** User gives an account, topic, or hashtag instead of a URL
("find videos from @audi", "pull car reels about drifting", "latest videos from this page").
Run STEP 0b to locate the videos, then continue.

### STEP 0b — Locate Videos Online

Pick the source by what the user gave:

**By account** — get recent video posts from a profile:

```python
import instaloader, sys
L = instaloader.Instaloader()
profile = instaloader.Profile.from_username(L.context, sys.argv[1])
count = 0
for post in profile.get_posts():
    if post.is_video:
        print(f"{post.shortcode}\thttps://instagram.com/p/{post.shortcode}/\t{post.likes}\t{(post.caption or '')[:60]}")
        count += 1
        if count >= 12:
            break
```

**By hashtag** — get top videos for a tag:

```python
import instaloader, sys
L = instaloader.Instaloader()
count = 0
for post in instaloader.Hashtag.from_name(L.context, sys.argv[1]).get_posts():
    if post.is_video:
        print(f"{post.shortcode}\thttps://instagram.com/p/{post.shortcode}/\t{post.likes}")
        count += 1
        if count >= 12:
            break
```

**By topic / cross-platform** — if user wants videos beyond Instagram or by loose topic,
use the Apify Instagram scraper (`mcp__Apify__*`) or `firecrawl_search` to find URLs.

Show the user the located list (numbered, with likes + caption preview). Ask which to
analyze ("all", a number, or a range). Then feed chosen URLs into STEP 1.

---

### STEP 1 — Get the URL

If the user already gave URLs (Mode A) or chose from the located list (Mode B), use those.
Otherwise ask: "Paste the Instagram post or reel URL — or give me an account/hashtag to pull videos from."

Accept these URL formats:
- `https://www.instagram.com/p/SHORTCODE/`
- `https://www.instagram.com/reel/SHORTCODE/`
- `https://www.instagram.com/tv/SHORTCODE/`
- Short form: `instagram.com/p/SHORTCODE`

Extract the shortcode (the alphanumeric string after `/p/`, `/reel/`, or `/tv/`).

---

### STEP 2 — Download the Post

Create temp folder: `C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\`

Write and run this Python script:

```python
import instaloader
import sys
from pathlib import Path

shortcode = sys.argv[1]
save_dir = Path(r"C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp")
save_dir.mkdir(parents=True, exist_ok=True)

L = instaloader.Instaloader(
    download_pictures=True,
    download_videos=True,
    download_video_thumbnails=True,
    download_geotags=False,
    download_comments=True,
    save_metadata=True,
    compress_json=False,
    dirname_pattern=str(save_dir),
    filename_pattern="{shortcode}",
    post_metadata_txt_pattern="{caption}",
)

try:
    post = instaloader.Post.from_shortcode(L.context, shortcode)
    L.download_post(post, target=save_dir)
    print(f"CAPTION:{post.caption or ''}")
    print(f"LIKES:{post.likes or 0}")
    print(f"COMMENTS:{post.comments or 0}")
    print(f"TYPENAME:{post.typename}")
    print(f"DATE:{post.date_local}")
    print(f"OWNER:{post.owner_username}")
    print(f"IS_VIDEO:{post.is_video}")
    try:
        print(f"VIEWS:{post.video_view_count or 0}")
        print(f"VIDEO_DURATION:{post.video_duration or 0}")
    except Exception:
        pass
    # Dump top comments to a file (engagement intel)
    try:
        with open(save_dir / f"{shortcode}_comments.txt", "w", encoding="utf-8") as cf:
            n = 0
            for c in post.get_comments():
                cf.write(f"[{c.likes_count} likes] @{c.owner.username}: {c.text}\n")
                n += 1
                if n >= 60:
                    break
        print(f"COMMENTS_SAVED:{n}")
    except Exception as ce:
        print(f"COMMENTS_ERROR:{ce}")
    print("DONE")
except Exception as e:
    print(f"ERROR:{e}")
```

Save as `C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\dl_post.py` then run:

```bash
python "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\dl_post.py" SHORTCODE
```

If output contains `ERROR:LoginRequiredException` → post is private. Inform user: "Post is private. Need Instaloader login. Say 'login needed' to continue." Then add `L.interactive_login("jaysoncadiz1030@gmail.com")` before the try block and re-run.

---

### STEP 3 — Locate Downloaded Files

After download, list files matching the shortcode:

```powershell
Get-ChildItem "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\" | Where-Object { $_.Name -like "*SHORTCODE*" }
```

Expected files:
- `SHORTCODE.jpg` or `SHORTCODE.mp4` — main media
- `SHORTCODE.txt` — caption text
- `SHORTCODE_comments.txt` — top comments (engagement intel — read in STEP 4f)
- `SHORTCODE_1.jpg`, `SHORTCODE_2.jpg` etc. — carousel slides

---

### STEP 4 — Analyze Media

**For IMAGE posts (`.jpg`, `.png`, `.webp`):**

Use the Read tool on each image file path. Claude will see the image visually.

Observe and note:
- What is shown (subject, objects, people, setting, scene)
- Color palette (dominant colors, mood)
- Text overlays (exact text if present)
- Design elements (filters, framing, composition style)
- Content type (product shot, lifestyle, UGC, graphic, meme, etc.)

**For VIDEO posts (`.mp4`) — DEEP READ (Gemini-style):**

Goal: understand what the video is ABOUT, not just look at stills. Watch it scene-by-scene.

**4a. Get video duration:**

```bash
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\SHORTCODE.mp4"
```

**4b. Extract 1 frame per second** (dense sampling — every second of the video becomes a readable image):

```bash
ffmpeg -i "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\SHORTCODE.mp4" -vf "fps=1" "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\sec_%03d.jpg" -y
```

For videos longer than 40 seconds, use `fps=1/2` (1 frame every 2 seconds) to keep frame count manageable.

**4c. Read every frame in order** (`sec_001.jpg`, `sec_002.jpg`, ...). For each frame note: what is happening, what changed from the previous frame, on-screen text, camera move.

**4d. Extract audio + transcribe** (the video is ABOUT what is said + shown):

```bash
ffmpeg -i "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\SHORTCODE.mp4" -vn -ar 16000 -ac 1 "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\audio.wav" -y
```

Transcribe with local Whisper (already in system per memory — `~/.cache/whisper`):

```bash
whisper "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\audio.wav" --model base --output_dir "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp" --output_format txt
```

Read `audio.txt` — this is the spoken content / dialogue / voiceover.

**4e. Build the video understanding:** Combine frame-by-frame visuals + transcript + caption into a single coherent understanding of what the video shows and says.

**4f. Read the comments** (`SHORTCODE_comments.txt` — saved by STEP 2). The comments are engagement intel — they reveal what the audience actually reacted to, what they asked, the sentiment. Read the file and note:
- Sentiment split (positive / neutral / negative %)
- Recurring themes (what people keep saying)
- Questions asked (price, specs, availability — buying-intent signals)
- Top comment + why it landed
- Any criticism or "AI slop" / fake call-outs

**Fallbacks:**
- ffmpeg missing → analyze thumbnail `.jpg` only. Tell user: "ffmpeg not installed — analyzing thumbnail only. Install: `winget install ffmpeg`"
- Whisper missing or video has no speech → skip transcript, rely on frames + on-screen text + caption. Note: "No audio transcript — video has no speech or Whisper unavailable."

---

### STEP 5 — Output Analysis Card

After reading all media + comments, output this structured report. EVERY section is mandatory for video/reel posts — do not skip any.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📸 IG REEL ANALYSIS — DEEP REVERSE-ENGINEER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

POST INFO
  Account:    @{owner}  ({follower count if known})
  Date:       {date}
  Type:       {image/video/reel/carousel}
  Likes:      {likes}   Comments: {comments}   Views: {views}
  Eng. rate:  {likes ÷ views as % — or "n/a"}
  URL:        {original_url}

CAPTION
  {full caption, formatted cleanly}

HASHTAGS
  {comma-separated list — note count + quality (lazy/strategic)}

WHAT THIS IS ABOUT  (one-paragraph summary — like Gemini)
  {2-4 sentences: core subject, message, purpose. For video: the
   story start to finish.}

VIDEO BREAKDOWN  (scene by scene)
  0:00-0:0X  {visual + on-screen text + spoken line}
  ...        {continue for full duration}

SPOKEN / AUDIO
  Transcript:   {full Whisper transcript, or "no speech / music only"}
  Audio style:  {voiceover / dialogue / music-only / trending sound}
  Music role:   {how the track drives pacing / emotion / beat-sync}

CINEMATIC CAMERA & SHOT ANGLES  (list every angle used)
  {per shot — name the angle + lens feel + movement, e.g.:
   - Macro detail, slow push-in
   - Low front 3/4, ground level, slow arc
   - Front-on symmetrical hero, locked-off
   - Tracking pan, lateral
   ... use the 18-angle automotive grammar}
  Camera work verdict: {amateur / competent / pro-cinematic}

TRANSITIONS  (type of every cut/transition)
  {list each — hard cut / match cut / whip pan / speed ramp /
   morph / mask reveal / J-cut / beat-synced cut / crossfade}
  Transition verdict: {basic / clean / advanced editing}

PACING / PHASING / RHYTHM
  Avg shot length:  {X seconds}
  Cut frequency:    {fast / moderate / slow}
  Beat-sync:        {yes/no — cuts land on music beats?}
  Energy curve:     {how energy rises/falls across the reel}
  Pattern interrupt: {every X sec — or "none"}

COLOR GRADING
  Dominant colors:  {3-5 colors}
  Grade style:      {teal-orange / monochrome / muted / crushed
                     blacks / warm / cold / film-emulation}
  Contrast:         {high / medium / flat}
  Accent pop:       {is one color isolated? which?}
  Grade verdict:    {flat-ungraded / decent / pro color grade}

FEEL & MOOD
  Feel:   {2-3 adjectives — the physical sensation watching it}
  Mood:   {2-3 adjectives — the emotional tone}
  What makes it feel good to watch:
          {the specific satisfaction triggers — smooth motion,
           texture ASMR, symmetry, reveal payoff, beat-sync,
           gloss/reflection, clean composition}

VISUAL CONTENT
  What's shown:   {detailed description}
  Setting/Scene:  {location/environment}
  People:         {yes/no — describe if yes}
  Products:       {what's visible}
  On-screen text: {all text in order, or "none"}
  Subject/model:  {for cars — exact model + why that model matters
                   to the performance}

CONTENT STRATEGY
  Content type:   {showcase / lifestyle / BTS / testimonial / etc.}
  Hook (0-3s):    {what grabs attention — and how strong, 1-10}
  Retention:      {what keeps the viewer to the end — open loops,
                   reveal tease, escalation — rate 1-10}
  CTA:            {CTA in caption/visual — and how strong, 1-10}
  Engagement bait: {question / emotion / aspiration / controversy}

COMMENTS ANALYSIS  (from SHORTCODE_comments.txt)
  Total read:     {n}
  Sentiment:      {positive % / neutral % / negative %}
  Recurring themes: {what people keep saying}
  Buying-intent:  {questions about price/specs/availability — count}
  Top comment:    "{text}" — {why it landed}
  Criticism:      {any negative / AI-slop call-outs — or "none"}

━━━ WHY IT PERFORMED — ATTRIBUTION ━━━
Percentage contribution of each aspect to the overall performance.
MUST total 100%. Be honest — if it's mostly the follower base,
say so.

  Follower base / account reach ......  {XX}%
  Edit quality / professionalism .....  {XX}%
  Hook strength ......................  {XX}%
  Retention / pacing .................  {XX}%
  Car model / subject desirability ...  {XX}%
  Color grading / visual polish ......  {XX}%
  Music / audio choice ...............  {XX}%
  CTA / caption ......................  {XX}%
  Trend / timing / luck ..............  {XX}%
                                       ----
                              TOTAL =  100%

  CONCLUSION — why it got the likes:
  {2-4 honest sentences. Is it mainly the big follower count?
   Or genuinely a great edit? Did the car model carry it? Was
   the hook the real engine? State the single biggest driver.}

PSYCHOLOGY — REVERSE-ENGINEERED
  Mental triggers pulled: {aspiration / status / desire / curiosity
   gap / FOMO / beauty / tribe-belonging / ASMR-satisfaction}
  Why the viewer double-taps: {the actual subconscious reason}
  Dopamine beats: {where the satisfaction hits land}

HOW IT WAS PLANNED & MADE  (production reconstruction)
  {Reverse-engineer the shoot + edit plan as if writing the brief:
   - Pre-production: shot list intent, location, car prep
   - Production: gear likely used, lighting setup, # of setups
   - Post: edit order, grade, music pick, transitions
   - Est. effort level: {hours / team size / budget tier}}

FOR JAYSON — APPLY THIS
  What works here:   {1-2 specific techniques worth stealing}
  Adapt for cars:    {how to apply to his automotive content +
                      which Method 1 / Nano Banana / Kling steps}
  Avoid:             {anything not fitting Jayson's style}

VERDICT
  Worth analyzing?  YES / MARGINAL / NO
  Why:              {one honest sentence}
  Replicable?       {can Jayson make something this good with
                     his tools — YES / PARTIALLY / NO + why}
  Save for swipe?   YES / NO — {reason}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

### STEP 6 — SAVE THE ANALYSIS (MANDATORY — never skip)

Every analysis is recorded permanently. After outputting the card in chat, ALSO save it to disk.

**Archive folder:** `C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\reel-analysis\`

**6a. Save the full analysis card** as a markdown file:
```
C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\reel-analysis\{date}_{owner}_{shortcode}_{short-slug}.md
```
Example: `2026-05-19_cc-premiumcars_DXhB6VNAHtM_porsche-gt3rs.md`
Write the entire analysis card content (every section) into this file.

**6b. Append one line to the master index** `reel-analysis\INDEX.md` (create if missing):
```
| {date} | @{owner} | {shortcode} | {likes} likes / {views} views | {top driver} | {worth: YES/MARGINAL/NO} | [file](./{filename}) |
```
Index header (only when first creating the file):
```
# Reel Analysis Index
| Date | Account | Shortcode | Performance | Top Driver | Worth | File |
|---|---|---|---|---|---|---|
```

**6c. Confirm to Jayson:** state the saved file path so he knows it's recorded.

This is non-negotiable — Jayson's standing order: every reel analysis must be recorded, never just printed to chat.

---

## Multiple Posts (Batch Mode)

If user pastes multiple URLs (one per line), run Steps 1–5 for each URL sequentially. Output one analysis card per post. After the last card, add:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BATCH SUMMARY ({n} posts)
  Common themes:    {patterns across all posts}
  Top technique:    {most repeated winning element}
  Your play:        {what Jayson should try based on batch}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## STEP 7 — Cleanup (AUTOMATIC — never ask)

Once STEP 6 has saved the analysis to the archive, the temp files are no longer needed. Delete them automatically — do NOT ask Jayson. Standing order: analysis saved = temp auto-wiped, no prompt.

```powershell
Remove-Item "C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\sec_*.jpg","C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\dvd_*.jpg","C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\*.mp4","C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\*.wav","C:\Users\jayso\OneDrive\Desktop\IG_Analyze_Temp\audio*.txt" -Force -ErrorAction SilentlyContinue
```

Keep `dl_post.py` (reused next run). Only delete if STEP 6 save succeeded — if the archive write failed, keep temp files and tell Jayson.

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `LoginRequiredException` | Post is private — ask user if they want to log in |
| `QueryReturnedNotFoundException` | Shortcode wrong — ask user to re-paste URL |
| `TooManyRequestsException` | Instagram rate-limit — wait 60 seconds, retry once |
| `ProfileNotExistsException` | Account name wrong (Mode B) — re-confirm username |
| ffmpeg / ffprobe not found | Fall back to thumbnail. Tell user how to install ffmpeg |
| `whisper` not found | Skip transcript — analyze frames + on-screen text + caption only |
| `COMMENTS_ERROR:Login required` | Instagram now gates comments behind login. Note total comment count from metadata; mark COMMENTS ANALYSIS as "login-gated — N total, not readable". Offer: "Say 'login needed' to fetch comments." |
| Too many frames extracted | Video long — re-run STEP 4b with `fps=1/3` or `fps=1/5` |
| No image file after download | Check for `.webp` extension too. Run `dir IG_Analyze_Temp` |

---

## Dependencies

- `instaloader` — already installed (shared with ig-downloader skill)
- `ffmpeg` + `ffprobe` — video frame extraction + duration. Install: `winget install ffmpeg`
- `whisper` (openai-whisper) — audio transcription. Already in system (`~/.cache/whisper`). Install: `pip install openai-whisper`
- Claude vision — built-in (Read tool reads image files visually)
- Apify MCP / firecrawl — optional, for cross-platform video locating (Mode B topic search)
