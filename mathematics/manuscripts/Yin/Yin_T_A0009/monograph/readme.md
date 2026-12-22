# Monograph Source: Noncommutative Spaces

Author: Yin (`Sheng Yin`).

## Purpose and Inputs

This directory holds the monograph draft **Noncommutative Spaces** inside the [Yin_T_A0009 manuscript project](../readme.md).
The entry file is [main.tex](main.tex), which inputs [chapters/chapter-00.tex](chapters/chapter-00.tex) (Chapter 0: foundational definitions), [chapters/chapter-01.tex](chapters/chapter-01.tex) (Chapter 1: Section 1.1 on noncommutative spaces with scale $s\in\{0,1\}$ and the three basic examples, Section 1.2 on valuations and the spectrum, and Section 1.3 on tracial valuations and the tracial spectrum), [chapters/chapter-02.tex](chapters/chapter-02.tex) (Chapter 2: Noncommutative Algebraic Spaces), [chapters/chapter-03.tex](chapters/chapter-03.tex) (Chapter 3: Noncommutative Analytic Spaces, with Section 3.1 on matrix-normed algebras and their multiplier-norm noncommutative space example and Section 3.2 on unital $C^*$-algebras and the noncommutative Gelfand theorem together with its matrix-affine, operator-field, and Hilbert-space companion representations), [chapters/chapter-04.tex](chapters/chapter-04.tex) (Chapter 4: Noncommutative Probability Spaces), and [chapters/chapter-05.tex](chapters/chapter-05.tex) (Chapter 5: Noncommutative Geometric Spaces).
At the current stage Chapters 1--5 contain exclusively the authorized definitions, basic examples, chapter headings, Section 3.1's matrix-normed algebra definition and example, and Section 3.2's unital $C^*$-algebra definition and theorem statements (without proofs), following Yin's explicit instructions.
Calligraphic letters denote ambient rings and algebras ($\mathcal{R},\mathcal{S}$ for general unital associative rings, $\mathcal{A},\mathcal{B}$ for unital complex algebras, $*$-algebras, matrix-normed algebras, and $C^*$-algebras, and $\mathcal{M},\mathcal{N}$ for von Neumann algebras), $\mathcal{H}$ denotes a complex Hilbert space, uppercase Roman letters $A,B,C,D$ are reserved for matrices, $s\in\{0,1\}$ denotes the scale (`zero scale` at $s=0$ and `unit scale` at $s=1$), and matrix dimensions use $p,q$ for row counts and $n,m$ for column counts by default.
No bibliography file, figures, or external inputs are required yet.

## Build

When compilation is requested, compile from this directory with pdfLaTeX:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The document uses `amsbook` (`11pt,reqno`), `fontenc`, `lmodern`, `amsmath`, `amssymb`, `mathtools`, `geometry`, `microtype`, and `hyperref`.

## Verification Status

TeX source syntax, macro definitions, labels, sentence-oriented layout, structured itemization and tuple-order consistency of Definitions 0.3, 1.1--1.5, and 3.1, Examples 1.1--1.3 and 3.1, and Proposition 3.1 with [Yin_C_A1258_v2](../../../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) and [Yin_L_A0164_v2](../../../../ledger/Yin_L_A0164_v2.md), and writing-rule compliance for [main.tex](main.tex) and [chapters/chapter-00.tex](chapters/chapter-00.tex)--[chapters/chapter-05.tex](chapters/chapter-05.tex) were re-checked on 2026-12-22 UTC.
Local PDF compilation was not requested in this round and has not been run.
