---
author: Yin
---

# Uniform power estimates for joint spectral projections at free generators

## Finding

At 2026-12-27T21:39 UTC I found the full statement of [C2145 v1, initial decision of 2026-12-27T21:36 UTC](../../claims/Yin_C_A2145_v1.md#decision-initial) proved by its argument.
I reviewed it for Yin as an isolated agent with no role in proof development.
I formed my mathematical judgment from the fixed statement, argument, necessary mathematics and Task contracts before consulting the selected decisions and review findings for the inputs.
I received no development discussion, draft, defense or earlier judgment on C2145.

The power bounds are uniform over the allowed parameter choices for each fixed form.
They give neither exact [integrality](../../tasks/Yin_T_A0001_v1.md#contract) for general torsion-free groups nor a decision on [deletion of local commutation](../../tasks/Yin_T_A0003_v3.md#contract).
The loss linear in the truncation depth leaves the infinite tail in [A0006](../../tasks/Yin_T_A0006_v2.md#contract) uncontrolled.

### Full denominators and relative inverses

The invertible finite substitution for the limiting pencil persists in a closed coefficient ball of positive radius.
Every pencil in that ball therefore has zero kernel at the free tuple.
For fixed positive \(s\) the regularized trace is continuous in the coefficients, and its decrease to zero is uniform by the finite subcover argument.
In forming the maximum by real quantifier elimination one may keep the center and radius as parameters and specialize them afterwards.
The graph has empty interior, so at each point one of the nontrivial polynomials in a finite sign description vanishes.
After removing the common power of \(s\), the relation for the maximum \(y\) gives \(|y|^m\le C s\) near zero, where \(m\ge1\) is the multiplicity in \(P_0\).
The cutoff at \(h=\delta_j^{\min(a,q/2)}\) costs \(O(\delta_j^q/h)\) and its free integral is bounded by twice the maximum at \(4h^2\).
Both are power errors, giving (3) even at zero.

Finite sums of rank errors retain their smallest positive exponent, and arbitrary affiliated multipliers cannot increase the rank of the error.
Restriction to a further subsequence preserves the identities in this quotient.
Both defects of a relative inverse of a square pivot have rank equal to its deficit.
Conversely lifting an inverse class and multiplying back bounds the deficit and the change in rank of any product by power errors.
For a free scalar zero the polynomial border factors through the pivot size.
After the quotient shears its rank is the sum of the pivot and output ranks up to a power error, so the output class vanishes.

In the nonzero case the repeated pencil and both constant changes in C963 act by exact identities on sequences before passing to inverse classes.
The changes and the extracted nonzero scales are units even when their inverses are unbounded in norm.
The full limiting border gives an inverse for the normalized output by its negative lower right inverse block.
Dividing a sum by the larger scale makes both ratios bounded.
After cancellation one can pass to a subsequence of zero free outputs or reapply C963 on a subsequence of nonzero free outputs.
Relative inversion preserves a zero class by rank and inverts a unit class by the inner inverse identity.

For \(A=UV\) of positive free rank, full column rank of \(U\) and full row rank of \(V\) give invertible Gram matrices by the faithful affiliated realization and division ring elimination.
Multiplying the proposed inverse on the two sides gives \(U(U^*U)^{-1}U^*\) and \(V^*(VV^*)^{-1}V\), proving all four identities.
The zero matrix has zero relative inverse.
There are finitely many pivot patterns for the fixed dimensions.
On a common subsequence the scalar zero argument transfers each entry of the four identities to the quotient.
Two selfadjoint projections with the same image absorb one another and hence coincide by adjunction.
Applying this to both supports gives uniqueness by the outer inverse identity, so the transfer computes the actual inverse class.
Likewise \(I-M^\dagger M\) fixes precisely the kernel, and retaining the chosen rows gives a matrix \(N\) with image projection \(NN^\dagger\).

### Recovering a bounded trace

If the extracted scale were unbounded, take a subsequence on which \(\lambda_j\to\infty\).
The normalized border at the free tuple has norm at most \(\lambda_j^{-1}\) on the graph of \(-D_j^{-1}b_j\).
The last coordinate is injective there with dense image, so this graph has trace dimension one.
Norm convergence of the borders would force the limiting absolute value to have mass at least one below every positive cutoff by the projection dimension inequality.
Its injectivity rules this out, proving boundedness of the absorbed row.

For \(M_\epsilon=[D,-\epsilon b]\), the inequality \(M_\epsilon M_\epsilon^*\ge DD^*\) makes projection from the former low spectral space into the latter injective at a common cutoff.
Polar decomposition transfers the positive mass estimate to \(|M_\epsilon|\).
A Lipschitz cutoff at \(\delta_j^l\) with \(l\) below the exponent for this rectangular shape thus gives a power error for the trace matrix of \(P_\epsilon\), uniformly in \(\epsilon\).

Write \(k\) for the rank deficit of \(D\) and \(Q\) for the graph projection of \(\epsilon Y\).
The graph column restricted to the kernel of \((I-DD^\dagger)b\) has rank at least \(1-k\) by its last coordinate and is fixed by both projections.
As \(\mathrm t Q=1\) and \(\mathrm t P_\epsilon\le1+k\), the difference has rank at most \(3k\) by subtracting the intersection twice from the sum of the dimensions.
The Gram formula gives \(Q_{12}=\epsilon YJ\).
Consequently
\[
 \operatorname{rk}(\epsilon^{-1}aP_{\epsilon,12}-hJ)
 \le 3k+\operatorname{rk}(aY-h).
\]
The two terms on the right are independent of \(\epsilon\).
The bounded difference on the left has norm at most \(\|a\|/\epsilon+1\), even if \(aY\) is unbounded.
Choosing \(d\) below the rank and trace error exponents leaves a positive power after division by \(\epsilon=\delta_j^d\).
Truncating \(D^\dagger\) then gives
\[
 \tau(1-J)\le\mathrm t\mathbf1_{[0,\sqrt\epsilon]}(|D|)+\epsilon\|b\|^2
\]
by intersecting the high spectral space of \(|Y|\) with the kernel of the truncation error.
Positivity and contractivity give \(|\tau(h(1-J))|\le\tau(1-J)\).
This proves (2) along the extracted subsequence, with the scalar zero case following directly from norm times rank.
Failure of a uniform exponent would give errors greater than \(\delta_{j_i}^{1/i}\) on increasing indices, contradicting every such further subsequence estimate.

### Moving spectral cuts and products

For \(H\) the free pivot patterns can be selected independently of the integration variable \(t\).
C1744 applies to each ordinary inverse expression on its domain with \(s=t^{-2}\).
After specialization, deleting identically vanishing polynomials leaves a nonzero product vanishing on the graph by the same empty interior argument.
The finite list gives one degree bound \(N\) without restrictions on coefficients.
The trace comparison (5) follows from the diagonal contractions.

Each kept pair contributes length \(2|\log\delta|/|i-k|\) in \(\log t\).
Off the union, every other term is bounded by \(C_{N,b}\delta c_i t^i\) for the fixed maximizing index \(i\).
The root factorization then forces distance \(O_{N,b}(\delta^{1/N})\) to some root, since each factor at distance at least \(r\le1\) contributes at least \(r/(b+2)\) after normalization by \(1+|z_\nu|\).
A nonzero constant cannot be the dominant polynomial there for small \(\delta\).
Continuity bounds the oscillation by the sum of the disc diameters, even on unbounded components or when no pair is kept.
Equation (5) transfers this bound with an additional \(O(\delta^p)\) to the varying tuple, including both endpoint limits.

The scalar integral in (6) on a subinterval has modulus \(2(\phi-\theta)/\pi\), zero at the atom zero.
Its square is bounded by \(\cos^2\theta-\cos^2\phi\) since \(\sin(\phi+\theta)-\sin(\phi-\theta)=2\cos\phi\sin\theta\ge0\) and the sine lies above its chord on \([0,\pi/2]\).
The total trace mass \(b\) gives exactly (7) by Cauchy–Schwarz.
Entry compression cannot increase this trace norm.
Every kept integral is a contraction by the common sign at each spectral value.
Telescoping therefore controls products in their given order, including adjoints.
The retained integrands are products of contractions with the scales as extra scalar parameters, so integration multiplies the error in (2) by at most a fixed power of \(1+|\log\delta|\).
Uniform norm continuity on each compact positive scale interval justifies the integrations even for unbounded \(H\).

The two half-line choices follow from \((I+\operatorname{sgn}(H-cI)\pm\mathbf1_{\{c\}}(H))/2\), with the atom itself obtained by relative inversion.
Differences, singletons and the empty set cover all interval conventions.
Conversely the strict upper projections of \(D^*D\) at \(s^2\) give those of \(|D|\) at \(s\ge0\).
Integrating against \(f'(s)\) on \([0,1]\) recovers the test after removing its constant, since \(\|D\|\le1\) on both sides.
Summed traces of \(A^\dagger A\), the resolvents and the spectral projections give the stated rank, scale and distribution consequences.

### Finite comparison and graph laws

A failure of (8) gives \(0\le E_j<(J/j)^j\) with \(0<J\le2\).
The proposed \(\delta_j\) is positive even at \(E_j=0\) and at most \(2(J/j)^j\).
Every fixed shape consequently satisfies (1) with exponent one eventually, whereas \(J\ge(j/2)\delta_j^{1/j}\) contradicts any positive exponent in condition 3.
For qualitative convergence a finite uniform net of anchored Lipschitz functions suffices.
Polynomial approximation of \(y\mapsto f(\sqrt y)\) on \([0,1]\) and the coefficient bound leave finitely many uniformly weighted star moments.

The fixed alphabet and graph hypotheses in C2143 allow the intersection of its events at the finitely many sizes required by (8).
Padding a rectangular affine test by zeros preserves the input block of its absolute value, and the coefficient bound implies the required free norm bound.
Thus (9) holds for each fixed product form, including the original matching law.
At fixed radius a single form has slots for every word in the finite ball.
For \(0<x\le M\) the truncated logarithm equals
\[
 -s+\int_{e^{-s}}^M\mathbf1_{\{x>y\}}\,\frac{dy}{y}.
\]
Applying (9) to the strict upper masses of \(A^*A\) at zero and at \(y^2\) costs at most a fixed multiple of \(e^{-cL}(2s+\log M)\).
Decreasing the exponent gives (10) uniformly, also for bounded outputs of a fixed form and when \(s=0,\ M=1\).

### Source coverage

I found no missing source input at the stated scope.
I checked the selected proofs and reused [R787](Yin_R_A0787_v1.md#finding), [R921](Yin_R_A0921_v1.md#finding) and [R923](Yin_R_A0923_v1.md#finding) for the free rank, normalization and quotient inputs at their recorded scopes.
The separate premise in [R1704](Yin_R_A1704_v1.md#finding) is covered by the [accepted C1743 identity](../../claims/Yin_C_A1743_v1.md#decision-reviewed-edge-quotient) and [R1703](Yin_R_A1703_v1.md#finding).
I used [R2112](Yin_R_A2112_v1.md#finding) for the uniform Lipschitz estimates and the recorded Coste inspection for real elimination.
I did not re-audit the underlying literature proofs or the entire chains behind these inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2145 v1 statement](../../claims/Yin_C_A2145_v1.md#statement) | All three conditions, quantifiers, consequences for fixed forms and products, finite comparison, qualitative convergence and graphical applications. |
| [Finding](#finding) | [C2145 v1 argument](../../claims/Yin_C_A2145_v1.md#argument) | Whole proof through (10), including subsequence uniformity, matrix relative inverses, graph ranks, sign integrals, moving endpoints and logarithmic depth. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure and polynomial inner rank at the canonical generators, including the upper bound after substitution. |
| [Finding](#finding) | [C963](../../claims/Yin_C_A0963_v1.md#decision-reviewed-free-normalization) | Finite witnesses for openness and (1) with repeated pencils and constant transformations valid in the quotient. |
| [Finding](#finding) | [C965](../../claims/Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | Scalar normalization and cancellation argument only, with the stronger rank ideal checked here. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | The regularized trace in (1) for affine pencils and ordinary inverse forms on the free tuple. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Theorems 1.9 and 2.6 for the maximum with ball parameters retained before specialization. |
| [Finding](#finding) | [C2143](../../claims/Yin_C_A2143_v1.md#decision-reviewed-exponential-spectra) | Uniform bound (2) on absolute values at fixed sizes and radius one for the graphical application only. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#graphs-and-a-count-on-chains) | Support for the precise graph hypotheses carried by C2143. |
