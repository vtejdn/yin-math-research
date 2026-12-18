# A Variational Formula for Affine Semicircular Determinants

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
| 1. Introduction | Define the affine determinant problem and coefficient maps $\eta,\eta^*,\rho$; state the symmetric two-positive-matrix main theorem (with geodesic convexity, connectedness and all three symmetric single-equation characterizations of $\mathcal M_{\min}(S)$ and $\mathcal N_{\min}(S)$) and its single-matrix chiral reduction; recover ordinary capacity at zero mean; state the strict Hilbert--Schmidt formula, positive-pencil theorem, capacity corollary and radial Brown proposition. |
| 2. Preliminaries and the Dyson equation | Establish the matrix Cauchy transform, uniqueness, logarithmic primitive, full block covariance, regularization and strict spectral-gap interface. |
| 3. Direct proof of the symmetric main theorem | Prove the bipartite norm equality, real-analytic diffeomorphism $\Phi$ and $GL_m\times GL_m$ and $O(2)$ symmetries; establish geodesic convexity of $\mathcal D_\eta$ and $\mathcal W_S$ and strict geodesic convexity of $\operatorname{Tr}_m(b_1+b_2)$; evaluate the unique regularized minimum via the Dyson equation; remove regularization; prove attainment and connectedness of the $m^2$-dimensional minimizer manifold via Fock-space power-decay factorization and zero-viscosity convergence. |
| 4. Imaginary constant terms, Hilbert--Schmidt comparison and the chiral reduction | Prove the formula for T-iD and the capacity limit; deduce Proposition~\ref{prop:hs-formula} and Lemma~\ref{lem:hs-global} directly from the diagonal specialization of Theorem~\ref{thm:main}; parameterize $\mathcal B_\eta$ and compare the quadratic corrections; derive Theorem~\ref{thm:single-matrix}, capacity duality and chiral symmetry properties by anchoring $b_1=b_{1,\varepsilon}$. |
| 5. Strictly positive affine pencils | Prove strict-feasibility equivalence, the minimum over matrix supersolutions and its unique least optimizer, and relate it to the single-matrix reduction. |
| 6. Ordered min--max principles | Treat scalar, commuting and isotropic coefficients, then separately strict HS-positive covariance; prove the reduced Hessian and limiting argument; state the negative-HS counterexample and inverse-free square completion. |
| 7. Spectral applications | Prove the Brown-measure statements of Section 1.4, locate possible atoms, and give the centered rho=0 radial distributions, an invertibility criterion and contour mass, optimizer-Hessian density, and normalization examples. |

The main result is the symmetric two-positive-matrix theorem `C_F0531_v4` (`thm:main`, proved directly in Section 3 by geodesic convexity), both `Proposition~\ref{prop:hs-formula}` and the single-matrix chiral reduction `thm:single-matrix` follow directly in Section 4 (with Appendix A removed), and the secondary positive-pencil theorem remains `C_F0121_v2`.
Section 3 is logically independent of Section 4 and of the spectral applications.
The optional disk-mass/circle-mean remarks and the extra rational L2/divergence consequences remain outside this manuscript.
No Task is reopened and no Claim Role is changed; the manuscript adopts the independently reviewed proofs of `C_F0531_v4` (reviewed in `R_F0535_v4`), `C_F0127_v4`, `C_F0121_v2`, `C_F0182_v2`, `C_F0125_v2`, `C_F0171_v2` and `C_F0170_v2`, while preserving all earlier versions untouched.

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
