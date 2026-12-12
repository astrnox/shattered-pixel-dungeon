# 破碎像素地牢 · 中文版

[English](README.md)

基于 [Shattered Pixel Dungeon](https://shatteredpixel.com/shatteredpd/) v4.0.3 的简体中文定制版。
这是一款开源的传统 Roguelike 地牢探索游戏：随机生成的关卡与敌人、数百种道具，每次冒险都不一样。

本项目是**非官方 fork**，由 [astrnox](https://github.com/astrnox) 维护，只保留简体中文与英文两种语言。

## 下载与安装

从 [Releases 页面](https://github.com/astrnox/shattered-pixel-dungeon/releases/latest) 下载：

| 文件 | 适用平台 | 说明 |
|---|---|---|
| `ShatteredPD-zh-4.0.3-Windows-Setup.exe` | Windows | 双击运行，自动解压到 `ShatteredPD-zh` 文件夹并启动，**无需安装 Java、无需管理员权限** |
| `ShatteredPD-zh-4.0.3-desktop.jar` | Windows / macOS / Linux | 通用 Java 包，需本机安装 Java 8+，命令行运行 `java -jar` |

绿色版 exe 解压后即可直接双击 `ShatteredPD-zh.exe` 游玩。存档位置：

- Windows：`%AppData%/.shatteredpixel/shatteredpixeldungeon/`
- macOS：`~/Library/Application Support/Shattered Pixel Dungeon/`
- Linux：`$XDG_DATA_HOME/.shatteredpixel/shattered-pixel-dungeon/`

## 中文版特色

相较上游版本，本 fork 做了这些本地化改进：

- **内置像素中文字体**：使用 Zpix v3.3.0，中文与英文统一像素风，无需自行配置字体（详见 [说明](docs/pixel-font.zh-CN.md)）
- **冒险指南全开**：14 页新手指南从一开始就能在日志里查阅，不必靠触发解锁
- **一分钟速查**：主菜单可直接查看核心操作与规则
- **每日挑战零门槛**：不需要先通关，所有玩家都能玩每日挑战
- **每日成绩历史**：排行榜页的日历按钮可查看每日分数记录
- **成绩分享**：每日结算页一键复制成绩文本，或生成分享图片
- **自动窗口尺寸**：设置 → 显示 → 窗口大小，可选自动适配屏幕 / 紧凑 / 宽屏
- **术语统一**：药剂、护甲、充能等译法经过统一校订，避免混用
- **存档兼容**：旧存档可正常读取，已删除语言的设置会自动迁移到简体中文

## 操作提示

- 鼠标左键点击地砖移动，点击敌人攻击；键盘方向键 / `WASD` 同样可用
- 点击放大镜按钮（或按 `V`）检视事物；双击放大镜搜索周围
- `空格` 等待一回合，`E` 使用当前道具，`Q` 快速槽位
- 日志按钮会闪烁提示有新指南页可读；设置里可以调整键位

完整指南在游戏内日志中，主菜单的"一分钟速查"也提供快速参考。

## 构建

需要 JDK 17+ 和 Gradle（项目自带 wrapper）。

```bash
# 桌面版 fat jar
./gradlew desktop:release -Pandroid.overridePathCheck=true

# Windows 自解压 EXE（需 7-Zip）
jpackage --type app-image --name ShatteredPD-zh --app-version 4.0.3 \
  --input desktop/build/libs --main-jar desktop-4.0.3.jar \
  --main-class com.shatteredpixel.shatteredpixeldungeon.desktop.DesktopLauncher \
  --icon desktop/src/main/assets/icons/windows.ico --dest build/app-image
cd build/app-image && 7z a -r ../app.7z ShatteredPD-zh
```

详见 [EXE 构建说明](docs/build-exe.zh-CN.md)、[桌面编译说明](docs/compiling-for-desktop.md)。

仓库自带 GitHub Actions [自动打包 workflow](.github/workflows/release-desktop-exe.yml)：
推送 `v*-zh` 格式的 tag，或手动触发，即可自动构建 EXE 并上传到对应 Release。

## 质量检查

```bash
python tools/check_translations.py   # 翻译 key / 占位符一致性
python tools/check_ui_overflow.py    # UI 溢出风险扫描
python tools/check_save_compat.py    # 存档核心文件未改动检查
```

这些检查已接入 CI，每次推送都会自动运行。

## 捐赠与赞助

如果喜欢这个中文版并希望支持后续维护，欢迎通过 [爱发电](https://afdian.com/a/astrnox) 赞助。
游戏本体完全免费开源，你的支持会用于版本维护与功能改进。

## 许可证

本项目遵循 GNU GPL v3 许可证，详见 [LICENSE](LICENSE)。原作版权归 Shattered Pixel Dungeon 开发团队所有；
本 fork 的中文修改由 astrnox 维护，不代表原作者立场。
