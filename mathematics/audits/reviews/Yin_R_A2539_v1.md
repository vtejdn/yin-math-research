---
author: Yin
---
# Integral column tests with group translations and a central polynomial variable

## Finding

At 2026-12-30T14:48 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2560 v1](../../claims/Yin_C_A2560_v1.md#statement).
The agent had no part in developing the proof and received the fixed mathematics, the relevant dependency passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without prior findings or development discussions.
The argument establishes the stated separation, including both energies and the simultaneous quantifiers over groups, sizes and integral trials.

### Construction and arithmetic

In the angular moment of degree \(n\), the two extreme Laurent terms each contribute \(b^n/2\) against \(\cos(n\theta)\).
All higher frequencies disappear.
Thus each rounding error costs at most \(n/(2b^n)\) in density, independently of earlier choices.
The prescribed prefix has a triangular system with the same diagonal and solution tending to zero at fixed length as \((\delta,\rho)\to(0,0)\).
The two budgets of \(1/8\), together with \(\rho\le1/4\), preserve the density bounds and hence full support.
Both parts of the law are atomless.
The cyclic target has the required divisor sums by [C1894 (5)](../../claims/Yin_C_A1894_v1.md#a-trace-restriction-from-torsion-freeness).
In the converse use of primitive cycles, torsion-freeness eliminates every repetition with nonidentity group product.
For a remaining cycle of length \(d\) and product \(\beta X^j\), \(j>0\), the exponent of \(1-\beta^l u^{dl}\) is the integer sum in C2560 over \(i/\gcd(i,j)=l\).
Each such \(i\) divides \(jl\), so the sum and each coefficient calculation are finite.
For \(j=0\) the factor is \(1-\beta u^d\).
Independence reduces each mixed moment to scalar moments through its total degree.

For the [integer realization](../../claims/Yin_C_A1894_v1.md#simultaneous-realization-in-standard-integer-coordinates), rounding lower coefficients preserves the two leading frequencies, giving squared distance at least \(r_n^2\) even after projection.
The successive pairing corrections obey \(D_{\mathrm{next}}\le25D+\sqrt{40i}\) and preserve all earlier pairings by the block support.
Starting at \(10n\) this gives the claimed \(r_n/100\) bound.
The remaining squared norm is integral and exceeds the cost of the reserved powers.
It is at most \(9\cdot4^{h_n}<4^{h_n+2}\), so the reserved and additional entries fit since \(h_n-2+3(h_n+2)=4(h_n+1)\).
The unit minor survives on each finite prefix, and distinct group labels are orthogonal with translations permuting the copies.

### Uniform analytic estimates

The joint squared norm of any nonzero integral matrix polynomial of degree \(m\) is at least \(b^{2m}/2\) by angular Parseval.
For \(C\) the size and norm bounds therefore permit interpolation on the common interval, with uniform operator bounds on the coefficients.
Their summed squared group coefficients control the absolute sums by integrality.
For \(T\), the inequalities \(A^2\le cA\) and \(c\ge1\) give (5) in their respective cases, so only the degree of the measured product enters the small-circle estimate.
The weighted coefficient cost dominates the operator norm since \(X\le R\).

[C22](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) gives simultaneous maximal rank off a countable set for each finite list of polynomial matrices.
Integration against any of the atomless laws preserves this rank, including for complex coefficients.
It gives full generic rank for the injective \(A\).
For arbitrary \(B\), choosing a common generic real point gives equality of the generic ranks of \(BB^\#\) and \(B^\#\).
Faithfulness and kernel inclusion then force equality of their kernels at common generic complex points.
Thus the kernel of the block matrix lies in the second coordinate space even for singular \(B\), which gives the required compression inequality.
If \(T=0\), the same inclusion forces \(z=0\) almost everywhere.

The [potential in C852](../../claims/Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve) uses precisely the generic nullity subtraction required here.
The [cyclic extension in C1515](../../claims/Yin_C_A1515_v1.md#integrality-of-the-sections) applies to the integral polynomial \(C\) on the unit circle.
The clipped logarithm with value zero on the kernel integrates fiberwise, and the exceptional parameters have zero angular measure.
Monotone convergence on the negative part gives the nonnegative mean, so \(\ell\) cannot be identically \(-\infty\).
The uniform upper bound and submean inequality at a point with \(\ell\ge-1\) control the area integral of \(\ell^-\) on every required disk.
For the interval substitution, \(l\le R/4\) makes the Jacobian on the chosen annulus bounded below uniformly and its image lies in a fixed disk.
This gives a controlled outer mean just as for translated circles.
Convexity in log radius bounds each inward loss by \(2hd\) times the log radius ratio, using the growth at infinity.
The [decreasing regularizations](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) justify passage through both types of means.
The uniform interval density divided by the arcsine density is at most \(\pi/2\).

On the initial support the polar identification gives the product \(|C|(p+pyy^*p)|C|\).
Bounded multiplicativity with the corner trace rescaled to the summed trace yields the stated identity even when the determinant vanishes.
The middle logarithm is finite, and moving it to the input uses the equality of positive singular distributions.
Replacing \(CC^*\) by \(C_0^2q\) costs at most \(4h\log C_0\) after factoring out the scalar.
Jensen on the remaining \(r\) coordinates gives (6) with the divisor \(r\).
The zero corner contributes zero.

For \(s=(m+1)^{-2}\), the root inequality holds also at a double endpoint root and bounds every Laurent power of order at most \(m\) by an absolute constant.
Parseval and Cauchy–Schwarz thus cost only \(O(m+1)\) in squared norm.
The stacked matrix has full input rank and potential \(V/2\), so the submean inequality gives the pointwise logarithmic loss.
Using this on mass \(\rho\) and Jensen on the other mass preserves the leading coefficient \(r\) since \(1-\rho\ge3/4\).
Together with the direct interval integration this gives (4), also for norm energy by monotonicity.

### Quantifiers, examples and source scope

The thresholds are chosen before the laws and independently of \(h,c,\Gamma\).
Increasing \(N_j\) for the moment prefix preserves both error restrictions and \(\rho_j\log N_j=j\).
For \(E\le E_j\) the weighted minimum in (4) is at most one, and for \(E>E_j\) the bound is \(j\le\sqrt{\psi(E)}\) by monotonicity.
For any constant \(K=K(h,c)\), \(K\sqrt{\psi(E)}\le\psi(E)+K^2/4\), so no dependence on the rate of growth enters the additive constant.
The short interval alone gives \(\tau\log X\le-j+O(1)\), with bounded inverse separately for every law.
For the distinct fixed-mass example, \(R^{N-1}\) clears all denominators and \(X\ge2b\) on mass at least \(1/4\), giving energy comparable to \(R^{2N}\) for either convention.
On the short interval the geometric sum is at least \(N(1-2/R)\), so the uniform component of mass \(1/4\) contributes the extra \(\tfrac12\log N\) up to a bounded loss.
For a fixed logarithmic error and \(r=1\), the additive constant is absorbed using \(\log(2+E)\ge\log 2\), as required for the comparison with [C2558 (5)](../../claims/Yin_C_A2558_v1.md#the-energy-of-an-integral-column).

The cited inputs suffice at their stated scopes.
For the free group example [C393](../../claims/Yin_C_A0393_v1.md#statement) with trivial acting group and one site gives integer ranks and soficity, and [C2535](../../claims/Yin_C_A2535_v1.md#conclusions) gives the determinant sign.
The required multiplicativity is the bounded theorem identified in [HS07 U001](../literature/HS07/Yin_U001.md#source-and-inspected-scope) and applied in its [bounded factorization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization).
This checks the direct applications without a new audit of the source proofs or the full upstream chains.
The leading coefficient of \(U^*U\) excludes polynomial unitaries of positive degree, and an integral constant unitary has exactly one signed group coefficient by its squared trace norm.
Consequently their additive span misses \(X\), so this model leaves the group-ring questions of the contract unresolved.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2560_v1.md#statement) | Entire statement, both tests and energies, simultaneous quantifiers, arithmetic properties, examples and limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2560_v1.md#argument) | Whole proof including the direct dependency applications, uniform estimates, fixed-mass lower example and choice of laws. |
