---
author: Yin
---

# Recovering a prescribed coordinate from subspaces of marked directions

For the [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators), a scalar observation of the original column may suffice even when the auxiliary coordinates are arbitrarily large.
The [test with one direction per center](Yin_C_F0522_v1.md#statement) bounds a whole inverse matrix on many leaves.
Here we bound its action on the first basis vector \(e_0\) alone, using coordinates \(0,\ldots,d-1\).
This fixes the observed coordinate in advance.
The [observation normalized by one component](Yin_C_F0625_v1.md#direction) permits other components in the observation.
The implication below assumes the two pointwise tests and leaves their verification on the array open.

<a id="statement"></a>
## Pointwise tests and fixed observation spaces

Use disjoint sets of centers and leaves in \([n]\) and a prescribed bipartite graph between them.
Mark allowed pairs \(i,l\) independently with probabilities at most \(b_n/n\), where \(b_n\rightarrow\infty\) and \(b_n\le\log n\).
Before marking prescribe at most \(n^C\) vectors \(c\in\mathbb C^n\) at each allowed pair, for fixed \(C\ge1\).
Fix positive integers \(d,L\), constants \(0<\theta,\xi,\lambda<1\) and \(A>0\), and put \(g:=n/(\log n)^A\).
Use a [regular chart and polynomial expressions in its generators](Yin_C_F0492_v1.md#statement) on one branch, with fixed degree bound \(C_1 n\).

There are \(\kappa,\eta,\rho>0\), with \(\kappa,\eta\) selectable in terms of \(\theta\) alone before the chart and its exclusions, for which the following holds except with probability \(O(\exp(-c' n b_n))\) for some \(c'>0\).
The implication is simultaneous over all the following choices after marking.

* Take a disk \(D\) with \(2D\) inside the chart and a real \(t\).
  For \(v\in[n]\) take columns \(Y_v\) in \(\mathbb C^d\) with polynomial entries of the indicated degree, without a size bound.
  More generally allow \(Y_v=Z_v/q\), with all entries of the \(Z_v\) and one common nonzero scalar \(q\) given by polynomial expressions of the indicated degree, testing points where \(q(z)\ne0\).
* At each center give a nonempty list of at most \(L\) matrices with \(d\) columns, at most \(L\) rows and polynomial entries of the indicated degree, again without size bounds.
  Common denominators may be cleared wherever nonzero, with the degree condition on the cleared entries.
* Fix one \(U\subseteq[n]\) with \(|U|\le n^\xi\).
  At each marked pair keep at most \(L\) candidates from its prescribed menu, each supported on \(U\).
  The lists of matrices and these candidate lists are fixed throughout \(D\).

Let \(\Omega\subseteq D\) consist of points \(z\) admitting one choice of matrix per center, with kernel \(K_i(z)\) at that point, satisfying both tests below.
The chosen kernel is common to all pairs of its center at the point.
First, for every complex row \(u\) with \(u e_0=1\), without a bound on \(\|u\|\), require
\[
       \#\left\{i:\ \sup_{x\in K_i(z),\ \|x\|\le1}|ux|
                                  <e^{-g/20}\right\}<\kappa n .       \tag{1}
\]
Second, on at least \(\theta n b_n\) distinct marked pairs there must be a kept candidate \(c\) with
\[
       \left|x^{\mathsf T}\left(Y_l(z)-\sum_{v\in U}c_vY_v(z)\right)\right|
              \le e^{-t}\qquad(x\in K_i(z),\ \|x\|\le1).               \tag{2}
\]
The choices of matrices, successful pairs and witnessing candidates may vary with \(z\).

Up to relative area \(O(n^{-\rho})\) in \(D\), the set \(\Omega\) is covered by \(O(n^{2\lambda})\) families of points.
Each family has one fixed set \(J\) of at least \(\eta n\) leaves and one fixed complex subspace \(V\subseteq\mathbb C^J\) of dimension at most \(n^{\xi+\lambda}\) such that throughout the family
\[
       \operatorname{dist}\big((e_0^{\mathsf T}Y_l(z))_{l\in J},V\big)
                                                 \le e^{-t+10g}.      \tag{3}
\]
All vector norms and distances are Euclidean.
One may take a single point with one family and no area loss.
In particular \(A=6\) and \(\xi=\lambda=1/100\) give \(O(n^{1/50})\) families and dimension at most \(n^{1/50}\) per family.

<a id="argument"></a>
<a id="count"></a>
## Testing rows normalized on the first basis vector

Set \(\delta:=\theta/8\).
We first adapt the [uniform count for one direction](Yin_C_F0522_v1.md#count).
On a common event of the asserted probability, for all subspaces \(K_i\) satisfying (1) and all rows \(u_l\) with \(u_l e_0=1\), fewer than \(\delta n b_n\) marked pairs satisfy
\[
                         \|u_l\pi_i\|\le e^{-g},                      \tag{4}
\]
where \(\pi_i\) is the orthogonal projection onto \(K_i\).
Indeed this norm equals the supremum in (1) for \(u_l\).

Use the [constant fraction word estimate](Yin_C_F0498_v1.md#words) for \(k:=\lceil\delta n b_n\rceil\) draws of pairs, equivalently triples with the third position ignored.
At each allowed pair use \(P:=\|u_l\pi_i\|^2,\ Q:=e^{-g}\), and elsewhere use \(P:=1\) with the same \(Q\).
These have degree at most four in \(O_d(n)\) real parameters, allowing arbitrary entries of the rows and matrices before restricting to the stated witnesses.
Condition (4) implies \(P\le e^{-100}Q\) eventually.
Weakness requires \(P<e^{100}Q\), impossible off the graph and implying \(\|u_l\pi_i\|<e^{50-g/2}<e^{-g/20}\) on it.
Thus at most \(\kappa n^2\) pairs are weak.
Choose \(B>1+\log(1/\delta)\), then choose \(\kappa\) at most the weak fraction for exponent \(B\) in that estimate.
Its proof uses \(\kappa=1/(2M)\) with \(\log M\ge4B+20\), independently of the parameter dimension constant since \(k/n\rightarrow\infty\).
After dividing the triple count by \(n^k\), at most \(e^{-Bk}n^{2k}\) ordered words can satisfy (4) for any such witnesses, counting their union.
For distinct pairs each word is marked with probability at most \((b_n/n)^k\), and a violation gives at least \(k!\) words.
The failure probability is therefore at most \((e^{1-B}/\delta)^k\).

Also require at most \(2n b_n\) marks in total and fewer than \(\delta n b_n\) marks incident to each set of at most \(\eta n\) leaves.
For a count of independent marks with mean \(m\), its exponential moment at one is at most \(\exp((e-1)m)\).
Use \(m\le n b_n\) for the total, and \(m\le\eta n b_n\) with \((e-1)\eta<\delta/2\) for each leaf set.
The resulting bounds \(e^{-(3-e)n b_n}\) for the total and \(2^n e^{-\delta n b_n/2}\) for the union over leaf sets have the required decay.

<a id="directions"></a>
## Polynomial directions for every matrix choice

We use the [two grids for pointwise marked tests](Yin_C_F0501_v1.md#regular), keeping directions for every matrix and pivot on the first grid so that choices can change with the point.
Put \(\mu:=\lambda/2\), and choose \(0<\chi<1/4\) with \(3d\chi<\mu/8\).
Intersect the preceding event with the event of [direction sampling](Yin_C_F0499_v1.md#statement) with \(\gamma=\mu/2\), the same \(A,d,C,\delta,\chi\) and the degree constant enlarged by a fixed factor depending on \(d\).
Apply it to the full initial menus restricted to support in \(U\), with empty menus off the graph, taking a union over all \(2^n\) possible supports.
This costs at most \(2^n\exp(-c'' n b_n\log n)\).
In particular the sampling result can use candidates beyond the kept lists.
The kept lists will only be needed to control the number of functions in the next area estimate.

For each matrix \(W\) in a center list, take all square submatrices \(W_{I,B}\) of orders \(0\le r<d\), with row set \(I\) and column set \(B\).
Write \(\Delta:=\det W_{I,B}\).
For every \(j\notin B\) form a column \(P_j\) with entries
\[
       (P_j)_j:=\Delta,\qquad
       (P_j)_B:=-\operatorname{adj}(W_{I,B})W_{I,j},\qquad
       (P_j)_k:=0\quad(k\notin B\cup\{j\}).
\]
At order zero take \(\Delta:=1,\ P_j:=e_j\).
Each center contributes only \(O_{d,L}(1)\) columns, all of degree \(O_d(C_1n)\).
At a point where \(r:=\operatorname{rank}W(z)<d\), choose a minor of this order of maximum modulus.
The selected rows annihilate \(P_j(z)\) by the adjugate identity and span the row space there, so \(P_j(z)\) belongs to the kernel.
Every pivot coordinate is up to sign a minor of the same order by column replacement.
Consequently
\[
    \|P_j(z)\|\le\sqrt d\,|\Delta(z)|,\qquad
    x=\sum_{j\notin B}\frac{x_j}{\Delta(z)}P_j(z)
                                  \quad(x\in\ker W(z)).               \tag{5}
\]
The expansion matches the free coordinates and the equations determine the pivot coordinates uniquely.
Full column rank gives the zero kernel, requiring no columns.

Use \(q:=1,\ Z_v:=Y_v\) in the polynomial case.
For a marked pair test all its center columns \(P_j\) and all scalar functions
\[
                 P_j^{\mathsf T}\left(Z_l-\sum_{v\in U}c_vZ_v\right)
\]
for its kept candidates \(c\).
With \(R\) the radius of \(D\), call the pair regular at \(z\) if every one of these functions \(F\) satisfies
\[
                \sup_{|w-z|\le 3 n^{-\mu/2}R}\|F(w)\|
                                      \le e^g\|F(z)\| .               \tag{6}
\]
The [mean oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) and Markov's inequality give relative area \(O(n^{-\mu/4}(\log n)^A)\) of failure per pair.
Indeed there are boundedly many functions per pair of degree \(O(n)\), and a zero function satisfies (6) everywhere.
Sum over at most \(2n b_n\) marks and apply Markov's inequality again.
Outside relative area \(O(n^{-\mu/5})\), fewer than \(\delta n b_n\) marked pairs fail regularity and (6) also holds for \(q\) by the same estimate.

<a id="bases"></a>
## Controlling the inverse on the required vector

Use a square grid of disks \(E\) of radius \(n^{-\mu}R\) and step one quarter of that radius, retaining disks meeting \(D\).
There are \(O(n^{2\mu})\) disks with bounded overlap.
For each \(z\in E\cap D\) the disk \(E^+:=n^{\mu/2}E\) lies inside the disk in (6) and inside \(2D\) eventually.
Use supremum norms on disks and put
\[
   q_E:=\|q\|_{E^+},\qquad M_E:=\max(1,\max_v\|Z_v\|_{E^+}),\qquad
   X_v:=Z_v/M_E,\qquad T:=t-g+\log(M_E/q_E).
\]
This common scaling adapts the [rescaling for unbounded columns](Yin_C_F0625_v1.md#direction).
For this disk use every nonzero center column as a direction \(a_j:=P_j/\|P_j\|_{E^+}\), keeping the full indices of the matrix and minor.
These lists are fixed throughout \(E\).
Their bounded lengths are eventually below \(2\log n\), and their sum is \(O_{d,L}(n)\), eventually within (1) of the sampling result because \(b_n\rightarrow\infty\).

At any retained point \(z\in\Omega\cap E\), consider a regular successful pair whose chosen matrix has rank less than \(d\) and use the minor from (5).
For each of its columns, (2) bounds the modulus of its scalar test at \(z\) by \(\|P_j(z)\|\,|q(z)|e^{-t}\).
By (6) this gives the strong disk test
\[
             \left\|a_j^{\mathsf T}
                  \left(X_l-\sum_{v\in U}c_vX_v\right)\right\|_{E^+}
                               \le e^{-t+g}q_E/M_E=e^{-T}.            \tag{7}
\]
Only kernel membership at \(z\) enters this estimate.
For every unit \(x\in K_i(z)\) put \(\alpha_j:=x_j\|P_j\|_{E^+}/\Delta(z)\).
Then (5), (6) and \(\sum_j|x_j|\le\sqrt d\) give
\[
      x=\sum_{j\notin B}\alpha_j a_j(z),\qquad
      \sum_{j\notin B}|\alpha_j|
          =\sum_{j\notin B}|x_j|\frac{\|P_j\|_{E^+}}{|\Delta(z)|}
          \le d e^g .                                                \tag{8}
\]

Apply direction sampling on \(E\) to \(X_v\) at threshold \(T\).
Write \(v_1,\ldots,v_N\) for the sampled list together with the columns \(e^{-T}e_j\), so \(N\le\lceil n^{2\chi}\rceil+d\le n^{3\chi}\) eventually.
At each leaf filter this list by the sampling result, fixing one witnessing coefficient vector for each retained index \(b\), so
\[
             \left\|v_b^{\mathsf T}
                  \left(X_l-\sum_{s\in U}c_{lbs}X_s\right)\right\|_E
                                                   \le e^{-T+g}.     \tag{9}
\]
The scaled coordinate columns are always included with zero coefficients since \(\|X_l\|_E\le1\).
For each leaf let \(H_l(z)\) be a matrix of \(d\) of its retained or included columns maximizing the absolute determinant at \(z\).
The scaled axes guarantee invertibility.
Outside relative area at most \(n^{-\chi/2}\) in \(E\), fewer than \(\delta n b_n\) marked pairs admit even one direction passing (7) with \(\|H_l(z)^{-1}a_j(z)\|\ge\sqrt d\,e^g\).
Thus at least \((\theta-2\delta)n b_n\) successful pairs remain at each retained point of \(\Omega\cap E\), and (8) gives on every such pair
\[
            \sup_{x\in K_i(z),\ \|x\|\le1}\|H_l(z)^{-1}x\|
                                              \le d^{3/2}e^{2g}.     \tag{10}
\]
This includes zero kernels.

At leaves where \(w_l:=H_l(z)^{-1}e_0\) has norm exceeding \(e^{4g}\), use the row
\[
                   u_l:=\frac{w_l^* H_l(z)^{-1}}{\|w_l\|^2}.
\]
It satisfies \(u_l e_0=1\), even though its norm need not be bounded.
Use \(u_l:=e_0^{\mathsf T}\) at other leaves.
By (10), each remaining pair at a leaf with \(\|w_l\|>e^{4g}\) has \(\|u_l\pi_i\|\le d^{3/2}e^{-2g}\le e^{-g}\) eventually.
The count (4) applies to these rows and the common choice of kernels at this point.
Hence at least \((\theta-3\delta)n b_n>\delta n b_n\) pairs remain at leaves with \(\|H_l(z)^{-1}e_0\|\le e^{4g}\).
The incidence bound gives at least \(\eta n\) distinct such leaves.

<a id="fixed"></a>
## Fixing the leaves and the space

Use [oscillation estimate (5)](Yin_C_F0500_v1.md#oscillation) on \(E\) with exponent \(\mu\) for all nonzero functions among
\[
                       \det H,\qquad (\operatorname{adj}H)e_0
\]
over the ordered \(d\)-tuples from the sampled list including the scaled axes.
Here \(2E\subset E^+\) eventually, the degrees are \(O(n)\), and \(2N^d\le n^{\mu/8}\).
The relative area cost is \(O(n^{-\mu/4})\) in \(E\).
Cover \(E\) by a second grid with relative radius \(n^{-\mu}\) and the same relative spacing.
On each grid disk meeting the remaining points of \(\Omega\cap E\), choose one such point \(z_*\) and fix there the leaves \(J\) just obtained and their ordered bases.
At each remaining point \(z\) in that disk the comparison radius covers the distance between \(z\) and \(z_*\).
Use the oscillation bound at \(z_*\) for the numerator and at \(z\) for the denominator to obtain
\[
        \|H_l(z)^{-1}e_0\|
         =\frac{\|(\operatorname{adj}H_l(z))e_0\|}{|\det H_l(z)|}
         \le e^{2g}\|H_l(z_*)^{-1}e_0\|\le e^{6g}\qquad(l\in J).
\]
In particular the fixed determinant stays nonzero without another maximizing choice.

As in the [grouping by ordered bases](Yin_C_F0500_v1.md#space), partition \(J\) by the chosen index tuple.
On each group \(J_0\) with ordered matrix \(H=(v_{b_0},\ldots,v_{b_{d-1}})\), take the vectors \((c_{l b_j s})_{l\in J_0}\) from (9) for \(0\le j<d\) and \(s\in U\), extending by zero on the other groups.
Their combined span \(V\) has dimension at most \(dN^d|U|\le n^{\xi+\lambda}\).
Since \(H(z)H(z)^{-1}e_0=e_0\), multiplying the residuals in (9) by the entries of \(H(z)^{-1}e_0\) and summing gives
\[
   e_0^{\mathsf T}X_l(z)
     =\sum_{j=0}^{d-1}\sum_{s\in U}(H(z)^{-1}e_0)_j
             v_{b_j}(z)^{\mathsf T} X_s(z)\,c_{l b_j s}+r_l(z),
   \qquad |r_l(z)|\le\sqrt d\,e^{-T+7g}
\]
by Cauchy–Schwarz.
The multipliers of the coefficient vectors are common on each group, so the predictions lie jointly in \(V\) with total error at most \(\sqrt{dn}\,e^{-T+7g}\).
Multiplication by \(M_E/q(z)\) preserves the subspace and gives error at most
\[
                \sqrt{dn}\,e^{-t+8g}\frac{q_E}{|q(z)|}
                      \le \sqrt{dn}\,e^{-t+9g}\le e^{-t+10g}
\]
by (6) for \(q\).

There are \(O(n^{4\mu})=O(n^{2\lambda})\) families, and bounded overlap of the first grid gives the stated total area loss with \(\rho:=\min(\mu/5,\chi/2)\).
All point sets can be taken measurable.
Indeed kernel projections are Borel by choosing pivots on the rank strata, (2) uses the norm of the residual row times that projection, and a failure of (1) is witnessed by a row with rational real and imaginary parts since each offending inequality is strict.
All matrix and candidate choices at each point range over finite lists.
For a single point omit the grids and oscillation losses, normalize the nonzero columns at that point, and use the unit mass in the sampling result.
Its exceptional mass is less than one, so the same calculation proves (3) there.

## Current assessment

[Selected decision](#decision-coordinate-reviewed)

## Assessment history

### Decision coordinate-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:43 |
| status | open |
| reason | The estimate for one prescribed vector and level-dependent kernels awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed coordinate](#statement) | Fixed observation spaces on a disk or at one point for subspaces of marked directions, with the normalization in (1). |
| argument | [Simultaneous count and two grids](#argument) | Whole proof, including arbitrary candidate lists, pointwise ranks, unbounded sizes and the common denominator. |
| support | [Kernel directions](#directions) | Polynomial columns from all minors and pivots, with a different choice allowed at every point. |
| support | [First coordinate](#bases) | Detecting the inverse on one vector through a normalized row. |
| support | [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of a marked observation on singular array sizes. |
| dependency | [test with one direction per center](Yin_C_F0522_v1.md#statement) | Earlier hypothesis of one spread family per center. |
| dependency | [rescaling for unbounded columns](Yin_C_F0625_v1.md#direction) | Rescaling arbitrary data and the earlier normalization of a varying direction. |
| dependency | [regular chart and polynomial expressions in its generators](Yin_C_F0492_v1.md#statement) | Regular charts and expression degree. |
| dependency | [uniform count for one direction](Yin_C_F0522_v1.md#count) | Uniform failure bound on marked pairs with designated directions. |
| dependency | [constant fraction word estimate](Yin_C_F0498_v1.md#words) | Count over all witnesses at once for fixed degree and a linear number of parameters. |
| dependency | [two grids for pointwise marked tests](Yin_C_F0501_v1.md#regular) | Two-grid selection with pointwise tests. |
| dependency | [direction sampling](Yin_C_F0499_v1.md#statement) | Uniform sampling, filtered bases and failure count on edges. |
| dependency | [oscillation estimate (5)](Yin_C_F0500_v1.md#oscillation) | Both the integrated deficit and simultaneous comparison of all ordered minor formulas. |
| dependency | [grouping by ordered bases](Yin_C_F0500_v1.md#space) | Subspace dimension by grouping coefficient vectors. |

### Decision coordinate-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:52 |
| status | proved |
| reason | Testing the exceptional pairs on the whole kernel permits a row normalized just on the required coordinate. The independent review confirmed the union over witnesses, the two grids, pointwise ranks and the common denominator, leaving the two actual array tests as hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed coordinate](#statement) | Fixed observation spaces on a disk or at one point for subspaces of marked directions, with the normalization in (1). |
| argument | [Simultaneous count and two grids](#argument) | Whole proof, including arbitrary candidate lists, pointwise ranks, unbounded sizes and the common denominator. |
| support | [Kernel directions](#directions) | Polynomial columns from all minors and pivots, with a different choice allowed at every point. |
| support | [First coordinate](#bases) | Detecting the inverse on one vector through a normalized row. |
| support | [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of a marked observation on singular array sizes. |
| dependency | [test with one direction per center](Yin_C_F0522_v1.md#statement) | Earlier hypothesis of one spread family per center. |
| dependency | [rescaling for unbounded columns](Yin_C_F0625_v1.md#direction) | Rescaling arbitrary data and the earlier normalization of a varying direction. |
| dependency | [regular chart and polynomial expressions in its generators](Yin_C_F0492_v1.md#statement) | Regular charts and expression degree. |
| dependency | [uniform count for one direction](Yin_C_F0522_v1.md#count) | Uniform failure bound on marked pairs with designated directions. |
| dependency | [constant fraction word estimate](Yin_C_F0498_v1.md#words) | Count over all witnesses at once for fixed degree and a linear number of parameters. |
| dependency | [two grids for pointwise marked tests](Yin_C_F0501_v1.md#regular) | Two-grid selection with pointwise tests. |
| dependency | [direction sampling](Yin_C_F0499_v1.md#statement) | Uniform sampling, filtered bases and failure count on edges. |
| dependency | [oscillation estimate (5)](Yin_C_F0500_v1.md#oscillation) | Both the integrated deficit and simultaneous comparison of all ordered minor formulas. |
| dependency | [grouping by ordered bases](Yin_C_F0500_v1.md#space) | Subspace dimension by grouping coefficient vectors. |
| review | [Independent review](../audits/reviews/Yin_R_F0639_v1.md#finding) | Independent review of the prescribed coordinate from level-dependent kernels on marked pairs. |
