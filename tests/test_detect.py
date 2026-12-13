import unittest

from helpers import fixture  # noqa: F401  (sets sys.path)
from humanizer_omni import detect


class DetectTests(unittest.TestCase):
    def test_ai_text_scores_high_and_human_low(self):
        ai = detect.analyze(fixture("ai_blog.md"))
        human = detect.analyze(fixture("human_note.md"))
        self.assertGreaterEqual(ai["score"], 55, ai["fix_first"])
        self.assertLess(human["score"], 20, [h["match"] for h in human["hits"]])
        self.assertEqual(human["recommendation"], "no-edit")
        self.assertEqual(ai["recommendation"], "rewrite")

    def test_core_patterns_found_with_lines(self):
        r = detect.analyze(fixture("ai_blog.md"))
        ids = {h["id"] for h in r["hits"]}
        for pid in (4, 5, 7, 9, 21):
            self.assertIn(pid, ids)
        closer = next(h for h in r["hits"] if h["id"] == 5)
        self.assertEqual(closer["line"], 11)

    def test_code_blocks_are_ignored(self):
        r = detect.analyze(fixture("ai_blog.md"))
        self.assertFalse(any("keep this dash" in h["match"] for h in r["hits"]))

    def test_short_text_skips_statistics(self):
        r = detect.analyze("Great question! Here is the answer.")
        self.assertTrue(r["short_sample"])
        self.assertIn(1, {h["id"] for h in r["hits"]})
        self.assertNotEqual(r["verdict"], "Clean")

    def test_persian_detection_and_tells(self):
        r = detect.analyze(fixture("persian_ai.txt"))
        self.assertEqual(r["lang"], "fa")
        self.assertGreaterEqual(r["score"], 55)
        ids = {h["id"] for h in r["hits"]}
        self.assertTrue({4, 9, 17} <= ids, ids)

    def test_persian_zwnj_is_not_flagged(self):
        r = detect.analyze("کتاب\u200cها را می\u200cخوانم و آن\u200cها را دوست دارم.")
        self.assertEqual(r["stats"]["invisible"], 0)

    def test_zero_width_space_is_flagged(self):
        r = detect.analyze("This sentence has a hidden\u200b character in it, which nobody typed.")
        self.assertEqual(r["stats"]["invisible"], 1)

    def test_academic_mode_keeps_hedges(self):
        t = "The results could potentially suggest an effect. Samples were stored at -80 C. " * 3
        gen = {h["id"] for h in detect.analyze(t, "general")["hits"]}
        acad = {h["id"] for h in detect.analyze(t, "academic")["hits"]}
        self.assertIn(27, gen)
        self.assertNotIn(27, acad)

    def test_informal_mode_is_lenient(self):
        t = "honestly this place is the worst. waited 40 min — food cold. never again lol"
        r = detect.analyze(t, "informal")
        self.assertEqual(r["verdict"], "Clean")

    def test_overshoot_flags_choppy_formal_text(self):
        t = "We tested it. It worked. Mostly. We're happy. It's fast. Very fast. Gonna ship it. Can't wait!"
        r = detect.analyze(t * 4, "academic")
        self.assertTrue(r["overshoot"])

    def test_quoted_phrases_are_not_flagged(self):
        t = 'The guide warns against phrases like "let\'s dive in" and "a testament to" in reports.'
        self.assertFalse([h for h in detect.analyze(t)["hits"] if h["id"] in (7, 11)])
        self.assertEqual(detect.analyze("> In today's fast-paced world, it's not just X, it's Y.\n\nPlain text here.")["strong_tells"], 0)

    def test_sentence_without_letters_does_not_crash(self):
        detect.analyze("1. 2. 3. --- ... !!! ??? 42.\n\n* * *\n\nFine. Good. Done.")

    def test_chinese(self):
        t = "在科技飞速发展的今天，人工智能不仅是一种工具，更是一种全新的思维方式。值得注意的是，它为企业赋能，打造闭环。总而言之，让我们拭目以待。"
        r = detect.analyze(t)
        self.assertEqual(r["lang"], "zh")
        self.assertGreaterEqual(r["score"], 35)


if __name__ == "__main__":
    unittest.main()
