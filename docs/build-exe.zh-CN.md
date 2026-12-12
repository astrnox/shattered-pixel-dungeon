# 自动生成 Windows EXE

仓库自带 GitHub Actions workflow：`.github/workflows/release-desktop-exe.yml`

## 触发方式

1. **手动**：GitHub 仓库 → Actions → "Build & Publish Desktop EXE" → Run workflow，填写要挂载的 Release tag（默认 `v4.0.3-zh`）
2. **自动**：推送形如 `v*-zh` 的 tag

## 流程

1. 在 Windows runner 上构建 fat jar（`desktop:release`）
2. 用 jpackage 生成 app-image（自带 JRE，免安装 Java）
3. 用 7-Zip 打包成自解压 EXE（双击解压后自动启动游戏）
4. 通过 `gh release upload` 挂载到对应 Release（`--clobber` 覆盖同名旧文件）

## 产物

- `ShatteredPD-zh-4.0.3-Windows-Setup.exe` —— 绿色版，无需管理员权限
- 下载后双击 → 解压到 `ShatteredPD-zh` 文件夹 → 自动运行

## 本地手动构建

需要 JDK 17+、7-Zip：

```bash
./gradlew desktop:release -Pandroid.overridePathCheck=true
jpackage --type app-image --name ShatteredPD-zh --app-version 4.0.3 \
  --input desktop/build/libs --main-jar desktop-4.0.3.jar \
  --main-class com.shatteredpixel.shatteredpixeldungeon.desktop.DesktopLauncher \
  --icon desktop/src/main/assets/icons/windows.ico --dest build/app-image
cd build/app-image && 7z a -r ../app.7z ShatteredPD-zh
```

注：本机若 Windows Installer 服务不可用，jpackage 的 `--type exe`（MSI 安装向导）会失败，
但 `--type app-image` 不受影响，配合 7-Zip 即可得到可用的 EXE。
