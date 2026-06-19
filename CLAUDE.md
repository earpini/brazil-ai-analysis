# CLAUDE.md — working notes for this repo

A publication-ready policy working paper: a TU-Delft-style *Policy Analysis of
Multi-Actor Systems* (Enserink et al., 2010) applied to Brazil's position in the
global AI order. Single self-contained HTML page, six original diagrams inlined as
SVG, published on GitHub Pages. Author byline is **Ettore Arpini** (never "Ettore de
Lacerda Arpini").

## Build & deploy

```bash
brew install graphviz                   # system `dot` (fig1-4,6); arm64 needs Homebrew
python3 -m venv .venv                   # use a venv with Homebrew's python, NOT system python
.venv/bin/pip install -r requirements.txt   # cairosvg
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python build.py   # render + inline -> index.html
.venv/bin/python -m http.server 8000    # preview at http://localhost:8000  (or: open index.html)
git add -A && git commit -m "..." && git push   # GitHub Pages serves index.html from root
```

On Apple-silicon macOS the `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` prefix is
**required**: cairosvg's cairocffi loads libcairo via `dlopen`, and macOS SIP strips
`DYLD_*` from the system `/usr/bin/python3`, so cairo is only found when (a) you use a
non-system (Homebrew) python and (b) point it at the brew lib dir. Hence the venv.

`build.py` is the only build step. Editing `index.html` by hand is pointless — it is a
generated file and the next `python build.py` overwrites it. **Edit `template.html` (prose,
tables, CSS) or the `figN.py` scripts (diagrams), then rebuild.**

## Repo map

| File | Role |
|---|---|
| `template.html` | **Source.** All prose, tables, CSS, and `{{FIG1}}`..`{{FIG6}}` placeholders. |
| `common.py` | Figure style tokens + `render(dot, name)` (calls graphviz `dot`). |
| `fig1.py`..`fig6.py` | One diagram each. fig1–4,6 are graphviz; **fig5 is hand-built SVG**. |
| `build.py` | Runs the figure scripts, inlines each SVG into the template, writes `index.html`. |
| `index.html` | **Generated, published.** Plus a byte-identical archive copy. |
| `fig/` | Generated SVG/PNG (intermediate; PNGs gitignored). |

## Figure system

- Colour tokens live in `common.py` and must be used (no hard-coded hex in figures):
  `INK` text, `STROKE` borders, `EDGE` arrows, `GREEN`/`GREEN_FILL` focal & the C6 bound,
  `PLUS`/`MINUS` +/−, `OCHRE`/`OCHRE_FILL` instrument tags & partner items,
  `BLUE`/`BLUE_FILL` external factors & "advanced" objectives, `GREY_FILL` neutral.
- `build.py` gives each inlined `<svg>` an explicit `width`/`height` from its `viewBox`.
  This is load-bearing: the click-to-zoom lightbox needs intrinsic dimensions to scale.
  Don't strip width/height in the injection.
- Figure 6 keeps an internal variable named `gs` for the partner actor's colour — that is
  just a dict key. The visible labels say "Middle-power partners", never "Global South".

## HTML / CSS gotchas (learned the hard way)

- **Entities break naive string edits.** `template.html` is full of `&mdash; &rsquo; &ndash;`.
  Edit with Python `str.replace()` plus an `assert text.count(old) == 1`, not brittle tools.
- **Lightbox is pure CSS, no JavaScript** (a hidden checkbox toggled by clicking the figure).
  Inline `<script>` is blocked in some sandboxed previews, so keep it CSS-only.
- **`.wide` figures must not use `transform` to centre.** A `transform` on an ancestor makes
  `position:fixed` resolve to that element, which traps the fullscreen zoom overlay at the
  figure's width. Centre with margins: `margin-left:calc(50% - min(47vw,570px))`.
- No `localStorage`/`sessionStorage` — not needed, and blocked in previews anyway.

## Voice & style (non-negotiable — the author pushes back hard on AI tells)

Two skills in `skills/` encode this; apply both as a finishing pass on any prose.

- **Single emphasis dash only.** Never a parenthetical dash *pair* (`— x —`). Use a colon,
  semicolon, or commas instead. This is the #1 tell to avoid.
- Spare declarative sentences; facts carry the conclusion. **No** tidy rhetorical triads,
  **no** throat-clearing openers ("Stated plainly", "It is worth noting"), **no** performed
  significance ("and they are real", "The reading is uncomfortable", "deserves a word"),
  **no** meta self-reference ("this revision adds").
- Calibrated verbs: "contributed to", "supported", "in the lead-up to" — never overclaim.
- British spellings: organise, programme, datacentre, favourable, analyse, neighbour.
- Active voice; sentences under ~30 words; cut filler.

## Framing (current, consistent across prose, tables, and all figures)

- Thesis: capability is concentrating in the US and China; a country outside that frontier
  gains by pooling leverage and writing multilateral rules, not by racing. Brazil is the
  **first case of a general argument** about a broad **middle-power coalition**.
- "Middle powers" is used in the broad sense (Canada/South Korea through Brazil/Indonesia)
  plus supply-chain states across the AI stack. The coalition is also a vehicle for
  **peer-learning and cooperation** among countries outside the frontier.
- **"Global South" is retired** everywhere except the literal doctrine term "South-South
  cooperation" in Appendix A12. Do not reintroduce it.
- Recommendations carry `(M1)`–`(M5)` codes but the plain sentences must stand alone for a
  general reader (a lead-in says the codes are optional).
- The means-ends tree (Figure 1) is rooted in the national project's six macro-objectives:
  the strategy **advances** four (tech-sovereignty [focal], neo-industrialisation, energy
  transition as an asset, foreign-policy autonomy) and is **bounded by** two (ecological
  transformation, social inclusion → criterion C6). Delivering the latter in their own right
  is out of scope.

## Canonical facts (keep consistent; verify before changing)

Santos Dumont 18.85 petaflops (2025) · PBIA R$23.03 bn, 5 axes · PL 2338/2023 (AI law) ·
STF Art. 19 ruling + TSE electoral-AI rules (2025) · REDATA = MP 1.318/2025 · TFFF launched
Belém Nov 2025, >US$6.7 bn / 66 countries · Arq Foundation EU ~5% compute vs US ~78% ·
~31.3 m jobs AI-exposed (26.8%→30.5%). Source brief and the Arq essay are linked in the
references (r1, https://www.arq.foundation/research/preparing-europe-for-transformative-ai).

## Never reintroduce

"Global South" (outside Appendix A12) · the `lead` first-paragraph style (uniform body size) ·
a `transform` on `.wide` · parenthetical dash pairs · the byline "de Lacerda" · JavaScript in
the page · hard-coded figure colours.
