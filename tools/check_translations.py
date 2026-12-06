#!/usr/bin/env python3
"""Check the Chinese translation bundles against the English source strings.

Usage:
    python tools/check_translations.py

Exits with status 1 when a key is missing/extra or a printf placeholder is
mismatched. Line-break differences are reported as warnings only, since they
are often a deliberate typographic choice.
"""

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MESSAGES = ROOT / "core" / "src" / "main" / "assets" / "messages"
TARGETS = ("_zh", "_zh-hant")
# Matches %s, %d, %1$s, %2$d, etc. Do NOT broaden this: %1$sx is one
# placeholder plus a letter, not two placeholders.
PLACEHOLDER = re.compile(r"%(?:\d+\$)?[sd]")
NEWLINE = "\\n"  # literal backslash-n in .properties files


def load(path: Path) -> dict:
    entries = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            entries[key] = value.strip()
    return entries


def main() -> int:
    errors = 0
    warnings = 0
    checked = 0

    for bundle in sorted(p for p in MESSAGES.iterdir() if p.is_dir()):
        name = bundle.name
        english = load(bundle / f"{name}.properties")

        for suffix in TARGETS:
            path = bundle / f"{name}{suffix}.properties"
            if not path.exists():
                print(f"ERROR  missing bundle: {path.relative_to(ROOT)}")
                errors += 1
                continue

            translated = load(path)
            checked += len(translated)

            for key in sorted(set(english) - set(translated)):
                print(f"ERROR  missing key: {path.relative_to(ROOT)} :: {key}")
                errors += 1
            for key in sorted(set(translated) - set(english)):
                print(f"ERROR  extra key: {path.relative_to(ROOT)} :: {key}")
                errors += 1

            for key in sorted(set(english) & set(translated)):
                src, dst = english[key], translated[key]
                src_ph = Counter(PLACEHOLDER.findall(src))
                dst_ph = Counter(PLACEHOLDER.findall(dst))
                if src_ph != dst_ph:
                    print(
                        f"ERROR  placeholder: {path.relative_to(ROOT)} :: {key} "
                        f"EN={dict(src_ph)} ZH={dict(dst_ph)}"
                    )
                    errors += 1

                src_nl, dst_nl = src.count(NEWLINE), dst.count(NEWLINE)
                if src_nl != dst_nl:
                    print(
                        f"WARN   line breaks: {path.relative_to(ROOT)} :: {key} "
                        f"EN={src_nl} ZH={dst_nl}"
                    )
                    warnings += 1

    print(f"\nChecked {checked} translated entries: {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
