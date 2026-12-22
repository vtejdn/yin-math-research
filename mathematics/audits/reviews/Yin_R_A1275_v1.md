---
author: Yin
---

# Independent review of the one-column test for the omitted-zero determinant

## Finding

At 2026-12-22T22:35 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1322_v1.md#statement) and [argument](../../claims/Yin_C_A1322_v1.md#argument) of C1322 v1 as registered at 2026-12-22T22:32 UTC.
I worked in a separate agent context for Yin and took no part in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I checked the reasoning directly, without proposer discussion, defenses or earlier findings on this claim.

**Mathematical finding.**
The argument establishes (1)–(4), including the injective variant and both failure criteria.
I found no missing implication.
The equivalences leave open whether the indicated costs are bounded for the torsion-free families in the Task.

### The residual columns and the trace

In C1203 (8), adding the kernel projection to \(A^*A\) replaces the zero spectral part by the value one and leaves the positive part unchanged.
The logarithm on the latter is twice that of \(|A|\), even if its integral is \(-\infty\).
Padding a rectangle contributes only omitted zeros.
For \(W=0\oplus(\ker A)^\perp\), the last block of \(B_j\) has dense range in \(W\).
Removing \(W\) from each preceding column gives \(F e_i\), already orthogonal to \(W\).
Thus the closed range of \(B_j\) is the orthogonal sum of \(W\) and the closed range of the first \(j-1\) columns of \(F\) in the chosen order.
Applying \(B_j\) to finitely supported vectors gives exactly the span of the right translates.
Conjugation in the group basis preserves the ranges and their projections, so real spans suffice on real vectors.

The first \(j\) columns of the injective \(F\) have full initial projection on their input space.
By polar decomposition the summed trace of their range projection is \(j\).
The orthogonal increment has trace one and equals the closed range of \(y_j\).
Faithfulness therefore gives \(u_j^*u_j=I\) on the single input.
The orthogonal increments exhaust the closed range of \(F\), and \(u_j^*F e_i\) vanishes for \(i<j\) and equals \(|y_j|\) for \(i=j\).
For \(D=U^*F\) in this order, HS07 gives
\[
  \mathrm t\log(F^*F)=2n\log\Delta_{\mathrm t/n}(D)
       =2\sum_j\tau\log |y_j|=\sum_j\tau\log(y_j^*y_j).
\]
Boundedness excludes positive infinities.
This gives (6) even for a zero determinant.
When \(A\) is injective the same calculation starts at \(F=A\) with \(W=0\) in the smaller output space.

### Moves and the attainable energies

The projection \(I-p\) annihilates each fixed direction and commutes with right translation.
For a moving direction the coefficient satisfies \(|r|\le1/2\) by Cauchy–Schwarz.
The logarithm series in C1321 converges throughout this range and \(\tau(g^k)=0\) for every \(k\ge1\) by infinite order.
The smaller step bound in the sweep estimates is unnecessary for this determinant calculation.
For \(B=1-rg\), the bounds \((1-|r|)^2I\le B^*B\le(1+|r|)^2I\) squeeze the regularized logarithms as claimed.
Indeed the [C448 threshold comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) applied to positive square roots orders the spectral distributions under positive order.
Together with multiplicativity on the invertible regularizations this preserves \(d\) even at zero.
The projected column remains injective, so each actual column is nonzero.
Scalar Jensen in the spectral probability measure gives (7).

