# PyInstaller spec for KivyCards. Build with:  uv run python build.py
import sys

from kivy.tools.packaging.pyinstaller_hooks import get_deps_minimal, hookspath, runtime_hooks

# Only the Kivy providers this app uses (no video/audio/camera/spelling).
deps = get_deps_minimal(video=None, audio=None, camera=None, spelling=None)

a = Analysis(
    ["kivycard.py"],
    pathex=[],
    datas=[("img2.jpg", "."), ("img3.jpg", ".")],
    hookspath=hookspath(),
    runtime_hooks=runtime_hooks(),
    noarchive=False,
    **deps,
)
pyz = PYZ(a.pure)

# On Windows, Kivy's SDL2/GLEW/ANGLE DLLs ship as separate kivy_deps packages.
dep_trees = []
if sys.platform == "win32":
    from kivy_deps import angle, glew, sdl2

    dep_trees = [Tree(p) for p in (sdl2.dep_bins + glew.dep_bins + angle.dep_bins)]

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    *dep_trees,
    name="KivyCards",
    debug=False,
    strip=False,
    upx=False,
    console=False,  # GUI app: no console window
)
