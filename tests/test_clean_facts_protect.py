import unittest

from helpers import fixture  # noqa: F401
from humanizer_omni import clean, facts
from humanizer_omni.protect import compare_structure, join_blocks, mask, parse_document


class CleanTests(unittest.TestCase):
    def test_dashes_quotes_invisible(self):
        out, rep = clean.clean("The plan \u2014 approved in May \u2014 starts now.\u200b \u201cOK\u201d\u2026", "en")
        self.assertEqual(out, 'The plan, approved in May, starts now. "OK"...')

    def test_code_and_urls_untouched(self):
        src = "Use `a \u2014 b` and see https://x.org/a\u2014b.\n\n```\nx = \"\u2014\"\n```\n"
        out, _ = clean.clean(src, "en")
        self.assertIn("`a \u2014 b`", out)
        self.assertIn("https://x.org/a\u2014b", out)
        self.assertIn('x = "\u2014"', out)

    def test_emoji_zwj_sequence_survives(self):
        fam = "\U0001F468\u200d\U0001F469\u200d\U0001F467"
        out, _ = clean.clean(f"Our family {fam} says hi.", "en")
        self.assertIn(fam, out)

    def test_persian_zwnj_kept_and_letters_fixed(self):
        out, rep = clean.clean("کتاب\u200cها را مي\u200cخوانم و كتابي هستند.\u200b", "fa")
        self.assertIn("\u200c", out)
        self.assertNotIn("\u200b", out)
        self.assertNotIn("\u064a", out)
        self.assertNotIn("\u0643", out)

    def test_french_spacing_kept(self):
        src = "Bonjour\u00a0! Le prix\u00a0: 12\u202f000 euros."
        out, _ = clean.clean(src, "fr")
        self.assertEqual(out, src)

    def test_russian_dash_kept(self):
        src = "Москва \u2014 столица России."
        out, _ = clean.clean(src, "ru")
        self.assertEqual(out, src)

    def test_swaps_are_opt_in(self):
        src = "We utilize it in order to win."
        self.assertEqual(clean.clean(src, "en")[0], src)
        self.assertEqual(clean.clean(src, "en", swap_words=True)[0], "We use it to win.")


class FactTests(unittest.TestCase):
    def test_lost_and_invented_numbers(self):
        a = "Sales rose 12% to $4,500 in 2023 (Smith, 2020) [4]. See https://ex.com/r."
        b = "Sales rose to $4,500 in 2023 and 9 new stores opened (Smith, 2020) [4]. See https://ex.com/r."
        r = facts.compare(a, b)
        self.assertFalse(r["ok"])
        kinds = {(e["kind"], "lost" in e) for e in r["errors"]}
        self.assertIn(("percentages", True), kinds)
        self.assertIn(("numbers", False), kinds)

    def test_number_words_and_persian_digits_match(self):
        self.assertTrue(facts.compare("We used three datasets.", "We used 3 datasets.")["ok"])
        self.assertTrue(facts.compare("گزارش ۱۲ صفحه است.", "گزارش 12 صفحه است.", "fa")["ok"])

    def test_certainty_drift_warns(self):
        r = facts.compare("The drug may reduce pain in some patients.", "The drug reduces pain.")
        self.assertTrue(any(w["kind"] == "certainty" for w in r["warnings"]))

    def test_quantity_hedges_need_a_number(self):
        r = facts.compare("I think about it. It is more than just a trend. About 40 people came.", "I consider it. It is a trend. 40 people came.")
        drift = [w for w in r["warnings"] if w["kind"] == "certainty"]
        self.assertEqual(len(drift), 1)
        self.assertIn("about + number: 1 -> 0", drift[0]["lost_hedges"])

    def test_citations_and_code(self):
        a = "As shown \\cite{lecun2015,he2016}, run `make test`."
        b = "As shown \\cite{lecun2015}, run make test."
        r = facts.compare(a, b)
        lost = {e["kind"] for e in r["errors"] if "lost" in e}
        self.assertTrue({"citations", "code"} <= lost)


    def test_contractions_are_not_new_names(self):
        a = "Hi Sarah, I wanted to reach out about the Q3 numbers.\n\nBest regards,\nAli"
        b = "Hi Sarah, and I'd like to talk about the Q3 numbers. I'm free, and It's fine, and Sarah's team agrees.\n\nBest regards,\nAli"
        r = facts.compare(a, b)
        added = [x for w in r["warnings"] if w["kind"] == "names" for x in w.get("added", [])]
        self.assertEqual(added, [])

    def test_real_new_name_still_flagged(self):
        r = facts.compare("The team approved the plan.", "The team, led by Michael Chen, approved the plan.")
        added = [x for w in r["warnings"] if w["kind"] == "names" for x in w.get("added", [])]
        self.assertIn("Michael Chen", added)


class ProtectTests(unittest.TestCase):
    def test_round_trip_markdown_and_latex(self):
        md = fixture("ai_blog.md")
        self.assertEqual(join_blocks(parse_document(md, "markdown")), md)
        tex = "\\documentclass{article}\n\\begin{document}\n\\section{Intro}\nText \\cite{a}.\n\n\\begin{equation}\nx=1\n\\end{equation}\nMore.\n\\end{document}\n"
        blocks = parse_document(tex, "latex")
        self.assertEqual(join_blocks(blocks), tex)
        self.assertTrue(any(b.kind == "latex" and "equation" in b.text and b.frozen for b in blocks))

    def test_mask_unmask(self):
        m = mask("See `x`, https://a.b, {name} and $y^2$ \\cite{k} [3].", latex=True)
        self.assertNotIn("https://", m.text)
        self.assertEqual(m.unmask(m.text), "See `x`, https://a.b, {name} and $y^2$ \\cite{k} [3].")
        self.assertEqual(m.missing(m.text), [])
        self.assertTrue(m.missing(m.text.replace("\u27e6P1\u27e7", "")))

    def test_structure_check(self):
        a = "# Title\n\nText [link](https://a.b).\n\n```\ncode\n```\n"
        b = "# Title changed\n\nText [link](https://a.b).\n\n```\ncode\n```\n"
        self.assertTrue(compare_structure(a, b, "markdown"))
        self.assertEqual(compare_structure(a, a.replace("Text", "Words"), "markdown"), [])


if __name__ == "__main__":
    unittest.main()
