---
author: Yin
---

# Independent review of polynomial and rational tests for joint laws

## Finding

At 2026-12-20T13:46 UTC an isolated review agent for Yin checked the complete [statement](../../claims/Yin_C_A0954_v1.md#statement) and [argument](../../claims/Yin_C_A0954_v1.md#argument) of the [initial version](../../claims/Yin_C_A0954_v1.md#decision-initial) registered at 2026-12-20T13:41 UTC.
I had no role in developing the proof.
I received the fixed claim, its required inputs, the applicable rules and the assignment, with [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed the initial finding without proposer discussion, defenses or prior findings on this claim.

**Mathematical finding.**
The argument establishes both hull equivalences, the simultaneous disk approximation for arbitrary compact \(E\supseteq K\), rigidity and the bounded commuting tuple application.
The conclusion for weak limits is necessary.
It gives no general realization of an ordered pair by matrices and makes no completion claim for A0009.

### Supports and logarithms

Testing \(p-\zeta\) gives the comparison at every center for the two compactly supported image laws.
For each \(b>\max_K|p|\), [the circular mean in C949](../../claims/Yin_C_A0949_v1.md#disk-averages-polygons-and-the-inverse-implication) makes the mean of the larger potential minus the smaller one equal to \(-\int\log^+(|p|/b)\,d\lambda\).
The positive part of the logarithmic kernel is bounded on these compact sets and its circular mean is bounded below by \(\log b\), so the exchange of integrals is valid even with atoms.
The mean must vanish, including for every \(b>0\) when the maximum on \(K\) is zero.
An open set where the bound fails has zero mass for each fixed polynomial, so no support point can violate any of the bounds.
This avoids intersecting uncountably many sets of full measure.

For a polynomial vector \(P\) without a common zero on the hull, the law of the random linear combination at \(z\) is that of \(\|P(z)\|_2 Z\) with \(Z\) standard circular Gaussian.
The absolute log moment is bounded uniformly by \(\sup_{\widehat K}|\log\|P\|_2|+\mathbb E|\log|Z||<\infty\), using integrability of \(r|\log r|\) at zero and the Gaussian tail.
Fubini therefore handles exceptional coefficients for which the combination has zeros on the support.
For the list of \(N\)-th powers of \(m\) entries the scaled log norm exceeds the log maximum by at most \((\log m)/(2N)\).
Conversely clipping the scalar logarithm from below and then removing the clipping uses a common upper bound on the supports, including for an identically zero numerator.

### Approximation on balls and the rational graph

I checked [DK01, arXiv v3, Theorem 4.2 (1), pp. 19–20](../../literature/pdf/DK01--arxiv-v3.pdf#page=19), including the submean estimate and the point extension step.
On a bounded pseudoconvex ball the stated weight \(e^{-2m\phi}\) gives \(\log\|\mathrm{ev}_z\|/m\), with the factor \(1/(2m)\) on the logarithm of the squared norm.
For large \(m\), \(m^{-1/2}\) is below the uniform distance from the smaller closed ball to the boundary.
The upper error is at most \(\omega_\phi(m^{-1/2})+m^{-1}\log(C_2 m^{d/2})\) and the lower error is at most \(C_1/m\).
This use requires neither estimates on general open sets nor uniform convergence of a basis series up to the boundary.
Strict lower approximations by individual unit functions persist on open sets, while the upper bound applies to each of them.
Compactness gives a finite list with a positive minimum of its maximum modulus for fixed \(m\).
On nested balls about zero a common Cauchy circle of radius greater than one in the dilation variable gives uniform polynomial approximation, so sufficiently accurate approximation preserves that positivity and the log estimate.

Scaling the separating polynomials gives uniform strict inequalities for their finite maximum on the hull and on the compact boundary of \(W\).
The outer function agrees with the pasted maximum on a collar of that boundary and the original test agrees with it near the hull.
Thus the global function used on the ball has the required continuity and plurisubharmonicity.

In (3) the support assumption on \(K_r\) ensures that each allowed denominator is nonzero near both supports.
Each polynomial on the inverse graph pulls back to an allowed quotient by clearing a product of powers of these denominators.
On the polynomial hull of the graph the identities \(w_i q_i(z)=1\) and coordinate bounds force \(|q_i(z)|\ge\min_K|q_i|\).
Together with \(z\in\widehat K\), the finite cover excludes every \(z\notin O\).
The lifted test is therefore defined on a neighborhood of the entire enlarged hull, also for the empty list.

### Both endpoint measures

Separation in finitely many weak coordinates acts on the convex hull of pairs, giving one linear cost with independent functions \(f,g\) and common mixture weights.
Shrinking the argument preserves the center and converges uniformly on the closed disk.
Taylor approximation of the shrunk disk also preserves the center and stays in \(O\) by the compact image margin.
I checked the disk convention and [DF12, arXiv v4, Theorem 1.1, pp. 1–2](../../literature/pdf/DF12--arxiv-v4.pdf#page=1).
Each disk has connected closed image and hence lies in one component.
Each component is a connected complex manifold, reduced, paracompact, irreducible and locally irreducible.
The continuous bounded cost and the constant disks give \(\inf g\le v\le g\), excluding the infinite alternative.

On a common smaller neighborhood of \(E\), convolutions with smooth radial probability densities of sufficiently small support are plurisubharmonic by the disk inequality for translates.
Circular submeans averaged over directions give the lower bound \(v(x)\), and upper semicontinuity gives the matching upper limit.
Bounded convergence thus transfers the order to \(v\).
The infimum in (5) is bounded above by
\[
  \int(f+v)\,d\lambda
  \le \int f\,d\lambda+\int v\,d\mu
  \le \int f\,d\lambda+\int g\,d\mu ,
\]
contradicting strict separation.
Rational approximation in the finite probability simplex perturbs both coordinates arbitrarily little.
One may intersect each prescribed neighborhood with the \(1/n\) neighborhood of \(E\) and approximate the first \(n\) tests of a dense family on a common compact set.
In the converse the images eventually lie in every fixed neighborhood of \(E\), so the limits are supported on \(E\) and the disk inequalities pass to the limits on a compact neighborhood in the test domain.
The identity complex Hessian of \(\sum_i|z_i|^2\) dominates either sufficiently small signed perturbation by a smooth compactly supported test.
Equality of the indicated moments therefore gives equality on a determining class.

### Commuting tuples and source coverage

I checked [CDSZ20, arXiv v3, Theorem 11.5 (67), pp. 50–52](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=50) with the trace convention on p. 4 and the Arens calculus on pp. 48–49.
Polynomials are entire and the homomorphism sends them to ordinary polynomial evaluations in the generated algebra, as required by [C869](../../claims/Yin_C_A0869_v1.md#a-measure-with-values-in-the-affiliated-algebra).
I also checked the [graph argument](../literature/CDSZ20/Yin_U001.md#domain-of-the-displayed-division-in-lemma-111) against Theorem 6.6 on pp. 23–24 and Proposition 8.6 on pp. 37–38.
The rectangle projections identify the tuple marginal of \((T,p(T))\), and character evaluation forces the last coordinate to equal \(p\) of the first coordinates on the support.
The domain issue in the substitution on p. 48 does not affect polynomial maps.

For each coordinate [C944](../../claims/Yin_C_A0944_v1.md#the-two-classical-limits) gives the norm disk by taking \(s\downarrow0\) in the bound \(\|T_i\|+\sqrt s\).
Thus all joint laws lie in a fixed compact polydisk.
For each fixed \(p\), polynomial substitution gives bounded norms and convergence of all star moments, hence of the second trace moment and of every translated singular law by compact interval approximation.
The continuous pushforward of the given weakly converging subsequence converges to \(p_*\lambda\) without any further selection.
The [scalar inequality in C947](../../claims/Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero) applies everywhere, including at a potential of minus infinity by its shrinking disk argument.
Compactness and the rigidity above give the asserted equivalence for the sums of coordinate moments in both directions.

For matrices the invariant eigenspace and quotient recursion gives a common triangular flag.
With normalized trace the scalar log determinant is \(n^{-1}\log|\det(T-zI)|\), so [HS07, Theorem 2.7, pp. 7–8](../../literature/pdf/HS07--author.pdf#page=8) identifies the Brown law with the diagonal list counted with multiplicity.
Expanding the mixed moments of every complex linear form in its coefficients and their conjugates recovers every mixed coordinate moment, since these variables are an invertible linear change of real and imaginary parts over \(\mathbb C\).
Polynomial approximation on the common compact support determines the law and gives independence of the flag.

**Source finding.**
The cited inputs suffice at the indicated scopes.
I accept the external theorems at statement and applicability depth with the additional checks described above.
I did not re-audit the point extension theorem, the Poletsky–Rosay gluing proof, the construction of joint projections or the original Brown existence theorem.
The fixed project results were checked at the steps used here, without a new full review of their other conclusions.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0954_v1.md#statement) | Both hulls and support hypotheses, all compact test sets, simultaneous weak approximation with rational weights, rigidity, commuting tuples and matrices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0954_v1.md#argument) | Whole argument from scalar logarithms through the inverse graph and disk separation to spectral mapping and the common subsequence. |
| [Finding](#finding) | [C949](../../claims/Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Bounding disk from circular means of image potentials. |
| [Finding](#finding) | [DK01](../literature/DK01/readme.md#yin) | Theorem 4.2 (1) on an intermediate ball with continuous plurisubharmonic exponent. |
| [Finding](#finding) | [DF12](../literature/DF12/readme.md#yin) | Theorem 1.1 for bounded continuous disk costs on each component. |
| [Finding](#finding) | [CDSZ20](../literature/CDSZ20/Yin_U002.md#scope-of-the-comparison) | Theorem 11.5 (67) for polynomial maps and the marginal and graph justification. |
| [Finding](#finding) | [C869](../../claims/Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Domain of the holomorphic calculus for the bounded tuple. |
| [Finding](#finding) | [C947](../../claims/Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Scalar potential order along the fixed subsequence under bounded star moment convergence. |
| [Finding](#finding) | [C944](../../claims/Yin_C_A0944_v1.md#the-two-classical-limits) | Support of each bounded coordinate law at zero scale. |
