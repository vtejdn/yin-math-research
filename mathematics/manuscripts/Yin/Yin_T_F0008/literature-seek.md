---
author: Yin
---

# Contextual Literature for the Affine Semicircular Determinant Manuscript

These findings concern mathematical comparisons and useful uncited leads beyond the indispensable proof inputs.
The selective search examined an earlier revision with 29 numbered statements and substantial unnumbered arguments; it was not an exhaustive citation-chain search, a priority determination or an independent whole-manuscript proof review.
The locators below use the current TeX's semantic labels rather than that revision's numbering.
Actual external citation uses and their source-evidence links remain in the [citation map](citation.md).
The linked source records retain the inspected editions, passages and limits; bibliographic registration alone does not verify a theorem.

## The Affine Formula and Its Dyson Proof

Locators: [introduction](hexagon/sections/introduction.tex), `thm:main`; [Dyson preliminaries](hexagon/sections/dyson.tex), `eq:primitive` and `subsec:gap-tools`.

The HLN07 comparison concerns resolvent integration and finite logarithmic determinants with a covariance correction, not a minimum over arbitrary positive matrix trials.
The [HLN07 statement and hypothesis reading](../../../audits/literature/HLN07/Yin_U001.md#published-layout-statement-and-hypotheses) preserves the published information-plus-noise assumptions and the uninspected Appendix C proof separately from the earlier arXiv locator.
For the manuscript's regularized determinant, the normalization comparison is
\[
 \varphi_m\!\left(\log(1_m+\varepsilon^{-2}S^*S)\right)
 =2\log\Delta_\varepsilon(S)-2\log\varepsilon.
\]
This is an elementary local identity, not an assertion that the random-matrix theorem applies to every coefficient map here.
The bounded search did not identify a checked external theorem giving the full determinant minimum for arbitrary matrix \(D\); this is not a nonexistence or novelty conclusion.

HMS26, [Computing the Noncommutative Inner Rank by Means of Operator-Valued Free Probability Theory](https://doi.org/10.1007/s10208-024-09684-5), remains a lower-depth computational lead.
Only indexed publisher excerpts naming Section 4.4 and Lemma 4.6 were inspected for the mathematical comparison.
The publisher-deposited metadata identifies the article as *Foundations of Computational Mathematics* 26 (2026), 313–348, first published online on 11 November 2024; that identity check supplies no further theorem or proof inspection.
If this lead is promoted to a theorem-level comparison, first read the primary passage and match its selfadjoint and zero-kernel hypotheses.
A logarithmic small-spectral-mass estimate must not be presented as a spectral gap.

## Strict Hilbert–Schmidt Domains and Quadratic Comparisons

Locators: [introduction](hexagon/sections/introduction.tex), `prop:hs-formula`; [Hilbert–Schmidt section](hexagon/sections/imaginary-hs.tex), `lem:hs-coordinates`, `prop:hs-comparison`, `lem:hs-global` and `rem:hs-objectives`; [comparison appendix](hexagon/sections/comparison-appendix.tex), `app:comparison`.

Selected public searches on semicircular determinants, positive fixed-point equations, quadratic majorants and variational matrix inequalities did not yield verified external statements matching the full strict-domain formula, its special quadratic-energy order or the global logarithmic-determinant bound.
General positive-cone uniqueness, geometric convexity and block elimination are contextual mechanisms, not substitutes for the complete local arguments.
The search scope does not establish nonexistence or priority.

Gal19 is an optional explanatory reference for the block-elimination mechanisms, including the range condition in singular quadratic minimization.
The [selected Gallier passages](../../../audits/literature/Gal19/readme.md) retain the 24 August 2019 revision, exact locators and real-symmetric versus Hermitian distinction.
They do not identify the special inverse-order comparison or the global bound as an immediate standard Schur-complement theorem.
Add this uncited source to the manuscript only if the explanation is useful, not merely to attach a reference to an elementary step.

The covariance-zero commutator identity and its Wigner–Yanase normalization already have complete local evidence in [Yin_L_F0054](../../../ledger/Yin_L_F0054_v1.md#wigner-yanase-skew-information).
WY63 is the uncited historical source; the [Han08 inspection](../../../audits/literature/Han08/readme.md) retains the inaccessible-original limit and the directly inspected definition actually used.
No inspection of the WY63 original or nonzero-covariance extension follows from registering its bibliography entry.

## Ordered Minima and Maxima

Locators: [ordered min–max section](hexagon/sections/ordered-minmax.tex), `prop:minmax-scalar`, `prop:minmax-isotropic`, `rem:minmax-domains`, `thm:minmax-matrix` and `rem:minmax-square-completion`.

The source matches for Biane's scalar boundary coordinate, the branch-restricted BCG25 formula, Belinschi's inner subordination equation and the reduced-Hessian or quadratic-conjugacy mechanisms are recorded in the [citation map](citation.md).
None of the checked source statements was identified with the complete matrix ordered formula, including its strict Hilbert–Schmidt positivity hypothesis, boundary maximizers and attainment assertions.
That bounded finding does not rule out an exact precedent.

Sio58 is an optional contrast if the text explicitly discusses minimax duality.
The [selected publisher reading](../../../audits/literature/Sio58/readme.md) concerns hypotheses for interchanging extrema.
The manuscript instead proves convexity after maximizing and gives a scalar example whose optimizing pair is not a global saddle.
Its self-contained argument does not need this extra citation merely to explain the order of the extrema, and Sion's theorem supplies neither this ordered determinant formula nor its attainment proof.

## Brown Atoms and Regularized Density

Locators: [spectral section](hexagon/sections/spectral.tex), `prop:brown-atoms`, `eq:brown-kernel-limit` and `prop:brown-optimizer-density`.

The selected search did not identify an exact checked counterpart for the whole arbitrary-coefficient atom-location proposition or for the precise matrix-regularizer and inverse-Hessian density identity.
These are bounded search findings, not originality claims.
The regularized formulas do not by themselves identify kernel-projection weights with Brown atoms, give planar absolute continuity in the zero-regularizer limit or supply a uniform inverse-stability bound.
The current source comparisons in the [citation map](citation.md) retain the extra assumptions needed for stronger density conclusions.

SS15 remains a possible algebraicity and Atiyah-property comparison through its [existing source evidence](../../../audits/literature/SS15/readme.md), not a checked general theorem quantizing atoms of arbitrary nonnormal Brown measures.
A further citation would require matching the particular statement and operator class rather than transferring a selfadjoint spectral-distribution conclusion by analogy.

## Spectral Criteria and Random-Matrix Motivation

Locators: [spectral section](hexagon/sections/spectral.tex), `prop:brown-stable-resolvent`, `rem:brown-variance-profile` and `cor:brown-contour-mass`.

AK24 is an uncited random-matrix motivation for comparing a spectral criterion with limiting Brown support and pseudospectra.
Its [selected statement reading](../../../audits/literature/AK24/readme.md) retains the independent-entry and diagonal-deformation setting, profile assumptions and consecutive-limit scope.
It is not a proof dependency for the arbitrary-coefficient operator-spectrum criterion and contributes no finite-size rate or local law to that statement.

AEKN19 is a separate broader-model lead with an existing [Kronecker model and pseudospectrum inspection](../../../audits/literature/AEKN19/Yin_U001.md#kronecker-pseudospectrum).
Its explicit moment and structure-matrix hypotheses must be matched before using its random-matrix conclusions; a shared Dyson equation is not such a match.
Neither optional lead turns operator-spectrum information into Brown-support equality for arbitrary covariance maps.
