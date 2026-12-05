# KivyCards

A Kivy demo of a Material-style `Card` widget with a simulated drop shadow, laid out in a responsive grid.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/)

uv installs the right Python (3.13, pinned in `.python-version`) and all dependencies for you.

## Run locally

```sh
uv sync            # create .venv and install dependencies
uv run kivycard    # launch the app
```

`uv run python kivycard.py` also works.

The demo loads the images `img2.jpg` and `img3.jpg` from the repo root, so run it from there. Replace them with any images of the same names to change what the cards show.

## Build an executable

```sh
uv run python build.py
```

This produces a single self-contained file, `dist/KivyCards.exe`, with Python, Kivy and the images bundled in. Copy it anywhere and double-click to run; no Python install is needed. Build on the OS you are targeting: a Windows build makes a Windows exe.

## Development

```sh
uv run ruff check .     # lint
uv run ruff format .    # format
uv add <package>        # add a dependency
```

## Using the Card widget

```kv
Card:
    elevation: 0.2              # shadow opacity, 0 to 0.5
    border_shadow_radius: 10    # corner radius
    border_shadow_color: "#0B0B0B"
    joint: "round"              # round | miter | bevel | none
```
