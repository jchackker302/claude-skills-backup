"""Regression tests for scripts/arabic_qa.py. Run: python -m unittest discover -s tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import arabic_qa as qa  # noqa: E402

KEEP = qa.DEFAULT_KEEP

EN_MSA = [
    "Building an outdoor space can feel like a lot, different people, different decisions, all for one part of your home.",
    "We just think it doesn't have to be that way.",
    "So we handle the whole thing together with you — the design, the ground, the shade, the kitchen, the water — one plan, from start to finish.",
    "Not because we know best. Because it's easier for everyone when one team is paying attention to how it all fits together.",
    "You don't have to manage anyone. You don't have to chase updates. We're just here, doing the work, so you don't have to think about it.",
    "Ducon Outdoor Living.",
    "Think of us less like a company you hired, and more like someone on your side, making sure this turns out right.",
]
AR_MSA = [
    "إعداد المساحة الخارجية لمنزلك قد يبدو عبئًا كبيرًا — أشخاص مختلفون، وقرارات لا تنتهي، من أجل جزء واحد فقط من بيتك.",
    "ونحن نؤمن بأن الأمر لا يجب أن يكون بهذا التعقيد.",
    "لذلك نتولى كل شيء معك، خطوة بخطوة — التصميم، الأرضية، التظليل، المطبخ الخارجي، والمياه — بخطة واحدة، من البداية حتى النهاية.",
    "ليس لأننا الأدرى بما تحتاجه، بل لأن الأمور تسير بسلاسة أكبر حين يتابع فريق واحد كل التفاصيل، ويحرص أن ينسجم كل جزء مع الآخر.",
    "لا داعي لأن تتابع أحدًا، ولا أن تسأل عن آخر التحديثات. نحن هنا فقط، ننجز العمل، لنُعفيك من عناء التفكير في أي شيء.",
    "Ducon Outdoor Living.",
    "لا تنظر إلينا كشركة استعنت بها فحسب، بل كطرف بجانبك، يحرص أن يخرج كل شيء كما ينبغي.",
]

EN_KH = EN_MSA[1:]
AR_KH = [
    "بس إحنا نشوف إن الموضوع ما يحتاج يكون بهالتعقيد.",
    "عشان جي، نتولى وياك كل شي — من التصميم، والأرضيات، والتظليل، والمطبخ الخارجي، والمياه — بخطة وحدة، من البداية لين النهاية.",
    "مو لأننا نعرف الأفضل، لكن لأن الأمور تكون أسهل على الكل يوم يكون في فريق واحد يتابع كل التفاصيل، ويتأكد إن كل شي متناسق مع بعضه.",
    "ما تحتاج تتابع ورا أي حد، ولا تحتاج تسأل عن كل تحديث. إحنا موجودين، ننجز الشغل عنك، عشان ما تشيل هم أي شي.",
    "Ducon Outdoor Living.",
    "فكر فينا مو بس كشركة تعاقدت وياها، لكن كأننا شخص من طرفك، واقف وياك، ويتأكد إن النتيجة تطلع مثل ما تتمنى.",
]


class ApprovedExamples(unittest.TestCase):
    def test_msa_script_passes_clean(self):
        errors, warnings, _ = qa.check(list(zip(EN_MSA, AR_MSA)), KEEP, 17, False)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_khaleeji_rewrite_passes_clean(self):
        errors, warnings, _ = qa.check(list(zip(EN_KH, AR_KH)), KEEP, 17, False)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])


class BrokenInput(unittest.TestCase):
    def test_english_punctuation_and_brand_and_digits(self):
        pairs = [("Ducon Outdoor Living launches 3 projects in 2026, call 800 555 or visit duconodl.com?",
                  "دوكون تطلق ٣ مشاريع في 2026, اتصل على 800 555 او زر الموقع؟")]
        errors, warnings, _ = qa.check(pairs, KEEP, 17, False)
        text = "\n".join(errors)
        self.assertIn("English comma or question mark", text)
        self.assertIn("brand/term 'Ducon Outdoor Living' from English missing", text)
        self.assertIn("brand/term 'duconodl.com' from English missing", text)
        self.assertTrue(any("Eastern" in w for w in warnings))

    def test_placeholder_line_is_error(self):
        errors, _, _ = qa.check([("Send us your photo.", "طرّش صورة حوشك لـ")], KEEP, 17, False)
        self.assertTrue(any("unfinished word or placeholder" in e for e in errors))

    def test_missing_translation_is_error(self):
        errors, _, _ = qa.check([("Hello there.", "")], KEEP, 17, False)
        self.assertTrue(any("Arabic missing" in e for e in errors))


class AIMistakeGates(unittest.TestCase):
    def run_one(self, en, ar):
        return qa.check([(en, ar)], KEEP, 17, False)

    def test_hamza_omission_is_g6_error(self):
        errors, _, _ = self.run_one("I am here.", "انا هنا.")
        self.assertTrue(any(e.startswith("G6 ") and "انا" in e for e in errors))

    def test_tatweel_stretch_is_g5_error(self):
        errors, _, _ = self.run_one("The kitchen.", "المـطـبـخ الخارجي")
        self.assertTrue(any(e.startswith("G5 ") and "tatweel" in e for e in errors))

    def test_repeated_word_is_g5_error(self):
        errors, _, _ = self.run_one("In the garden.", "في في الحديقة")
        self.assertTrue(any(e.startswith("G5 ") and "repeated" in e for e in errors))

    def test_space_before_arabic_comma_is_g4_warning(self):
        _, warnings, _ = self.run_one("Yes, we can.", "نعم ، نستطيع.")
        self.assertTrue(any(w.startswith("G4 ") and "space before" in w for w in warnings))

    def test_stock_ai_phrase_is_g7_warning(self):
        _, warnings, _ = self.run_one("Start your project.", "في الختام، ابدأ مشروعك.")
        self.assertTrue(any(w.startswith("G7 ") for w in warnings))

    def test_tashkeel_stripped_before_phrase_match(self):
        _, warnings, _ = self.run_one("Start your project.", "فِي الخِتَامِ، ابدأ مشروعك.")
        self.assertTrue(any(w.startswith("G7 ") for w in warnings))

    def test_leading_wa_is_g9_warning(self):
        _, warnings, _ = self.run_one("And so we begin.", "و نبدأ الآن.")
        self.assertTrue(any(w.startswith("G9 ") and "و" in w for w in warnings))

    def test_gate_summary_fails_on_error_only(self):
        errors, warnings, _ = self.run_one("I am here.", "انا هنا.")
        s = qa.gate_summary(errors, warnings, False)
        self.assertEqual(s["G6"]["status"], "FAIL")
        self.assertEqual(s["G1"]["status"], "PASS")

    def test_strict_turns_warning_into_fail(self):
        errors, warnings, _ = self.run_one("Start your project.", "في الختام، ابدأ مشروعك.")
        self.assertEqual(qa.gate_summary(errors, warnings, False)["G7"]["status"], "WARN")
        self.assertEqual(qa.gate_summary(errors, warnings, True)["G7"]["status"], "FAIL")


class TimedSRT(unittest.TestCase):
    SRT_EN = "1\n00:00:00,000 --> 00:00:02,000\nWe just think it doesn't have to be that way.\n"
    SRT_AR_FAST = ("1\n00:00:00,000 --> 00:00:02,000\n"
                   "ونحن نؤمن بأن الأمر لا يجب أن يكون بهذا التعقيد، والتفاصيل كلها تحتاج وقتا أطول بكثير.\n")

    def test_parse_srt(self):
        cues = qa.parse_srt(self.SRT_EN)
        self.assertEqual(len(cues), 1)
        self.assertAlmostEqual(cues[0][1] - cues[0][0], 2.0)

    def test_reading_speed_flags_long_line(self):
        en = qa.parse_srt(self.SRT_EN)
        ar = qa.parse_srt(self.SRT_AR_FAST)
        pairs = [(en[0][2], ar[0][2], en[0][1] - en[0][0])]
        _, warnings, _ = qa.check(pairs, KEEP, 17, True)
        self.assertTrue(any("chars/sec" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
