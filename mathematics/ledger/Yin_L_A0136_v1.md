---
author: Yin
---

# Eigenvalue prescriptions from the given matrices and the logarithmic threshold

On 20 December 2026 UTC the main research agent for Yin followed [S74](../strategies/Yin_S_A0074.md#route) for the [additional spectral tests of A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
[L135](Yin_L_A0135_v1.md) left a small norm change of potentially full rank between the given matrices and the first eigenvalue list needed for the polygon construction.
Two questions remained.
Could this change preserve all the original ranks up to vanishing relative error, and how much integrability was essential?

## Two orders on the same Schur form

[C951](../claims/Yin_C_A0951_v1.md#decision-reviewed-original-rank-class) gives a positive answer to the first question.
The circular mean at a point shows that the lower potential must retain at least the mass of each atom of the upper law.
Cancel those atoms before grouping.
The remaining upper law is diffuse, so for each fixed group size the original eigenvalues can be grouped with a positive lower bound on pairwise distances except for a small proportion.
Small moves of these separated lists have a rank-one implementation on each triangular compression.
This uses a cyclic vector for the simple spectrum and a quantitative bound chosen before moving the list.
The separation is needed within the first groups and can deteriorate as their sizes increase.

A second Schur ordering then brings the siblings of the polygon trees together.
The orthogonal compressions of [C950](../claims/Yin_C_A0950_v1.md#performing-every-collapse-on-the-same-matrix) operate on this new order.
There is no requirement that proximity to the original eigenvalues and the geometric arrangement for a collapse be realized in the same partition.
[R909](../audits/reviews/Yin_R_A0909_v1.md#finding) checks the choices and the two errors relative to the original matrices.

## A single moment on the Brown side

[C952](../claims/Yin_C_A0952_v1.md#decision-reviewed-logarithmic-continuity) removes square integrability.
Assume weak convergence of the translated singular laws for area almost every translate and convergence of \(\ell(X)=\tau\log(I+|X|)\) to its finite value at the target.
For the Brown probabilities the single number
\[
                        J(\mu)=\int\log(1+|w|^2)\,d\mu(w)
\]
detects weak convergence to the correct law.
Along a subsequence with Brown limit \(\gamma\) the missing moment is the integral of
\(2(U_{\mu_T}-U_\gamma)/\pi\) against \((1+|z|^2)^{-2}dA(z)\).
The extra measure in the positive-scale comparison is concentrated at scale zero.
These assertions use a weighted area identity, which avoids subtracting two infinite second moments.
The [review](../audits/reviews/Yin_R_A0910_v1.md#finding) includes the perturbation that recovers the maximal law.

## What relative rank leaves open

For the given matrices with these logarithmic assumptions, [C953](../claims/Yin_C_A0953_v1.md#decision-reviewed-log-prescription) proves the exact criterion
\[
  U_\lambda\le U_{\mu_T}\quad\text{everywhere},\qquad
                   \int\log^+|w|\,d\lambda(w)<\infty .
\]
It is necessary and sufficient for attaining \(\lambda\) on the original sizes with \(\ell(B_j-A_j)\to0\), even if vanishing relative rank is imposed as well.
The rank estimates survive in the logarithmic class by controlling each restored scalar in the compressions and then the logarithmic cost on a small projection.
[R911](../audits/reviews/Yin_R_A0911_v1.md#finding) checks the adaptation of both groupings.

For cyclic unitaries changing one corner to a value of modulus \(b^n\) produces an eigenvalue circle of radius \(b>1\).
The relative rank cost is \(1/n\), while the logarithmic cost tends to \(\log b\).
In bounded models relative rank alone suffices under the common norm bound.
In several variables the constructions only address a single coordinate unless other relations are separately imposed.
The next test requires [exact commutation](Yin_L_A0137_v1.md).
