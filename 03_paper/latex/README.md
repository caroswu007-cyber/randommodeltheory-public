# LaTeX build

```bash
cd 03_paper/latex
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

Requires MiKTeX or TeX Live. Figures: `../figures/fig1_gini_histogram.pdf`.

When `../drafts/` or `02_code/runs/*_canonical.md` change, update `main.tex` to match.

For JASSS submission, switch to the journal class file and move the ODD appendix per their author guide.
