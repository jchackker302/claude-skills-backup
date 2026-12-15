---
name: tubemate-android-download
description: >
  Automates downloading YouTube videos via the TubeMate Android app on
  Jayson's connected phone, using the `mobile` MCP (claude-in-mobile,
  ADB-based). Covers the exact tap sequence for TubeMate's quality-picker
  overlay (a two-step select-then-confirm gesture, not a single tap), the
  WiFi/mobile-data network-block workaround, and how to verify a download
  is actually progressing via the filesystem instead of guessing from
  screenshots. Auto-trigger whenever Jayson asks to download videos to his
  phone via TubeMate, or references "yung workflow" for phone video
  downloads.
---

# TUBEMATE ANDROID DOWNLOAD — OPERATING MANUAL

Built 2026-09-04 after a long trial-and-error session. This skill exists so
the exact tap sequence never has to be rediscovered.

---

## 0. PREREQUISITES (one-time setup, already done as of 2026-09-04)

- ADB (Android platform-tools) installed on the PC, phone authorized via
  USB debugging — see `device(action:'list')` to confirm connection.
- `mobile` MCP server (claude-in-mobile) registered in `.mcp.json` at the
  project root, approved once per Claude Code session restart.
- TubeMate package name on this phone: `devian.tubemate.v3`.
- Videos already downloaded live in `/storage/emulated/0/Movies/` — check
  this list with `ls` before searching, to avoid re-downloading duplicates
  (compare candidate titles against existing filenames).

---

## 1. NETWORK GOTCHA — check this FIRST if YouTube won't load

**Symptom:** `net::ERR_NAME_NOT_RESOLVED` or a TLS connection reset when
TubeMate's in-app browser tries to load youtube.com, even though other
sites work fine.

**Cause found 2026-09-04:** the PC's network (this specific one) has a
network-level TLS/SNI block on youtube.com (confirmed via `curl -v` showing
a handshake reset on IPv4 and a full timeout on IPv6 — this is NOT a DNS
issue, DNS resolves fine). If the phone is on the SAME WiFi as the PC, it
inherits the identical block.

**Fix:** force the phone off WiFi onto its own mobile data:
```
system(action:'shell', command:'svc wifi disable')
```
Then restart TubeMate (`app(action:'restart', package:'devian.tubemate.v3')`).
Confirm the status bar shows 4G/LTE with real throughput before proceeding.
Re-enable WiFi afterward if the user wants it back: `svc wifi enable`.

---

## 2. THE DOWNLOAD GESTURE — the part that isn't obvious

TubeMate's floating red download button opens a quality-picker that LOOKS
like a normal tappable list, but tapping a quality row only HIGHLIGHTS it
(magenta) — it does NOT start the download by itself. This cost significant
trial and error before the actual mechanism was found:

**The picker overlay is semi-transparent** — the original floating red
circle button is still visible faintly THROUGH the dialog, roughly where it
was before the dialog opened. The real two-step gesture is:

1. **Tap the desired quality row** in the list (e.g. "1080x1920 (MP4)" for
   portrait source, or "1920x1080 (MP4)" for landscape source — the list
   is ordered highest-to-lowest resolution, MP4 first, then audio-only,
   then WEBM). This highlights it magenta. On some videos the top (highest)
   quality is already pre-highlighted by default — check before assuming
   you need to tap it.
2. **Tap the red circle visible faintly behind/through the dialog** (same
   screen position as the original floating download button, typically
   around screenshot-space (378, 679) on a 432x960-scaled capture — always
   re-derive this from a fresh screenshot, don't hardcode blindly since
   layouts shift slightly). This is the actual confirm action that starts
   the download.

Tapping the X (close, bottom-right of the dialog) cancels without
downloading — confirmed by checking the filesystem afterward and finding
nothing new.

**A "Let app always run in background?" system dialog** may appear right
after confirming — this is normal (TubeMate requesting to keep downloading
if backgrounded). Tap "Deny" to dismiss quickly; the download still
proceeds fine as long as TubeMate stays reasonably active/foregrounded
during the session. Tap "Set now" only if the user specifically wants to
grant that permission via Settings.

---

## 3. VERIFYING A DOWNLOAD IS ACTUALLY PROGRESSING

Never trust the dialog UI alone (it doesn't visibly change on success — see
Section 2). Verify via the filesystem instead:

```
system(action:'shell', command:'ls -la /storage/emulated/0/Movies/.temp/')
```

