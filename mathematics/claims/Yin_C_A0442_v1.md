---
author: Yin
---

# Width obstructions to nonintegral rank from overlapping rectangles

This investigation for Yin concerns [the complex Atiyah question](../tasks/Yin_T_A0001_v1.md#contract).
The delegated strategy agent proposed the construction and continued the proof as a research agent on 13 December 2026 UTC.
The finite inequalities below are independent of any proposed geometric realization.

## Statement

Let \(I,J\) be finite nonempty sets, let \(E\subseteq I\times J\) be nonempty and write \(h\) for the largest number of its cells in distinct rows and distinct columns.
Consider a finite indexed family of nonempty rectangles \(B:=I_B\times J_B\subseteq E\) covering \(E\).
In a torsion-free discrete group \(G\) choose a label \(g_{ij}\) for each cell of \(E\) so that on every rectangle
\[
              g_{ij}=\ell_{Bi}^{-1}r_{Bj}
              \qquad(i\in I_B,\ j\in J_B) .                         \tag{1}
\]
Here the two families of group elements on the right may depend on \(B\).
Let \(X\) have entries \(g_{ij}\) on \(E\) and zero elsewhere.
Write \(\operatorname{rk}_G X\) for the trace of the projection onto the closure of the range of its left convolution operator from \(\ell^2(G)^J\) to \(\ell^2(G)^I\).
Traces use the group trace and the unnormalized matrix trace, so the kernel has dimension \(|J|-\operatorname{rk}_G X\).

For an integer \(k\ge 1\) seek positive integers \(d_B\) and matrices \(L_{iB}\in M_{k,d_B}(\mathbb C)\), \(R_{Bj}\in M_{d_B,k}(\mathbb C)\) such that
\[
       \sum_{B\ni(i,j)} L_{iB}R_{Bj}=I_k \qquad ((i,j)\in E).
                                                                  \tag{2}
\]
Put \(p_B:=d_B/k\) and \(S:=\sum_B p_B\).
For example, one can assign orthogonal projections \(\pi_B\) of rank \(d_B\) in \(\mathbb C^k\) whose sum at each cell is the identity.
In this case use the same isometry onto \(\operatorname{ran}\pi_B\) at each row of \(B\) and its adjoint at each column.
The general test (2) also allows coefficients depending separately on the row and column.

Equations (1)–(2) give an upper bound \(S\) on the regular rank of \(X\).
The proposed test asks for \(S\notin\mathbb Z\) and a lower bound strictly greater than \(\lfloor S\rfloor\).
Assume the row and column cycle exclusions in the [geometric condition](#geometric-condition).
The following conclusions rule out this test.

1. For the cell sums and maxima in (4), if \(F_{ij}\ge r_{ij}\) at every covered cell, then \(S\ge h\).
   This includes \(d_B\le k/2\) for every \(B\).
2. Under (11), the [two weighted bounds (13)](#a-second-obstruction) give an integer upper bound at most \(S\) if all rectangle perimeters are the same, or under the specified comparison of perimeters along a maximum matching with restricted use of the largest shares.
3. Under (11) the same exclusion holds for arbitrary perimeters if every cell belongs to at most two rectangles.

The matching bound (10) holds without cycle or weight assumptions under (1).

## Argument

### Factorizations and rank bounds

Equations (1) and (2) yield a factorization of \(X\otimes I_k\) through \(\sum_B d_B\) coordinates.
The two block matrices have entries \(\ell_{Bi}^{-1} L_{iB}\) and \(r_{Bj}R_{Bj}\) on the indicated incidences and zero elsewhere.
Their product has the stated entries since the group labels commute with the complex coefficients and every term at a given cell uses the same \(g_{ij}\).
The range dimension of the product is at most the number of intermediate coordinates, by polar decomposition of the left factor, and permutation of coordinates identifies the product with \(k\) copies of \(X\).
Consequently
\[
                       \operatorname{rk}_G X\le S.                 \tag{3}
\]
The objective is to achieve \(\lfloor S\rfloor<\operatorname{rk}_G X\) with \(S\notin\mathbb Z\).
An exact lower bound can in principle be obtained from finitely many group products.
For \(D>\|X\|^2\), the traces of \(I-(I-X^*X/D)^l\) increase to \(\operatorname{rk}_G X\) by the spectral theorem.
Any one trace strictly above \(\lfloor S\rfloor\) would suffice.
This would refute [A0001](../tasks/Yin_T_A0001_v1.md#contract) with a matrix over the integral group ring.
There is no implication here to a scalar zero product in [A0002](../tasks/Yin_T_A0002_v1.md#contract) or to a kernel projection outside the division closure in [A0003](../tasks/Yin_T_A0003_v3.md#contract).

In fact \(\operatorname{rk}_G X\le h\) without (1) or (2).
For a set \(A\subseteq I\) let \(N(A)\) be its neighboring columns.
The rows in \(A\) use at most \(|N(A)|\) input coordinates, and the remaining rows use at most \(|I|-|A|\) output coordinates.
Thus \(\operatorname{rk}_G X\le |I|-|A|+|N(A)|\).
To see why the minimum over \(A\) equals \(h\), set \(c:=\max_A(|A|-|N(A)|)\).
Adjoining \(c\) columns adjacent to every row gives a matching covering \(I\) by [Hall's theorem as stated in CMNR26, Theorem 2.18, p. 8](../literature/pdf/CMNR26--arxiv-v1.pdf#page=8).
Removing the added columns leaves at least \(|I|-c\) matched rows, and every matching leaves at least \(c\) rows unmatched by the definition of \(c\).
In particular (3) can serve the proposed purpose only for \(S<h\).

### Geometric condition

For each fixed row \(i\) form a bipartite graph with one vertex for each column \(j\) in that row and one for each block \(B\) containing the row.
Join \(j\) to \(B\) when \(j\in J_B\).
Define the column graphs with the roles reversed.
Assume the following condition.

* Each row graph and each column graph has no cycles of length four or six.

One motivation is the following triangle complex.
Take vertices \(V_i,W_j,O_B\), edges from \(V_i\) to \(W_j\) on \(E\), and edges from \(O_B\) to every \(V_i,W_j\) of \(B\).
Fill the triangle on \(O_B,V_i,W_j\) for each cell of \(B\).
Joining the vertices in a connected component to a base point by chosen paths gives based edge labels in its fundamental group.
The triangle boundary gives (1).
Give the triangles the Euclidean right isosceles metric with the right angle at \(O_B\) and legs of length one.
At \(O_B\) the link is a complete bipartite graph with edge lengths \(\pi/2\).
At \(V_i,W_j\) the links are the row and column graphs with edge lengths \(\pi/4\).
Thus the indicated cycle exclusions give the link length bound \(2\pi\) in each case.
This is the Euclidean counterpart of the link calculation in [MD26b, Lemma 5.1, p. 13](../literature/pdf/MD26b.pdf#page=13).
For a proposed counterexample this would leave the application of the metric link criterion and the Cartan–Hadamard theorem to obtain a complete \(\mathrm{CAT}(0)\) universal cover.
A finite-order deck transformation would then fix the circumcenter of an orbit, hence would be trivial.
The metric results cited in that argument of MD26b have not been independently checked here for the Euclidean variant.
The obstruction below is a statement about finite sets alone and uses none of these geometric results.

### A lower bound on the total width

For arbitrary positive real weights \(p_B\) write
\[
   r_{ij}:=\sum_{B\ni(i,j)}p_B,\qquad
   m_{ij}:=\max_{B\ni(i,j)}p_B,\qquad
   F_{ij}:=r_{ij}^{\,2}-(2m_{ij}-r_{ij})_+^2 \qquad ((i,j)\in E),
                                                               \tag{4}
\]
where \(t_+:=\max(t,0)\).
The notation \(r_{ij}\) here concerns the weights and is separate from the group labels \(r_{Bj}\) of (1).

**Proposition.**
Under the cycle exclusions above, if \(F_{ij}\ge r_{ij}\) on \(E\), then
\[
                               \sum_B p_B\ge h .                  \tag{5}
\]
In particular (2) cannot give the proposed counterexample when every \(d_B\le k/2\).
Indeed ranks in (2) imply \(r_{ij}\ge1\) for \(p_B=d_B/k\), so in this case \(2m_{ij}\le r_{ij}\) and \(F_{ij}=r_{ij}^2\ge r_{ij}\).

#### A quadratic inequality on the blocks of a row

At each cell \(e=(i,j)\) choose unit vectors \(v_{B,e}\in\mathbb R^2\) for \(B\ni e\) with
\[
            \left\|\sum_{B\ni e}p_B v_{B,e}\right\|
                          =(2m_{ij}-r_{ij})_+ .
\]
To see existence, the possible lengths of a sum of planar vectors with prescribed lengths form an interval, by continuity and connectedness of a product of circles.
If the lengths used so far have sum \(s\) and maximum \(m\), this interval is \([(2m-s)_+,s]\).
The formula holds for a single length.
On adding a length \(a\), the new maximum is \(s+a\) and the minimum is the distance from \(a\) to the old interval, which equals \((2\max(m,a)-s-a)_+\).
This proves the formula by induction.
Use these same vectors in both the row and column calculations and put
\[
            A_{BC,e}:=1-\langle v_{B,e},v_{C,e}\rangle
                          \quad(B,C\ni e).
\]
The coefficients are nonnegative and \(A_{BB,e}=0\).
By expanding the squared norm we obtain
\[
                  \sum_{B,C\ni e}p_Bp_C A_{BC,e}=F_{ij}.           \tag{6}
\]
Pairs are ordered in every quadratic sum.

For any nonnegative \(q_B\) on the blocks of row \(i\) we claim
\[
 \sum_{j\in N(\{i\})}\ \sum_{B,C\ni(i,j)}q_B q_C A_{BC,(i,j)}
                    \le \left(\sum_{B:\ i\in I_B}q_B\right)^2.      \tag{7}
\]
Join two different blocks in this row if they have a common column.
They have at most one such column by the four-cycle exclusion.
In any clique of at least two blocks all pairs meet at the same column.
Indeed a third block meeting a fixed pair elsewhere would either share two columns with one member or give a six-cycle in the row graph.

Use the nonadjacent-coordinate step from [Motzkin and Straus, Theorem 1, pp. 533–534](../literature/pdf/MS65.pdf#page=1).
If two positive coordinates are nonadjacent, the left side of (7) is affine as we redistribute their fixed sum between them.
There are no square terms or mutual product.
Moving the entire sum to a suitable endpoint does not decrease the left side.
Repeating reduces the positive support to a clique.
For a singleton the left side is zero.
For a larger clique at column \(j\) it is
\[
             \left(\sum_B q_B\right)^2
                 -\left\|\sum_B q_B v_{B,(i,j)}\right\|^2 .
\]
This proves (7), with the empty case immediate.
The same inequality holds for each column.

#### Coupling the two inequalities

Restrict to the rows and columns of a matching of size \(h\) and intersect each rectangle with this smaller array.
Keep the original indices of nonempty intersections and discard empty ones.
The links are subgraphs of the original links and all quantities (4) are unchanged on retained cells.
The sum of retained weights is at most the original sum, so it suffices to prove (5) for this square array with a perfect matching.
Continue to use the same notation.

Choose arbitrary positive \(x_i,y_j\) and write
\[
 a_B:=\sum_{i\in I_B}x_i,\qquad b_B:=\sum_{j\in J_B}y_j,\qquad
 z_{ij}:=x_i y_j r_{ij}\quad ((i,j)\in E).
\]
Let \(z_{ij}:=0\) outside \(E\), and let \(M\) be the largest row or column sum of \(z\).
In (7) take \(q_B:=p_B\sqrt{b_B/a_B}\), multiply by \(x_i^2\) and sum over all rows.
The sum of the right sides is bounded by
\[
 \begin{aligned}
  \sum_i x_i^2\left(\sum_{B:\ i\in I_B}p_B\sqrt{b_B/a_B}\right)^2
   &\le\sum_i x_i^2\left(\sum_{B:\ i\in I_B}p_B b_B\right)
                    \left(\sum_{B:\ i\in I_B}p_B/a_B\right)\\
   &\le M\sum_i x_i\sum_{B:\ i\in I_B}p_B/a_B
    = M\sum_B p_B .
 \end{aligned}                                                    \tag{8}
\]
The first inequality is Cauchy–Schwarz.
The second uses \(x_i\sum_{B:\ i\in I_B}p_B b_B=\sum_j z_{ij}\), where the full rectangle at \(B\) is essential.
The equality uses the definition of \(a_B\).
For the columns use \(q'_B:=p_B\sqrt{a_B/b_B}\) and \(y_j^2\) to get the same upper bound.

In the sum of the two left sides, the multiplier of \(p_Bp_C A_{BC,(i,j)}\) is
\[
              x_i^2\sqrt{\frac{b_B b_C}{a_B a_C}}
              +y_j^2\sqrt{\frac{a_B a_C}{b_B b_C}}
                      \ \ge\ 2x_i y_j .
\]
Using (6) and nonnegativity gives
\[
 M\sum_B p_B\ \ge\ \sum_{(i,j)\in E} x_i y_j F_{ij}
                 =\sum_{(i,j)\in E}z_{ij}\,\frac{F_{ij}}{r_{ij}} . \tag{9}
\]

#### Approximate diagonal scaling

We only need a sequence of positive factors along which every row and column sum of \(z\) tends to one.
This is the scalar matrix case of [approximate positive scaling in Gur04, Theorem 4.6](../audits/literature/Gur04/Yin_U002.md#gur04-u002).
Here is a direct proof that also allows cells outside all perfect matchings.
For real vectors \(s,t\) put
\[
 f(s,t):=\sum_{(i,j)\in E}r_{ij}\exp(s_i+t_j)-\sum_i s_i-\sum_j t_j .
\]
The summands on a fixed perfect matching absorb the two linear sums since \(r\exp(u)-u\) is bounded below for each \(r>0\).
Thus \(f\) has a finite lower bound \(L\).
For \(\epsilon>0\) minimize \(f(s,t)+\epsilon\|(s,t)\|^2\), which is continuous and tends to infinity at infinity.
At a minimum, comparison with the origin and the gradient equation give
\[
      \|\nabla f(s,t)\|\le 2\sqrt{\epsilon(f(0,0)-L)} .
\]
Taking \(x_i:=\exp(s_i)\), \(y_j:=\exp(t_j)\), the gradient consists of the row and column sums of \(z\) minus one.
Consequently \(M\rightarrow1\) and \(\sum z_{ij}\rightarrow h\) as \(\epsilon\rightarrow0\).
Since \(F_{ij}/r_{ij}\ge1\), inequality (9) gives (5).

### Rectangles with a large share of the width

The estimate (5) with no condition on the weights beyond \(r_{ij}\ge1\) would be false.
For example a single \(s\)-by-\(s\) rectangle of weight one has \(h=s\) and \(S=1\).
In that case (1) already gives the integer upper bound one.
We next take such bounds into account.

#### A matching with limited use of designated rectangles

Let \(\mathcal D\) be any family of pairwise cell-disjoint rectangles among the given blocks, and write \(h_{\mathcal D}\) for the largest size of a matching using at most one cell of each member of \(\mathcal D\).
Then
\[
                        \operatorname{rk}_G X\le h_{\mathcal D}.      \tag{10}
\]
To see this, for \(D\in\mathcal D\) let the corresponding column of \(U\) and row of \(V\) have the entries \(\ell_{Di}^{-1}\), \(r_{Dj}\) of (1) on the rows and columns of \(D\), with zeros elsewhere.
Write \(t:=|\mathcal D|\).
The matrix
\[
                   Z:=\begin{pmatrix}X-UV&U\\ V&-I_t\end{pmatrix}
\]
has rank \(t+\operatorname{rk}_G X\), since adding \(U\) times the bottom rows to the top rows and then clearing the lower left block by a column operation reduces it to \(\operatorname{diag}(X,-I_t)\).
The upper left support consists of precisely the cells outside the designated rectangles, by disjointness.

The ordinary matching number of the support of \(Z\) is \(t+h_{\mathcal D}\).
A matching of the prescribed kind for \(X\) can be lifted by replacing any chosen cell \((i,j)\in D\) by the two cells \((i,D)\) and \((D,j)\), and using the new diagonal at every other \(D\).
Conversely, in a maximum matching for \(Z\), a new row and its corresponding new column cannot both be unused.
If exactly one is used, replace the incident edge by their common diagonal.
After such replacements every pair of new coordinates used off the diagonal can be replaced by one cell of its rectangle, since the whole rectangle is present.
The new diagonal edges are discarded.
This gives a matching of the prescribed kind for \(X\) with the size decreased by \(t\), proving the equality of matching numbers.
The ordinary rank bound for \(Z\) gives (10).

#### A second obstruction

Suppose the cycle exclusions hold.
Assume for now
\[
                 \sum_{B\ni e} p_B=1\qquad(e\in E),                \tag{11}
\]
as in the projection construction by taking traces.
No restriction on \(k\) or on the largest \(p_B\) is needed.
Take \(\mathcal D:=\{B:p_B>1/2\}\), whose members are pairwise cell-disjoint by (11), and put
\[
                  w_B:=\min(p_B,1-p_B),\qquad
                  c_B:=|I_B|,\qquad f_B:=|J_B|.
\]
At each cell \(e\in B\) one has
\[
                      w_B\le\sum_{C\ni e,\ C\ne B} w_C .          \tag{12}
\]
Indeed, when there is a designated rectangle at the cell, its reduced weight equals the sum of all the others.
Otherwise (12) follows from (11) and \(p_B\le1/2\) there.

**Proposition.**
For every matching \(M\) in \(E\), writing \(n_B:=|M\cap B|\), one has
\[
 \sum_B n_B f_B w_B\le\sum_B c_B w_B,\qquad
 \sum_B n_B c_B w_B\le\sum_B f_B w_B .                            \tag{13}
\]
In particular, if all the numbers \(c_B+f_B\) are the same then
\[
                    \operatorname{rk}_G X\le h_{\mathcal D}\le S.  \tag{14}
\]
This supplies an integer upper bound at most \(S\) and excludes the desired strict lower bound above \(\lfloor S\rfloor\).

For (13), fix a matched cell \((i,j)\).
The blocks \(B\) through it have no further common column in row \(i\) by the four-cycle exclusion.
For each such block \(B\) and each \(l\in J_B\setminus\{j\}\), the other blocks \(C\) through \((i,l)\) have combined weight at least \(w_B\) by (12).
None contains \((i,j)\), by the four-cycle exclusion again.
No such \(C\) can be counted twice for the same \(B\), since this would give two common columns.
If it were counted for different \(B,B'\) at columns \(l,l'\), the row graph would contain the six-cycle
\[
                           j,B,l,C,l',B',j .
\]
Adding the weights of the blocks through \((i,j)\) to the lower bounds from their other columns therefore gives
\[
                 \sum_{B\ni(i,j)} f_B w_B
                         \le \sum_{B:\ i\in I_B} w_B .
\]
Sum over \(M\) and use that no row occurs twice to get the first inequality of (13).
Exchanging the roles of the rows and columns gives the second.

When \(c_B+f_B\) is constant, adding the two inequalities gives \(\sum_B n_B w_B\le\sum_B w_B\).
Take \(M\) attaining \(h_{\mathcal D}\).
Since \(p_B-w_B\) can be positive only when \(n_B\le1\), we have
\[
     h_{\mathcal D}=\sum_B n_B p_B
         \le \sum_B w_B+\sum_{D\in\mathcal D}(p_D-w_D)=S .
\]
The equality on the left uses (11).
This proves (14) by (10).

The proof gives the same conclusion whenever there is a maximum matching of the prescribed kind and a number \(u>0\) for which
\[
 c_B+f_B\ge u\text{ if }n_B\ge2,\qquad
 c_B+f_B\le u\text{ if }n_B=0
 \quad(w_B>0).
\]
Indeed, \(\sum_B u(n_B-1)w_B\le\sum_B(c_B+f_B)(n_B-1)w_B\le0\).
In particular any failure of \(h_{\mathcal D}\le S\) under (11) requires an unused rectangle of larger perimeter than some rectangle used at least twice, with both reduced weights positive, for every maximum matching of this kind.

#### When two rectangles suffice at each cell

Under (11) there is also an integer upper bound at most \(S\) if every cell belongs to at most two rectangles, with no restriction on the perimeters.
To prove this, join the two blocks at each doubly covered cell.
A block covering a cell alone has weight one and is isolated, since every weight is positive.
In a connected component containing any weight different from \(1/2\), successive weights alternate between some \(p\) and \(1-p\).
In a nontrivial such component the sum of the weights is a convex combination of the two part sizes.
Taking just the smaller part therefore covers each of its cells exactly once, with at most that total number of blocks.
Use the isolated blocks as well.
Each selected block contributes a matrix of rank at most one by (1).
The components of weight \(1/2\) cover the remaining cells and their blocks are still full rectangles, since no cell is shared between components.
Apply (5) and the ordinary matching bound to this remaining support if it is nonempty.
Adding the integer bounds proves the assertion.

### What remains

The criteria test a proposed upper bound for a single matrix.
They do not determine \(\operatorname{rk}_G X\) from the support.
In the projection case one can first remove all blocks of weight one at a cost of one apiece, since their cells belong to no other block.
For a successful example satisfying the cycle exclusions, the remaining system would need a weight strictly between \(1/2\) and one, a cell belonging to at least three blocks, and the strict perimeter disparity following (14).
It would still need \(\lfloor S\rfloor<\operatorname{rk}_G X\) in the actual group and a proof of torsion-freeness.
An unresolved finite question is whether every solution of (11) satisfies \(h_{\mathcal D}\le S\) without the perimeter restriction.
The argument in (13) only controls the sum with the factors \(c_B+f_B\).
For general (2), where (11) need not hold, a necessary first test for the method to succeed is a cell with \(4m_{ij}(r_{ij}-m_{ij})<r_{ij}\) and \(2m_{ij}>r_{ij}\), by (4) and (5).
No example satisfying the full requirements has been obtained.

### Relation to the sources

The bounded search on 13 December 2026 UTC concerned finite complex rank factorizations compatible with torsion-free presentations.
It compared the local shear and determinant tests with searches for torsion-free group-ring embeddings, quantum perfect matchings, projective packings and the Motzkin–Straus inequality.
The following comparisons concern the indicated passages only.

* [Mghirbi and Douglas, arXiv:2611.36189v1, pp. 9–13](../literature/pdf/MD26b.pdf#page=9) use triangles in (4.4) to get outer products in (4.6).
  They recover many separate matrices by finite-field interpolation in (4.7)–(4.10).
  The local [shear argument](../audits/literature/MD26b/Yin_U001.md#shear-rank) also explains why one cannot compress the prescribed shear matrices in characteristic zero.
  Here a single matrix can have correlated entries across rectangles, and only the strict interval between consecutive integers in (3) is sought.
  No finite-field interpolation or shear conjugation is assumed.
* [Cui, Mančinska, Nezhadi and Roberson, arXiv:2502.05136v1, Lemma 6.1 and Theorem 6.4, pp. 16–17](../literature/pdf/CMNR26--arxiv-v1.pdf#page=16) assign projections to graph edges, with orthogonality and sum equal to the identity at each incident vertex.
  The projection version of (2) takes that local constraint on the family of rectangles through a cell.
  A rectangle can contain many cells, so the graph theorem does not supply a solution of (2).
* The proof of (7) uses the weight transfer of [MS65, Theorem 1](../literature/pdf/MS65.pdf#page=1) for a quadratic form with the coefficients chosen in (6).
  The original maximization is for the unweighted graph.
  The two uses of (7) with reciprocal scaling factors give (9) here.

This search stopped once the nearby constructions and the obstacle to the proposed rank upper bound were identifiable.
The comparison concerns the stated passages, with no assertion of priority or proof audit of those papers.

## Assessment history

### Decision rectangles

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:24 |
| status | open |
| reason | The finite rank bounds for the proposed construction and the precise limits of the geometric comparison await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Width and matching obstructions, cycle and weight hypotheses, the two perimeter criteria and the two-block condition. |
| argument | [Proof](#argument) | All finite calculations (1)–(14), including dimensions, reciprocal scaling, matching and elimination. The proposed curvature application is only motivation. |
| dependency | [Hall's theorem](../literature/pdf/CMNR26--arxiv-v1.pdf#page=8) | Theorem 2.18, arXiv v1, matching criterion. |
| support | [Projection condition](../literature/pdf/CMNR26--arxiv-v1.pdf#page=16) | Lemma 6.1 and Theorem 6.4 in arXiv v1 giving the comparison with quantum perfect matchings. |
| support | [Motzkin and Straus](../literature/pdf/MS65.pdf#page=1) | Theorem 1 and proof on pp. 533–534 for the step of merging two nonadjacent coordinates. |
| support | [Scalar scaling](../audits/literature/Gur04/Yin_U002.md#gur04-u002) | Comparison with Theorem 4.6, with a direct proof here for the needed finite arrays. |
| support | [Triangular presentation](../literature/pdf/MD26b.pdf#page=9) | ArXiv v1, (4.4), (4.6)–(4.10) and Lemma 5.1 for motivation and comparison. |
| support | [Shear test](../audits/literature/MD26b/Yin_U001.md#shear-rank) | Scope of the existing characteristic-zero obstruction. |

### Decision reviewed-rectangles

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:41 |
| status | proved |
| reason | The independent review verifies the finite inequalities and the ensuing exclusions for the specified rank test, including the limits of the geometric comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Width and matching obstructions, cycle and weight hypotheses, the two perimeter criteria and the two-block condition. |
| argument | [Proof](#argument) | All finite calculations (1)–(14), including dimensions, reciprocal scaling, matching and elimination. The proposed curvature application is only motivation. |
| dependency | [Hall's theorem](../literature/pdf/CMNR26--arxiv-v1.pdf#page=8) | Theorem 2.18, arXiv v1, matching criterion. |
| support | [Projection condition](../literature/pdf/CMNR26--arxiv-v1.pdf#page=16) | Lemma 6.1 and Theorem 6.4 in arXiv v1 giving the comparison with quantum perfect matchings. |
| support | [Motzkin and Straus](../literature/pdf/MS65.pdf#page=1) | Theorem 1 and proof on pp. 533–534 for the step of merging two nonadjacent coordinates. |
| support | [Scalar scaling](../audits/literature/Gur04/Yin_U002.md#gur04-u002) | Comparison with Theorem 4.6, with a direct proof here for the needed finite arrays. |
| support | [Triangular presentation](../literature/pdf/MD26b.pdf#page=9) | ArXiv v1, (4.4), (4.6)–(4.10) and Lemma 5.1 for motivation and comparison. |
| support | [Shear test](../audits/literature/MD26b/Yin_U001.md#shear-rank) | Scope of the existing characteristic-zero obstruction. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0384_v1.md#rectangles) | All bounds, both weight regimes, the matching argument, local link calculations, source uses and unresolved cases. |

## Current assessment

[Selected decision](#decision-reviewed-rectangles)
