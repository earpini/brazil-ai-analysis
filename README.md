# Leverage, not frontier

A multi-actor systems analysis of Brazil's position in the global AI order.

**[Read the report →](https://YOUR-USERNAME.github.io/REPO/)**

## About

A publication-ready policy working paper applying the TU Delft *Policy Analysis of
Multi-Actor Systems* framework (Enserink et al., 2010) to Brazil's AI strategy. It
reframes the question the Arq Foundation asked of Europe — how a power that cannot lead
at the frontier builds leverage instead — for a broad coalition of middle and
supply-chain powers, with Brazil as the first case.

The analysis runs the full method: means–ends analysis and focal-objective selection, an
objectives tree with criteria, a signed system diagram, qualitative scorecards and
scenario analysis, actor and institutional analysis, resource-dependency and
power–interest mapping, and a multi-actor system diagram. Six original diagrams are
embedded directly in the page as SVG.

## Build

The page is generated — don't edit `index.html` directly; the next build overwrites it.

```bash
pip install -r requirements.txt    # cairosvg
# plus system graphviz:  brew install graphviz   |   sudo apt-get install graphviz
python build.py                    # renders figures, inlines them, writes index.html
python -m http.server 8000         # preview at http://localhost:8000
```

Edit `template.html` (prose, tables, styling) or `fig1.py`–`fig6.py` (diagrams), then
rebuild. `CLAUDE.md` documents the full build, figure, and style conventions.

## Contents

- `index.html` — the complete report, self-contained (diagrams inline as SVG)
- `template.html`, `common.py`, `fig*.py`, `build.py` — source and build pipeline
- `CLAUDE.md` — conventions for editing (build, figures, voice, framing)
- `skills/` — writing-style skills applied as a finishing pass

## Author

Ettore Arpini

## License

Licensed under the [Apache License 2.0](LICENSE). See `NOTICE` for attribution to
preserve in redistributions.
