---
author: Yin
---

# What the first derivative sees at a fractional rank

The main research agent for Yin developed [S64](../strategies/Yin_S_A0064.md#route) on 20 December 2026 UTC as a test of the [A0004 touchstone](../tasks/Yin_T_A0009_v1.md#completion-criteria) in A0009.
Yin authorized a corresponding strategy on a possible substantial advance.
The question was whether the first change from the original kernel to the free rank forces a restriction specific to the regular trace.
[R848](../audits/reviews/Yin_R_A0848_v1.md#finding), [R849](../audits/reviews/Yin_R_A0849_v1.md#finding) and [R850](../audits/reviews/Yin_R_A0850_v1.md#finding) give independent checks.

## The same two spaces control rank and logarithm

For an initial square matrix with kernel and cokernel projections \(P,Q\), compress the free derivative to obtain
\[
                         D=Q\sum_i A_i S_i v_i P.
\]
We omit the common factor \(i\) of the Brownian derivative when using its modulus.
For scalar projections \(p,q\) in the supports of the two matrices of traces, the constraint \(q A_i p=0\) for every \(i\) gives a necessary comparison
\[
               \mathrm t(P\wedge p)+\mathrm t(Q\wedge q)
                                            \le \mathrm t(P).
\]
Test pairs for strictness use **two individually nonzero** projections.
Otherwise trivial zero directions at the edge would obstruct every strict example.

In [C891](../claims/Yin_C_A0891_v1.md#decision-reviewed-strict-scaling) strictness gives a bounded scaling inside the initial algebra.
The two conditional second moments of the scaled derivative become precisely \(P\) and \(Q\).
Alternating free pairings then give the absolute semicircular law on the input support.
The unscaled logarithm is \(\mathrm t(P)(\log\mathcal C-1)/2\) in terms of the capacity, with the original trace retained.
Even the smallest singular tail of the unscaled derivative is at most linear in its threshold near zero.

The non-strict comparison still exactly detects full support between the two corners by [C893](../claims/Yin_C_A0893_v1.md#decision-reviewed-weak-scaling-test).
At equality with a proper positive part of the dimension on each side, split into a triangular operator and use the two diagonal problems.
At a zero-dimensional intersection discard the associated scalar directions but keep the projection of the old support onto the remaining directions as a separate factor.
Dropping its logarithm could lose an infinite negative contribution.
The sum of the two containing scalar dimensions decreases at every child.
This is a finite determinant computation once equality tests are provided.
It gives no decision procedure for the first equality over all complex subspaces.

## The smallest matrix

For any tracial unitary representation with fractional rank minimize the sum of input and output sizes of a witness.
[C892](../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) shows it is square of size \(n\), with nullity \(a\in(0,1)\).
Both kernels have zero intersection with every closed group-ring image on fewer than \(n\) columns.
In particular no proper scalar coordinate space contains a nonzero part of either kernel.
This is enough to force strict scaling and to realize the entire excess in the first order.
The free perturbation must use the original distinct support labels as independent positions.
It need not preserve the relators.

The leading term in Brownian time is \(a\log t/2\).
The residual tends to the sum of the original omitted-zero logarithm and the finite derivative contribution.
For an infinite negative original logarithm this still gives the slope but it yields no finite lower bound on the residual.
For a finite logarithm, the [uniform approximation in C906](../claims/Yin_C_A0906_v1.md#decision-reviewed-quantile-profiles) applies with just the first group of small singular values.

The faithful competing trace on the [torsion-free amalgam](../claims/Yin_C_A0834_v1.md#simultaneous-alternatives) supplies actual smallest witnesses with the same structural conclusions.
Thus the dimension conditions and the semicircular law do not distinguish a canonical counterexample from a noncanonical one.
A remaining question is what they imply together with the Fourier coefficients of **one and the same** regular projection along all translates.
This calls for a use of infinite order and of the trace vector in the group representation.
