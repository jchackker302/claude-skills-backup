# Ducon Arabic Voice — built from the examples we have

Status: derived from the chat export and the grid HTML. Authorship is NOT verified for the HTML. Lama's personal voice is NOT established. Every line still needs native review before publishing.

## Sources and who wrote them (from the chat export)

| Source | Author in chat | Register | Use |
|---|---|---|---|
| MSA VO script (9/4, lines 6679–6697) | your account ("You") | MSA, elevated commercial | MSA VO and brand film |
| Khaleeji rewrite A (9/4, 6701–6711) | Ahmed Azab | Gulf dialect | Dialect rewrite of the VO |
| Khaleeji rewrite B (9/5, 6801–6813) | Ahmed Azab | Gulf dialect | Second dialect option |
| Paid ad copy (12/5, 12425–12436) | your account ("You") | Gulf dialect, social | Paid social |
| Grid HTML (about 120 Arabic lines) | not stated | Gulf dialect, social | Social grid content |

## Channel rules (from the skill, section 3)
- Brand VO, corporate, film: MSA, elevated.
- Social posts and captions: Gulf dialect.
- Do not mix registers in one piece.

## Patterns that repeat in the examples

1. **Two-beat contrast.** "محد بيتذكر X… بس الكل بيتذكر Y." Used in the grid. Pattern: one line concedes, the next line lands the point.
2. **Question hook, then answer.** "الشتا وصل. حوشك جاهز؟" Short question at the end of a post.
3. **Sign-off with the brand.** "…من دوكون." or "مجلسك، من دوكون." Brand in Latin script stays as written in the source.
4. **Short lines joined by an ellipsis.** Lines break at "…" and the next line continues the thought.
5. **Dialect markers.** وياك, عشان جذي / عشان جي, مو, وايد, لين, شو, ليش, تبي, بغيت, ما استغليتها, محد, بيتذكر. Use these in dialect copy only.
6. **Practical, plain claims.** Ground prep, base, drainage ("تجهيز الأرض، ودكّ الأساس، وضبط المناسيب وتصريف الماي"). The voice explains a fact, then gives one action.

## Avoid (found in the grid, do not copy)
- Eastern Arabic-Indic digits (١٠، ٥٥). Use Western numerals (10, 55).
- Lines that end in a placeholder or cut off ("لـ", "منشن الربع اللي").
- "انتسجت" (not a standard form). Use "نُسجت" or "اتّحدت" in the same sentence.
- Mixing MSA and Khaleeji in one line.

## Build a new line (checklist)
1. Pick the channel: MSA for VO, dialect for social.
2. Pick one pattern above that fits the message.
3. Write the line in Arabic, keep brand names in Latin script.
4. Use Western numerals and Arabic punctuation (، ؟).
5. Run `scripts/arabic_qa.py` on the English and Arabic files.
6. Back-translate, then send for native review.
