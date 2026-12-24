---
author: Yin
---

# Integral shears and their positive products in the logarithmic shift test

## Finding

At 2026-12-24T14:36 UTC I independently checked the full statement and argument of [C1688 v1 through its initial decision](../../claims/Yin_C_A1688_v1.md#decision-initial).
I found no mathematical gap in either norm limit, their uniformity or any of the asserted shift tests.
I worked in a separate agent context with no part in proof development, using the fixed submission, its mathematical prerequisites and the applicable rules.
I received no development discussion, author defense or prior review of this submission.

### The two limits

Clearing denominators after norm approximation over the rational group ring allows arbitrarily large positive \(r\).
The normalized matrices are eventually invertible with both norms and inverse norms bounded, so the absolute values of the integral approximants lie between \(c_0rI\) and \(C_0rI\) for some fixed \(c_0,C_0>0\).
For \(B(F)\), multiplication gives the off-diagonal blocks \(F,F^*\) and bottom block \(F^*T^{-1}F+(I+F^*F)^{-1}=I\).
The two diagonal factors in the middle have spectral scales \(r^2,r^{-2}\), and \(\|F^*T^{-1}\|=O(r^{-1})\).
For \(S(E)P\), the displayed product gives first row \((E,I)\) and second row \((I,0)\), with the two occurrences of \(E^{-1}\) in the bottom right canceling.
Here the scales are \(r,r^{-1}\), and both perturbations have size \(O(r^{-1})\).

Thus in both applications of C1687 (2) the right perturbation times the logarithm of the condition number is \(O(r^{-1}\log r)\).
The left perturbation changes the input by \(O(B/r)\) in norm, hence by a relative order error \(O(B/(br))\) uniformly on the stated interval.
The same estimate applies separately to the identity input with bounds one.
The right perturbation estimate in C1687 (1) depends on the interval only through \(B/b\) and the squared condition number of the middle factor.
All these bounds apply in the complex reduced algebra and preserve the real form.

On each diagonal block a nonzero scalar factor \(s\) adds \(\log|s|I\) to each half logarithm.
For \(C=Y^{1/2}U\) the rescaled limits are \(CC^*=Y\) and \((C^*C)^{-1}=\lambda^{-1}Y\).
For \(C=YU\), inversion of the reciprocal identity gives \(C^{-1}=\lambda^{-1}YU^*\), without requiring \(U^2=I\).
Right unitary covariance gives the stated conjugations in their displayed order, including the swap by \(P\).
For rescaled blocks \(Q\) with \(\|Q^{-1}\|\le K\), both logarithm inputs are bounded below by \(\min(b,1)K^{-2}I\).
The congruences converge uniformly since \(\|H\|\le B\), so the resolvent bound in the argument gives uniform convergence for the same approximants independently of \(H\).

### The shift tests

The real form in [C1685 (3)](../../claims/Yin_C_A1685_v1.md#statement) and the orthogonal choice for [C1682](../../claims/Yin_C_A1682_v1.md#statement) in C1686 give a real unitary diagonalizing the metric before rational approximation.
Reversal pairs entries with product \(e^{-(n-1)l}\), including a possible middle entry paired with itself.
The loss in C1686 is at most \(\delta u/2+\delta u/16\) after regularization.
An error strictly below \(7\delta u/16\) therefore suffices for either family at exactly \(2n\) copies, since \(u\ge1\).
The inverses \(S(-F)\) and \(S(-F)^*S(-F)\) are integral even though the inverse used in the intermediate elimination need only exist in the reduced algebra.

In C1681 (2) take the left factor to be the positive square root of the amplified input and the right factor to be the chosen multiplier.
Both logarithms are bounded and the normalized trace is preserved under amplification and subgroup inclusion.
This yields the upper bound for every feasible shift, including for the shear itself.
For fixed \(M\), the spectral interval \([1/(M+1),1]\) of admissible values of \(D_M\) ensures the cutoff loses nothing.
Logarithmic order allows removal of the regularization, and \(\delta u\) tends to zero at fixed cutoff.
The polynomial equals one at zero, including when \(A=0\), and decreases to the identity function on positive spectral values.
Thus monotone convergence omits exactly the kernel and allows an infinite supremum.
For injective \(A\), the feasible perturbations at each fixed \(T\) give the lower bound \(J_T(A)\) in the supremum, and these bounds increase to \(J^\circ(A)\).
The trace bound for every positive perturbation gives the reverse inequality.

### Inputs and limits

The cited project results cover the substantive inputs, and I found no missing source identification in this argument.
The initial decision cites the open initial assessment of C1687.
Its [proved assessment](../../claims/Yin_C_A1687_v1.md#decision-reviewed-block-pivots) covers the same stability argument and is the applicable dependency for acceptance.
The inspection covers the invoked interfaces, without a new audit of the full prerequisite chain or any Task completion claim.
The conclusion gives no condition number bound for the resulting integral multipliers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1688_v1.md#statement) | Both norm limits, uniformity, integrality, doubled strict test and all three supremum assertions for each family. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1688_v1.md#argument) | Complete approximation, elimination, congruence estimates, identification of limits, geometric reversal, trace and limiting arguments. |
| [Finding](#finding) | [C1681](../../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Trace identity (2) for bounded invertibles and resolvent order on strictly positive inputs. |
| [Finding](#finding) | [C1686](../../claims/Yin_C_A1686_v1.md#decision-reviewed-integral-shifts) | Real geometric metric before rational approximation, regularized bound, normalized trace and both scalar limiting procedures. |
| [Finding](#finding) | [C1687](../../claims/Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Estimates (1) and (2) for near-identity factors at growing condition number, uniformly for the specified spectral bounds. |
