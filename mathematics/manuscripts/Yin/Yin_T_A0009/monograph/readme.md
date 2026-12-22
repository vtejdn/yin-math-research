# Monograph Source: Noncommutative Spaces

Author: Yin (`Sheng Yin`).

## Purpose and Inputs

This directory holds the monograph draft **Noncommutative Spaces** inside the [Yin_T_A0009 manuscript project](../readme.md).
The entry file is [main.tex](main.tex), which inputs [chapters/chapter-00.tex](chapters/chapter-00.tex) (Chapter 0: foundational definitions organized into six sections: Section 0.1 Order and Topology, Section 0.2 Rings, Matrices, and Algebras, Section 0.3 Normed, Banach, and Hilbert Spaces, Section 0.4 Matrix-Normed Spaces, Section 0.5 $C^*$-Algebras, States, and Completely Positive Maps, and Section 0.6 Convexity and Spaces of Continuous Functions), [chapters/chapter-01.tex](chapters/chapter-01.tex) (Chapter 1: Section 1.1 on noncommutative spaces with scale $s\in\{0,1\}$ and the three basic examples, Section 1.2 on valuations and the spectrum, and Section 1.3 on tracial valuations and the tracial spectrum), [chapters/chapter-02.tex](chapters/chapter-02.tex) (Chapter 2: Noncommutative Algebraic Spaces), [chapters/chapter-03.tex](chapters/chapter-03.tex) (Chapter 3: Noncommutative Analytic Spaces, with Section 3.1 on matrix-normed algebras and Section 3.2 on $C^*$-algebras and the noncommutative Gelfand theorem together with its modular state-space, matrix-state-space, matrix-affine $\operatorname{Aff}_{\mathrm{mat}}(\mathbf{S}(\mathcal{A}))$, operator-field $\mathcal{F}(\operatorname{Spec}(\mathcal{A}))$, and Hilbert-space representations), [chapters/chapter-04.tex](chapters/chapter-04.tex) (Chapter 4: Noncommutative Probability Spaces), and [chapters/chapter-05.tex](chapters/chapter-05.tex) (Chapter 5: Noncommutative Geometric Spaces).
By explicit manuscript convention set by Yin, no proofs are to be written anywhere in the monograph TeX sources; Chapters 0--5 contain exclusively definitions, examples, chapter and section headings, lemmas, propositions, theorem statements, and brief connecting prose (with mathematical proofs retained in the backing repository claims and ledger).
By explicit manuscript positioning set by Yin, this monograph uses the theory of noncommutative spaces to recognize known mathematical structures or to identify structures not yet captured by existing theories; tautological restatements or notation-transported repackagings of known results are strictly excluded.
Calligraphic letters denote ambient rings and algebras ($\mathcal{R},\mathcal{S}$ for general unital associative rings, $\mathcal{A},\mathcal{B}$ for unital complex algebras, $*$-algebras, matrix-normed algebras, and $C^*$-algebras, and $\mathcal{M},\mathcal{N}$ for von Neumann algebras), $\mathcal{H}$ denotes a complex Hilbert space, uppercase Roman letters $A,B,C,D$ are reserved for matrices, $s\in\{0,1\}$ denotes the scale (`zero scale` at $s=0$ and `unit scale` at $s=1$), $\preceq_{\mathrm{r}}$ and $\preceq_{\mathrm{c}}$ denote row domination and column domination (`x\preceq y` read `$x$ precedes $y$` and `$y$ dominates $x$`), valuations are denoted $V=(V_{\mathrm{r}},V_{\mathrm{c}})$ on $\mathcal{D}_{\mathrm{r}}(\mathcal{R})\sqcup\mathcal{D}_{\mathrm{c}}(\mathcal{R})$, and matrix dimensions use $p,q$ (and $p_i,q_i$, or $r$ for an auxiliary row count) for row counts and $n,m$ (and $n_i,m_i$, or $k$ for an auxiliary column count) for column counts by default.
The bibliography uses `yin-amsalpha.bst` with the cited-items-only subset [references.bib](references.bib).
No figures or other external inputs are required yet.

## Build

When compilation is requested, compile from this directory with pdfLaTeX and BibTeX:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The document uses `amsbook` (`11pt,reqno`), `fontenc`, `lmodern`, `amsmath`, `amssymb`, `mathtools`, `geometry`, `microtype`, `enumitem`, and `hyperref`.

## Verification Status

TeX source syntax, macro definitions, labels, citations (`Alf71`, `AS01`, `Bic69`, `Bla06`, `BLM04`, `Con90`, `ER00`, `EW97`, `GN43`, `Hun74`, `Mun00`, `Pau02`, `Seg47`, `Sti55`, `Tak67`, `Wit84`, `WW99` in [references.bib](references.bib)), sentence-oriented layout, structured `(r,c)` itemization, row/column dimension index compliance, and terminology consistency (`precedes`, `dominates`, `row domination`, `column domination`, `V=(V_{\mathrm{r}},V_{\mathrm{c}})`, `\Aff_{\mathrm{mat}}(\mathbf{S}(\cA))`) of Chapter 0 (Sections 0.1--0.6, Definitions 0.1--0.19), Chapter 1 (Definitions 1.1--1.5, Examples 1.1--1.3), and Chapter 3 (Definitions 3.1--3.4, Lemma 3.1, Propositions 3.1--3.2, Theorem 3.1) with [Yin_C_A1258_v2](../../../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations), [Yin_L_A0164_v2](../../../../ledger/Yin_L_A0164_v2.md), [Yin_L_A0165_v1](../../../../ledger/Yin_L_A0165_v1.md), and [Yin_L_A0165_v2](../../../../ledger/Yin_L_A0165_v2.md), and writing-rule compliance for [main.tex](main.tex) and [chapters/chapter-00.tex](chapters/chapter-00.tex)--[chapters/chapter-05.tex](chapters/chapter-05.tex) were re-checked on 2026-12-22 UTC.
Local PDF compilation was not requested in this round and has not been run.
