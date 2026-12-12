# Automated Windows EXE Build

The repo ships a GitHub Actions workflow: `.github/workflows/release-desktop-exe.yml`

## Triggers

1. **Manual**: GitHub repo → Actions → "Build & Publish Desktop EXE" → Run workflow, enter the release tag (default `v4.0.3-zh`)
2. **Automatic**: push a tag matching `v*-zh`

## What it does

1. Builds the fat jar (`desktop:release`) on a Windows runner
2. Creates a jpackage app image (bundled JRE, no Java install needed)
3. Packs it into a self-extracting EXE with 7-Zip (double-click extracts & launches)
4. Uploads it to the matching Release via `gh release upload --clobber`

## Artifact

- `ShatteredPD-zh-4.0.3-Windows-Setup.exe` — portable, no admin rights required
- Double-click → extracts to `ShatteredPD-zh` → launches the game

## Manual build

Requires JDK 17+ and 7-Zip:

```bash
./gradlew desktop:release -Pandroid.overridePathCheck=true
jpackage --type app-image --name ShatteredPD-zh --app-version 4.0.3 \
  --input desktop/build/libs --main-jar desktop-4.0.3.jar \
  --main-class com.shatteredpixel.shatteredpixeldungeon.desktop.DesktopLauncher \
  --icon desktop/src/main/assets/icons/windows.ico --dest build/app-image
cd build/app-image && 7z a -r ../app.7z ShatteredPD-zh
```

Note: if the local Windows Installer service is unavailable, jpackage's
`--type exe` (MSI wizard) fails, but `--type app-image` still works and yields
a usable EXE when combined with 7-Zip SFX.
