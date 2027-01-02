---
author: Yin
---

# Least real norm for simultaneous column comparison

## Finding

At 2027-01-02T11:40 UTC an isolated agent working for Yin independently checked the full statement and argument of C3081 v1, including the interpretation in its introduction.
The reviewer had no part in proof development and received the fixed mathematics, the A0006 v2 contract and the specified inputs without prior findings, assessments or development discussion.
The argument establishes (1), (2), both assertions about a single bounded map and the growth statements.
I found no mathematical gap or outstanding citation issue in this scope.
I checked the following uses of the supplied earlier results without reauditing their full proofs.

### Real maps and spectral comparison

The [leading coordinates in C3080](../../claims/Yin_C_A3080_v1.md#integral-columns-and-simultaneous-comparison) give independence even for the reference.
The same invertible column shear at level \(r-1\) on both sides cancels when the label map is the identity.
At \(r=0\) the single constraint suffices.
Rescaling each pair of corresponding columns by \(\sqrt n/C_n\) preserves the prescribed map.
Its norm on the source span is a lower bound for every extension and is attained by extending by zero on the orthogonal complement.
The estimate \(\|I_k\|=1\le b\) suffices for the scale condition throughout, regardless of the coefficient sum of \(I_k\).

The [polar calculation in C3080](../../claims/Yin_C_A3080_v1.md#a-sum-with-nonnegative-scalar-responses) gives exactly \(g_n\) for the rescaled column and the summed trace computes its real coefficient inner products.
The value at zero is zero.
With the independent circle laws there, the [multiplier and inverse in C3013](../../claims/Yin_C_A3013_v1.md#retaining-the-criterion) have the same bounds in each fiber since \(1\le |u_i(z)|\le3\).
Applying the [threshold comparison in C2206](../../claims/Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs) in both directions gives \(y/C\le x\le Cy\) in decreasing order, including the null space.
Only the envelopes for \(g_n\) are used after this comparison.
For example \(ny\le\min(1,2\sqrt m/C)\) ensures \(n\theta\le\pi/2\) by \(\arcsin u\le\pi u/2\).
The lower integral then contains a constant times \(n^3s^2\min(1,(ns)^{-3})\) by integrating \(t^2\) against the chordal density near zero.

For \(n\le l\) the small range \(ls\le1\) costs at most a constant times \((nl)^{3/2}s^2\).
In the other range the integral of \(\min(1,(nts)^{-2})\) is at most a constant times \(\min(1,(ns)^{-1})\), by splitting at \(1/(ns)\) when \(ns>1\) and using only total mass above \(t=1\).
This yields the factor \(\sqrt{n/l}/s\) in (3).
The extra unit contributes \(O(1/\sqrt{nl})\), absorbed since \(F_l\ge b^{-3}\mathrm t|B|^2\ge b^{-3}\).
The last inequality uses integrality and \(B\ne0\).
Monotonicity of \(F_l\) and summability of \(2^{-|i-j|/2}\) in each row give (4) for arbitrary signs.

### Uniform lower bound

Removing the phase on the first \(k\) columns leaves the last column fixed.
By [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), a spectral subspace for \([0,c]\) remains a subspace with bound \(c+b|\Delta t|\) after the change in \(t\).
Exchanging the times gives the claimed Lipschitz bound on decreasing quantiles even across atoms.
The same operator norm argument gives continuity in \(z\) at fixed trace parameter, sufficient with monotonicity in that parameter for joint measurability.
Rank one at zero and the mass bound from \(1\le k\epsilon^2+b^2\mu_{|B|}((\epsilon,\infty))\) give the whole interval \([0,\epsilon/C]\) along each specified quantile path.
The length comparison on preimages uses only the Lipschitz bound, so it survives repeated crossings.
By the trace interval length and the lower bound on the chordal density, the angle law dominates \(2\sqrt m\cos(a)/(2\pi b^3)\) times Lebesgue measure on \([0,a]\), allowing atoms.

For (5), the geometric sum has squared modulus with largest frequency \(2(n-1)<2l\), giving the stated Gram integral even at equality \(n=l\).
The Poisson kernel lower bound and symmetry give \(\pi(1-\rho)/(4(1+\rho))\) on the half interval.
The discarded tail is bounded by the stated geometric sum, leaving a uniform positive bound for sufficiently high indices.
For the mixed sum the total shift keeps every argument inside \((0,a)\), so averaging after multiplication by \(\sin\theta\) contracts the required integral by convexity.
Each high cosine is annihilated while every low multiplier is at least \(\prod_{d\ge1}\cos(\pi/2^{d+1})=2/\pi\).
Including the constant as a separate coordinate in the finite Gram matrix controls the low coefficients even when high terms contribute to that constant.
Polynomial uniqueness gives positive determinant, so interval approximations eventually certify a positive bound using the trace for the remaining eigenvalues.
Subtracting the controlled low sum now gives (5) with effective constants independent of list length.

### Consequences and source scope

For the reference \(F_n(I)=k\), and (3) and the diagonal lower bound compare each squared column norm after rescaling with \(F_n\).
Using (4) in the target and (5) with angle domination in the reference gives the upper bound in (1).
Testing only the last column gives the lower bound, since the common rescaling cancels in the ratio.
Exchanging the two systems gives a uniform reverse bound.
Whenever the bounds are uniform, the maps agree on nested spans and extend by continuity to the closure of their union, then by zero on its orthogonal complement.
Monotone convergence on the positive spectrum gives precisely the first inverse moment criterion for the forward map.

At the first \(j\) with \(2^js\ge1\) for \(0<s\le1\), the two weighted terms have sizes \(s^{-p}\) and \((1+\log(1/s))^q\), respectively.
The preceding terms sum geometrically and the tails are bounded by convergent geometric or polynomially weighted geometric sums for the specified exponents.
For \(1<s\le b\) the factors are uniformly comparable to one.
The positive mass lies in \([b^{-2},k]\), giving (2) by nonnegative integration.
At \(q=1\) the positive logarithm contributes at most \(k\log b\), so the test transfers both individual finiteness and uniform bounds at fixed budgets and scale, also on restricted classes and templates.
The zero matrix has omitted logarithm zero.
These equivalences leave the actual lower-bound decisions in the [contract](../../tasks/Yin_T_A0006_v2.md#contract) outside this finding.

The integrand of \(F_n/n\) is bounded by one and tends to zero.
An upper growth exponent below \(1/2\) makes the order-one logarithmic series converge.
In [C1847 (1)](../../claims/Yin_C_A1847_v1.md#statement) a positive integer \(\beta>q\) and even parameter \(2\) are admissible with \(j=l=0\).
Injectivity excludes a kernel atom and \(q<2+\beta\) ensures finiteness of the moment.
Subtracting the two tail asymptotics at \((1-\epsilon)\log n\) and \(\log n\) gives the displayed positive leading constant for each fixed \(0<\epsilon<1\).
The resulting lower exponent is at least \((1-\epsilon)/2\) for every such \(\epsilon\), proving the full limit on the same group with a scalar allowed to depend on \(q\).

I checked [Naz93, Russian edition, Theorem III, printed p. 5, PDF p. 3](../../literature/pdf/Naz93.pdf#page=3) directly.
It states the unweighted restriction estimate for positive-measure subsets of the circle with bounded multiplicities of nonzero spectral differences.
For signed distinct powers the two-adic order fixes the smaller exponent and the signs and ordering leave only finitely many choices uniformly in the difference.
Pairs involving zero or equal magnitudes add bounded multiplicity.
This confirms the attribution only.
The proof of (5) is local and I did not review Nazarov's proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A3081_v1.md#statement) | All hypotheses, real map constraints, uniform comparisons, moment tests and growth conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A3081_v1.md#argument) | Entire proof, including applicability of the specified earlier results and the separate source attribution. |
