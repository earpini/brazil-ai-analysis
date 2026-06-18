#!/usr/bin/env python3
"""Build the report: template.html + figure scripts -> index.html.

Pipeline
--------
1. Run fig1.py .. fig6.py. Each writes fig/<name>.svg (+ .png).
   fig1-4,6 render via graphviz (the `dot` command, called from common.py);
   fig5 is a hand-built SVG (uses cairosvg only for its .png preview).
2. Inline each figure's SVG into template.html at its {{FIGN}} placeholder,
   giving the <svg> an explicit width/height taken from its viewBox. The
   intrinsic size is what lets the click-to-zoom lightbox scale correctly;
   in-page the CSS (.figbox svg{width:100%}) overrides it to stay responsive.
3. Write index.html (the file GitHub Pages publishes) and a byte-identical
   archive copy.

Usage
-----
    python build.py            # rebuild everything
    python build.py --no-figs  # re-inline existing fig/*.svg without re-rendering

Dependencies: python3, graphviz (system `dot`), cairosvg. See requirements.txt.
"""
import re
import sys
import subprocess
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
TEMPLATE = ROOT / "template.html"
OUT_PAGES = ROOT / "index.html"                                      # GitHub Pages publishes this
OUT_ARCHIVE = ROOT / "Brazil_AI_Leverage_MultiActor_Analysis.html"  # readable archive copy
FIG_SCRIPTS = [f"fig{i}.py" for i in range(1, 7)]
PLACEHOLDERS = {
    "{{FIG1}}": "fig/fig1_means_ends.svg",
    "{{FIG2}}": "fig/fig2_objectives_tree.svg",
    "{{FIG3}}": "fig/fig3_system.svg",
    "{{FIG4}}": "fig/fig4_resource_dep.svg",
    "{{FIG5}}": "fig/fig5_power_interest.svg",
    "{{FIG6}}": "fig/fig6_multiactor.svg",
}


def render_figures() -> None:
    (ROOT / "fig").mkdir(exist_ok=True)
    for script in FIG_SCRIPTS:
        print(f"  - {script}")
        subprocess.run([sys.executable, script], cwd=ROOT, check=True)


def inline_svg(svg_path: pathlib.Path) -> str:
    svg = svg_path.read_text()
    svg = svg[svg.find("<svg"):]                                  # drop XML / DOCTYPE preamble
    m = re.search(r'viewBox="([\d.\s]+)"', svg)
    if not m:
        raise ValueError(f"{svg_path.name} has no viewBox")
    _, _, w, h = m.group(1).split()
    svg = re.sub(r'(<svg[^>]*?)\swidth="[^"]*"', r"\1", svg, 1)   # strip any existing w/h
    svg = re.sub(r'(<svg[^>]*?)\sheight="[^"]*"', r"\1", svg, 1)
    svg = svg.replace("<svg", f'<svg width="{w}" height="{h}"', 1)  # intrinsic dims (for zoom)
    return svg


def build(render: bool = True) -> None:
    if render:
        print("Rendering figures...")
        render_figures()
    print("Inlining SVGs into template...")
    html = TEMPLATE.read_text()
    for placeholder, rel in PLACEHOLDERS.items():
        path = ROOT / rel
        if not path.exists():
            raise SystemExit(f"ERROR: {rel} missing - run without --no-figs first")
        html = html.replace(placeholder, inline_svg(path))
    if "{{FIG" in html:
        raise SystemExit("ERROR: an unfilled {{FIG...}} placeholder remains in template.html")
    OUT_PAGES.write_text(html)
    OUT_ARCHIVE.write_text(html)
    print(f"OK  wrote {OUT_PAGES.name} and {OUT_ARCHIVE.name}  ({len(html):,} chars)")


if __name__ == "__main__":
    build(render="--no-figs" not in sys.argv)
