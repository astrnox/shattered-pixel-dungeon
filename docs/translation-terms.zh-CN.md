# 中文翻译术语规范

本分支仅保留英文（源语言包）与简体中文（`_zh`），其余语言包已移除。
语言包位于 `core/src/main/assets/messages/<类别>/`。新增或审校文案时请参照下表，保证术语跨版本一致。

[English](translation-terms.md)

## 核心术语

| 英文 | 简体中文 | 繁體中文 | 说明 |
|---|---|---|---|
| wand | 法杖 | 法杖 | 消耗型魔法道具 |
| staff | 魔杖 | 魔杖 | 法师专属武器，可灌注法杖 |
| recharging | 充能 | 充能 | 增益名称；原文非 `wand` 时不得写成"法杖充能" |
| potion | 药剂 | 藥劑 | 不用"药水 / 藥水" |
| armor | 护甲 | 護甲 | 不用"盔甲" |
| scroll | 卷轴 | 卷軸 | |
| exotic scroll | 秘卷 | 秘卷 | 与普通卷轴区分 |
| artifact | 神器 | 神器 | |
| trinket | 饰物 | 飾品 | |
| glyph | 刻印 | 刻印 | |
| enchantment | 附魔 | 附魔 | |
| runestone | 符石 | 符石 | |
| lost inventory / lost backpack | 遗落行囊 | 遺落行囊 | |
| mechanism | 机关 | 機關 | 与 `trap`（陷阱）区分 |
| fallen hero's item | 遗物 | 遺物 | 与 `artifact`（神器）区分 |

## 规范

1. `wand` 与 `staff` 是两种物品，不可混用。法师把法杖**灌注进**魔杖，二者不是同义词。
2. `printf` 占位符必须逐字照抄：`%s`、`%d`、`%1$s`、`%2$s`。带序号的可以调整顺序，但数量必须与英文一致。
3. 尽量保持英文的换行结构（`\n`），它决定游戏内排版。
4. 每次同步上游后运行 `python tools/check_translations.py`。
5. 上游翻译协作在 [Transifex](https://explore.transifex.com/shattered-pixel/shattered-pixel-dungeon/)；
   本表用于本地维护此 fork。
