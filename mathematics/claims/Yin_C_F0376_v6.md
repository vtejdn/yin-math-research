---
author: Yin
---

# Alternating Wigner pencils below the fourth upper moment

<a id="statement"></a>
## The original moments and determinant

Use the [full-rank real alternating coefficient model](Yin_C_F0376_v5.md#statement) with arbitrary fixed alternating drift, arbitrary overlaps among the fixed \(g\) coefficient axes, and arbitrary coupling across dimensions.
Assume the original independent raw real upper laws \(\xi_c\) are centered with variance one and have a common finite absolute moment of some order \(s>4-1/48\).
The original real diagonal laws are centered, independent, and have finite second moments, including the zero law.
All entries retain the original Wigner \(N^{-1/2}\) normalization and reflection.
At the prescribed zero write \(U_N=(3N)^{-1}\log|\det H_N|\).
Let \(u\) be the finite [free logarithm computed from the coefficient covariance and drift](Yin_C_F0376_v5.md#dyson), including the explicit constant congruence shift of its equation (1).
The candidate ordinary conclusions are \(U_N\to u\) in probability through all even \(N\), convergence to \(u\) almost surely along \(N=2^j\) under every coupling, and the all-size almost-sure limsup equal to \(u\) under each coupling.
The ordinary value at every odd \(N\) is \(-\infty\) by real skew symmetry.
The theorem controls the total bottom loss and makes no individual polynomial least-value assertion.

<a id="argument"></a>
## Actual local bounds on all physical prefixes

Work in the whitened physical variables of the [original overlapping model](Yin_C_F0376_v5.md#white) with the fixed common upper moment \(s>4-1/48\), still taking the centered independent diagonal laws only to have finite second moments.
For \(s\ge4\) the [fourth-moment result](Yin_C_F0376_v5.md#statement) applies, so take \(4-1/48<s<4\).
The [sub-fourth physical estimate](Yin_C_F0374_v3.md#statement) applies at zero because the [explicit root](Yin_C_F0376_v5.md#dyson) has strictly positive definite imaginary part.
For the moving \(o(1)\) prefix drift, the Schur equation, the isolation annulus and the strict imaginary-part margin tolerate the same deterministic shift as in the [fourth-moment application](Yin_C_F0376_v5.md#spread).
Only the diagonal needs censoring for that local estimate.
Choose the slow cutoff with the factor-two reserve and charge the full original diagonal event once for all \(n\le M\le N\), just as for the original fourth-moment comparison.
The native high-confidence event on the censored diagonal is unioned over \(k=4\lceil N^{1/25}\rceil\) prefix sizes.
Hence the true initial count and the true prefixwise site mass of every unit low vector are still \(O(Mt)\) and \(O(M^{-31/32})\) respectively, with the latter at the smallest tested window.
The original operator norm can now grow, so it needs a separate treatment in the transverse and inverse estimates.

<a id="tail-space"></a>
## Large edges on the actual low subspaces

Put \(\gamma_0=(4-s)/2<1/96\) and choose \(\gamma_0<\gamma<1/96\).
On the full array mark every upper edge in every color of raw magnitude greater than \(T=\sqrt n/\log^3(N+3)\).
Their total mean is \(O_s(N^{\gamma_0}\log^{3s}N)\).
The factorial-moment tail of the independent Bernoulli flags gives at most \(N^\gamma\) affected sites outside arbitrary polynomial failure, allowing a harmless fixed factor two.
Each site's mean incident flag count is \(O(N^{-1+\gamma_0}\log^{3s}N)\), so a fixed sufficiently large incident cap holds simultaneously outside \(O_D(N^{-D})\).
Also the probability that any upper raw entry exceeds \(N^{1/2+\beta}\), \(\beta=1/128\), is \(O(N^{\gamma_0-s\beta})\), which decays polynomially because \(\gamma_0<1/96\) and \(s\beta>3/128\).
Let \(\Delta\) be the actual normalized alternating contribution from the marked entries, restricted as needed to any prefix.
Its operator norm is \(O(N^\beta)\) by the block row and column sums and its range and initial space are supported on the marked site set \(S\).
For every unit vector \(v\) in the true low space of any prefix, its actual mass bound therefore gives
\[
  \|\Delta v\|\le C N^\beta\|\mathbf1_S v\|
    \le C N^{\beta+(\gamma-31/32)/2}=o(1).
\]
This tests the possibly large perturbation on the original low vector, whose location can depend on all the flags and their weights.
It requires no independence between the vector and the flags.

<a id="core-gap"></a>
## A fixed comparison for pure channels

To derive a channel gap without applying Anderson's fourth-moment theorem to an infinite-fourth-moment input, fix a constant raw cutoff \(R\).
Split the normalized upper entry into its centered fixed core \(|\xi|\le R\), its centered middle \(R<|\xi|\le T\), and the rest, with zero diagonals in these three parts.
The norm of the mean of the marked tail is \(O(\sqrt N T^{1-s})=o(1)\) by the \(s\)-moment.
The original diagonal contributes \(o(1)\) uniformly on the same global cutoff event.
For the whitened model the fixed-core standard deviations converge to one as \(R\to\infty\), uniformly over the finitely many colors.
In the free realization the test on each pure channel is a stacked pair of fixed linear combinations of free semicirculars with scalar drifts.
Multiplying each coefficient column by its fixed-core standard deviation changes this stacked operator by \(o_R(1)\) in norm, uniformly in the test channel, as the coefficients are fixed and every standard semicircle is bounded.
The [free gap for the original covariance](Yin_C_F0376_v5.md#spread) is therefore retained with a fixed margin for all sufficiently large fixed \(R\).
At that fixed cutoff Anderson's theorem applies to each centered bounded law after division by its positive standard deviation.
The same upper-edge and stacked-minimum Efron--Stein tests, now with bounded constants depending on \(R\), give \(O_R(1/M)\) failure for the fixed-core norm and uniform channel gap at each prefix after the finite channel net.
The deterministic prefix rescaling and drift stay bounded and converge.

To make the middle operator small, put \(v_R=\max_c\mathbb E[|\xi_c|^2 1_{|\xi_c|>R}]\), tending to zero.
For each color use an independent copy \(H'\) of its centered middle full matrix \(H\).
Convexity of the Schatten norm to power \(2\ell\) and Jensen give \(\mathbb E\operatorname{Tr}H^{2\ell}\le\mathbb E\operatorname{Tr}(H-H')^{2\ell}\).
The comparison on the right is symmetric even if the original upper law is asymmetric, has variance at most \(2v_R/N\) per independent edge and normalized amplitude \(O(\log^{-3} N)\).
When \(v_R>0\), divide by \(\sqrt{2v_R}\), take \(\ell=\lceil\log^2(N+3)\rceil\), and apply the [even closed-walk shape comparison to GOE](Yin_C_F0373_v5.md#core-norm).
Its hypotheses are exactly variance at most \(1/N\), zero diagonal, symmetry and bound \(u_R=O_R(\log^{-3}N)\); \(N u_R^2\ge1\) for the chosen bound and \(u_R\sqrt\ell\to0\).
The \(2\ell\)-th root of the normalized trace moment of the divided matrix is at most \(2+o_R(1)\).
Markov gives \(\|H\|\le 3\sqrt{2v_R}\) except with arbitrary polynomial failure, simultaneously on all prefixes by compression of the full matrix.
For \(v_R=0\) the middle is identically zero.
First choose \(R\) so large that these operator errors, summed against the fixed coefficients, are smaller than a fixed fraction of the retained pure-channel gap.
For each true low unit vector \(v\), the displayed \(\|\Delta v\|\) bound and these operator comparisons give a small residual for \(v\) under the bounded fixed-core alternating matrix with the same deterministic drift.
Its norm is bounded and it has a fixed pure-channel gap, so \(v\) has distance at least a constant from each \(e\otimes\mathbb R^M\) as in the earlier full-channel proof.
This gives the required original projected covariance for all low vectors while allowing the true matrix norm \(O(N^\beta)\).

<a id="cross"></a>
## The inverse cross block under a polynomial norm guard

The low-rank perturbation must also be accounted for before invoking the inverse commutator.
For a balanced split, the uncentered upper part with \(|\xi|\le T\) has squared cross Hilbert--Schmidt norm \(\ge cM\) with exponentially small failure uniformly in the split.
Indeed one original edge vector has positive probability of lying in a fixed bounded input box on which its projected axial vector has norm \(\ge b>0\); such a box exists since \(WW^\mathsf T=I\) and the raw covariance is the identity.
On this event none of that edge's colors is omitted for large \(N\).
Independent edges give exponential cost \(e^{-cM^2}\), compared with at most \(2^M\) splits.
The same unmarked core has bounded operator norm by the fixed-core and middle bounds and the \(o(1)\) mean correction.
Its cross block therefore has \(cM\) singular values above \(c\); the marked contribution has rank \(O(N^\gamma)\) and preserves this macroscopic count for the true block.
When \(G\) is the inverse or the odd pseudoinverse of the true prefix \(K\), the [inverse commutator identity](Yin_C_F0376_v2.md#cubic) now loses a factor \(\|K+uu^\mathsf T\|^2=O(N^{2\beta})\) in the odd case, or \(\|K\|^2\) in the even case.
It still gives \(cM\) singular values of \(G_{BC}\) of magnitude at least \(cN^{-2\beta}\), after all bounded-rank corrections and the \(O(M^{1/2})\) deletions.
The original cubic coefficient contradiction would approximate this cross block by a rank-\(54\) matrix with error \(O(M^{-3/2})\); the quadratic one would bound its entire norm by \(O(M^{-1})\).
Both are smaller than \(cN^{-2\beta}\).
Thus the same disjoint raw coefficient thresholds and the same original conditional matching estimates apply.

<a id="return"></a>
## Original determinants and the conditional probability budget

The truncated gap fill only requires a polynomial guard for the auxiliary corner and new columns.
If \(t_r<N^{-Ah} t_{r+1}\) then \(t_r(1+t_{r+1}^{-1})\le N^{-Ah}(1+C N^\beta)\), so changing one fixed constant in the complementary-inverse exponent still makes the relative perturbation \(N^{-(A-C)h}\).
The projected volume costs \(N^{-Ch}\), and products of \(O(h)\) upper norms \(O(N^\beta)\) still cost at most \(N^{C'h}\); the old truncated inverse is used just once.
The three parity remainders and conditional failure exponents remain as in the fourth-moment proof.
In transferring a fixed lower log clip from old to full size, a polynomial upper norm guard now gives total variation \(O_d(\log N)\), costing \(O(k\log N/N)\) under rank interlacing.
The weak singular and positive-log limits continue to apply on the original finite-variance laws.
Every extra exceptional probability above tends to zero and is dyadically summable, with the slow diagonal exception paid only once.

To spell out the remaining probability costs, put \(h=\lceil N^{1/25}\rceil\), \(k=4h\), \(n=N-k\).
Inside every fixed-size projected frame on the initial low subspace the actual real channel covariance is bounded below, and (1) of the [physical comparison](Yin_C_F0376_v2.md#guards) keeps each coefficient \(O(n^{-31/64})\).
The new physical site's original independent raw colors therefore meet the [finite-variance projected area test](Yin_C_F0376_v3.md#fresh) at the same \(O(n^{-1/8})\) conditional cost, before imposing any future event.
The third component omitted at remainder two is still omitted only for a principal determinant lower bound on the same true odd prefix.
The cross-block reconstruction above yields the same disjoint raw site tensors; the [bounded right-inverse substitution and two-copy experiment](Yin_C_F0376_v5.md#mixing) preserve the \(n^{-1/4+o(1)}\) short-interval cost on each further genuine complete physical site.
The old local bounds may be unioned at arbitrary polynomial confidence before restoring the slow diagonal cutoff.
The fixed-core directional controls together cost \(O_R(k/n)\), the two sequential tests cost \(O(h n^{-1/8})+k n^{-1/4+o(1)}\), and the sparse tail guard costs \(O(N^{\gamma_0-s\beta})\) in addition to the arbitrary polynomial count errors and the one common diagonal exception.
Thus all the declared original failure probabilities are \(o(1)\) with finite dyadic sum.
The normalized deterministic product penalty stays \(O(h^3\log N/N+k\log N/N)=o(1)\).
The native finite-variance positive-log bound continues to supply the unrestricted all-size almost-sure upper limsup even when the polynomial norm guard fails; the dyadic lower bound supplies equality.
Finally the constant congruence returns this statement to the unwhitened original laws.

## Current assessment
[Selected decision](#decision-subfourth-alternating-reviewed)

## Assessment history

### Decision subfourth-alternating-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:31 |
| status | open |
| reason | Controlling the large edges only on the true low subspaces retains channel transversality for the ordinary alternating determinant below four moments. Independent proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original sub-fourth law](#statement) | Full-rank overlapping skew coefficients and arbitrary alternating drift, with the original upper and diagonal moments, free value and all stated determinant limits. |
| argument | [Simultaneous low-space estimate](#argument) | Positive physical root, triangular prefix drift and one original diagonal cutoff charge for all prefix estimates. |
| support | [Large entries](#tail-space) | Original applied tail bound, polynomial norm, sparse incident range and its action on true low vectors. |
| support | [Transverse comparison](#core-gap) | Fixed bounded cores, independent-copy moment argument, uniform small middle and true directional covariance. |
| support | [Inverse cross block](#cross) | Macroscopic surviving singular count, controlled polynomial loss and disjoint coefficient recovery. |
| support | [Ordinary terminal product](#return) | Gap perturbation, all remainders, original conditional border tests, clipped old product and full probability budget. |
| dependency | [Positive bulk physical estimates](Yin_C_F0374_v3.md#statement) | Original unbounded strict upper entries at the stated moment order; arbitrary polynomial local control before undoing the diagonal cutoff. |
| dependency | [Original overlapping and drifted theorem](Yin_C_F0376_v5.md#statement) | Finite-dimensional Dyson solution and free target, terminal algebra and original color matching. |
| dependency | [Symmetric norm moment comparison](Yin_C_F0373_v5.md#core-norm) | Upper even trace moment after Jensen symmetrization of the medium entries and variance rescaling. |

### Decision subfourth-alternating-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:34 |
| status | proved |
| reason | Near-space site bounds control the large entries of the actual alternating pencil under the stated subfourth moment and preserve the ordinary comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Alternating pencils below four moments](#statement) | Overlapping real axes, fixed real drift, upper moment strictly above four minus one forty-eighth and second diagonal moments. |
| argument | [Original-law near vectors and prefixes](#argument) | Bounded reference, medium-tail symmetrization, large edge influence on low vectors and quantitative border losses. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v6.md#subfourth-alternating) | True norm and inverse losses, all prefix exceptions, ordinary and free logarithms and their coupling scope. |
