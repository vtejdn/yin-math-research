---
author: Yin
---

# Separating large terms in overlapping translates of double cosets

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), I am testing whether the error allowed in [C2164](../claims/Yin_C_A2164_v1.md#statement) can have merely an integrable positive logarithm.
Use the summed trace and retain the three graph hypotheses of [C2161](../claims/Yin_C_A2161_v1.md#statement).
[C2516](../claims/Yin_C_A2516_v1.md#decision-reviewed-threshold-splitting) now gives uniform control of the strict counts after redistributing shared coefficients at each threshold.
Apply it to \(A Z\) with \(Z\) in the supported measure closure and \(A^\dagger-Z\) small only at the given level.
Its changes sum to zero.
In the notation of C2164 this leaves \(LJY=0\) exactly and \(PJY\) with a controlled upper count.

A coefficient loss polynomial in \(2+|A|_1\) on the threshold is acceptable, but multiplying all counts by this factor would spoil logarithmic growth.
Test the Gram lower bound in C2164 after removing any small left projection \(p\) over \(H\).
In its alternating tensor proof the discarded range in the tensor power has rank at most a fixed multiple of \(\mathrm t p\).
Keep this smaller than half the positive rank increment, then use the same height bound for the remaining part.
A two-sided cut of \(PJY\) should then bound the norm of the coefficient equations off a small projection over \(K\).
The resulting estimate should allow a different supported approximant at every level, with the subgroup tests fixed.

For arbitrary inputs the first unresolved issue is the existence of useful approximants.
The same upper count on each subgroup may also be insufficient if the subgroups vary with the level and only pointwise logarithmic integral bounds are available.

Use the following more flexible test.
Take finitely many integral column maps \(M_v\) with bounded coefficient complexity and use
\(X=\sum M_v Z_v\) with rows of \(Z_v\) in the closure on \(H_v g K\) unions.
Split \(A M_v\) by translates of \(H_v\).
Assume the colored support and overlap conditions of C2516 on the translated output blocks.
Allow any number of columns.
The proof of C2516 can use the number of rows for the total low part and the trivial large count bound.
The Gram test above is independent of the number of columns as well.
Hence \(\mathrm t1_{(1,u]}(|A(X+E)|)\), with \(\|E\|\le u\), should recover all but a controlled part of the rank of \(A\) only when \(A\) has at most that much mass below a slightly smaller reciprocal scale, up to the two subgroup errors.
The deficit is itself at most \(b_A(2/u)\) on taking twice the cut inverse.
Choosing new abelian subgroup inputs at each level should preserve the bound by the uniform polynomial sublevel estimate of C1790.

With [C2516 v2](../claims/Yin_C_A2516_v2.md#statement) the remaining question for infinite intersections is how to test the projected column relation.
In the notation of [C2517](../claims/Yin_C_A2517_v1.md#statement) fix one double coset in \(J_v\).
Pick a subgroup \(L\le H_v\) and a finite nonempty set \(F\) of left \(L\)-cosets in \(H_v\).
Require small expansion for the support of \(D_v^*\), and boundedly many left \(K\)-cosets in each \(L f^{-1}x K\) for the representatives and the labels \(x\) of this double coset.
Compress \(D_v^*\) to the inputs in \(F\) and all their outputs, giving an integral matrix \(U\) over \(L\).
Let \(N\) insert the representatives.
The range of \(N\pi_{\ker U}\) is all of the range of \(P_v\) by [C1092 (6)](../claims/Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) applied to the two compressions and the finite denominator rank gap on \(H_v\).
The gap applies to the projected system by [C837](../claims/Yin_C_A0837_v1.md#projecting-a-solution-space).

The condition on the translated cosets lets one impose \(N^* J_{vg}Y\in\operatorname{im}U^*\) on just a finite collection of \(K\)-cosets invariant under \(L\).
The additional unknowns give integral equations whose errors are bounded by the projected residual via C2159.
This would include arbitrary intersections for amenable left groups and for a normal subgroup in the intersection with amenable quotient.
A different system may be used for each double coset.
Check the rank gaps and the width of the output after adjoining these unknowns before using the criterion.
