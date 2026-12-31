#!/usr/bin/env python3
"""Local, dependency-free browser interface for the existing Fast Ramp session engine."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import secrets
import sys
import threading
import time
import webbrowser

import fastramp as f

CASE_INFO = {
    "onboarding": ("A new role or business", "Investigate slowing customer growth before making commitments."),
    "webmcp": ("A new technology", "Explore a structured-commerce technology in a fictional store."),
    "mandate": ("A new business challenge", "Evaluate an AI service pilot with incomplete evidence."),
}
KIND_LABELS = {
    "answer": "My answer", "experience": "What I already know", "gap": "A knowledge or evidence gap",
    "correction": "A correction", "practice": "What I practised", "decision": "My recommendation",
    "claim": "A claim and its evidence",
}
SESSION_ID = re.compile(r"[a-z0-9-]{1,80}\Z")
MAX_BODY = 100_000


class DesktopSessions:
    """UI adapter: the existing engine remains the only writer of session records."""

    def __init__(self, base):
        self.base = f.workspace(base)
        self.lock = threading.RLock()

    def path(self, session_id):
        if not isinstance(session_id, str) or not SESSION_ID.fullmatch(session_id):
            raise f.UserError("Choose a session from the home screen.")
        path = self.base / session_id
        if path.is_symlink() or not path.is_dir():
            raise f.UserError("Session not found. Return to the home screen.")
        return path

    def list_sessions(self):
        if not self.base.exists():
            return []
        sessions = []
        for child in self.base.iterdir():
            if not SESSION_ID.fullmatch(child.name) or child.is_symlink() or not child.is_dir():
                continue
            try:
                state = f.load(child)
                sessions.append({"id": child.name, "case": state["case"],
                                 "title": CASE_INFO[state["case"]][0],
                                 "entries": len(state["entries"]),
                                 "assessment": f.assessment_state(state),
                                 "updated": (child / "session.json").stat().st_mtime})
            except (f.UserError, OSError):
                continue  # ignore other folders and damaged/non-session files
        return sorted(sessions, key=lambda item: item["updated"], reverse=True)

    def create(self, case):
        if not isinstance(case, str) or case not in f.CASES:
            raise f.UserError("Choose one of the three fictional learning cases.")
        self.base.mkdir(parents=True, exist_ok=True, mode=0o700)
        session_id = case + "-" + time.strftime("%Y%m%d-%H%M%S") + "-" + secrets.token_hex(4)
        f.start(self.base / session_id, case)
        return self.view(session_id)

    def view(self, session_id):
        state = f.load(self.path(session_id))
        phase = f.assessment_state(state)
        records = [e for e in state["entries"] if e["role"] != "tool"]
        previous = state["entries"][-1] if state["entries"] else None
        learner_kinds = {e["kind"] for e in records if e["role"] == "learner"}
        # Do not send coaching prompts or earlier records in the pending assessment view.
        view = {"id": session_id, "case": state["case"], "title": CASE_INFO[state["case"]][0],
                "revision": state["revision"], "assessment": phase, "count": len(state["entries"]),
                "limit": f.MAX_ENTRIES, "can_assess": (
                    phase == "not started" and {"practice", "decision"} <= learner_kinds
                    and len(state["entries"]) <= f.MAX_ENTRIES - 2)}
        if phase == "open":
            view.update(stage="transfer", question=next(e["text"] for e in state["entries"] if e["role"] == "tool"))
            return view
        view.update(case_text=state["case_text"], records=records)
        if phase == "submitted":
            view.update(stage="complete")
        elif not state["entries"]:
            view.update(stage="start")
        elif len(state["entries"]) >= f.MAX_ENTRIES:
            view.update(stage="full")
        elif previous and previous["role"] == "assistant":
            view.update(stage="learner", coach_reply=previous["text"])
        else:
            view.update(stage="coach", prompt=f.SYSTEM + "\n---\n" + f.guide(state))
        return view

    def act(self, req):
        """Only UI actions are exposed, never arbitrary file access or provider calls."""
        if not isinstance(req, dict):
            raise f.UserError("Invalid request.")
        with self.lock:
            action = req.get("action")
            if action == "home":
                return {"cases": CASE_INFO, "sessions": self.list_sessions(),
                        "directory": str(self.base), "kinds": KIND_LABELS,
                        "forms": f.FORMS, "statuses": f.CLAIM_STATUSES, "gap_types": f.GAP_TYPES}
            if action == "start":
                return self.create(req.get("case"))
            session_id = req.get("session")
            path = self.path(session_id)
            state = f.load(path)
            if action == "open":
                return self.view(session_id)
            if action == "review":
                return {"prompt": f.independent_review(state)}
            if action == "baseline":
                return {"prompt": f.conventional(state)}
            if action not in ("reply", "respond", "assess", "transfer"):
                raise f.UserError("Unknown action.")
            # Every mutation uses the revision shown in the UI, preventing stale submissions.
            if type(req.get("revision")) is not int or req["revision"] != state["revision"]:
                raise f.UserError("This session changed. Reopen it from Home before continuing.")
            stage = self.view(session_id)["stage"]
            if action == "assess":
                if not self.view(session_id)["can_assess"]:
                    raise f.UserError("Record practical work and a recommendation before the independent exercise.")
                f.open_assessment(path)
            elif action == "reply" and stage == "coach":
                f.record(path, "assistant", "reply", req.get("text"), expected=state["revision"])
            elif action == "respond" and stage in ("learner", "start"):
                kind = req.get("kind")
                if stage == "start" and kind != "experience":
                    raise f.UserError("Start by describing the fictional professional's experience.")
                if kind not in f.COACH_KINDS:
                    raise f.UserError("Choose a response type.")
                f.record(path, "learner", kind, req.get("text"), expected=state["revision"])
            elif action == "transfer" and stage == "transfer":
                f.record(path, "learner", "transfer", req.get("text"), expected=state["revision"])
            else:
                raise f.UserError("That action is unavailable at this stage. Reopen the session.")
            return self.view(session_id)


class LocalServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, sessions):
        super().__init__(("127.0.0.1", 0), LocalHandler)
        self.sessions = sessions
        self.token = secrets.token_urlsafe(24)
        self.prefix = "/" + self.token + "/"
        self.origin = "http://127.0.0.1:" + str(self.server_port)


class LocalHandler(BaseHTTPRequestHandler):
    server_version = "FastRamp"
    sys_version = ""

    def log_message(self, *_):
        pass  # no session text, URL token or requests in an access log

    def allowed(self):
        return self.headers.get("Host") == "127.0.0.1:" + str(self.server.server_port)

    def send_data(self, status, body, kind="application/json; charset=utf-8", nonce=None, lab=False):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        script = "'unsafe-inline'" if lab else ("'nonce-" + nonce + "'" if nonce else "'none'")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; script-src " + script + "; style-src 'unsafe-inline'; "
                         "connect-src 'self'; img-src 'self' data:; form-action 'none'; "
                         "base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def json_response(self, status, data):
        self.send_data(status, json.dumps(data, ensure_ascii=False).encode("utf-8"))

    def do_GET(self):
        if not self.allowed():
            self.json_response(403, {"error": "Local access only."})
            return
        if self.path == self.server.prefix:
            nonce = secrets.token_urlsafe(18)
            page = (f.ROOT / "app.html").read_text(encoding="utf-8").replace("__SCRIPT_NONCE__", nonce)
            self.send_data(200, page.encode("utf-8"), "text/html; charset=utf-8", nonce=nonce)
        elif self.path == self.server.prefix + "lab":
            lab = (f.ROOT / "cases" / f.CASES["webmcp"] / "store-lab.html").read_bytes()
            self.send_data(200, lab, "text/html; charset=utf-8", lab=True)
        else:
            self.json_response(404, {"error": "Not found."})

    def do_POST(self):
        if (not self.allowed() or self.path != self.server.prefix + "api"
                or self.headers.get("Origin") != self.server.origin
                or self.headers.get_content_type() != "application/json"):
            self.json_response(403, {"error": "Request not authorised."})
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= MAX_BODY:
                raise f.UserError("Request is empty or too large.")
            req = json.loads(self.rfile.read(size))
            if isinstance(req, dict) and req.get("action") == "quit":
                self.json_response(200, {"closed": True})
                threading.Thread(target=self.server.shutdown, daemon=True).start()
                return
            result = self.server.sessions.act(req)
            self.json_response(200, result)
        except (f.UserError, ValueError, TypeError, UnicodeError) as exc:
            message = str(exc) if isinstance(exc, f.UserError) else "Invalid request."
            self.json_response(400, {"error": message})
        except OSError:
            self.json_response(500, {"error": "Could not read or save this session. Check your local folder and try again."})


def main(argv=None):
    if sys.version_info < (3, 10):
        print("Fast Ramp AI needs Python 3.10 or later. See https://www.python.org/downloads/")
        return 1
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sessions-dir", type=Path, default=Path.home() / "Fast Ramp AI Sessions",
                        help="Manage only session folders inside this directory.")
    parser.add_argument("--no-browser", action="store_true", help="Print the local address instead of opening a browser.")
    args = parser.parse_args(argv)
    try:
        sessions = DesktopSessions(args.sessions_dir)
        with LocalServer(sessions) as server:
            url = server.origin + server.prefix
            print("Fast Ramp AI is ready. Open this address in your browser if it does not open automatically:")
            print(url, flush=True)
            print("Leave this window open while learning. Use Quit in the app, or Ctrl+C here, to stop.", flush=True)
            if not args.no_browser:
                try:
                    webbrowser.open(url)
                except webbrowser.Error:
                    pass
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
        return 0
    except (f.UserError, OSError) as exc:
        print("Fast Ramp AI could not start:", exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
