---
author: Yin
---

# A single shared input at a crossing and logarithmic bounds over nonabelian edges

For a path matrix on a graph of groups, the two vertices at a crossing can use the same input in different coordinates.
A doubling by path parity makes this possible at every crossing at once.
This halves the loss in [C1287](Yin_C_A1287_v1.md#statement) and permits arbitrary integral matrices between crossings, with a cost given by the widths carried through the edges.

I developed the result on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
For nonabelian edges we use symmetries and finite quotients to locate the minimizing projections.
Only their support in the edge von Neumann algebra matters for comparing ranks.

This version repairs the private compression in the [first argument](Yin_C_A2354_v1.md#two-colors-of-vertex-rows) using the closed path calculation identified by the reviewer in [R2322](../audits/reviews/Yin_R_A2322_v1.md#private-and-shared-compressions).
It specifies the common base in the tuple consequence.

## Statement

Take a connected graph of discrete groups with injective edge maps and fundamental group \(G\).
Use the regular trace summed on matrix diagonals, denoted by \(\mathrm t\).
Write \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the kernel.
Assume \(D(J_v)\) at each vertex \(v\), namely \(\mathcal P\ge0\) for integral square matrices over its group \(J_v\).
At each vertex choose a height \(h_v\) satisfying [C2352 (1)](Yin_C_A2352_v1.md#statement).

For each edge use **one** of the following hypotheses.

* The edge is trivial, or torsion-free abelian satisfying [C1286 (2)](Yin_C_A1286_v1.md#metrics-over-a-subgroup) at both ends.
* There is an isomorphism between the two whole vertex groups carrying the chosen height to the other and identifying the two embeddings of the edge element by element.
  At one end with group \(J\), edge image \(A\) and height \(h\), for each \(x\in J\setminus A\) require at least one of the following.
  Either \(q(x)\notin q(A)\) for some homomorphism to a finite group, or the orbit of \(x\) under the automorphisms preserving \(h\) and fixing \(A\) pointwise is infinite.

For the second hypothesis one can use identical vertices, identical embeddings and the same height, even for many different edge images.
Inner automorphisms always preserve the height.
By C2352 one can also impose invariance under a prescribed group of automorphisms admitting a left invariant mean.
These choices are simultaneous at each vertex.

Use a spanning tree and write \(u_e\) for the crossing in the convention of [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs).
For \(e:v\to w\), it carries the \(w\)-coordinates to the \(v\)-coordinates, with \(u_e\iota_w(a)u_e^{-1}=\iota_v(a)\) on that edge group and \(u_{\bar e}=u_e^{-1}\).
It is the identity on the spanning tree.

Give each input and output coordinate of a finite rectangular matrix \(B\) a vertex.
Allow arbitrary integral matrices over each vertex group from inputs to outputs there.
In addition allow any finite sum of blocks, each along a path \(v_0,e_1,v_1,\ldots,e_s,v_s\) of positive length, of the form
\[
                        D_0 u_{e_1}D_1\cdots u_{e_s}D_s
\]
from the inputs at \(v_s\) to the outputs at \(v_0\).
Here \(D_j\) is any integral matrix over \(J_{v_j}\), and \(u_{e_j}\) acts on \(b_j\) coordinates.
Let \(b\) be the sum of all the \(b_j\) over all these blocks.
Then
\[
                         \boxed{\quad\mathcal P_G(B)
                                   \ \ge\ -\tfrac12 b\log 2 .\quad}  \tag{1}
\]
In particular a term \(A_\alpha w_\alpha\) with integral scalar matrix \(A_\alpha\) and a path word \(w_\alpha\) of \(s_\alpha\) crossings costs only \(s_\alpha\operatorname{rank}_{\mathbb Q}A_\alpha\) in \(b\).

Thus integral and algebraic group matrices have individual determinant class.
For tuples of loops at a common base vertex with bounded crossing counts, including the paths to and from that base, one has the [complex rank and coordinate image conclusions of C726](Yin_C_A0726_v1.md#statement) under convergence of joint star moments, allowing the groups and graphs to vary.
The bound is uniform in the vertex labels and sizes of coefficients.
It can grow with the number of crossings.

## Argument

### Common projections at an edge

For each incidence metric over the edge algebra use the minimizing projections of [C2352](Yin_C_A2352_v1.md#statement) on the vertex.
The metrics used below are real in the group basis.
For a trivial edge the common scalar minimizers of [C731 (1)](Yin_C_A0731_v1.md#statement) give the limiting projections at differentiability parameters by uniqueness.
For a nontrivial edge in the first case, [C1286 (3)](Yin_C_A1286_v1.md#metrics-over-a-subgroup) supplies the common minimizers, again giving exactly the rank limits.
In the second case the two minimization problems agree by the isomorphism.
Their rank limits are over the edge algebra by C2352 (3).
They therefore agree at the ends through the edge identification.
This uses no restriction of the height to a smaller ring containing these projections.
Use direct sums for different metric blocks by C2352 and ignore the union of the finitely many countable exception sets.
For a private metric \(sI\), \(0<s<1\), the minimizing projection is the identity for \(t<-\log s\) and zero for \(t>-\log s\), by nonnegativity and the full and zero trials.

### Two colors of vertex rows

Make two copies \((v,i)\), \(i=0,1\), of each vertex.
For each oriented edge \(e:v\to w\) use the lifts \((v,i)\to(w,1-i)\), identifying reverse lifts as usual.
These incidences refer throughout to the **original** group \(G\) and crossing \(u_e\).
At a lifted vertex allow private inputs.
On each lifted unoriented edge in use take one block of shared inputs, grouping all uses of that edge.
The two endpoints read this block in coordinates related by \(x_v=u_e x_w\).
Use as global coordinates the local ones at color zero.

At each lifted vertex take integral rows on its private and incident inputs in local coordinates.
Let \(X_i\) collect the rows from color \(i\) in global coordinates, \(Z\) their stack and \(T=Z^*Z\).
Let \(P\) be the kernel projection of \(Z\), \(\nu=\mathrm t P\).
Write \(E\) for the projection on shared inputs and \(E_i\) for that on the private inputs at color \(i\), with \(n=\mathrm t E\), \(n_i=\mathrm t E_i\).
We prove
\[
                2\mathcal P(Z)\ge-(n-\mathrm t(EP))\log 2 .         \tag{2}
\]

On the inputs use the base algebra \(\mathcal B\) with a block over each edge algebra on its shared inputs, and a scalar matrix block on the private inputs of each lifted vertex.
For color \(i\) take as algebra the direct sum of full matrix blocks over the respective vertex algebras on the inputs there in local coordinates, and the base blocks on the remaining private inputs.
Both algebras contain \(\mathcal B\) and \(A_i=X_i^*X_i\) belongs to its color algebra.

These two algebras are free over \(\mathcal B\).
To check the expectation of an alternating product of centered elements, compress to one base block.
It suffices to treat products of length at least two.
A centered element is zero on inactive private blocks.
Thus a private compression can be nonzero only if both endpoint colors are active there.
Successive different colors must meet at a shared block, giving a crossing with the indicated unitary or its inverse.
For either a private or a shared compression, follow a summand from one end of the product to the other in the endpoint coordinates.
At each immediate reversal in the projected walk on the original graph, the incoming and outgoing lifted edge are the same, since the current lifted vertex specifies a unique lift at that incidence.
The intervening vertex coefficient is centered over the corresponding edge image by block centering.

If the endpoint colors agree, the two endpoint vertices coincide.
For a private block this is its own lifted vertex and for a shared block it is the endpoint of that color.
The path between them is closed and has positive length.
Its expectation at that vertex is zero by the [reduced path rule of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).
In particular the private compression, which may be a nonzero operator, has zero scalar expectation.
If the colors differ, we are left only with a shared compression, where the endpoint coordinate change closes the path by one more crossing of the shared edge.
Testing against an entry of the edge algebra can put an additional edge coefficient there.
At a reversal with the closing edge the same block centering applies, preserved by multiplication by an edge coefficient.
The reduced path rule again gives zero trace.
This proves vanishing of the base expectation, including for loops whose two incidences are distinguished.
The rule suffices on finite graphs, since any finite configuration of vertices and edges can be connected by finitely many tree paths and any group word equality uses just finitely many relations.

### Regularization on the shared inputs

If \(n=0\), (2) follows by the vertex bounds and zero padding.
Otherwise set \(R_s=(T+sI)^{-1}\), \(0<s<1\), and use the trace preserving expectation \(\mathbb E\) to \(\mathcal B\).
By the [regularization identities of C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), valid for general von Neumann bases, there are \(H_i\in\mathcal B\) such that, with \(\ell=\mathrm t\log\),
\[
 \begin{split}
 C&=\mathbb E(R_s)^{-1}=H_0+H_1-sI,\qquad sI\le H_i\le C,\\
 \mathbb E((A_i+H_i)^{-1})&=C^{-1},\qquad H_i-sI=\mathbb E(A_{1-i}R_s)C,\\
 \ell(T+sI)&=\ell(A_0+H_0)+\ell(A_1+H_1)-\ell(C).
 \end{split}
\]
The three coordinate projections are central in the base.
On \(E_i\) one has \(H_i=sI\) and \(H_{1-i}=C\), so the latter logarithm on this block cancels the private part of \(\ell(C)\).
On \(E\) write \(c=C|_E,\ k_i=H_i|_E,\ g=(c+sE)/2\).
They are real in the group basis by the formulas, since expectation uses block compression and subgroup Fourier selection.
Define
\[
       F_i(a)=\ell_{E_i+E}\big(A_i|_{E_i+E}+s E_i+a\big)
\]
for a positive invertible shared metric \(a\).
For a shared base direction \(L\) the derivative of \(F_i\) at \(k_i\) is \(\mathrm t(c^{-1} L)\) by the inverse expectation.
The two tangent corrections cancel since \(k_0+k_1=2g\).
Concavity as in [C1287 (4)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) yields
\[
                    \ell(T+sI)\ge F_0(g)+F_1(g)-\ell_E(c).
\]

Use the common projections \(S_t\) for \(g\) on the shared inputs.
At color one the local metric and projections are conjugated by the coordinate change on each block.
This gives the same traces and ranks as in the global coordinates, by trace preservation under subgroup inclusion and the block unitaries.
All the minimizing projections vanish for \(t>-\log s\) since \(g\ge sE\).
For \(0<t<-\log s\), set \(U_t=E_0+E_1+S_t\).
The estimate [C2352 (4)](Yin_C_A2352_v1.md#statement) for the integral rows in their vertex coordinates gives
\[
       F_i(g)\ge n_i\log s+\ell_E(g)
                      +\int_0^{-\log s}r(X_i U_t)\,dt .
\]
The additional inactive private inputs do not affect these ranks.
Now \(r(X_0U_t)+r(X_1U_t)\ge r(ZU_t)\ge n_0+n_1+\mathrm t S_t-\nu\).
Using \(\int_0^{-\log s}\mathrm t S_t\,dt\ge-\ell_E(g)\), the private terms cancel and
\[
 \begin{split}
       \ell(T+sI)-\nu\log s
         &\ge\ell_E(g)-\ell_E(c)\\
         &=-n\log 2+\ell_E(E+s c^{-1})
          \ \ge\ -(n-\mathrm t(E s R_s))\log 2 .
 \end{split}
\]
Indeed \(s c^{-1}\le E\) and \(\log(1+x)\ge x\log 2\) on \([0,1]\).
The left side tends to \(2\mathcal P(Z)\) by monotone convergence off the kernel after an upper bound.
On the right use \(sR_s\to P\) by bounded spectral convergence.
This proves (2).

### Lifting and eliminating a path matrix

Lift \(B\) to \(\widetilde B\) on the two copies of the input and output vertices by lifting each path once from each color, with the same labels.
Use the private vertex terms on both copies.
Then
\[
                   \mathcal P(\widetilde B)=2\mathcal P(B).
\]
In each trace moment of \(B^*B\), expand into group words.
Each identity contribution follows a closed path with an even number of crossings.
Indeed an immediate reversal with an intervening label from the edge subgroup removes two crossings, and a remaining reduced path of positive length cannot represent the identity by C839.
Thus both lifts contribute to the trace.
Nonidentity words contribute zero regardless of parity, proving the doubled spectral measure by compact support, including its mass at zero.

For a positive integer \(l\) use the chain
\[
    Y=\begin{pmatrix}0&\widetilde B\\ \widetilde B^*&0\end{pmatrix},
               \qquad F_l=I_l\otimes Y-J_l\otimes I
\]
where \(J_l\) has ones just above the diagonal and zeros elsewhere.
The [chain calculation of C1287](Yin_C_A1287_v1.md#two-inputs-per-traversal) gives
\(\nu(F_l)=\nu(Y)\) and \(\mathcal P(F_l)=4l\mathcal P(B)\), with \(\nu\) denoting kernel dimension.
Here the shift terms act at individual lifted vertices.

In each path block write \(y_j\) for a shared input as read at the terminal vertex of \(e_j\), \(z_j=u_{e_j}y_j\) for the same input at the initial vertex.
For original input \(x\) impose the vertex rows
\[
                y_s=D_s x,\qquad y_j=D_j z_{j+1}\quad(1\le j<s)
\]
and insert \(D_0 z_1\) into the original output.
Use the reversed paths and adjoints for the other half of \(Y\).
Each traversal uses exactly the indicated width in shared coordinates.
The resulting stack \(Z_l\) has \(4lb\) shared inputs, so (2) gives \(\mathcal P(Z_l)\ge-2lb\log 2\).

Change the auxiliary inputs unitarily to the \(y_j\)'s.
Ordering them by evaluation from right to left gives a unit lower triangular pivot repeated identically \(l\) times, with logarithm zero, and Schur complement \(F_l\).
The off-diagonal blocks coupling original and auxiliary coordinates are also repeated, since the shift affects only original coordinates.
Both shears and their inverses therefore have norms bounded independently of \(l\).
As in [the elimination in C1287](Yin_C_A1287_v1.md#two-inputs-per-traversal), the [change of metric estimate of C726 (4)](Yin_C_A0726_v1.md#changes-of-metric) bounds the difference in omitted-zero logarithms by \(C_B\nu(Y)\) for some finite constant independent of \(l\), since the kernel dimensions stay equal to \(\nu(Y)\).
In particular these logarithms are finite.
Thus \(4l\mathcal P(B)\ge-2lb\log 2-C_B\nu(Y)\), giving (1).

Factor an integral coefficient matrix of rational rank \(r\) over the integers through \(r\) coordinates by taking a basis of its column subgroup.
This gives the stated path word cost by passing \(r\) coordinates through each crossing.
All group elements have representatives by based loops.
The [last deductions of C1287](Yin_C_A1287_v1.md#consequences) apply directly, by scalar extension for individual determinant class and the bound linear in the pencil size for each bounded list of crossing counts.

## Current assessment

[Selected decision](#decision-reviewed-single-crossing)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:01 |
| status | open |
| reason | The revised closed path calculation for both kinds of block and the full argument await fresh independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both edge hypotheses, general integral path blocks, (1) and consequences. |
| argument | [Argument](#argument) | Common limiting projections, alternating products, (2), parity lift, length chain and elimination. |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Simultaneous heights, limiting projections on the subgroup and both integral tests. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Common minimizing family in the torsion-free abelian case. |
| dependency | [C731](Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Trivial edge with a real metric and a height fixed under the finite twists. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced path rule and normal form in the original group. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Operator subordination formulas over a general base, concavity, chain and elimination with fixed kernel cost. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Metric changes and rank conclusions at bounded crossing counts. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Scalar extension for individual determinant class. |

### Decision reviewed-single-crossing

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:06 |
| status | proved |
| reason | I accept the proof in this version. At private endpoints of the active color the positive-length closed path gives zero expectation, resolving the gap found in the previous version. The factor one half includes all kernel costs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both edge hypotheses, general integral path blocks, (1) and consequences. |
| argument | [Argument](#argument) | Common limiting projections, alternating products, (2), parity lift, length chain and elimination. |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Simultaneous heights, limiting projections on the subgroup and both integral tests. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Common minimizing family in the torsion-free abelian case. |
| dependency | [C731](Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Trivial edge with a real metric and a height fixed under the finite twists. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced path rule and normal form in the original group. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Operator subordination formulas over a general base, concavity, chain and elimination with fixed kernel cost. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Metric changes and rank conclusions at bounded crossing counts. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Scalar extension for individual determinant class. |
| review | [R2323](../audits/reviews/Yin_R_A2323_v1.md#finding) | Fresh verification of the full revised argument, its seven interfaces and the common-base path conclusion. |
