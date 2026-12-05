# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A single-file Kivy demo ([kivycard.py](kivycard.py)) of a reusable `Card` widget: a Material-style card with a simulated drop shadow, laid out in a responsive grid.

## Running

Managed with uv (`pyproject.toml`, `uv.lock`; Python pinned to 3.13 in `.python-version`, and capped `<3.14` to stay on versions Kivy ships wheels for).

```
uv sync                 # install deps into .venv
uv run kivycard         # launch (entry point -> kivycard:main)
uv run ruff check .     # lint (ruff is a dev dependency)
uv run ruff format .
uv run python build.py  # one-file exe -> dist/KivyCards.exe (PyInstaller)
```

Packaging: [kivycard.spec](kivycard.spec) uses Kivy's PyInstaller hooks (`get_deps_minimal`, so video/audio/camera/spelling are excluded) and on Windows adds the `kivy_deps` SDL2/GLEW/ANGLE DLL trees. New image/data files must be added to `datas` in the spec. `kivycard.py` calls `resource_add_path` with `sys._MEIPASS` (frozen) or its own directory, which is how KV `source:` paths resolve inside the exe. The exe has no console; check `~/.kivy/logs/` for runtime errors.

There is no test suite. The app only starts via `main()`, so `import kivycard` is safe. The KV string is still loaded at import time, though.

The KV layout loads the demo images `img2.jpg` and `img3.jpg` (generated placeholders) by bare filename; they resolve through Kivy's resource paths (see Packaging above), so any working directory works.

## Architecture

- **KV + Python split in one file.** All layout and drawing lives in the KV string passed to `Builder.load_string`. The Python classes only declare properties and helpers. Rules `<MyBox>` and `<Card>` in the KV bind to the `MyBox` and `Card` classes by name.
- **`Card` (BoxLayout)**: the shadow is faked in `canvas.before` by drawing four stacked `Line(rounded_rectangle=...)` strokes. Each stroke is narrower and slightly more opaque than the one before it. Opacity comes from `Card.get_color(hex, elevation, additive)`, which sets alpha = `elevation + additive`. Tunable properties: `elevation` (bounded 0–0.5), `border_shadow_color`, `border_shadow_radius`, `border_shadow_width`, `joint`, `cap`.
- **`MyBox` (GridLayout)**: picks the column count from `Window.width` (4 at ≥900px, 3 at ≥600px, otherwise 2), so the grid responds to window size.

## Gotchas

- KV is indentation-sensitive. The `<Card>` canvas block mixes tabs and spaces; keep the indentation of any line you edit consistent with its neighbors, or the parser will fail.
- `elevation` is a `BoundedNumericProperty`, so a value above 0.5 raises an error rather than being clamped.
