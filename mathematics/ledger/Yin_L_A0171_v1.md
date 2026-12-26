---
author: Yin
---

# Testing a tensor intersection through an independent third factor

On 26 December 2026 UTC I investigated the [ordinary comparison in C541](../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) for Yin's [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
This is my exploratory check of a failed strengthening of the scalar lower bound, without a separate independent review.

## The attempted strengthening

Let \(P\in M_k(M)\) and \(Q\in M_k(N)\) be projections, where the factors in the tensor product carry faithful normal tracial states.
Use the spatial tensor product with product state and trace \(\mathrm t\) summed over the common matrix coordinate.
Adjoin a third tracial von Neumann algebra \(R\) with the same trace assumptions, independent of \(M,N\) in this product.
Test all projections \(L\in M_k(R)\) by the dimension bound
\[
  \mathrm t(P\wedge Q)\ \ge\
  F(L)=\mathrm t(P\wedge L)+\mathrm t(Q\wedge L)-\mathrm t(L),
\]
putting each projection in the indicated tensor position.
Indeed the two subprojections of \(L\) have join below \(L\) and meet below \(P\wedge Q\).
I asked whether the third factor could increase the best lower bound obtained with scalar subspaces.

## Why this test stops at scalar subspaces

The [complete lattice argument in C417](../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) works for the sum of these two intersection terms.
Each term is supermodular by the dimension formula, since the join of the two intersections lies below the intersection with the join and the meets agree.
The trace is modular.
Along nested projections the change in each intersection trace is bounded by the trace increment, so monotone limits preserve the values.
The entire projection lattice of \(M_k(R)\) is complete and its normal inclusion preserves joins and meets.
Thus the loss from the supremum is subadditive under joins.
For trials of loss at most \(2^{-j}\) the join from \(j\) onwards has loss at most \(2^{1-j}\).
Taking the decreasing limit gives a maximizer, and the join of all maximizers is the largest one.

Conjugation by each unitary in \(R\) fixes \(P,Q\) and preserves the objective.
It must fix this largest maximizer, whose entries therefore belong to the center of \(R\).
The entries are now commuting normal variables and the value is an average of scalar trial values under their joint law.
In detail the scalar matrices \(l\) are projections almost surely by the matrix relations.
For \(P\wedge L\) take the limit of powers of \((P+L)/2\), which decrease to the projection on the common fixed space.
For each power the averaged trace identity follows by polynomial expansion and the product trace.
The traces are bounded by \(k\), so the identity passes to the limit, and the same holds for \(Q\).
No average exceeds the supremum for scalar trials, and scalar trials are already available.
Hence the proposed independent factor adds nothing, even with no matrix size bound on it.

This observation also applies to the single term \(\mathrm t(P\wedge L)-\mathrm t(L)/4\).
Thus the separate scalar bounds tested in [C1919 (1)](../claims/Yin_C_A1919_v1.md#statement) have exactly the same force for independent third factors.
A different trial could use a subspace coupled to the first factor, as happens in the [bounded size argument of C1918](../claims/Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections).
The conjugation argument would then require invariance under those changes of the trial with the first projection held fixed.
I have no such invariance or general bound for that case.
