---
author: Yin
---

# A logarithmic bound charging only edge traversals in a graph of groups

Suppose the omitted-zero determinant bound holds at the vertices.
When the edge groups are torsion-free abelian and the indicated centralizer condition holds, one can bound the logarithmic loss just by counting passages along edges with their matrix ranks.
There is no need to detect the edge images in any sofic quotients.
The estimate applies in particular to central or isolated abelian edge images in torsion-free vertex groups, and allows a different subgroup at every incidence.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The path models in [C736](Yin_C_A0736_v1.md#statement) require amenable edges embedded in the maximal sofic quotients.
Here we use the actual vertex and edge algebras at once, with [C1286](Yin_C_A1286_v1.md#metrics-over-a-subgroup) providing common minimizers inside the algebra of the incidences.

## Statement

Let \(G\) be the fundamental group of a connected graph of discrete groups with injective edge maps.
Use the regular trace summed on matrix diagonals, denoted by \(\mathrm t\).
Write \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the zero atom.
Assume \(D(J)\) at each vertex \(J\), meaning \(\mathcal P\ge0\) for every square matrix over \(\mathbb ZJ\).

Let every edge group be torsion-free abelian.
At each nontrivial incidence image \(A\le J\) assume [C1286 (2)](Yin_C_A1286_v1.md#metrics-over-a-subgroup).
Thus every element with finite conjugacy orbit under \(A\) commutes with \(A\), and the subgroup of elements of finite conjugacy class in \(C_J(A)\) is torsion-free.
No such test is needed for the trivial subgroup.
If the vertices are torsion-free, it suffices at each edge end that \(A\) be central or isolated in its vertex, with either choice allowed independently.

Represent each of finitely many loops \(w_\alpha\) at a base vertex by a path with vertex labels in the respective groups.
Let \(s_\alpha\) count just the edge traversals, with multiplicity.
For arbitrary integral coefficient matrices \(A_\alpha\) of the same rectangular size set \(r_\alpha=\operatorname{rank}_{\mathbb Q}A_\alpha\).
Then
\[
  \boxed{\quad \mathcal P_G\left(\sum_\alpha A_\alpha w_\alpha\right)
                    \ \ge\ -(\log 2)\sum_\alpha r_\alpha s_\alpha .\quad}     \tag{1}
\]
The same bound holds on including one additional arbitrary rectangular integral matrix over the base vertex group in the sum.
All zero-length contributions can be collected into that term.
No size bound on the scalar coefficients or on the vertex labels is needed.

This proves individual determinant class for integral and algebraic group matrices on these fundamental groups.
For integral matrices it gives uniform lower bounds for every fixed list of path lengths and sizes.
For fixed tuples of loops with bounded numbers of traversals, the complex polynomial ranks and the coordinate image conclusions of [C726](Yin_C_A0726_v1.md#statement) hold under convergence in joint star moments, even when the vertex groups, graph and incidence maps change.
There is no sign conclusion for arbitrary mixed matrices, and the bound need not stay fixed if the numbers of edge traversals grow.

## Argument

### Algebras on the inputs

Fix a spanning tree and write \(u_e\) for the group element of a crossing from \(v\) to \(w\) in the path word convention
\[
        u_e\iota_w(a)u_e^{-1}=\iota_v(a),\qquad u_{\bar e}=u_e^{-1}.
\]
Here the incidence embeddings refer to that edge.
The letter \(u_e\) equals the identity on the spanning tree.
The corresponding operator carries inputs at \(w\) to outputs at \(v\).
Only finitely many incidences will be used.
The [reduced path rule of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) holds for the group trace.

Take a finite list of input coordinates at vertices.
Group them into private coordinates at each vertex and one block for each incidence in use, distinguishing the two incidences of a loop.
Allow zero sizes.
In the full matrix algebra over \(\mathcal N(G)\) on these inputs use the following unital subalgebras, in the [incidence placement of C983](Yin_C_A0983_v1.md#realizing-a-matrix-ring-as-a-coproduct).

* The vertex algebra has one full matrix block over \(\mathcal N(J)\) at each vertex on all its inputs.
* For each unoriented edge in use, the edge algebra has the full matrix block over its group von Neumann algebra on the two incidence blocks.
  For an orientation \(e:v\to w\) use the embedding at \(v\), conjugating by \(\operatorname{diag}(I,u_e^{-1}I)\) on the two blocks.
  On the private coordinates it has one full scalar matrix block per vertex.
* The base algebra \(\mathcal B\) has just the individual incidence blocks over the corresponding edge images, and the same private scalar blocks.

Write \(E\) for the trace preserving expectation onto \(\mathcal B\).
The vertex and edge algebras are free over \(\mathcal B\).
In fact a centered edge block is off diagonal between the two incidences and vanishes on the private coordinates.
An alternating product with any edge steps, compressed back into a single base block, thus follows a closed path of positive length.
At an immediate reversal the intervening centered vertex matrix has entries centered over that incidence group because the arrival and departure use the same incidence.
The edge factors on the ends of those entries can include coefficients in the edge image, which preserve the centering by bimodularity.
The reduced path rule makes the vertex expectation zero, hence also the base expectation.
A product of one centered vertex block alone has the required vanishing by definition.
These calculations apply entrywise also to loops, where the two different incidences distinguish continuation in the same orientation from a reversal.
This uses no restriction on the size of the edge von Neumann algebras.

### The cost of the shared inputs

Suppose \(X_1\) consists of separate integral vertex rows, each over its vertex ring on the corresponding inputs.
Suppose \(X_2\) uses only the incidence inputs and consists of separate rows over the edge rings in the indicated placement.
More precisely on a pair of blocks its action is an integral matrix over the edge ring at the first end applied after \(\operatorname{diag}(I,u_e I)\), with a possible unitary change on the outputs.
Write \(Z\) for the stacked matrix, \(E_0\) for the projection onto the incidence inputs, \(E_1=I-E_0\), \(n_j=\mathrm t E_j\), \(T=Z^*Z\) and \(\nu=\mathrm t\pi_{\ker Z}\).
We claim
\[
          2\mathcal P(Z)\ge
                     -\big(n_0-\mathrm t(E_0\pi_{\ker Z})\big)\log 2 .         \tag{2}
\]
If \(n_0=0\) this follows by the vertex bounds and zero padding, so take \(n_0>0\).

Put \(A_i=X_i^*X_i\).
For \(0<s<1\) use the [positive regularization identity of C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) with these bounded operators over \(\mathcal B\).
For this identity the base need not be finite dimensional.
Indeed [Belinschi, Bercovici and Liu (3.7)](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) applies over any von Neumann subalgebra here, after normalizing the finite trace.
At fixed \(s\) the norm limit on the negative axis in C515 has boundedly invertible negative expectation since \((T+sI)^{-1}\ge(\|T\|+s)^{-1}I\).
The trace derivative, sum and integration in that argument therefore give, with \(\ell=\mathrm t\log\) and \(R=(T+sI)^{-1}\),
\[
 \begin{split}
 C&=E(R)^{-1}=H_1+H_2-sI,\qquad sI\le H_i\le C,\quad H_i\in\mathcal B,\\
 E((A_i+H_i)^{-1})&=C^{-1},\qquad
 H_1-sI=E(A_2 R)C,\qquad
 \ell(T+sI)=\ell(A_1+H_1)+\ell(A_2+H_2)-\ell(C).
 \end{split}                                                         \tag{3}
\]
The bounds and conditional expectations are unchanged by trace normalization and the logarithms are written with the original trace.

Here \(E_0,E_1\) are central in the base.
On \(E_1\), \(H_1=sI\) since \(A_2\) is zero there, and \(H_2=C\).
The private logarithm from the second summand cancels the private part of \(\ell(C)\).
Write \(c\) for the incidence part of \(C\), \(h_i\) for that of \(H_i\) and use
\[
        F_1(g)=\ell(A_1+s E_1+g),\qquad
        F_2(g)=\ell_{E_0}(A_2+g)
\]
for a boundedly invertible positive element \(g\) on the incidence blocks.
Then \(h_1+h_2=c+sE_0\).
For \(g=(c+sE_0)/2\), (3) and concavity give
\[
                   \ell(T+sI)\ge F_1(g)+F_2(g)-\ell_{E_0}(c).       \tag{4}
\]
Indeed on base directions the two derivatives at \(h_i\) are both \(\mathrm t(c^{-1}\cdot)\) by the inverse expectation in (3).
The tangent corrections sum to zero.
This is [C730 (11)–(12)](Yin_C_A0730_v1.md#removing-the-two-private-blocks), now with no off-diagonal coupling in the base between private and shared inputs.
All metric blocks on trivial subgroups are real symmetric.
In fact \(T\) is real in the group basis, so \(R\) is as well, and expectation is block restriction with Fourier selection on the subgroup.
Taking the inverse preserves this reality.

By [C1286 (3)–(4)](Yin_C_A1286_v1.md#metrics-over-a-subgroup) apply the integral inequalities on all vertex and edge blocks.
In each vertex use the common fixed height if any of the scalar exceptions is needed.
Each torsion-free abelian edge group satisfies the determinant sign, for example by the [sofic theorem of Elek and Szabó](../audits/literature/ES05/Yin_U001.md#es05-u001) using finite abelian quotients on the finitely generated subgroups, and meets the metric conditions over itself.
At an incidence the metric \(g\) is the same group metric in both descriptions, undoing the indicated diagonal conjugation in the edge algebra.
The same is true of the trace, by subgroup inclusion.
Thus one can use exactly the same \(S_t\) on all shared coordinates for the two inequalities.
On the edge rows the unitary on the output does not affect the Gram matrix or the ranks.
The input change transports the metric and \(S_t\) by that same diagonal conjugation.
Private blocks for \(X_1\) have metric \(sI\), with the full block minimizing for \(0\le t<-\log s\) by nonnegativity of the height.
All families vanish above \(-\log s\) since \(g\ge sE_0\).

On this interval put \(U_t=E_1+P_{S_t}\).
Then
\[
       r(X_1 U_t)+r(X_2 P_{S_t})\ge r(ZU_t)\ge n_1+d(S_t)-\nu ,
\]
where \(d(S_t)=\mathrm t P_{S_t}\), since the kernel within \(U_t\) lies in the full kernel.
Insert the integrated estimates in (4), cancel \(n_1\log s\) against its integral contribution, and use \(\int d(S_t)\,dt\ge-\ell_{E_0}(g)\).
We get
\[
 \begin{split}
 \ell(T+sI)-\nu\log s
    &\ge\ell_{E_0}(g)-\ell_{E_0}(c)\\
    &=-n_0\log 2+\ell_{E_0}(E_0+s c^{-1})
      \ \ge\ -\big(n_0-\mathrm t(s c^{-1})\big)\log 2 .
 \end{split}
\]
The last step uses \(\log(1+x)\ge x\log2\) on \([0,1]\).
Here \(\mathrm t(s c^{-1})=\mathrm t(E_0 sR)\to\mathrm t(E_0\pi_{\ker Z})\) by bounded spectral convergence.
After subtraction of the kernel term the left side tends to \(2\mathcal P(Z)\) by monotone convergence off zero after a constant upper bound.
This proves (2).

### Two inputs per traversal

Denote the tested matrix by \(B\), including the possible extra vertex term, and put \(b=\sum_\alpha r_\alpha s_\alpha\).
Use the [chain of C736 (6)](Yin_C_A0736_v1.md#eliminating-the-word-variables) of arbitrary length \(h\) on the selfadjoint matrix
\[
           Y=\begin{pmatrix}0&B\\ B^*&0\end{pmatrix},\qquad
           F_h=I_h\otimes Y-J_h\otimes I
\]
where \(J_h\) has ones just above the diagonal and zeros elsewhere.
Then \(\nu(F_h)=\nu(Y)\) and \(\mathcal P(F_h)=2h\mathcal P(B)\), now writing \(\nu\) for kernel dimension.
Indeed on the kernel of \(Y\) the only positive singular values of the shift are ones, and on the complementary block the [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) applies with diagonal \(Y\) restricted off the kernel.

Place the original coordinates of every copy at the base vertex as private inputs.
For the term with path
\[
                      g_0 u_{e_1} g_1 \cdots u_{e_s} g_s
\]
of positive length in one copy of \(B\), factor its coefficient matrix over the integers as \(D_\alpha C_\alpha\) through \(r_\alpha\) coordinates as in [C736](Yin_C_A0736_v1.md#eliminating-the-word-variables), by an integral basis of the column subgroup.
For each step \(j\) use two shared input blocks of width \(r_\alpha\).
Place \(y_j\) on the terminal incidence of \(e_j\) and \(z_j\) on the initial incidence.
For original input \(x\) impose
\[
        y_s=g_s C_\alpha x,\qquad
        z_j=u_{e_j}y_j\quad(1\le j\le s),\qquad
        y_j=g_j z_{j+1}\quad(1\le j<s).
\]
Use \(D_\alpha g_0 z_1\) for the term in the original output.
The equations involving the \(g_j\) are vertex rows.
The equations \(z_j-u_{e_j}y_j=0\) are edge rows in the prescribed placement, since the two inputs after the diagonal change carry \(z_j,u_{e_j}y_j\) in the forward orientation.
For the reverse orientation multiply the output by the forward crossing unitary, which brings both inputs to the same convention.
The other rows on original inputs and the last contributions use the base vertex only.
Use the reverse path and transposed coefficient for the adjoint term, with the same widths.
All terms of zero length and the shift remain at the base vertex.

The resulting square matrix \(Z_h\) has \(4hb\) shared inputs, so (2) gives
\[
                         \mathcal P(Z_h)\ge-2hb\log 2 .
\]
Ordering the auxiliary equations by evaluation from right to left gives a unit lower triangular pivot repeated identically \(h\) times, with logarithm zero.
The Schur complement is \(F_h\) by the displayed equations.
As in [C736 (7)](Yin_C_A0736_v1.md#eliminating-the-word-variables), the two shears for elimination have logarithms zero and norms and inverse norms bounded independently of \(h\).
Indeed the pivot and both off-diagonal blocks are repetitions and the shift uses only the original block.
At every step the nullity is \(\nu(Y)\).
By [C726 (4)](Yin_C_A0726_v1.md#changes-of-metric), the omitted-zero logarithm after elimination differs by at most \(C_B\nu(Y)\) for a fixed finite constant.
This also forces finiteness if the original logarithm had not been known finite.
Consequently
\[
                    2h\mathcal P(B)\ge-2hb\log 2-C_B\nu(Y).
\]
Divide by \(2h\) and let \(h\to\infty\), proving (1).

### Consequences

Every group element is represented by a finite loop, inserting tree paths as needed by [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).
This gives the integral assertion, including infinite graphs.
The [finite extension argument of C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) gives the assertion for algebraic coefficients, clearing a common denominator over the rationals.
For a fixed number of loops with bounded lengths the right side of (1) on an integral square pencil of size \(k\) in the loops and their adjoints is bounded below by \(-C k\), since the coefficient ranks are at most \(k\) and reversal preserves the count.
Apply [C726](Yin_C_A0726_v1.md#statement) for the claimed convergence, including the dimensions of intersections and the joint moments of the coordinate image projections.

## Current assessment

[Selected decision](#decision-reviewed-path-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:12 |
| status | open |
| reason | The shared input estimate on the incidence algebra and its path and rank consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The incidence hypotheses, (1) including an arbitrary vertex term and the determinant and convergence conclusions. |
| argument | [Argument](#argument) | Freeness and subordination over the incidence blocks, shared metric minimizers, (2), path equations, the chain and all consequences. |
| dependency | [C1286](Yin_C_A1286_v1.md#metrics-over-a-subgroup) | Hypotheses, common minimizing family and integrated block estimates on both sides. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced path rule for the trace. |
| dependency | [C983](Yin_C_A0983_v1.md#realizing-a-matrix-ring-as-a-coproduct) | Incidence placement by matrix units. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Positive regularization and logarithm identities. |
| dependency | [BBL21 U001](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior subordination with a general base. |
| dependency | [C730](Yin_C_A0730_v1.md#removing-the-two-private-blocks) | Derivative and metric split on the common coordinates. |
| dependency | [ES05 U001](../audits/literature/ES05/Yin_U001.md#es05-u001) | Determinant sign on the abelian edge groups. |
| dependency | [C736](Yin_C_A0736_v1.md#eliminating-the-word-variables) | Selfadjoint chain, integral coefficient factorization and elimination. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular logarithm formula on injective blocks. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Kernel cost of shear changes and the conclusion under a linear pencil bound. |
| dependency | [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) | Algebraic scalar extension for individual determinant class. |

### Decision reviewed-path-bound

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:19 |
| status | proved |
| reason | The review checks the regularized identity, the common incidence projections including both ends of a loop, and the singular chain with the stated constant. The sentence on uniform estimates now reiterates the integral coefficient restriction of (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The incidence hypotheses, (1) including an arbitrary vertex term and the determinant and convergence conclusions. |
| argument | [Argument](#argument) | Freeness and subordination over the incidence blocks, shared metric minimizers, (2), path equations, the chain and all consequences. |
| dependency | [C1286](Yin_C_A1286_v1.md#metrics-over-a-subgroup) | Hypotheses, common minimizing family and integrated block estimates on both sides. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced path rule for the trace. |
| dependency | [C983](Yin_C_A0983_v1.md#realizing-a-matrix-ring-as-a-coproduct) | Incidence placement by matrix units. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Positive regularization and logarithm identities. |
| dependency | [BBL21 U001](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior subordination with a general base. |
| dependency | [C730](Yin_C_A0730_v1.md#removing-the-two-private-blocks) | Derivative and metric split on the common coordinates. |
| dependency | [ES05 U001](../audits/literature/ES05/Yin_U001.md#es05-u001) | Determinant sign on the abelian edge groups. |
| dependency | [C736](Yin_C_A0736_v1.md#eliminating-the-word-variables) | Selfadjoint chain, integral coefficient factorization and elimination. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular logarithm formula on injective blocks. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Kernel cost of shear changes and the conclusion under a linear pencil bound. |
| dependency | [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) | Algebraic scalar extension for individual determinant class. |
| review | [R1238](../audits/reviews/Yin_R_A1238_v1.md#finding) | Full argument and named inputs at use. The extension to algebraic matrices is individual determinant class only. |
