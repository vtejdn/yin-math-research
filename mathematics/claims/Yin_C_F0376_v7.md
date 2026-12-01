---
author: Yin
---

# Ordinary alternating-pencil logarithms above ten-thirds upper moments

<a id="statement"></a>
## Overlapping real coefficients and arbitrary alternating drift

Fix the [full-rank real alternating pencil](Yin_C_F0376_v5.md#statement) with its original \(g\) independent real Wigner colors, fixed \(3\)-by-\(g\) axial coefficient array \(V\) of rank three, and any fixed real alternating drift.
The original raw centered upper laws have variance one and a common finite absolute moment of some order \(s>10/3\).
The original real diagonal laws are centered with a finite second moment and may be zero.
Use the standard \(N^{-1/2}\) reflection normalization, and allow arbitrary coupling across dimensions.
For \(H_N\) and its finite free logarithm \(u\) computed from \(VV^\mathsf T\) and the drift by [the drifted Dyson formula](Yin_C_F0376_v5.md#statement), put \(U_N=(3N)^{-1}\log|\det H_N|\).
The candidate ordinary conclusions are \(U_N\to u\) in probability through all even \(N\), convergence to \(u\) almost surely along the even dyadics under every coupling and the full almost-sure limsup equal to \(u\) in each coupling.
Real skew symmetry forces \(U_N=-\infty\) for every odd \(N\).
The result is at the prescribed zero of this pencil, or at the correspondingly translated center after a scalar translation.
At higher moments the [previous ordinary comparison](Yin_C_F0376_v6.md#statement) applies; the new assertion uses the coarser scale to enlarge the range of the original heavy upper tails.

<a id="argument"></a>
<a id="guards"></a>
## Balancing initial counts and the terminal comparison

In the whitened full-rank real alternating model with fixed drift, take \(10/3<s<4\).
Put \(\gamma_0=(4-s)/2\).
Choose \(\gamma_0<\gamma<\delta<\kappa<1/3\), \(2\kappa<\nu<1-\delta\), and \(\kappa<\alpha<(1-\delta)/2\).
These choices are possible since \(\gamma_0<1/3\).
Take \(h=\lceil N^\kappa\rceil,\ k=4h,\ n=N-k\).
The [coarse physical estimate](Yin_C_F0374_v4.md#statement) gives true site mass \(O(N^{-1+\delta})\) for the bottom window, and \(O(N^\delta)=o(h)\) singular values below its upper endpoint.
Use the same full-array flag at \(T=\sqrt n/\log^5(N+3)\).
At most \(N^\gamma\) endpoints and uniformly bounded incident degree hold with arbitrarily polynomial confidence.
The largest normalized upper is at most \(N^{1/8}\) outside \(O(N^{\gamma_0-s/8})\), a negative power since \(s/8>5/12\).
Thus on every true low unit vector \(v\) the marked operator obeys \(\|\Delta v\|\le C N^{1/8+(\gamma-1+\delta)/2}=o(1)\), since \(\gamma+\delta<2/3\).
The fixed-core comparison and the independent-copy symmetric middle bound of the [sub-fourth argument](Yin_C_F0376_v6.md#core-gap) transfer the transverse gap to these true low vectors.
The raw middle cutoff can be decreased to \(\sqrt n/\log^5N\); its divided maximal amplitude times \(\sqrt{\lceil\log^2N\rceil}\) still tends to zero.

<a id="frames"></a>
## Original small-ball estimates with a longer dimension budget

For every fixed entry of a projected \(l\)-frame raw test, \(l=2,3\), the original real coefficients have squared sum bounded by a constant and maximum \(O(N^{-(1-\delta)/2})\).
Truncate each individual product of a coefficient with its original raw variable at \(1/\log N\).
By the \(s\)-moment the probability that any such product changes is at most \(N^{-(s-2)(1-\delta)/2+o(1)}\); the removed total mean is at most the same power times a power of \(\log N\), by summing the \(s\)-powers of the coefficients.
The centered bounded contributions have total variance \(O(1)\), so scalar Bernstein gives probability \(e^{-c\log^2N}\) for a raw test entry to exceed \(C\log N\) on this comparison.
This supplies a norm guard for the fixed-size projected matrix, without conditioning its original small-ball test on having passed a tail test.
The Fourier smoothing at \(\epsilon=N^{-\alpha}\) is within the cosine or characteristic-function range \(c N^{(1-\delta)/2}\).
A net of the \((l-1)\)-sphere at spacing \(c\epsilon/\log N\) now gives projected-frame failure
\[
  N^{-\alpha+o(1)}+N^{-(s-2)(1-\delta)/2+o(1)}.
\]
Both exponents in absolute value exceed \(\kappa\); in particular \((s-2)(1-\delta)/2>4/9\).
This permits \(O(h)\) predictable steps with polynomially decaying total failure.

<a id="matching"></a>
## Disjoint coefficients and the old product gap

Use \(N^\nu\) disjoint coefficients in the even and odd actual border steps, since deleting that many sites loses at most \(O(N^{\nu-1+\delta})=o(1)\) old kernel mass and rank \(o(N)\).
The bounded core still has \(cN\) fixed-size cross singular values and the marked rank is \(O(N^\gamma)\).
The true bounded-by-\(O(N^{1/8})\) norm gives \(cN\) inverse cross singular values at least \(cN^{-1/4}\).
The previous \(O(N^{-3/2})\) cubic and \(O(N^{-1})\) quadratic contradiction errors are smaller.
Matching on the original raw coordinates costs \(N^{-\nu/2+o(1)}\) per step, again with \(\nu/2>\kappa\).
The largest-gap argument absorbs the polynomial guard in its fixed inverse exponent, and all \(O(h)\) steps now have summable dyadic total failure in addition to the separately charged slow diagonal cutoff.
Finally \(h^3\log N=o(N)\) since \(3\kappa<1\).
This proves all the formerly needed numerical interfaces of the ordinary even, dyadic and full limsup comparison under \(s>10/3\).
The same grouped estimates require simultaneously more initial directions than the present marked-rank scale and a terminal \(o(N)\) gap loss; they do not prove the ordinary result at \(s=10/3\).

For the prefix probability transfer use the [single slow diagonal charge](Yin_C_F0376_v3.md#common) with a factor-two reserve at \(\epsilon_N\sqrt n\).
At native size \(M\in[n,N]\), dividing out the common scale changes the drift by \(o(1)\), allowed in the [coarse physical theorem](Yin_C_F0374_v4.md#statement).
Union its censored-diagonal failure probability at arbitrary polynomial confidence over the \(k+1\) prefixes, then add the one full-array slow exception.
The flags for the operator and low-vector comparison may use the common \(T\) indicated above; unlike the proof of that local theorem, they are deterministic functions of the original array, and all their comparisons are direct norm, cardinality or rank estimates.
For a good true prefix the scalar and channel counts thus hold at \(\eta=C_0N^{-1+\delta}\) (and the count at every higher height up to one), with a fixed factor \(C_0\) for the deterministic prefix normalization.
The variance root and uniform two-color free gap, including nonzero drift, are those of the [whitened physical model](Yin_C_F0376_v5.md#spread).
For the bounded fixed core the per-prefix channel failure \(O_R(1/n)\), summed over the growing prefixes, remains \(O_R(N^{-1+\kappa})\).
The bounded middle error uses the whole array only once.
All constants may depend on the fixed moment order, laws, coefficient tuple, drift and chosen strict exponents.

In particular the [initial old product](Yin_C_F0376_v2.md#gap) has \(t_{2h+1}\ge C_0N^{-1+\delta}\) and retains the same \(o(N)\) cost from all adjacent ratios.
The initial block is real alternating, so a selected positive gap does not split a paired nonzero singular value.
The conditional tests above operate on real orthonormal frames picked before the next original physical site is revealed.
For remainder zero take the even determinant, for remainder one the actual simple-kernel odd product, and for remainder two the even principal minor omitting one new channel followed by its bound on the actual simple-kernel odd product.
The increasing exponent \(\kappa\) affects only their number of uses and the sublinear total cost; it does not change the [block equations and comparison](Yin_C_F0376_v6.md#return).
Throughout the later transfers each cubic or quadratic leading polynomial is a function of the actual independent raw \(g\)-color coordinates: the [bounded right-inverse tensor substitution](Yin_C_F0376_v5.md#mixing) still converts each large coefficient on distinct sites with a fixed factor and preserves disjointness.
The independent two-endpoint experiment and the sign matching inequality allow arbitrary lower coefficients and require no moment increase.
A fresh entire diagonal contributes only these lower terms.
The full event of path success therefore has original one-size probability tending to one and dyadically summable failure, with no row conditioning on future high-norm or low-space guards.

For the retained log use the physical counts down to \(C_0N^{-1+\delta}\); on the retained indices the normalized excess below any fixed small \(d>0\) is at most \(C d\) by integrating \(O(Nt)\,dt/t\) as in the [ordinary terminal passage](Yin_C_F0376_v2.md#ordinary).
The true \(O(N^{1/8})\) norm permits a fixed lower log test with upper variation \(O_d(\log N)\), so the padding and omitted \(O(h)\) factors cost \(O_d(N^{\kappa-1}\log N)\).
Original weak singular and positive-log convergence under each coupling and the finite free log give the clipped limit.
The even lower bounds and dyadic Borel--Cantelli, with fixed clipping for the almost-sure unrestricted upper bound, give exactly the three stated limits.
The comparison gives no individual inverse-polynomial smallest-value floor.

## Current assessment
[Selected decision](#decision-ten-thirds-reviewed)

## Assessment history

### Decision ten-thirds-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:39 |
| status | open |
| reason | A variable coarse positive-bulk estimate, longer physical matching and conditional Fourier tests give a candidate terminal product comparison for each fixed upper moment above ten-thirds. Independent proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original-law logarithm](#statement) | All stated moments, overlapping real coefficients, arbitrary real alternating drift, even probability, dyadic almost-sure and full limsup conclusions. |
| argument | [Variable coarse scale](#argument) | Strict choices of the raw tail, mesh, number of missing directions and terminal exponents. |
| support | [Low-space and large-entry guards](#guards) | Actual low vectors, sparse upper weights, fixed-core transverse gap and true cross rank. |
| support | [High-probability raw frame test](#frames) | Independent original entries and fixed-dimensional sphere net, including the control of large individual summands. |
| support | [Longer matching and full comparison](#matching) | Longer physically disjoint coefficients, inverse rank loss, all three gap remainders and final log budget. |
| dependency | [Coarse bulk physical resolvent](Yin_C_F0374_v4.md#statement) | Original \(s>2\) upper-tail restoration at the strict scale \(\delta>(4-s)/2\), including the triangular prefix drift and slow diagonal return. |
| dependency | [Fixed-core and true-cross estimates](Yin_C_F0376_v6.md#core-gap) | Sharp middle norm under independent-copy symmetrization, finite-core channel gap and low-space comparison. |
| dependency | [Overlapping original colors](Yin_C_F0376_v5.md#mixing) | Original coefficient tensor recovery, conditional two-copy matching and fixed congruence with its free value. |
| dependency | [Terminal physical gap](Yin_C_F0376_v2.md#gap) | Exact initial comparison, odd pseudoproduct, partial principal minor and restoration to full prefixes. |

### Decision ten-thirds-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:45 |
| status | proved |
| reason | The coarse positive-bulk estimate and scale-dependent transverse and bordering estimates control the ordinary alternating determinant above the ten-thirds upper moment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Overlapping alternating pencil](#statement) | Real upper moments strictly above ten thirds, finite second diagonal moments, real drift and rank-three overlapping coefficients. |
| argument | [Coarse prefix and logarithmic comparison](#argument) | Choice of exponents for delocalization, frames, matching and all true prefixes in the ordinary limit. |
| dependency | [Coarse bulk estimate](Yin_C_F0374_v4.md#decision-coarse-bulk-reviewed) | Original unbounded upper entries at heights allowed by the actual moment. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v7.md#ten-thirds-alternating) | Quantitative real-frame tests, cumulative errors, free normalization and both parity cases. |
