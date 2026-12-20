---
author: Yin
---

# Variational formulas, common compression and attainment for free sums

## Finding

At 2026-12-20T06:04 UTC a separate agent for Yin independently checked the whole statement and argument of [C874 v2](../../claims/Yin_C_A0874_v2.md#statement) as registered at 2026-12-20T06:01 UTC.
The reviewer had no part in development or repair and received the fixed claim, its named inputs, applicable rules and the Task scope.
The reviewer read v2 before checking the dependency passages and consulted no proposer discussion, defense or earlier review of this claim.
The argument establishes all assertions, including simultaneous nonattainment of the three infima in (5).
This finding covers the centered free sums in the claim and leaves the broader [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) open.

### Positive scales

The opposite parities of paired positions follow because all interior positions pair internally.
Thus both scalar laws give the same equal-index pair contributions, each carrying \(\lambda_i\) from the two square roots.
In \(L_n\) the intervening factors give \(R_k\) between \(a_i\) and \(a_i^*\), with \(L_{n-1-k}\) on the right.
Reversing the adjoints gives the stated \(R_n\) recursion.
The norm series near zero, continuation along the positive ray and the lower bound on both conditional resolvents justify (2) without any invertibility of \(D\).
The Taylor coefficients of \(F\) recover all positive moments of \(D^*D\), and total mass one and bounded support determine the law including the atom at zero.

The trace derivative in C832 follows by cyclically differentiating the rescaled logarithm series on a compact positive spectral interval.
For positive paths it gives \(\tau(U^{-1}U')\), hence the two stationary equations and the constant slope \(\tau H\) on the first exponential path.
The second derivative of the mixed term is \(\|(L_H+R_K)\exp(s(L_H+R_K)/2)B\|_2^2\).
Faithfulness makes the sum of the two linear traces strictly convex along every nonconstant path, so the resolvents give the unique minimum.
Differentiating its value leaves \(\tau(X\eta(Y))=\tau(I-Y)/t=F'(t)\), and both values tend to zero at zero.

The two evaluations of the affine objectives bound the directional quotient from opposite sides.
Norm continuity of both resolvents gives the same limiting slope even at a zero weight.
At a maximizing vector the slopes are nonpositive with weighted average zero, giving (3) and equality of the maximum and weighted objectives at the minimizing pair.
Any minimizer for the maximum must then minimize that weighted objective, which gives one pair for every maximizing vector.
Each low spectral projection costs at most \(2\delta\) in trace.
Trace subadditivity for their join and separate positivity of \(b_i\) give (4), since \(b_i(p,p)=\|pa_ip\|_2^2\) even when the spectral projections do not commute.

### Determinants and equality

For \(t\ge1\) the logarithms of \(D^*D+t^{-1}I\) decrease under a finite upper bound, allowing a limit of \(-\infty\).
The rescaling in (6) cancels exactly \(\log t\).
Taking the infimum in \(U\) for \(B=\eta(V)\) yields \(1+\tau\log B\), since the extra infimum over \(\epsilon>0\) for \(B+\epsilon I\) commutes with the one in \(U\).
Alternatively the scalar optimization of \(s b-\log s\) gives \(1+\log b\) or \(-\infty\) for \(b=0\).
Both routes leave the constant \(-1\), accounting for \(\mathrm e\) in (5).
Compactness and the nested closed superlevel sets justify the maximum through the decreasing limit, including the case where every determinant vanishes.
In the scalar function example \(\log V\) is bounded but \(-2/x+\log V\) has integral \(-\infty\).
The one-variable ratio is zero at every \(V\), whereas both mixed ratios are positive everywhere.
The identity case of (5) gives injectivity of the free factor, so the tensor product has trivial kernel.

For invertible \(a\), cyclicity cancels \(a,a^*\) in the derivative along the line to \(V\).
Together with the value at \(I\) this verifies the determinant change under congruence.
Strict scalar logarithmic concavity and faithfulness give the claimed lower bounds and force a scalar operator at equality.
In the positive-scale comparison the two trace deficits and the weighted mixed deficits are separately nonnegative.
Their vanishing forces scalar \(U,V\) and \(a_i a_i^*=I\) at each positive weight.
Conversely these unitaries give the identity solution \(x+t x^2=1\).

With all weights positive and the identity present, \(\eta(V)\) dominates a positive multiple of \(V\).
At \(U=\eta(V)^{-1}\) the weighted ratio equals the one-variable ratio.
It is also bounded above by the maximum ratio at every pair.
Thus attainment at one for either implies weighted attainment at one.
All mixed inequalities must then be equalities, and the identity coefficient fixes the common value \(a_i V a_i^*=V\).
This gives unitary conjugates by \(V^{-1/2}\).
Conversely if \(Sa_iS^{-1}\) are unitary, \(V=S^{-1}(S^{-1})^*\) and \(U=V^{-1}\) realize one in all three ratios.

For the equal-weight example \(\det\eta(V)=r+1/4\) and \(\det V=r\).
In the order of (5) the three ratios at the displayed points are
\[
  \sqrt{1+1/(4r)},\qquad 1+1/(4r),\qquad 1+1/(2r).
\]
They approach the common lower bound one.
The powers \(I+n e_{12}\) have unbounded norm, excluding a bounded similarity to a unitary and hence attainment in every case.

### Source coverage

The recorded primary passages in NS06, Definition 11.22 and Example 11.23 with free mixed cumulant vanishing, and equation (14.5) with scalar insertions, supply the accepted pairing inputs.
MS24 provides comparisons only.
The block covariance on diagonal inputs alternates \(\eta,\eta^*\), and with coefficients \(\sqrt{\lambda_i}a_i\) Theorem 1.2 gives \(\mathrm e\Delta(D)^2=\operatorname{cap}(\eta)^{1/m}\) for normalized matrix trace of size \(m\).
This matches the first ratio since \(\Delta(V)=(\det V)^{1/m}\).
The cited source units suffice for these uses.
No original source proof was independently re-audited here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0874_v2.md#statement) | All hypotheses and conclusions for circular and semicircular sums, including every extremum and equality assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0874_v2.md#argument) | Whole proof of (1) through (5), both limiting arguments, both equality tests and both examples. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) | Trace derivative on bounded positive invertible paths. |
| [Finding](#finding) | [NS06 U003](../literature/NS06/Yin_U003.md#inspected-passages) | Standard circular normalization and mixed cumulants. |
| [Finding](#finding) | [NS06 U004](../literature/NS06/Yin_U004.md#inspected-mathematical-input) | Standard semicircular moments with scalar insertions. |
| [Finding](#finding) | [MS24 U002](../literature/MS24/Yin_U002.md#covariance-and-hermitization) | Finite matrix covariance comparison. |
| [Finding](#finding) | [MS24 U003](../literature/MS24/Yin_U003.md#exact-statement) | Theorem 1.2 for scaled matrix coefficients. |
| [Finding](#finding) | [MS24 U001](../literature/MS24/Yin_U001.md#capacity-and-scaling) | Capacity as a ratio of ordinary determinants. |
