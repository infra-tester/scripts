# Android APK Tools (`apk-tools`)

A global, cross-platform (macOS, Windows, Linux) Python CLI utility to locate, open, rename, and install the latest built Android `.apk` in any React Native, Expo, Flutter, or native Android project.

## Installation

Zero external dependencies (Python 3.8+ standard library only).

### Option 1: `pip` / `pipx` (macOS, Windows, Linux)

```bash
pip install -e .
# or
pipx install .
```

### Option 2: Direct Symlink (macOS / Linux)

```bash
chmod +x apk_tools.py
ln -sf "$(pwd)/apk_tools.py" ~/.local/bin/apk-tools
```

## Usage

Run from anywhere inside a project (or pass `--dir <path>`):

```bash
apk-tools open                 # Open the folder containing the latest APK
apk-tools rename               # Rename to <project>[_<flavor>]_<type>_<Mon>_<DD>.apk
apk-tools path                 # Print the full path to the latest APK
apk-tools install              # Install the latest APK via `adb install -r`
```

### Options

- `--debug` — Filter to debug APKs only
- `--release` — Filter to release APKs only
- `--dir <path>` — Target a specific project directory instead of the current working directory
- `-h, --help` — Show help

## Supported Project Layouts

Automatically searches standard APK output paths:
- `android/app/build/outputs/apk/**` (React Native / Expo, any flavor)
- `app/build/outputs/apk/**` (Native Android)
- `build/app/outputs/flutter-apk/**` and `build/app/outputs/apk/**` (Flutter)
