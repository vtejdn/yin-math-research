---
author: Yin
---

# A deterministic disk and a rank-one cofactor test for failure of the first singular estimate

<a id="statement"></a>
## What a macroscopic first loss would imply

Use the [complex Wigner sum model and hypotheses (1)](Yin_C_F0436_v1.md#statement), including the almost-sure truncated logarithm condition on the combined diagonal in the given coupling.
Put
\[
             M(z)=X-zI,\qquad d_n=n^{-1}\sum_i\log^+|X_{ii}|.
\]
If almost-sure convergence of \(n^{-1}\log^-s_1(M)\) to zero in every finite local planar \(L^p\), \(1\le p<\infty\), fails, there are a subsequence of sizes and deterministic data as follows.
Take fixed \(0<r<R<\infty,\ a>0\) and, along the subsequence, centers \(r\le |z_n|\le R\) and real \(v_n\).
Write
\[
                D=\{|z-z_n|<(\log n)^{-300}\},\qquad
                        L=\exp(n d_n+v_n).
\]
Use \(D_t\) for the concentric subdisk of radius multiplied by \(t\).
The normalization \(L\) depends on the sample only through the diagonal.

There are Borel events \(\mathcal F_n\) at the individual sizes of probability at least \(n^{-4}\) satisfying the following, with all errors uniform on these events.

1. The zero-diagonal part satisfies \(\|X^\circ\|\le n^2\).
   On \(D\) one has
\[
       \frac{|\det M|}{L}\le e^{-a n},\qquad
        \frac{\|\bigwedge^{n-j} M\|}{L}\le e^{o(n)}\quad(j=1,2).         \tag{1}
\]
2. At \(z_n\), \(M\) is invertible and there are unit columns \(y,w\) and a scalar \(c\), with \(|c|,1/|c|\le e^{o(n)}\), such that
\[
        \|My\|+\|M^{\mathsf T}w\|+
            \|\operatorname{adj}(M)/L-c y w^{\mathsf T}\|
                                               \le e^{-a n}.           \tag{2}
\]
   We can use Borel choices.
   Off \(o(n)\) sites, both \(|y_i|,|w_i|\ge e^{-o(n)}\).
   For each fixed integer \(k\ge10\) there is \(K_k<\infty\) such that eventually on these events, removing at most \(n/k\) sites leaves a set \(I\) with
\[
           \|y_I\|\ge e^{-o(n)},\qquad
                  \max_{i\in I}|y_i|\le K_k\|y_I\|/\sqrt n .            \tag{3}
\]
3. For every integer \(k\ge10\) there is \(\eta_k>0\) such that the following is impossible eventually on these events.
   Take any fixed set \(E\) of at most \(\eta_k n\) sites and any fixed subspace \(V\) of dimension at most \(n^{1/10}\), both allowed to depend on the sample and disk.
   On at least half the area of \(D_{1/16}\), there is at each point a unit vector \(u\) with
\[
            \|M(z)u\|+\operatorname{dist}(u,\mathbb C^E+V)
                                                     \le e^{-n/k}.      \tag{4}
\]
   The vector can vary arbitrarily with the point.

The statement is a reduction for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It makes no independence assumption on the data remaining after selecting \(\mathcal F_n\).

<a id="loss"></a>
## Locating the loss on a positive area

Work on the common sample paths of the [full-size and compression estimates](Yin_C_F0433_v1.md#compression) and the [integral norm bounds](Yin_C_F0436_v1.md#bounds) on all integer disks.
In particular \(L_M/n=n^{-1}\sum_i\log^-s_i(M)\) is bounded in each such disk in all finite \(L^p\) norms.
Thus the hypothesized failure implies failure with positive probability for disk \(L^1\), by interpolation and countable intersection over integer radii.
We may pass to fixed \(r,R,a\) and \(\delta>0\) such that with positive probability there are infinitely many sizes with
\[
      \left|\{z:r\le|z|\le R,\ \log^-s_1(M(z))\ge 5an\}\right|
                                                                \ge8\delta. \tag{5}
\]
Here set size for planar points means area.
Indeed along any failing path use its disk \(L^2\) bound to remove a small inner disk and to get a positive lower area bound from a positive integral above a sufficiently small threshold.
Then use countably many choices.
By the same countable reduction impose a common finite bound \(K\) eventually on the normalized sum of singular half-powers of \(X^\circ\), still leaving a positive-probability set of such paths.

We use the uniform compression estimate in the following form.
Write \(M_U\) for compression to \(U\), always independent of \(z\).
For any sufficiently small fixed fraction \(\theta>0\), along the indicated paths eventually
\[
     \sup_U \int_{D_{R+4}^{\,0}} L_{M_U}/n\,d^2z
                                    \le C_R e_n+\psi(\theta)+o(1),     \tag{6}
\]
where \(D_{R+4}^{\,0}\) is centered at zero, \(U\) has dimension at most \(3\theta n\) and contains the axes \(|X_{ii}|>1\).
Here \(e_n\to0\) is the truncated logarithm in the hypothesis, and \(\psi(\theta)\to0\) depends only on \(K,R\).
This is (4) in the full-size and compression estimates with the radius and area factor included.

<a id="localization"></a>
## Ruling out confinement at many centers

Fix \(k\ge10\).
Choose a sufficiently small fixed \(\theta>0\) and take the [common exterior set](Yin_C_F0434_v1.md#random) \(S_*\) with fraction \(\theta\).
It contains the required axes and has size at most \(2\theta n\).
Set \(\eta_k=\theta/2\).
Consider the centers in the annulus where some \(E,V\) as in (4) permit (4) on at least half the indicated subdisk.
Select a maximal collection of disjoint open subdisks of this radius at such centers.
It has cardinality \(O_R((\log n)^{600})\) by area, and their doubles cover all those centers.
For each selected disk choose one such \(E,V\).

Use the [reduction of variable exceptions](Yin_C_F0434_v1.md#statement) with \(J=E\setminus S_*\) separately for each selected disk and common set \(S_*\).
Take all triples satisfying (4) in the corresponding disk.
It follows that there is a single subspace \(U\supset\mathbb C^{S_*}\), of dimension at most \(3\theta n\) eventually, with projection error at most \(e^{-n/(2k)}\) for all these unit vectors.
The restriction of \(M\) to \(U^\perp\) has norm bounded by \(n^2+1+R+1\).
The projections into \(U\) have norm at least \(1/2\), so \(s_{\min}(M_U)\le e^{-n/(3k)}\) at all these points for large \(n\).
By disjointness the total area of the selected disks is at most six times \(k\) times the integral on the left of (6) for this \(U\).
The area of their doubles is at most four times as large.
Choose \(\theta\) so small that the total area of the excluded centers is eventually less than \(\delta 2^{-k}\).

These tests give measurable exclusions.
For fixed \(E\), subspaces \(V\) may be represented by orthogonal projections of rank at most \(\lfloor n^{1/10}\rfloor\) on \((\mathbb C^E)^\perp\), a compact set, since projecting \(V\) off \(E\) does not change the sum.
The minimum of the left side of (4) over the unit sphere varies continuously with the data, the point and the projection.
The relative area of the closed sublevel set is upper semicontinuous, by reverse Fatou on the fixed unit disk after rescaling.
Existence of a projection meeting the area threshold is thus a closed test by compactness.
The choices of disks and witnesses in the pathwise proof need not be made measurably.

<a id="exterior"></a>
## Uniform upper bounds around a typical center

Write \(g_j=n^{-1}\log\|\bigwedge^{n-j}M\|-d_n\) for \(j=0,1,2\).
The [subharmonic bounds](Yin_C_F0433_v1.md#disk) give uniform disk upper and \(L^1\) bounds along the paths.
In particular with \(h_n=(\log n)^{-300}\), off area tending to zero on the annulus one has simultaneously
\[
             \sup_{|z-z'|<h_n}g_j(z)\le g_j(z')+o(1)
                                                 \quad(j=0,1,2).        \tag{7}
\]
To see this, average against a smooth nonnegative radial kernel of integral one scaled to radius \(h_n^{1/4}\).
As in the [mesh estimate (6)](Yin_C_F0436_v1.md#mesh), the average majorizes the function, the nonnegative difference has integral \(O(h_n^{1/4})\) on the annulus, and the averaged function has derivative \(O(h_n^{-3/4})\) nearby.
Use Markov for the differences at the centers, then compare the averages on the entire radius \(h_n\).
This gives (7), for instance with total error bounded by \(h_n^{1/10}\) at large sizes.
Delete also centers where \(|g_1|>\log n\), costing vanishing area.
By [the second singular estimate](Yin_C_F0433_v1.md#statement), \(g_2-g_1\le o(1)\) outside a set of area tending to zero, in the sense that for each fixed positive tolerance the violating area tends to zero.

At a center \(z'\) from (5) with these bounds, round \(n g_1(z')\) to the nearest multiple \(v\) of \(n/\log n\).
Use \(|v|\le n(1+\log n)\).
For \(L=\exp(n d_n+v)\), (7) gives the two upper estimates in (1), with the determinant even bounded by \(e^{-4an} L\), since \(g_1-g_0\ge5a\) at the center.
At \(z'\), \(\|\operatorname{adj}(M)\|/L=\exp(o(n))\) in the two-sided sense.
The ratio of the second to the first singular value in **decreasing** order of the adjugate is \(s_1(M)/s_2(M)\le e^{-5an+o(n)}\) there.
Use the leading term in the singular value decomposition to get (2), with unit right and conjugated left bottom vectors of \(M\).
We omit the finite spectrum.
The vectors can be chosen by normalized coordinate projections onto the right singular space, followed by the matching left vector.
They give both residuals of norm \(s_1(M)\).
For a fixed tolerance on \(g_2-g_1\) sufficiently small compared with \(a\), this construction already gives the error bound of (2).

<a id="vectors"></a>
## Keeping most coordinates and trimming the high ones

For each integer \(k\ge10\) take the [one-column normalization](Yin_C_F0432_v1.md#statement) on \(D_{R+2}^{\,0}\) with \(\kappa=1/(10k)\), residual exponent \(a\), and \(0<\rho<\min(a/8,1/(10k))\).
Choose its fractions small enough that \(|T|<n/(10k)\) and that (6) on \(T\) discards less than \(\delta 2^{-k}\) area eventually when excluding points \(s_{\min}(M_{T,T})< e^{-\rho n}\).
Indeed each such point costs at least \(\rho\) in normalized negative loss, and (6) tends to zero with the fraction after taking the limsup.
All the simultaneous estimates for fixed choices hold eventually along almost every path, including the norm test.

On the remaining centers from (5), apply the normalization to \(y\) and to \(\bar w\) for \(M^*\).
For each of \(y,w\), outside \(T\) all but \(\kappa n\) coordinates have modulus at least \(e^{-5\rho n}\) eventually by the fixed lower constant and the upper bound on the scaling.
Thus outside at most \(n/k\) sites both original vectors have modulus at least \(e^{-n/k}\).
For \(y\), also remove the at most \(\kappa n\) sites outside \(T\) violating the fixed upper coordinate bound in that same scaling.
Take \(I\) to consist of the remaining sites outside \(T\) satisfying both scaled bounds for \(y\).
They number at least \(n-n/k\).
Since all the scaled moduli on \(I\) lie in a fixed positive interval, its ratio of endpoints gives (3) with some \(K_k\).
Here the lower norm in (3) can be taken \(e^{-n/k}\) at this fixed step.
After imposing the coordinate lower tests at every finer fixed tolerance along the sequence, the same sets have the asserted \(e^{-o(n)}\) lower norm, simply by intersection with those large sets of visible sites.

<a id="selection"></a>
## Choosing the centers before the configurations

At a fixed integer stage \(h\ge10\) require (1) and (2) with each upper \(e^{o(n)}\) and reciprocal bound replaced by \(e^{n/h}\), retaining the fixed \(e^{-an}\) errors.
Require the coordinate bounds \(e^{-n/h}\) except on at most \(n/h\) sites, (3) with the above fixed-step lower bound for \(10\le k\le h\), and the exclusions of (4) for all these \(k\).
Use the norm test, invertibility at the center and the Borel vector choices already described.
All are single-size tests.
The disk suprema can use a countable dense set after rescaling.

With positive probability infinitely many sizes admit at least \(\delta\) area of centers in the annulus passing these tests for some listed lattice value at each center.
Indeed on the selected paths take the infinitely many sizes from (5).
The discarded areas from (6) sum to at most \(2\delta\sum_{k\ge10}2^{-k}\) for the finitely many tests eventually, and other area losses tend to zero at fixed stage by (7) and the second singular estimate.
Use tolerance below \(\min(a,1/(4h))\) there.
Consequently for infinitely many sizes the single-size event of at least this area has probability at least \(n^{-2}\), by the first Borel–Cantelli lemma.
Integrate over the annulus and sum over the \(O((\log n)^2)\) lattice values.
For each such sufficiently large size there is a deterministic center and lattice value giving probability at least \(n^{-4}\) for the tests.
Choose one increasing size for each successive stage.
This gives the claimed sequence and the stated uniform interpretations of the bounds.

## Current assessment

[Selected decision](#decision-failure-reviewed)

## Assessment history

### Decision failure-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:38 |
| status | open |
| reason | A positive-area first loss would provide a polynomial event on one deterministic disk. A single compression over disjoint witness disks prevents concentration in small subspaces. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A disk for the first loss](#statement) | Subsequence with controlled exterior products, visible rank-one cofactors and exclusion of small compressions. |
| argument | [Positive area](#loss) | Full proof starting with the pathwise norm bounds and the selection of constants. |
| support | [Counting confined centers](#localization) | A disjoint collection and common subspace, with measurable tests. |
| support | [Exterior products](#exterior) | Uniform upper bounds around a variable center and the rank-one approximation. |
| support | [Visibility and trimming](#vectors) | Simultaneous center choices at finitely many tolerances. |
| support | [Single-size events](#selection) | Choice of deterministic centers and lattice values by integration. |
| dependency | [Complex Wigner sum model and hypotheses (1)](Yin_C_F0436_v1.md#statement) | Precise model and coupled diagonal hypothesis. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar singular loss question. |
| dependency | [Full-size and compression estimates](Yin_C_F0433_v1.md#compression) | Half-power, norm and compression estimates with constants from a fixed path bound. |
| dependency | [Integral norm bounds](Yin_C_F0436_v1.md#bounds) | Disk bounds for the total normalized singular logarithm. |
| dependency | [Common exterior set](Yin_C_F0434_v1.md#random) | Common set under the Wigner hypotheses. |
| dependency | [Reduction of variable exceptions](Yin_C_F0434_v1.md#statement) | Joint approximation of all localized unit vectors. |
| dependency | [Subharmonic bounds](Yin_C_F0433_v1.md#disk) | Uniform subharmonic and integral estimates. |
| dependency | [Mesh estimate (6)](Yin_C_F0436_v1.md#mesh) | Quantitative smoothing bound. |
| dependency | [The second singular estimate](Yin_C_F0433_v1.md#statement) | Almost-sure planar estimate for the second singular value. |
| dependency | [One-column normalization](Yin_C_F0432_v1.md#statement) | One-column visibility and upper caps on both sides. |

### Decision failure-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:44 |
| status | proved |
| reason | The independent review confirms that failure in area yields a deterministic sequence of disks with uniform bounds on events of polynomial probability. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A disk for the first loss](#statement) | Subsequence with controlled exterior products, visible rank-one cofactors and exclusion of small compressions. |
| argument | [Positive area](#loss) | Full proof starting with the pathwise norm bounds and the selection of constants. |
| support | [Counting confined centers](#localization) | A disjoint collection and common subspace, with measurable tests. |
| support | [Exterior products](#exterior) | Uniform upper bounds around a variable center and the rank-one approximation. |
| support | [Visibility and trimming](#vectors) | Simultaneous center choices at finitely many tolerances. |
| support | [Single-size events](#selection) | Choice of deterministic centers and lattice values by integration. |
| dependency | [Complex Wigner sum model and hypotheses (1)](Yin_C_F0436_v1.md#statement) | Precise model and coupled diagonal hypothesis. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar singular loss question. |
| dependency | [Full-size and compression estimates](Yin_C_F0433_v1.md#compression) | Half-power, norm and compression estimates with constants from a fixed path bound. |
| dependency | [Integral norm bounds](Yin_C_F0436_v1.md#bounds) | Disk bounds for the total normalized singular logarithm. |
| dependency | [Common exterior set](Yin_C_F0434_v1.md#random) | Common set under the Wigner hypotheses. |
| dependency | [Reduction of variable exceptions](Yin_C_F0434_v1.md#statement) | Joint approximation of all localized unit vectors. |
| dependency | [Subharmonic bounds](Yin_C_F0433_v1.md#disk) | Uniform subharmonic and integral estimates. |
| dependency | [Mesh estimate (6)](Yin_C_F0436_v1.md#mesh) | Quantitative smoothing bound. |
| dependency | [The second singular estimate](Yin_C_F0433_v1.md#statement) | Almost-sure planar estimate for the second singular value. |
| dependency | [One-column normalization](Yin_C_F0432_v1.md#statement) | One-column visibility and upper caps on both sides. |
| review | [Independent review](../audits/reviews/Yin_R_F0448_v1.md#finding) | Selection of the events and rates, localization, the rank-one cofactor at the center and the coordinate tests in both orientations. |
