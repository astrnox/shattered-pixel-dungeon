# Chinese Translation Conventions

This fork ships only English (source bundle) and Simplified Chinese (`_zh`).
All other language bundles were removed deliberately. Bundles live under
`core/src/main/assets/messages/<category>/`. Consult this table when adding or
reviewing strings so terminology stays consistent across updates.

[中文版](translation-terms.zh-CN.md)

## Core terminology

| English | 简体中文 | 繁體中文 | Note |
|---|---|---|---|
| wand | 法杖 | 法杖 | consumable magic item |
| staff | 魔杖 | 魔杖 | Mage's weapon; can be imbued with a wand |
| recharging | 充能 | 充能 | buff name — do not write 法杖充能 unless the source says `wand` |
| potion | 药剂 | 藥劑 | never 药水 / 藥水 |
| armor | 护甲 | 護甲 | never 盔甲 |
| scroll | 卷轴 | 卷軸 | |
| exotic scroll | 秘卷 | 秘卷 | distinct from a regular scroll |
| artifact | 神器 | 神器 | |
| trinket | 饰物 | 飾品 | |
| glyph | 刻印 | 刻印 | |
| enchantment | 附魔 | 附魔 | |
| runestone | 符石 | 符石 | |
| lost inventory / lost backpack | 遗落行囊 | 遺落行囊 | |
| mechanism | 机关 | 機關 | distinct from `trap` (陷阱) |
| fallen hero's item | 遗物 | 遺物 | distinct from `artifact` (神器) |

## Rules

1. Keep `wand` and `staff` distinct — they are different items. A Mage *imbues*
   a wand into his staff; they are not synonyms.
2. Copy `printf` placeholders exactly: `%s`, `%d`, `%1$s`, `%2$s`. Indexed
   placeholders may be reordered, but counts must match the English source.
3. Keep the English line-break structure (`\n`) where practical, since it
   controls in-game layout.
4. After syncing from upstream, run `python tools/check_translations.py`.
5. Upstream translation collaboration happens on
   [Transifex](https://explore.transifex.com/shattered-pixel/shattered-pixel-dungeon/).
   This table is for maintaining this fork locally.
