"""K8s Incident Investigator — A-lite MVP backend.

Dependency-free Python 3 standard library only (no Java/Maven on this
machine, zero spend). Serves the static UI and a versioned JSON API.
Memory/audit are stored in local SQLite and survive restart.
Read-only agent: approving a fix only records the decision.
"""
import json
import os
import sqlite3
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

import engine

BASE = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("K8S_INVESTIGATOR_DB", BASE / "data" / "memory.db"))
PORT = int(os.environ.get("PORT", "8091"))


def db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS investigations(
        id INTEGER PRIMARY KEY AUTOINCREMENT, incident_id TEXT, root_cause TEXT,
        suggested_fix TEXT, confidence TEXT, created_at TEXT)""")
    conn.execute("""CREATE TABLE IF NOT EXISTS decisions(
        id INTEGER PRIMARY KEY AUTOINCREMENT, investigation_id INTEGER,
        decision TEXT, note TEXT, decided_by TEXT, created_at TEXT)""")
    return conn


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def public_incident(inc):
    return {k: inc[k] for k in ("id", "title", "namespace", "pod", "status",
                                 "restarts", "skill_file", "events", "logs", "signals")}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        if not length:
            return {}
        try:
            return json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            return {}

    def route(self, method):
        path = urlparse(self.path).path.rstrip("/") or "/"
        # Legacy /api alias -> /api/v1
        if path.startswith("/api/") and not path.startswith("/api/v1/"):
            path = "/api/v1/" + path[len("/api/"):]
        parts = [p for p in path.split("/") if p]

        if method == "GET" and path == "/":
            return self.serve_file(BASE / "static" / "index.html", "text/html; charset=utf-8")
        if method == "GET" and path.startswith("/static/"):
            name = Path(path).name
            ctype = "text/css" if name.endswith(".css") else "application/javascript"
            return self.serve_file(BASE / "static" / name, ctype)
        if parts[:2] != ["api", "v1"]:
            return self.send_json(404, {"error": "not found"})

        rest = parts[2:]
        if method == "GET" and rest == ["health"]:
            return self.send_json(200, {"status": "ok", "version": "v1",
                                        "mode": "sample-data", "read_only": True})
        if method == "GET" and rest == ["incidents"]:
            return self.send_json(200, {"incidents": [public_incident(i) for i in engine.INCIDENTS]})
        if method == "GET" and len(rest) == 2 and rest[0] == "incidents":
            inc = engine.get_incident(rest[1])
            if not inc:
                return self.send_json(404, {"error": "unknown incident"})
            return self.send_json(200, public_incident(inc))
        if method == "POST" and len(rest) == 3 and rest[0] == "incidents" and rest[2] == "investigate":
            try:
                result = engine.investigate(rest[1])
            except KeyError:
                return self.send_json(404, {"error": "unknown incident"})
            conn = db()
            cur = conn.execute(
                "INSERT INTO investigations(incident_id,root_cause,suggested_fix,confidence,created_at)"
                " VALUES(?,?,?,?,?)",
                (result["incident_id"], result["root_cause"], result["suggested_fix"],
                 result["confidence"], now()))
            conn.commit()
            result["investigation_id"] = cur.lastrowid
            conn.close()
            return self.send_json(200, result)
        if method == "POST" and len(rest) == 3 and rest[0] == "investigations" and rest[2] == "decision":
            body = self.read_json()
            decision = body.get("decision")
            if decision not in ("approve", "reject"):
                return self.send_json(400, {"error": "decision must be approve or reject"})
            conn = db()
            row = conn.execute("SELECT id FROM investigations WHERE id=?", (rest[1],)).fetchone()
            if not row:
                conn.close()
                return self.send_json(404, {"error": "unknown investigation"})
            cur = conn.execute(
                "INSERT INTO decisions(investigation_id,decision,note,decided_by,created_at)"
                " VALUES(?,?,?,?,?)",
                (int(rest[1]), decision, str(body.get("note", ""))[:500],
                 str(body.get("decided_by", "operator"))[:80], now()))
            conn.commit()
            conn.close()
            return self.send_json(200, {"recorded": True, "decision_id": cur.lastrowid,
                                        "decision": decision,
                                        "executed": False,
                                        "note": "Read-only agent: decision recorded in audit log, nothing was executed on any cluster."})
        if method == "GET" and rest == ["memory"]:
            conn = db()
            inv = [dict(r) for r in conn.execute(
                "SELECT * FROM investigations ORDER BY id DESC LIMIT 50")]
            dec = [dict(r) for r in conn.execute(
                "SELECT * FROM decisions ORDER BY id DESC LIMIT 50")]
            conn.close()
            return self.send_json(200, {"investigations": inv, "decisions": dec})
        return self.send_json(404, {"error": "not found"})

    def serve_file(self, path, ctype):
        if not path.exists():
            return self.send_json(404, {"error": "not found"})
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.route("GET")

    def do_POST(self):
        self.route("POST")


if __name__ == "__main__":
    db().close()
    print(f"K8s Incident Investigator (sample data, read-only) on http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
