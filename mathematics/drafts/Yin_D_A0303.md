---
author: Yin
---

# Which logarithms are already controlled by the bound on one coordinate?

On 31 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
[C2731](../claims/Yin_C_A2731_v1.md#three-consequences-which-also-suffice) gives integer ranks and a logarithmic bound for injective integral matrices on \(U\) with less than one unit of low mass at a fixed cutoff.
One should separate this from the bound for all two by two tests.

## All torsion-free markings

Approximate a fixed torsion-free group with integral input by markings on \(U\), as in [C1397](../claims/Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question).
A count strictly below one at one positive threshold for an injective input allows a common margin at half that threshold on all sufficiently near approximants.
The approximants have integral nullities so are injective.
Pass the bound by truncation, then use an injective submatrix of the same rank for a singular input.
For a family of fixed size this gives local boundedness wherever the rank stays the same as at the limiting marking.
An escaping logarithm under this hypothesis therefore means at least one full unit of positive mass going to zero.
Use the amalgam test [C2711](../claims/Yin_C_A2711_v1.md#a-finite-comparison) to follow such a loss for conditional expectations when the rank of the defining equations stays fixed.

## A scalar and its subgroup variance

For a fixed rational expression \(x\) on finitely presented torsion-free groups using only uniformly bounded inverses, put
\[
 V_H(x)=E_H(x^*x)-E_H(x)^*E_H(x).
\]
In a double over \(H\), \(E_H((x_1-x_2)^*(x_1-x_2))=2 V_H(x)\).
The gap in the inversions survives the embeddings, and if \(H\) is finitely generated the double embeds in \(U\).
[C1127](../claims/Yin_C_A1127_v1.md#a-criterion-for-continuity-of-ranks) uses a related comparison for the distance to the subgroup.
Use the scalar logarithm from C2731 and then a spectral count comparison for expectation.
For arbitrary \(H\) approximate it from within, preserving nonzero variance, and pass using weak convergence.
For the converse use a central height, \(0\le D\le1\) from a uniformly surjective integral system and the unitary
\[
                         f=(1+zD/2)(1+z^{-1} D/2)^{-1}.
\]
It has conditional variance \(D^2/2-D^4/16\) on the base, recovering the full scalar loss.
