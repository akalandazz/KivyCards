"""Build a standalone executable of KivyCards with PyInstaller.

Usage:
    uv run python build.py

Output: dist/KivyCards.exe on Windows (dist/KivyCards elsewhere).
"""

import shutil
import sys
from pathlib import Path

import PyInstaller.__main__

ROOT = Path(__file__).resolve().parent


def main() -> None:
    for d in ("build", "dist"):
        shutil.rmtree(ROOT / d, ignore_errors=True)

    PyInstaller.__main__.run([str(ROOT / "kivycard.spec"), "--noconfirm", "--clean"])

    exe = ROOT / "dist" / ("KivyCards.exe" if sys.platform == "win32" else "KivyCards")
    if not exe.exists():
        sys.exit(f"Build failed: {exe} not found")
    print(f"\nBuilt {exe} ({exe.stat().st_size / 1_048_576:.1f} MB)")


if __name__ == "__main__":
    main()
