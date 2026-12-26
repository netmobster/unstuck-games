"""The table server. Python stdlib, one process, behind nginx.

Same shape as elsewhere/web/server.py, which has been running the other game for a week:
ThreadingHTTPServer, a password at the door, JSON in and out, and no framework. The
campaign lives on disk in SEREN's own formats, so you can read it with your eyes, and the
two things that must not be trusted to instructions — the dice and the fog — are code.

    SEREN_CONTENT_DIR   where the corpus and campaigns live (default /srv/seren)
    SEREN_CAMPAIGN      which campaign folder to play (default the only one)
    SEREN_PASSWORD      the shared door; unset means no door
    SEREN_TIER          free | paid — which model and which cap
    SEREN_ACCOUNT       who nobody is: the folder used when no one has signed in
    SEREN_GOOGLE_CLIENT_ID / _SECRET    sign in with Google; unset means the door only
    SEREN_SESSION_SECRET                signs the who-are-you cookie; unset signs
                                        everybody out on every restart
"""
from __future__ import annotations

import json
import os
import secrets
import shutil
import threading
import urllib.parse
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import close as session_close
import accounts
import audit
import auth
import chips
import corpus
import dice
import dm
import files
import gate
import llm
import published
import bring
import shelf
import state
import weave

HOST = os.environ.get("SEREN_HOST", "127.0.0.1")
PORT = int(os.environ.get("SEREN_PORT", "8790"))
STATIC = Path(__file__).parent / "static"
TIER = os.environ.get("SEREN_TIER", "free")
SID_COOKIE = "seren_sid"

_sessions: dict[str, dict] = {}
_lock = threading.Lock()


# Nobody signed in is still somebody: local work and the old single-player behaviour both
# run as SEREN_ACCOUNT. Every path below takes the account as an argument rather than
# reading a global, because two people can now be at two tables in the same process.
def campaign_slug() -> str:
    named = os.environ.get("SEREN_CAMPAIGN")
    if named:
        return named
    base = corpus.ROOT / "campaigns"
    folders = sorted(p.name for p in base.iterdir() if p.is_dir()) if base.is_dir() else []
    return folders[0] if folders else "none"


def current_file(account: str) -> Path:
    """Which campaign this account is playing. On disk, because the server restarts and the
    player should not be quietly handed somebody else's world when it does."""
    return corpus.ROOT / "players" / account / "current.txt"


def campaign_dir(account: str) -> Path:
    """This player's own copy: the one they last wove, or the module they started from."""
    try:
        chosen = current_file(account).read_text(encoding="utf-8").strip()
    except OSError:
        chosen = ""
    if chosen:
        live = corpus.ROOT / "players" / account / chosen
        if live.is_dir():
            return live
    return state.player_campaign(corpus.ROOT, account, campaign_slug())


def _live_file(root: Path) -> Path:
    """Where an unfinished session waits between visits. Beside the campaign, not in it —
    it is this play's memory, and the close ceremony is what turns it into a session log."""
    return root / "state" / "session.json"


