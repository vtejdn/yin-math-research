---
author: Yin
---

# From many marked differences to one observed scalar on small disks

<a id="statement"></a>
## A uniform implication over algebraic families

Use the [bipartite marks, orderings and groups](Yin_C_F0497_v1.md#statement), with minimum allowed degree \(cn\) for the centers in use and \(b_n\to\infty,\ b_n\le\log n\).
Fix positive integers \(d,m\) and constants \(C\ge1,\ A>0,\ 0<\xi,\lambda,\theta<1\).
For each allowed pair prescribe at most \(n^{C k_p}\) coefficient vectors in \(\mathbb C^n\) for use in part \(p\), separately for every \(p\).
These menus are fixed before drawing the marks and need no size bound on entries.
Take the positive packet lengths \(k_p\) and the numbers \(L_p\) of packets per part fixed, with \(L_p\) a sufficiently large multiple of \(d+1\).
The lower bound on \(L_p\) depends only on \(d,m,C,k_p,\theta,\lambda\).
In particular the constants can meet the order of choices for ordered grids.
Write \(a=\sum_p k_p L_p\), and \(g=n/(\log n)^A\).

Use any of the [regular charts](Yin_C_F0492_v1.md#statement) with fixed generators and one branch.
Except with probability at most \(O(e^{-c' n b_n})\) for some \(c'>0\), the following holds simultaneously for the choices below.

* Take a disk \(D\) with \(4D\) inside the chart, \(t\in\mathbb R\), and functions \(Y_l\), \(l\in[n]\), with values in \(\mathbb C^d\), of algebraic expression degree at most \(C_1 n\) for fixed \(C_1\), with \(\sup_{2D}\|Y_l\|\le e^g\).
* Take some of the complete groups on rows of marked degree at most \(2 b_n\).
  In every packet of such a group with center \(i\), choose an original leaf \(l\) in it and a corresponding menu vector \(c_{il}\) for its part.
  All chosen vectors are supported on one \(U\subseteq[n]\) with \(|U|\le n^\xi\).
  These choices are fixed across \(D\), with distinct marked pairs because the packets are disjoint.
* Let \(\Omega\subseteq D\) be the set of points where at least \(\theta n b_n/a\) of these groups have the following property.
  There is a part \(p\) and one unit vector \(x\in\mathbb C^d\) such that on **all** \(L_p\) chosen leaves of this part
\[
            \left|x^{\mathsf T}\left(Y_l(z)-
                                   \sum_v(c_{il})_v Y_v(z)\right)\right|
                                                    \le e^{-t}.        \tag{1}
\]
  Both \(p\) and \(x\) can vary by group and point.

There are constants \(\eta,\rho>0\) independent of the functions and choices above, with the following conclusion.
Up to relative area \(O(n^{-\rho})\) in \(D\), one can cover \(\Omega\) by at most \(O(n^{4\lambda})\) families of points, with the following data for each family.
There is a fixed \(J\) of at least \(\eta n\) leaves among the allowed leaf vertices, a fixed \(V\subseteq\mathbb C^J\) of dimension at most \(n^{\xi+\lambda}\), and at each point of the family a unit vector \(y\) with
\[
              \operatorname{dist}\left(
                 (y^{\mathsf T}Y_l(z))_{l\in J},V\right)
                                                     \le e^{-t+20g}.    \tag{2}
\]
One may use measurable families and directions.
All big-O constants can depend on the fixed counts and chart data.
A single point with unit mass in place of the disks is also allowed.

This gives the input for [recovery from a scalar observation](Yin_C_F0495_v1.md#statement).
One source for (1) is the [width of one set in a grid](Yin_C_F0496_v1.md#statement).
For marked changes with a distinguished nonzero weight, divide the difference by that weight and use the remaining ratios as coefficients, accounting for the division in \(t\).
All lists of signed changes among at most \(2k_p\) other leaves fit a menu of size \(n^{C k_p}\) for sufficiently large fixed \(C\).
The bound on \(L_p\) only needs the complexity of its **own** menu.

<a id="events"></a>
## Two uniform probability estimates

Put \(s=d+1\), and choose \(\chi>0\) sufficiently small that \(3\chi<\lambda/(8(d^2+d+1))\).
Use the [direction sampling assertion](Yin_C_F0499_v1.md#statement) separately for each \(p\), with parameters \(d,C k_p,\chi,A+1,\gamma=\lambda/2\) there.
Keep the given menus, with empty menus on disallowed pairs.
We can restrict every menu to coefficients supported on the chosen \(U\) by a union bound over the possible sets, at cost at most \(2^n\), regardless of their dependence on the marks.
Use
\[
     \delta_p=\frac{\theta L_p}{32 m a s},\qquad
          L_p\ge \frac{64 m s}{\kappa_p\theta}
\]
where \(\kappa_p\) is the constant there.
Then \(\kappa_p\delta_p\ge 2/a\).
The number of complete groups is at most \(2 n b_n/a\), and there are at most \(2\log n\) groups at any center.
Thus one direction per group satisfies the dimension requirement even if all groups need directions for the same part.
The indicated lower bound on \(L_p\) does not use \(a\).

For each \(p\) divide its \(L_p\) packets in each complete group in their prescribed order into \(L_p/s\) tests of \(s\) packets each.
Use the [disjoint packet test](Yin_C_F0498_v1.md#statement) with threshold \(\delta_p n b_n\), packet size \(k_p\), and take the minimum of its positive output fractions over the finitely many \(p\) for \(\eta\).
Indeed, condition only on the marked degrees.
Given these degrees the orderings on rows in use are independent uniform injections from the allowed neighborhoods, and this arrangement of packet positions is fixed.
The result holds for every subsequent choice of the successful groups, the distinguished positions and the leaf matrices on the event from that test.
Integrate out the degrees before intersecting with any other event.
These two estimates have the claimed total failure bound.

<a id="regular"></a>
## Turning one successful part into an algebraic direction

Work on the two uniform events.
Set \(h=g/\log n\).
For each selected group and part build a matrix \(Z(z)\) with rows the transposes of the \(L_p\) differences in (1), followed by \(e^{-t} I_d\).
The rows use the same fixed choices everywhere on the disk.
At a successful point \(z_*\) choose a square matrix \(H\) of \(d\) rows with maximal absolute determinant.
Then \(H(z_*)\) is invertible and
\(\|H(z_*)x\|\le\sqrt d\, e^{-t}\).
Some column of \(H(z_*)^{-1}\) has norm at least \(e^t/d\), and all rows of \(Z(z_*)\) applied to that column have modulus at most one, by maximality and Cramer's rule.
Take \(P\) to be the corresponding column of \(\operatorname{adj}H\).
The function
\[
                            a_*(z)=P(z)/\|P(z_*)\|
\]
has unit norm at \(z_*\) and \(\|Z(z_*)a_*(z_*)\|\le C_2 e^{-t}\), for a fixed \(C_2\).

Use the [local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) for each selected group, for all possible functions \(P,ZP\) just described over all its parts and row choices.
There are only boundedly many per group, of degree \(O_{d,C_1}(n)\).
At a point call the group regular if, on the disk around that point of radius \(3 n^{-\lambda/2}\) times the radius of \(D\), every such nonzero function has supremum at most \(e^h\) times its norm at the point.
For each group the relative area of failure in \(D\) is \(O(n^{-\lambda/4}(\log n)^{A+1})\).
Consequently outside a set of relative area \(O(n^{-\lambda/5})\), at most
\(\theta n b_n/(8m a)\) selected groups are nonregular, by Markov and the bound on the total number of groups.
Write \(D_0\) for the good points, regardless of (1).

Use a grid of disks \(D_1\) as in the [fixed observation sets](Yin_C_F0500_v1.md#statement), of relative radius \(n^{-\lambda}\) in \(D\).
For each disk meeting \(D_0\cap\Omega\) choose one point \(z_*\) there.
At least \(\theta n b_n/(2ma)\) selected groups are regular there and successful with the same part \(p\), chosen separately for each disk.
For each such group use the direction just constructed at \(z_*\) on that part.
Index the directions at each center separately.
The enlargement \(D_1^+=n^{\lambda/2}D_1\) lies inside the disk in the regularity condition and inside \(2D\) for large \(n\).
Hence
\[
           \sup_{D_1^+}\|a_*\|\le e^h,\qquad
                \sup_{D_1^+}\|Z a_*\|\le C_2 e^{-t+h}\le e^{-t+2h}.
\]
Also \(\|a_*(z)\|\ge e^{-h}\) for every \(z\in D_1\cap D_0\) where its group is regular, by using \(z_*\) in the regularity test at \(z\).
All directions and their chosen leaves on this disk are now fixed functions and indices.

<a id="leaves"></a>
## Passing to a common observation

Apply the direction sampling assertion with threshold \(t'=t-2h\) to these directions on \(D_1\), and take its sampled set and leaf bases \(H_l(z)\).
For leaf vertices use \(B_l=H_l(z)^{-1}\) and for other indices use \(B_l=e^{10g} I_d\).
At every point of \(D_1\cap D_0\) off the sampling exception of relative area at most \(n^{-\chi/2}\) in \(D_1\), at least \(\theta n b_n/(4ma)\) of the chosen groups are regular at this point.
They supply at least \(\theta L_p n b_n/(4m a s)\) tests.
Each chosen marked pair in them meets the strong residual threshold on \(D_1^+\).
Fewer than \(\delta_p n b_n\) tests can contain a chosen pair violating
\(\|B_l a_*(z)\|\le\sqrt d\, e^h\), by (3) of the sampling assertion and distinctness of these marked pairs.
The remaining tests, more than \(\delta_p n b_n\), satisfy the hypothesis of the disjoint packet test with unit vectors \(a_*(z)/\|a_*(z)\|\) and threshold \(\sqrt d\,e^{2h}\).
Thus some common unit vector meets the bound \(C_d\sqrt d\, e^{2h}\le e^g\) on at least \(\eta n\) leaves, all eligible by the choice outside the leaf vertices.

Apply the fixed observation result on \(D_1\) with \(\sigma=3\chi\), threshold \(t'\), and \(g\) as in the present statement.
The sampled list together with the \(d\) scaled axes has size at most \(n^{3\chi}\).
The retained directions at each leaf have residual at most \(e^{-t'+h}\) on \(D_1\) with a fixed menu choice supported on \(U\).
The extra columns \(e^{-t'} e_j\) have residual at most \(e^{-t'+g}\) there by the bound on \(Y_l\).
Thus the result supplies (2) on at most \(O(n^{2\lambda})\) families per disk, since \(t'-8g\ge t-20g\) and \(d n^{3d\chi+\xi}\le n^{\xi+\lambda}\) eventually.
Its area cost is \(O(n^{-\lambda/10})\) against \(D_1\).
The first grid has bounded overlap, so these costs and the sampling exceptions together with the first nonregular area give the conclusion, for example with \(\rho=\min(\chi/2,\lambda/10)\).
The pointwise success sets are measurable by finite choices and compactness of unit spheres, and the final directions use the normalized polynomial formulas there.
For a single point take both grids to consist of that point and omit all oscillation estimates.
The final basis and coefficient grouping in the [subspace argument](Yin_C_F0500_v1.md#space) then uses just that evaluation.

## Current assessment

[Selected decision](#decision-observations-reviewed)

## Assessment history

### Decision observations-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:36 |
| status | open |
| reason | The first grid supplies a controlled direction per group, and disjoint tests on the short lists supply one direction on a fixed fraction of leaves on the second grid. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Marked differences](#statement) | Uniform ordered sampling implication over all admissible data. |
| argument | [Probability estimates](#events) | Full proof starting with constants and conditional uniform sampling. |
| support | [First grid](#regular) | Regularity across groups and direction functions. |
| support | [Second grid](#leaves) | Distinct marked pairs, packet test and fixed observation sets. |
| dependency | [Bipartite marks, orderings and groups](Yin_C_F0497_v1.md#statement) | Sampling convention and order of choices. |
| dependency | [Regular charts](Yin_C_F0492_v1.md#statement) | Charts and degrees. |
| dependency | [Recovery from a scalar observation](Yin_C_F0495_v1.md#statement) | Intended use only. |
| dependency | [Width of one set in a grid](Yin_C_F0496_v1.md#statement) | Possible source of the small width hypothesis only. |
| dependency | [Direction sampling assertion](Yin_C_F0499_v1.md#statement) | Simultaneous short lists and exceptional counts. |
| dependency | [Disjoint packet test](Yin_C_F0498_v1.md#statement) | Positive fraction for one common direction. |
| dependency | [Local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Mean upper oscillation estimate. |
| dependency | [Fixed observation sets](Yin_C_F0500_v1.md#statement) | Fixed leaves on the second grid. |
| dependency | [Subspace argument](Yin_C_F0500_v1.md#space) | Single-point version. |

### Decision observations-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:40 |
| status | proved |
| reason | The two grids keep the menu fixed while directions and witnesses change. Independent inspection verified both uniform probability estimates and the order of all lengths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Marked differences](#statement) | Uniform ordered sampling implication over all admissible data. |
| argument | [Probability estimates](#events) | Full proof starting with constants and conditional uniform sampling. |
| support | [First grid](#regular) | Regularity across groups and direction functions. |
| support | [Second grid](#leaves) | Distinct marked pairs, packet test and fixed observation sets. |
| dependency | [Bipartite marks, orderings and groups](Yin_C_F0497_v1.md#statement) | Sampling convention and order of choices. |
| dependency | [Regular charts](Yin_C_F0492_v1.md#statement) | Charts and degrees. |
| dependency | [Recovery from a scalar observation](Yin_C_F0495_v1.md#statement) | Intended use only. |
| dependency | [Width of one set in a grid](Yin_C_F0496_v1.md#statement) | Possible source of the small width hypothesis only. |
| dependency | [Direction sampling assertion](Yin_C_F0499_v1.md#statement) | Simultaneous short lists and exceptional counts. |
| dependency | [Disjoint packet test](Yin_C_F0498_v1.md#statement) | Positive fraction for one common direction. |
| dependency | [Local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Mean upper oscillation estimate. |
| dependency | [Fixed observation sets](Yin_C_F0500_v1.md#statement) | Fixed leaves on the second grid. |
| dependency | [Subspace argument](Yin_C_F0500_v1.md#space) | Single-point version. |
| review | [Independent review](../audits/reviews/Yin_R_F0505_v1.md#finding) | All sampling, norm and area estimates through the common observation space, for menus specified before marking. |
