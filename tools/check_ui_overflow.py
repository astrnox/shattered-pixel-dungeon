#!/usr/bin/env python3
"""Static check for potentially overflowing Chinese UI strings.

Shattered Pixel Dungeon's RenderedTextBlock wraps Chinese text between
individual characters, so long CJK descriptions are NOT an overflow risk.
Real risks are:
  1. an unbreakable run of Latin/digits wider than the window, and
  2. short single-line strings (no \n) used as button/label titles that are
     wider than the window budget.

This is a heuristic based on WndMessage.WIDTH_MAX (220px) and a 6px font.

Usage:
    python tools/check_ui_overflow.py [--size 6] [--limit 220] [--top 30]
"""

import argparse
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MESSAGES = ROOT / "core" / "src" / "main" / "assets" / "messages"
WIDTH_MAX = 220


def glyph_width(ch: str, size: float) -> float:
    if ch == " ":
        return size * 0.3
    if unicodedata.east_asian_width(ch) in ("W", "F"):
        return size
    return size * 0.6


def text_width(text: str, size: float) -> float:
    return sum(glyph_width(c, size) for c in text)


def strip_markup(text: str) -> str:
    return re.sub(r"_|\*\*", "", text)


def unbreakable_runs(text: str):
    """Runs without any CJK char or space - spans the renderer cannot wrap."""
    # CJK chars are explicit break points in RenderedTextBlock's splitter.
    parts = re.split(r"[\s\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]", text)
    return [p for p in parts if p]


def load(path: Path) -> dict:
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s and not s.startswith("#") and "=" in s:
            k, v = s.split("=", 1)
            out[k] = v.strip()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", type=float, default=6.0)
    ap.add_argument("--limit", type=float, default=WIDTH_MAX)
    ap.add_argument("--top", type=int, default=30)
    args = ap.parse_args()

    unbreakable = []
    single_line = []
    for bundle in sorted(p for p in MESSAGES.iterdir() if p.is_dir()):
        zh = load(bundle / f"{bundle.name}_zh.properties")
        for key, raw in zh.items():
            value = strip_markup(raw.replace("\\n", "\n"))
            for run in unbreakable_runs(value):
                w = text_width(run, args.size)
                if w > args.limit:
                    unbreakable.append((w, bundle.name, key, run))
            if "\n" not in value:
                w = text_width(value, args.size)
                if w > args.limit:
                    single_line.append((w, bundle.name, key, value))

    unbreakable.sort(key=lambda x: -x[0])
    single_line.sort(key=lambda x: -x[0])

    # long descriptions wrap fine (CJK breaks per character), so the real
    # overflow risk is short labels/buttons that are still too wide.
    short_labels = [x for x in single_line if len(x[3]) <= 24]
    short_labels.sort(key=lambda x: -x[0])

    print(f"Unbreakable runs wider than {args.limit:g}px: {len(unbreakable)}")
    for w, cat, key, run in unbreakable[: args.top]:
        print(f"  [{w:6.1f}px] {cat} :: {key} -> {run[:80]}")

    print(f"\nShort labels (<=24 chars) wider than {args.limit:g}px: {len(short_labels)}")
    for w, cat, key, value in short_labels[: args.top]:
        print(f"  [{w:6.1f}px] {cat} :: {key} = {value[:80]}")

    print(f"\nLong descriptions wider than {args.limit:g}px: "
          f"{len(single_line) - len(short_labels)} (auto-wrap, low risk)")
    if not unbreakable and not short_labels:
        print("\nResult: no high-risk overflow entries found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
