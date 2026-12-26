"""Small copies of Seren's art, for the table inside Claude.

    python seren/tools/small_art.py            write the ones that are missing or older than their original
    python seren/tools/small_art.py --check    say whether any are

A portrait is 400 KB at full size and the table shows it about 220 pixels wide. Until the art lives on a
proper host, it goes through a quick tunnel that can drop when it's asked for a lot at once (26 Dec). Each
original's copy sits beside it in `small/`, in the SEREN repo. The MCP server prefers the copy
(web/published.py); the web table keeps the originals. Needs Pillow.
"""
from __future__ import annotations

import sys
from pathlib import Path

SEREN = Path(__file__).resolve().parent.parent.parent.parent / "SEREN"
WIDE = {"header.webp": 1200, "card-back.webp": 400}


def jobs():
    shared = SEREN / "characters" / "shared" / "art"
    for p in sorted(shared.glob("*.webp")):
        yield p, 480
    for p in sorted((shared / "in-situ").glob("*.webp")):
        yield p, 640
    for p in sorted((SEREN / "campaigns" / "published").glob("*/art/*.webp")):
        if p.name in WIDE:
            yield p, WIDE[p.name]


def main() -> int:
    due = [(p, w) for p, w in jobs() if not (p.parent / "small" / p.name).is_file()
           or (p.parent / "small" / p.name).stat().st_mtime < p.stat().st_mtime]
    if "--check" in sys.argv:
        print("every small copy is up to date" if not due else "out of date: " + ", ".join(f"{p.parent.name}/{p.name}" for p, _ in due))
        return 1 if due else 0
    from PIL import Image
    for p, wide in due:
        out = p.parent / "small" / p.name
        out.parent.mkdir(exist_ok=True)
        im = Image.open(p)
        im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") and "transparency" in im.info or im.mode == "RGBA" else "RGB")
        if im.width > wide:
            im = im.resize((wide, round(im.height * wide / im.width)), Image.LANCZOS)
        im.save(out, "WEBP", quality=78, method=6)
        print(f"{p.parent.parent.name}/{p.parent.name}/{p.name}: {p.stat().st_size // 1024} KB to {out.stat().st_size // 1024} KB")
    print(f"{len(due)} written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
