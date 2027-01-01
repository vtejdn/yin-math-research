---
author: Yin
---

# Independent review of the rounded Gaussian criterion in C2858

## Finding

At 2027-01-01T00:46 UTC I found the full statement of [C2858 v1](../../claims/Yin_C_A2858_v1.md#statement) supported by its [argument](../../claims/Yin_C_A2858_v1.md#argument), taking [C1414 v1, Distances (1)](../../claims/Yin_C_A1414_v1.md#distances) as given.
I performed this initial review as a separate agent outside proof development.
I received the fixed mathematical text, the statement of C1414 and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope comparison.
I used no development discussions, author defenses or prior findings.

The real column stack with blocks \(B^*\) and \(\sqrt{s}I\) has \(n\) input types and Gram operator \(BB^*+sI\).
In the finite von Neumann algebra \(M_n(\mathcal N(G))\) the polar partial isometry identifies the spectral projections of \(BB^*\) and \(B^*B\) away from zero, and equality of the total traces gives equal kernel traces.
Thus injectivity transfers to \(B^*\) when needed at zero.
Scaling the stack by a positive constant \(b\) to reach norm at most one adds \(n\log b\) to both the expected sum of log distances and the half trace of the log Gram operator.
This verifies (5) with the stated simultaneous right translations and the unnormalized trace, including a possible value of \(-\infty\).

At fixed order and finite past \(P\), revealing \(Y_P,U_P,U_x\) reveals \(W_P\) and leaves the orthogonal Gaussian residual independent of the revealed variables.
For positive distance its scaled variance is \(a^2d_x(s,P)^2\).
Concavity on each unit bin gives the lower bound even after averaging the random conditional means.
Zero distance gives the vacuous lower estimate.
For the upper bound, given \(W_P\), adding a predictor to \(W_x+V\) translates its density and preserves its differential entropy \(H(W_x\mid W_P=w_P)\) at that past value.
The Gaussian second moment bound and Jensen's inequality apply since \(V\) supplies variance \(1/12\) and the marginal second moments are finite.
Given \(Y\), the rounding error at a site is a centered Bernoulli fluctuation with parameter the fractional part of \(aY_y\).
Distinct errors are conditionally independent and have zero cross moments with the signal.
Thus the total extra second moment is at most \(\|c\|_2^2/4+1/12\le\|c\|_2^2/3\) because \(c_x=1\).
This yields precisely the shift \(1/(3a^2)\), including the upper estimate at \(s=0\) for singular \(B\).
Finite pasts along a common exhaustion give measurable functions of the order.
Marginal entropies dominate the entropy limits, and subtracting the decreasing log distances from a finite upper bound allows monotone convergence even at zero noise.

With \(s=1/a\) the trace error is at most \(n\log(1+1/(3a))/2\le n/(6a)\).
Removing the kernel term leaves \(L_a\) decreasing to the omitted-zero integral by monotone convergence after subtraction from a constant.
Hence \(D_a\ge L_a\) and the vanishing error give both the limit and the infimum without requiring monotonicity of \(D_a\).
For \(a\ge2\) the rescaled integrand \(\log(v^2+1/a)/\log a\) lies between \(-1\) and \(\log(1+\|B\|^2)/\log 2\).
Its limit is minus the indicator of zero, so the nullity formula also holds when the omitted-zero integral is \(-\infty\).
For \(B=0\) it gives \(\nu=n\) and \(L_a=0\).

The row variance bound \(C^2+1\) gives the displayed fourth moment bound \(K_a\).
Symmetric rounding and odd clipping center the discarded tail \(T_x\), and its second moment is bounded by \(K_a/M_a^2\).
The geometric comparison then costs at most \(2/(10a-1)+3/(16La)\le 1/a\).
The chain rule charges only the tail at \(x\) since conditioning on the clipped past can only raise the conditional entropy of the clipped target relative to conditioning on the full past values.
For the opposite estimate, overlapping raw coordinates require the other group label to lie in \(SS^{-1}g'\).
Each row and column of the tail covariance therefore has absolute sum at most \(L/(16La^2)\), including the diagonal.
The resulting residual norm error is at most \(\|c\|_2/(4a)\).
Dividing by \(a\|\sum c_yv_y(1/a)\|\ge\sqrt a\|c\|_2\) gives \(1/(4a^{3/2})\).
Together with the rounding factor \(\sqrt{1+1/(3a)}\) this gives a factor at most \(1+1/a\), so even the stated improvement to \(2n/a\) in (4) follows.

For each fixed \(a\), a common increasing exhaustion is cofinal for all types and orders, and bounded convergence recovers the infimum of the averaged sums.
Disjoint right cosets use independent inputs even after fixing the order.
Independent continuous priorities give equal probabilities to the finitely many relative orderings involved in each test, and only finitely many word comparisons identify coincident raw variables.
The nullity correction still requires a limit, with the past exhausted first at each \(a\) in the clipped formula.
For each fixed matrix, taking the infimum in \(a\) of (4) gives exactly \(\mathcal P(B)\) before any further family infimum.
For integral matrices \(m\le 1+C\), and the estimates still hold for a larger common cutoff.
Restriction to the countable support subgroup preserves the regular trace law and preserves torsion-freeness when applicable.
Consequently the individual, fixed-group, complexity and template infima agree with their respective tests in both classes.
The lower-bound questions themselves lie beyond this equivalence.

For source completeness within the supplied inputs, the only substantive imported formula used in the proof is C1414 (1), whose hypotheses and normalization were checked above.
The entropy bounds follow from the local calculations.
I did not re-audit the proof of C1414 or inspect background comparisons.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2858 v1 statement](../../claims/Yin_C_A2858_v1.md#statement) | All hypotheses and conclusions, including finite observations and the order of the limits. |
| [Finding](#finding) | [C2858 v1 argument](../../claims/Yin_C_A2858_v1.md#argument) | Whole proof, including the distance interface, entropy bounds, kernel, clipping and family infima. |
| [Finding](#finding) | [C1414 v1 distances](../../claims/Yin_C_A1414_v1.md#distances) | Applicability of the supplied formula (1) only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of the lower-bound quantifiers and trace conventions only. |
