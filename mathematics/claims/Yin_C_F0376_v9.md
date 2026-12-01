---
author: Yin
---

# Alternating Wigner pencils with logarithmically weighted second upper moments

<a id="statement"></a>
## Original-law limits with no fixed power surplus

Let \(H_N=i[a]_\times\otimes I_N+i\sum_{c=1}^g[v_c]_\times\otimes W_{c,N}\) be the [original full-rank real alternating pencil](Yin_C_F0376_v5.md#statement) with arbitrary fixed drift and \(g\) independent real Wigner colors; \([v]_\times h=v\times h\) and \(V=(v_1,\ldots,v_g)\) has rank three.
The fixed independent centered strict upper laws have variance one and obey
\(\mathbb E|\xi_c|^2\log^R(e+|\xi_c|)<\infty\) for the same fixed \(R>5\), with the original centered independent real diagonal laws of finite second moment and the usual \(N^{-1/2}\) reflection normalization.
Write \(u\) for the finite [free logarithm computed from \(VV^\mathsf T\) and the drift](Yin_C_F0376_v5.md#statement), and \(U_N=(3N)^{-1}\log|\det H_N|\).
The candidate ordinary conclusions at the prescribed zero are as follows.

* For \(R>5\), \(U_N\to u\) in probability through all even sizes; under every cross-size coupling \(\limsup_j U_{2^j}=\limsup_N U_N=u\) almost surely.
* For \(R>9\), \(U_{2^j}\to u\) almost surely under every coupling.
* In every odd physical size the ordinary log is identically \(-\infty\) by real skew symmetry.

The [previous \(s>2\) ordinary result](Yin_C_F0376_v8.md#statement) already includes full dyadic convergence when a positive power surplus is present.
The logarithmic hypotheses here also include fixed laws with no finite \(2+\varepsilon\) moment for any \(\varepsilon>0\).
No individual least-value polynomial bound is asserted.

<a id="argument"></a>
## Height and exponent choices for the weighted tail

Let \(l=\log(N+3)\) and suppose \(\mathbb E|\xi_c|^2\log^R(e+|\xi_c|)<\infty\) for each original upper color, with a fixed \(R>5\), and only the original second moment on each diagonal.
This includes laws with no finite \(2+\varepsilon\) moment for any \(\varepsilon>0\), for example after centering and rescaling a symmetric law with tail comparable to \(x^{-2}(\log x)^{-(R+2)}\).
At every even size the ordinary alternating-pencil log still converges in probability, giving the dyadic and full almost-sure limsup under every coupling.
For \(R>9\) the entire dyadic subsequence converges almost surely under every coupling.
The following choices separate these two scopes.

<a id="log-local"></a>
## The bounded base at logarithmic height

Choose \(\theta>0,\ e>0,\ \omega>0\) so \(R>5+2e+\theta+2\omega\), and write \(a=C_0 l^{-\theta}\).
For the dyadically summable version choose \(\theta>4\) first.
Use a bounded-base raw cutoff \(T=\sqrt{n_0}/l^{2+e}\) for all prefixes \(M\in[n_0,N]\), where \(n_0/N\to1\).
The flag probability per color is \(O(N^{-1}l^{4+2e-R})\) since \(\log(e+T)\) is comparable to \(l\).
The full or per-prefix endpoint set has size at most \(Np/2\) at arbitrary polynomial confidence with \(p=l^{4+2e-R+\omega}\), by the Bernoulli factorial bound (its mean is smaller by \(l^\omega\)).
The maximum incident degree is \(O_D(l)\) at the same confidence by that bound since its mean is \(O(l^{4+2e-R})=o(1)\).
The conditional-small base raw mean is \(O(T^{-1}l^{-R})\), the variance tends to one and its centered normalized bound is \(O(l^{-2-e})\).
In the [conditional row bootstrap](Yin_C_F0374_v1.md#continuation) with moment order \(C_D l\), restoring the mean to the quadratic estimate costs at most
\(C(T^{-1}l^{-R}\sqrt N/l^{2+e}+(T^{-1}l^{-R})^2)/a=o(1)\).
The normalized linear-row mean costs \(O(T^{-1}l^{-R}/a)=o(1/l)\).
The quadratic fluctuation \(O_D(l^2((Na)^{-1/2}+l^{-2-e}))\) tends to zero.
The individual off-diagonal blocks on the good base satisfy \(\mu=O_D(\sqrt{l/(Na)}+l^{-1-e})+o(1/l)\).
The isolated positive-imaginary-part root and the \(o(1)\) prefix drift therefore give the same diagonal lower imaginary margin and all uniform base bounds.
For the [two-sided restriction estimate](Yin_C_F0374_v4.md#compression), \(p l/a\to0\) and \(l\mu\to0\).
The uniform endpoint set conditional on its size, Bernoulli domination and \(C_D l\)-th moment Markov on the polynomial mesh yield \(\|G^0_{SS}\|\le C,\ \Im G^0_{SS}\ge cI\) and bounded maps to and from \(S\), simultaneously at all required heights on good prefixes.
All sparse corrections preserve bounded true diagonal resolvents, without truncating true upper weights.
The [weighted true projection comparison](Yin_C_F0376_v8.md#tail-energy) gives \(\|\Delta P_a\|\le C\sqrt a\) uniformly on the original low space.
The flagged-site base values have total operator norm \(O_D(l/l^{2+e})=o(1)\).
The deterministic mean contribution from original upper tails is \(O(\sqrt N T^{-1}l^{-R})=o(1)\).
The bounded fixed-\(R_0\) directional argument for a sufficiently large raw truncation \(R_0\), the small centered middle operator and the macroscopic true inverse cross rank in the previous proof still apply: the middle's normalized maximal size times \(l\) tends to zero in its independent-copy trace comparison.
The upper moments of order strictly above two are unnecessary in this step.
The polynomial true norm guard and one slow diagonal-return charge still use only finite second moments.

<a id="trim-cost"></a>
## Summing the actual deficit costs of a long physical trim

Set \(H=\lceil A\log l\rceil\) with fixed \(A\) large, \(n=N-4H,\ b=\lceil N/l^m\rceil,\ n_0=n-b\), taking \(0<m<\theta\).
For \(R>9\) take also \(m>1\).
Now \(CN a=o(b)\).
The logarithmic cost of the \(b\) high-dimensional trim additions must be computed using their actual projected floors.
At a step with deficit \(d\), the raw-frame projection estimate of [the two preliminary trims](Yin_C_F0376_v8.md#trim) gives, at fixed unit new channel, a floor \(c\sqrt{d/N}\) on each normalized observation with failure \(e^{-c' d}\) if at least \(d/2\) old values are below \(a\).
For this real upper physical border \(U\) before the diagonal corner is added, conditional on the old block,
\(\mathbb E UU^\mathsf T=2I_{3M}/N\), by edge independence and \(\sum_j[w_j]_\times[w_j]_\times^\mathsf T=2I_3\).
Thus the squared Hilbert--Schmidt norm of either projected three-column border has expectation \(O(d/N)\), since the respective projections have rank at most \(d\).
Markov gives an upper norm \(C e^{t d}\sqrt{d/N}\) on both sides off \(O(e^{-2t d})\), for any fixed \(t>0\).
A real two-sphere net of spacing \(c_1e^{-td}\) has \(C e^{2td}\) points.
Choose \(t\) small compared to \(c'\) and \(c_1\) small relative to the norm and floor constants.
Then both full projected least values exceed \(c_2\sqrt{d/N}\) except with total \(O(e^{-c_3 d})\) conditional failure.
No future event is imposed on the current column.
The [paired three-plus-three volume inequality](Yin_C_F0366_v1.md#statement) now charges a log loss \(C+3\log(N/d)\) per such step.
These charges sum to \(O(b(1+\log(N/b))+H\log N)=o(N)\) since \(d\) decreases by three per site, by the factorial bound \(\sum_{j=1}^b\log(b/j)\le b\).
At a step with fewer than \(d/2\) old values below \(a\), old compression alone costs \(6\log(1/a)=O(\log l)\); over \(b\) sites this is \(O(b\log l)=o(N)\).
The failure bound *summed over the arithmetic progression of deficits* is \(O(e^{-c_3 H})\), with no factor of \(N\).
Choose \(A\) large enough for dyadic summability of this term.
The fixed-core directional failures cost \(O_{R_0}(b/N+H/N)=O_{R_0}(l^{-m})\); this tends to zero for all \(m>0\) and is dyadically summable if \(m>1\).

<a id="fixed-clips"></a>
## Fixed clips before and after the long chain

In the initial and final trimmed-log comparison use both a fixed upper clip \(L_0>1\) and fixed lower clip \(d_0>0\).
Rank interlacing between the padded old principal matrix and the full matrix now costs \(O_{d_0,L_0}(b/N+H/N)=o(1)\) on these bounded tests, even when \(m\le1\).
After sending \(N\to\infty\), remove the upper clip using [the original pathwise positive-log tail control](Yin_C_F0186_v4.md#log-statistics).
For the compression the descending singular values are individually dominated by those of the full physical Hermitian matrix, so its positive log tails have the same uniform-integrability control.
The omitted \(o(N)\) terms in any bounded test cost \(o(1)\); for the positive log their absolute total omitted mass is bounded by an arbitrary small uniform-integrability tail plus \(o(1)\).
The excess on the retained indices between the lower fixed clip and \(a\) is at most \(C d_0\) after normalization by the true low count.
This proves both principal trim limits and the adjacent loss in the desired modes by the same subtraction on successful positive paths as before.

<a id="terminal"></a>
## Logarithmic terminal matching and the two coupling scopes

At the \(O(H)\) terminal small-frame steps, physical site weights are \(O(l^{-\theta/2})\).
For any exponents \(b_0,a_0>0\) with \(2a_0<b_0<\theta/2\), smooth at \(\epsilon=l^{-b_0}\) on the original product law.
The finite-variance characteristic function lower covariance gives \(O(\epsilon^j)\) at a fixed input direction for the \(j\)-frame, \(j=2,3\).
Its raw matrix norm is at most \(l^{a_0}\) outside \(O(l^{-2a_0})\) by the second moment.
The \((j-1)\)-sphere net hence gives total one-step failure \(O(l^{-2a_0}+l^{2a_0-b_0})\), which remains \(o(1)\) after \(O(\log l)\) steps.
For \(\theta>4\) choose \(2a_0>1,\ b_0-2a_0>1\) to make the total terminal failure dyadically summable.
The normalized small-frame floor \(c l^{-b_0}/\sqrt N\) still exceeds a fixed inverse power of \(N\).
Delete \(l^\nu\) sites in the later cubic/quadratic matching with any \(0<\nu<\theta\).
This loses \(O(l^{\nu-\theta})=o(1)\) in squared kernel mass and rank \(o(N)\); the polynomial full-norm guard still gives inverse-cross singular scale \(cN^{-4}\), so all previously tested coefficient thresholds remain valid.
The actual two-copy sign matching then costs \(l^{-\nu/2+o(1)}\) per site.
For \(\theta>4\) take \(\nu>2\) for dyadic summability.
The three parity remainders and conditional ordinary transfers are now unchanged, with deterministic terminal loss \(O(H^3\log N)=o(N)\).

For \(R>5\) these estimates give convergence in probability of the original ordinary alternating-pencil log through the even sizes.
Together with the fixed-clip almost-sure upper bound, applying this probability convergence to the dyadic sequence and selecting a further deterministic subsequence with summable deviations gives both the dyadic and full almost-sure limsup under each coupling.
For \(R>9\) all the original lower failures specified above can instead be charged on the whole dyadic sequence, giving full dyadic almost-sure convergence there.
This argument does not prove that convergence on every dyadic size when \(5<R\le9\), nor remove the logarithmic moment entirely.

For the old physical input bound at the logarithmic height, the positive-boundary block compression and the independent flagged-site construction are inherited only after verifying the displayed rate substitutions; a fixed power surplus in that theorem is not being inferred from a log moment.
Constants do not depend on the target size once \(R,\theta,e,\omega,m,a_0,b_0,\nu,A\) are chosen.
The eventual number of original terminal sites is fixed at \(4H\) per target and all their guards can be handled predictably as in the [true physical gap comparison](Yin_C_F0376_v8.md#return).
The change of chart returning from the whitened tuple is exactly the same deterministic determinant congruence at every size and for the free limit.
Thus the three stated coupling conclusions are on original, unaltered Wigner laws.

## Current assessment
[Selected decision](#decision-log-upper-reviewed)

## Assessment history

### Decision log-upper-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:54 |
| status | open |
| reason | A logarithmic sparse-set estimate, deficit-dependent projected-volume costs and a shorter terminal exposure give candidate ordinary-log limits with different marginal and full dyadic moment thresholds. Independent whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Weighted second-moment laws](#statement) | All original real full-rank overlapping pencils with skew drift, \(R>5\) for even probability and both almost-sure limsups, \(R>9\) for whole dyadic convergence. |
| argument | [Logarithmic choices](#argument) | Explicit distinct marginal and summable schedules, using no positive power surplus. |
| support | [Logarithmic bulk resolvent](#log-local) | Sparse upper endpoints, centered-base estimates, uniform positive imaginary compression and true projection energy. |
| support | [Deficit-dependent cost](#trim-cost) | The actual projected-area norm guards, two true sides of the same column, and the sum of errors over decreasing deficits. |
| support | [Bounded test comparison](#fixed-clips) | Both original principal trims and adjacent loss without a spurious upper \(\log N\) multiplicative cost. |
| support | [Original terminal tests](#terminal) | Finite-variance Fourier and coordinate matching, marginal subsequence extraction, and stronger summable case. |
| dependency | [Coarse positive-bulk argument](Yin_C_F0374_v4.md#compression) | Selector norm at density \(p\), real/complex base-block sampling and unbounded upper-edge restoration. |
| dependency | [True marked energy](Yin_C_F0376_v8.md#tail-energy) | Suppression of arbitrarily large physical edges on the actual original low subspace. |
| dependency | [Principal product mechanism](Yin_C_F0376_v8.md#trim) | The two preliminary deficits, the physical high-rank projection and terminal adjacent loss. |
| dependency | [Fixed finite-variance borderline transfer](Yin_C_F0376_v8.md#return) | Real scalar and physical comparisons for the three remainders with a polynomial norm guard. |

### Decision log-upper-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:59 |
| status | proved |
| reason | Logarithmic coarse scales and deficit-dependent bordering costs prove the alternating upper limits under the stated logarithmically weighted second moments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Weighted second moments](#statement) | Original overlapping real alternating pencil with drift, distinct exponents for even marginal convergence, both upper limits and the full dyadic limit. |
| argument | [Coarse logarithmic controls](#argument) | Fixed cutoffs, true tail energy, channel frames and initial retained product. |
| support | [Costs along the varying deficit](#trim-cost) | Restricted projection norm and summation of the true logarithmic losses. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v9.md#weighted-second-whole-proof) | Parameter thresholds above five and nine, original laws and exact distinctions between the dyadic assertions. |
