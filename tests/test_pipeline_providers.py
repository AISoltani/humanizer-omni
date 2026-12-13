import json
import os
import unittest

from helpers import MockServer, fixture
from humanizer_omni import pipeline, providers
from humanizer_omni.providers import CallOptions


class ProviderWireTests(unittest.TestCase):
    def test_three_wire_formats(self):
        with MockServer() as m:
            os.environ["ANTHROPIC_API_KEY"] = "sk-ant-test"
            os.environ["OPENAI_API_KEY"] = "sk-test"
            os.environ["GEMINI_API_KEY"] = "g-test"
            user = "<text>\nMoreover, it works.\n</text>"
            for prov, path_part, check in (
                ("anthropic", "/v1/messages", lambda c: c["headers"]["x-api-key"] == "sk-ant-test" and c["body"]["system"]),
                ("openai", "/chat/completions", lambda c: c["headers"]["authorization"] == "Bearer sk-test" and "max_completion_tokens" in c["body"] and "temperature" not in c["body"]),
                ("gemini", ":generateContent", lambda c: c["headers"]["x-goog-api-key"] == "g-test" and "systemInstruction" in c["body"]),
                ("ollama", "/chat/completions", lambda c: "authorization" not in c["headers"] and "max_tokens" in c["body"]),
            ):
                base = m.url + ("/v1" if prov in ("openai", "ollama") else "")
                out = providers.complete("SYSTEM", user, CallOptions(provider=prov, base_url=base, retries=0))
                self.assertIn("<rewrite>", out)
                self.assertIn(path_part, m.state["calls"][-1]["path"])
                call = dict(m.state["calls"][-1])
                call["headers"] = {k.lower(): v for k, v in call["headers"].items()}
                self.assertTrue(check(call), prov)

    def test_missing_key_is_a_clear_error(self):
        saved = os.environ.pop("MISTRAL_API_KEY", None)
        with self.assertRaises(providers.ProviderError) as cm:
            providers.resolve(CallOptions(provider="mistral"))
        self.assertIn("MISTRAL_API_KEY", str(cm.exception))
        if saved:
            os.environ["MISTRAL_API_KEY"] = saved


class PipelineTests(unittest.TestCase):
    def run_pipeline(self, drop_once=False, **kw):
        with MockServer() as m:
            m.state["drop_number_once"] = drop_once
            os.environ["ANTHROPIC_API_KEY"] = "sk-ant-test"
            opts = pipeline.Options(call=CallOptions(provider="anthropic", base_url=m.url, retries=0), **kw)
            res = pipeline.rewrite_text(fixture("ai_blog.md"), opts, path="post.md")
            return res, m.state

    def test_rewrite_keeps_structure_and_facts(self):
        res, state = self.run_pipeline()
        rep = res["report"]
        self.assertTrue(rep["facts"]["ok"], rep["facts"])
        self.assertEqual(rep["structure"], [])
        self.assertIn("# The Future Of Remote Work", res["text"])
        self.assertIn("curl -s https://example.com/api \u2014 keep this dash", res["text"])
        self.assertLess(rep["after"]["score"], rep["before"]["score"])
        self.assertNotIn("Let that sink in", res["text"])
        sent = json.dumps(state["calls"][0]["body"])
        self.assertNotIn("keep this dash", sent, "code fences must never be sent to the model")

    def test_repair_loop_restores_lost_fact(self):
        res, state = self.run_pipeline(drop_once=True)
        self.assertEqual(state["repairs"], 1)
        self.assertIn("68%", res["text"])
        self.assertTrue(res["report"]["facts"]["ok"])

    def test_clean_text_is_skipped(self):
        with MockServer() as m:
            opts = pipeline.Options(call=CallOptions(provider="anthropic", base_url=m.url, api_key="k", retries=0))
            res = pipeline.rewrite_text(fixture("human_note.md"), opts)
            self.assertEqual(m.state["calls"], [])
            self.assertEqual(res["text"], fixture("human_note.md"))
            self.assertTrue(all(s["status"].startswith("skipped") for s in res["report"]["sections"]))

    def test_dry_run_sends_nothing(self):
        opts = pipeline.Options(dry_run=True, call=CallOptions(provider="anthropic"))
        res = pipeline.rewrite_text(fixture("ai_blog.md"), opts, path="post.md")
        self.assertEqual(res["text"], fixture("ai_blog.md"))
        self.assertTrue(any(s["status"] == "would rewrite" for s in res["report"]["sections"]))


if __name__ == "__main__":
    unittest.main()
