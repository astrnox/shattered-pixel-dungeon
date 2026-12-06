# 中文像素字体接入

本分支已**内置 Zpix 像素中文字体**（v3.3.0，位于 `core/src/main/assets/fonts/zh_pixel.ttf`），
游戏会在所有平台用它渲染中英文，整体保持像素风。无需额外下载。

如需换成其他像素字体，替换该文件即可；文件缺失时会自动回退到系统字体。

## 一、准备字体文件

推荐 **Zpix（最像素）**：https://github.com/SolidZORO/zpix-pixel-font

下载发行版里的 `zpix.ttf`，重命名为 `zh_pixel.ttf`，放到：

```
core/src/main/assets/fonts/zh_pixel.ttf
```

如果网络可用，也可以直接运行脚本（默认下载 Zpix）：

```bash
bash tools/install_pixel_font.sh
# 或指定自己的字体 URL
bash tools/install_pixel_font.sh https://example.com/my-pixel-font.ttf
```

脚本会校验文件头是否为合法 TTF，失败会自动清理。

## 二、字体要求

- 必须是 TTF（非 TTC/OTF），需包含简体中文常用字（GB2312 范围即可）
- 建议 12px 或 16px 点阵设计，避免抗锯齿导致的模糊
- 文件体积建议小于 5 MB（移动端包体考虑）

## 三、回退行为

若没有放入 `zh_pixel.ttf`，游戏会自动使用原有的系统字体，不会报错：

- 桌面 / iOS：`droid_sans.ttf`
- Android：系统 `NotoSansCJK`（像素字体存在时优先使用）

## 四、验证

放入字体后重新构建，进入游戏查看菜单、日志与物品描述：
- 中文字符应为清晰的点阵字形，无描边、无抗锯齿发虚
- 若出现方块（缺字），说明字体未覆盖该字符，请换用覆盖更全的字体