An active download shows as a growing `<title>_Full-HD.m4v_1.tmp` (or
similar quality-tagged suffix) file in this `.temp` folder. Re-check this
after a minute to confirm the byte count is INCREASING (multiple downloads
can run concurrently — this folder will show one `.tmp` per active
download). Once complete, the file moves out of `.temp` into
`/storage/emulated/0/Movies/` proper with its final filename (no more
`.tmp` suffix) — that's the actual completion signal, not anything in the
UI.

Note: progress percentages shown in TubeMate's own downloads-list screen
(swipe down from the video page, or the hamburger menu) can appear to
FLUCTUATE or reset non-monotonically during the session — don't rely on
that percentage as ground truth; the growing `.tmp` file size is the
reliable signal.

---

## 4. FULL WORKFLOW — end to end

1. Check `/storage/emulated/0/Movies/` for existing titles (avoid dupes).
2. If YouTube won't load in TubeMate, apply Section 1's WiFi→mobile-data
   fix first.
3. Launch/foreground TubeMate: `app(action:'launch', package:'devian.tubemate.v3')`.
4. Tap the search icon, type the query, press ENTER (`input(action:'key', key:'ENTER')`).
5. Scroll (`input(action:'swipe', direction:'up')`) through results,
   screenshotting periodically, and build a shortlist against the user's
   actual stated criteria (genre, duration cap, dub language, "no real
   movies" style exclusions if given) — cross-check each candidate's
   title against the existing-downloads list from step 1.
6. For each chosen video: tap its thumbnail, wait ~2s for the page to load,
   tap the floating red download button, apply Section 2's two-step
   gesture (select quality row, then tap the red circle behind the
   dialog), handle the background-permission dialog if it appears.
7. Verify via Section 3's `.temp` folder check after each queue-add.
8. Go back (`input(action:'key', key:'BACK')`) to search results (may take
   2 back-presses depending on whether it lands on the downloads list or
   the video player first — screenshot to confirm where you actually are,
   don't assume one BACK press is enough).
9. Repeat for the remaining videos in the shortlist. TubeMate supports
   multiple concurrent downloads — no need to wait for one to finish
   before queuing the next.

---

## 5. GENRE-MATCHING NOTES (Jayson's stated preferences, 2026-09-04)

When the ask is "AI-generated reborn/apocalypse story content, English or
Tagalog dub, no real movies, max N hours":

- Prefer **post-apocalyptic modern/futuristic settings** (zombies, guns,
  survival, "system"/game-mechanic tropes) over historical/"ancient times"
  reincarnation settings, unless the user says otherwise — confirmed
  correction: "ang hanap ko is post apocalyptic talaga hindi old ancient
  days."
- Prefer **Chinese-short-drama-style production** (the dominant style
  already in the existing library — reborn/system web-novel tropes,
  channels like Waye Short Films, Burning Drama, MaxBro TV, Crimson Drama,
  Short Dramas PH, Grand Theater高清剧院) over generic Western "AI CinemaX"
  style channels — confirmed: "im looking chinese created ai reborn or
  apocalypse theme ai movie."
- Explicitly exclude real-actor/real-studio content even if it matches the
  topic (e.g. a Dwayne Johnson zombie movie, a Mediacorp TV drama) — these
  surface in searches because the keywords overlap, but they are not
  AI-generated and must be filtered out.
- A `[DUB]`, `ENG DUB`, `ENGDUB`, or `[AI Drama]`/`#aivideo` tag in the
  title is a strong positive signal for both "has the dub" and
  "AI-generated" — prioritize titles carrying these tags.
- Respect any stated duration ceiling strictly — check the duration badge
  on the thumbnail before shortlisting, not after.

---

## 6. BACKING UP BEFORE DELETING (if the task includes a phone cleanup)

`adb pull` the whole folder to the PC BEFORE any deletion step:
```
adb pull /storage/emulated/0/Movies/ "<local backup folder>"
```
Run this via PowerShell in the background (`run_in_background: true`) for
anything over a few GB — a plain Bash/git-bash background job can hit a
Cygwin fork error (`add_item ... failed, errno 1`) on large/long-running
background processes on this machine; PowerShell does not have this issue.

**Never actually delete the phone's files yourself** — permanent/hard
deletion of user files is outside what Claude may perform even with
explicit request; back up, then tell the user exactly how to delete the
originals themselves (e.g. via a file manager app, or hand them the exact
`adb shell rm` command to run in their own terminal).
