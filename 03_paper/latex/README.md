# LaTeX build (skeleton v0.1)

```bash
cd 03_paper/latex
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

Requires a TeX distribution (MiKTeX / TeX Live). Figures path: `../figures/fig1_gini_histogram.pdf`.

**Sync rule**: When `../drafts/` or `runs/*_canonical.md` change, update `main.tex` manually until automated export exists.

**JASSS**: Replace `\documentclass{article}` with JASSS template when submitting; migrate ODD to appendix per journal guide.
