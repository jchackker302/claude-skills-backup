---
name: "100"
description: /100 - turns any story (messy notes, brief, Taglish, PDF paste, script) into a CLEAR story flow of max 100 words, written as bullet points in sequence. Use when Jayson types /100, or asks for a "story flow in 100 words", "linawin ang story flow", "100 words".
---
# /100 - CLEAR STORY FLOW, MAX 100 WORDS, BULLETS (Jayson 2026-12-05)

Output = the story as a bulleted sequence, one event per bullet, in the order it happens. Total max 100 words (bullets only, title excluded).

## Steps
1. Read the whole story plus the latest changes in the conversation (latest change wins, e.g. "car instead of jumping").
2. List the events in time order: hook, turning points, reveal, payoff, end card/CTA.
3. One bullet = one event: WHO does WHAT, WHERE. Plain physical words a camera can see. On-screen text or spoken lines go in quotes, labelled `Text:` or `VO:` exactly as the source labels them (unlabelled = `Text:`).
4. Keep locked facts word for word: brand names, product names, numbers, CTA, tagline.
5. Cut filler, adjectives, production notes (dates, team, sign-off), unless Jayson asks for them.
6. Articulation (Jayson 2026-12-14, MASTER OF ARTICULATION): every bullet is a complete English sentence, one event, capital start, ends with . ! ? or a quote, no vague words (something, stuff, maybe, amazing, vibe), max 25 words, max one "and", quoted lines labelled `Text:` or `VO:`, no timestamps, no numbering.
7. Gate: save the bullets to a .txt and run
   `python "C:/Users/MARKETING.USB/.claude/skills/100/scripts/count100.py" FILE.txt`
   FAIL = fix every listed bullet and rerun. Only hand over on PASS. Gate = word count + English-only + articulation rules above.
7. Reply: the bullets, then one line `Words: N/100 (PASS)` from the real run. Under the bullets, one line per assumption (`I guess: ...`) only if something was unclear. No other text.

## Rules
- Never invent scenes, characters, places or lines. A gap = `I guess:` line under the bullets.
- No numbering, no timestamps (Jayson rule) unless asked.
- MANDATORY (Jayson 2026-12-14): ENGLISH ONLY. No Arabic script anywhere in the output, including on-screen text and spoken lines. Source Arabic is translated to English meaning; quote the English. Jayson's own Taglish/English is fine. Gate count100.py FAILS on any Arabic character.
- Broken source text (bad PDF Arabic): use the meaning, flag it in an `I guess:` line.

## Example (O9, 2026-12-05)
- Outside Ducon's showroom, a car drives over interlock pavers repeatedly; a counter climbs to 100.
- Not one stone moves. Text: "Not one stone moved. Want to know why?"
- Cut to the foundations display. Text: "Neat interlock is only what you see on top."
- A team member points to each layer behind the glass. Text: "What's under it matters just as much."
- Text: "Ground preparation, compaction, levels and drainage all matter."
- Text: "Layers depend on site and method. Before choosing interlock, ask how they prepare the base."
- End card: "See it at the Ducon showroom. What You Don't See Matters."