def _save(sess: dict) -> None:
    """Written after every turn. Small, whole-file, and last-write-wins by design."""
    camp = sess["campaign"]
    try:
        _live_file(camp.root).write_text(json.dumps({
            "session": camp.session,
            "turns": camp.turns,
            "spent": camp.spent,
            "stream": sess["stream"][-120:],
            "messages": dm.trim(sess["messages"], 12),
            "pending": sess["pending"],
        }, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass  # a session that cannot be saved is still a session that can be played


def _session_for(account: str, sid: str) -> dict:
    # Keyed by both: one browser can be signed in as somebody else tomorrow, and two
    # people sharing a machine must never share a table.
    key = f"{account}\x00{sid}"
    with _lock:
        sess = _sessions.get(key)
        if sess is None:
            root = campaign_dir(account)
            camp = state.Campaign(root=root, tier=TIER)
            camp.session = 1 + len(list((root / "sessions").glob("*.md"))) if (root / "sessions").is_dir() else 1
            sess = {"campaign": camp, "history": [], "messages": [], "pending": None, "stream": []}
            # Pick up where they left off, if they left off mid-session.
            try:
                saved = json.loads(_live_file(root).read_text(encoding="utf-8"))
                if saved.get("session") == camp.session:
                    camp.turns = saved.get("turns", 0)
                    camp.spent = float(saved.get("spent") or 0.0)
                    sess["stream"] = saved.get("stream") or []
                    sess["messages"] = saved.get("messages") or []
                    sess["history"] = dm.trim(sess["messages"])
                    sess["pending"] = saved.get("pending")
            except (OSError, ValueError):
                pass
            _sessions[key] = sess
        return sess


def _chips(sess) -> list:
    """Three things to try next, from the stream the player can see — and nothing else."""
    seen = [b.get("text", "") for b in sess.get("stream", [])[-6:]
            if b.get("kind") in ("dm", "said")]
    return chips.suggest((chr(10) + chr(10)).join(seen))


class Handler(BaseHTTPRequestHandler):
    server_version = "seren"

    # ── plumbing ─────────────────────────────────────────────────────────────
    def log_message(self, fmt, *args):  # quieter than the default
        pass

    def _send(self, code: int, body: bytes, ctype: str, extra: list[tuple[str, str]] | None = None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for key, value in extra or []:
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code: int, payload: dict, extra=None):
        self._send(code, json.dumps(payload).encode("utf-8"), "application/json", extra)

    def _body(self) -> dict:
        try:
            length = int(self.headers.get("Content-Length") or 0)
            return json.loads(self.rfile.read(min(length, 64_000)) or "{}")
        except (ValueError, json.JSONDecodeError):
            return {}

    def _sid(self) -> tuple[str, bool]:
        jar = SimpleCookie()
        try:
            jar.load(self.headers.get("Cookie") or "")
        except Exception:
            pass
        got = jar.get(SID_COOKIE)
        if got and got.value:
            return got.value, False
        return secrets.token_hex(8), True

    def _signed_in_slug(self) -> str:
        """The account named by a valid cookie, and nothing else.

        Kept separate from _account on purpose. The solo fallback can name a real account
        — SEREN_ACCOUNT=jay and an adopted folder called jay are the same string — so
        "which account is this request for" and "has this person proved who they are" are
        different questions, and anything that writes must ask the second one."""
        slug = auth.whoami(self.headers.get("Cookie") or "")
        return slug if slug and accounts.by_slug(corpus.ROOT, slug) else ""

    def _account(self) -> str:
        """Whose table this request is at. A signed cookie, or the solo account."""
        return self._signed_in_slug() or accounts.solo_slug()

    def _signed_in(self) -> bool:
        return bool(self._signed_in_slug())

    def _host(self) -> str:
        # nginx terminates TLS and tells us the name it was asked for.
        return (self.headers.get("X-Forwarded-Host")
                or self.headers.get("Host") or f"{HOST}:{PORT}").split(",")[0].strip()

    def _secure(self) -> bool:
        host = self._host()
        return not (host.startswith("localhost") or host.startswith("127."))

    def _redirect(self, to: str, extra=None):
        self.send_response(302)
        self.send_header("Location", to)
        self.send_header("Cache-Control", "no-store")
        for key, value in extra or []:
            self.send_header(key, value)
        self.end_headers()

    def _gated(self) -> bool:
        """True when the door is shut against this request.

        Signing in with Google is a way through the door, not a thing behind it — Andy has
        a Google account and will never have the shared password."""
        if self._signed_in():
            return False
        return gate.enabled() and not gate.cookie_ok(self.headers.get("Cookie") or "")

    # ── routes ───────────────────────────────────────────────────────────────
    def do_GET(self):
        path = self.path.split("?")[0]

        if path == "/api/health":
            return self._json(200, {
                "ok": True,
                "corpus": corpus.health(),
                "campaign": str(campaign_dir(self._account())),
                "bedrock": llm.ready(),
                "tier": TIER,
                "model": llm.model_for(TIER),
                "cap": llm.cap_for(TIER),
                "door": gate.enabled(),
                "google": auth.enabled(),
                "accounts": accounts.count(corpus.ROOT),
            })

        # ── signing in ───────────────────────────────────────────────────────
        if path in ("/auth/google", "/auth/google/"):
            if not auth.enabled():
                return self._json(503, {"error": "google sign-in is not configured"})
            query = urllib.parse.parse_qs(self.path.partition("?")[2])
            where, jar = auth.begin(self._host(), (query.get("next") or ["/"])[0])
            return self._redirect(where, [jar])

        if path == "/auth/google/callback":
            query = urllib.parse.parse_qs(self.path.partition("?")[2])
            cookies = self.headers.get("Cookie") or ""
            nxt = auth.check_state((query.get("state") or [""])[0], cookies)
            if nxt is None:
                # Either somebody else started this, or it sat too long. Both mean no.
                return self._redirect("/?signin=stale")
            code = (query.get("code") or [""])[0]
            if not code:
                return self._redirect("/?signin=cancelled")
            person = auth.exchange(code, self._host())
            if not person:
                return self._redirect("/?signin=failed")
            if not accounts.allowed(person["email"]):
                # Not on the guest list: no account is made, and the door says so.
                return self._redirect("/?signin=invite-only")
            row = accounts.upsert(corpus.ROOT, person["sub"], person["email"],
                                  person["name"], person["picture"])
            return self._redirect(nxt, [auth.cookie_header(row["slug"], self._secure())])

        if path in ("/auth/logout", "/auth/logout/"):
            return self._redirect("/", [auth.clear_header()])

        if path == "/api/me":
            slug = self._account()
            row = accounts.by_slug(corpus.ROOT, slug) if self._signed_in_slug() else None
            return self._json(200, {
                "signed_in": bool(row),
                "google": auth.enabled(),
                "account": slug,
                "email": (row or {}).get("email", ""),
                "name": (row or {}).get("name", ""),
                "picture": (row or {}).get("picture", ""),
                "plan": (row or {}).get("plan", "free"),
                "byok": llm.own_key_allowed((row or {}).get("email", "")),
                "since": (row or {}).get("created_at", 0),
            })

        if path in ("/", "/home"):
            return self._file(STATIC / "home.html")

        # The contract is public too: what she cannot do is the argument for sitting down.
        if path in ("/contract", "/contract/"):
            return self._file(STATIC / "contract.html")

        if path in ("/gate", "/gate/"):
            return self._send(200, gate.page(auth.enabled()).encode("utf-8"),
                              "text/html; charset=utf-8")

        if self._gated():
            return self._send(200, gate.page(auth.enabled()).encode("utf-8"),
                              "text/html; charset=utf-8")

        if path in ("/account", "/account/", "/settings", "/profile", "/preferences"):
            return self._file(STATIC / "account.html")

        if path in ("/shelf", "/shelf/", "/campaigns"):
            return self._file(STATIC / "shelf.html")

        if path == "/api/campaigns":
            account = self._account()
            try:
                current = current_file(account).read_text(encoding="utf-8").strip()
            except OSError:
                current = ""
            return self._json(200, {"account": account,
                                    "signed_in": bool(self._signed_in_slug()),
                                    "current": current,
                                    "campaigns": shelf.listing(corpus.ROOT, account, current)})

        if path in ("/play", "/play/", "/table"):
            return self._file(STATIC / "table.html")
        if path in ("/loom", "/loom/"):
            return self._file(STATIC / "loom.html")

        # The deal: published campaigns on their own card backs, then the dials and the book.
        if path in ("/deal", "/deal/"):
            return self._file(STATIC / "deal.html")
        if path == "/api/published":
            return self._json(200, {"campaigns": published.listing(), "own": published.own(),
                                    "characters": published.characters(),
                                    "fake_ai": weave.mocking()})
        if path.startswith("/characters/"):
            body = published.character_art(path[len("/characters/"):])
            if body is None:
                return self._json(404, {"error": "no such art"})
            return self._send(200, body, "image/webp")
        if path.startswith("/published/"):
            parts = path.split("/")
            body = published.art(parts[2], parts[3]) if len(parts) == 4 else None
            if body is None:
                return self._json(404, {"error": "no such art"})
            return self._send(200, body, "image/webp")
        if path == "/api/book":
            # The player's book: campaign.md of a module they wove. Player-safe by design:
            # the facts and fronts live in other files.
            slug = (urllib.parse.parse_qs(self.path.partition("?")[2]).get("slug") or [""])[0]
            if not published.SLUG.match(slug):
                return self._json(400, {"error": "bad slug"})
            folder = corpus.ROOT / "players" / self._account() / slug
            book = folder / "briefing.md"
            if not book.is_file():
                book = folder / "campaign.md"
            try:
                text = book.read_text(encoding="utf-8")
            except OSError:
                return self._json(404, {"error": "no such book"})
            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.send_header("Content-Disposition", f'attachment; filename="{slug}.md"')
            body = text.encode("utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            return self.wfile.write(body)
        if path == "/chat":
            return self._file(STATIC / "index.html")
        if path.startswith("/static/"):
            return self._file(STATIC / path[len("/static/"):])
        return self._json(404, {"error": "no such thing"})

    def _file(self, path: Path):
        try:
            path = path.resolve()
            if STATIC.resolve() not in path.parents and path != STATIC.resolve():
                return self._json(403, {"error": "no"})
            body = path.read_bytes()
        except OSError:
            return self._json(404, {"error": "no such file"})
        kinds = {".html": "text/html; charset=utf-8", ".js": "text/javascript",
                 ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png"}
        self._send(200, body, kinds.get(path.suffix, "application/octet-stream"))

    def _own_key(self):
        """The player's own Anthropic key from the request headers, if they sent one.

        Returns None (no key), "forbidden" (a key, but not an account allowed to use one),
        or (key, model, cap). The key is never stored or logged."""
        key = (self.headers.get("X-Seren-Key") or "").strip()
        if not key:
            return None
        slug = self._signed_in_slug()
        row = accounts.by_slug(corpus.ROOT, slug) if slug else None
        if not row or not llm.own_key_allowed(row.get("email", "")):
            return "forbidden"
        model = (self.headers.get("X-Seren-Model") or "sonnet").strip().lower()
        try:
            cap = float(self.headers.get("X-Seren-Cap") or 0)
        except ValueError:
            cap = 0.0
        return key[:300], model if model in llm.OWN_MODELS else "sonnet", cap if cap > 0 else None

    def do_POST(self):
        own = self._own_key()
        if own == "forbidden":
            return self._json(403, {"error": "your own key isn't switched on for this account. "
                                             "Remove it on your account page to play on ours."})
        if own is None:
            return self._post()
        key, model, cap = own
        with llm.own_key(key, model, cap):
            try:
                return self._post()
            except llm.OwnKeyError as exc:
                return self._json(400, {"error": str(exc)})

    def _post(self):
        path = self.path.split("?")[0]

        if path == "/api/me":
            # Settings. Only a signed-in person may change anything, and only their own
            # three fields — accounts.set_fields is the allow-list, not this handler.
            slug = self._signed_in_slug()
            if not slug:
                return self._json(401, {"error": "sign in first"})
            body = self._body()
            # An Anthropic key is never stored here: it stays in the player's browser
            # (DECISIONS.md, 19 Nov 2026). Any key saved by the old form is wiped.
            row = accounts.set_fields(
                corpus.ROOT, slug,
                **{k: str(body[k])[:400] for k in ("name",) if k in body}, api_key=""
            ) or {}
            return self._json(200, {"ok": True, "name": row.get("name", ""),
                                    "plan": row.get("plan", "free")})

        if path == "/api/gate":
            ok = gate.check(str(self._body().get("password") or ""))
            if not ok:
                return self._json(401, {"ok": False})
            return self._json(200, {"ok": True}, [gate.set_cookie_header()])

        if self._gated():
            return self._json(401, {"error": "the door is shut"})

        account = self._account()
        sid, fresh = self._sid()
        cookie = [("Set-Cookie", f"{SID_COOKIE}={sid}; Path=/; SameSite=Lax; HttpOnly")] if fresh else None
        sess = _session_for(account, sid)
        camp = sess["campaign"]

        if path in ("/api/campaign", "/api/campaign/archive", "/api/campaign/discard"):
            body = self._body()
            folder = shelf.find(corpus.ROOT, account, str(body.get("slug") or ""))
            if folder is None:
                return self._json(404, {"error": "no campaign of yours by that name"})

            if path == "/api/campaign/archive":
                on = bool(body.get("archived"))
                return self._json(200, {"ok": True, "archived": shelf.archive(folder, on)}, cookie)

            if path == "/api/campaign/discard":
                # Two locks: say the word, and do not be sitting at it.
                if not body.get("confirm"):
                    return self._json(400, {"error": "discarding a campaign needs confirm: true"})
                try:
                    playing = current_file(account).read_text(encoding="utf-8").strip()
                except OSError:
                    playing = ""
                if playing == folder.name:
                    return self._json(409, {"error": "that is the campaign you are at. "
                                                     "Pick another one first."})
                return self._json(200, {"ok": True, "trash": shelf.discard(corpus.ROOT, account, folder)}, cookie)

            # Sit down at it: the pointer on disk, and every cached table for this account
            # dropped so the next request builds from the campaign they just chose.
            files.write(current_file(account), folder.name)
            with _lock:
                for key in [k for k in _sessions if k.split(chr(0))[0] == account]:
                    _sessions.pop(key, None)
            return self._json(200, {"ok": True, "slug": folder.name, "play": "/table"}, cookie)

        if path == "/api/session":
            view = camp.player_view()
            view["cap"] = llm.cap_label(camp.tier)
            # Sent once, at the door: the parts of the table that are not in play.
            view["pages"] = camp.pages()
            view["sheet"] = camp.sheet()
            view["library"] = camp.library()
            view["campaign"] = camp.title()
            opening = [{"kind": "note", "text": f"SESSION {camp.session} — the table is set"}]
            if not corpus.ROOT.is_dir():
                opening.append({"kind": "note", "text": "NO CORPUS FOUND — set SEREN_CONTENT_DIR"})
            if not sess["stream"]:
                # A campaign nobody has played opens on the scene the weaver wrote, said by
                # her, before anybody types anything.
                said = camp.opening() if not dice.read(camp.ledger) else ""
                if said:
                    opening.append({"kind": "dm", "text": said})
                sess["stream"] = opening
            # Everything the player has been shown this session, so a refresh costs nothing.
            view["beats"] = sess["stream"]
            view["pending"] = bool(sess.get("pending"))
            view["chips"] = [] if view["pending"] else _chips(sess)
            _save(sess)
            return self._json(200, view, cookie)

        if path == "/api/turn":
            said = str(self._body().get("text") or "").strip()[:2000]
            if not said:
                return self._json(400, {"error": "say something"})
            if not llm.ready():
                return self._json(503, {"error": "the DM is not connected (no Bedrock)"})
            try:
                out = dm.take_turn(camp, sess["history"], said)
            except llm.CapReached as exc:
                return self._json(402, {"error": str(exc)})
            except llm.OwnKeyError as exc:
                return self._json(400, {"error": str(exc)})
            except Exception as exc:
                return self._json(500, {"error": f"{type(exc).__name__}: {exc}"})
            sess["history"] = dm.trim(out["messages"])   # cut on a turn boundary, never mid-turn
            sess["stream"].append({"kind": "said", "text": said})
            sess["stream"].extend(out["beats"])
            sess["pending"] = out.get("pending")
            sess["messages"] = out["messages"]
            view = camp.player_view()
            view["cap"] = llm.cap_label(camp.tier)
            view["beats"] = out["beats"]
            view["pending"] = bool(out.get("pending"))
            view["chips"] = [] if view["pending"] else _chips(sess)
            _save(sess)
            return self._json(200, view, cookie)

        if path == "/api/roll":
            # The player pressed the dice. The server rolls; the tray only ever shows
            # numbers it was given (ROLL-MECHANIC.md).
            pending = sess.get("pending")
            if not pending:
                return self._json(409, {"error": "nothing has been asked for"})
            try:
                out = dm.resume_roll(camp, sess.get("messages") or sess["history"], pending)
            except llm.CapReached as exc:
                return self._json(402, {"error": str(exc)})
            except llm.OwnKeyError as exc:
                return self._json(400, {"error": str(exc)})
            except Exception as exc:
                return self._json(500, {"error": f"{type(exc).__name__}: {exc}"})
            sess["pending"] = out.get("pending")
            sess["messages"] = out["messages"]
            sess["history"] = dm.trim(out["messages"])
            sess["stream"].extend(out["beats"])
            view = camp.player_view()
            view["cap"] = llm.cap_label(camp.tier)
            view["beats"] = out["beats"]
            view["pending"] = bool(out.get("pending"))
            view["chips"] = [] if view["pending"] else _chips(sess)
            _save(sess)
            return self._json(200, view, cookie)

        # Bring your own character: the ladder (the MCP app's tools, as routes; seren/web/bring.py)
        if path == "/api/character":
            b = self._body()
            return self._json(200, bring.bring(str(b.get("url") or ""), b.get("sheet")))
        if path == "/api/level":
            b = self._body()
            return self._json(200, bring.level(str(b.get("key") or ""), int(b.get("target") or 1), b.get("decisions") or {}))
        if path == "/api/save_build":
            b = self._body()
            return self._json(200, bring.save(str(b.get("key") or ""), int(b.get("target") or 1), b.get("decisions") or {},
                                              str(b.get("campaign") or ""), str(b.get("name") or "")))

        if path == "/api/weave":
            # The Loom hands over what it dealt; nothing here re-rolls it.
            body = self._body()
            picks = body.get("picks") or {}
            cards = body.get("cards") or {}
            if picks.get("campaign"):
                # Sealed cards were never sent to the browser; the weaver still gets them.
                for slot, card in published.sealed(str(picks["campaign"])).items():
                    cards.setdefault(slot, card)
            dials = body.get("dials") or {}
            if not cards.get("trope") or not cards.get("trouble"):
                return self._json(400, {"error": "that hand is not finished"})
            if not llm.ready():
                return self._json(503, {"error": "the weaver is not connected (no Bedrock)"})

            try:
                out = weave.weave(picks, dials, cards, tier=TIER)
                campaign_obj, spent = out["campaign"], out["spent"]
                problems = audit.check(campaign_obj) + weave.player_leaks(campaign_obj, picks, cards) + audit.gaps(campaign_obj)
                mended = False
                if problems:
                    # One fix pass: the auditor's complaints go back to the weaver before
                    # anybody is asked to deal again.
                    out = weave.mend(campaign_obj, problems, picks, dials, cards, tier=TIER)
                    campaign_obj, mended = out["campaign"], True
                    spent += out["spent"]
                    problems = audit.check(campaign_obj) + weave.player_leaks(campaign_obj, picks, cards)
                if problems:
                    return self._json(422, {"error": "the auditor refused it",
                                            "problems": problems, "spent": round(spent, 4)})
            except llm.CapReached as exc:
                return self._json(402, {"error": str(exc)})
            except llm.OwnKeyError as exc:
                return self._json(400, {"error": str(exc)})
            except Exception as exc:
                return self._json(500, {"error": f"{type(exc).__name__}: {exc}"})

            try:
                written = weave.book(campaign_obj, picks, dials, cards, tier=TIER)
                campaign_obj["briefing"], spent = written["book"], spent + written["spent"]
            except Exception as exc:
                return self._json(500, {"error": f"the book could not be written: {type(exc).__name__}: {exc}"})

            slug = weave.slugify(campaign_obj.get("title"), "a-campaign")
            root = corpus.ROOT / "players" / account
            module = root / "modules" / slug
            weave.write_module(module, campaign_obj, picks, dials, cards, body.get("seed"))

            # A module is inert. Playing it means instantiating a copy that may have state.
            live = root / slug
            if live.is_dir():
                slug = slug + "-" + secrets.token_hex(2)
                live = root / slug
            shutil.copytree(module, live)

            try:                       # remembered across restarts, and across tabs
                current_file(account).parent.mkdir(parents=True, exist_ok=True)
                files.write(current_file(account), slug)
            except OSError:
                pass

            with _lock:
                camp = state.Campaign(root=live, tier=TIER)
                camp.session = 1
                sess.update({"campaign": camp, "history": [], "messages": [],
                             "pending": None, "stream": []})
            _save(sess)
            return self._json(200, {
                "ok": True, "slug": slug, "title": campaign_obj.get("title"),
                "premise": campaign_obj.get("premise"), "opening": campaign_obj.get("opening"),
                "where": campaign_obj.get("where"), "mended": mended,
                "book": campaign_obj.get("briefing") or "",
                "spent": round(spent, 4), "play": "/table",
            }, cookie)

        if path == "/api/close":
            # The stream carries the player's own words; the chronicle is written in them.
            out = session_close.close(camp, sess["history"], sess.get("stream") or [])
            counts = out["counts"]
            sess["history"] = []
            sess["messages"] = []
            sess["pending"] = None
            sess["stream"] = []
            camp.session += 1
            try:
                _live_file(camp.root).unlink(missing_ok=True)   # the log is the record now
            except OSError:
                pass
            return self._json(200, {
                "beats": [
                    {"kind": "note", "text": f"SESSION CLOSED — {counts['rolls']} rolls, "
                                             f"{counts['facts_this_session']} facts, written to "
                                             + ", ".join(out["written"])},
                ] + ([{"kind": "note", "text": "THE CHRONICLE"},
                      {"kind": "dm", "text": out["chronicle"]}] if out.get("chronicle") else []) + [
                    {"kind": "note", "text": "THE RECORD"},
                    {"kind": "dm", "text": out["log"]},
                ],
                **camp.player_view(),
            }, cookie)

        return self._json(404, {"error": "no such thing"})


def main():
    solo = accounts.solo_slug()
    print(f"seren on http://{HOST}:{PORT}  corpus={corpus.ROOT}  campaign={campaign_dir(solo).name}")
    print(f"  door={'on' if gate.enabled() else 'OFF'}  google={auth.enabled()}  "
          f"accounts={accounts.count(corpus.ROOT)}  bedrock={llm.ready()}  tier={TIER} -> {llm.model_for(TIER)}")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
