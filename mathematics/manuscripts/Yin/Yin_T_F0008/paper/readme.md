---
author: Yin
---

# A Variational Formula for Determinants of Affine Semicircular Pencils and the Attainment of Its Infimum

Responsible manuscript author: Yin.
The manuscript byline (`\author`) is currently omitted by user choice, to be filled in later.
Primary goal: [Yin_T_F0008](../../../tasks/Yin_T_F0008_v1.md#yin_t_f0008).

## Scope and organization

On 2026-12-19 Yin authorized replacing the main theorems of this paper by the symmetric formulation used in `hexagon/` (Theorem `thm:main`, Proposition `prop:symmetries` and Theorem `thm:minimizers`, from [Yin_C_F0531_v5](../../../claims/Yin_C_F0531_v5.md), independently reviewed in [Yin_R_F0535_v5](../../../audits/reviews/Yin_R_F0535_v5.md#finding)) and keeping the formula over one positive definite matrix as Theorem `thm:single-matrix`, now deduced from Theorem `thm:main` instead of the earlier self-contained proofs.
The earlier self-contained proofs of [Yin_C_F0126_v2](../../../claims/Yin_C_F0126_v2.md) and [Yin_C_F0127_v4](../../../claims/Yin_C_F0127_v4.md) remain fixed in those Claims and in Git history.
The paper keeps its spectral corollary (Corollary `cor:spectrum`) and the concise contextual comparisons with `MS24`, `Spe26`, `Kar26`, `CKMYZ26` and `Miy26`.
The broader seven-section Hexagon manuscript (including the formula over $\mathcal B_\eta$, strictly positive pencils, min--max formulas and extended Brown-measure applications) remains separately in [hexagon/](../hexagon/readme.md).

The source files are [main.tex](main.tex), [references.bib](references.bib), [yin-amsalpha.bst](yin-amsalpha.bst), `.gitignore`, and five section files under `sections/`:

| Section | File | Function and provenance |
| --- | --- | --- |
| 1. Introduction | [introduction.tex](sections/introduction.tex) | Setting, determinant and capacity definitions (`MS24`, `FK52`, `Gur04`, `GGOW20`, `AZGL+18`), phase obstruction (`Yin_C_F0119`), statements of Theorem `thm:main`, Proposition `prop:symmetries`, Theorem `thm:minimizers` (`Yin_C_F0531_v5` Parts 1--3) and Theorem `thm:single-matrix` (`Yin_C_F0531_v5` Part 4.2), recovery of the centered formula, Corollary `cor:spectrum`, literature comparisons and proof overview. |
| 2. Preliminaries | [dyson.tex](sections/dyson.tex) | Matrix Cauchy transform, Dyson equation and uniqueness (`MS17`, `HRFS07`), logarithmic primitive (`HLN07`), hermitization and regularized primitive (`Yin_C_F0119`, `MS24`), spectral-radius criterion for positive maps, Fock-space realization (`Miy22`) and `lem:fock-invertibility` (`Yin_C_F0531_v5` Part 3.0). |
| 3. Proof of the main theorems | [main-proof.tex](sections/main-proof.tex) | The direct geodesic-convexity proof of `Yin_C_F0531_v5` Parts 1--3, shared verbatim with `hexagon/` Section 3 apart from the omitted closed-form reductions remark. |
| 4. The formula over one positive definite matrix | [single-matrix.tex](sections/single-matrix.tex) | Real-linear invertibility of $\mathcal T_b$, the pointwise comparison `lem:pointwise-comparison` for selfadjoint coefficients (`Yin_C_F0182_v2`, stated through the diagonal of $\Phi$), and the deduction of `thm:single-matrix` with the asymmetry remark (`Yin_C_F0531_v5` Part 4.2, `Yin_C_F0127_v4`). |
| 5. Spectral consequences and remarks | [spectral.tex](sections/spectral.tex) | Proof of Corollary `cor:spectrum` (including the capacity lower bound and atomlessness from [Yin_C_F0172](../../../claims/Yin_C_F0172_v1.md)); remarks on affiliated $L^2$-inverses (`Miy26`), Brown-measure support (`CKMYZ26`) and the variational formulas of Speicher and Kargin (`Spe26`, `Kar26`). |

All main proofs use only standard operator-algebraic and free-probability inputs (`MS17`, `MS24`, `Miy22`); `Miy26`, `CKMYZ26`, `Kar26` and `Spe26` appear only in contextual comparisons and remarks.

## Writing choices and conventions

This manuscript follows the four-layer writing hierarchy: general mathematical exposition rules, Yin's author-wide policy (`reqno`, `\date{\today}`, untitled definition environments, `:=` for defining equalities, no boxed formulas, cited-items-only bibliography with Mathematical Reviews journal abbreviations via `yin-amsalpha.bst`), Yin's free-probability subfield policy (researcher audience in free probability and operator algebras; `MSY23` primary style model and `Yin_T_F0001/paper/main.tex` additional model), and the F0008 notation conventions in [conventions.md](../conventions.md) (lowercase `b` for covariance arguments and positive trials, `c=\varepsilon^2b` for regularized trials, size-explicit identities `1_m, 1_{2m}`, normalized trace `\tr_m`, and explicit real-linear invertibility wording).
No substantial third-party prose was copied; structural notation and established Dyson/hermitization conventions align with `MS24` and `MS17` as cited in context.

## Build convention and status

Run the following command from `paper/`:

```powershell
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The document-local `.gitignore` keeps `main.pdf` eligible for Git tracking while ignoring auxiliary build files.
Per Yin's compilation policy, `main.pdf` has not been compiled automatically; after the 2026-12-19 replacement of the main theorems, static verification confirmed balanced environments, 84 labels with 164 resolved cross-references (0 missing), and 13 cited keys matching all 13 entries in `references.bib`.
