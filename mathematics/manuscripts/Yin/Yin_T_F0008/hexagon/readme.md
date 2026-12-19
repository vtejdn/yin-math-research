# A Variational Formula for Determinants of Affine Semicircular Pencils

Responsible manuscript author: Yin.
The manuscript lists Sheng Yin with his affiliation and email address from his [personal profile](../../../../profiles/Yin/readme.md#author-information).
The project [citation map](../citation.md) records current external citation uses and links to their source evidence.

## Current manuscript

The current manuscript is the seven-section expansion of the paper without appendices.
Its artifact is [main.tex](main.tex), with seven section files and [references.bib](references.bib).
Its generated PDF location is `main.pdf`, alongside the source; Git tracks this PDF, as permitted by the document `.gitignore`, while auxiliary products remain ignored.
The source inputs are `main.tex`, `references.bib`, [yin-amsalpha.bst](yin-amsalpha.bst) and the seven `sections/*.tex` files.
The source uses right-hand equation numbers (`reqno`), untitled definition environments and `:=` for defining equalities.
The [project record](../readme.md) owns selection and mathematical provenance, and the [conventions](../conventions.md#expanded-manuscript-selection) state the current writing choices.

| Section | Function and scope |
| --- | --- |
| 1. Introduction | Define the affine determinant problem and the maps $\eta,\eta^*,\rho$; state the main theorem over pairs of positive definite matrices (with geodesic convexity, the intrinsic minimizer set and the attainment criterion), the symmetry proposition and the theorem on the connected $m^2$-dimensional minimizer set and the formula over one positive definite matrix; recover ordinary capacity at zero mean; state the formula over $\mathcal B_\eta$ for selfadjoint coefficients, the positive-pencil theorem, the capacity corollary and the radial Brown proposition. |
| 2. Preliminaries and the Dyson equation | Establish the matrix Cauchy transform, uniqueness, logarithmic primitive, full block covariance, regularization, strict spectral-gap interface, Fock-space realization and the invertibility lemma `lem:fock-invertibility`. |
| 3. Direct proof of the symmetric main theorem | Prove the bipartite norm equality, real-analytic diffeomorphism $\Phi$ and $GL_m\times GL_m$ and $O(2)$ symmetries; establish algebraic midpoint log-convexity of $\mathcal D_\eta$ and geodesic convexity of $\mathcal W_S$ and $\operatorname{Tr}_m(b_1+b_2)$ via one Hilbert-space second-derivative identity; evaluate the unique regularized minimum via the Dyson equation; remove regularization; apply `lem:fock-invertibility` for attainment and prove connectedness of the $m^2$-dimensional submanifold of minimizers; record closed-form reductions for $\rho=0$ and $m=1$. |
| 4. Positive-cone minimums, the formula over $\mathcal B_\eta$ and the proof of Theorem `thm:single-matrix` | Derive the two-sided positive-cone minimum $\mathcal J_{D_1,D_2}$, the two-sided operator-scaling capacity identity and its selfadjoint specialization $T-iD$ directly from the regularized symmetric minimum; deduce Lemma `lem:hs-coordinates`, Proposition `prop:hs-formula` and the bound `eq:hs-global-comparison` by diagonal restriction; compare the quadratic terms; derive Theorem `thm:single-matrix`, the identity $\operatorname{cap}(\eta^*)=\operatorname{cap}(\eta)$ and the dependence on $S$ versus $S^*$ by fixing $b_1=b_{1,\varepsilon}$ and invoking `lem:fock-invertibility`, with the asymmetry recorded in `rem:single-matrix-asymmetry`. |
| 5. Strictly positive affine pencils | Prove the strict-feasibility equivalence, the minimum over matrices $b>0$ with $b^{-1}\le a_0-\eta(b)$ and its least minimizer, and relate it to Theorem `thm:single-matrix`. |
| 6. Min--max formulas | Treat scalar and commuting coefficients and the covariance $\sigma\operatorname{tr}_m(\cdot)1_m$, then covariance maps positive definite for the Hilbert--Schmidt inner product; prove the reduced Hessian and limiting argument; state the counterexample without that positivity; give the general complex inverse-free min--max form obtained from Theorem `thm:main` in its own subsection. |
| 7. Spectral applications | Derive the Brown-measure lower bounds, atom locations, centered $\rho=0$ radial distribution and regularized-minimizer identity, invertibility criterion with simultaneous two-sided minimizer series (via `lem:fock-invertibility`), $\rho=0$ exterior potential, symmetric regularized-Hessian density formula on $\mathcal D_\eta$, and normalization examples directly from Theorem `thm:main` without single-variable restatements. |

The main result is the theorem `C_F0531_v5` over pairs of positive definite matrices (`thm:main`, proved directly in Section 3 by geodesic convexity), its symmetric unifications across Sections 3, 4, 6 and 7 are fixed in `C_F0532_v3`, both `Proposition~\ref{prop:hs-formula}` and the formula over one positive definite matrix `thm:single-matrix` follow in Section 4 (with Appendix A removed and parallel single-variable restatements omitted from Sections 4.1, 6.4 and all of Section 7), and the secondary positive-pencil theorem remains `C_F0121_v2`.
Section 3 is logically independent of Section 4 and of the spectral applications.
The optional disk-mass/circle-mean remarks and the extra rational L2/divergence consequences remain outside this manuscript.
No Task is reopened and no Claim Role is changed; the manuscript adopts the independently reviewed proofs of `C_F0531_v5` (reviewed in `R_F0535_v5`), `C_F0532_v3` (reviewed in `R_F0536_v3`), `C_F0127_v4`, `C_F0121_v2`, `C_F0182_v2`, `C_F0125_v2`, `C_F0171_v2` and `C_F0170_v2`, while preserving all earlier versions untouched.

External attribution is recorded in the [citation map](../citation.md); the manuscript does not cite Kar26.
Source identity, source-statement inspection, local proof checking and literature priority remain separate.

## Build convention

The local bibliography style is a renamed derivative of the standard AMS `amsalpha` style, with its copyright and LPPL notice retained.
It generates alphabetic author–year labels, displays given-name initials and complete family names in every entry, sorts by author family-name list and then year, and supports article identifiers in the `eid` field.
The typesetting subset uses journal abbreviations verified against the [Mathematical Reviews serials list](https://mathscinet.ams.org/msnhtml/serials.pdf); the [canonical bibliography](../../../../literature/references.bib) retains full publication metadata.

Run the following command from `hexagon/`.

```powershell
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The build writes `main.pdf` alongside `main.tex` in `hexagon/`.
Use the document directory as the sole location for the current PDF.
Editor builds should use the same directory.
Page-inspection PNGs may use an ignored `build/` subdirectory.
Compilation uses only the local source inputs and standard packages and needs no external figures or network access.

## Latest build

The tracked `main.pdf` is a stale compile record.
Its Info metadata records producer pdfTeX-1.40.29, creation date 2026-11-10 and an empty author field; the PDF has 36 pages.
The source has no `\author` command.
The source revision it was compiled from is not recorded, and the PDF has not been rebuilt for the current source edits; compilation runs only on explicit request.
The compile logs are not in this checkout, so citation resolution and box diagnostics were not rechecked here.
This is a compilation record, not a mathematical review.

## Manuscript review

The [mathematical problem list](review.md) is for unresolved findings about the paper.
The [citation map](../citation.md) identifies the cited passages and their scope.
The [project record](../readme.md#result-and-proof-provenance) selects the fixed mathematical evidence and records its actual review relationships.
