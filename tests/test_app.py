"""Local UI adapter and HTTP integration checks; scripted fictional inputs only."""
import http.client
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fastramp as f
import fastramp_app as app


class AppTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "sessions"
        self.a = app.DesktopSessions(self.root)

    def mutate(self, view, action, **extra):
        return self.a.act(dict(action=action, session=view["id"], revision=view["revision"], **extra))

    def begin(self, case="onboarding"):
        v = self.a.act({"action": "start", "case": case})
        self.assertEqual(v["stage"], "start")
        # Only the learner's own answer goes into the existing session.
        return self.mutate(v, "respond", kind="experience", text="Invented professional experience.")

    def test_first_session_and_resume_without_model_or_commands(self):
        with patch.object(f, "claude_response") as external:
            home = self.a.act({"action": "home"})
            self.assertEqual(len(home["cases"]), 3)
            self.assertFalse(self.root.exists())
            v = self.begin()
            self.assertEqual(v["stage"], "coach")
            self.assertIn("Invented professional experience.", v["prompt"])
            v = self.mutate(v, "reply", text="Scripted coach reply, not AI evidence.")
            self.assertEqual(v["stage"], "learner")
            v = self.mutate(v, "respond", kind="answer", text="Scripted learner answer.")
            external.assert_not_called()
        self.assertEqual(v["stage"], "coach")
        reopened = app.DesktopSessions(self.root).act({"action": "open", "session": v["id"]})
        self.assertEqual(reopened, v)
        self.assertEqual(len(f.load(self.root / v["id"])["entries"]), 3)
        self.assertEqual(len(self.a.act({"action": "home"})["sessions"]), 1)

    def test_all_cases_isolated_and_transfer_gated(self):
        ids = []
        for case in f.CASES:
            v = self.begin(case)
            ids.append(v["id"])
            self.assertIn(f.case_text(case), v["case_text"])
            v = self.mutate(v, "reply", text="Scripted coach.")
            v = self.mutate(v, "respond", kind="practice", text="Synthetic practice.")
            v = self.mutate(v, "reply", text="Scripted second coach.")
            v = self.mutate(v, "respond", kind="decision", text="Synthetic recommendation.")
            self.assertTrue(v["can_assess"])
            v = self.mutate(v, "assess")
            self.assertEqual(v["stage"], "transfer")
            for excluded in ("prompt", "records", "case_text", "coach_reply"):
                self.assertNotIn(excluded, v)
            for action in ("review", "baseline", "reply", "respond", "assess"):
                with self.assertRaises(f.UserError):
                    self.mutate(v, action, text="No coach hints.", kind="answer")
            v = self.mutate(v, "transfer", text="Scripted response without real learner evidence.")
            self.assertEqual(v["stage"], "complete")
            review = self.a.act({"action": "review", "session": v["id"]})["prompt"]
            self.assertIn("Scripted response without real learner evidence.", review)
            self.assertEqual(f.assessment_state(f.load(self.root/v["id"])), "submitted")
        self.assertEqual(len(set(ids)), 3)

    def test_invalid_and_stale_submissions_do_not_write(self):
        v = self.a.act({"action": "start", "case": "mandate"})
        with self.assertRaises(f.UserError):
            self.mutate(v, "respond", kind="decision", text="Premature.")
        with self.assertRaises(f.UserError):
            self.mutate(v, "respond", kind="experience", text=" ")
        self.assertEqual(f.load(self.root/v["id"])["revision"], 0)
        newer = self.mutate(v, "respond", kind="experience", text="Synthetic.")
        with self.assertRaises(f.UserError):
            self.mutate(v, "respond", kind="experience", text="Duplicate.")
        self.assertEqual(f.load(self.root/v["id"])["revision"], newer["revision"])

    def test_no_path_traversal_or_symlink_discovery(self):
        v = self.begin()
        with self.assertRaises(f.UserError):
            self.a.act({"action": "open", "session": "../session"})
        with self.assertRaises(f.UserError):
            self.a.act({"action": "open", "session": "/tmp/session"})
        # Symlinks in the managed folder cannot expose another session.
        outside = Path(self.tmp.name) / "other"
        f.start(outside, "mandate")
        try:
            (self.root / "linked").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("Symlink creation unavailable")
        self.assertEqual([item["id"] for item in self.a.list_sessions()], [v["id"]])
        with self.assertRaises(f.UserError):
            self.a.act({"action": "open", "session": "linked"})

    def test_structured_forms_reuse_core_validation(self):
        v = self.begin()
        v = self.mutate(v, "reply", text="What is known?")
        with self.assertRaises(f.UserError):
            self.mutate(v, "respond", kind="claim", text="Unstructured.")
        claim = "STRUCTURED CLAIM\nStatus: unknown\nClaim: Cause of losses.\nBasis: Not established.\nNext check: Investigate reasons."
        v = self.mutate(v, "respond", kind="claim", text=claim)
        self.assertIn(claim, [e["text"] for e in v["records"]])
        self.assertIn("proposed claim status", v["prompt"])

    def test_launch_cli_and_quit(self):
        # No browser dependency: launch the actual entry point, then close through its local API.
        process = subprocess.Popen([sys.executable, str(f.ROOT / "fastramp_app.py"), "--no-browser",
                                    "--sessions-dir", str(self.root)], stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, text=True)
        try:
            self.assertIn("ready", process.stdout.readline())
            url = process.stdout.readline().strip()
            from urllib.parse import urlsplit
            u = urlsplit(url)
            self.assertEqual(u.hostname, "127.0.0.1")
            conn = http.client.HTTPConnection(u.hostname, u.port, timeout=3)
            conn.request("POST", u.path + "api", json.dumps({"action": "quit"}),
                         {"Origin": f"http://127.0.0.1:{u.port}", "Content-Type": "application/json"})
            r = conn.getresponse()
            self.assertEqual(r.status, 200)
            self.assertTrue(json.loads(r.read())["closed"])
            conn.close()
            process.wait(timeout=5)
            self.assertEqual(process.returncode, 0)
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=5)
            process.stdout.close()
            process.stderr.close()


class HttpTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.srv = app.LocalServer(app.DesktopSessions(Path(self.tmp.name) / "sessions"))
        self.worker = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.worker.start()
        self.addCleanup(self.stop)

    def stop(self):
        self.srv.shutdown()
        self.worker.join(timeout=3)
        self.srv.server_close()

    def request(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.srv.server_port, timeout=5)
        try:
            connection.request(method, path, body, headers or {})
            r = connection.getresponse()
            return r.status, dict(r.getheaders()), r.read()
        finally:
            connection.close()

    def test_page_security_and_api(self):
        status, headers, data = self.request("GET", self.srv.prefix)
        self.assertEqual(status, 200)
        self.assertIn(b"Fast Ramp AI", data)
        self.assertNotIn(b"__SCRIPT_NONCE__", data)
        self.assertIn("frame-ancestors 'none'", headers["Content-Security-Policy"])
        self.assertEqual(headers["Cache-Control"], "no-store")
        self.assertEqual(headers["Referrer-Policy"], "no-referrer")
        self.assertNotIn("Access-Control-Allow-Origin", headers)
        good = {"Origin": self.srv.origin, "Content-Type": "application/json"}
        status, _, data = self.request("POST", self.srv.prefix + "api", '{"action":"home"}', good)
        self.assertEqual(status, 200)
        self.assertEqual(len(json.loads(data)["cases"]), 3)
        status, _, data = self.request("POST", self.srv.prefix + "api", '{"action":"start","case":"webmcp"}', good)
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(data)["stage"], "start")
        status, _, data = self.request("GET", self.srv.prefix + "lab")
        self.assertEqual(status, 200)
        self.assertIn(b"store", data.lower())

    def test_wrong_origin_host_secret_and_paths_rejected(self):
        body = '{"action":"start","case":"mandate"}'
        for path, headers in (
            (self.srv.prefix + "api", {"Content-Type":"application/json"}),
            (self.srv.prefix + "api", {"Origin":"https://example.invalid","Content-Type":"application/json"}),
            (self.srv.prefix + "api", {"Origin":self.srv.origin,"Content-Type":"text/plain"}),
            ("/wrong/api", {"Origin":self.srv.origin,"Content-Type":"application/json"}),
            (self.srv.prefix + "api", {"Host":"example.invalid","Origin":self.srv.origin,"Content-Type":"application/json"}),
        ):
            with self.subTest(path=path,headers=headers):
                self.assertEqual(self.request("POST",path,body,headers)[0],403)
        self.assertFalse(self.srv.sessions.base.exists())
        self.assertEqual(self.request("GET","/")[0],404)
        self.assertEqual(self.request("GET",self.srv.prefix+"../fastramp.py")[0],404)


if __name__ == "__main__":
    unittest.main()
