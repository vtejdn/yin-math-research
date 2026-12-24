---
author: Yin
---
# The two kernel projection gaps and uniform affine comparison

## Finding

At 2026-12-24T07:25 UTC I found the full statement and argument of [C1604 v1](../../claims/Yin_C_A1604_v1.md#decision-initial) correct at the initial decision of 07:23 UTC.
I reviewed the proposal for Yin as an isolated agent outside proof development.
I read the fixed proposal followed by its mathematical inputs at the uses below, with [C1603 v1](../../claims/Yin_C_A1603_v1.md#decision-initial) limited to its initial submission of 07:21 UTC.
I received no prior findings on the proposal, development discussion or defense.

### The two separate tests

For the whole trace, integrality applies directly to the finitely presented \(U\).
I checked the converse use of C1603 independently of its assessment.
With trivial central subgroup the [endpoint construction](../../claims/Yin_C_A1396_v1.md#two-atoms-with-almost-all-the-mass) gives a recursively presented torsion-free lamp group and equal endpoint masses \(0<\theta<1/2\).
In C1603 the homogeneous equation for \(D_0\) forces shift invariance, hence injectivity, and the energy identity follows by expanding the weighted square of \(y\).
At \(\lambda=1\) its equality conditions force every nonzero marked input at \(a\) to reappear with the same value at \(b-n\), where \(b\) is the next mark.
An infinite unmarked tail forces the value to vanish.
The map on nonzero sites is strictly increasing, so square summability forces fixed points, with all intermediate lamp values zero.
Conversely the finite shift sum solves the block equations there.
The resulting trace is \(\theta^{n+1}\) for \(n\ge1\) by the product trace.
The [actual auxiliary system](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) preserves nullity by elimination, and the recursive wreath product embeds in \(U\).
Only the group label of one signed term varies, so this violates a single bounded test.

For the prescribed complement, polar decomposition gives dense range first for the square block and then for the injective coordinate restriction \(T\) on the dimension-one kernel.
Thus \(P_{jj}=TT^*\) has support one.
At bounded integral complexity there are finitely many patterns, and diagonal selection gives a torsion-free marked limit.
Continuity preserves injectivity of the complement.
Each diagonal trace error for the polynomial approximation is bounded by the total trace error, which converges along the sequence at fixed degree and decreases to zero on the limit.
The limiting coordinate trace is positive, excluding convergence to zero for either trace or norm.

For the converse, the fixed free product embedding preserves spectral measures and operator norms by right cosets.
The diagonal entry \(q\) chosen by averaging is a positive contraction with \(\tau(1-q)\le1/100\).
Outside words beginning in factor \(i\), distinct words lie in distinct right cosets of that factor, giving \(\|r_i(1-F_i)\|\le1/10\).
The two initial-letter spaces are orthogonal, so on a unit vector \(v\) one has \(\sum_i\|r_i v\|^2\le(1+\sqrt2/10)^2<3/2\).
This proves (5) without requiring \(q\) to be a projection.
On the kernel of (1) it gives \(\|x\|^2\le2u^2(\|y\|^2+\|z\|^2)\), sufficient for (2).
The injective Gram matrices in C1398 with fraction greater than \(99/100\) give bounded sizes and coefficient sums also after doubling and adjoining the common column.

### The five conditions and sparsity

Every finite pattern of a torsion-free marking is realized recursively by imposing its equalities and closing under extraction of roots of the identity.
The quotient maps onto the original marking, preserving all required inequalities.
Thus continuity passes integer ranks from subgroups of \(U\) to arbitrary torsion-free markings, and right cosets remove finite generation.
For C1602 the direct powers are torsion-free, positive rank gains are at least one, and the integral tests have finitely many patterns.
Uniform decay in C1398 for \((0,u]\) suffices for both open intervals in C1602, giving a common positive constant by taking a finite minimum.
An empty circuit set gives \(D=0\).

Duplicating a nonzero coordinate gives two equal nonzero row vectors on the new kernel, hence a two-term circuit.
The specified trivial action has \(D=1\) and only the extra row contributes, with squared norm the new diagonal trace.
Dropping the extra variable defines a contraction \(R\) onto the old kernel, so for the original coordinate map \(T\) the new diagonal is \(TRR^*T^*\le TT^*\).
The uniform comparison therefore gives the original trace gap with constant \(c^2\) at the enlarged sizes and coefficient bound.
Summing the nonnegative diagonals recovers the whole-trace gap.

The two-generator words in C124 depend only on the generator indices.
Enumerating relations inside \(U\), adding the finite HNN relations and substituting the words preserves recursive presentability.
C413 then allows a single odd distance for the pair.
Even inverse letters use only positive labels through \(gy=x\).
Each extra equation determines one extra variable, and splitting occurrences leaves at most two equality rows per occurrence besides its single use.
Dropping all new variables is again a surjective contraction, preserving positivity of a retained diagonal and decreasing it in operator order.
The bounded graph identification preserves dimension, and setting the retained variable to zero still kills the entire kernel in the prescribed test.
This verifies the sparse reductions for the two bullets and condition 3 independently of the special block shape (1).

### Sources and limits

The cited project results supply the required interfaces.
C1127 is a comparison under a division ring hypothesis.
For A0003 the implication uses \(\mathsf A\Rightarrow\mathsf R\) of C447, whose separate computability notation plays no role.
C1602 supplies the stated implication from the torsion-free uniform lower bound of A0006.
I found no missing source for a substantive step in C1604.
I did not re-audit the external proofs underlying the project inputs.
This review establishes the reductions and leaves the gaps, the converse logarithmic bound and Task completion open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1604 statement](../../claims/Yin_C_A1604_v1.md#statement) | Both gap criteria, the common-column test and estimate, all five conditions, sparse restrictions and conditional consequences. |
| [Finding](#finding) | [C1604 argument](../../claims/Yin_C_A1604_v1.md#argument) | Whole proof including the limit, free product, affine, embedding and sparsity arguments. |
| [Finding](#finding) | [C1603 initial](../../claims/Yin_C_A1603_v1.md#decision-initial) | Formula (2) at \(\lambda=1\) for a finitely presented failure and the splitting of occurrences and sums. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality and both fixed words on one odd conjugacy distance. |
| [Finding](#finding) | [C1398](../../claims/Yin_C_A1398_v1.md#decision-reviewed-quantile) | Uniform small positive mass under continuity and concentrated Gram tests upon failure. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Recursive realization of finite torsion-free patterns. |
| [Finding](#finding) | [C1600](../../claims/Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) | Circuit definition, trivial action and differentiated norm. |
| [Finding](#finding) | [C1602](../../claims/Yin_C_A1602_v1.md#decision-reviewed-circuit-quantiles) | Uniform comparison from direct-power tests and its logarithmic sufficient condition. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Implication from complex strong Atiyah to complete deletion. |
| [Finding](#finding) | [C124 v2](../../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Fixed generator substitutions and torsion-free HNN embedding. |
| [Finding](#finding) | [C1127](../../claims/Yin_C_A1127_v1.md#decision-reviewed-subgroup-tests) | Scope of the earlier scalar criterion for comparison only. |
