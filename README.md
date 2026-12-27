# One saturated magnetic lens?

At a fixed peak field limit, image an object at unit absolute magnification using a round magnetic electron lens with small prescribed Larmor rotation and no polarity reversal. Is the optimum unique and symmetric, with one saturated interval between strictly monotone sides? The object-to-image distance is free and the field may have disjoint components. See pages 2–3 for the precise axial model.

[25-page analysis](proof.pdf) · [text](proof.md) · [sources and checks](log.md)

**Partial results for review.** Normalize the maximum allowed Larmor rate to one. The least third-order spherical coefficient times the fifth power of the angle tends to 3125π²/512, with correction (47375/2048 − 3125π²/6144) times the angle squared and a smaller remainder. We identify the limiting weighted field of all families attaining the leading term, and show how the two-term trial can still be strictly improved. The exact structural question at all sufficiently small positive angles remains open to us.

![The limit in axial and rotation coordinates](profile.png)

The left plot uses axial distance divided by the angle. The right uses fraction of total rotation. The green curve on the right is the field multiplied by ray height and angle. The broken line is the ray slope. The plot shows a limit, not an exact optimizer at a positive angle.

## Trial checker

Tested with Python 3.12.3. Install python-flint 0.9.0. Use rational input: the rotation is in radians, each segment is [width in scaled coordinate s, left field, right field], with half-cosine interpolation. Use integers or quoted fractions in JSON. Widths must be positive, fields between zero and one, and the total area in s exactly one. The checker chooses the two external drifts to give exact imaging. The strict bound is on **angle⁵ times the coefficient**.

```sh
python pulse.py --theta 1/10 --below 61
python pulse.py --theta 1/10 --segments '[["399/500",0,1],["101/500",1,1],["399/500",1,0]]' --below 60.4206
python pulse.py --theta 1/10 --below 60
```

The last command is an intentional rejection. [pulse.py](pulse.py) uses Taylor series with explicit tail bounds (pages 21–22); it can certify trial upper bounds for 0 < angle ≤ 1, not global optimality. A failed enclosure does not disprove a bound. Use --order 56 for tighter enclosures. Very wide segments or strong focusing can defeat the positivity check.

## Other calculations

```sh
python -m pip install python-flint==0.9.0 sympy==1.14.0 numpy==2.5.5 scipy==1.18.1 matplotlib==3.11.2
python coefficients.py
MPLBACKEND=Agg python audit.py
```

[coefficients.py](coefficients.py) evaluates the correction two ways and differentiates the width-dependent trial. [audit.py](audit.py) uses an independent numerical shooting and aberration formula, checks reversed, separated and perturbed fields, and draws the figure.

[58 selected development records](development.jsonl) include source checks, public technical drafts, progress notes and test results. These excerpts include intermediate versions, not a complete transcript. Use the final files above to reproduce the results. Rebuild the PDF with [layout.tex](layout.tex), Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each), including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing.

Text, figure and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The OpenRSI Foundation may archive and redistribute the pinned materials under these terms.
