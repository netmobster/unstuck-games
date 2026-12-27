"""What the Doorkeeper asks for, and what the book writer is told. No network, no model.

    python seren/web/test_doorkeeper.py        (from the repo root, or anywhere)
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
os.environ["SEREN_AI"] = "mock"
os.environ.setdefault("SEREN_PUBLISHED", str(HERE.parent.parent.parent / "SEREN" / "campaigns" / "published"))

import audit  # noqa: E402
import published  # noqa: E402
import weave  # noqa: E402

FAILS: list[str] = []


def check(ok: bool, what: str) -> None:
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


camp = weave._mock_campaign({}, {"posture": {"name": "Schemer"}})
check(audit.check(camp) == [], "the canned campaign passes the hard rules")
check(audit.gaps(camp) == [], "and has no gaps")

no_trigger = json.loads(json.dumps(camp))
no_trigger["fronts"][2]["advances_when"] = ""
check(len(audit.gaps(no_trigger)) == 1, "a front that never says what moves it is sent back")
check(audit.check(no_trigger) == [], "but is never a reason to refuse the campaign")

owes = json.loads(json.dumps(camp))
owes["opening"] = "A clerk takes your elbow and regrets the timing, but your bond falls due at the burial."
check(any("how much" in p for p in audit.gaps(owes)), "a bond with no figure is sent back")
for sum_ in ("forty gold", "40 gp", "two hundred gold crowns", "1,200 silver"):
    paid = json.loads(json.dumps(owes))
    paid["facts"][0]["fact"] = f"The bond is for {sum_}, signed in Saltgate."
    check(audit.gaps(paid) == [], f"with a figure it passes: {sum_}")
secret = json.loads(json.dumps(camp))
secret["facts"][0]["fact"] = "The guild holds a bond nobody has mentioned."
check(audit.gaps(secret) == [], "a secret debt isn't the player's to be told about")

pim = {"name": "Pim Ashcombe", "age": 15, "does": "volunteers", "friction": "is not ready, and knows it"}
young = dict(camp, companions=[pim])
check(any("grown adult" in p for p in audit.check(young)), "a fifteen-year-old companion is refused")
check(audit.check(dict(camp, companions=[dict(pim, age="19")])) == [], "at nineteen she is fine, written as a number or as text")
ageless = dict(camp, companions=[{k: v for k, v in pim.items() if k != "age"}])
check(any("no age" in p for p in audit.gaps(ageless)) and audit.check(ageless) == [], "a companion with no age is sent back, never refused")
dog = {"name": "Ha'penny", "age": "animal", "does": "knows", "friction": "has not settled"}
check(audit.check(dict(camp, companions=[dog])) == [] and audit.gaps(dict(camp, companions=[dog])) == [],
      "a dog is an animal, not a child: no age asked for, nothing refused")
check("SEX IS NOT" in weave.SYSTEM and "GROWN ADULT" in weave.SYSTEM and "never past a kiss" in weave.BOOK_SYSTEM,
      "the weaver and the book writer are both told the content rule")

check(weave.slugify("Ha'penny") == "hapenny" and weave.slugify("Ha\u2019penny") == "hapenny", "Ha'penny is hapenny")
check(weave.slugify("Agnes Tull's Press!") == "agnes-tulls-press", "and other names still slug")

shelf = next((c for c in published.listing() if c.get("slug") == "blood-and-ink"), None)
if shelf:
    side = weave._player_side(camp, {"pc": {"id": "shared:sylas-fennick", "name": "Sylas Fennick"}}, shelf, {})
    sheet = json.dumps(side.get("their_sheet") or {})
    check("Invisibility" in sheet and "Dark One" in sheet, "the book writer gets Sylas's real sheet at level 3")
    check("Hellish Rebuke" not in sheet and "Counterspell" not in sheet, "and nothing he doesn't have at that level")
    check(weave._player_side(camp, {"pc": {"name": "Wren"}}, shelf, {})["their_sheet"] is None, "a character we don't hold has no sheet to give")
    own = published.own()
    check(bool(own) and all(s["mode"] == "dealt" and len(s["deck"]) >= 4 for s in own["deck"]["slots"].values()),
          "make your own deals every slot and locks nothing")
    check(all(own["deck"]["dials"]["ranges"][k] == [0, 100] for k in own["deck"]["dials"]["defaults"]), "with every dial open")
    check("from-scratch" not in [c["slug"] for c in published.listing()], "and it isn't on the shelf as a campaign")
    hand = {k: (s["deck"][:2] if k == "companions" else s["deck"][0]) for k, s in own["deck"]["slots"].items()}
    hand["pc"] = {"id": "shared:sylas-fennick", "name": "Sylas Fennick"}
    asked = weave.full_brief({"level": 5}, own["deck"]["dials"]["defaults"], hand)
    check("THIS STORY IS YOURS" in asked and "level 5" in asked and "PUBLISHED CAMPAIGN" not in asked, "the weaver is told the story is its own")
    check("THIS STORY IS YOURS" not in weave.full_brief({"campaign": "blood-and-ink"}, {}, hand), "and only then")
    five = weave._player_side(camp, hand, None, {}, 5)["their_sheet"]
    check(bool(five) and five["level"] == "5" and "Counterspell" in json.dumps(five), "and the book writer still gets the sheet, at that level")
else:
    print("skip the published campaigns aren't beside this checkout")

print("\nall passed" if not FAILS else f"\n{len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
