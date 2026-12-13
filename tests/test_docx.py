import os
import tempfile
import unittest

from helpers import MockServer
from humanizer_omni import docx_io, pipeline
from humanizer_omni.providers import CallOptions

try:
    import docx  # noqa: F401
    HAVE_DOCX = True
except ImportError:
    HAVE_DOCX = False


@unittest.skipUnless(HAVE_DOCX, "python-docx not installed")
class DocxTests(unittest.TestCase):
    def make(self, path):
        import docx
        d = docx.Document()
        d.add_heading("Remote work", level=1)
        d.add_paragraph("Moreover, companies that embrace flexible work arrangements are poised to unlock unprecedented levels of innovation, engagement, and growth. Furthermore, a 2023 survey of 1,200 employees found that 68% preferred hybrid schedules.")
        p = d.add_paragraph("This one has ")
        p.add_run("bold words").bold = True
        p.add_run(" inside, so it must be left alone. Moreover, it is a testament to care.")
        d.save(path)

    def test_read_and_rewrite_keep_formatting(self):
        with tempfile.TemporaryDirectory() as tmp, MockServer() as m:
            src, dst = os.path.join(tmp, "a.docx"), os.path.join(tmp, "a.humanized.docx")
            self.make(src)
            text = docx_io.read_text(src)
            self.assertIn("# Remote work", text)
            opts = pipeline.Options(call=CallOptions(provider="anthropic", base_url=m.url, api_key="k", retries=0))
            res = pipeline.rewrite_docx_file(src, dst, opts)
            rep = res["report"]
            self.assertEqual(rep["paragraphs_changed"], 1)
            self.assertTrue(any(r == "mixed formatting" for _, r in rep["skipped_paragraphs"]))
            import docx
            out = docx.Document(dst)
            self.assertNotIn("Moreover", out.paragraphs[1].text)
            self.assertIn("68%", out.paragraphs[1].text)
            bold = [r for r in out.paragraphs[2].runs if r.bold]
            self.assertEqual(bold[0].text, "bold words")


if __name__ == "__main__":
    unittest.main()
