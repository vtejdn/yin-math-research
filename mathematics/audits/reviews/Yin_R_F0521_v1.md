---
author: Yin
---

# Almost-sure Brown convergence with one sparse directional component per noisy block

## Finding

At 2026-12-16T03:01 UTC I independently checked the entire [F0517 v1 candidate](../../claims/Yin_C_F0517_v1.md#decision-sparse-candidate) of 2026-12-16T02:57 UTC for Yin, including the added MS17 citation.
I worked in an isolated Codex context outside proof development, with the fixed mathematics, necessary inputs, Task scope and applicable rules.
I formed the findings before consulting earlier reviews of the inputs and received no development dialogue or proposer defenses.
The proof establishes the conclusions for each fixed realization and coupling under the direction hypotheses, with each deterministic positive noise sequence considered separately.

### From block determinants to weak limits

Free injectivity supplies a finite weighted denominator logarithm and generic Hermitian witnesses in every sufficiently large size by F0418 v6.
One witness suffices for the strict flag independently of the laws of the actual arrays.
On \(P_n\ne0\) the triangular factorization over the field forces every diagonal determinant to be nonzero there.
The two basis changes contribute the same log per site to the free and finite identities, and a block without noise contributes exactly its free value.

For each noisy block F0516 (3) applies on those sizes with \(a_n=o(n)\), since its cutoff is fixed.
Its scalar is common to all levels and sheets.
Intersecting finitely many probability-one events permits different active colors and component laws across blocks, even when blocks use the same entries.
The sheet maximum controls the error on the common extension after interchanging the site and channel tensor factors as needed.
Subtracting the free identity leaves these scalars and the weighted free denominator log, taken as zero for an absent denominator.

For actual leading coefficient \(A_n\) and degree \(d_n\le mn\),
\[
 \frac1n\log|P_n(z)|=\frac1n\log|A_n|+mU_{\nu_n}(z),
 \qquad \nu_n(\mathbb C)=\frac{d_n}{mn}.
\]
This includes \(d_n=0\).
The difference \(V_{\nu_n}-V_\mu\) thus equals a scalar plus a local \(L^1\) error tending to zero.
Pairing with \(\Delta\varphi\) for a smooth compactly supported test kills the scalar and gives \(2\pi\int\varphi\,d(\nu_n-\mu)\) with \(\varphi(\infty)=0\).
The finite masses are bounded by one, and compact cutoffs capture arbitrarily close to the full mass of \(\mu\).
This proves spherical weak convergence and rules out persistent mass at infinity.
On exact sizes the degree-\(mn\) coefficient is \((-1)^{mn}\det Q(W)\), and Schur elimination identifies all roots with finite eigenvalues, giving planar weak convergence.

The pathwise statements impose no condition on paths with only finitely many indicated sizes.
For a bounded weak metric, multiplying the error by the exact-event indicator gives a bounded variable tending to zero almost surely.
Arbitrary measurable assignments cost at most a bounded multiple of the failure probability in mean metric error or bounded test errors.
This proves the probability and mean limits when success probabilities tend to one.
Eventual almost-sure success suffices for the pathwise assertion, and no argument divides by a possibly small success probability.

### Two regularizations

For \(0<t_n\le1\), condition on the Gaussian entry and put \(\lambda=(1+t_n^2)^{-1/2}\).
Then \(F(w)=P(\lambda(w+t_nG))\) has degree at most \(2q\) and \(D_\gamma F(w)=\lambda D_\gamma P(\lambda(w+t_nG))\).
The original direction law is unchanged and \(\lambda^{-1}\le\sqrt2\), so \(a_n+\log 2\) suffices after averaging.
For \(t_n>1\), conditioning on \(W\) gives an offset and two independent Gaussian coordinates with standard deviation \(t_n/\sqrt{2n(1+t_n^2)}\ge1/(2\sqrt n)\).
A radius equal to this deviation times \(n^{-4}\) has interval probability \(O(n^{-4})\).
The two axes and a fair coin give the tests with \(O_q(1+\log n)\) in the exponent.
Thinning and taking common smaller positive probability constants allow arbitrary changes of regime.
The two bounded multipliers have squared sum one, so the variance normalization and both truncation conditions persist.
Gaussian convolution and the witnesses give exactness almost surely at all sufficiently large sizes.

At each such size the analytic numerator has a nonzero germ almost surely, as witnessed by the top coefficient at countably many positive rational scales tending to zero.
The first nonzero homogeneous coefficient determines the limiting projective roots with multiplicity.
Its order is zero on \(P_n\ne0\).
The deterministic approximation in F0510 has distance tolerance \(1/n\) and failure probability below \(n^{-3}\), so the positive-scale limit transfers under every coupling of the pairs.
For the conditional means keep the full input path law and adjoin a fresh independent Gaussian sequence.
Fubini gives the weak limit for almost every input path and almost every such Gaussian sequence.
Bounded convergence on a countable dense family of spherical tests gives the conditional mean limit on one event.
The integral at size \(n\) is a function of \(W_n\) alone and represents the conditional mean for every allowed coupling by the single-size product law.
Compact cutoffs apply to both measures, and transferring the vanishing mass at infinity to zero preserves the planar limit.

### Potentials, polynomials and examples

The centered kernel is continuous into each finite disk \(L^v\) by local logarithmic integrability and translation continuity, with uniform decay at infinity.
Uniform approximation by finite sums of fixed vectors times continuous scalar functions turns weak convergence into norm convergence.
Twice the maximum kernel norm bounds every error, including after multiplication by a selection indicator.
Bounded convergence gives every positive finite moment and integer disks and exponents suffice for pathwise simultaneity.
On a disk of area \(A>0\) the constant difference between ordinary and centered errors has norm \(A^{1/v}|\ell(\nu)-\ell(\mu)|\), with \(\ell\) the finite part's positive log moment when finite.
Both triangle inequalities and the power bound with factor \(\max(1,2^{r-1})\) give the equivalence for every \(r>0\).

The entrywise word chains have unit triangular auxiliary blocks and recover the ordered products, giving exactness at every size.
The free polynomial is bounded in the faithful normalized matrix amplification, so its Brown measure is supported in its compact spectrum by the cited MS17 theorem.
F0393 then gives the ordinary potential assertions and the simultaneous range \(0<kr<1\) under the additional raw diagonal second moment bound.
The endpoint \(kr=2\) belongs to the mean absolute assertion.
A constant matrix repeated at every site has its original eigenvalue probability.

The examples in F0515 apply at sublinear scale when \(\log(1/\rho_n)=o(n)\).
For separated lines the determinant of the two direction rows gives at least one working orientation, and the conditional interval bound allows fine grids.
For the parabola opposite parameter subintervals have uniformly separated tangents.
Restriction to the parameter and division by the tangent speed give the derivative bound, also for identically zero restrictions.
These are components subject to the overall array hypotheses.
The independent replacement mixture preserves centering and second absolute moment \(1/n\) and leaves the diagonal unchanged.
Its Gaussian Lindeberg contribution is bounded by the vanishing raw second-moment tail at \(\eta\sqrt n\).
All strict uppers are eligible and the Gaussian component has the same two-coordinate estimate as above.
The variance of the replaced fraction in each color is \(p_n(1-p_n)/\binom n2\), summable over sizes.
The conclusion for \(p_n\to0\) follows for any coupling and concerns the modified law only.

### Sources and scope

After the initial check I consulted the earlier reviews of [directions](Yin_R_F0519_v1.md#finding), [strict determinants](Yin_R_F0520_v1.md#finding), [block identities and approximation](Yin_R_F0514_v1.md#finding), [injective denominators](Yin_R_F0422_v6.md#finding), [projective forms](Yin_R_F0422_v5.md#finding), [word chains](Yin_R_F0398_v1.md#finding) and [polynomial modes](Yin_R_F0397_v1.md#power-tests).
I used the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the statement check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, in the word-chain review for the free Schur and Brown identities.
I checked the compactness input against [MS17, Chapter 11, Theorem 5 and Definition 6, printed p. 268](../literature/MS17/Yin_U001.md#ms17-u001).
I found no unresolved source input and did not re-audit the original publications or full chains behind the established Claims.
The finding leaves open general arrays without the directional condition and does not certify eventual exactness of the original rational evaluation or completion of F0012 v4.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational law](../../claims/Yin_C_F0517_v1.md#statement) | All hypotheses, selected sizes, couplings, regularizations, measures, potential modes and permitted components. |
| [Finding](#finding) | [Entire argument](../../claims/Yin_C_F0517_v1.md#proof) | Full proof beginning with scalar offsets, projective normalization, Laplacian, exact events and failure assignments. |
| [Finding](#finding) | [Special cases](../../claims/Yin_C_F0517_v1.md#polynomials) | Matrix polynomials, power ranges, constants, sparse Gaussian replacements and distinction between original and modified laws. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_F0517_v1.md#perturbations) | Both noise regimes, exactness, summable approximation, conditional means and reassignment of mass. |
| [Finding](#finding) | [Potential modes and examples](../../claims/Yin_C_F0517_v1.md#modes) | Centered norms, scalar equivalence, all positive moments, polynomial inputs and replacement estimates. |
| [Finding](#finding) | [Arrays and realization](../../claims/Yin_C_F0418_v6.md#statement) | Independence, normalizations, truncation, free injectivity and exact-event conventions. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0418_v6.md#generic) | Generic witnesses, two-sided basis changes, channel weights and common sheets without density of the original arrays. |
| [Finding](#finding) | [Direction tests](../../claims/Yin_C_F0515_v1.md#statement) | One active color per block and size, mixture weight, degree, probability constants and scale. |
| [Finding](#finding) | [Taylor form](../../claims/Yin_C_F0418_v5.md#projective) | Analytic construction, measurability, projective continuity and agreement at order zero. |
| [Finding](#finding) | [Operator scope](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Matrix polynomial and three denominator tiers under the extra directional assumption. |
| [Finding](#finding) | [Component examples](../../claims/Yin_C_F0515_v1.md#examples) | Lines, grids, tangent directions and the conditional Gaussian two-coordinate estimate. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Ordered matrix entries and universal invertibility of the triangular denominator. |
| [Finding](#finding) | [Block identities](../../claims/Yin_C_F0510_v1.md#comparison) | Both factorizations, finite free denominator log, noiseless blocks and degree deficit. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0516_v1.md#statement) | Formula (3) with sublinear derivative scale, field invertibility, sheet maxima and common scalar. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Uniform disk bounds, continuity at infinity, Laplacian and weak convergence by cutoffs. |
| [Finding](#finding) | [Input noise](../../claims/Yin_C_F0418_v6.md#limits) | Stability of the two array conditions and large-size exactness for each positive deterministic sequence. |
| [Finding](#finding) | [Summable approximation](../../claims/Yin_C_F0510_v1.md#noise) | Deterministic scale, approximation errors, arbitrary joint couplings and root agreement. |
| [Finding](#finding) | [Polynomial modes](../../claims/Yin_C_F0393_v1.md#statement) | Compact target, raw diagonal moment bound, pathwise and mean test ranges and ordinary potential moments. |
| [Finding](#finding) | [Bounded Brown support](../literature/MS17/Yin_U001.md#ms17-u001) | Chapter 11, Theorem 5 and Definition 6 in the normalized matrix amplification. |
| [Finding](#finding) | [Free Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Logarithmic class, trace weights and affiliated Brown representation. |
| [Finding](#finding) | [Affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Inversion, products and sums in matrix corners. |
| [Finding](#finding) | [Brown representation source check](Yin_R_F0398_v1.md#finding) | Reused statement check of Haagerup and Schultz, Theorem 2.7, for the free probability and its logarithmic moment. |
