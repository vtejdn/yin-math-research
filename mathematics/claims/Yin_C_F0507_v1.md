---
author: Yin
---

# A fixed projection suppressing all but \(2r-1\) singular values of the inverse

<a id="statement"></a>
## Compression before summing the singular logarithms

Use the [strict algebraic pencil, sites and Schur complement](Yin_C_F0504_v1.md#statement), with the same array hypotheses, arbitrary coupling and conventions on invertible sizes.
Write \(r\) for the rank of any one active coefficient over the field, \(p=2r-1\), \(b=\log n\), \(h=\lceil400q^2 b\rceil\).
For a fixed compact region off a fixed finite base set and every fixed \(\epsilon>0\), almost surely eventually there is a subspace \(V\) of dimension at most \(\epsilon n\), independent of the level and sheet, such that except on a set of base area \(o(1)\),
\[
          \log^+s_{p+1}^\downarrow\left(\pi_{V^\perp}L^{-1}\right)
                                                   \le n/b^4          \tag{1}
\]
on all sheets.
Singular values here are decreasing and \(\log^+0=0\).
The same holds with a second space for the transpose.
The spaces may together have dimension sum at most \(\epsilon n\).
Equivalently along almost every path one may use dimensions \(o(n)\) and require (1) up to area \(o(1)\) in each bounded disk, ignoring singular evaluations.

The distinction from recovering a plane at each separate scale is that after **one** projection all remaining logarithms past \(p\) obey (1).
For instance if \(p=1\), the next \(h-1\) singular logarithms after projection have sum \(o(n)\) off the exceptional area even where a whole cluster before projection has logarithms much larger than \(n\).
This addresses the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
No bound on the first \(p\) is asserted.

<a id="scale"></a>
## One common scale for every column

Use the [disks, minors and height comparison (2)–(3)](Yin_C_F0504_v1.md#heights) there.
In particular \(N=q|O|\), \(g=n/b^6\), \(w=n^{1-1/1000}\), \(\lambda=\xi=1/100\), and the grid disks \(D\) have radius \(n^{-1/200}\).
Use the heights there through index \(h+1\), which has the same oscillation proof by adding one index.
Recall
\[
    F_j=\log\max_{|I|=|J|=N-j}|(\det H)\det L_{I,J}|,\qquad
                 v_j=\sup_{8D} F_j .
\]
Write \(\mathcal B=L^{-1}\).
Almost everywhere \(F_j=F_0+\log\max|\det\mathcal B_{I',J'}|\), with the maximum on order \(j\) minors, by the [complementary minor identity](Yin_C_F0506_v1.md#inverse) and \(\det M=(\det H)\det L\) in block coordinates.
Use the polynomial extensions of all products.

Work on disks with an ordinary invertible evaluation point in \(D\) at which all \(v_j-F_j\le w/20\).
The excluded disks have total area \(o(1)\).
In the retained disks the same inequalities hold at the point of use up to total area \(o(1)\), by the cited oscillation proof.
If \(t=v_1-v_0<n/(2b^4)\) then
\(\log^+\|\mathcal B\|\le t^++w/20+\log N<n/b^4\)
at these points, enough even without projection.

For each disk with \(t\ge n/(2b^4)\), take
\[
                       Z=e^{-v_1}(\det M)\mathcal B .
\]
These are entries of the adjugate of \(M\) restricted to ordinary indices with a common scalar.
Consequently \(Z\) has polynomial expressions of degree \(O(n)\).
On \(8D\),
\[
       \|Z\|\le N,\qquad \|L Z\|,\ \|L^{\mathsf T}Z^{\mathsf T}\|
                                                           \le e^{-t}. \tag{2}
\]
Use the extended products across poles.
Choose a column of \(Z^{\mathsf T}\) with an entry of modulus at least \(e^{-w/10}\) at some invertible evaluation point in \(D\), possible by the comparison at index one.
Also choose a fixed \(h\)-row and \(h\)-column minor of \(\mathcal B\) with row set \(I\), column set \(J\), for which
\[
               f=e^{-v_h}(\det M)\det\mathcal B_{I,J}
\]
has modulus at least \(e^{-w/10}\) somewhere in \(D\).
One can use countable dense lists for both choices.
The extended \(f\) is bounded by one on \(8D\), so \(|f|\ge e^{-g}\) outside relative area \(O(w/g)\) on \(D\) by submean on the disk of three times the radius centered at the point of the lower bound.
The set \(J\) can depend on the entire sample.

<a id="observation"></a>
## Observing the selected columns without conditioning on their size

Factor the active coefficient as \(B C\) in the [reflected change test](Yin_C_F0503_v1.md#statement).
Apply the [ordinary visibility and tail bounds](Yin_C_F0502_v1.md#statement) and the [conditional mark construction](Yin_C_F0504_v1.md#application) with the same exclusions and graph.
Here are the choices needed for that argument.

* Use as transpose witness the chosen column of \(Z^{\mathsf T}\).
  At the point of its lower bound the normalized residual is at most \(e^{-t+w/10}<e^{-b^4}\) by (2).
  Thus the test against a normalized column of \(B\) is above \(e^{-b^3}\) there on all but fewer than \(n/100\) sites, almost surely eventually.
  Since the columns of \(B\) are bounded below on the chart, all those centers are positive for the unnormalized witness in the reflected test.
* As in the conditional construction, fix the marks incident to the initial interval and then those incident to \(T\) before selecting the ordinary bipartite graph.
  The omitted matrix and Schur correction are unchanged across its remaining marks.
  Use as event the field invertibilities, \(h+1\le N\), the threshold on \(t\), existence of the choices at orders one and \(h\), and positivity at all but at most \(n/100\) ordinary sites.
  The score and witness belong to the member itself.
  With the same graph prerequisites there are at least \(n/5\) positive centers.
* Apply the test to every \(2r\)-column subset of \(Z_{:,J}\).
  By (2) all meet its bounds on the same disk even if some columns are almost zero compared with the largest.
  The test is uniform over these choices.
  Use the Borel relaxation of the cited construction to \(e^{-t+23g}\), since the columns have bounded norms at each size and the chosen subset is a finite test.
  This costs at most \(n^{-20}\) conditional failure probability per disk in the presence of the graph prerequisites.
  Their failures are summable, and so are the conditional bounds after summation over disks and sizes.
  The event definition does not condition the marks on a visibility estimate.

Consequently almost surely eventually for every such subset, up to relative area \(O(n^{-\rho})\) on \(D\) for some fixed \(\rho>0\), the indicated scalar observation is available on families of leaves as in the reflected test.
Apply [partial recovery](Yin_C_F0495_v1.md#statement) and the [common dimension count](Yin_C_F0504_v1.md#dimension), choosing the coordinate fraction small enough for \(\epsilon\).
The number of subsets per disk is now at most \(\binom h{2r}\).
The noncoordinate cost on all disks in the region is
\[
         O\left(n^{1/100}(1+h)^{2r}n^{4\lambda+1/10+\xi+\lambda}\right)
                                                         =o(n).
\]
In detail, take the rows of the norm-one scalar observation matrix as coefficients of \(q\) combinations of the selected columns.
Their ordinary residuals modulo the prescribed correction space are \(O_q(e^{-t})\).
Use the common exceptional sites and sum all individual copy projections of the additional spaces in the recovery estimate.
One row has norm at least \(q^{-1/2}\), so normalizing this row yields a unit combination of the chosen \(2r\) columns at distance at most \(e^{-t+24g}\) from the resulting \(V\).
Here the recovery cost \(e^{O(b^2)}\) is absorbed.
No lower bound on the norm of that combination has been used.

This gives
\[
             s_{2r}^\downarrow(\pi_{V^\perp} Z_{:,J})
                            \le \binom h{2r}^{1/2}e^{-t+24g} .           \tag{3}
\]
Indeed, take orthonormal leading \(2r\) right singular vectors of the projected matrix.
Some restriction of these vectors to \(2r\) coordinates has minimum stretch at least \(\binom h{2r}^{-1/2}\), by Cauchy–Binet and contractivity.
The adjoint of this restriction has the same minimum stretch, so every unit combination on those coordinates has at least this much projection onto the leading space.
Use the just obtained combination on that subset.
The union of area exceptions costs \(o(1)\) by bounded overlap, the fixed \(r\) and the logarithmic \(h\).

<a id="columns"></a>
## Extending from logarithmically many columns

Where \(v_0-F_0\le w/20\), rescale (3) by \(e^{v_1-F_0}\le e^{t+w/20}\).
This gives
\[
            s_{2r}^\downarrow(\pi_{V^\perp}\mathcal B_{:,J})\le e^{25g}.
\]
Where also \(|f|\ge e^{-g}\), put
\[
        R=(\mathcal B_{I,J})^{-1}\mathcal B_{I,:},\qquad
        E=\mathcal B-\mathcal B_{:,J}R .
\]
Every entry of \(R\) is bounded by \(e^g\) by replacement of one column and the height \(v_h\).
Every entry of \(E\) is zero or the signed ratio of a bordering minor to the selected minor, by elimination.
Thus
\[
              \|R\|\le N e^g,\qquad
              \|E\|\le N\exp(v_{h+1}-v_h+g).
\]
At points of height comparison,
\[
              v_{h+1}-v_h\le\ell_{h+1}+w/4
\]
by the same exterior norm comparison as above.
By the ordinary tail bound, outside area \(o(1)\) this is at most \(O(b^2)+w/4\).
Multiplication and addition in the decomposition of \(\mathcal B\) now give the upper bound \(e^{28g}\) on its projected \(2r\)-th singular value, sufficient for (1).
All exceptional areas, including \(O(w/g)\) per disk in relative units, sum to \(o(1)\).

Use the transposed arrays for the other orientation and allocate half the dimension budget to each.
Finally intersect the almost-sure conclusions on an increasing regular compact exhaustion and a sequence of fractions decreasing to zero.
On each such path use successive stages starting late enough that the exceptional area at stage \(j\) is at most \(1/j\) on its compact set.
One may take these sets to fill each bounded disk up to vanishing area, since only finitely many base points are removed.
Conversely compression off a larger space can only decrease each singular value, so fixed positive fractions follow as well.

## Current assessment

[Selected decision](#decision-projection-reviewed)

## Assessment history

### Decision projection-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:05 |
| status | open |
| reason | The observation bound is absolute on the adjugate scale. Logarithmically many inverse columns then suffice for the whole operator. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Projected inverse](#statement) | One common small subspace and the transpose assertion. |
| argument | [Common normalization](#scale) | Proof beginning with both choices of minors. |
| support | [Partial recovery](#observation) | Conditional events, absolute errors and all subsets of the selected columns. |
| support | [Column extension](#columns) | The two minor ratios, tail control, area exceptions and exhaustion. |
| dependency | [Strict algebraic pencil, sites and Schur complement](Yin_C_F0504_v1.md#statement) | Sites, strict pencil, invertible sizes and Schur notation. |
| support | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the almost-sure comparison. |
| dependency | [Disks, minors and height comparison (2)–(3)](Yin_C_F0504_v1.md#heights) | Regular disks and common exterior heights. |
| dependency | [Complementary minor identity](Yin_C_F0506_v1.md#inverse) | Complementary minor identity only. |
| dependency | [Reflected change test](Yin_C_F0503_v1.md#statement) | Observation test on all column sets with a single score. |
| dependency | [Ordinary visibility and tail bounds](Yin_C_F0502_v1.md#statement) | Ordinary witnesses and singular tail for the Schur correction. |
| dependency | [Conditional mark construction](Yin_C_F0504_v1.md#application) | Revelation, graph, summable comparison and Borel implementation. |
| dependency | [Partial recovery](Yin_C_F0495_v1.md#statement) | Absolute estimate for one scalar observation with no size lower bound. |
| dependency | [Common dimension count](Yin_C_F0504_v1.md#dimension) | Common sites and summation of additional dimensions. |

### Decision projection-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:09 |
| status | proved |
| reason | The absolute projection error cancels the scale of the adjugate. The separately selected minor then controls both interpolation coefficients and errors. The review checked the common mark law and both normalizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Projected inverse](#statement) | One common small subspace and the transpose assertion. |
| argument | [Common normalization](#scale) | Proof beginning with both choices of minors. |
| support | [Partial recovery](#observation) | Conditional events, absolute errors and all subsets of the selected columns. |
| support | [Column extension](#columns) | The two minor ratios, tail control, area exceptions and exhaustion. |
| dependency | [Strict algebraic pencil, sites and Schur complement](Yin_C_F0504_v1.md#statement) | Sites, strict pencil, invertible sizes and Schur notation. |
| support | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the almost-sure comparison. |
| dependency | [Disks, minors and height comparison (2)–(3)](Yin_C_F0504_v1.md#heights) | Regular disks and common exterior heights. |
| dependency | [Complementary minor identity](Yin_C_F0506_v1.md#inverse) | Complementary minor identity only. |
| dependency | [Reflected change test](Yin_C_F0503_v1.md#statement) | Observation test on all column sets with a single score. |
| dependency | [Ordinary visibility and tail bounds](Yin_C_F0502_v1.md#statement) | Ordinary witnesses and singular tail for the Schur correction. |
| dependency | [Conditional mark construction](Yin_C_F0504_v1.md#application) | Revelation, graph, summable comparison and Borel implementation. |
| dependency | [Partial recovery](Yin_C_F0495_v1.md#statement) | Absolute estimate for one scalar observation with no size lower bound. |
| dependency | [Common dimension count](Yin_C_F0504_v1.md#dimension) | Common sites and summation of additional dimensions. |
| review | [Independent review](../audits/reviews/Yin_R_F0511_v1.md#finding) | All estimates including the two orientations, fixed fraction and pathwise exhaustion. |
