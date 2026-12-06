#!/usr/bin/env bash
# Install a pixel-style CJK font for the Chinese edition.
# Run from anywhere; it places the font where the game looks for it.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET="$ROOT/core/src/main/assets/fonts/zh_pixel.ttf"
URL="${1:-https://github.com/SolidZORO/zpix-pixel-font/releases/download/v3.3.0/zpix.ttf}"

if [ -f "$TARGET" ]; then
  echo "Already installed: $TARGET"
  exit 0
fi

echo "Downloading pixel CJK font from:"
echo "  $URL"
curl -L --fail --retry 3 -o "$TARGET" "$URL"

# sanity check: must be a real TTF (starts with 00 01 00 00)
MAGIC=$(od -An -tx1 -N4 "$TARGET" | tr -d ' \n')
if [ "$MAGIC" != "00010000" ]; then
  echo "Downloaded file is not a valid TTF, removing." >&2
  rm -f "$TARGET"
  exit 1
fi

echo "Installed: $TARGET"
echo "Now rebuild the game. Both Latin and CJK text will use the pixel font."
