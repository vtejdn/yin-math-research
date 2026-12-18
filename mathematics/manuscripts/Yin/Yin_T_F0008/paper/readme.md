---
author: Yin
---

# A Variational Formula for Determinants of Affine Semicircular Pencils and the Attainment of Its Infimum

Responsible manuscript author: Yin.
The manuscript byline (`\author`) is currently omitted by user choice, to be filled in later.
Primary goal: [Yin_T_F0008](../../../tasks/Yin_T_F0008_v1.md#yin_t_f0008).

## Scope and organization

This focused four-section paper is centered on the two primary results of Yin_T_F0008---the unrestricted positive-matrix variational determinant formula with direct centered MS24 recovery ([Yin_C_F0126_v2](../../../claims/Yin_C_F0126_v2.md)) and the exact attainment, critical-point, and bounded-invertibility equivalence with unique minimizer ([Yin_C_F0127_v4](../../../claims/Yin_C_F0127_v4.md))---together with their direct spectral consequences (Corollary `cor:spectrum`) and concise contextual comparisons with `MS24`, `Spe26`, `Kar26`, `CKMYZ26`, and `Miy26`.
The broader seven-section Hexagon manuscript (including the comparison with the formula over $\mathcal B_\eta$, strictly positive pencils, min--max formulas, and extended Brown-measure applications) remains preserved separately in [hexagon/](../hexagon/readme.md).

The source files are [main.tex](main.tex), [references.bib](references.bib), [yin-amsalpha.bst](yin-amsalpha.bst), `.gitignore`, and four section files under `sections/`:

| Section | File | Function and provenance |
| --- | --- | --- |
| 1. Introduction | [introduction.tex](sections/introduction.tex) | Setting, determinant and capacity definitions (`MS24`, `FK52`, `Gur04`, `GGOW20`, `AZGL+18`), phase obstruction (`Yin_C_F0119`), statements of Theorems `thm:determinant` (`Yin_C_F0126_v2`) and `thm:attainment` (`Yin_C_F0127_v4`) and Corollary `cor:spectrum`, literature comparisons (`MS24`, `Spe26`, `Kar26`, `CKMYZ26`), and proof overview. |
| 2. Preliminaries: hermitization and the Dyson equation | [dyson.tex](sections/dyson.tex) | Matrix Cauchy transform, Dyson equation and self-contained uniqueness proof (`MS17`, `HRFS07`), exact logarithmic primitive (`HLN07`), hermitization, block covariance, and regularized determinant primitive (`Yin_C_F0119`, `MS24`). |
| 3. Proof of the variational determinant formula | [determinant-formula.tex](sections/determinant-formula.tex) | Complete self-contained proof of Theorem `thm:determinant` (`Yin_C_F0126_v2`, independently reviewed in [Yin_R_F0392_v1](../../../audits/reviews/Yin_R_F0392_v1.md#c-f0126-v2-finding)): coercive regularization, the real-valued function $\Psi_\varepsilon$ on the real subspace $\{J_{2m}\mathscr R^*J_{2m}=-\mathscr R\}$, the trace inequality against the spectral projection of $U^*U-1_m$ onto $[0,\infty)$, evaluation of the minimum, removal of regularization, attainment for boundedly invertible pencils, and recovery of the centered MS24 formula. |
| 4. Attainment, critical points, and spectral consequences | [attainment-and-spectrum.tex](sections/attainment-and-spectrum.tex) | Complete self-contained proof of Theorem `thm:attainment` (`Yin_C_F0127_v4`, independently reviewed in [Yin_R_F0392_v3](../../../audits/reviews/Yin_R_F0392_v3.md#c-f0127-v4-finding)) via a trace inequality against the difference of spectral projections onto $(0,\infty)$ and $(-\infty,0)$ and a factorization on the full Fock space (`Miy22`); proof of Corollary `cor:spectrum` (including the capacity lower bound and atomlessness from [Yin_C_F0172](../../../claims/Yin_C_F0172_v1.md)); brief remarks on affiliated $L^2$-inverses (`Miy26`), Brown-measure support (`CKMYZ26`), and the variational formulas of Speicher and Kargin (`Spe26`, `Kar26`). |

All main proofs are completely self-contained, using only standard operator-algebraic and free-probability inputs (`MS17`, `MS24`, `Miy22`); `Miy26`, `CKMYZ26`, `Kar26`, and `Spe26` appear only in contextual comparisons and remarks.

## Writing choices and conventions

This manuscript follows the four-layer writing hierarchy: general mathematical exposition rules, Yin's author-wide policy (`reqno`, `\date{\today}`, untitled definition environments, `:=` for defining equalities, no boxed formulas, cited-items-only bibliography with Mathematical Reviews journal abbreviations via `yin-amsalpha.bst`), Yin's free-probability subfield policy (researcher audience in free probability and operator algebras; `MSY23` primary style model and `Yin_T_F0001/paper/main.tex` additional model), and the F0008 notation conventions in [conventions.md](../conventions.md) (lowercase `b` for covariance arguments and positive trials, `c=\varepsilon^2b` for regularized trials, size-explicit identities `1_m, 1_{2m}`, normalized trace `\tr_m`, and explicit real-linear invertibility wording).
No substantial third-party prose was copied; structural notation and established Dyson/hermitization conventions align with `MS24` and `MS17` as cited in context.

## Build convention and status

Run the following command from `paper/`:

```powershell
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The document-local `.gitignore` keeps `main.pdf` eligible for Git tracking while ignoring auxiliary build files.
Per Yin's compilation policy, `main.pdf` has not been compiled automatically; static verification confirmed balanced environments, 61 labels with 120 resolved cross-references (0 missing), and 13 cited keys matching all 13 entries in `references.bib`.
