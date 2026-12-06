#!/usr/bin/env python3
"""Check that save-data related code and keys are unchanged from upstream.

This fork changes only UI text, language bundles, fonts, and adds an optional
share helper. Game state serialization (Bundle keys, versions) must stay
identical so old save files keep working. This script verifies that:

  1. No save-related Java source file is modified relative to the upstream
     base commit recorded in SAVE_BASE.txt (if present).
  2. Critical save keys still exist in the source tree.

Usage:
    python tools/check_save_compat.py
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "core" / "src" / "main" / "java" / "com" / "shatteredpixel" / "shatteredpixeldungeon"

# Files that define save/load logic. These must remain byte-identical to upstream.
SAVE_FILES = [
    GAME / "Dungeon.java",
    GAME / "GamesInProgress.java",
    GAME / "Rankings.java",
    GAME / "Statistics.java",
    GAME / "actors" / "hero" / "Belongings.java",
]

# Keys we intentionally rely on being present.
CRITICAL_KEYS = ["seed", "depth", "version", "class", "gold"]


def main():
    problems = []
    base_file = ROOT / "tools" / "SAVE_BASE.txt"
    if base_file.exists():
        base = base_file.read_text(encoding="utf-8").strip()
        for f in SAVE_FILES:
            rel = f.relative_to(ROOT).as_posix()
            try:
                diff = subprocess.run(
                    ["git", "diff", "--quiet", base, "--", rel], cwd=ROOT
                ).returncode
                if diff != 0:
                    problems.append(f"MODIFIED save file: {rel}")
            except Exception as e:
                problems.append(f"Cannot check {rel}: {e}")
    else:
        print("NOTE: tools/SAVE_BASE.txt missing; skipping git-diff check.")

    # Key presence check (textual, works even without git history).
    all_src = "\n".join(
        p.read_text(encoding="utf-8", errors="ignore")
        for p in GAME.rglob("*.java")
    )
    for key in CRITICAL_KEYS:
        if not re.search(rf'["\']{re.escape(key)}["\']', all_src):
            problems.append(f"Missing critical save key literal: {key}")

    if problems:
        print("Save compatibility issues:")
        for p in problems:
            print("  -", p)
        return 1
    print("Save compatibility check passed: no save-critical files modified, keys present.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
