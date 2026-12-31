---
author: Yin
---

# Does one height exposing one magnetic coefficient suffice?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I want to replace the independent closed walk test of C2634 by one height.
At a fixed real energy let \(B(x)\) be the magnetic matrix with one variable per edge.
Suppose \(\chi\) uniquely maximizes \(\chi\cdot\alpha\) on the support of the nonzero scalar determinant.
In a tracial unitary lift assume that the trace of a closed walk vanishes whenever its total \(\chi\)-weight is nonzero.
Does the lower bound by the vertex coefficient at \(\alpha\) still hold?

On 31 December 2026 UTC I checked the local magnetic proof, C512, C2447, C2465 and the source and computation indexes for weighted rank, tropical determinants and Newton polytopes.
The public topic check returned the framework only.
A search on voltage lift spectra, determinants and magnetic phases, and maximal degrees of noncommutative determinants led to work on degree calculation for symbolic linear matrices and on noncommutative torsion polytopes.
The present variables enter in reciprocal pairs, and agreement for independent rank-one variables would not itself cover that restriction.
I am testing the reciprocal case directly without relying on those general results.

## The first reduction

If the maximum permutation weight ignoring cancellation already equals the weight of the surviving exponent, try row and column scaling.
For a generic height all ties between permutations then use precisely the same exponents.
An alternating cycle between tight entries traverses each undirected edge equally often in both directions.
Such a simple cycle on the bipartite graph meets each original vertex at most twice, once in each copy.
Its word therefore cancels on lifting, since the used subgraph has degree at most two and the signed counts vanish on a cycle.
This suggests that the tight matrix is equivalent to a scalar one by gauges on each side.

If cancellation lowers the maximum, choose the actual maximizing exponent \(\alpha\).
Delete the corresponding oriented cycles.
By C2634 the complementary graph has constant nonzero determinant and its inverse is polynomial in words.
Eliminate it and split off the cycle permutation \(P\).
In the remaining matrix \(I+P^{-1}R\) on the cycle vertices every monomial of the residual part uses one inverse pivot variable and possibly one additional inverse pivot variable.
The forward pivot variables never occur, since the complement meets none of those edges.
This makes the valuation of residual terms strictly positive in the standard deformation of C2634.
To get the same conclusion for a general height in the normal cone of \(\alpha\), follow its segment from that standard deformation up to a first critical directed cycle of residual words.
The issue is whether an invisible cycle in the noncommutative words can escape the scalar determinant.
Cancellations of backtracks, including cancellations in the inverse of the complement, have to be accounted for.
