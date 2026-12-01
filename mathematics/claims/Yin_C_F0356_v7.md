---
author: Yin
---

# Diagonal support differences with unbounded finite-variance diagonal entries

<a id="statement"></a>
## Prescribed real energies on the original input laws

Use the Hermitian [coefficient and support hypotheses](Yin_C_F0356_v6.md#statement) for \(H_N=A_0\otimes I_N+\sum_{j=1}^g A_j\otimes W_j\).
On each common reducing channel block the drift and sum of coefficient squares are scalar, the latter strictly positive, and two support points of the joint *original* diagonal law have strictly positive matrix difference there.
The number of colors and channel size are fixed.
The independent strict upper coordinates of color \(j\) have law \(\xi_j/\sqrt N\), with \(\mathbb E\xi_j=0,\ \mathbb E|\xi_j|^2=1\) and every fixed absolute moment finite, exactly as in the preceding result.
They may have dependent real and imaginary parts; reflection gives the lower coordinates.
The real diagonal coordinates are independent of these upper coordinates and of one another, with law \(\zeta_j/\sqrt N\) in color \(j\).
Here each \(\zeta_j\) is fixed and centered and only \(\mathbb E\zeta_j^2<\infty\) is assumed.
The within-size colors remain independent.

At each prescribed \(E\in\mathbb R\), the candidate conclusions for the original matrix are
\[
  \Pr\{s_{\min}(H_N-EI)\le N^{-3}\}\longrightarrow0,\qquad
  \sum_{j\ge1}\Pr\{s_{\min}(H_{2^j}-EI)\le (2^j)^{-3}\}<\infty.       \tag{1}
\]
Its ordinary logarithm \((mN)^{-1}\log|\det(H_N-EI)|\) tends in probability to the finite \(u_E=\log\Delta_{\operatorname{tr}_m\otimes\tau}(A_0+\sum A_j\otimes s_j-E)\).
Under every coupling across dimensions the ordinary logarithm tends almost surely to \(u_E\) along the full dyadic subsequence, and its almost-sure limsup over all dimensions equals \(u_E\).
These claims do not give a new universal polynomial rate for the original least-value probability under only a second diagonal moment.

<a id="argument"></a>
<a id="censoring"></a>
## A cutoff with summable dyadic modification probabilities

There is a deterministic \(\varepsilon_N\downarrow0\) (allowing constant stretches) for which \(\varepsilon_N\sqrt N\to\infty\) and
\[
 b_N=N\sum_{t=1}^g\Pr\{|\zeta_t|>\varepsilon_N\sqrt N\}\to0,\qquad
 \sum_{j\ge1} b_{2^j}<\infty .                                         \tag{2}
\]
For each positive integer \(k\) let \(c_j(k)=2^j\sum_t\Pr\{|\zeta_t|>2^{j/2}/k\}\).
Summing the geometric series of \(2^j\) with \(2^j<k^2|\zeta_t|^2\) and integrating gives \(\sum_jc_j(k)\le2k^2\sum_t\mathbb E|\zeta_t|^2\).
Choose strictly increasing integers \(J_k\) so large that \(\sum_{j\ge J_k}c_j(k)\le2^{-k}\) and \(2^{J_k/2}/k\ge k\).
On \(2^j\le N<2^{j+1}\) with \(J_k\le j<J_{k+1}\) set \(\varepsilon_N=1/k\); finitely many earlier dimensions do not matter.
Then \(b_N\le2c_j(k)\); the sum of these bounds over the dyadic indices \(j\) is finite by construction, proving (2).
Replace each raw diagonal value outside \([-\varepsilon_N\sqrt N,\varepsilon_N\sqrt N]\) by zero.
On the original coupling the probability of modifying any entry is at most \(b_N\); all strict upper values remain unchanged.

On one irreducible coefficient block subtract the scalar drift and work at the resulting energy as in the [block reduction](Yin_C_F0356_v5.md#argument).
Draw its [augmented endpoint mixture](Yin_C_F0356_v6.md#endpoints) from the original diagonal law, and apply censoring coordinatewise after generating the candidate values.
For large \(N\) censoring fixes both bounded active endpoint neighborhoods.
Thus the active probability, the flip size bounds \(cD_i/\sqrt N\le\Delta_i\le CD_i/\sqrt N\), and the associated two binomial counts remain unchanged on this block; the observed diagonal has exactly the censored law.
Here \(D_i\) is the physical site projection tensored with channel identity.
The inactive residual law may now depend on \(N\), and the censored diagonal need not be centered.
This auxiliary triangular array will only be used to bound the least singular value.

<a id="censored-local"></a>
## Diagonal block bounds for the censored and for the zero-diagonal matrices

Every diagonal block of the censored noise has norm at most \(C_A\varepsilon_N=o(1)\), deterministically at each path state, including all inactive draws.
In the original unconditioned sample of this triangular array the complex Schur-row centering, conditional high-moment estimate and finite-rank partial trace bounds in the [physical block proof](Yin_C_F0356_v6.md#upper-rows) depend on the unchanged independent strict upper coordinates.
The Schur equation at heights \(\eta\ge N^{-31/32}\) thus has the same row error and a new deterministic diagonal error \(O_A(\varepsilon_N)\).
The latter is an additive term in the inverse-block equation, with no division by \(\eta\).
At the fixed positive starting height compactness and positivity identify the same scalar solution; the error tends to zero there and on each guarded grid point.
On the fixed isolating annulus the residual lower bound is independent of \(N\), so the [whole-algebra root isolation and descending grid](Yin_C_F0356_v5.md#weak-law) still give a constant upper bound on the physical diagonal resolvent blocks, with arbitrary polynomial failure.
This proves the needed triangular-array estimate directly without an upper bound on censored raw moments uniform in \(N\).

Let \(H_*\) have the same drift and strict upper entries with all diagonal noise set to zero.
Running exactly the same Schur and annulus proof with zero diagonal term gives this same block bound for \(H_*\).
It uses the original positive support difference only through the algebraic exclusion of a common anticommuting direction in the variance map of the fixed coefficients.
The separate matrix \(H_*\) need not have an active endpoint law of its own.
In particular, for \(a=N^{-31/32}\), \(b=N^{-1/3}\) and \(P=\mathbf1_{[-b,b]}(H_*-E)\) in the original energy notation, \(PD_iP|_{\operatorname{ran}P}\) has norm \(O(b)\) for every \(i\) with arbitrary polynomial failure.
This follows directly from \(\mathbf1_{[-b,b]}(H_*-E)\le2b\operatorname{Im}(H_*-E-ib)^{-1}\).
The projection \(P\) depends only on the upper entries and is independent of all candidate endpoints and marks.

<a id="energy-leakage"></a>
## Path-wide diagonal energy and available sites

At each site let \(z_i^*(N)\) be the largest Euclidean norm of its possible censored raw tuples: either the two bounded candidates if active, or its single censored residual tuple if inactive.
For fixed \(g\) and coefficients,
\[
  D_{\rm tot}=N^{-1}\sum_i (z_i^*(N))^2,\qquad
  \mathbb E D_{\rm tot}\le C .
\]
Indeed the active candidates are bounded, and the inactive law multiplied by its mixture probability is dominated by the original joint measure; censoring only decreases its Euclidean norm.
If no inactive component is used, only the bounded candidates enter.
The path-wide energy event \(D_{\rm tot}\le N^{1/4}\) therefore fails with probability \(O(N^{-1/4})\).
It is a single event for the whole auxiliary path, known when all candidate tuples are drawn and independent of the order conditional on the active sites and those tuples.
We charge its unconditioned probability directly, without dividing by the probability of any central count pair.

Write \(H_q\) for the censored path state at \(q\) flips and \(V_q=\operatorname{ran}\mathbf1_{[-2a,2a]}(H_q-E)\).
The original sampled-state diagonal-block bound above transfers to every central \(r,q\) with arbitrary polynomial failure by the [two-count argument](Yin_C_F0356_v6.md#endpoints).
This transfer applies also to the \(O(Na)\) near-count bound, the \(O(a)\) upper bound on the individual site compressions of the near projection, and the dyadic-height counts needed at the two endpoints.
The [Bernoulli selector proof](Yin_C_F0356_v6.md#available) for \(P\) applies unchanged to the original independent active-lower labels, whose law precedes censoring.
Transfer that guard in the same way: at every central state the still-lower sites \(J_q\) capture a fixed fraction of the norm on \(\operatorname{ran}P\).
Only these arbitrary-polynomial-failure guards are divided by central count probabilities.

On the simultaneous block bound, every unit \(v\in V_q\) satisfies \(\max_i\|D_i v\|^2\le Ca\).
Consequently the diagonal perturbation on these vectors obeys, at every central state,
\[
  \|(H_q-H_*)v\|^2
    \le \frac{C_A}{N}\sum_i (z_i^*(N))^2\|D_i v\|^2
    \le C_A' a D_{\rm tot}.
\]
This is a norm estimate on the actual near space, not an operator-norm smallness requirement on all channel vectors.
On the path-wide energy event the spectral theorem at \(H_*\) gives
\[
  \|(1-P)v\|
    \le b^{-1}(2a+C\sqrt a\,N^{1/8})
    =O(N^{-5/192})+O(N^{-61/96})=o(1).
\]
Here \(1/3-31/64+1/8=-5/192\) and \(1/3-31/32=-61/96\).
The positive mass on \(J_q\) transfers from \(Pv\) to \(v\), uniformly on the small singular space.

<a id="return"></a>
## Sampling, inertia and return to the original laws

Put \(l=\lceil N^{1/8}\rceil\).
Given a central active count and the current history through \(q\), including all candidates, the next \(l\) positions remain a uniform sample of the still-lower sites.
In particular the path-wide energy bound is measurable before this sample.
On each present-state local and mass guard, the fixed-size sampling proof supplies a lower mass \(c l/N\) simultaneously for all unit vectors of \(V_q\), with arbitrary polynomial conditional failure.
Union over the central positions only after this estimate.
For each eigenvalue visiting the window of radius \(N^{-3}\), the [positive path argument](Yin_C_F0356_v6.md#crossing) then bounds its number of visits by \(l\) on the good paths.
The eligible index bound is unchanged and does not use \(D_{\rm tot}\): conditioned on a central \(r\), its expectation is \(O(Na+(\log N)^{3/2})\) using only the two endpoint near counts, the initial dyadic local estimates and the conditional expected increment trace.
Indeed the increments are the original bounded differences of active endpoints; an inactive diagonal entry never changes along the path.
In the upper bound for visits on good paths, the indicator of the energy event can be discarded when estimating the expectation of the nonnegative number of eligible indices.
The independent binomial stopping count has maximal atom \(O(N^{-1/2})\) for central \(r\).
Thus the contribution of good paths to the probability of a visit at that stopping count is \(O(N^{-1/4})\) by the same exponents as for bounded diagonal laws.
Add the single path-wide energy failure \(O(N^{-1/4})\), the binomial tails and the arbitrary-polynomial local and sampling exceptions before averaging over the auxiliary experiment.
Consequently the censored least-value failure probability is \(O_E(N^{-1/4})\) on each block.
This estimate does not require the energy failure itself to be small after conditioning on every individual \(r,q\).

On the original sample, summing over the fixed number of blocks and undoing the censoring gives failure at most \(C_E N^{-1/4}+b_N\).
Together with (2) this proves (1).
The [polynomially clipped logarithm at finite target](Yin_C_F0186_v40.md#determinant) applies to the actual original centered two-moment model; no clipped log theorem for the possibly noncentered censored matrix is needed.
The normalized clipped value tends almost surely to \(u_E\) under every coupling.
It equals the ordinary logarithm outside the failure event in (1), giving the asserted all-dimension convergence in probability and dyadic almost-sure limit.
The upper bound by the clipped value in every dimension then gives the full-dimension almost-sure limsup.
Fixing the other exponents, the argument for the leakage estimate needed only a path-wide second-moment bound; the high moment requirement on the strict upper coordinates here is exactly that of the preceding physical Schur estimate.
The support difference on the relevant reducing blocks remains necessary for this proof.

## Current assessment
[Selected decision](#decision-two-moment-diagonal-reviewed)

## Assessment history

### Decision two-moment-diagonal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:33 |
| status | open |
| reason | Censoring at a slowly decreasing normalized cutoff permits root isolation while a separate finite-variance energy estimate gives leakage control on every near space of the resampling path. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original two-moment diagonal law](#statement) | All prescribed real energies, fixed support differences on the reducing blocks, high-moment upper inputs, arbitrary finite-variance diagonal tails and the two marginal conclusions. |
| argument | [Cutoff and path comparison](#argument) | Construction of the dyadically summable cutoff, near-space energy transfer, positive crossing and original-law logarithms. |
| support | [Slow cutoff](#censoring) | Uniform in all sufficiently large dimensions with summable original modification probabilities on powers of two. |
| support | [Censored and zero-diagonal comparison matrices](#censored-local) | Deterministically vanishing on-site drift, unchanged strict upper Schur estimates and separate local bound at the reference projection. |
| support | [Physical energy on the thin space](#energy-leakage) | All-path supremum, single unconditioned energy cost, site delocalization and leakage at \(b=N^{-1/3}\). |
| support | [Marginal return](#return) | Positive increments with the same bounded active endpoints, where the path energy is discarded in the expected index bound. |
| dependency | [Support mixture](Yin_C_F0356_v6.md#endpoints) | Original candidate endpoints, binomial count transfer and actual state filtration. |
| dependency | [Complex Schur row](Yin_C_F0356_v6.md#upper-rows) | Unmodified strict upper coordinates with the same moment assumptions. |
| dependency | [Bernoulli selectors](Yin_C_F0356_v6.md#available) | Retained mass of the independent reference subspace on uniformly sampled lower sites. |
| dependency | [Inertia and visit count](Yin_C_F0356_v6.md#crossing) | Conditional expected index count and full finite-size probability bound. |
| dependency | [Isolated-root descent](Yin_C_F0356_v5.md#weak-law) | Macroscopic initialization and guarded descent for the censored triangular array and the reference pencil. |
| dependency | [Clipped determinant](Yin_C_F0186_v40.md#determinant) | Applied only to the original centered finite-variance inputs. |

### Decision two-moment-diagonal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:39 |
| status | proved |
| reason | Censoring at a slowly shrinking normalized height and a single energy bound on the full diagonal path retain enough mass for sign flips with only second moments on the diagonal. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original Wigner pencils](#statement) | All finite upper moments, original second diagonal moments, blockwise scalar drift and sum of squares, and an actual positive support difference. |
| argument | [Original-law proof](#argument) | Slow censoring, physical row estimates, projection leakage, predictable sampling and the full and dyadic logarithmic limits. |
| support | [Leakage of the diagonal noise](#energy-leakage) | The second-moment path-energy exception is charged once under the original representation. |
| dependency | [Diagonal support sampling](Yin_C_F0356_v6.md#endpoints) | Actual support components and random positive increments on each channel block. |
| review | [Independent finite-variance diagonal review](../audits/reviews/Yin_R_F0364_v7.md#two-moment-diagonal-whole-proof) | The complete original-law argument and its marginal, dyadic and arbitrary-coupling consequences. |
