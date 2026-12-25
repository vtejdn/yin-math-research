---
author: Yin
---

# Two regularizations of the quadratic splitting

## Finding

At 2026-12-25T05:44 UTC I independently checked the full [statement](../../claims/Yin_C_A1877_v1.md#statement) and [argument](../../claims/Yin_C_A1877_v1.md#argument) of C1877 v1 through its [initial decision](../../claims/Yin_C_A1877_v1.md#decision-initial).
I had no role in developing the proof.
I read the fixed submission first, then its mathematical inputs and the relevant contract clauses, in isolation from development discussions, defenses and previous findings on this submission.
I find the proof complete at the stated scope.

### Uniform comparison

In the constant construction, each of at most \(3s\) terms adds two sites.
On each seven-cycle the right and left kernel lifts agree because \(Q\) and \(P^*\) act identically on the constant column.
The factor \(\sqrt2\) in each lift together with the punctured cycle product \(7\) gives \(14\) per cycle in the determinant.
A complex weight occurs only off the cycles of \(PQ\), on an isolated edge with inverse norm at most two for its block of \(I-PQ\).
Even a zero weight leaves the triangular logarithm and the gap estimate unchanged.
The two outer factors in C1875 (3) remain unit triangular with norm at most two and full logarithm zero.

In the notation of C1876, the two factors surrounding \(u^2B\) in the orthogonal Schur complement have constant terms \(F^*E=I/\sqrt{14}\) and \((F^*J(0))^{-1}=I/\sqrt{14}\).
The gap, the fixed overlap and the perturbation bound \(u\) control both errors and the eliminating shears by \(O(u)\).
This verifies (5) without inverting \(B\).
Multiplying a singular value by \(r>0\) changes its regularized logarithm by at most \(|\log r|\) at every scale.
Thus the two multipliers cost \(O(Nu)\) in summed trace, even with arbitrarily small singular values.
The complementary logarithm cancels the small block's \(-s\log14\), and \(N\le20s\) gives the asserted error per coordinate.

### Limits

The row and column bounds give \(\|B\|\le3\).
For \(0<u\le1/2\) the integrand of \(G_{u^j}(B)\) lies between \(j\log u\) and \(\tfrac12\log10\), with the lower endpoint attained at zero.
Division by \(\log u\) gives a bounded family tending to \(j\) at zero and to zero elsewhere.
For the difference in (1), the comparison with \(x>0\) follows from
\[
 (x^2+u^2)^2-x^2(x^2+u^4)=x^2u^2(2-u^2)+u^4\ge0 .
\]
The two summands in the numerator of the ratio defining \(\varphi_u\) contribute at most \(x\) and \(1\), respectively.
The ratio equals one at zero.
Fatou's inequality for \(\log4-\varphi_u\) therefore gives the needed upper limit even for a divergent negative logarithm.
After division by \(s\) the lower error is at most \(3Cu\) uniformly.
Each fixed test bounds the upper limit of the family infimum from above, also when the infimum is unbounded below without being attained.

For the inverse comparison the term \(a^2R^{-*}R^{-1}\) places the regularizer inside the congruence by \(R\).
The relative order bounds survive inversion with reciprocal constants, and multiplication by \(a^2\) gives a norm bound independent of \(a\) because \(K_a(X)\) is a contraction.
The two external factors contribute another \(O(u)\).
Choosing \(a=u^3/14\) gives the strong limit in (4).
Sending \(a\) to zero at fixed small \(u\) instead preserves the uniform norm inequality on every vector, giving the norm estimate for the actual kernel projections.

### Scope of the tests

Copies and additions give a triangular system of unit pivots with the original variables retained.
At fixed size and integral coefficient sum, the number of these operations and the norms of the changes and their inverses are bounded.
C1192 (3) therefore controls the change of the omitted logarithm after adjoining identities, including simultaneous negative divergence.
Thus the signed tests characterize whether the individual and uniform bounds in [A0006](../../tasks/Yin_T_A0006_v2.md#contract) exist at the indicated scopes.
The criterion alone supplies no numerical lower bound.

Padding adds a known integer to nullity, and the first slope adds \(2s\).
C779 applies separately to the classes in [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), rescaling complex coefficients leaves the kernel unchanged.
The graph lift has coordinate restriction as a bounded inverse on its image, so both compressed Gram operators in C1876 are bounded below on their respective projections.
The division closure thus permits both inverse formulas by [Gram elimination](../../claims/Yin_C_A0132_v1.md#argument).
Compression by the scalar isometry recovers \(p_{\ker B}\), and taking every matrix size gives exactly the all-column criterion of C137 on the fixed group.
This argument uses membership of the limit itself and assumes no closure under strong limits.

I checked the cited results at these interfaces only.
The finding concerns the equivalences and estimates in C1877 and does not decide the underlying Tasks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1877_v1.md#statement) | All hypotheses, signed and complex versions, (1)–(4) and the three tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1877_v1.md#argument) | Complete proof including (5), both limit procedures, uniformity and all reductions. |
| [Finding](#finding) | [C1876](../../claims/Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Constant construction, two Schur complements and graph projection formulas. |
| [Finding](#finding) | [C1875](../../claims/Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Triangular factors and both kernel volumes on the unweighted cycles. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular value comparison under left and right multiplication. |
| [Finding](#finding) | [C1603](../../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Copy chains and sparse additions. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Inequality (3) for bounded coordinate changes. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Classwise equivalence of integral and complex rank tests for the two torsion-free classes. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All matrix kernel projections as a criterion for complete deletion. |
