---
author: Yin
---

# Hermitian pencils with a positive difference in the physical diagonal support

<a id="statement"></a>
## Entry laws, coefficients and limits

Fix a finite number \(g\) of independent Hermitian Wigner colors.
In color \(j\) each strict upper entry has law \(\xi_j/\sqrt N\), with \(\mathbb E\xi_j=0\) and \(\mathbb E|\xi_j|^2=1\); the diagonal has law \(\zeta_j/\sqrt N\), real and centered.
All the strict upper and diagonal coordinates are independent within each size, and the lower entries are their Hermitian reflections.
The upper laws may be real or complex with dependent real and imaginary parts.
Assume that all these fixed raw laws have moments of every finite order; bounded laws are included.
There is no independence assumption between sizes.

Let \(A_0,\ldots,A_g\) be fixed Hermitian coefficients of size \(m\), and \(\mu\) the joint raw diagonal law of \((\zeta_1,\ldots,\zeta_g)\) at one site.
Suppose the channel space has an orthogonal decomposition into finitely many common reducing subspaces on each of which
\[
  A_{0,\ell}=a_\ell I,\qquad \sum_j A_{j,\ell}^2=v_\ell I,\quad v_\ell>0,
  \qquad
  \sum_j(x^+_{j,\ell}-x^-_{j,\ell})A_{j,\ell}>0
\]
for some \(x^+_\ell,x^-_\ell\in\operatorname{supp}\mu\).
Different blocks may use different support points.
For \(H_N=A_0\otimes I_N+\sum A_j\otimes W_j\), \(H_\infty=A_0+\sum A_j\otimes s_j\) with free standard semicirculars, and \(\tau_m=\operatorname{tr}_m\otimes\tau\), the proposed estimate at each prescribed real \(E\) is
\[
       \Pr\{s_{\min}(H_N-EI)\le N^{-3}\}\le C_E N^{-1/4}
       \quad(N\text{ sufficiently large}).                              \tag{1}
\]
The constants can depend on the fixed coefficient blocks, laws and energy.
Writing \(u_E=\log\Delta_{\tau_m}(H_\infty-E)\), the ordinary normalized logarithm \((mN)^{-1}\log|\det(H_N-EI)|\) converges in probability to the finite \(u_E\).
Under every allowed coupling it converges almost surely to \(u_E\) along \(N=2^k\), and its full-dimension almost-sure limsup equals \(u_E\).
The event is for fixed data and energy.
The support condition allows some diagonal laws to be identically zero when the remaining coordinates give a strictly positive difference on the block.
It excludes a deterministic joint diagonal tuple.
The conclusions include the [positive sign-word theorem](Yin_C_F0356_v5.md#statement) for its original input laws.

<a id="argument"></a>
<a id="upper-rows"></a>
## Complex upper coordinates in the physical Schur row

Work on one irreducible summand of a specified block, with dimensions, coefficients and support points fixed, and subtract its scalar drift.
The [free-law and boundary-root calculation](Yin_C_F0356_v5.md#dyson-roots) uses positivity of a real linear combination of the \(A_j\) only to exclude a common anticommuting direction.
The stated support difference supplies this combination.
The same shifted semicircle, isolated scalar root at each real energy including the edges, and fixed-positive-height Dyson uniqueness on the full channel algebra follow.
We check the probabilistic inputs for descending from that height.

In the Schur row at physical site \(i\), let \(x\) consist of the full complex coordinates as they occur in the column \(H_{li}\), using their conjugates on the reflected part.
They are independent centered variables with unit absolute second moment.
As in the [block coefficient map](Yin_C_F0356_v5.md#weak-law), an entry \(u,v\) of the row quadratic form conditional on the principal deletion is \(x^*D x\), with \(D=N^{-1} L_u^*G^{(i)}L_v\) and \(\|D\|_{\rm HS}\le C_A\|G^{(i)}\|_{\rm HS}/N\).
Its conditional expectation is \(\operatorname{Tr}D\); this only pairs a coordinate with its own complex conjugate.

For any fixed \(p\ge2\) and independent centered scalar complex variables with uniformly bounded \(p\)-th moments,
\(\|\sum a_lx_l\|_{L^p}\le C_p\|a\|_2\).
To see this, compare by conditional Jensen to \(x_l-x_l'\) with an independent copy, insert independent fair signs by symmetry, and apply the scalar sign moment bound to the real and imaginary parts.
The \(L^{p/2}\) triangle inequality for the sum of squared coefficient magnitudes times \(|x_l-x_l'|^2\) gives the result.
For the off-diagonal part of the quadratic form, a random split of the index set represents the ordered sum as four times the average of sums from the first class to the second.
Conditional Jensen, two applications of the linear bound and the same squared-norm inequality bound its \(L^p\) norm by \(C_p\|D\|_{\rm HS}\).
For the diagonal part, the centered variables \(|x_l|^2-1\) are independent with fixed \(p\)-moment bounds from the raw \(2p\)-moments.
The linear estimate bounds this part by \(C'_p(\sum_l|D_{ll}|^2)^{1/2}\).
These estimates do not split the real and imaginary coordinates of any one entry into independent variables.

At all \(O(N^4)\) grid heights of the [bounded-block argument](Yin_C_F0356_v5.md#weak-law), all sites and the fixed number of channel entries, the centered error is thus at most \(N^{1/128}\|G^{(i)}\|_{\rm HS}/N\) outside \(O_D(N^{-D})\) for each fixed \(D\).
Choose a fixed moment order \(p>128(D+7)\), apply conditional Markov with the displayed minor-dependent threshold, then take the union.
For bounded laws the same proof uses only their bounded raw-coordinate moment estimates.
For a fixed \(0<\delta<1/6\), all raw diagonal magnitudes are at most \(N^\delta\) outside arbitrary polynomial failure by a union bound and a sufficiently large fixed moment.
Thus the on-site fluctuation is \(O_A(N^{-1/2+\delta})\) on this separate guard.
Under a fixed norm bound for the full diagonal resolvent blocks, finite-rank deletion and Ward give \(\|G^{(i)}\|_{\rm HS}^2=O_m(N/\eta)\) at \(\eta\ge N^{-31/32}\).
The centered row error is then \(O(N^{-1/128})\) uniformly at these guarded heights.
There is also a partial-trace replacement error \(O_m((N\eta)^{-1})\).
The fixed-height compactness, weighted Dyson uniqueness, isolating annulus and \(N^{-4}\)-mesh descent in that proof now yield
\[
  \max_i\|((H_N-E-i\eta)^{-1})_{ii}\|\le C_E,\qquad
  N^{-31/32}\le\eta\le2,                                                \tag{2}
\]
with arbitrary polynomial failure on the block.
The root isolation is in the full matrix algebra, so no transpose symmetry of a complex physical resolvent is needed.

<a id="endpoints"></a>
## The original diagonal distribution on a monotone path

Choose disjoint bounded neighborhoods \(O_\pm\) of the two support points so that for every \(y^\pm\in O_\pm\),
\[
  cI\le B(y^+,y^-):=\sum_j(y^+_j-y^-_j)A_j\le CI
\]
on this block, for fixed \(C\ge c>0\).
Let \(\alpha=\min(\mu(O_-),\mu(O_+))>0\), \(p=2\alpha\), and let \(\mu_\pm=\mu(\cdot\mid O_\pm)\).
Then \(\mu-\alpha\mu_--\alpha\mu_+\) is nonnegative with mass \(1-p\).
Independently at the physical sites use the following sampling and keep it independent of the upper entries.
Choose a Bernoulli-\(p\) active indicator at each site.
At inactive sites draw the normalized residual law, omitting this branch when \(p=1\).
At active sites draw both endpoints with laws \(\mu_-,\mu_+\) independently, then choose one by an independent fair coin.
The observed diagonal tuple has exactly law \(\mu\), also when either neighborhood contains a continuum or when unchosen endpoints have positive probability of coinciding across sites.
Active and inactive labels here are auxiliary and in general are not determined by the observed tuple.

Equivalently, let \(r\) be the number of active sites, choose their uniform random order independently of the endpoint values, and, conditional on \(r\), draw \(Q\sim{\rm Bin}(r,1/2)\) independently of the whole path and its other data.
At state \(q\) the first \(q\) sites in this order use their upper endpoints and the remaining active sites \(J_q\) use their lower endpoints.
The terminal choice \(H_Q\) therefore reproduces the original law.
A flip at site \(i\) changes the matrix by \(B_i\otimes e_i e_i^*/\sqrt N\), where \(cI\le B_i\le CI\) holds for every possible realization of both endpoints.

Use the [central binomial intervals](Yin_C_F0356_v2.md#argument) around \(pN\) for \(r\) and \(r/2\) for \(Q\), with radii \(\sqrt{6N\log N}\) and \(\sqrt{6r\log N}\), respectively, and write \(q_-,q_+\) for the rounded latter endpoints.
If \(p=1\) take just \(r=N\).
Their discarded probability is \(O(N^{-10})\).
Each central integer pair has joint probability at least \(N^{-K_p}\), and \(\sup_q\Pr(Q=q\mid r)\le C_p/\sqrt N\) for central \(r\).
These follow from the binomial tail inequality and Stirling's formula, since \(p\) is fixed.
Conditional on \(r\), the law at deterministic \(q\), including its remaining set \(J_q\), is exactly the law of the augmented original sample conditioned on its two counts \(r,Q=q\).
A guard with arbitrary polynomial failure for that augmented sample therefore has arbitrary polynomial failure separately at every central state, still so after a polynomial union.
This comparison averages over the active set, endpoint values and upper entries, and does not divide by the probability of a particular endpoint realization.
For unbounded diagonal laws one may additionally guard that all candidate site values have magnitude at most \(N^\delta\).
The two endpoint draws are bounded and the normalized residual measure, when present, is dominated by \(\mu/(1-p)\).
This path-wide guard likewise has arbitrary polynomial failure.

<a id="available"></a>
## Remaining sites before sampling each next batch

Set \(a=N^{-31/32}\), \(b=N^{-1/3}\), \(l=\lceil N^{1/8}\rceil\), and \(D_i=I_{m'}\otimes e_i e_i^*\) for current block size \(m'\).
Let \(H_*\) have the same drift and upper entries with all physical diagonal noise removed.
It is independent of every active/minus selector; on the raw diagonal guard its difference from any path state has norm \(O(N^{-1/2+\delta})=o(b)\).
For \(P=\mathbf1_{[-b,b]}(H_*-E)\), (2) at \(b\) under the original sampling implies \(\max_i\|P D_iP\|\le Cb\) with arbitrary polynomial failure.
Indeed the resolvent identity bounds \(\|(H_*-E-ib)^{-1}x\|\) by \((1-o(1))^{-1}\|(H_Q-E-ib)^{-1}x\|\); use \(\operatorname{Im}G=bG^*G\) and the spectral projection inequality.
The resulting guard for \(P\) involves only the upper entries.

Under the original augmented sampling the indicators \(U_i\) of being active and at the lower endpoint are independent Bernoulli-\(\alpha\), independent of \(P\).
Condition on each \(P\) satisfying its guard and put \(D'_i=PD_iP|_{\operatorname{ran}P}\).
Then \(\sum_iD'_i=I\) there and \(\sum_i(D'_i)^2\le CbI\).
For \(k=\lceil\log N\rceil\), symmetrizing with independent copies \(U'_i\) and using convexity gives
\[
 \mathbb E\Big\|\sum_i(U_i-\alpha)D'_i\Big\|^{2k}
 \le \mathbb E\Big\|\sum_i(U_i-U'_i)D'_i\Big\|^{2k}
 \le m'N(C' k b)^k .
\]
For the last inequality, condition on the magnitudes of the differences.
Their signs on the nonzero indices are independent fair signs, and the variance sum over these indices is bounded by the same \(CbI\).
Apply the [selfadjoint matrix sign moment inequality](Yin_C_F0356_v1.md#negative-sites) to this conditional sum.
Markov at \(\alpha/2\) gives arbitrary polynomial failure, since \(b=N^{-1/3}\).
Hence the lower sites retain at least \(\alpha I/2\) on \(\operatorname{ran}P\).
This is an original augmented-law guard, so the two-count transfer makes it valid with \(J_q\) at all central states with the same kind of exception.

The near space \(V_q=\operatorname{ran}\mathbf1_{[-2a,2a]}(H_q-E)\) has dimension \(O(Na)\) and diagonal projection blocks of norm \(O(a)\) by (2) and the two-count transfer.
For unit \(v\in V_q\), the spectral theorem at \(H_*\) gives \(\|(1-P)v\|\le(2a+O(N^{-1/2+\delta}))/b=o(1)\).
It follows that \(\sum_{i\in J_q}\|v_i\|^2\ge c_\alpha\).
Fix a central \(r\) and, for the following single step, condition on the active sites, their pre-sampled endpoints, inactive tuples, upper entries and the ordered sites only through position \(q\).
All present-state guards just described are measurable here.
The next \(l\) positions, for \(q\le q_+-l\), form a uniform subset \(I_q\) of \(J_q\) even after all this conditioning.
The [fixed-size sampling estimate](Yin_C_F0356_v1.md#negative-sites) yields, uniformly on the single-state guard and with arbitrary polynomial conditional failure,
\[
 \sum_{i\in I_q}\|v_i\|^2\ge c'_\alpha(l/N)\|v\|^2\qquad (v\in V_q).
\]
Its lower-tail exponent on a fixed unit vector is of order \(l/(Na)\), dominating the sphere-net cost \(O(Na\log N)\) since \(l=N^{1/8}+O(1)\) and \(Na=N^{1/32}\).
The simultaneous good path follows by a union over the states after this conditional bound.
No conditioning on later guards is used for selecting \(I_q\).

<a id="crossing"></a>
## Inertia loss with random positive increments

On the last mass bound the realized increment over these \(l\) positions dominates \(cN^{-1/2}\sum_{i\in I_q}D_i\).
The [min--max splitting](Yin_C_F0356_v1.md#crossings) therefore increases an eigenvalue currently in \([-N^{-3},N^{-3}]\) by at least \(c'(l/N)\min(a,N^{-1/2})>2N^{-3}\).
By monotonicity each eligible index has at most \(l\) visits to the window during the central interval.
Its expected number of eligible indices is controlled by both endpoint near-counts and the negative inertia drop, as in the [two-word crossing argument](Yin_C_F0356_v2.md#crossings).
On the local-law guard of \(K_-=H_{q_-}-E\), shifting its eigenvalues in \([-a,a]\) to \(2a\) changes rank by \(O(Na)\).
The changed \(K'\) obeys \(\operatorname{Tr}|K'|^{-1}=O(N\log N)\) by the same dyadic near-counts.
The deterministic inertia estimate bounds the drop by \(O(Na)+\operatorname{Tr}(\mathcal D|K'|^{-1})\), where \(\mathcal D=H_{q_+}-H_{q_-}\ge0\).

Condition on the preceding filtration through \(q_-\), including every candidate endpoint but no future position.
The \(q_+-q_-\) new sites are uniform in \(J_{q_-}\); each corresponding increment is already bounded above by \(C D_i/\sqrt N\).
Thus
\[
 \mathbb E[\mathcal D\mid\text{past at }q_-]
 \le {C(q_+-q_-)\over \sqrt N(r-q_-)} I .
\]
Apply this inequality only with the initial guard and \(K'\), which are known at that time.
Its contribution to the expected trace is \(O((\log N)^{3/2})\).
The endpoint exceptions and complement of the initial local-law guard have arbitrarily small polynomial cost before multiplying by \(m'N\).
Consequently the expected number of eligible indices for central \(r\) is \(O(Na+(\log N)^{3/2})\).
Finally the binomial \(Q\) is independent of the full path conditional on \(r\).
Its maximal atom times the visit bound gives failure \(O(lN^{-1/2}(Na+(\log N)^{3/2}))+O(N^{-10})=O(N^{-1/4})\).
The blockwise comparison may use separate constructions of the augmented variables for different blocks; the required marginal probability bound is the one for the original shared Wigner sample on each block.
A finite union bound on that sample proves (1).

The [free semicircle logarithm and blockwise trace weights](Yin_C_F0356_v5.md#argument) give \(u_E>-\infty\).
For the whole pencil the [finite-second-moment polynomially clipped logarithm](Yin_C_F0186_v40.md#determinant) at \(N^{-3}\) converges almost surely under every coupling.
It equals the ordinary logarithm outside the event in (1), proving convergence in probability and, by dyadic summability, almost-sure convergence along the dyadic dimensions.
In every dimension the ordinary logarithm is bounded above by the clipped one, so the subsequence limit gives the claimed almost-sure limsup.
This use of finite second moments for logarithmic clipping does not supply the high-moment row or diagonal guards required earlier.

## Current assessment
[Selected decision](#decision-diagonal-support-reviewed)

## Assessment history

### Decision diagonal-support-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:12 |
| status | open |
| reason | Conditional complex row estimates and exact two-component diagonal sampling give a candidate all-energy singular-value floor for the original laws, including nonatomic endpoint components. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Physical endpoint support](#statement) | Fixed Hermitian reducing blocks, upper real or complex entry laws and bounded or all-moment diagonal laws with a positive support difference. |
| argument | [Upper-coordinate proof and complete transfer](#argument) | Complex Schur concentration, original diagonal representation, central conditioning, site sampling and ordinary determinant limits. |
| support | [Complex Schur row](#upper-rows) | Whole complex entry, squared modulus fluctuations, moment orders, physical partial traces and boundary-root descent. |
| support | [Two physical endpoint distributions](#endpoints) | Product mixture and conditioning averaged over augmented random endpoints and site labels. |
| support | [Predictable remaining sites](#available) | Independent Bernoulli selectors, projection concentration, uniform next positions and their near-space mass. |
| support | [Random positive increments](#crossing) | Min--max, conditional trace bound, binomial evaluation, block union and logarithmic limits. |
| dependency | [Scalar-square root isolation](Yin_C_F0356_v5.md#dyson-roots) | Interior, exterior and edge calculation with the positive real support difference. |
| dependency | [Physical block continuation](Yin_C_F0356_v5.md#weak-law) | Fixed-height initialization, compact annulus, simultaneous grid and interpolation. |
| dependency | [Positive summand target](Yin_C_F0356_v5.md#argument) | Semicircular law and normalized direct sum free logarithm. |
| dependency | [Matrix sign moment bound](Yin_C_F0356_v1.md#negative-sites) | Conditional symmetric differences of independent Bernoulli selectors and fixed-size sampling. |
| dependency | [Inertia comparison](Yin_C_F0356_v2.md#crossings) | Deterministic bound on the number of indices eligible over a positive path. |
| dependency | [Ordinary clipped input](Yin_C_F0186_v40.md#determinant) | The finite-target almost-sure limit of each polynomially clipped logarithm. |

### Decision diagonal-support-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:21 |
| status | proved |
| reason | Two separated portions of the original diagonal law give conditional positive flips. Independent whole upper entries control the physical resolvent blocks at every prescribed real energy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive support differences](#statement) | Fixed Hermitian block coefficients, all finite moments of the original entry laws, and original real or complex upper entries. |
| argument | [Complete original-law argument](#argument) | Whole-complex-entry concentration, zero-height root isolation, conditional support endpoints, site sampling and ordinary determinant limits. |
| dependency | [Isolated-root and block input](Yin_C_F0356_v5.md#dyson-roots) | Scalar drift and sum of squares on each irreducible coefficient block. |
| review | [Independent diagonal-support review](../audits/reviews/Yin_R_F0364_v6.md#diagonal-support-whole-proof) | Full proof including nonatomic endpoints, conditioned central states, uniform sign increments and direct-sum couplings. |
