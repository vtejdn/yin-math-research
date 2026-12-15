---
author: Yin
---

# Few usable external rows on a fixed central cube

<a id="statement"></a>
## A bound in the exterior product law

Use the deterministic disks \(D,D_t\), centers \(z_n\), exponent \(a\), and exclusion constants \(\eta_k\) of the [disk test](Yin_C_F0444_v1.md#statement) along any sequence of sizes tending to infinity.
We use the estimates there as hypotheses on individual samples, with a common normalizer \(L>0\) at each size.
Choose the exponents \(\tau,\nu\) of the [two row classes](Yin_C_F0437_v1.md#statement) for \(a\).

For each fixed \(0<s<1\) there exist a positive integer \(m_0\), \(0<\lambda<1/10\) and \(\rho>0\) as follows.
They may be chosen before fixing any \(m\ge m_0\), \(B>0\), positive integer \(r_*\) and polynomial bounds below, all fixed.
Use fixed sets
\[
               j\in V_0\subset O\subset[n],\qquad
                    |V_0|\ge (1-\rho)n,\qquad V_*=V_0\setminus\{j\}.
\]
Use a deterministic simple graph on \(V_*\) with at least \(0.4|I||J|\) ordered edges on every cut \(I,J\subset V_*\) with \(|I|,|J|\ge\lambda n\), allowing overlap.
Independently mark its edges with probability \(b_n/n\), \(b_n\to\infty,\ b_n\le\log n\).
Each mark adds two fixed weights \(d_{il},d_{li}\) in the two corresponding entries of \(X\), both of moduli in \([n^{-C_0},n^{C_0}]\) for fixed \(C_0\ge1\).
All remaining randomness is frozen.

Place \(j\) first in \(M(x)=X(x)-zI\) and use fixed central choices
\[
     M(x)=\begin{pmatrix}A& b_0+\sum_{p=1}^m x_p b_p\\
                   c_0+\sum_{p=1}^m x_p c_p&Y\end{pmatrix},
                    \qquad x\in\{0,1\}^m .
\]
Only \(Y\) varies with the exterior marks.
For each \(p\ge1\), \(b_p,c_p\) are supported on \(J_p\subset V_*\), with the \(J_p\)'s pairwise disjoint, \(1+\sum_p |J_p|\le r_*\), and \(\|c_p\|\ge n^{-C_0}\).
Use at the center \(z_n\)
\[
              H=Y^{-1},\qquad f^p=-Hc_p,\quad g^p=-b_pH
                                              \qquad(0\le p\le m)
\]
whenever the inverse exists.

Let \(\mathcal F\) be any event on the exterior marks with the following uniform hypotheses.

* At every corner the disk test (1) and off-diagonal norm bound hold.
  At the base \(x=0\) also assume (2) and the exclusion in (4) of that test.
  Call sites regular at this base when both coordinates \(|y_i|,|w_i|\) in (2) are at least a common \(e^{-o(n)}\), with the threshold fixed at each size.
  Require \(j\) regular.
* At the base assume the conclusions on [forced responses](Yin_C_F0439_v1.md#response) and [normalizing two columns](Yin_C_F0439_v1.md#basis) for \(V_0,O\), all \(z\in D\), support bound \(r_*\), and some fixed \(0<\kappa\le\rho\).
  Use the stated polynomial bounds and constants uniformly for fixed exponents, including the variant with \(K\) in the lower bound.

A regular site \(i\ne j\) is usable if
\[
        |H_{ii}|\ge e^{-\tau n}
     \quad\text{or}\quad
      \#\{p\ge1:|f^0_i g^p_i-g^0_i f^p_i|\ge e^{-\tau n}\}\ge13 .       \tag{1}
\]
The inverse exists on \(\mathcal F\) for large \(n\).
Then for all large \(n\)
\[
         \mathbb P\{\mathcal F\ \text{and at least }s n
                              \text{ usable sites}\}< n^{-B}.          \tag{2}
\]
This is an unconditional bound under the specified product law, even if the event was defined using all the exterior marks.
It provides an intermediate estimate for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Cofactors at the base and row labels

We fix the parameters before testing (2).
Put \(u=s/2,\ \alpha=\nu/100,\ \xi=10^{-6}\alpha\).
Choose an integer \(k_0\ge10\) with \(1/k_0<\min(a,\alpha)/30\), then
\[
                  0<\eta<\min\{u/1000,\eta_{k_0}/10\}.
\]
Use the [simultaneous changes with labels](Yin_C_F0438_v1.md#statement) with \(u,\eta,\delta=\chi=1/50,\ \zeta=1/200\).
Take its \(m_0,\lambda,\varepsilon\), and fix \(0<\rho<\min(\eta,\varepsilon,u)/1000\).
In particular \(|V_*|\ge(1-\varepsilon)n\) eventually.

Write
\[
                 d=\det Y/L,\qquad J=\operatorname{adj}(Y)/L.
\]
The disk test at orders one and two bounds \(|d|,\|J\|\) by \(e^{o(n)}\) on \(D\), since the individual entries are normalized minors.
All row and column coefficients have polynomial norms by the bounds at the corners.
At the center,
\[
         d=c y_j w_j+O(e^{-a n}),\qquad |d|\ge e^{-o(n)},
\]
where \(c\) is the scalar from (2) of the disk test.
Thus \(H\) exists there and \(\|H\|\le e^{o(n)}\).
The central column and row of the normalized adjugate at the base are \(d(1,f^0)^{\mathsf T}\) and \(d(1,g^0)\), with \(f^0\) stacked under the first coordinate.
In particular at any regular \(i\ne j\),
\[
       f^0_i=y_i/y_j+O(e^{-a n+o(n)}),\qquad
       g^0_i=w_i/w_j+O(e^{-a n+o(n)}).                                 \tag{3}
\]
Both moduli are at least \(e^{-o(n)}\).

Restrict to the event counted in (2).
For each \(i\in V_*\) give configurations with \(i\) irregular label zero.
For the others make a separate family in each fiber obtained by fixing all exterior marks off the star of \(i\).
In that family apply the two row classes on \(D\) scaled to the unit disk.
Indeed the variation in \(Y\) is confined to the required row and column with zero diagonal, with differences of polynomial norm.
The central choices are fixed and the common \(L\) is unchanged.
The cofactor bounds and (3) give the three center tests, and the determinant bound holds at all corners.
Thus we may use labels one and two for the two classes in this fiber.
All constants and asymptotic bounds are uniform over the fibers, since a violating sequence would itself be a sequence of families in the row result.
The class choices can be made jointly since there are only finitely many fibers and configurations at each size.

If (2) fails on a subsequence, apply the simultaneous changes result to this restricted event with exponent \(B+1\).
There is a configuration with its certificate.
Choose any \(\lfloor un\rfloor\) usable sources \(S\) in \(V_*\) there, which is possible by the bound on \(n-|V_*|\).
Fix this configuration as the reference in the rest of the proof.
In each supplied move from \(i\in S\) both alternatives are in its same fiber and class at \(i\).
We will use the tests of the reference against each alternative separately.

<a id="wedges"></a>
## From row differences to tests of two columns

Return to the variable \(z\) on \(D\).
For the reference configuration take
\[
      p_0=\binom{d}{-J c_0},\qquad
      p_h=\binom{0}{-J c_h},\qquad P_h=[p_0,\ p_h]
                                                \quad(1\le h\le m).
\]
The columns are holomorphic with norms bounded by \(e^{o(n)}\).
Writing \(M=M(0)\) for the base matrix at \(z\), one has
\[
        Mp_0=e_j\det M/L,\qquad
                \operatorname{supp} Mp_h\subset\{j\}\cup J_h .          \tag{4}
\]
For a supplied move \(i\to l\) write its signed list as \((t,\beta_t)\) at sites in the common pool \(U\).
Subtract the two estimates (3) of the row classes, each comparing the reference to one of the two alternatives.
The difference of the two row increments equals \(d_{il}e_l^{\mathsf T}+\sum_t\beta_t d_{it} e_t^{\mathsf T}\), after orienting the subtraction.
Writing \((P_h)_i\) for row \(i\), we have throughout \(D_{1/4}\)
\[
 \left|(P_h)_i\wedge\left((P_h)_l+
                    \sum_t\beta_t(d_{it}/d_{il})(P_h)_t\right)\right|
                             \le 2 n^{C_0} e^{-\nu n}                  \tag{5}
\]
with at most 24 values of \(h\) lost per move.
Indeed the exterior rows of \(P_h\) are precisely the two coefficients of \(d f\) used in that test.
Here \(f\) has coefficients \(f^p\), now as meromorphic functions.
The two lists of at most 12 exceptions are independent of \(z\).

Take \(\Omega\subset D_{1/4}\) of relative area \(1-o(1)\) where \(|d|\ge e^{-o(n)}\).
This exists by the [log modulus estimate](Yin_C_F0437_v1.md#calculus), using \(d\) at the center.
There \(P_h\) is \(d\) times the central response and the response to \(-c_h\).
On \(O\) its least singular value is at least \(e^{-o(n)}\) by the assumed response test.
Take a common \(K=e^{o(n)}\), \(K\ge1\), bounding the column matrix norms and reciprocal least singular values on \(O\) on this set.

Use the two-column normalization, by (4), to obtain measurable \(C_h\) on \(\Omega\), with \(\|C_h\|,\|C_h^{-1}\|\le e^{o(n)}\).
For test \(h\) take \(t_i=(P_h)_i C_h\) on \(V_*\).
These rows are bounded by a fixed power of \(n\).
At most \(\kappa n\) rows exceed a fixed upper constant and at most \(\kappa n\) are below a fixed positive lower constant, the latter by testing any one unit direction.
Use the remaining rows as \(G_z\).
For each unit direction the absolute wedge is the absolute value obtained by testing a unit column, so there are at most \(\kappa n\) rows in \(G_z\) below that same lower threshold in this test.
Consequently (1) of the simultaneous changes result holds.
The constants \(c,C\) for that result can and do incorporate the fixed normalization constants, exponents and weight bounds before choosing the certificate.
None depend on which configuration is selected.
Multiplying (5) by \(|\det C_h|\) proves (2) of that result with room in the exponent, on normalized area on \(\Omega\).

We obtain one \(h\) such that every cut \(I\subset S,\ J'\subset V_*\) with both sizes at least \(\eta n\) has at least \(n^{2-\chi}\) ordered pairs satisfying
\[
          \left|t_i\wedge\left(t_l-\sum_{p\in U}a_{ilp}t_p\right)\right|
                                                       \le e^{-\alpha n/4}
\]
each on at least \(0.995\) of \(\Omega\).
For each such pair fix one list giving the estimate.
Its coefficients are constant in \(z\), of moduli at most \(n^{2C_0}\), and the pool has size at most \(n^\delta\).

<a id="capture"></a>
## A fixed subspace on the inner disk

Use the [analytic compression](Yin_C_F0431_v1.md#statement) on the disk \(D'=D_{1/4}\) with matrix \(P_h\).
Its norm and both change-of-basis norms on the indicated domains are bounded by \(e^{\xi n}\) eventually.
The cut conclusion here only allows sources in \(S\), so we specify the application.

Choose \(z_0\in\Omega\cap D'_{1/16}\), possible by the relative area limit.
Among the \(\lfloor un\rfloor\) sources at least nine tenths have the two constant norm bounds, and for each unit direction at most one hundredth of the sources violate the wedge lower bound among those rows.
Within \(S\) the corresponding losses are bounded by \(2\kappa n\) and \(\kappa n\) respectively.
The [projection grid selection](Yin_C_F0431_v1.md#panels) applied on \(S\) therefore gives disjoint \(I_1,I_2\subset S\) of size at least \(|S|/5\ge\eta n\) with all cross wedges bounded below by a positive constant.
In the [pair covering proof](Yin_C_F0431_v1.md#proof) the only source sets needed are these two.
Indeed fewer than \(\eta n\) targets have fewer than \(n^{1-\chi}\) incoming pairs from either given set by the cut conclusion.
Off both exceptional sets there are at least \(n^{2-2\chi}\) pairs of incoming anchors per target.
The same averaging covers all but \(3\eta n\) targets in \(V_*\) by at most \(\eta^{-1}n^{2\chi}\) groups.
The holomorphic numerator bound in that proof and the [division after projection](Yin_C_F0431_v1.md#division) now apply without change.
For a fixed set \(E\) of unused axes and a fixed subspace \(V\) spanned by the two lists of pool columns in each group they give
\[
 \begin{split}
   |E|&\le n-|V_*|+3\eta n\le\eta_{k_0} n,\\
   \dim V&\le 2\eta^{-1} n^{\delta+2\chi}\le n^{1/10},\\
   \sup_{D_{1/16}}\operatorname{dist}(p_0,\mathbb C^E+V)
                                   &\le e^{-\alpha n/10}.
 \end{split}
\]
On \(\Omega\cap D_{1/16}\) one has \(\|p_0\|\ge |d|\ge e^{-o(n)}\).
Use \(p_0/\|p_0\|\) in (4) of the disk test.
By (4) above its residual plus distance is at most \(e^{-n/k_0}\) eventually on a fraction tending to one of this inner disk.
This violates the exclusion, proving (2).

## Current assessment

[Selected decision](#decision-capture-reviewed)

## Assessment history

### Decision capture-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:46 |
| status | open |
| reason | With many usable sources, comparison with two alternatives gives dense tests for one analytic response and forces a forbidden common subspace. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exterior probability](#statement) | For every polynomial threshold with graph and cube parameters chosen in the stated order. |
| argument | [Cofactors and families](#proof) | Full argument beginning with parameters and partition of the exterior configurations. |
| support | [Two-column tests](#wedges) | Differences against the same reference and normalization on a common set of parameters. |
| support | [Analytic compression](#capture) | Only two source cuts and their arbitrary target sets are needed. |
| dependency | [Disk test](Yin_C_F0444_v1.md#statement) | The disk hypotheses, cofactor approximation and exclusion of a common subspace. |
| dependency | [Two row classes](Yin_C_F0437_v1.md#statement) | Uniform labels, usability and the comparison with each alternative. |
| dependency | [Forced responses](Yin_C_F0439_v1.md#response) | Lower singular bound for the central and one forced column. |
| dependency | [Normalizing two columns](Yin_C_F0439_v1.md#basis) | Measurable polynomial normalization with an auxiliary upper bound. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine planar estimate under investigation. |
| dependency | [Simultaneous changes with labels](Yin_C_F0438_v1.md#statement) | A common pool and one test with many incoming pairs for each large cut from the sources. |
| dependency | [Log modulus estimate](Yin_C_F0437_v1.md#calculus) | Area estimate for the common determinant of the minor. |
| dependency | [Analytic compression](Yin_C_F0431_v1.md#statement) | Analytic hypotheses and conclusion on the concentric subdisk. |
| dependency | [Projection grid selection](Yin_C_F0431_v1.md#panels) | Two separated subsets within the sources. |
| dependency | [Pair covering proof](Yin_C_F0431_v1.md#proof) | Numerator estimate and covering with a restriction on the permitted sources. |
| dependency | [Division after projection](Yin_C_F0431_v1.md#division) | Uniform estimate on the projected columns after removal of the group denominators. |

### Decision capture-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:51 |
| status | proved |
| reason | The independent review confirms that many usable sources force two separated sets within those sources and yield a prohibited common subspace on the inner disk. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exterior probability](#statement) | For every polynomial threshold with graph and cube parameters chosen in the stated order. |
| argument | [Cofactors and families](#proof) | Full argument beginning with parameters and partition of the exterior configurations. |
| support | [Two-column tests](#wedges) | Differences against the same reference and normalization on a common set of parameters. |
| support | [Analytic compression](#capture) | Only two source cuts and their arbitrary target sets are needed. |
| dependency | [Disk test](Yin_C_F0444_v1.md#statement) | The disk hypotheses, cofactor approximation and exclusion of a common subspace. |
| dependency | [Two row classes](Yin_C_F0437_v1.md#statement) | Uniform labels, usability and the comparison with each alternative. |
| dependency | [Forced responses](Yin_C_F0439_v1.md#response) | Lower singular bound for the central and one forced column. |
| dependency | [Normalizing two columns](Yin_C_F0439_v1.md#basis) | Measurable polynomial normalization with an auxiliary upper bound. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine planar estimate under investigation. |
| dependency | [Simultaneous changes with labels](Yin_C_F0438_v1.md#statement) | A common pool and one test with many incoming pairs for each large cut from the sources. |
| dependency | [Log modulus estimate](Yin_C_F0437_v1.md#calculus) | Area estimate for the common determinant of the minor. |
| dependency | [Analytic compression](Yin_C_F0431_v1.md#statement) | Analytic hypotheses and conclusion on the concentric subdisk. |
| dependency | [Projection grid selection](Yin_C_F0431_v1.md#panels) | Two separated subsets within the sources. |
| dependency | [Pair covering proof](Yin_C_F0431_v1.md#proof) | Numerator estimate and covering with a restriction on the permitted sources. |
| dependency | [Division after projection](Yin_C_F0431_v1.md#division) | Uniform estimate on the projected columns after removal of the group denominators. |
| review | [Independent review](../audits/reviews/Yin_R_F0449_v1.md#finding) | All parameter choices and labels in the exterior product law, two comparisons per move, analytic division and the restricted source sets. |
