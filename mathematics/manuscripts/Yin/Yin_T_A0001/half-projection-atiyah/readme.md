# Note Source: A Half-Projection Criterion for the Strong Atiyah Conjecture

Author: Yin (`Sheng Yin`).

## Purpose and Inputs

This directory holds the standalone short note **A half-projection criterion for the strong Atiyah conjecture** inside the [Yin_T_A0001 manuscript project](../readme.md).
The entry file is [main.tex](main.tex).
It inputs the four section files in `sections/` and the local BibTeX subset [references.bib](references.bib).
Complete bibliographic data remains in the [canonical bibliography](../../../../literature/references.bib).
No figures or external network inputs are required.

## Build

Compile from this directory with pdfLaTeX and BibTeX:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The document uses `amsart` (`11pt,reqno`), `fontenc`, `lmodern`, `amsmath`, `amssymb`, `mathtools`, `geometry`, `microtype`, `needspace`, and `hyperref`.
The bibliography uses the local [yin-amsalpha.bst](yin-amsalpha.bst) style.

## Verification Status

Source syntax, cross-references, citations, and whole-note definition and citation coverage were checked on 2026-12-15.
Local PDF compilation was not requested in this round and has not been run yet.
