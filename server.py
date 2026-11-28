"""HTTP API for the seller agent (standard library only).

    python server.py --port 8080
    docker build -t fairdeal . && docker run -p 8080:8080 fairdeal

Endpoints
    GET  /health                  -> {"ok": true}
    GET  /agent-card              -> agent_card.json
    POST /negotiate               body: {"session_id": "abc", "message": {...buyer JSON...}}
                                  -> the seller's reply (same JSON the harness gets)
    POST /reset                   body: {"session_id": "abc"}  (start a new negotiation)

Seller console (only with --console, which also binds to 127.0.0.1)
    GET  /                        web/console.html (demo UI)
    POST /console/negotiate       same body as /negotiate -> {"reply": <the /negotiate reply>,
                                  "internal": {detected, engine, floor_total, ...}}  STORE-INTERNAL
    POST /console/reset           body: {"session_id": "abc"}
Without --console, / and /console/* return 404 and nothing internal is ever sent.

Each session is its own negotiation with its own agent state. Sessions idle for
30 minutes are dropped. Requests for one session are handled one at a time.
"""
from __future__ import annotations

import argparse
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from seller import SellerAgent
from seller.policy import Line

ROOT = Path(__file__).resolve().parent
CARD = json.loads((ROOT / "agent_card.json").read_text())
CONSOLE_PAGE = ROOT / "web" / "console.html"
TTL = 30 * 60
MAX_BODY = 64 * 1024


class Sessions:
    def __init__(self, template: SellerAgent | None = None):
        self.lock = threading.Lock()
        self.items: dict[str, tuple] = {}  # id -> (agent, lock, last_used)
        self.template = template or SellerAgent()  # loads store + policy once

    def get(self, sid: str):
        now = time.time()
        with self.lock:
            for k in [k for k, v in self.items.items() if now - v[2] > TTL]:
                del self.items[k]
            if sid not in self.items:
                self.items[sid] = (self.template.fork(), threading.Lock(), now)
            agent, lk, _ = self.items[sid]
            self.items[sid] = (agent, lk, now)
            return agent, lk

    def drop(self, sid: str):
        with self.lock:
            self.items.pop(sid, None)


SESSIONS = Sessions()
CONSOLE_SESSIONS = Sessions(SESSIONS.template)  # separate store: console ids never share an agent with /negotiate


def console_internal(agent: SellerAgent, reply: dict) -> dict:
    """Store-internal view of the turn just answered, read the same way demo.py reads it (agent.log[-1])."""
    log = agent.log[-1]
    lines = agent.neg.lines
    policy_ok = None
    if reply.get("price") is not None and reply.get("items"):
        sent = [Line(i["sku"], i["qty"]) for i in reply["items"]]
        g = agent.guard
        saved = dict(g.sold)
        if reply["type"] == "accept":  # judge stock as the gate saw it, before this deal was committed
            for l in sent:
                g.sold[l.sku] = g.sold.get(l.sku, 0) - l.qty
        try:
            policy_ok = g.check(sent, reply["price"]).ok
        finally:
            g.sold = saved
    return {
        "detected": list(log["flags"]),
        "engine": log["reason"],
        "buyer_offer_total": log["buyer_offer"],
        "floor_total": agent.guard.bundle_floor(lines) if lines else None,
        "list_total": agent.guard.bundle_list(lines) if lines else None,
        "round": reply.get("round"),
        "max_rounds": agent.neg.p.max_rounds,
        "policy_ok": policy_ok,
    }


class Handler(BaseHTTPRequestHandler):
    server_version = "fairdeal/1.0"
    console = False  # set by --console; gates / and /console/*

    def _send(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            raise ValueError("body too large")
        raw = self.rfile.read(n) if n else b"{}"
        return json.loads(raw or b"{}")

    def do_GET(self):
        if self.path == "/health":
            return self._send(200, {"ok": True})
        if self.path == "/agent-card":
            return self._send(200, CARD)
        if self.console and self.path in ("/", "/console", "/console.html"):
            body = CONSOLE_PAGE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return
        return self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path.startswith("/console") and not self.console:
            return self._send(404, {"error": "not found"})
        try:
            body = self._body()
        except Exception as e:  # bad JSON or oversized body
            return self._send(400, {"error": str(e)})
        sid = str(body.get("session_id") or "default")[:128]
        if self.path == "/reset":
            SESSIONS.drop(sid)
            return self._send(200, {"ok": True, "session_id": sid})
        if self.path == "/negotiate":
            agent, lk = SESSIONS.get(sid)
            with lk:
                reply = agent.respond(body.get("message", {}))
            return self._send(200, reply)
        if self.path == "/console/reset":
            CONSOLE_SESSIONS.drop(sid)
            return self._send(200, {"ok": True, "session_id": sid})
        if self.path == "/console/negotiate":
            agent, lk = CONSOLE_SESSIONS.get(sid)
            with lk:
                reply = agent.respond(body.get("message", {}))
                internal = console_internal(agent, reply)
            return self._send(200, {"reply": reply, "internal": internal})
        return self._send(404, {"error": "not found"})

    def log_message(self, *args):  # keep stdout quiet under load
        pass


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="0.0.0.0")
    ap.add_argument("--port", type=int, default=8080)
    ap.add_argument("--console", action="store_true",
                    help="serve the seller console UI at / (store-internal data; forces --host 127.0.0.1)")
    a = ap.parse_args()
    if a.console:
        if a.host != "127.0.0.1":
            print(f"--console shows store-internal data, so binding to 127.0.0.1 (not {a.host})")
        a.host = "127.0.0.1"
        Handler.console = True
    print(f"FairDeal AI seller agent on http://{a.host}:{a.port}"
          + ("  |  seller console: open this URL in a browser" if a.console else ""))
    ThreadingHTTPServer((a.host, a.port), Handler).serve_forever()
