---
author: Yin
---

# Recovery up to \(2r-1\) dimensions for strict algebraic pencils

<a id="statement"></a>
## A common subspace at all large losses

Use [the array model and ordinary sites](Yin_C_F0502_v1.md#statement) there, including the same \(A,T,O,M,q\), with arbitrary coupling across sizes.
For a nonzero noise coefficient of the strictly expanding tuple let \(r\) be its rank over the given finite extension of \(\mathbb C(z)\).
In particular one may take the smallest such rank.
Write
\[
 \begin{split}
  H&=M_{T,T},\qquad
  L=M_{O,O}-M_{O,T}H^{-1}M_{T,O},\qquad N=q|O|,\\
  b&=\log n,\qquad h_n=\lceil400q^2 b\rceil,\qquad
  \ell_j=\log^- s_j(L),\quad s_1(L)\le\cdots\le s_N(L).
 \end{split}
\]
Take the empty correction and determinant one when \(T\) is empty.
Assert the result on sizes where \(M,H\) are invertible over the field, ignoring the null sets of singular evaluations.
There is no requirement on the probability of those sizes.

Off a fixed finite set of base points take a fixed compact region of regular levels, using all sheets.
For each fixed \(\epsilon>0\), almost surely eventually there is a subspace \(V\subseteq(\mathbb C^q)^O\) of dimension at most \(\epsilon n\), common to the region.
Outside a subset of base area \(o(1)\), for every
\[
                    2r\le j\le h_n,\qquad \ell_j\ge n/b^3 ,
\]
there is a subspace of dimension at least \(j-2r+1\) on which every unit \(v\) satisfies
\[
                  \|L v\|,\quad\operatorname{dist}(v,V)
                                         \le e^{-\ell_j+n/b^4}.        \tag{1}
\]
There is a second such space and conclusion for \(L^{\mathsf T}\).
Both spaces together may be required to have total dimension at most \(\epsilon n\) by adjusting the fraction.
The subspaces supplying the individual vectors in (1) can depend on both \(j\) and the level.
The same conclusion holds at any one fixed regular level eventually almost surely on sizes with invertible evaluations there, without area exceptions, with the spaces allowed to depend on that fixed level.

With the [tail estimate (2)](Yin_C_F0502_v1.md#statement), (1) locates the losses beyond a fixed number of indices for the [almost-sure comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It does not control losses at indices \(1,\ldots,2r-1\), and (1) alone does not give a limit for a sum of logarithms.
No gap or upper bound on any \(\ell_j\) is assumed.

<a id="heights"></a>
## Simultaneous control of the exterior heights

Write the chosen coefficient as \(B C\), using \(r\) basis columns and their coordinate matrix over the field.
Remove the finitely many base points needed for the [regular charts](Yin_C_F0492_v1.md#statement) of the generators, the coefficient and factor matrices and fixed left and right inverses for \(B,C\), respectively.
Include also the finite exclusions for ordinary visibility with fraction \(1/100\).
Use the [reflected change test](Yin_C_F0503_v1.md#statement) with
\[
               \lambda=\xi=1/100,\quad A_0=6,\quad B_0=20,\qquad
                 g=n/b^6,\quad w=n^{1-1/1000}.
\]
Its positive observation fraction \(\eta\) can be fixed before any factor norm bounds.
Take also the finite exclusions for [partial recovery](Yin_C_F0495_v1.md#statement) at this fraction with dimension exponent \(1/10\).
Make the same choices with transposed coefficients and factors \(C^{\mathsf T}, B^{\mathsf T}\).
Use finitely many fixed disks in regular charts covering the compact region on all sheets with room for enlargement.
It suffices to work in one such disk and branch.

Use grid disks \(D\) of radius \(n^{-1/200}\) and step one quarter of the radius, meeting this fixed disk.
The number is \(O(n^{1/100})\) and the overlap is bounded.
For \(0\le j\le h_n\) set
\[
   F_j(z)=\log\max_{|I|=|J|=N-j}
                         |(\det H)\det L_{I,J}|,\quad
   v_j(D)=\sup_{8D} F_j .
\]
Minors in this formula use individual coordinates, not necessarily whole sites.
Use the bordered determinant extension of each product.
Indeed it is the minor of \(M\) keeping all the eliminated coordinates and \(I,J\) respectively, in block order.
These are polynomial expressions of degree \(O(n)\) in a fixed list, including when the entries of \(H^{-1}\) have poles.
On sizes in use \(N\ge h_n\) eventually by the site choice, and the heights are finite by field invertibility.

Except on grid disks of total area \(o(1)\), there is a point \(z_*\in D\) off the singular evaluations with
\[
              0\le v_j-F_j(z_*)\le w/20\qquad(0\le j\le h_n).         \tag{2}
\]
In fact outside an area \(o(1)\) in the fixed disk, the same inequalities hold at the point in question in every grid disk containing it.

Apply the [local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) in a slightly enlarged fixed disk to the vector of minors with maximum norm, at relative radius a constant times \(n^{-1/200}\) sufficient to include \(8D\) from any point of \(D\).
The integrated upper oscillation is \(O(n^{1-1/400})\) per index, uniformly for these polynomial families.
Markov at \(w/20\) and summation over \(O(b)\) indices cost \(o(1)\) area.
Disks without any point remaining have total area \(o(1)\) by bounded overlap.
The operator norm of the exterior power differs from its largest absolute matrix entry by at most a factor \(\binom Nj\), with log \(O_q(b^2)\).
Successive exterior norms give the singular values, with common \(|\det H|\) canceling.
At a point with (2) we therefore have
\[
                |\ell_j-(v_j-v_{j-1})^+|\le w/4 .                     \tag{3}
\]

For a disk as in (2) and \(2r\le j\le h_n\), suppose
\[
               t=v_j-v_{j-1}\ge n/(2b^3).
\]
Choose a minor in \(F_j\) and a point in \(D\) off the singular evaluations at which the product has modulus at least \(e^{v_j-w/10}\).
We may use the first acceptable minor and point in a countable dense list in a fixed order.
Write \(p\) for that product multiplied by \(e^{-v_j}\).
Use the [adjugate pivot columns](Yin_C_F0435_v1.md#pivot) for \(L\) and \(L^{\mathsf T}\) with this minor and its transpose and common scale \(e^{-v_j}\det H\).
Denote the two matrices of \(j\) columns by \(Z,\widetilde Z\).
The respective nonpivot rows form \(p I_j\) in suitable orders.
The other rows are the negative adjugate of the pivot applied to the nonpivot columns in the pivot rows, times the scale.
Thus their entries and those of \(L Z,L^{\mathsf T}\widetilde Z\) are zero or signed scaled bordered minors, of the two consecutive orders.
On \(8D\) they give
\[
    \|Z\|,\|\widetilde Z\|\le e^{w/2},\qquad
            \|L Z\|,\|L^{\mathsf T}\widetilde Z\|\le e^{-t+w/2}.        \tag{4}
\]
These estimates only need the existence of the indicated minor and score.
Polynomial factors in the dimensions are absorbed by \(e^{w/2}\).
On \(D\) except relative area \(O(w/g)\), one has \(|p|\ge e^{-g}\), by submean on the triple-radius disk centered at the chosen point using \(|p|\le1\) on \(8D\).

<a id="application"></a>
## Testing the same choices on the alternative configurations

Take \(W\) to be the first column of \(\widetilde Z\).
At the point used to choose the minor this column has norm at least \(e^{-w/10}\).
After unit normalization the residual there is at most \(e^{-b^4}\) by (4).
Use the transpose visibility estimate of the ordinary sites with empty source set and a normalized column of \(B\), whose norm before normalization is bounded below on the chart.
Consequently, almost surely eventually for all these choices, at all but fewer than \(n/100\) ordinary sites,
\[
                     \sup_D\|B^{\mathsf T}W_i\|\ge e^{-w}.              \tag{5}
\]
Indeed the normalized scalar modulus exceeds \(e^{-b^3}\) at the chosen point outside those sites.
The correction in \(L\) and its adjoint have the prescribed ranges by the off-diagonal blocks through \(T\) and Hermitian reflection.

Use the [independent marks](Yin_C_F0441_v1.md#statement) on the single chosen color, taking its scalar coefficient one there.
Keep the other colors independent and fixed when varying these marks.
Reveal candidate data and diagonals, then marks on edges meeting \(A\), then those meeting \(T\).
The sets are available before each exposure.
On the remaining ordinary sites outside \(A\) split into two almost equal parts by index.
Use the first for centers, the second for leaves.
By the eligible cut estimate there with fraction \(1/100\), all but fewer than \(n/100\) first-part sites have at least \(n/10\) eligible neighbors in the second, when \(|A|+|T|=o(n)\).
Otherwise the cut from those sites to the second part, of size at least \(n/3\), contradicts the lower edge count.
Use just the centers meeting this degree bound, at least \(n/4\) for large \(n\).
Expose all remaining marks off the resulting bipartite graph.
The graph used for this last step is known before that exposure.
Its independent marks have the required common law and both weight bounds, while \(H\) and the correction are unchanged.
All failures of the eligible graph or site sizes are summable.

For fixed \(D,j\) let the event on the remaining marks require field invertibility, the score threshold, successful choice of the pivot as specified, and (5) at all but at most \(n/100\) ordinary sites.
Use each member's own heights and pivot, hence its own \(W\).
By (4) and (5) the reflected change test applies.
For each \(2r\)-column submatrix \(Y\) of \(Z\) it gives, outside relative area \(O(n^{-\rho})\) in \(D\), the observation families of (3) there with threshold \(e^{-t+22g}\).
No gap in the values of the score is required.

Here are details for passing this conditional estimate to the given coupling.
The pivot choices are countable tests and the suprema of the extended expressions use continuous functions on disks.
Field nonvanishing can be tested on a countable dense set in the chart.
For the conclusion with threshold relaxed to \(e^{-t+23g}\), use at most \(C n^{4\lambda}\) sets of leaves and spaces spanned by rational complex columns.
This suffices since any finite set of subspaces can be approximated in projection norm to arbitrary precision at the given size and the \(Y\)'s have bounded norm on \(D\).
At each point the admissibility of some unit coefficient is a minimum over a compact sphere, and the area of the uncovered set is measurable.
Thus the relaxed implication for the finite choices of columns is Borel and refers only to the input arrays and their prescribed sites, even though the proof uses extra random variables.
The candidate data and independent marks realize the single-size law of those arrays.
The bound \(n^{-20}\) on conditional failure wherever the graph prerequisites hold sums over disks, indices and sizes, also for the other orientation by using the transposed input.
Apply summability to the Borel implication and use the eventual visibility and choice of sites separately.
This gives the asserted observation families almost surely eventually, without requiring visibility to be independent of the marks.

<a id="dimension"></a>
## Keeping all but a fixed number of the dimensions

Use partial recovery with the omitted set \(T\) on each family, with the stated fraction \(\eta\) and coordinate parameter arbitrarily small and fixed.
The \(q\) copies to recover are the combinations of the columns of \(Y\) with the rows of the coefficient matrix \(u\) in the reflected change test.
Their residuals modulo \(\mathcal J\otimes\mathbb C^q\) have combined norm at most \(e^{-t+w/2}\) by (4).
Their trace is exactly the recovered scalar with error at most \(e^{-t+23g}\).
The recovery theorem gives an additional space of dimension at most \(C n^{1/10+\xi+\lambda}\), with one common exceptional site set for all the families.
Use the sum of all the coordinate projections onto single copies of these additional spaces, and include every channel of the common exceptional sites, restricted to \(O\).
Call the resulting space \(V\).
The extra dimensions beyond the common sites, summing also over the finitely many charts, are at most
\[
       O\left(n^{1/100} (1+h_n)^{2r+1} n^{4\lambda}
                                           n^{1/10+\xi+\lambda}\right)
                                                           =o(n).
\]
The common sites cost at most \(\epsilon n/2\) dimensions by choosing the coordinate parameter sufficiently small.
One can also sum over finitely many charts with separate common sites, allocating smaller fractions to each.
The region can be covered after the finite exclusions since the recovery theorem needs those exclusions only for the chosen observation fraction, independently of the coordinate parameter.
Use the same construction separately for the transpose.

Outside relative area \(O((1+h_n)^{2r+1}(n^{-\rho}+w/g))=o(1)\) on each retained grid disk, the observations and \(|p|\ge e^{-g}\) hold together for all the indices and column choices in use.
Intersect also with (2) at the point, at a further cost \(o(1)\) in total area by the upper oscillation estimate.
For every \(j\) in the conclusion the score threshold is met by (3).
At each such point, for each \(2r\)-column subset, at least one row of its \(u\) has norm at least \(1/\sqrt q\).
After normalizing that row we obtain a unit coefficient column \(v'\) supported on the chosen subset with
\[
                    \|(1-\pi_V)Z v'\|\le e^{-t+24g}.                   \tag{6}
\]
Indeed the factor in precision from partial recovery is at most \(e^{O(b^2)}\), which is absorbed together with the normalization.

To see what this implies on all \(j\) columns, take the top \(2r\) right singular vectors of \((1-\pi_V)Z\) and put their adjoints in a matrix \(Q\).
Some \(2r\)-column minor of \(Q\) has modulus at least \(\binom j{2r}^{-1/2}\) by Cauchy–Binet.
Since all singular values of this submatrix are at most one, its smallest is at least that same lower bound.
Apply (6) on just those columns.
The \(2r\)-th largest singular value of \((1-\pi_V)Z\) is thus at most \(\binom j{2r}^{1/2} e^{-t+24g}\).
On a coefficient space of dimension \(j-2r+1\) this bounds the entire projected map.
Its image under \(Z\) has that dimension since \(s_{\min}(Z)\ge |p|\ge e^{-g}\).
For unit vectors in this image the residual by (4) and distance to \(V\) are at most \(e^{-t+26g}\), giving (1) by (3).
The disk count times individual disk area is bounded, so the total exceptions have area \(o(1)\).
For just one fixed point one may take the first \(h_n\) right singular vectors themselves and do the same for the transpose.
This completes the proof.

## Current assessment

[Selected decision](#decision-rank-reviewed)

## Assessment history

### Decision rank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:47 |
| status | open |
| reason | One coefficient combination from every set of \(2r\) pivot columns bounds all but the largest (2r-1) singular values of their projection off the common space. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common spaces](#statement) | The two orientations on fixed compact sets, with the index loss controlled by the active rank. |
| argument | [Heights and pivots](#heights) | Full proof beginning with common regular charts, area bounds and pivot columns. |
| support | [Ordered changes](#application) | Labels, graph exposure, conditional estimates and transfer to the given coupling. |
| support | [Dimension recovery](#dimension) | Scalar observation, support count and the Cauchy–Binet step. |
| dependency | [The array model and ordinary sites](Yin_C_F0502_v1.md#statement) | Model, site information, simultaneous visibility and tail context. |
| dependency | [Almost-sure comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| dependency | [Regular charts](Yin_C_F0492_v1.md#statement) | Regular chart choice and degrees. |
| dependency | [Reflected change test](Yin_C_F0503_v1.md#statement) | Ordered comparison, left column and family dimensions. |
| dependency | [Partial recovery](Yin_C_F0495_v1.md#statement) | From one scalar on the leaf set to all vector combinations. |
| dependency | [Local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Normed families of exterior minors. |
| dependency | [Adjugate pivot columns](Yin_C_F0435_v1.md#pivot) | Adjugate and bordered minor identities. |
| dependency | [Independent marks](Yin_C_F0441_v1.md#statement) | Single color marks, weights and eligible graph. |

### Decision rank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:52 |
| status | proved |
| reason | The scalar measurement applied to each set of pivot columns yields the projected singular bound by Cauchy–Binet. The independent review checked the conditioning and the common space over the region. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common spaces](#statement) | The two orientations on fixed compact sets, with the index loss controlled by the active rank. |
| argument | [Heights and pivots](#heights) | Full proof beginning with common regular charts, area bounds and pivot columns. |
| support | [Ordered changes](#application) | Labels, graph exposure, conditional estimates and transfer to the given coupling. |
| support | [Dimension recovery](#dimension) | Scalar observation, support count and the Cauchy–Binet step. |
| dependency | [The array model and ordinary sites](Yin_C_F0502_v1.md#statement) | Model, site information, simultaneous visibility and tail context. |
| dependency | [Almost-sure comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| dependency | [Regular charts](Yin_C_F0492_v1.md#statement) | Regular chart choice and degrees. |
| dependency | [Reflected change test](Yin_C_F0503_v1.md#statement) | Ordered comparison, left column and family dimensions. |
| dependency | [Partial recovery](Yin_C_F0495_v1.md#statement) | From one scalar on the leaf set to all vector combinations. |
| dependency | [Local oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Normed families of exterior minors. |
| dependency | [Adjugate pivot columns](Yin_C_F0435_v1.md#pivot) | Adjugate and bordered minor identities. |
| dependency | [Independent marks](Yin_C_F0441_v1.md#statement) | Single color marks, weights and eligible graph. |
| review | [Independent review](../audits/reviews/Yin_R_F0508_v1.md#finding) | All orientations, height and area controls, ordered comparison hypotheses, Borel transfer and codimension. |
