---
author: Yin
---
# Conditional disagreement and the trace norm for invariant determinantal couplings

## Finding

At 2026-12-24T11:13 UTC I found the full statement and argument of [C1638 v1](../../claims/Yin_C_A1638_v1.md#decision-initial) mathematically sound, including the finite radius assertion with additive error and the sharp coefficient in the exact bound.
I reviewed the proposal independently for Yin in an isolated context, without participating in its development.
I first read the proposal through its initial decision, then checked the invoked mathematical inputs and the cited comparison with Lyons and Thom.
I had no proposer discussion, defense or earlier review conclusions.
For [C1637 v1](../../claims/Yin_C_A1637_v1.md#decision-initial) I inspected the stabilization argument through its initial submission, without relying on any later assessment.
The finding concerns this coupling theorem and its interfaces, without assessing Task completion.

**Finite evolution.**
Compression retains the common spectral margins.
At a fixed finite set \(F\), only finitely many columns meet it, including possible columns with center outside \(F\).
Their signed outer products sum to \(D_{FF}\) and their squared entries at \(y\in F\) sum to \(H_{yy}\).
The pattern determinants of C1631 have linear differentials, so both identities in (4) follow from C1636 even when blocks overlap or are cut.
The finite rate bound is uniform because the vector norms, block sizes and number of blocks through each site are bounded.
Conditionally on the background, insertion of a marked point leaves its past unchanged.
Integrating over the mark gives the rate, with the clock intensity canceled by the mark density.
The finite forward equation has a unique solution by iterating its integral equation with bounded coefficients.
Consequently the expected flip count is the integral of the constant \(H_{yy}\), which bounds the probability of an odd number of flips.

**Boundary and radius.**
For an intact block the comparison in C1636 controls changes by the single inverse at the reference field.
If a block site is missing, its indicator in (5) with sufficiently large \(C_0\) bounds the entire rate difference for that block.
Right multiplication of \(K_t-N\) by \(1-2N\) gives \(\tfrac12\,1\) plus an operator of norm at most \(1/2-\delta\).
The first \(j\) terms of the resulting inverse series, with the diagonal sign restored, have propagation less than \(j\) for \(j\ge1\).
The norm of the remainder bounds both the row and column square tails after squaring.
For a term indexed by \(b\) in a block through \(y\), \(d(y,u)\ge j\) implies \(d(b,u)\ge j-1\).
Summing first at fixed \(y\), or first at fixed \(u\) and counting the bounded multiplicity of each \(b\), proves both exponential estimates without a volume growth factor.
The bounds hold for every reference configuration, also across disconnected components.

In C1637 the allowed histories on a ball restrict to those on smaller balls.
At an inserted mark the past therefore gives one interval containing every possible first discrepancy, even if the exterior choices vary at each step.
Translating the second site to a root in the expected layer sum puts the discrepancy indicator at that root and leaves a column sum bounded by \(Ce^{-cj}\).
Weighting by \(e^{cR/2}\) for \(R\le L\) makes the resulting integral inequality summable uniformly in the auxiliary range \(L\).
Taking \(L=R\) controls disagreement between any two permitted histories and hence gives the asserted local determination and exponential tail.
This applies to the jointly stationary initial sample and independent clocks.
Along an exhaustion, stabilization and bounded convergence against background indicators transfer the finite endpoint marginals and the disagreement inequality simultaneously at all sites.

**Cost and limit.**
The two polynomial squares approximate the positive and negative parts on the entire required spectral interval.
The difference of the two correction squares is exactly \(R\), while their sum is at most \(\rho\,1\) even at the extremes of its spectrum.
Thus the total excess is at most \(2\rho<\epsilon\) with the original affine derivative unchanged.
All four polynomials have uniformly bounded norms and fixed finite displacement sets for the chosen accuracy.

The approximation in C1625 applied to \(2K-1\) and \(2L-1\) uses only the original background.
Symmetrization preserves convergence in trace square norm, and the stated rescaling gives a margin of at least \(1/(2(j+2))\).
Cyclicity bounds multiplication on either side by the operator norm, so polynomial approximation also gives trace square convergence of the absolute differences.
Stationarity transfers the resulting mean square bounds at the roots to fixed entries everywhere.
The finite marginal determinants then converge in mean.
For the joint cylinders a common weak subsequence exists in the separable span of their conditional probabilities, with weak convergence in the ambient space by orthogonal projection.
Translations act unitarily there, so covariance passes to the limit.
Testing against background indicators preserves consistency, nonnegativity and the diagonal upper bounds, with a single exceptional null set by countability.
The successive sampling argument of C1631 applies to the four possible bit pairs and gives a stationary extension.
No radius bound uniform in the approximations is required or asserted.

For \(K\le L\), the conditional expected disagreement minus the diagonal of \(L-K\) equals twice the conditional probability of \((X_y,Y_y)=(1,0)\).
This proves the claimed monotonicity and equality, including coincident kernels.
For \(K=a\,1,\ L=b\,1\) with \(0\le a<b\le1\), the marginal means alone force cost at least \(n(b-a)\), the exact trace cost.

**Source comparison.**
I checked [Lyons and Thom, arXiv v2](../literature/LT16/readme.md#yin), equation (1) on p. 4, the actions and traces on pp. 8–9, Theorem 5.1 on p. 17, the definition of \(\bar d\) on p. 23 and the question following Lemma 7.8 on p. 25.
Inversion of the group coordinate takes their left translations to right translations by inverses, fixes the identity and preserves inclusion determinants after relabeling.
For the directed labels in Lemma 3.4 the trace is the sum over labels, matching the sum over orbit representatives in \(\bar d\).
With deterministic kernels, (2) therefore gives the queried coefficient one for \(R(\Gamma)\) and the corresponding matrix version, without commutativity.
The ordered case gives an invariant monotone joining without asserting the sofic approximation property in Theorem 5.1.
The cited comparison is supported at this scope.
I used the paper for this comparison only and did not audit its proof or investigate priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1638 statement](../../claims/Yin_C_A1638_v1.md#statement) | Conditional and summed bounds, order, sharpness and the approximate equivariant construction for kernels with finite propagation and margins. |
| [Finding](#finding) | [C1638 argument](../../claims/Yin_C_A1638_v1.md#argument) | Entire finite evolution, boundary comparison, signed decomposition, stationary limit, equality cases and scalar example. |
| [Finding](#finding) | [C1631 finite probabilities](../../claims/Yin_C_A1631_v1.md#finite-probabilities) | Pattern determinants, restrictions, sampling and covariance. |
| [Finding](#finding) | [C1636 rates](../../claims/Yin_C_A1636_v1.md#statement) | Signed derivative, mean flip rates, uniform bounds and comparison (2) with a single reference configuration. |
| [Finding](#finding) | [C1636 conditioning](../../claims/Yin_C_A1636_v1.md#conditioning-and-its-bounds) | Inverse expansion and its use in the comparison of changed or omitted observations. |
| [Finding](#finding) | [C1637 statement](../../claims/Yin_C_A1637_v1.md#statement) | Applicability of the uniform comparison and tail hypotheses and the simultaneous local determination conclusion. |
| [Finding](#finding) | [C1637 argument](../../claims/Yin_C_A1637_v1.md#argument) | Mark integration, permitted histories, layer sums, stabilization and tail estimate as used for the coupling. |
| [Finding](#finding) | [C1625 approximation](../../claims/Yin_C_A1625_v1.md#removing-the-propagation-bound) | Bounded finite propagation approximation and multiplication in trace square norm. |
| [Finding](#finding) | [Lyons and Thom](../literature/LT16/readme.md#yin) | arXiv v2, pp. 4, 8–9, 17, 23 and 25, for the comparison and its normalization. |
