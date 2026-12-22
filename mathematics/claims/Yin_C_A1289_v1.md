---
author: Yin
---

# Passing the edge estimate through finite-index subgroups

For an abelian incidence image \(A\), the subgroup of elements with finite conjugacy orbit under \(A\) can be larger than its centralizer.
One can still use the height estimate if a single finite-index subgroup of \(A\) centralizes all these elements.
Only the vertex side needs a change of metric.
The loss in the lower bound is logarithmic in the index, and the two ends of an edge can use unrelated subgroups.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It applies restriction of scalars to the metric in [C1286](Yin_C_A1286_v1.md#metrics-over-a-subgroup).
Only one copy of a trial over the whole vertex is needed in the resulting amplification.

## Statement

Use the graph, loops and integral matrices of [C1287](Yin_C_A1287_v1.md#statement), including the optional integral matrix \(B_0\) over the base vertex group.
In particular assume the determinant sign \(D(J)\) at each vertex \(J\), for the omitted-zero logarithm \(\mathcal P\) with the group trace summed on matrix diagonals.
Use torsion-free abelian edge groups.
Replace the centralizer hypotheses at each nontrivial incidence image \(A\le J\) by [C1286 (2)](Yin_C_A1286_v1.md#metrics-over-a-subgroup) for some subgroup \(A'\le A\) of finite index \(q\).
In other words, the elements of \(J\) with finite conjugacy orbit under \(A\) must commute with \(A'\), and the subgroup of elements of finite conjugacy class in \(C_J(A')\) must be torsion-free.
Indeed finiteness of an orbit under \(A'\) is equivalent to finiteness under \(A\).
For a trivial edge use \(q=1\) without any centralizer condition.

Write \(q_{e,0},q_{e,1}\) for the indices at the two ends of \(e\), counting the two incidences even on a loop.
Give either direction the same cost
\[
                        l_e=\log 2+\tfrac12\log(q_{e,0}q_{e,1}).
\]
Then with each traversal counted with multiplicity,
\[
 \boxed{\quad
     \mathcal P_G\left(B_0+\sum_\alpha A_\alpha w_\alpha\right)
           \ \ge\ -\sum_\alpha \operatorname{rank}_{\mathbb Q}A_\alpha
                                   \sum_{e\ {\rm along}\ w_\alpha} l_e .
        \quad}                                                       \tag{1}
\]
This gives individual determinant class also for algebraic coefficients.
The tracial limit conclusions of C1287 apply for tuples with uniformly bounded total traversal cost per loop.

In a torsion-free vertex, for \(A\) finitely generated the condition is equivalent to a bound on the sizes of **finite** \(A\)-conjugacy orbits.
Indeed one implication uses the index and the other follows by taking the subgroup of \(N!\)-th powers when all finite sizes are at most \(N\).
That subgroup has finite index by finite generation.
No uniform bound for infinite families of vertices or edges is needed for individual determinant class.

## Argument

### Restricting the scalar field of the metric

Use the notation of C1286 for the trace \(\mathrm t\), dimensions \(d\), projections \(P_W\), compressed logarithms \(\ell_W\), rational regular closures \(R\) and heights \(h\).
For \(A\ne\{1\}\) write \(K=\operatorname{Frac}(\mathbb QA)\), \(K'=\operatorname{Frac}(\mathbb QA')\).
These are the actual regular closures by C1286.
Choose representatives \(a_1,\ldots,a_q\) for \(A/A'\), with \(a_1=1\).
Over \(K'\) their span is a field, since it is a finite-dimensional algebra inside a field and multiplication by any nonzero member is injective, hence onto.
They are independent by clearing denominators and comparing cosets.
Thus they form a basis for \(K\) over \(K'\).

Write \(\rho\) for the matrix of multiplication in this basis, extended entrywise on matrices.
The unitary \((\xi_i)\mapsto\sum_i a_i\xi_i\) from \(q\) copies of \(\ell^2(A')\) to \(\ell^2(A)\) identifies this map on group elements with their left action.
The coefficient at \((i,j)\) for \(a\in A\) is \(a_i^{-1}a a_j\) if this belongs to \(A'\), zero otherwise.
It therefore extends to a normal star embedding of group von Neumann algebras and on affiliated operators, preserving inverses on supports and multiplying summed traces by \(q\) on bounded inputs.
The trace factor follows already by testing group elements.
In particular \(\rho\) on the fraction field agrees with this extension, and integral matrices still have integral entries.

Given a height \(h\) on \(J\), the function \(S\mapsto q^{-1}h(\rho S)\) is a height on \(A\), where \(P_{\rho S}=\rho(P_S)\).
In fact all the height axioms of [C676](Yin_C_A0676_v1.md#statement) follow from restriction to \(A'\), the preservation of the corresponding operations and the same trace factor for the logarithms.
Thus by [C1286 (1)](Yin_C_A1286_v1.md#value-of-every-height-on-an-abelian-subgroup),
\[
                             h(\rho S)=q h(S).                       \tag{2}
\]

Let \(C\) be a bounded positive invertible metric of size \(n\) over \(\mathcal N(A)\).
Use \(S_t\) from C1286 on \(A\) itself, with \(J_C(S)=2h(S)+\ell_S(C)\).
On \(A'\) the family for \(\rho C\) can be taken to be \(\rho S_t\).
Indeed at a differentiability point of the minimum as a function of \(t\) for \(\rho C\) on \(A'\), the minimizer is unique by [the minimizing sequence argument](Yin_C_A1286_v1.md#locating-a-minimizing-projection).
It is invariant under the simultaneous action of each \(\rho(a)\) on its \(n\) blocks.
These matrices are unitary integral permutations with group entries and commute with the metric.
Every entry block of the minimizing projection thus commutes with the regular multiplication action of \(K\).
Any \(K'\)-linear map \(K\to K\) commuting with all multiplications is multiplication by its value at the identity.
Hence the projection is \(\rho(P)\) for a projection \(P\) over \(K\).
By (2), and the factor \(q\) on metric terms and dimensions, the two minimum functions agree up to that factor.
This holds everywhere by continuity.
It proves the claimed choice, including the breakpoints, and C1286 for \(A'\le J\) makes that family minimizing also over \(J\).

Define the integral column \(V=(a_i^{-1})_{i=1}^q\), repeated diagonally over the \(n\) coordinates.
We have
\[
 V^*V=qI,\qquad (\rho C)V=VC,\qquad \rho(P_{S_t}) V=V P_{S_t}.
                                                                    \tag{3}
\]
Indeed the intertwining holds for every group element by the displayed matrix entries, so holds throughout the group von Neumann algebra by normality.

### A bound for an arbitrary trial

Consider a block diagonal metric \(C\) over \(J\), with blocks \(C_i\) of sizes \(n_i\) over the respective incidence groups \(A_i\) of the statement.
Use the block choices \(S_t\) just made over the \(A_i\), before restriction to the smaller groups.
Include any real positive definite scalar blocks with \(q_i=1\) and their scalar rational choices as in C1286, using the common fixed height there on \(J\).
Take the direct sums of the columns and of the restricted metrics, denoting them by \(V,\widetilde C\), using identity columns for the scalar blocks.
Write \(\widetilde S_t\) for the corresponding lifted block choices and put
\[
                  Q=V^*V=\bigoplus_i q_i I_{n_i},\qquad
                  L=\ell(Q)=\sum_i n_i\log q_i .
\]
Here \(Q\) commutes with \(C\).
The family \(\widetilde S_t\) minimizes on the enlarged space over \(J\), by the block assertion of C1286.

For every trial \(W\) over \(R_J\), (3) and injectivity give
\[
                  VW\cap\widetilde S_t=V(W\cap S_t).
\]
In particular its dimension is \(d(W\cap S_t)\).
Apply [the integrated subspace bound](Yin_C_A1286_v1.md#common-minimizers-and-integration) to \(VW\) in the enlarged problem.
It gives
\[
               J_{\widetilde C}(VW)\ge
                              -\int_0^\infty d(W\cap S_t)\,dt .
\]
On the other hand
\[
 \begin{split}
        2h(VW)&\le 2h(W)+\ell_W(Q),\\
        \ell_{VW}(\widetilde C)&=\ell_W(QC)-\ell_W(Q),\\
        \ell_W(QC)-\ell_W(C)&=\ell_{C^{1/2}W}(Q)\le L .
 \end{split}                                                         \tag{4}
\]

The first line uses [C676 (1)](Yin_C_A0676_v1.md#statement) for \(V\).
For the second, compute the logarithm of \(\widetilde C^{1/2} V|_W\) by its Gram operator, using (3), and also by composition through \(VW\).
The third follows by the same calculation with \(Q^{1/2}C^{1/2}|_W\).
These maps are bounded isomorphisms to their images, as in [C730 (4)](Yin_C_A0730_v1.md#changing-the-inner-product).
For the final inequality write \(D=Q-I\ge0\), \(P=P_{C^{1/2}W}\).
The compressed logarithm is \(\ell(I+D^{1/2}PD^{1/2})\) by the equality of nonzero spectral distributions of the two Gram operators of \(P D^{1/2}\).
It is at most \(\ell(I+D)\) by order, also seen by differentiating the trace logarithm on the segment in that direction.

Consequently
\[
             J_C(W)\ge-\int_0^\infty d(W\cap S_t)\,dt-L .            \tag{5}
\]
Although \(S_t\) need not be known to minimize in the whole vertex, its value at zero still satisfies
\[
         J_C(S_0)=-\int_0^\infty d(S_t)\,dt\le\ell(C)
\]
by addition of the equalities and bounds on the individual groups, with (1) of C1286 for their common heights.
For every rectangular integral \(T\) over \(J\) the [same compression and kernel pivot](Yin_C_A1286_v1.md#common-minimizers-and-integration) on \(S_0\) gives
\[
 \begin{split}
     \ell(T^*T+C)-\ell(C)
       &\ge J_C(S_0\cap\ker T)-J_C(S_0)\\
       &\ge\int_0^\infty r(TP_{S_t})\,dt-L ,
 \end{split}                                                         \tag{6}
\]
where \(r\) is regular rank.
The pivot only needs \(S_0\) to be a trial over \(R_J\) and the height inequality for \(T\).
The last step uses (5) with \(S_t\subseteq S_0\) for \(t\ge0\).

### Counting the indices

Apply (6) on the vertex side of [C1287 (4)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), using its metric \(sE_1+g\).
Use the original bound of C1286 on the edge side over the whole edge, without restriction of scalars.
The same \(S_t\) can be used on both sides, since the choices before lifting are made on the edge itself, with the input conjugation of C1287.
The private scalar blocks cost zero in \(L\).
The integrated rank inequality there is unchanged and the two logarithm terms on the right of (4) there now lose at most \(L\) in total, summed over all vertices.
Thus for the stack in [C1287 (2)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) we obtain
\[
                        2\mathcal P(Z)\ge -n_0\log 2-L
\]
where \(n_0\) is the total number of incidence coordinates.
We have dropped the nonnegative contribution from the kernel.

In the [chain of length \(h\) in C1287](Yin_C_A1287_v1.md#two-inputs-per-traversal), each traversal in \(w_\alpha\) uses \(\operatorname{rank}_{\mathbb Q}A_\alpha\) coordinates at **each** end, repeated \(2h\) times counting the adjoint.
Hence \(n_0\log 2+L\) equals \(4h\) times the sum on the right of (1) without its minus sign.
Elimination compares \(\mathcal P(Z)\) to \(2h\mathcal P_G(B)\) for the tested matrix \(B\), with error bounded independently of \(h\) by that same argument even for singular matrices.
Division by \(4h\) in the doubled inequality and passage to the limit prove (1).
The [consequences of C1287](Yin_C_A1287_v1.md#consequences) apply verbatim, using the weighted sums in the linear pencil bound.

This argument gives no bound independent of the indices.
It also leaves open the case of a cyclic incidence with unbounded finite conjugacy orbit sizes in its vertex.

## Current assessment

[Selected decision](#decision-reviewed-index-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:27 |
| status | open |
| reason | The induced minimizing family and the index cost await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All incidence assumptions, weighted traversal estimate, individual finiteness, convergence and the bounded orbit test. |
| argument | [Argument](#argument) | Restricting scalars, the one-column lift of arbitrary trials, (2)–(6) and counting both incidences. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Uniqueness of the abelian height, common minimizing family on the smaller subgroup, integrated bounds, blocks and scalar exceptions. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Height axioms and integral restrictions. |
| dependency | [C730](Yin_C_A0730_v1.md#changing-the-inner-product) | Metric compositions and compressions. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Shared and private inputs, free sum estimate, chain, singular elimination and consequences with the new weights. |

### Decision reviewed-index-cost

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:30 |
| status | proved |
| reason | The review confirms that restriction of scalars preserves the minimizing family and that lifting one copy of a mixed trial costs at most the summed logarithms of the indices. It checks the weighted estimate with both incidences counted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All incidence assumptions, weighted traversal estimate, individual finiteness, convergence and the bounded orbit test. |
| argument | [Argument](#argument) | Restricting scalars, the one-column lift of arbitrary trials, (2)–(6) and counting both incidences. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Uniqueness of the abelian height, common minimizing family on the smaller subgroup, integrated bounds, blocks and scalar exceptions. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Height axioms and integral restrictions. |
| dependency | [C730](Yin_C_A0730_v1.md#changing-the-inner-product) | Metric compositions and compressions. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Shared and private inputs, free sum estimate, chain, singular elimination and consequences with the new weights. |
| review | [R1240](../audits/reviews/Yin_R_A1240_v1.md#finding) | All statement and argument clauses and all cited inputs at their uses. The bound depends on the indices. |
