---
author: Yin
---

# Stable integral reduction of a pencil to order logarithmic in its capacity

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) I asked a strategy agent to test what can be compressed after [C2541](Yin_C_A2541_v1.md#statement).
That investigation produced the argument by grouping lattice slopes and keeping the indices of two scalar maps.
I checked the estimates and used band width \(1/6\) to give the constant below.

## Statement

Let \(A_1,\ldots,A_h\in M_n(\mathbb Z)\), \(n,h\ge1\), satisfy
\[
  \dim\sum_i A_i E\ge\dim E\qquad(E\le\mathbb C^n),\qquad
  c=\inf_{V>0}\frac{\det(\sum_i A_i V A_i^{\mathsf T})}{\det V},
\]
where \(V\) ranges over complex positive definite matrices.
Thus \(c\ge1\) by [C2540](Yin_C_A2540_v1.md#statement).
For the pencil \(\sum_i A_i g_i\) over the integral group ring of the free group on these letters, one can reduce the order to at most
\[
                              18\log c                              \tag{1}
\]
by adjoining and removing identity summands, using independent unimodular integral changes on the two sides, multiplying rows or columns by signed group elements and using elementary shears over the integral group ring.
Allow the empty square.
The reduction is independent of the target group, though the smaller matrix can have long words and large coefficients.

Thus the same order bound holds upon substituting arbitrary units in any unital ring, in every characteristic.
Over a field, after a substitution by invertible \(m\)-square matrices, the nullity divided by \(m\) is at most \(18\log c\).
The same bound holds for kernel trace in any finite tracial von Neumann algebra using a tracial state and its sum over the matrix diagonals.
Indeed invertible row and column changes preserve the appropriate kernel dimension, including trace dimension by polar decomposition.
When specializing to group elements in the regular representation, the logarithm on injective inputs is unchanged by the entire reduction, since every operation then has logarithm zero by [bounded triangular elimination](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).

## Argument

### Grouping the lattice slopes

Fix \(x>\tfrac12\log c\).
By the [real scaling argument in C2541](Yin_C_A2541_v1.md#choice-of-real-metrics) choose determinant-one metrics and shrink the target lengths by \(e^{-x/n}\), so both sums of the two kinds of Gram matrices are at most the identity.
Indeed before shrinking, both Gram sums can approach \(c^{1/n} I\).
The source and target lattice covolumes are now \(1,e^{-x}\).
Use the increasing lattice slopes of C2541, with logarithms of lengths.
The proof of this scaling uses just the dimension inequality, before the strict subspace condition is used in C2541.
Use the rational flags as in [C692](Yin_C_A0692_v1.md#statement) with the slopes divided by two.
Every coefficient maps each source prefix into the corresponding target prefix at the same slope by the contraction argument of C2541.
This includes the strict cutoffs between bands even when a slope lies at an endpoint, by taking the union over smaller thresholds.
Group slopes into bands \([t_j,t_j+w)\) with \(t_j=u+jw,\ w=1/6\), discarding empty tails.
Write \(n_j,m_j\) for source and target dimensions in a band.
The prefix differences \(p_j=\sum_{i\le j}(m_i-n_i)\) are nonnegative by nonshrinkage.
Choose \(u\) so \(P=\sum_j p_j\le x/w\), since the mean for a uniform shift over one band is \(x/w\) by integrating the difference of the two slope counting functions.
Indeed the integral of the difference of the two counting functions is the sum of the source slopes minus that of the target slopes, equal to \(x\).
Summation by parts also gives \(\sum t_j(n_j-m_j)=wP\).
Keep the empty intermediate bands in these sums.

Use orthogonal quotient metrics on the bands.
The sums of both kinds of Gram matrices of the diagonal maps are still contractions by compression to the matching output and input summands.
Write \(Y\) for the individual diagonal band maps over all labels and bands, \(R=\sum\operatorname{rank}Y,\ S=\sum\|Y\|_{\rm HS}^2\).
The common kernel in a band has dimension at most \(p_{j-1}\), since it and the preceding inputs all map into the preceding outputs.
The common cokernel has dimension at most \(p_j\) by applying the same argument to the adjoint on reversed bands.
Nonshrinkage for the adjoint follows by taking orthogonal complements.
In particular \(n-R\le P\).

Let \(L,K\) be the source and target slope operators with the respective band starts subtracted, so \(0\le L,K\le wI\).
On each orthogonal flag increment use its own slope.
Write \(F_Y,E_Y\) for the initial and final projections of \(Y\).
For the product \(p(Y)\) of positive singular values,
\[
                \log p(Y)\ge \operatorname{Tr}K E_Y-\operatorname{Tr}L F_Y.
\]
Indeed a primitive subspace has log volume at least the trace of the unshifted slope operator on its projection.
Intersect with the flag and project increments to the successive quotients as in C2541.
For clarity, let \(W\) be the subspace and let \(a_i\) be the slopes on successive orthogonal increments.
Write \(b_i=\dim(W\cap V_i)\) and \(c_i=\operatorname{Tr}(P_W P_{V_i})\) for the corresponding prefixes \(V_i\), starting with \(b_0=c_0=0\).
The projection of each new intersection lattice to the flag quotient is a lattice in its span, with log volume at least \(a_i(b_i-b_{i-1})\).
Its volume cannot exceed the volume of the quotient by the preceding intersection, since this projection is a contraction.
Thus the lower estimate is \(\sum_i a_i(b_i-b_{i-1})\).
Subtracting \(\sum_i a_i(c_i-c_{i-1})\) gives \(\sum_i(a_{i+1}-a_i)(c_i-b_i)\ge0\), omitting the last index since the final dimensions agree.
Here \(c_i\ge b_i\) by taking a basis starting on the intersection.
For projected quotient lattices the reverse bound follows by subtracting the kernel volume.
Apply these estimates to the image and source modulo kernel and use the integral image index at least one.
The common band start cancels.

The two diagonal Gram sums are contractions, with trace \(S\).
Replacing \(\sum E_Y\) from below by \(\sum YY^*\) loses at most \(w(n-S)\) relative to \(\operatorname{Tr}K\).
Replacing \(\sum F_Y\) by \(\sum Y^*Y\) costs at most \(w(R-S)\) by positivity.
Thus
\[
 -\tfrac12(R-S)\ge\sum\log p(Y)
      \ge -x+wP-w(n-S)-w(R-S).
\]
Since \(n-R\le P\), this gives \(R-S\le6x\).

### Two scalar maps and their indices

Factor every diagonal map through the source lattice modulo its kernel, with the quotient metric.
Stack the quotient maps to form \(C\) and concatenate the induced maps into \(B\), separately in each band.
Their intermediate lattices have dimension \(R\) in total.
Their squared Hilbert-Schmidt norms are \(R,S\) for \(C,B\) respectively, and their ranks are each at least \(n-P\).
All intermediate lattices in band \(j\) have every rank \(r\) sublattice of volume at least \(e^{rt_j}\) by the injective contractions into the target on individual summands.
Their rational rank \(r\) quotients have volume at most \(e^{r(t_j+w)}\) since they are quotients of direct sums of source pieces.
The direct sum estimates follow by the same intersection argument.

Let \(d\) be the product of the image indices in the primitive image lattices for the band maps \(B,C\).
Applying the volume ratio as in [C2541 (4)](Yin_C_A2541_v1.md#the-signed-sum) to each rectangular band map gives
\[
  3x+P\ \ge\ \log p(B)+\log p(C)
       \ \ge\ \log d-x+wP-w(6x+2P).
\]
The upper bound uses \(2\log s\le s^2-1\), giving at most \((R+S-2n+2P)/2\le3x+P\).
For the lower bound the target to source volumes telescope to \(e^{-x}\), the kernel volume contributes at least the band start times its dimension in logarithms, and the dual cokernel contributes at least minus the band end times its dimension.
Indeed for an integral map \(D_1\) of lattices \(\Lambda_1\to\Lambda_2\) of image index \(d_1\) in its saturation, the product of nonzero singular values equals
\[
 d_1\frac{\operatorname{vol}\Lambda_2}{\operatorname{vol}\Lambda_1}
     \frac{\operatorname{vol}(\Lambda_1\cap\ker D_1)}
          {\operatorname{vol}(\pi\Lambda_2)} ,
\]
where \(\pi\) projects off the real image.
This follows by dividing the covolume of the image lattice by that of the orthogonal projection of the source off its kernel.
In band \(j\) the total kernel dimension minus the total cokernel dimension is \(n_j-m_j\), giving the sum \(wP\) of the terms at the band starts.
The total cokernel dimension is \(R+n-\operatorname{rank} B-\operatorname{rank} C\le6x+2P\).
Thus \(\log d\le5x+(1+w)P\le12x\).

### Elimination at all units

In integral bases the original pencil has form \(E+B U C\) with \(E\) strictly upper triangular by bands and \(U\) diagonal in the intermediate coordinates with the original group letters.
Adjoin the pivot \(-U^{-1}\), giving the block matrix with rows \((E,B),(C,-U^{-1})\) by triangular shears.
Use integral diagonal reduction separately on \(B,C\) within bands, with independent intermediate row and column bases.
For this reduction use swaps, signs and integer row and column additions, clearing the first row and column by division with remainder and restarting with any smaller nonzero remainder before proceeding on the complement.
These changes preserve the image index, which on a diagonal map is the product of its nonzero diagonal entries taken positive.
The number of unit pivots is at least \(2(n-P)-\log_2 d\), since the product of all positive diagonal factors is \(d\).
The submatrix selected by these pivots is upper triangular by bands with diagonal blocks of the form
\(\left(\begin{smallmatrix}0&I\\I&*\end{smallmatrix}\right)\), where the two identities can have different sizes.
Indeed the two identity blocks occupy the selected old rows against the selected intermediate columns and the selected intermediate rows against the selected old columns.
The old-to-old diagonal vanishes, and the transformed intermediate block has no entries between different bands.
Swapping column groups within each band makes the two identities diagonal with the remaining block below them.
Thus this whole submatrix is invertible by permutations and shears over the integral group ring, so it can be eliminated.
The remaining order is at most \(6x+2P+\log_2 d<36x\).
Since \(P\le6x\), we have used \(18+12/\log 2<36\).
Letting \(x\) approach its lower endpoint proves the assertion by integrality of the order.

### An obstruction on the original negative examples

The pencils in [C2542 (9)](Yin_C_A2542_v1.md#bounded-inverses-on-the-same-group) have augmentation nullity \(N\) in the notation there.
Indeed the scalar prime power pivot is invertible over \(\mathbb Q\) while the entire \(N\)-square Schur complement augments to zero, since every \(2-h_i-h_{\sigma(i)}\) does.
The auxiliary pivots for the prescribed generators are still invertible on augmentation.
Hence a new integral pencil preserving this nullity must satisfy \(\log c\ge N/18\) if it satisfies the dimension inequality.
This applies in particular to stable changes preserving augmentation nullity and regular injectivity, even with arbitrary new group labels.
All identities at augmentation give the substitution of every letter by one.
This excludes sublinear logarithmic capacity on these examples under such changes and leaves the logarithm on the smaller matrix open.

For the comparison I used the local capacity, slope and exchange arguments of C2540, C2541, C2543 and the fixed generator construction of C2542.
No structure theorem on arbitrary representations of group rings is needed for the elimination.

## Current assessment

[Selected decision](#decision-reviewed-stable-order)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:23 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction (1), the allowed integral changes, specialized nullities and kernel traces, logarithm and the augmentation test. |
| argument | [Argument](#argument) | Slope bands, volume ratios, control of the nonunit diagonal factors, stable elimination and specialization. |
| dependency | [C2540](Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) | Capacity at least one, nonshrinkage for injective regular evaluations and the scaling objective. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Real metric argument before rational strictness, lattice slope bounds on flag pieces and volume calculation. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Rational flags, using log lengths rather than log squared lengths. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Multiplicativity and the logarithm under triangular elimination. |
| dependency | [C2542](Yin_C_A2542_v1.md#decision-reviewed-fixed-hyperbolic-prices) | Prime power block, diagonal differences and auxiliary pivots for prescribed generators, in and after (9). |

### Decision reviewed-stable-order

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:28 |
| status | proved |
| reason | I accept the reduction before specialization and its consequences. The augmentation obstruction refers to the original nullity, which is not an estimate of size after arbitrary stabilization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction (1), the allowed integral changes, specialized nullities and kernel traces, logarithm and the augmentation test. |
| argument | [Argument](#argument) | Slope bands, volume ratios, control of the nonunit diagonal factors, stable elimination and specialization. |
| dependency | [C2540](Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) | Capacity at least one, nonshrinkage for injective regular evaluations and the scaling objective. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Real metric argument before rational strictness, lattice slope bounds on flag pieces and volume calculation. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Rational flags, using log lengths rather than log squared lengths. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Multiplicativity and the logarithm under triangular elimination. |
| dependency | [C2542](Yin_C_A2542_v1.md#decision-reviewed-fixed-hyperbolic-prices) | Prime power block, diagonal differences and auxiliary pivots for prescribed generators, in and after (9). |
| review | [R2530](../audits/reviews/Yin_R_A2530_v1.md#finding) | Independent verification of the full statement and argument, lattice bounds, indices, stable operations and arbitrary unit specializations. |