I checked [C1321's argument](../../claims/Yin_C_A1321_v1.md#argument) through the time and radius limits for the bounded real column \(Y_0=(I-p)x_0\).
At width one the sweep uses just the nonidentity frequencies, with \(\tau(z^*zg)=\langle z,zg\rangle\).
The first-order field is \(-zP_lT_z\), and the individual Lipschitz bounds on the energy ball give the stated \(O(h_l^2(1+N_l)^2)\) error per sweep.
In the comparison, clipping costs at most the initial approximation error by the signed spectral tails.
Subtracting the trace after polynomial approximation preserves finite support and the required norm bound.
For \(W'=P_lT_Z-Q\), the positive term \(\|W'\|_2^2\) absorbs the mixed term of size at most \((\delta+L\|Z-Y\|_2)\|W'\|_2\).
Consequently (10) gives vanishing error at each fixed horizon by first choosing the approximation tolerance and then taking \(l\) large.
The reference energy tends to \(d(Y_0)=d(y_j)\) by the squeeze in (5), since \(r(t)\ge2t\).
Choosing the horizon before the radius gives a finite schedule with arbitrarily small dyadic \(h\) because the ball sizes grow at most exponentially.

For that same \(h\), a cycle on any nonzero finite span of fixed translates strictly contracts its unit sphere.
Equality of norms would force the vector to remain unchanged and perpendicular to the whole span, and compactness makes the contraction uniform there.
Iterating removes the finite projection of \(x_0\), which approximates \(p x_0\) as closely as required.
Only the ordered labels and \(h\) are transferred from the ideal schedule.
Recomputing the coefficients gives a continuous finite composition in \(\ell^2\) and rational operations on the actual inputs.
Translation preserves energy and descent ensures \(h E(w)\le1/8\) in both phases.
Either phase can be empty, including when there are no legal directions.
This proves the same infimum after every finite prefix, with one step size per continuation.

### The search and divergence

The word problem suffices to combine coefficients, reject zero fixed columns and identity self-translates, and check all step and energy inequalities exactly.
Enumerating finite descriptions with repetitions gives \(s_k\downarrow e'_j\).
From each current position the strict target exceeds the common infimum, so exhaustive search with \(h\le2^{-k}\) terminates.
Idle steps cover empty continuations and monotonicity controls all intermediate energies.
No rate of convergence or computation of a kernel projection is used.

Expanding (1) gives the energy ratio \(1-a\) with \(\lambda\rho^2\le a\le2\lambda\rho^2\) and \(a\le3/4\).
The bound \(1\le(1-u)^{-1}\le4\) on \([0,a]\) verifies both cost constants after integration.
The telescoping identity extends to an infinite supremum when \(e'_j=0\).
The constructed infinite path realizes divergence in that case, and divergence on any path forces a zero infimum.
For a template of absolute coefficient sum \(M\), the initial energies lie in \([1,1+M^2]\) by integrality and nonvanishing, including in the injective variant on its domain.
Since \(n\) is fixed, an unbounded total loss over markings requires an unbounded loss at one fixed index, and conversely.
This uses no uniformity of the time limit.

### Source coverage

I found the recorded sources adequate for the uses above.
I checked the retained source statements and adaptations, including [FK52's finite-tracial product argument](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), [MS24's determinant convention](../literature/MS24/Yin_U001.md#determinant-convention), HS07 Proposition 2.24 in the bounded case and AP18 §2.2 and Proposition 7.2.3 for spectral and polar data in matrix corners.
The real restrictions follow by conjugation.
I relied on the recorded source inspections without a new audit of the original papers or the foundations of spectral calculus.
This review concerns C1322 alone and makes no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1322_v1.md#statement) | All of (1)–(4), admissible continuations, infinite paths, both divergence criteria and the injective case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1322_v1.md#argument) | Whole proof including (5)–(7), projection, approximation with a common dyadic step, computability and uniformity. |
| [Finding](#finding) | [C1203](../../claims/Yin_C_A1203_v1.md#compression-of-the-squared-norm) | Equation (8) for the kernel-corrected positive operator. |
| [Finding](#finding) | [C1321 update](../../claims/Yin_C_A1321_v1.md#each-individual-step) | Determinant and regularization for a single nonidentity translate. |
| [Finding](#finding) | [C1321 convergence](../../claims/Yin_C_A1321_v1.md#convergence-and-the-determinant) | Equation (4) and its proof for bounded real inputs of width one. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) | Bounded triangular factors, summed trace conversion and zero determinants. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#central-spectral-variables) | Functional calculus, support projections and polar decompositions. |
