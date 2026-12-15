---
author: Yin
---

# Perturbation radii for a matrix rational function of one affiliated input

<a id="finding"></a>
## Independent finding

At 2026-12-15T23:38 UTC I independently checked the entire [F0480 v1 candidate of 2026-12-15T23:36 UTC](../../claims/Yin_C_F0480_v1.md#decision-radius-candidate) for Yin.
I worked in a separate Codex context outside proof development.
I formed my initial findings from the candidate, its mathematical inputs, the Task and the applicable rules before consulting reviews of the inputs.
I received no development dialogue, strategy notes or proposer defenses.

The argument proves (1) necessary and sufficient for matched changes, and for a single shift in the stated range.
It also proves the extension to affiliated inputs and the simultaneous choice of slowly decreasing radii.
These conclusions concern the scalar output supplied to the rational function.
They give neither a perturbation of the original Hermitian colors nor a completion of F0012.

### Spectral formulas and logarithms

By the [reviewed division argument](Yin_R_F0481_v1.md#finding), nonscalarity makes every \(p-a\) a unit of the division ring.
Both it and its inverse have finite positive logarithmic parts, so polar decomposition gives integrability of both logarithmic parts of \(p-a\).
The [Brown identity](Yin_R_F0398_v1.md#finding) now gives the finite integral at each \(a\) and excludes every atom of \(\nu\).
This assertion is deterministic.
In the [additive example](Yin_R_F0482_v1.md#finding) the free potential is finite everywhere, which itself precludes a scalar free value.
The allowed modifications retain the joint independence from the additive strict upper entries required for the initial weak limit.
Subsequent changes use only this limit.

I checked the extension of the [single-letter argument](Yin_R_F0467_v1.md#finding).
Factoring a nonzero scalar rational function gives commuting units with integrable logarithms.
The resulting scalar determinant formula applies to the characteristic determinant outside finitely many levels, since evaluation at one regular point bounds the exceptional set by one finite spectrum.
Shears are conjugate to their inverses in the amplified logarithmic class and have determinant one.
The normalized diagonal sum contributes the factor \(1/m\).
The rational entry bounds control positive root logarithms by the integrable logarithms at the finite poles and at infinity.
Thus integration of the signed log determinant gives the potential of the averaged root law, and equality off the exceptional levels gives equal distributional Laplacians.
In particular the reciprocal law follows before using higher powers.
Each realization \(UL^{-1}V\) fits the [fixed-law theorem](Yin_R_F0398_v3.md#finding) with \(D=0,C=-U,Q=L,B=V\).
Even sizes suffice in the auxiliary model to establish finite positive log powers of the Brown laws of \(p\) and every reciprocal, independently of the actual arrays.

Matching costs at most \(h_n\) on tests of Lipschitz constant one.
At a denominator zero the whole generalized eigenspace is killed by the Drazin rule, including for a removable factor.
Elsewhere triangularization gives the root law with weight \(1/(mn)\) per eigenvalue.
The finite discontinuity set is \(\nu\)-null.
The [circular mean](../literature/Den09/Yin_U001.md#mahler-measure) compares the sum of positive root logs to the log maximum of the monic coefficients up to a bounded error.
Dividing by \(m\) and subtracting the pole terms with weights \(d_a/m\) leaves a bounded function continuous off \(D\).
Together with the [bounded centered kernel](../../claims/Yin_C_F0393_v1.md#kernel), this gives all claimed disk error modes.
The negative parts of the individual log excesses vanish by truncation, excluding cancellation in their positive weighted sum.
The determinant comparison still holds since \(\log^+|z-a|-\log^+|z|\) is bounded continuous.
For general growth, the maximum root modulus is comparable to \(\max_j|e_j|^{1/j}\), giving the exponents \(\kappa_a\).
The radial test supplies necessity, and domination by the resulting finite sum supplies sufficiency on the whole continuous test class on the weak convergence and tail event.
Multiplying errors by success indicators preserves the bounded error estimates without asserting convergence under conditioning on rare successes.

### Clipping and triangularization

Under exact inversion all distances in the changed finite tests are positive.
For each fixed truncation the value at a pole can therefore be set to the truncation level, and clipping the original distances gives that same value near the pole for all sufficiently large sizes on each convergent path.
Bounded convergence supplies every positive error moment for the truncated means.
Subtracting them leaves the difference of the two excess integrals, of which the deterministic one decreases to zero.
Integer truncations suffice pathwise.
Splitting a deviation threshold in probability and using \((s+t)^r\le 2^{\max(r-1,0)}(s^r+t^r)\) for nonnegative errors prove both implications also for the other modes.

The distance bound \(|y_i-a|\le 2\max(|z_i-a|,h_n)\) bounds the clipped test by \(C(1+g_a(|y_i-a|))\).
The additive error of at most one in modulus gives two-sided domination at infinity.
Both comparisons transfer excesses by increasing the truncation threshold by a fixed factor.
This argument permits sample-dependent measurable radii and needs no independence between a radius and a matrix.

Capping the radius at \(c\) changes each clipped mean by at most \(g_a(c)\mathbf1_{\{h_n>c\}}\).
The disjoint small disks make each radial replacement unambiguous and keep it away from all other zeros.
Other replacements can affect the same pole test only at bounded values.
The ordering of roots is Borel by sorting on the strata with fixed real-part multiplicities.
Finite pivot choices and ordered orthogonal projections then give Borel eigenvectors and unitary completions at each compression, including repeated roots.
The perturbation in that basis is diagonal with norm at most \(h_n\).
Its relative rank is bounded eventually by the original mass of any fixed closed neighborhood of \(D\), whose limiting upper bound tends to zero as the neighborhood shrinks.
This also covers redundant factors, and empty \(D\) requires no change.
The matching restriction matters even for a two-dimensional nilpotent Jordan block, where inserting \(h\in(0,1)\) in the lower left corner moves both roots by \(\sqrt h\).

### One common shift

Fixing the matrix and radius, the rescaled disk of possible displacements for each near point lies in the disk of radius three.
The singular part of its integral is controlled by \(\int_0^1 du/[u(1+\log(1/u))^2]=1\).
The sum of the nonempty group averages has mean at most \(C|D|\), so a set of positive area satisfies the strict bound \(2C(1+|D|)\) on the sum.
Removing the finitely many forbidden shifts leaves a point with an open neighborhood of success.
The first successful trial in the dense list is measurable even if every group is empty.
The auxiliary area average makes a deterministic selection possible for each sample and introduces no conditioning hypothesis on the matrix law.

The ratio \(u^{-\gamma}/H(u)\) is bounded as \(u\downarrow0\) for every \(\gamma<2\) in the claim, as is each log power divided by \(H(u)\).
The latter comparison uses \(\log^+(1/(hu))\le\log(1/h)+\log^+(1/u)\).
Since \(g_a(h)\le C_a(1+g_a(2h))\), averaging (2) over the full list bounds the new near contribution by a constant times \((1+g_a(2h))\#I_a/n\).
Writing \(f_n=\#I_a/n\) and \(J_{ni}\) for the original test clipped at the capped radius, the critical estimate is
\[
  (1+g_a(2h)) f_n
   \le (1+M) f_n+\frac1n\sum_i(J_{ni}-M)^+ .
\]
The first term tends to zero for fixed \(M\) by the closed neighborhood bound and \(0\le f_n\le1\).
The second vanishes in the iterated limit in the chosen mode.
This controls the entire near contribution, while outside the group the distance loses at most a factor of two.
The selection uses no exponent, test or mode.
The comparison with \(H\) does not supply the endpoint \(\gamma=2\), and the claim asserts no single-shift criterion there.

### Deterministic radii and source scope

There are only finitely many relevant centers.
At each, the integrable positive powers admit a countable cofinal list including an attained maximum, or the list is empty.
For fixed \(k\) all the clipped functions on the finite initial list are bounded continuous.
Almost sure convergence makes the probability of any later deviation decrease to zero as the start increases, and bounded convergence controls the finitely many moment conditions uniformly beyond a sufficiently late start.
Summability works without independence across sizes.
Monotone convergence of the targets, domination by larger listed powers plus one, and comparison with larger integer moments give the full assertion, including a common almost sure event.
No rate uniform over laws or couplings is required and the infinity test is unaffected.

I found no unresolved source issue in the new steps.
I used the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms), the recorded statement check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, and the earlier findings above at their indicated interfaces.
I did not re-audit the external proofs or the full predecessor chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Affiliated input](../../claims/Yin_C_F0480_v1.md#statement) | All input hypotheses, Drazin evaluation, spectral and growth assertions, modes and quantifiers. |
| [Finding](#finding) | [Free target](../../claims/Yin_C_F0480_v1.md#proof) | Entire transfer proof including reciprocal laws, log powers and weak matching. |
| [Finding](#finding) | [Radius test](../../claims/Yin_C_F0480_v1.md#radius) | Both equivalences, common rules, existence of radii and limits of the matching requirement. |
| [Finding](#finding) | [Comparison of tails](../../claims/Yin_C_F0480_v1.md#tails) | Full necessity and diagonal sufficiency, all modes, measurability, norm and rank. |
| [Finding](#finding) | [Complex shift](../../claims/Yin_C_F0480_v1.md#shift) | Area estimate, measurable choice, common domination and both distance ranges. |
| [Finding](#finding) | [Deterministic radii](../../claims/Yin_C_F0480_v1.md#slow) | Simultaneous diagonal choice, finite targets, endpoints and absolute moments. |
| [Finding](#finding) | [Nested expressions](../../claims/Yin_C_F0477_v1.md#statement) | Allowed input and free affine realization. |
| [Finding](#finding) | [Additive example](../../claims/Yin_C_F0478_v1.md#statement) | Nonscalarity, joint independence, allowed modifications and almost sure weak limit. |
| [Finding](#finding) | [Single letter](../../claims/Yin_C_F0463_v1.md#statement) | Rational conventions, zero eigenspaces, normalized finite and free laws. |
| [Finding](#finding) | [Pole orders](../../claims/Yin_C_F0463_v1.md#offset) | Log correction, determinant comparison, modes and success restrictions. |
| [Finding](#finding) | [Growth tests](../../claims/Yin_C_F0463_v1.md#growth) | Test classes, target finiteness, common event and scalar criteria. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Scope of the potential and unbounded test questions only. |
| [Finding](#finding) | [Division](../../claims/Yin_C_F0477_v1.md#proof) | Nonzero scalar inverses, affine realization and positive logarithms. |
| [Finding](#finding) | [Affiliated identities](../../claims/Yin_C_F0394_v1.md#proof) | Logarithmic algebra, multiplicativity, normalized traces and Brown representation. |
| [Finding](#finding) | [Spectral formulas](../../claims/Yin_C_F0463_v1.md#proof) | Applicability of elimination, Laplacians and finite generalized eigenspaces. |
| [Finding](#finding) | [Auxiliary fixed laws](../../claims/Yin_C_F0394_v3.md#statement) | Finite free log powers with injective affine denominator. |
| [Finding](#finding) | [Scalar correction](../../claims/Yin_C_F0463_v1.md#correction) | Log comparison, bounded errors and absence of cancellation. |
| [Finding](#finding) | [Root bounds](../../claims/Yin_C_F0463_v1.md#tests) | Root exponents, both growth comparisons and mode transfer. |
