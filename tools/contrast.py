#!/usr/bin/env python3
"""Contrast between two colors, the way WCAG 2.2 calculates it. Needs only Python 3.9+.

    python tools/contrast.py "#1A1C1E" "#FFFFFF"     one pair
    python tools/contrast.py                         every pair in templates/design-tokens.json
    python tools/contrast.py my-tokens.json          every pair in another token file

Text needs 4.5, large or bold text and icons need 3.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

TOKENS = Path(__file__).resolve().parent.parent / "templates" / "design-tokens.json"

# What sits on what, and how much contrast it needs.
PAIRS = [
    ("text", "background", 4.5), ("text", "surface", 4.5), ("text", "surface-raised", 4.5),
    ("text-secondary", "background", 4.5), ("text-secondary", "surface", 4.5),
    ("text-secondary", "surface-raised", 4.5),
    ("on-accent", "accent", 4.5), ("accent", "background", 4.5), ("accent", "surface", 4.5),
    ("on-danger", "danger", 4.5), ("danger", "background", 4.5), ("danger", "surface", 4.5),
    ("success", "background", 4.5), ("success", "surface", 4.5),
    ("warning", "background", 4.5), ("warning", "surface", 4.5),
    ("outline", "background", 3.0), ("outline", "surface", 3.0),
    ("focus", "background", 3.0), ("focus", "surface", 3.0),
]


def channels(color: str) -> list[float]:
    found = re.fullmatch(r"#?([0-9a-fA-F]{6})", color.strip())
    if not found:
        raise SystemExit(f"{color!r} isn't a color like #1A1C1E")
    return [int(found.group(1)[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def luminance(color: str) -> float:
    red, green, blue = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels(color))
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(one: str, other: str) -> float:
    light, dark = sorted((luminance(one), luminance(other)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def one_pair(one: str, other: str) -> int:
    ratio = contrast(one, other)
    print(f"{ratio:.2f}:1")
    print("normal text (4.5):          ", "passes" if ratio >= 4.5 else "FAILS")
    print("large or bold, icons (3):   ", "passes" if ratio >= 3 else "FAILS")
    print("small text, ideal (7):      ", "passes" if ratio >= 7 else "not reached")
    return 0 if ratio >= 4.5 else 1


def token_file(path: Path) -> int:
    color = json.loads(path.read_text(encoding="utf-8"))["color"]
    failed = 0
    for theme in ("light", "dark"):
        shades = {name: token["$value"]["hex"] for name, token in color[theme].items() if isinstance(token, dict)}
        for front, back, needed in PAIRS:
            if front not in shades or back not in shades:
                print(f"{theme}: {front} on {back}: missing in the file")
                failed += 1
                continue
            ratio = contrast(shades[front], shades[back])
            if ratio < needed:
                failed += 1
            print(f"{theme:5} {front:>14} on {back:<14} {ratio:5.2f}  needs {needed}  {'ok' if ratio >= needed else 'FAILS'}")
    print("all pairs pass" if not failed else f"{failed} pairs fail")
    return 1 if failed else 0


if __name__ == "__main__":
    arguments = sys.argv[1:]
    if len(arguments) == 2:
        sys.exit(one_pair(*arguments))
    if len(arguments) <= 1 and "-h" not in arguments and "--help" not in arguments:
        sys.exit(token_file(Path(arguments[0]) if arguments else TOKENS))
    print(__doc__)
