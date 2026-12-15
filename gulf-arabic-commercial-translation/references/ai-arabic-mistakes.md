# Common mistakes in AI-generated Arabic, and the gate that catches each

Use this list when reviewing any Arabic draft, whether it came from an AI model, a
translation tool, or a human. "Auto" means `scripts/arabic_qa.py` catches it. "Manual"
means a reviewer must check it, because it needs meaning or grammar judgment.

| # | Mistake | Example (wrong → right) | Gate | Check |
|---|---|---|---|---|
| 1 | Hamza dropped on alef | انا → أنا · الى → إلى · اكثر → أكثر · انتم → أنتم · لان → لأن | G6 | Auto (clear list) |
| 2 | Tatweel used to stretch words | المـطـبـخ → المطبخ | G5 | Auto |
| 3 | Same word twice in a row | في في → في | G5 | Auto |
| 4 | English punctuation | , → ، · ? → ؟ | G4 | Auto |
| 5 | Space before Arabic comma or question mark | نعم ، → نعم، | G4 | Auto |
| 6 | Doubled or broken punctuation | ،، · ؟؟ · double spaces | G4 | Auto |
| 7 | Eastern digits where Western are the house style | ١٢٣ → 123 | G2 | Auto |
| 8 | Number in English missing from Arabic | "3 projects" → no ٣/3 in Arabic | G2 | Auto |
| 9 | Brand or term altered or transliterated | Ducon Outdoor Living → ديكون أوتدور ليڤينغ | G3 | Auto |
| 10 | Unfinished line or placeholder | "طرّش صورة حوشك لـ" | G1 | Auto |
| 11 | Missing translation for a cue | empty Arabic cell | G1 | Auto |
| 12 | Stock AI phrasing | في عالم اليوم · بلا شك · في الختام · تقوم بعملية التصميم (use: نصمم) | G7 | Auto (warn; rewrite) |
| 13 | Calque of English structure | "من أجل أن" stacked · "يعتبر" everywhere · "تقوم ب" + noun | G7 | Auto (warn) |
| 14 | Overlong line for voiceover | 30+ words in one cue | G9 | Auto (warn) |
| 15 | Line opens with bare و (English "And") | "و نحن..." chained sentences | G9 | Auto (warn; prefer لذلك or a real connector) |
| 16 | Too slow for the cue (reading speed) | > 17 chars/sec in timed SRT | G9 | Auto (timed mode) |
| 17 | MSA and Khaleeji mixed in one piece | بس + لذلك in the same script | G8 | Auto (warn) |
| 18 | Heavy diacritics that read as textbook | 6+ harakat in one line | G5 | Auto (warn) |
| 19 | Latin word in Arabic that should be Arabic | "Booking" where Arabic exists | G5 | Auto (warn; confirm) |
| 20 | Number–noun agreement (3–10 take the opposite gender) | خمسة شركات → خمس شركات (شركات is feminine) | G10 | Manual |
| 21 | Gender of the addressee or the verb | أنتَ by default when audience is mixed | G10 | Manual (SKILL section 5) |
| 22 | ة / ه and ى / ي endings swapped | الساحه → الساحة · المدرسه → المدرسة | G10 | Manual |
| 23 | Wrong case ending that changes meaning | ambiguous unvocalized word | G10 | Manual (SKILL section 9 rule 3) |
| 24 | Stacked genitives (إضافات) that are hard to say aloud | 4+ in a row | G10 | Manual (read-aloud test) |
| 25 | Hypercorrection: obscure word where a plain one works | "ينبري" for "يبدأ" | G10 | Manual |
| 26 | Meaning drift vs the English | softer or harder claim than source | G10 | Manual (back-translation) |
| 27 | Unintended connotation in Gulf usage | religious or slang overtone | G10 | Manual |
| 28 | Dialect words slipped into MSA copy | "شي" in a formal line | G8 | Auto when listed; otherwise Manual |

## Gate definitions

- **G1 STRUCTURE**: same number of lines or cues in EN and AR; every cue has Arabic; no placeholder.
- **G2 NUMBERS**: every number in EN appears in AR; Western numerals by default.
- **G3 TERMS**: brand and `--keep` terms appear exactly as written.
- **G4 PUNCTUATION**: Arabic marks only; no space before them; no doubled marks.
- **G5 SCRIPT HYGIENE**: no tatweel inside words; no repeated words; no heavy harakat; Latin words flagged.
- **G6 ORTHOGRAPHY**: the clear hamza omissions above. Only a short list is automated on purpose, to avoid false alarms.
- **G7 AI-TELL PHRASES**: stock phrases from the table; warn, then rewrite around the meaning.
- **G8 REGISTER**: no mixing of MSA and Khaleeji in one line or one file.
- **G9 READABILITY**: reading speed (timed mode), line length, opening connector.
- **G10 NATIVE + BACK-TRANSLATION (manual, always required)**: the script never passes this gate.

## Result rules (how results are processed)

1. Run the script. Any FAIL means status is **DRAFT**. Fix the cue, re-run, repeat until no FAIL.
2. WARN is not a pass in production. Each warning is either fixed or explicitly accepted in the
   review note with a reason.
3. Only when all automated gates PASS: write a back-translation (EN from the Arabic) and compare
   it with the source. Status becomes **BACK-CHECKED**.
4. Only when a native reader signs off on G10 items 20–27 for that file: status becomes
   **NATIVE APPROVED**. Record the reviewer's name and date in the file. The script cannot set this.
5. Save the `--report` JSON next to the deliverable so each run is traceable.

## Limits

The script checks form, not meaning. It cannot confirm that Arabic is fluent, correct in
case endings, or faithful to the English. Those depend on G10. An AI draft that passes all
automated gates can still be wrong in meaning.
