import json
import os
import re
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
FIX = os.path.join(ROOT, "tests", "fixtures")


def fixture(name):
    with open(os.path.join(FIX, name), encoding="utf-8") as fh:
        return fh.read()


FAKE_EDITS = [
    (r"In today's rapidly evolving digital landscape, ", ""),
    (r"more than just a trend [—-] it's a fundamental shift in how we think about productivity", "a common way to work"),
    (r"It's not just about working from home; it's about reimagining the very fabric of collaboration\.", "People still need to plan how they collaborate."),
    (r"Moreover, ", ""), (r"Furthermore, ", ""), (r"Additionally, ", "Those employees also say "),
    (r"they report higher job satisfaction", "they are more satisfied with their jobs"),
    (r"are poised to unlock unprecedented levels of innovation, engagement, and growth", "may see some gains"),
    (r"The result\? A workforce that is happier, healthier, and more motivated than ever before\. ", ""),
    (r"In conclusion, the future of work is bright, and exciting times lie ahead\. Let that sink in\.", "Hybrid schedules are now the most popular option."),
]


def fake_rewrite(user, state):
    """A stand-in model: cleans a few tells, keeps tokens, and drops a number on the first try."""
    if "broke the fact-lock" in user:
        draft = re.search(r"<original>\n(.*?)\n</original>", user, re.S).group(1)
        state["repairs"] += 1
    elif "Second pass" in user:
        draft = re.search(r"<draft>\n(.*?)\n</draft>", user, re.S).group(1)
        state["second_pass"] = state.get("second_pass", 0) + 1
    else:
        draft = re.search(r"<text>\n(.*?)\n</text>", user, re.S).group(1)
    out = draft
    for a, b in FAKE_EDITS:
        out = re.sub(a, b, out)
    if state.get("drop_number_once") and "broke the fact-lock" not in user:
        out = out.replace("68%", "most")
        state["drop_number_once"] = False
    if "<block id=" in out:
        body = out
    else:
        body = out
    return "<rewrite>\n" + body + "\n</rewrite>\n<notes>\n- §4, §9, §21 removed\n</notes>"


class MockServer:
    def __init__(self):
        self.state = {"calls": [], "repairs": 0, "drop_number_once": False}
        state = self.state

        class H(BaseHTTPRequestHandler):
            def do_POST(self):
                n = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(n))
                state["calls"].append({"path": self.path, "headers": dict(self.headers), "body": body})
                if self.path.endswith("/v1/messages"):
                    user = body["messages"][0]["content"]
                    reply = {"content": [{"type": "text", "text": fake_rewrite(user, state)}], "stop_reason": "end_turn"}
                elif self.path.endswith("/chat/completions"):
                    user = body["messages"][1]["content"]
                    reply = {"choices": [{"message": {"role": "assistant", "content": fake_rewrite(user, state)}}]}
                elif ":generateContent" in self.path:
                    user = body["contents"][0]["parts"][0]["text"]
                    reply = {"candidates": [{"content": {"parts": [{"text": fake_rewrite(user, state)}]}}]}
                else:
                    self.send_response(404)
                    self.end_headers()
                    return
                data = json.dumps(reply).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *a):
                pass

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.url = f"http://127.0.0.1:{self.httpd.server_address[1]}"
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *a):
        self.httpd.shutdown()
        self.httpd.server_close()
