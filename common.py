"""Shared figure tokens + the graphviz render helper.

Every figN.py does `from common import *`. Colour tokens are the single source
of truth for the figure palette: no figure may hard-code a hex (see CLAUDE.md).
`render(dot, name)` shells out to graphviz `dot` to write fig/<name>.svg (and a
PNG preview, which is gitignored). fig5 is hand-built SVG and does not use this.
"""
import subprocess
import pathlib

FONT = "Helvetica"

INK        = "#22272e"   # body text
STROKE     = "#3a414a"   # neutral node borders
EDGE       = "#5a626b"   # arrows / connectors
GREEN      = "#2f6f4f"   # focal objective & the C6 bound (border / text)
GREEN_FILL = "#dcebe1"   # focal / bound fill
PLUS       = "#2f7a4f"   # + influence
MINUS      = "#b3402f"   # - influence
OCHRE      = "#9c6b1e"   # instrument tags / criteria
OCHRE_FILL = "#f1e3c8"
BLUE       = "#36527d"   # external factors / "advanced" objectives
BLUE_FILL  = "#dde6f1"
GREY_FILL  = "#eef0f2"   # neutral top node

ROOT = pathlib.Path(__file__).resolve().parent
FIG = ROOT / "fig"


def render(dot, name):
    """Run graphviz on `dot`, writing fig/<name>.svg (+ a PNG preview)."""
    FIG.mkdir(exist_ok=True)
    svg = FIG / f"{name}.svg"
    subprocess.run(["dot", "-Tsvg", "-o", str(svg)], input=dot.encode(), check=True)
    try:
        subprocess.run(
            ["dot", "-Tpng", "-Gdpi=200", "-o", str(FIG / f"{name}.png")],
            input=dot.encode(), check=True,
        )
    except Exception as exc:                          # PNG is an optional preview
        print(f"  (png skipped for {name}: {exc})")
    print(f"{name} ok")
