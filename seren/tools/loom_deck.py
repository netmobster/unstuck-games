"""The Loom's decks, as a campaign the fortune teller's table can deal with nothing locked.

    python seren/tools/loom_deck.py            write SEREN-AI/campaigns/published/from-scratch/deck.json
    python seren/tools/loom_deck.py --check    say whether that file still matches the Loom

The Loom's page (seren/web/static/loom.html) is where the cards are written. Edit them there, then run
this. "Make your own" on the shelf deals from the file it writes (web/published.py, own()). Needs node,
because the Loom's DATA is JavaScript.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

SEREN = Path(__file__).resolve().parent.parent
LOOM = SEREN / "web" / "static" / "loom.html"
OUT = SEREN.parent.parent / "SEREN" / "campaigns" / "published" / "from-scratch" / "deck.json"
SLOTS = ("trope", "world", "trouble", "origin", "companions", "posture", "persona")


def loom() -> dict:
    page = LOOM.read_text(encoding="utf-8")
    data = re.search(r"const DATA\s*=\s*(\{.*?\n\});", page, re.S)
    start = re.search(r"dials:\s*(\{ absurdity:[^}]*\})", page)
    if not data or not start:
        raise SystemExit("loom.html has changed shape: can't find DATA or the starting dials")
    code = f"console.log(JSON.stringify({{data:{data.group(1)},dials:{start.group(1)}}}))"
    out = subprocess.run(["node", "-e", code], capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return json.loads(out)


def deck() -> dict:
    got = loom()
    slots = {}
    for slot in SLOTS:
        cards = [{k: c[k] for k in ("id", "name", "line", "changes", "pulls") if c.get(k)} for c in got["data"]["cards"][slot]]
        slots[slot] = {"mode": "dealt", "deck": cards}
    return {"format": "seren-published/1", "slug": "from-scratch", "slots": slots,
            "dials": {"ranges": {d["id"]: [0, 100] for d in got["data"]["dials"]}, "defaults": got["dials"]}}


def main() -> int:
    text = json.dumps(deck(), ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        same = OUT.is_file() and OUT.read_text(encoding="utf-8") == text
        print("the deck matches the Loom" if same else "the deck is out of date: run python seren/tools/loom_deck.py")
        return 0 if same else 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    d = json.loads(text)
    print(f"wrote {OUT.name}: " + ", ".join(f"{k} {len(v['deck'])}" for k, v in d["slots"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
