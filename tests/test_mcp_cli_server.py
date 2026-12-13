import json
import os
import subprocess
import sys
import time
import unittest
import urllib.request

from helpers import ROOT, fixture

HZ = [sys.executable, os.path.join(ROOT, "scripts", "hz.py")]


class MCPTests(unittest.TestCase):
    def test_handshake_and_tools(self):
        msgs = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "t", "version": "1"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "humanizer_score", "arguments": {"text": fixture("ai_blog.md")}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "humanizer_fact_check", "arguments": {"original": "It costs $40.", "rewrite": "It costs $45."}}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "humanizer_instructions", "arguments": {"mode": "academic", "lang": "fa"}}},
            {"jsonrpc": "2.0", "id": 6, "method": "prompts/get", "params": {"name": "humanize", "arguments": {"text": "Great question! It works."}}},
        ]
        p = subprocess.run(HZ + ["mcp"], input="\n".join(json.dumps(m) for m in msgs) + "\n", capture_output=True, text=True, timeout=60)
        replies = [json.loads(line) for line in p.stdout.splitlines()]
        self.assertEqual([r["id"] for r in replies], [1, 2, 3, 4, 5, 6])
        self.assertEqual(replies[0]["result"]["serverInfo"]["name"], "humanizer-omni")
        names = {t["name"] for t in replies[1]["result"]["tools"]}
        self.assertTrue({"humanizer_score", "humanizer_audit", "humanizer_clean", "humanizer_fact_check", "humanizer_instructions", "humanizer_rewrite"} <= names)
        score = json.loads(replies[2]["result"]["content"][0]["text"])
        self.assertGreaterEqual(score["score"], 55)
        self.assertIn("FAILED", replies[3]["result"]["content"][0]["text"])
        self.assertIn("Persian", replies[4]["result"]["content"][0]["text"])
        self.assertIn("<text>", replies[5]["result"]["messages"][0]["content"]["text"])


class CLITests(unittest.TestCase):
    def test_score_fail_above_and_json(self):
        path = os.path.join(ROOT, "tests", "fixtures", "ai_blog.md")
        p = subprocess.run(HZ + ["score", path, "--fail-above", "40"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 1)
        p = subprocess.run(HZ + ["score", path, "--json"], capture_output=True, text=True)
        self.assertGreaterEqual(json.loads(p.stdout)["score"], 55)

    def test_facts_exit_code(self):
        a = os.path.join(ROOT, "tests", "fixtures", "ai_blog.md")
        p = subprocess.run(HZ + ["facts", a, a], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout)

    def test_prompt_variants(self):
        full = subprocess.run(HZ + ["prompt", "--mode", "grant"], capture_output=True, text=True).stdout
        compact = subprocess.run(HZ + ["prompt", "--compact"], capture_output=True, text=True).stdout
        self.assertIn("Mode: grant", full)
        self.assertLess(len(compact), 8000)


class ServerTests(unittest.TestCase):
    def test_serve_api_and_host_guard(self):
        port = 18765 + os.getpid() % 1000
        proc = subprocess.Popen(HZ + ["serve", "--port", str(port)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            for _ in range(50):
                try:
                    urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=1)
                    break
                except Exception:
                    time.sleep(0.1)
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/score", data=json.dumps({"text": fixture("ai_blog.md")}).encode(),
                                         headers={"Content-Type": "application/json"})
            r = json.loads(urllib.request.urlopen(req, timeout=10).read())
            self.assertGreaterEqual(r["score"], 55)
            html = urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5).read().decode()
            self.assertIn("Humanizer", html)
            self.assertIn("Human Signal", urllib.request.urlopen(f"http://127.0.0.1:{port}/signal.html", timeout=5).read().decode())
            ctx = urllib.request.Request(f"http://127.0.0.1:{port}/api/context", data=json.dumps({"text": "Hi Sam,\n\nThe file is attached.\n\nThanks,\nLea"}).encode(), headers={"Content-Type": "application/json"})
            self.assertEqual(json.loads(urllib.request.urlopen(ctx, timeout=5).read())["mode"], "email")
            bad = urllib.request.Request(f"http://127.0.0.1:{port}/api/score", data=b"{}", headers={"Origin": "https://evil.example"})
            with self.assertRaises(urllib.error.HTTPError) as cm:
                urllib.request.urlopen(bad, timeout=5)
            self.assertEqual(cm.exception.code, 403)
        finally:
            proc.terminate()
            proc.wait(timeout=10)


if __name__ == "__main__":
    unittest.main()
