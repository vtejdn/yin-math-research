---
author: Yin
---

# Independent review of rank transfer for sums of subgroup fractions

## Finding

At 2026-12-31T13:39 UTC I found the full [statement](../../claims/Yin_C_A2749_v1.md#statement) supported by the [argument](../../claims/Yin_C_A2749_v1.md#argument) under its stated hypotheses.
I reviewed this version in an isolated agent context without participating in proof development.
I received the fixed mathematical text, the indicated dependency passages and the [contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope, without prior assessments, reviews or development discussions.
I checked the cited results at their uses and the adaptation of C2748 below.
I found no missing direct source for these steps.
The [bounded inverse comparison](../../claims/Yin_C_A2732_v1.md#conditional-consequences-for-the-positive-matrix) supplies context only.
This finding covers C2749, with no separate audit of the full proofs or external sources behind its inputs.

### Single subgroups

Integer ranks over the complex group rings give actual division rings with elimination ranks by [C2738](../../claims/Yin_C_A2738_v1.md#factorization-at-the-limiting-marking).
For [C2497 (2)](../../claims/Yin_C_A2497_v1.md#consequence-for-approximations), the normal subgroup in the locally indicable target is trivial, whereas the free presentation may have many relators.
Each fixed relator acts eventually as the identity, the other words have eventually zero trace, and scalar matrices lift unchanged.
This includes locally free targets.
For an amenable subgroup the finitely generated support subgroup suffices by right coset decomposition.
By [C1 v2 (3)](../../claims/Yin_C_A0001_v2.md#rational-kernel-localization), the join of the range projections of finite families of polynomial kernel columns equals the kernel projection.
Normality and integer traces give attainment by a finite family.
Its equations persist, and its joint rank cannot decrease eventually by weak convergence of the Gram laws, upper semicontinuity of the mass at zero and integrality.
This supplies the upper rank bound for the original matrix, whose lower bound follows from the same Gram argument.

Thus on each allowed subgroup the polynomial ranks stabilize, including those for every intermediate inverse and difference in the [block construction of C2740](../../claims/Yin_C_A2740_v1.md#one-inverse-comparison-on-the-double).
The scalar Schur complement is \(-wB^{-1}v\).
Induction gives eventual definition and equality for each fixed expression, since a finite choice of alternative word lifts agrees eventually.
The two evaluations on an intersection use the same finite expression there.

### Separating one translate

After moving the chosen coset to \(J\), the map \(T(X)=\sum_l p_lXt^l\) of [C2748 (3)](../../claims/Yin_C_A2748_v1.md#removing-a-whole-list-at-once) kills \(a_i d\) for \(d\in U_H\) because \(a_i d t^l=u_i^l a_i d\).
For \(f\notin J\) and \(z\in U_J\), each term is \(f(f^{-1}p_l f)zt^l\in fU_W\), and the same computation puts the \(K\)-terms on cosets of \(M\rtimes K\).
Projection to \(G\) separates \(W\) from all \(fW\).
All nonempty intersections between these two lists have direction \(B=M\rtimes(J\cap K)\), so [C1931 (2)](../../claims/Yin_C_A1931_v1.md#commensurate-directions) applies with index one.
If the two nonempty lists have no intersection across them, [C1928 (2)](../../claims/Yin_C_A1928_v1.md#statement) gives zero, and for an empty opposing list the common value is zero directly.

Group the intersection expansion by its \(W\)-cosets and subtract the original expansion on that side.
For the resulting coefficient column \(z\) in \(U_W\), right multiplication by \((I+z^*z)^{-1/2}\) makes every coefficient bounded and preserves its coset.
Disjoint Fourier supports force every such product to vanish, and the multiplier is invertible in \(U_W\).
Thus \(T(x)\) alone lies in the sum of \(c_jU_B\) for exactly the nonempty \(J\cap b_jK\).
Since \(W\) is locally indicable, the [one-list refinement](../../claims/Yin_C_A2748_v1.md#one-list-and-its-rational-coefficients) gives C2748 (4).
The [contraction](../../claims/Yin_C_A2748_v1.md#contracting-the-derivative) and [removal of free coefficients](../../claims/Yin_C_A2748_v1.md#removing-the-free-coefficients) use only this inclusion and the original polynomial data for \(x\).
No \(fW\)-term enters the derivative.
With no \(H\)-terms the same separation works directly in \(J\) with direction \(J\cap K\).

### Elimination and rank

For \(g=a_i^{-1}a_j\), [C2746 (1)](../../claims/Yin_C_A2746_v1.md#intersection-with-a-sum) uses \(gH_j\) directly.
For amenable \(H_i\), taking adjoints gives \(H_jg^{-1}\) in [C2747 (3)](../../claims/Yin_C_A2747_v1.md#intersection-with-one-subgroup) with rank denominator one.
Inverting that intersection and translating back gives \(a_iH_i\cap a_jH_j\).
In either case \(cz\) on this intersection lifts identically from both positions because \(a_i(a_i^{-1}c)=a_j(a_j^{-1}c)\) and the common fraction stays on the right.
Each elimination removes one position.
Once only the two locally indicable lists and the possible extra list remain, separation adds pieces only to the other lists.
This terminates even with repetitions, leaving at most one list where coset independence suffices.
Left group-ring multiplication preserves the list, and adjoints give right translates for rows.

For \(X=WD^{-1}B\) the bordered polynomial rank at each sufficiently late index equals the size of \(D\) plus \(\operatorname{rk}X_l\), with the corresponding identity at the limit.
Thus lower semicontinuity gives eventual nonvanishing for a nonzero scalar and, with \(A_lX_l=0\) eventually, gives \(\limsup_l\operatorname{rk} A_l\le n-\operatorname{rk}X\).
Taking the supremum in (2) requires no common tail for different witnesses.
Integrality gives stabilization at full witnessed nullity.

Under [C2733, assertion 1](../../claims/Yin_C_A2733_v1.md#marked-groups-and-low-mass), stabilization bounds the omitted-zero negative part, including finite exceptions and the limit by individual finiteness.
Failure of uniformity then gives a rank discontinuity and a subsequence of constant larger rank \(r>0\).
Pivot elimination and finite selection give one fixed invertible \(r\)-square submatrix along a further subsequence, necessarily singular at the limit.
On every subsequence with a convergent finite enlargement of the torsion-free markings the old word tests preserve the old groups as subgroups.
Right cosets preserve both ranks.
Applying (3) separately to each allowed list in that enlarged limit gives \(h=0\), even when the list depends on the enlargement.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2749_v1.md#statement) | All subgroup choices, eventual evaluation, rank and kernel bounds, conditional logarithmic bound and enlarged markings. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2749_v1.md#argument) | Whole argument including single-subgroup ranks, the three lists, elimination, rank transfer and all direct uses identified above. |
