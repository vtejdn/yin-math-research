---
author: Yin
---

# Independent review of determinant descent by individual column operations

## Finding

At 2026-12-22T22:31 UTC I concluded for Yin that the [statement](../../claims/Yin_C_A1321_v1.md#statement) follows in full from the [argument](../../claims/Yin_C_A1321_v1.md#argument) of the [candidate dated 2026-12-22T22:28 UTC](../../claims/Yin_C_A1321_v1.md#decision-initial), including the clarification of the summed input trace for rectangular matrices.
I was a separate initial reviewer with no role in proof development.
I received the candidate, its necessary inputs and the scope of A0006 without development dialogue, author defenses or previous findings on this candidate.
After forming my findings I checked the spectral comparison against [R390](Yin_R_A0390_v1.md#the-spectral-comparison-and-the-domain-of-the-column) and verified the sole intervening change, the sentence on rectangular inputs.

### Determinants and energy

The input algebra is finite with faithful normal state \(\mathrm t/n\), so the tracial derivative and polar decomposition in the bounded invertible product law apply to \(B^*(T_Z+\epsilon I)B\).
The off-diagonal shear has identity diagonal blocks after a permutation, hence determinant one with the stated corner weights.
In the same-column case \(|hb|\le1/8\) permits the norm series, and infinite order kills the trace of each positive power of \(g\).
The real part gives the logarithm of the modulus by normal functional calculus.
The reciprocal factors in (2) are positive and cancel.

For \(0\le A\le D\), the low spectral space of \(D\) through \(u\ge0\) satisfies \(\|A^{1/2}\xi\|\le\sqrt u\|\xi\|\).
Thus (4) of C448 gives at least as much mass for \(A\) through \(u\), including the endpoint.
Applied to the two scalar bounds on \(\epsilon B^*B\), this orders the integrals of the increasing logarithm.
Both bounding integrals converge to the same extended log trace as \(\epsilon\downarrow0\).
This verifies preservation even for zero determinant.

The real cross term in (1) gives the decrease \(hb^2(2-h\|z_i\|_2^2)\), also for \(i=j\).
In (2) the deviation of the last factor from \(na\) is at most \(3hE(Z)|a|\le3|a|/8\).
These estimates give strict descent for each change and propagate the step condition.
The coefficients are calculated by finite rational arithmetic on rational group ring inputs with rational steps.

### Reference curve and sweep

The bound \(1\le C(r)\le1+rK\) ensures global time and the stated bounds on \(r(t)\).
The logarithmic derivative of the positive multiplier in time is \(C'(r)I-C(r)T(I+rT)^{-1}=-H_Y\), and its log trace is zero.
Consequently \(E'=-2\mathrm t(T_YH_Y)=-2\|H_Y\|_2^2\).
Jensen and \(T(I+rT)^{-1}\le I/r\) give (5).
The decreasing regularized logs have a common upper bound for \(t\ge1\), allowing a limit of \(-\infty\).

The summed trace gives the Fourier coefficient \(\tau((T_Z)_{ji}g)\) against \(E_{ij}g\).
The pair updates on the omitted scalar diagonal contribute \(\sum_{j\ne i}(p_i-p_j)/n=p_i-E(Z)/n\) at \(i\), verifying (6).
Cauchy–Schwarz gives coefficient bounds \(B^2\) and Lipschitz bound \(4B\) on the trace \(L^2\) ball.
Multiplication by each fixed direction has norm at most one, giving Lipschitz bound \(5B^2\) for each field.
After \(k\) operations the displacement is at most \(2khB^3\).
Thus freezing the fields costs at most \(5N(N-1)h^2B^5\), and the reciprocal remainder \((ha)^2z_j/(1-ha)\) costs at most \(2Nh^2B^5\) in total.
This proves (7) for any order without an operator bound on the iterates.

### Trace comparison and both limits

On the two tails of \(A_0\), compression of \(H_Y-A_1\) has the sign opposite to \(A_0-A_1\), giving the clipping inequality by trace positivity.
A uniform polynomial error \(\eta\) costs at most \(\sqrt n\eta\) in trace \(L^2\).
Centering contracts that norm, preserves finite support and at most doubles the operator bound.
Continuity and compactness give one radius for (8) with time-dependent approximants.

For (9), \(W\) is selfadjoint in the projection range, so pairing \(T_Z-T_Y\) with \(W\) gives \(\|W\|_2^2-\mathrm t((PT_Y-Q)W)\).
Since \(PT_Y-Q=P(H_Y-Q)\), the latter pairing has absolute value at most \(\delta\|W\|_2\).
The term from \(Y^*\Delta\) costs at most \(L\|\Delta\|_2\|W\|_2\).
Completing the square and bounding the two remaining terms by \(4L\|\Delta\|_2^2+L\delta\|\Delta\|_2\) allows the stated \(C_L\), independently of \(N\).

In (10) the linear pairing has factor \(-2h\).
The remainders cost at most \(4B(C_B+M_2)h^2(1+N)^2\) and the squared displacement at most \(h^2(2B^3N+M_1)^2\).
Summing over at most \(b_0/h\) sweeps leaves \(h(1+N)^2\) in the squared error bound, with an additional \(hM_1\) in distance between endpoints.
Energy then converges by the common trace \(L^2\) bound.
Every rational sweep sequence in the statement supplies finite trials approaching the lower bound by first taking the radius limit and then (5).
This includes \(X=0\) and the empty sweep for one column over the trivial group.

For coefficient bound \(S\) one may take \(K=\max(1,S^2)\) and \(B=\max(1,S)\).
Differentiation of (3) gives the displayed derivative bounds, with factor \(\sqrt n\) for passage to trace \(L^2\).
Since \(I\le I+rT\le HI\), the geometric tail after multiplication by \(C(r)T\) costs at most \(HK(1-H^{-1})^{b+1}\) and the approximant has length at most \(2w(b+1)\).
Centering and (10) therefore give computable sufficient bounds using rational majorants, independently of relations in the marked group.
Deciding word equality and bounding the error uniformly as time tends to infinity lie outside this argument.

### Inputs and scope

I accept the bounded inputs below at the cited source inspections, including the finite tracial adaptation in FK52 and the normalized trace weights in HS07.
I checked the retained statements and reasoning at their uses without a fresh audit of the original papers.
In these conventions the [ordinary determinant](../literature/MS24/Yin_U001.md#determinant-convention) uses the normalized trace, while the [omitted-zero convention](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) uses the summed trace on the input module.
For injective integral \(X\), the log integral of \(X^*X\) is twice the summed omitted-zero log integral of \(|X|\), including possible divergence.
Padding to square adds only zero spectral mass or leaves the input Gram matrix unchanged.
The divisor \(n\) remains the original input width.
For singular inputs \(d\) counts the kernel.
This finding gives no lower bound for the omitted-zero determinant and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1321_v1.md#statement) | All updates, convergence, infima, rectangular convention and finite-time uniformity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1321_v1.md#argument) | Whole proof through (10), both limits and effective bounds. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Invertible factors on the regularized input algebra. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) | Bounded triangular determinant after coordinate permutation. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#central-spectral-variables) | Bounded spectral calculus and integration against the trace. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Equation (4) for ordered positive operators via square roots. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Square omitted-zero convention only and its relation to the stated rectangular extension. |
