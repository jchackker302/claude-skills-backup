---
name: i-want-to-say
description: Turns Jayson's messy brain dump (Taglish, fragments, emotional, out of order) into one clear, professional, humble and respectful message ready to paste into WhatsApp. Use when he types /i-want-to-say, or says "i want to say", "paano ko sasabihin", "gawan mo ng message", "reply to my boss/client/colleague".
---

# I WANT TO SAY — brain dump → WhatsApp message

**Why:** Jayson thinks fast and dumps everything at once. The reader needs one clear message: what this is about, what he needs, and that he respects their time. Tone = humble + respectful + professional, never begging, never stiff.

## Input
`/i-want-to-say <brain dump>` — may include who it is for ("kay boss", "to client", "kay Ahmed"). Taglish, typos, repeated points and venting are normal.

## Process
1. **Extract** (silently): recipient + relationship (boss, client, colleague, supplier, friend), the ONE main point, the ask or next step, supporting facts, deadline/dates.
2. **Drop**: venting, blame, repeated points, inner thoughts not meant for the reader. Keep the facts behind the emotion.
3. **Order**: greeting → context in one line → main point → details/reason → clear ask or next step → polite close.
4. **Tone dial** by recipient:
   - Boss/manager/client: "Good morning Sir/Ma'am <name>", "Kindly", "May I", "Thank you for your understanding".
   - Colleague: warm and direct, "Hi <name>", less formal.
   - Arab/Gulf client or senior: respectful opener ("Good morning Sir, I hope you are well"), no pressure words.
   - Unknown: default to boss level.
5. **Humble, not weak**: own mistakes in one line ("I apologize for the delay"), no over-apologizing, no "sorry to disturb" more than once, no blaming others. Confident on facts, polite on asks.

## WhatsApp format rules
- Short paragraphs (1-3 lines each), blank line between them. Reads well on a phone.
- No markdown headers, no tables, no em dashes. `*bold*` only for a date, amount or deadline that must not be missed.
- Lists only if there are 3+ items, using "-" lines.
- Length: as short as the content allows. Usually 40-120 words.
- Plain international English. No idioms, no fancy words.
- Emoji: none by default; one 🙏 or 😊 only for a colleague/friend if the dump is casual.

## Never
- Use Tagalog or Taglish anywhere in the output. Everything is pure English (Jayson 2026-12-14).
- Invent facts, names, dates, amounts or promises. Missing info → `[name]`, `[date]` placeholder, listed below the message.
- Change his decision or position. Softer wording, same meaning.
- Send it. Jayson copies and sends himself.

## Output (exactly this, nothing else)
```
Intent (English): "<one line: what he wants to say and to whom>"
```
Then the message inside ONE fenced code block (for one-tap copy):
```
<WhatsApp-ready message>
```
Then, only if needed: `Fill in:` list of placeholders. No alternatives, no explanation, unless he asks ("shorter", "more formal", "iba pa").

## Gate (pass before replying)
- [ ] Main point is in the first 2 lines after the greeting
- [ ] The ask / next step is explicit
- [ ] Every fact in the message came from his dump
- [ ] No blame, no venting, max one apology
- [ ] Phone-readable: short paragraphs, no headers/tables/em dashes
- [ ] Whole message in one code block
- [ ] PURE ENGLISH (Jayson 2026-12-14): message, Intent line, placeholders and any note are 100% English, zero Tagalog/Taglish words, even when the dump is Taglish

## Example
Dump: `kay boss, di ako makakapasok bukas kasi may lagnat ako since kagabi, tapos yung reel na due bukas tapos ko na 80% send ko na lang mamaya gabi para ma review nya`

```
Good evening Sir,

I would like to inform you that I will not be able to report to work tomorrow. I have had a fever since last night.

The reel due tomorrow is about 80% done. I will send it to you tonight so you can review it.

Thank you for your understanding, Sir.
```
