---
author: Yin
---
# Spectral mapping and the divisor of the maximal minors

## Finding

At 2026-12-20T03:38 UTC an independent agent for Yin reviewed the complete [initial C854 v1](../../claims/Yin_C_A0854_v1.md#decision-initial) registered at 2026-12-20T03:35 UTC.
The reviewer took no part in development and received the fixed statement and argument, the [classical test](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope, the necessary dependencies and the applicable rules.
The reviewer formed the findings without access to earlier conclusions on this claim, development discussions or defenses.

**One scope objection prevents acceptance as written.**
The statement includes “arbitrary commuting coefficients” among the cases with scalar factorial laws.
Pairwise commutation of the original entries does not imply this.
Take the one-by-one polynomial \(tI-se_{12}\) over \(M_2(\mathbb C)\) with normalized trace.
Its two coefficients commute.
Their real and imaginary parts generate the full matrix algebra, since they give \(e_{12}\), its adjoint and hence both diagonal matrix units.
The law is already factorial, so [C849](../../claims/Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law) gives a point mass at a law of size two.
Even the moment of \([e_{12},e_{12}^*]^*[e_{12},e_{12}^*]\) is one, whereas every scalar law gives zero.
The scalar conclusion holds for commuting real and imaginary coordinates of all entries, equivalently for entries generating an abelian star algebra.
The distinction affects the scope of the asserted example.
It does not impair (1)–(3) under their stated parameter, resolution and matrix-fiber hypotheses.

### Parameter and trace

The smooth positive measures of [C853](../../claims/Yin_C_A0853_v1.md#a-positive-measure-including-infinity) vary weakly continuously for positive scales.
On the compact sphere the fixed-mass space is compact metrizable, so the decreasing intersection of the connected tail closures is connected and consists exactly of sequential limits.
This includes \(Dr=0\).

At a branch of order \(e\), changes of parameter and multiplication by local units act invertibly on each truncation.
The classes of powers modulo \(e\) give \(b_{ek}^{A\circ g}(x)=e b_k^A(g(x))\).
Surjectivity preserves \(\beta\), and the decreasing increments in [C852](../../claims/Yin_C_A0852_v1.md#the-same-count-on-a-whole-domain) are bounded below by \(\beta\), making these orders cofinal for the excess.
For continuous tests the weighted preimage sum is continuous even at critical values by the local power model and compactness.
It has degree \(l\) on the constant test one, so \(g_*g^*\rho=l\rho\).

On \(g_0\ne0\) the Gram matrix including the auxiliary shift acquires the factor \(|g_0|^{2D}\).
The correction subtracts \(\beta D\log|g_0|\) from \(nD\log|g_0|\), leaving a harmonic term.
The other chart gives the same pullback, with the squared complex derivative as area Jacobian off the finite branch locus.
The ratio of shifts is bounded above and away from zero.
The derivative of the adjusted potential in \(\log u\) lies in \([0,n/2]\) and tends to zero at maximal rank.
Thus the local \(L^1\) difference vanishes even for a divergent logarithm.
The corresponding distributional comparison extends to weak limits by the common finite mass \(Dlr\).
Continuity of pullback gives the forward limit, and compactness and injectivity give the converse along the very same scale sequence.

For [C849 (2)](../../claims/Yin_C_A0849_v1.md#transport-of-the-data) the marked variables are the bounded real and imaginary parts of the coefficient entries.
Each fixed evaluation and jet is a polynomial matrix in them.
Continuous spectral tests have locally uniform word approximations, and decreasing continuous cutoffs detect kernel mass.
This gives joint measurability and lower semicontinuity of rank, hence a countable dense supremum for the generic rank.
Integrating the rank over a disk of normalized area and using C852 in each fiber and globally proves \(r=\int r_\eta\,d\mu\).
No common set of maximal-rank points for all fibers is needed.
For every fixed \(a\), subtracting the integrated generic nullity at order \(k\) gives the integral of the nonnegative increasing jet excesses, so the limit gives \(J(a)\).
The same subtraction for the regularized potential permits Fubini against Laplacians of compactly supported tests at fixed positive scale.
Smooth tests on charts determine the global kernel and mass at most \(Dn\) permits bounded convergence for arbitrary continuous tests, independently of matrix sizes.
Almost everywhere convergence supplies a measurable limiting kernel by taking a countable sequence of scales.
Every scale sequence then gives that same integral.

### Matrix fibers and the classical examples

At size \(q\) all truncations have finite omitted logarithm and ranks on \(q^{-1}\mathbb Z\), as required by [C852 (4)–(5)](../../claims/Yin_C_A0852_v1.md#the-plateau-test) and C853.
For ordinary maximum rank \(l_0\) the exterior power has rank at most one, so its Hilbert–Schmidt norm equals the product of the largest \(l_0\) singular values.
This gives \(q^{-1}\log\|m\|\) with the correct value at rank losses and zero potential for \(l_0=0\).
The local common power contributes \(v/q\) to the atom by the radial derivative.
Applying \(\Delta=4\partial_z\partial_{\bar z}\) to \((2q)^{-1}\log\|h\|^2\) gives the coefficient \(1/(\pi q)\) in (3) after normalization.
Holomorphic units add harmonic terms and the ordinary chart transition is such a unit on the overlap.
Equality in Cauchy–Schwarz makes all local component ratios constant, equivalent by connectedness to constant projective direction.

Least-order pivots divide the remaining entries as holomorphic germs.
The invertible operations preserve the ideal of maximal minors in both directions and act invertibly on jets.
The diagonal powers contribute \(\sum_i\min(k,v_i)\) ordinary kernel dimensions beyond the \(k(nq-l_0)\) free ones, giving the same atom after division by \(q\), including at infinity.
The singleton mass is jointly Borel by continuous distance cutoffs, so restricting the fiber measures to their atomic points gives a measurable kernel without choosing matrix bases.
Evaluation at each fixed singleton commutes with integration and yields \(J(a)\) by (2).
The interval example averages \(\delta_b\) against the uniform law and indeed has no atoms.

For the square generically invertible fiber the sole maximal minor is the determinant.
The monic pencil has degree \(nq\) after expansion and no root at infinity, giving algebraic multiplicities divided by \(q\) and total mass \(n\).
The spectral probability assertion concerns one normal element at outer width one.
Its real and imaginary parts commute, so the scalar resolution applies.
A reduced denominator nonzero on the compact spectrum permits continuous functional calculus, and [C847](../../claims/Yin_C_A0847_v1.md#support-and-its-limitation) gives the pushforward and full image support by faithfulness.

### Sources and limits

I checked the cited arguments of C853, C852, C849 and C847 at the uses above, including the trace derivative in [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms), the identity-action increment in [C836](../../claims/Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows), the [tracial construction](../../claims/Yin_C_A0844_v1.md#which-germs-occur) and [residue](../../claims/Yin_C_A0844_v1.md#residues-and-normal-variations) of C844, and the [central projection by iteration](../../claims/Yin_C_A0848_v1.md#finite-scale-and-iteration) of C848.
[AP18, p. 52, Theorem 3.1.4](../../literature/pdf/AP18.pdf#page=58) applies in the separable cyclic trace representation of the abelian algebra generated by the finite marking.
[MS17, p. 270](../../literature/pdf/MS17.pdf#page=278) explicitly identifies the Brown measure of a normal operator with its trace spectral measure, in agreement with the width-one calculation.
I checked these source statements and their applicability without re-auditing the source proofs.
I found no missing source input at these uses.
This is a review of the stated classical tests, with the scalar-fiber objection above, and gives no completion verdict on A0009.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0854_v1.md#statement) | All quantifiers and examples, including the failure of unstarred commutation to imply scalar factorial laws. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0854_v1.md#argument) | Whole argument for (1)–(3), both chart and scale changes, integration of jets and measures, normalized multiplicities, normal spectral mapping and all named inputs at use. |
