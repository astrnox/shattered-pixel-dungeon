# Pixel Chinese Font Setup

This fork **bundles the Zpix pixel CJK font** (v3.3.0, at
`core/src/main/assets/fonts/zh_pixel.ttf`). Every platform uses it for both
Latin and Chinese text, keeping the whole UI pixelated. No extra download needed.

To use a different pixel font, just replace that file. If it is missing, the
game falls back to the stock system fonts.

[中文版](pixel-font.zh-CN.md)

## 1. Get a font

Recommended: **Zpix** — https://github.com/SolidZORO/zpix-pixel-font

Download `zpix.ttf` from the releases page, rename it to `zh_pixel.ttf`, and put it at:

```
core/src/main/assets/fonts/zh_pixel.ttf
```

If you have network access, the helper script does this for you:

```bash
bash tools/install_pixel_font.sh
# or pass your own URL
bash tools/install_pixel_font.sh https://example.com/my-pixel-font.ttf
```

The script verifies the TTF magic bytes and cleans up on failure.

## 2. Font requirements

- Must be TTF (not TTC/OTF), with Simplified Chinese coverage (GB2312 is enough)
- Prefer a 12px or 16px bitmap design; avoid heavy anti-aliasing
- Keep it under 5 MB for mobile build size

## 3. Fallback

Without `zh_pixel.ttf`, the game silently falls back to the stock fonts:

- Desktop / iOS: `droid_sans.ttf`
- Android: system `NotoSansCJK`

## 4. Verify

Rebuild and check menus, the journal, and item descriptions:
- Chinese glyphs should be crisp bitmap shapes, not blurry
- If you see tofu boxes, the font lacks those glyphs — use a more complete one
