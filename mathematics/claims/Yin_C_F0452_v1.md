---
author: Yin
---

# Recovering the ordinary singular spaces from the second logarithm onward

<a id="statement"></a>
## Near full precision for all the lower thresholds

Use the [common Schur notation and model](Yin_C_F0451_v1.md#statement), with its [disks and numbers](Yin_C_F0451_v1.md#disks).
Fix \(R<\infty\) positive and a sufficiently small fixed \(0<\eta<10^{-4}\).
For any coupling, almost surely for large \(n\), there is a fixed space \(U\subset\mathbb C^O\) of dimension at most \(25\eta n\), and such a space also for \(S^{\mathsf T}\).
The same spaces work for all retained disks at this size.

On a subset of each retained \(D\) of relative area tending to one uniformly, let \(Y_i\) be the span of the first \(i\) right singular vectors of \(S\) in any ordered singular bases.
For \(1\le i\le h\), set \(t_i=\ell_{\max(2,i)}\).
Then
\[
       \sup_{\substack{v\in Y_i\\ \|v\|=1}}
                     \operatorname{dist}(v,U)
               \le \exp\{-t_i+C_\eta(n/b^2+t_i/b)\}.                  \tag{1}
\]
The corresponding assertion holds for \(S^{\mathsf T}\) on that same subset with its own space.
We may restrict throughout to points where the estimates (2)–(3) of the disk result hold and \(\sum_{j\le N}\ell_j\le nb^2\).
The latter restriction may require discarding further disks of total area tending to zero.
For any selection of lattice values satisfying the disk tests one can make these choices, allowing the spaces to depend on the selection.
This is the higher-index estimate for the [two projected measurements](Yin_C_F0448_v1.md#statement) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## The graph estimate with larger row bounds

We need a minor extension of the [additive precision estimate](Yin_C_F0449_v1.md#statement), also for the restricted source sets, labels and lost tests there.
Allow the all-site bound on the two-vectors to be \(e^{2b^3}\), keeping the two constant bounds and directional tests on the good sites, and the polynomial bounds on the edge weights and their reciprocals.
The certificate and the [analytic conclusion](Yin_C_F0449_v1.md#analytic) still hold.

In fact every candidate offset is now bounded by \(e^{3b^3}\) for large \(n\), and the multipliers by \(e^{4b^3}\), by projection onto directions with a fixed lower norm.
In the [two recovery iterations](Yin_C_F0449_v1.md#proof) take the factor \(Q=e^{C b^3}\).
This suffices in the [intersection formulas](Yin_C_F0429_v1.md#formulas) since each operation there has fixed degree and uses only the same transverse bounds or the explicit weak threshold for its denominator.
In the notation of those iterations, \(H_1\log Q=o(\sigma)\) and \(H_0\log Q=o(g)\).
The two final errors and the additional extension therefore still meet the bound \(e^{-t+g/5}\).
In the [count of signs](Yin_C_F0449_v1.md#count) the degrees and numbers of variables are unchanged, the precision margin \(g\) absorbs \(O(b^3)\) in every wedge test and the nets in the graph argument are only on good rows.
The move and split probabilities are independent of the vector bounds.
In the analytic conclusion the coefficients of the lists involve only the weight ratios, while the analytic columns and basis changes have their own explicit bounds.
This proves the extension.

<a id="pivot"></a>
## Simultaneous pivot tests

Put
\[
                     G=n/b^{12},\qquad l=n/b^{25},\qquad w=n/b^{40}.
\]
At \(2\le j\le m\), consider three lattice values \(v_{j-1},v_j,v_{j+1}\) with
\[
      t=v_j-v_{j-1}\in[n/b^2,nb^2],\qquad
                      t-(v_{j+1}-v_j)^+\ge G .                        \tag{2}
\]
For the moment use just the three corresponding disk estimates (2) of the disk result.

Use the graph certificate with \(u=1/2,\ \delta=\chi=1/50,\ \zeta=1/200\), the present \(\eta\) and threshold \(t-G/10\), in the permitted range.
Use constant labels and as many identical copies of a test as required, with no losses.
Fix \(\kappa<\varepsilon/20\) in the [ordinary normalization](Yin_C_F0450_v1.md#statement), where \(\varepsilon\) is the site tolerance of the graph result.
Use its fixed constants in the graph implication, enlarging the upper and decreasing the lower as needed.

To justify simultaneity, use the [independent mark representation](Yin_C_F0441_v1.md#statement) and reveal the candidate data, the diagonals, then marks touching \(A\), then those touching \(T\), then all those outside the graph induced on \(V_0\).
Each set of marks exposed at a step is determined before this step, using the previously exposed data.
Thus inside \(V_0\) the original product mark law remains, with the eligible cut bound outside exponentially small failure, and \(O,H,K,d_n,V_0\) are fixed.
When the size or cut prerequisite fails no certificate is claimed.
The cuts on \(V_0\) are inherited from the estimates on all sites.
The two orientations of a marked increment have the required polynomial bounds, also on transposing.

For each specification of a disk, index and triple in (2), take as event on this graph just
\[
                    F_j\le v_j+w,\qquad F_{j-1}\le v_{j-1}+w
                                                    \quad\text{on }D^+ . \tag{3}
\]
Use the conditional certificate with failure mass less than \(n^{-20}\) in the original product law within this event, as in the [local graph application](Yin_C_F0435_v1.md#marks).
The graph conclusion can be used simultaneously for the finite list of all pivots and column pairs.
Indeed the good regions, the families below and their normalizations are Borel, using defaults where undefined, and the needed volume and area tests use continuous minors and integrals of Borel functions.
We pay no separate probability cost per pivot since the implication is universal.
The deterministic list of specifications has size \(n^{1/100+o(1)}\).
The union bound, the site estimates with any fixed failure power and summability give all applications eventually almost surely.
This use of the representation is legitimate in every coupling since each single-size marginal can be extended by the conditional law of its candidate data and marks, using standard Borel spaces.
Equivalently the resulting existence assertions on the original matrices can be checked by finite choices and integration.
No independent-edge assertion is made conditional on (3).

Write \(r'=N-j\).
In the central subdisk of \(D\) of half the radius choose a point \(z_*\) where the three approximations in the disk result hold, avoiding the two finite spectra.
At this point a square pivot \(Y\) of \(S\) of order \(r'\) satisfies
\[
             |p|\ge e^{-2w},\qquad
               p=e^{-v_j-n d_n}\det H\det Y
\]
since \(\log\binom Nj\le m\log n=o(w)\).
Use this pivot for all \(j\) columns of the [adjugate construction](Yin_C_F0435_v1.md#pivot), writing \(Z\) for the resulting matrix on \(O\).
Its nonpivot coordinates form \(p I_j\).
The polynomial entries of \(Z,SZ\) are signed scaled minors or zeros as there, and (3) gives throughout \(D^+\)
\[
                     \|Z\|\le e^{2w},\qquad \|SZ\|\le e^{-t+2w}.        \tag{4}
\]

Use the subset \(\Omega\) of \(D\) where the three approximations hold, the spectra are avoided and \(|p|\ge e^{-l}\).
Its relative area is \(1-O(b^{-15})\).
Indeed \(w-\log|p|\) is nonnegative on \(D^+\) with average at most \(3w\) on the disk about \(z_*\) of twice the radius of \(D\).
On \(\Omega\), the least singular value of \(Z\) is at least \(|p|\), so every column combination has relative residual at most \(e^{-t+2w+l}<\delta_n\) as in the ordinary normalization.

For each pair \(Z'=[Z_1,Z_a]\), \(2\le a\le j\), use the change of basis \(C\) in (3) of the ordinary normalization, with both norms at most \(e^{3l}\), and take rows \(t_i=(Z'C)_i\).
The one-vector assertion there also gives, on all but \(\kappa n\) sites of \(O\) for each vector, coordinates of modulus at least \(e^{-l}\) in the first right and first left unit singular vectors of \(S\).
Indeed \(s_1\le s_j\le e^{-t+2w}\).
Remove their exceptions from \(V_0\), along with the high and low norms of \(t_i\) from the pair assertion, using just one direction for the latter exclusion of small norms.
This gives the required \(G_z\), since the directional test for \(|t_i\wedge y|\) uses the unit column \((y_2,-y_1)^{\mathsf T}\).
All choices can be Borel using ordered singular bases.

<a id="row"></a>
## The alternative rows

Throughout \(\Omega\), \(s_j/s_{j+1}\le e^{-G+4w}\) by (2).
Thus for \(i\in G_z\) the principal matrix \(Y^{(i)}\) deleting \(i\) satisfies
\[
              |\det H|\ \|\textstyle\bigwedge^{r'}Y^{(i)}\|
                                       \ge e^{n d_n+v_j-4l}.
\]
In the [exterior product and projection argument](Yin_C_F0435_v1.md#row) each leading exterior vector retains at least the first singular vector's coordinate modulus, hence at least \(e^{-l}\).
The gap bounds the relative error before projection by \(e^{-G+4w}\).

For a supplied alternative \(S'\) at \(i\), let \(U_*\) consist of the \(r'\) leading right singular vectors in decreasing order for this same \(Y^{(i)}\), extended by zeros at \(i\).
Project the coordinate vector at \(i\) off the range of \(S'U_*\), and normalize the result to \(q\).
The volume ratios in the cited argument and (3) give
\[
                  |q_i|\ge e^{-5l},\qquad
          \|q^* S'\|/|q_i|\le e^{-t+5l} .
\]
For the vector \(u\) on \(O\) with entries \(t_i\wedge t_d\), (4) gives
\[
        u_i=0,\qquad \|u\|\le e^{10l},\qquad \|Su\|\le e^{-t+10l}.
\]
The difference \((S'-S)u\) is supported at \(i\).
Testing with \(q\) bounds its modulus by \(e^{-t+17l}\).
Subtract the two estimates for the alternatives of a move and divide by the distinguished weight to obtain the graph input bound \(e^{-t+G/10}\).

Use any \(\lfloor n/2\rfloor\) sources.
Extending \(Z'\) by zero on \(T\), the analytic conclusion with \(\gamma=1/400\) and basis exponent \(3l\) therefore gives a space \(V\) of dimension at most \(n^{1/10}\) and at most \(4\eta n\) axes \(E\) containing \(T\) such that
\[
       \sup_D\|(1-\pi_{\mathbb C^E+V})Z'\|
                                     \le e^{-t+C_\eta(G+t/b)}.         \tag{5}
\]
Each pair uses just one such choice.
Use the same argument for the transpose, with its own pivots and choices.

<a id="common"></a>
## Common spaces and true singular vectors

For the given selection of lattice values use all these pairs on all retained disks where (2) holds.
Lift each ordinary column \(a\) to a vector on all sites using \(-H^{-1}X_{T,O}a\) on \(T\) at all points off the spectra.
This does not change its distance estimate in (5), and its full residual is \(Sa\) on \(O\), zero on \(T\).
Use the [exterior row inequality](Yin_C_F0434_v1.md#random) with initial set \(T\) and parameter \(\lfloor10\eta n\rfloor\), taking \(\eta\) sufficiently small.
Apply [exception removal](Yin_C_F0434_v1.md#statement) to each pair on its entire disk with error given by (4)–(5).
The resulting spaces share a set of at most \(20\eta n\) axes.
All other dimensions together are bounded by
\[
           O_R(n^{1/100}m^2)\,3(1+n)^{\log_4 3}\,n^{1/10}=o(n).
\]
Take their sum with the common axes and project to \(O\) to obtain \(U\).
The cost \(e^{O(b^2)}\) is absorbed in (5), with \(U\) in place of \(\mathbb C^E+V\), after increasing the constant.
Repeat on the transposed array.
Here and in the normalization use a fixed slightly larger spectral radius than \(R\).

Discard points where \(\sum_{j\le N}\ell_j>nb^2\), of area \(o(1/b)\) in that enlarged disk by (1) of the common Schur result.
Drop disks with discarded fraction above \(1/b\), of total area tending to zero by bounded overlap.
On each remaining disk intersect the other points with the simultaneous approximations (2) of the disk result, taking also all the sets \(\Omega\) just used for both orientations, with one pivot per index and orientation.
This still has relative area tending to one uniformly since \(m=O(b^6)\).

Fix one such point.
Call an index \(2\le j\le m\) a jump if
\[
            \ell_j\ge2n/b^2,\qquad \ell_j-\ell_{j+1}\ge2G .
\]
Since \(\ell_j\le nb^2/2\) for \(j\ge2\), each jump satisfies (2) and \(|\ell_j-t|\le2w\) there.
The \(j\)-dimensional column space \(B_j\) of its \(Z\) satisfies, for each unit \(x\in B_j\),
\[
          \|Sx\|\le e^{-\ell_j+4l},\qquad
          \operatorname{dist}(x,U)
                         \le e^{-\ell_j+C_\eta(G+\ell_j/b)} .           \tag{6}
\]
Indeed the coefficients in \(Z\) have norm at most \(e^l\).
The projection of \(B_j\) onto the span \(Y_j\) of the first \(j\) right singular vectors is an isomorphism with inverse norm at most two.
The component outside \(Y_j\) has norm at most \(e^{-\ell_j+4l}/s_{j+1}\le e^{-2G+4l}\).

Let \(k=\max(i,2)\) and take a unit \(v\in Y_i\).
If there is no jump at or after \(k\), then \(t_i=\ell_k\le 2n/b^2+2mG\), since \(\ell_{m+1}\le nb^2/(m+1)\) and all drops before reaching \(2n/b^2\) are less than \(2G\).
Then (1) is automatic with a sufficiently large constant.
Otherwise start with remainder \(r=v\), \(\|Sr\|\le e^{-t_i}\), and process the jumps from \(k\) on in increasing order.
At jump \(j\) subtract \(x\in B_j\) with the same projection onto \(Y_j\) as \(r\), so \(\|x\|\le2\|r\|\).

At the first jump \(\|r\|=1\le e^{-t_i+\ell_j+2G(j-k)}\).
If a previous jump \(j'\) has just been processed, then \(r\perp Y_{j'}\) and
\[
            \|r\|\le e^{\ell_{j'+1}}\|Sr\|
                    \le e^{\ell_j+2G(j-j'-1)}\|Sr\| .
\]
Thus by (6) an upper bound for \(\|Sr\|\), starting with \(e^{-t_i}\), need only be multiplied at each subtraction by \(3e^{4l+2Gd}\), where \(d=j-k\) in the first step and \(d=j-j'-1\) subsequently.
These \(d\)'s sum to at most \(m\).
Throughout we have \(\|Sr\|\le e^{-t_i+O(mG)}\) and each subtracted \(x\) has distance at most \(e^{-t_i+C_\eta(mG+t_i/b)}\) from \(U\).
After the last jump \(j\), \(\ell_{j+1}\le2n/b^2+2mG\) by the no-jump estimate.
Consequently the final remainder has norm at most \(e^{-t_i+O(n/b^2+mG)}\).
Sum these bounds using \(mG=o(n/b^2)\).
This proves (1), including the assertion for the transpose by the same argument.

## Current assessment

[Selected decision](#decision-spaces-reviewed)

## Assessment history

### Decision spaces-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:27 |
| status | open |
| reason | The column estimates on every large gap, successive subtraction and exterior rows yield one pair of small spaces. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Recovery from the second logarithm](#statement) | Two common spaces and error on the true singular flags. |
| argument | [Larger bounds](#proof) | Extension to ordinary bases after removal of arbitrary diagonal sites. |
| support | [Pivots](#pivot) | Conditional certificates and simultaneous holomorphic columns. |
| support | [Alternative rows](#row) | Projected volumes and precision after changing one star. |
| support | [Recovery](#common) | Exterior rows, area selections and losses summed on disjoint index intervals. |
| dependency | [Common Schur notation and model](Yin_C_F0451_v1.md#statement) | Model, sites and integrated bound for the sum of all negative logarithms. |
| dependency | [Disks and numbers](Yin_C_F0451_v1.md#disks) | Lattice, cover, upper estimates and typical singular value levels. |
| dependency | [Two projected measurements](Yin_C_F0448_v1.md#statement) | Target use of the two spaces. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar research context. |
| dependency | [Additive precision estimate](Yin_C_F0449_v1.md#statement) | Marked graph parameters, certificate and lost tests. |
| dependency | [Analytic conclusion](Yin_C_F0449_v1.md#analytic) | Analytic conclusion for two columns. |
| dependency | [Two recovery iterations](Yin_C_F0449_v1.md#proof) | Quantitative lengths and costs of the two iterations. |
| dependency | [Intersection formulas](Yin_C_F0429_v1.md#formulas) | Elementary operations and denominators. |
| dependency | [Count of signs](Yin_C_F0449_v1.md#count) | Validation with the larger row bound. |
| dependency | [Ordinary normalization](Yin_C_F0450_v1.md#statement) | Single and paired normalization and deterministic exposure scheme. |
| dependency | [Independent mark representation](Yin_C_F0441_v1.md#statement) | Independent marks and eligibility. |
| dependency | [Local graph application](Yin_C_F0435_v1.md#marks) | Conditional use of simultaneous certificates on a finite list. |
| dependency | [Adjugate construction](Yin_C_F0435_v1.md#pivot) | Adjugates and signed polynomial minor identities. |
| dependency | [Exterior product and projection argument](Yin_C_F0435_v1.md#row) | Projected exterior vectors, volume ratios and the off-row cancellation. |
| dependency | [Exterior row inequality](Yin_C_F0434_v1.md#random) | Exterior inequality uniform in the initial exceptional set. |
| dependency | [Exception removal](Yin_C_F0434_v1.md#statement) | Dimension and precision of the common space after eliminating varying axes. |

### Decision spaces-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:32 |
| status | proved |
| reason | The pivot bounds and successive subtraction give the two common spaces, at the second loss when the first index is tested. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Recovery from the second logarithm](#statement) | Two common spaces and error on the true singular flags. |
| argument | [Larger bounds](#proof) | Extension to ordinary bases after removal of arbitrary diagonal sites. |
| support | [Pivots](#pivot) | Conditional certificates and simultaneous holomorphic columns. |
| support | [Alternative rows](#row) | Projected volumes and precision after changing one star. |
| support | [Recovery](#common) | Exterior rows, area selections and losses summed on disjoint index intervals. |
| dependency | [Common Schur notation and model](Yin_C_F0451_v1.md#statement) | Model, sites and integrated bound for the sum of all negative logarithms. |
| dependency | [Disks and numbers](Yin_C_F0451_v1.md#disks) | Lattice, cover, upper estimates and typical singular value levels. |
| dependency | [Two projected measurements](Yin_C_F0448_v1.md#statement) | Target use of the two spaces. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar research context. |
| dependency | [Additive precision estimate](Yin_C_F0449_v1.md#statement) | Marked graph parameters, certificate and lost tests. |
| dependency | [Analytic conclusion](Yin_C_F0449_v1.md#analytic) | Analytic conclusion for two columns. |
| dependency | [Two recovery iterations](Yin_C_F0449_v1.md#proof) | Quantitative lengths and costs of the two iterations. |
| dependency | [Intersection formulas](Yin_C_F0429_v1.md#formulas) | Elementary operations and denominators. |
| dependency | [Count of signs](Yin_C_F0449_v1.md#count) | Validation with the larger row bound. |
| dependency | [Ordinary normalization](Yin_C_F0450_v1.md#statement) | Single and paired normalization and deterministic exposure scheme. |
| dependency | [Independent mark representation](Yin_C_F0441_v1.md#statement) | Independent marks and eligibility. |
| dependency | [Local graph application](Yin_C_F0435_v1.md#marks) | Conditional use of simultaneous certificates on a finite list. |
| dependency | [Adjugate construction](Yin_C_F0435_v1.md#pivot) | Adjugates and signed polynomial minor identities. |
| dependency | [Exterior product and projection argument](Yin_C_F0435_v1.md#row) | Projected exterior vectors, volume ratios and the off-row cancellation. |
| dependency | [Exterior row inequality](Yin_C_F0434_v1.md#random) | Exterior inequality uniform in the initial exceptional set. |
| dependency | [Exception removal](Yin_C_F0434_v1.md#statement) | Dimension and precision of the common space after eliminating varying axes. |
| review | [Independent review](../audits/reviews/Yin_R_F0456_v1.md#finding) | Full precision estimates, conditional certificates, Borel selections, dimension and recovery of both flags. |
