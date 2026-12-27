---
author: Yin
---

# Rank, kernel projections and positive singular tails from submatrices of the blocks

On the lifted bipartite graph of a group-ring matrix, partition the entries equivariantly into blocks with the incidence forest of [C2102](Yin_C_A2102_v1.md#sites-and-blocks).
The blocks may be infinite.
Here the tests inside each block are ordinary group-ring matrices over its stabilizer, obtained by keeping some row and column coordinates.
A finite minimum computes the rank.
The same minimum tells which kernel projections suffice to recover the original one.
A uniform bound on the positive singular tail uses only the corresponding tails of these local submatrices.
It needs **no gap between distinct ranks** and permits all groups and all coefficients to vary at once.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The main step is to show that certain local rank increments cannot join an input site to an output site by a directed path.
A correction from the diagonal of each local graph projection is essential when a single block uses nearly the whole capacity of a site.
For comparison, [C1274 (1)–(3)](Yin_C_A1274_v1.md#statement) treats free sums over a finite-dimensional algebra with rank assumptions along a sequence.

## Statement

### The matrices in the individual blocks

For a countable group \(G\) use left convolution, regular traces summed on matrix diagonals, and rank measured on the closed image.
Put
\[
 b_T(u)=\mathrm t\,\mathbf1_{(0,u]}(|T|),\qquad
 \mathcal L(T)=\int_0^\infty b_T(e^{-s})\,ds .
\]
Thus \(\mathcal L\) counts the negative logarithmic integral in absolute value, omitting zero.
Write \(D_G\) for the actual division closure of \(\mathbb CG\) in the affiliated algebra.
Call entries in \(D_G\) rational on \(G\).

Let \(T\) be a finite rectangular matrix over \(\mathbb CG\) with column types \(\mathcal C\) and row types \(\mathcal R\), taken disjoint.
A nonzero term \(a g\) in position \((i,j)\) gives the edges
\[
                (j,z)\longrightarrow(i,gz),\qquad z\in G .
\]
Use the terms after collecting equal labels in each position.
Partition the edges into nonempty blocks so that all right translations permute the blocks.
The graph on sites and blocks with an incidence for each site belonging to a block must be a forest.
There is just one incidence at a site with a given block, regardless of how many of its entries occur there.

Use one representative \(b\) of each orbit of blocks, and set \(H_b=\{g\in G:b g=b\}\).
In \(b\) take representatives \((\sigma(j),x_j)\) for the orbits of its incident sites under right translation by \(H_b\).
We call these the coordinates of \(b\), using \(\mathcal C_b,\mathcal R_b\) for the columns and rows.
Here \(\sigma\) gives the original site type and may take the same value at several coordinates.
Define \(M_b\) over \(\mathbb C H_b\) by using a term
\[
                  a x_i^{-1}g x_j
\]
in position \(ij\) for each orbit in \(b\) whose edge from the chosen column representative ends at row type \(\sigma(i)\) in \(x_i H_b\), with coefficient \(a\) and label \(g\).
Each global edge orbit gives exactly one such local term.
Indeed any two of its edges in \(b\) are related by a right translation that must fix \(b\).
In particular all coordinate lists are finite and their total length is at most twice the number of terms.
Over one orbit of blocks the matrix before identifying repeated site types is a copy of \(M_b\) over \(G\).
Its separate \(H_b\) copies use the right cosets \(H_b z\), with coordinate \(j\) at \(u\in H_b z\) sent to \((\sigma(j),x_j u)\).
The different incidence orbits over a type give exactly its incident blocks at the identity.
Use \(\mathcal C_b(A),\mathcal R_b(A)\) for coordinates whose type belongs to \(A\subseteq\mathcal C\cup\mathcal R\).

### The cut and the positive spectrum

For \(A\subseteq\mathcal C\cup\mathcal R\) put
\[
     Z_b(A)= M_b[\mathcal R_b\setminus\mathcal R_b(A),\mathcal C_b(A)] .
\]
Use rank zero for empty matrices.
Then
\[
 \boxed{
 \operatorname{rk}_G T=\min_A
  \left(|\mathcal C\setminus A|+|\mathcal R\cap A|
                        +\sum_b\operatorname{rk}_{H_b}Z_b(A)\right).} \tag{1}
\]
If at **one** minimizing \(A\) the projections onto the kernels of the \(Z_b(A)\) have entries rational on \(G\), the same holds for the kernel projection of \(T\).
In particular rationality over the respective \(H_b\) suffices.

Take \(d\ge2\) bounding both the total number of types and the total length of the local coordinate lists.
Take \(K\ge2\) at least two plus the sum of absolute coefficients of \(T\).
For \(s>0\) put \(a=s/[100(d+1)^2]\), and use
\[
           r_t=\mathrm t\big(t T^*T(I+tT^*T)^{-1}\big).
\]
Whenever \(a\ge 1+4\log(2dK)\),
\[
 \boxed{
  \tfrac12 b_T(e^{-s/2})\le\operatorname{rk}T-r_{\exp(s)}
       \le 4(d^2+d)
          \left(e^{-a}+\sum_b\sum_{I,J} b_{M_b[I,J]}(e^{-a})\right) .} \tag{2}
\]
Here \(I,J\) run over all subsets of the row and column coordinates of \(b\), independently.
Consequently
\[
            \mathcal L(T)\le C_{d,K}
                 \left(1+\sum_b\sum_{I,J}\mathcal L(M_b[I,J])\right) . \tag{3}
\]
Uniform integrability of the negative logarithms on all these local tests implies the same for \(T\), at the stated common bounds.
A common positive power bound passes as well, with a possible change in exponent.

For each of the three original questions there is a reduction to support graphs with **no cut vertex in a lifted component**, as detailed [below](#cut-vertices-in-the-lift).
In particular a smallest group-ring witness to nonintegrality or failure of rationality of the kernel projection cannot have such a vertex, with the size convention there.
This concerns actual translates of the sites.
The finite graph on types may have a different connectivity.

## Argument

### Diagonal weights and a finite rank function

Fix \(s>0\), \(t=e^s\).
Use the diagonal numbers \(\epsilon_v,d_{vb},p_{vb}\) of [C2102 (1), (8)](Yin_C_A2102_v1.md#diagonal-inverses).
They are constant on the indicated site and incidence orbits.
Write \(p_i\) for the value on a coordinate \(i\) of a representative block, including its block in the index when necessary.
At a type \(v\) we have
\[
     \sum_{\sigma(i)=v}p_i=1-\epsilon_v,\qquad
                   d_i=\frac{\epsilon_{\sigma(i)}}{1-p_i}.          \tag{4}
\]
Here \(d_i\) denotes the diagonal value after removing the incident block.
The sum of \(1-\epsilon_v\) over the column types and the sum over the row types both equal \(r_t\).

Within one block suppress the index \(b\).
Use
\[
 X=\binom I M,\qquad
 \lambda_i=
 \begin{cases}
       -s/2-\log d_i &\text{for a column},\\
        s/2+\log d_i &\text{for a row},
 \end{cases}
 \qquad
 Y=\operatorname{diag}(e^{\lambda_i/2})X .
\]
Write \(\Pi\) for the projection onto the image of \(Y\) and \(q_i\) for the group trace of its \(i\)-th diagonal.
Its image is the graph of
\(\sqrt t\,\operatorname{diag}(d_{\rm row}^{1/2})M\operatorname{diag}(d_{\rm col}^{1/2})\)
by the invertible change in the input coordinates.
Thus \(q_i=1-p_i\) on columns and \(q_i=p_i\) on rows by C2102.
All these numbers belong to \((0,1)\).
Indeed the inverse diagonals are strictly positive, and each incident row or column is nonzero so its corresponding defect from the identity is strictly positive in trace.

For \(S\) a set of these coordinates let \(X_S\) keep the rows of \(X\) in \(S\), and define
\[
          f(S)=\operatorname{rk}X_S,\qquad
                     h(S)=f(S)-\sum_{i\in S} q_i .
\]
The trace of the compression of \(\Pi\) to \(S\) is at most the dimension of the closed image there, which is \(f(S)\) by invertible scaling.
Hence \(h\ge0\), with \(h(\varnothing)=h(\mathrm{all})=0\).
The function \(f\) is submodular.
Indeed the closed spans of the adjoint rows on two sets have closed sum the span on the union, and intersection containing the span on the intersection.
Use the trace dimension formula for these two subspaces.
Thus \(h\) is also submodular.
If \(S\) consists of columns \(J'\) and rows \(I\) then
\[
             f(S)=|J'|+\operatorname{rk}M[I,\mathcal C_b\setminus J'] . \tag{5}
\]
This follows by eliminating the columns at the identity pivot.

### An exchange inside a block

Continue with \(a\) as in (2), and abbreviate
\[
           u=e^{-a},\qquad \delta=u+\sum_b\sum_{I,J}b_{M_b[I,J]}(u).
\]
Call an ordered pair of distinct coordinates \(i,j\) of a block allowed when
\[
       h(S)\ge4\delta\qquad(j\in S,\ i\notin S).                    \tag{6}
\]
In particular \(q_i\ge4\delta,\ 1-q_j\ge4\delta\), by taking the complement of \(\{i\}\) and the singleton \(\{j\}\), respectively.
Put
\[
           \omega_i=\lambda_i+\tfrac12\log((1-q_i)/q_i).
\]
We prove for every allowed pair that
\[
                   \omega_j-\omega_i\le (8d+4)a .                    \tag{7}
\]

First observe that
\[
                        b_{X_S}(u/K)\le \delta                       \tag{8}
\]
for every \(S\).
Indeed the row shear for (5) and its inverse have norm at most \(1+\|M\|\le K\).
The resulting direct sum has an identity part and the indicated submatrix of \(M\).
The shear preserves the kernel, and on the positive spectral space through \(u/K\) of the original map the new map has norm at most \(u\).
Intersect with the strictly higher space of the new map on the same initial support to obtain (8).
We use only these estimates on submatrices, with no bound on a relative inverse.

Suppose all weights \(\lambda_l\) on a nonempty proper \(S\) exceed all those on its complement by at least \(8a\).
We claim \(h(S)\le2\delta\).
On \(U\), the spectral space of \(|X_S|\) strictly above \(u/K\), we have
\[
         \dim U\ge f(S)-\delta,\qquad
         \|Y_{S^c}v\|^2\le K^4 e^{-8a} u^{-2}\|Y_Sv\|^2
                         \quad(v\in U).
\]
Here \(\|X\|\le K\).
The full \(Y\) is bounded below for fixed weights by its scaled identity rows.
Thus \(YU\) is closed of dimension \(\dim U\), and the trace of the coordinate projection onto \(S\) compressed to \(YU\) is at least \(\dim U-d K^4 e^{-6a}\).
The last loss is at most \(u\) by the choice of \(a\).
Since \(YU\subseteq\operatorname{im}\Pi\), this proves the claim.
It also holds for empty \(S\).

Starting at \(\lambda_i\), move upwards in the sorted list, stopping before the first gap of at least \(8a\).
Let \(S\) be the coordinates strictly above this gap, empty if there is none.
Then \(i\notin S\), all weights outside \(S\) are at most \(\lambda_i+8da\), and \(h(S)\le2\delta\).
Condition (6) forces \(j\notin S\), and then
\[
              f(S\cup\{j\})-f(S)
                         =h(S\cup\{j\})-h(S)+q_j\ge2\delta .
\]
Intersect the spectral space of \(|X_{S\cup\{j\}}|\) strictly above \(u/K\) with \(\ker X_S\).
The intersection has dimension at least \(\delta\) by (8).
On it
\[
   \|Y_j v\|^2\ge e^{\lambda_j}(u/K)^2\|v\|^2,\qquad
   \|Yv\|^2\le e^{\lambda_i+8da}K^2\|v\|^2 .
\]
After applying \(Y\) this gives a subspace of its image of dimension at least \(\delta\) on which the compression to \(j\) has at least the indicated ratio of squared norms.
Taking the trace shows
\[
        q_j\ge\delta\, e^{\lambda_j-\lambda_i-8da}u^2 K^{-4},
         \qquad
        \lambda_j-\lambda_i\le\log q_j+(8d+4)a ,                    \tag{9}
\]
using \(\delta\ge u,\ 4\log K\le a\).

For the second bound take \(X'=\binom{-M^*}I\) with the opposite weights \(-\lambda_l\).
The resulting image is the orthogonal complement of \(\operatorname{im}Y\) by direct orthogonality and the sum of dimensions.
Its diagonal traces are \(1-q_l\), and
\[
                 \operatorname{rk}X'_S=|S|-f(\mathrm{all})+f(S^c)
\]
by (5) on the two matrices, so \(h'(S)=h(S^c)\).
All estimates (8) hold by taking adjoints of submatrices.
Thus \(j,i\) is allowed in this reversed calculation.
Formula (9) gives
\[
                 \lambda_j-\lambda_i\le\log(1-q_i)+(8d+4)a .
\]
Averaging with (9) proves (7), since the remaining term in \(\omega_j-\omega_i\) is \(\tfrac12\log((1-q_j)q_i)\le0\).

### No path between the two kinds of slack

On the types draw an arrow from \(\sigma(i)\) to \(\sigma(j)\) for every allowed pair inside any one block.
Mark the types \(v\) with \(\epsilon_v\ge4\delta\).
We claim no directed path goes from a marked column to a marked row.
If one does, take a simple path of length at most \(d\).
For each arrow keep a pair of witnessing coordinates.
Write
\[
      \eta_i=\log\epsilon_{\sigma(i)}-\tfrac12\log(p_i(1-p_i)).
\]
By (4), \(\omega_i=s/2+\eta_i\) at a row and \(\omega_i=-(s/2+\eta_i)\) at a column.
Sum \(\omega_j-\omega_i\) over the arrows.
The two endpoints contribute together at least \(s-2a\), since their \(\epsilon\)'s are at least \(u\).

At an intermediate row use \(j\) for the ending coordinate of the preceding arrow and \(i\) for the starting coordinate of the next arrow.
The contribution is
\[
       \eta_j-\eta_i
          =\tfrac12\log\frac{p_i(1-p_i)}{p_j(1-p_j)}
          \ge\tfrac12\log p_i\ge -a/2 .
\]
Indeed if the incidences differ then \(1-p_i\ge p_j\) by (4), and \(p_i=q_i\ge4\delta\) from the outgoing arrow.
For equal incidences the contribution is zero.
At an intermediate column it is \(\eta_i-\eta_j\), at least \(\tfrac12\log p_j\ge-a/2\) by \(1-p_j\ge p_i\) for distinct incidences and \(p_j=1-q_j\ge4\delta\) from the incoming arrow.
Thus (7) would imply
\[
                   s-2a-da/2\le d(8d+4)a ,
\]
contrary to the choice of \(a\).
This explains the logarithmic correction in (7).
Using just the differences of \(\lambda\)'s would leave the uncontrolled ratios of two \(1-p\)'s at an intermediate site.

Let \(A\) consist of all types reachable from the marked columns, including those columns.
It contains no marked row.
For each block take \(S_b\) to be all coordinates with types outside \(A\).
Then
\[
                   \sum_b h_b(S_b)\le 4d^2\delta ,                 \tag{10}
\]
where the subscript now names the block.
Indeed for each \(j\in S_b\) and \(i\notin S_b\) no arrow is allowed, so there is a set containing \(j\), excluding \(i\) and of \(h_b\)-value less than \(4\delta\).
Intersect over \(i\) and then take the union over \(j\).
One gets \(S_b\), and every intersection or union costs at most the sum by submodularity and nonnegativity.
A full or empty set already has zero cost.
The total number of pairs is at most \(d^2\).

For every set \(A\), the expression in the minimum of (1), denoted by \(R(A)\), satisfies
\[
       R(A)-r_t=\sum_b h_b(S_b)
          +\sum_{v\in\mathcal C\setminus A}\epsilon_v
          +\sum_{v\in\mathcal R\cap A}\epsilon_v .                    \tag{11}
\]
In fact (5) gives \(h_b(S_b)\) as \(\operatorname{rk} Z_b(A)\) plus the sum of column probabilities \(p_i\) outside \(A\) minus the sum of row probabilities outside \(A\).
Now use (4) and the row sum \(r_t\).
For the reachable set the last two sums cost at most \(4d\delta\).
Letting \(t\to\infty\), nonnegativity of the right side for every \(A\) gives \(r\le\min_A R(A)\), where \(r=\operatorname{rk}T\).
The estimate on the reachable set gives \(\min_A R(A)\le r_t+4(d^2+d)\delta\).
Since each positive tail tends to zero, this proves (1), without having to keep the reachable set fixed.
The same estimates before passage to the limit give the upper bound in (2).
For the lower bound use \((1+t x^2)^{-1}\ge1/2\) at \(0<x\le t^{-1/2}\).

Integrate (2), bounding the initial interval by the number of columns, to get (3).
For uniform integrability at zero use the same bound on the integral over a tail interval, together with the endpoint term \(v\, b_T(e^{-v})\), which is at most \(2\int_{v/2}^v b_T(e^{-w})\,dw\).
Inserting power bounds in (2) proves the stated power transfer.
All constants are independent of group relations and of the ranks at the positive and zero thresholds.

### Recovery at one minimizing cut

Use right affiliated columns over \(G\).
Take any \(A\) minimizing (1).
Decompose \(T\) into the part with output in \(\mathcal R\cap A\), the part on the remaining rows with input in \(\mathcal C\setminus A\), and the rest.
The first two maps factor through the indicated row and column coordinates respectively.
The rest is a sum over \(b\) of
\[
                       U_b Z_b(A) V_b^*
\]
where \(U_b,V_b\) use the output and input coordinate maps described above, adding contributions at the same site.
Their columns have a single group entry \(x_j\) in the appropriate type.
This formula follows term by term since \(x_i(x_i^{-1}g x_j)x_j^{-1}=g\).
In particular no division by the number of copies is involved.

Factor the summand through the initial projection \(P_b=I-\pi_{\ker Z_b(A)}\).
Taking the direct sum \(P\) of these projections and the two identity blocks for the first two maps gives
\[
                 T=L P R,\qquad \mathrm t(P)=R(A)=r ,
\]
where \(L,R\) are over the group ring and \(P\) is over \(D_G\) by hypothesis.
Thus \(LP\) has rank \(r\) and kernel exactly the complement of \(P\), by restriction to \(P\), dimension and faithfulness.
Also \(PR\) has rank \(r\) and image \(P\) on affiliated columns, by the same rank bound and its final projection.
Consequently \(\ker T=\ker PR\) and
\[
             \pi_{\ker T}=
              I-R^*P(PRR^*P+I-P)^{-1}P R .                         \tag{12}
\]
The middle matrix is positive with full support, hence an affiliated unit.
The formula is the complement of the initial support of \(PR\), as seen by polar decomposition.
Actual matrix inversion over the division closure, as in [C2095 v2](Yin_C_A2095_v2.md#passing-one-edge), proves rationality.
The subgroup version follows by replication on right cosets, including preservation of all actual inverse gates.

### Cut vertices in the lift

Call a site a cut vertex if deleting it disconnects its connected component.
Ignore isolated types.
Consider any one of the following failures.

* A finite complex group-ring matrix has nonintegral rank.
* Its orthogonal kernel projection has an entry outside the actual complex division closure of its group.
* A finite integral matrix has \(\mathcal L(T)=\infty\).

The first two tests are separate, with no hypothesis relating their failures.
Over a fixed group, or over the whole torsion-free class, choose a witness with as few nonzero terms as possible.
Subject to this, minimize the sum of the squares of the degrees of the types in the bipartite graph, counting every term once.
Allow rectangular tests, which can always be padded with zero rows or columns.
Neither side of these minimizations requires changing the coefficient field.
For the second test, the [criterion of C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected) uses kernel projections of all scalars in the division closure.
To reduce to group-ring matrices use [Schur realization in C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
If \(P\) is the kernel projection of the bordered group-ring matrix and \(H\) keeps the original input, \(H\) maps \(\operatorname{im}P\) bijectively to the scalar kernel on affiliated columns, since the auxiliary pivot is a unit.
Thus \(HP(PH^*HP+I-P)^{-1}PH^*\) gives the scalar kernel projection, rational whenever \(P\) is.
Conversely equality of division and regular closures gives rationality of all the matrix kernel projections by matrix regularity as in C2095 v2.

In the lifted graph put edges in the same class if they belong to the same finite simple cycle and take the equivalence relation generated by these pairs.
Use singleton classes for the remaining edges.
Each class is connected, and these blocks form an incidence forest.
Indeed an incidence cycle would give a closed trail by joining its two sites in each block by a simple path there.
No edge repeats because the blocks are distinct.
Splitting this finite trail into simple cycles at repeated vertices shows that the edges used in each block have even degree at every site, since each resulting simple cycle lies in just one block.
But the path in that block has two different endpoints.
This contradiction proves the assertion.

If a site is a cut vertex, its incident edges split among at least two blocks, since no simple cycle can use two components of the punctured graph.
Thus every local coordinate submatrix has either fewer terms or a strictly smaller sum of squared degrees at the same number of terms.
Indeed over all representative blocks together the degrees at the incidences of one type sum to its original degree.
Splitting a positive degree into at least two positive integers strictly lowers the sum of their squares.
Deleting rows or columns cannot increase this sum.
The local matrices may be used over \(G\) itself.
Their terms have exactly the original coefficients retained in the chosen coordinates.
Labels are changed by the indicated translations, which are injective on the labels at a fixed pair of coordinates.
For the first failure (1) gives a local failure, for the second use (12) by contraposition, and for the third use (3).
This contradicts either minimization.
Thus none of the lifted components has a cut vertex.

For the uniform question of A0006, minimize the same quantities on sequences of integral matrices of bounded size and total absolute coefficient sum with \(\mathcal L\) tending to infinity.
Both quantities can be made constant on a subsequence and have bounded ranges.
A lifted cut vertex on infinitely many members gives smaller sequences by (3), taking the largest loss among uniformly boundedly many local tests and passing to a subsequence again.
The local sizes are bounded by twice the number of terms and the total coefficient sum has not increased.
Thus eventually the same conclusion holds.
For integral matrices with the stated bounds, their positive logarithmic integrals are bounded by size times the logarithm of a common upper norm bound at least one.
Hence the sequence assertion tests precisely unbounded loss in the omitted logarithm.
This reduction gives no conclusion that every remaining lift has integral rank, rational kernel projection or bounded logarithmic loss.

## Current assessment

[Selected decision](#decision-reviewed-block-submatrices)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:45 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cut formula (1), recovery from one minimizing cut, positive singular estimate (2), uniform estimates (3) and reductions at lifted cut vertices for the three Tasks. |
| argument | [Argument](#argument) | All steps from the incidence coordinates through (4)–(12), including the correction in (7), the local and global estimates with moving ranks, and the two minimizations. |
| dependency | [C2102](Yin_C_A2102_v1.md#decision-reviewed-incidence-forest) | Diagonal relations and graph projections for a possibly infinite block in the incidence forest, including the sum over incidences. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Actual matrix inversion over the division closure and the support formulas on affiliated columns. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regularity criterion for complete deletion on finitely generated torsion-free groups using rational scalar kernels. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization of rational scalars using a group-ring matrix with invertible auxiliary pivot. |
| support | [C1274](Yin_C_A1274_v1.md#statement) | Earlier free sum estimates with rank hypotheses for comparison. |

### Decision reviewed-block-submatrices

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:52 |
| status | proved |
| reason | I accept the proof. The two graph estimates control opposite diagonal losses, so reachable cuts give (1) and (2) even with varying ranks. At a minimizing cut the two supports are forced by equality of the trace dimensions. The cut vertex reductions leave all three general cases open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cut formula (1), recovery from one minimizing cut, positive singular estimate (2), uniform estimates (3) and reductions at lifted cut vertices for the three Tasks. |
| argument | [Argument](#argument) | All steps from the incidence coordinates through (4)–(12), including the correction in (7), the local and global estimates with moving ranks, and the two minimizations. |
| dependency | [C2102](Yin_C_A2102_v1.md#decision-reviewed-incidence-forest) | Diagonal relations and graph projections for a possibly infinite block in the incidence forest, including the sum over incidences. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Actual matrix inversion over the division closure and the support formulas on affiliated columns. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regularity criterion for complete deletion on finitely generated torsion-free groups using rational scalar kernels. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization of rational scalars using a group-ring matrix with invertible auxiliary pivot. |
| support | [C1274](Yin_C_A1274_v1.md#statement) | Earlier free sum estimates with rank hypotheses for comparison. |
| review | [R2072](../audits/reviews/Yin_R_A2072_v1.md#finding) | Independent review of the full statement, argument, direct inputs and both minimizations, including the use of the scalar criterion in C131. |
