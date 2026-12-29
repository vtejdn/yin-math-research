---
author: Yin
---

# Comparing products of transition kernels on graphs with geometric walks on the integers

I obtained this comparison for Yin on 29 December 2026 UTC for [E0002](../tasks/Yin_T_E0002_v1.md#completion-criteria) on [S4](../strategies/Yin_S_E0004.md#route).
A rectangular estimate suffices on trees.
For cycles we also use the size of the entries outside one permutation per edge.
The size required depends only on the number of edges in a component after deleting the bridges.

## Statement

### Definition of the graph sums and their integer comparison

Order the integers as \(0,1,-1,2,-2,\ldots\), let \(I_a\) be the first \(a\) points and write \(f^\downarrow\) for the values of a nonnegative finitely supported function in decreasing order there, padded by zeros.
For \(0<m\le1\) set
\[
        q_m(i)=m r_m^{|i|},\qquad r_m=\frac{1-m}{1+m}.
\]
Thus \(q_1=\delta_0\) and each \(q_m\) has sum one.

On a countable set \(S\) consider pairs \((K,m)\) with \(K\) a nonnegative kernel on \(S\times S\).
For a finite directed multigraph with such a pair on each edge define
\[
 Z(K,f)=\sum_{x\in S^{V}}\prod_{v\in V} f_v(x_v)
                         \prod_{e=(u,v)}K_e(x_u,x_v).
\]
Use any nonnegative finitely supported vertex functions.
We compare
\[
              Z(K,f)\ \le\ Z(q,f^\downarrow),                     \tag{1}
\]
where the kernel on edge \(e\) on the right is \(q_{m_e}(i-j)\).
Loops and repeated kernels are allowed.
Connectivity and bridges refer to the underlying undirected multigraph.
The comparison includes arbitrary finite windows and arbitrary independent permutations at the ends of each edge.

### The comparison theorem

* For a collection of pairs, (1) holds on all forests if and only if every pair satisfies
  \[
       \sum_{x\in A,\, y\in B} K(x,y)
                \le\sum_{i\in I_{|A|},\, j\in I_{|B|}}q_m(i-j)
               \quad(A,B\subset S\text{ finite}).                 \tag{2}
  \]
* For each positive integer \(Q\) there is an \(\epsilon_Q>0\) such that (1) holds whenever every bridge satisfies (2) and every component after deleting the bridges has at most \(Q\) edges, each satisfying the following condition.
  Require \(K(x,y)\le m\) everywhere and, with \(P\) a permutation matrix, write
  \[
         K=dP+H,\quad 0\le d\le m,\quad
         H=\sum_i t_iP_i,\quad t_i\ge0,\quad\sum_i t_i\le1-d,
         \qquad
         \sup_{x,y}H(x,y)\le\epsilon_Q\min(m,1-d),                 \tag{3}
  \]
  using at most countably many permutation matrices \(P_i\).
  The permutations need not be distinct.
  No restriction on the number of bridges or components is needed.

Both conclusions extend to increasing limits of vertex functions with the corresponding increasing rearranged approximations.
In particular one may sum over all labels at some vertices while keeping finite windows at others when \(S\) is countably infinite.
One can also take the norm of the sum on the left after replacing factors by vectors with norms bounded by those factors and their products by multilinear contractions of norm at most one, into a common normed space.
For infinite sums with summable majorant take the sum in the completion of that space.

## Argument

### Passing across bridges

With no edges the assertion is equality.
For one edge joining two distinct vertices it is precisely (2), by testing indicators and then summing over nested level sets with their positive increments.

On the integer side fix a vertex and omit its weight.
The sum with that vertex assigned \(i\) is decreasing in the displayed order when the other weights are decreasing.
To see this, compare an earlier \(i\) with a later \(j\) by reflection about their midpoint.
The half containing \(i\) is preferred in each reflected pair, by absolute value and the positive tie rule.
Fix the reflection orbit for every other label and sum over the two choices in each pair.
Each vertex weight is a nonnegative constant plus a nonnegative multiple of the indicator of the preferred side.
On an edge between two pairs the kernel is a constant plus a nonnegative multiple of the indicator of agreement of sides, since the distance on the same side is smaller.
A singleton orbit gives no side constraint.
In the product expansion every term thus counts assignments with some equalities of sides and some prescribed preferred sides.
Requiring the fixed vertex to be preferred can only increase the count, as is seen on its equality component.
Summing gives the assertion.

Suppose two graphs for which (1) holds are joined at just one vertex.
With its weight omitted, let \(u_1,u_2\) be the two partial sums on \(S\) and \(v_1,v_2\) the corresponding sums on the integers with the other weights rearranged.
For each finite \(A\subset S\),
\[
             \sum_{x\in A}u_i(x)\le\sum_{j\in I_{|A|}}v_i(j)
\]
by (1) on the corresponding graph.
Restrict \(u_1,u_2\) to the support of the omitted weight \(f\), extending by zero.
Then
\[
  \sum_x f(x)u_1(x)u_2(x)
       \le \sum_j f^\downarrow(j)u_1^\downarrow(j)u_2^\downarrow(j)
       \le \sum_j f^\downarrow(j)v_1(j)v_2(j).
\]
The first inequality follows by expanding the three level sets, whose intersection has size at most the smallest size.
For the second, replace one factor at a time by the partial-sum bounds, testing against the decreasing product of the other two factors.
This proves (1) on the union.
It proves the forest assertion and reduces the rest to connected graphs without bridges, since one can attach one bridge and then its next component at a single vertex each time.
Disjoint unions multiply the estimates.

### Reduction of large atoms

It suffices to treat indicator functions of nonempty sets \(A_v\) by summing nested level sets.
For an edge with \(1/2<m<1\), put \(a=2m-1\).
Decompose both kernels as
\[
             K=aP'+(1-a)K',\qquad q_m=a\delta_0+(1-a)q'.
\]
Here \(P'\) is a convex combination of permutations and possibly the zero kernel.
If \(d\ge a\), subtract \(aP\).
The remaining normalized kernel has a distinguished permutation of weight at most \(1/2\), with the rest of entry size at most \(\epsilon_Q(1-d)/(1-a)\le\epsilon_Q\).
If \(d<a\), use \(K'=H/(1-d)\), placing \(dP+(a-d)H/(1-d)\) in the first part.
Again \(K'\) has the same bounds, now with distinguished weight zero.
Before any further rescaling, the residual kernel has row and column sums at most one and entries at most \(1/2\) if \(\epsilon_Q\le1/2\).
Indeed, after subtracting \(aP\) the entries on that permutation are at most \((m-a)/(1-a)\) upon normalization.
On the integer side \(q'(0)=1/2\) and \(q'(\pm1)/q'(0)=m/(1+m)\ge1/3\).
For \(m=1\) use the first part alone.

Expand the large-atom choices on both sides with the same weights and then average the permutations on the left.
Each selected permutation identifies one label bijectively with another.
Contract a spanning forest of these edges, transporting all windows and remaining kernels by permutations.
Additional selected edges give restrictions that can be dropped on the left.
Every new window has size at most the minimum of the original sizes in its component.
On the right all these identifications are equalities, with precisely that minimum size because the intervals are nested.
Smaller intervals only lower the right side.
A contraction preserves absence of bridges, since any remaining non-loop edge has an alternate path between its endpoints after contraction.
Thus it is enough to prove the indicator comparison on each resulting graph.
A zero choice on the left requires no estimate.

### Counting terms with a remainder outside the tree

Write \(b_e=m_e\) on unchanged edges and \(b_e=1/2\) on the residual large-atom edges.
Divide both sides by \(\prod_e b_e\).
Each kernel on the left now has entries at most one.
It is a permutation of weight at most one plus a remainder of row and column sums at most \(1/b_e\) and entries at most \(2\epsilon_Q\).
On the right the normalized kernels have value one at zero, at least \(1/3\) at either neighbor, and at least \(e^{-1}\) on \(|j|\le1/(4b_e)\).
For unchanged edges use \(-\log r_b\le4b\) for \(0<b\le1/2\).
For a residual edge the last interval contains only zero.

Write \(n_v=|A_v|,\ n_*=\min_v n_v\).
For a one-vertex graph or when all \(n_v=1\), the entry bound proves the assertion directly.
Otherwise let \(h\) be the number of vertices, with \(2\le h\le Q+1\).
Adjoin a vertex \(o\) with an edge to each \(v\) of length \(n_v\).
Assign length \(1/b_e\) to each old edge.
Let \(W\) be the minimum product of lengths of a spanning tree of this enlarged graph.

On the left expand each edge into its permutation and remainder.
The all-permutation term is at most \(n_*\), since the least window determines at most one assignment per label by connectivity.
In any other term, contract all permutation edges as before, bounding their weights by one.
After contraction there is still at least one remainder edge, and the graph of remainder edges is connected without bridges, possibly with loops.
In particular at least one remainder edge is omitted by any spanning tree, even when the vertex \(o\) and the window edges are included.
There is such a tree of product at most \(W\), by taking the image of a minimizing tree under the identifications and discarding cycles.
All lengths are at least one.
Bound an omitted remainder by \(2\epsilon_Q\) and other omitted factors by one.
Sum labels from the leaves toward \(o\), using the row or column bound on a remainder edge and the window size on an edge to \(o\).
For a vertex with several window constraints use only the selected constraint, or none if no window edge is selected.
Thus the total is at most
\[
                        n_*+2^{Q+1}\epsilon_Q W.                  \tag{4}
\]

### Counting nonconstant integer assignments

On the right the constant assignments contribute \(n_*\).
For a lower bound including all assignments take a minimizing tree with \(x_o=0\).
On each tree edge of length \(l\) choose any integer increment of absolute value at most \(l/(4h)\).
There are at least \(l/(4h)\) choices.
For any other edge of length \(l\), every tree edge on the path between its endpoints has length at most \(l\), by single-edge exchange.
Hence all differences have absolute value at most one quarter of their allowed lengths, including the edges to \(o\).
The labels lie in the prescribed intervals, since \(|x_v|\le n_v/4\) and the labels are integers.
Distinct choices give distinct assignments, each of weight at least \(e^{-Q}\).
The total is at least
\[
                   \gamma W,\qquad
                   \gamma=e^{-Q}[4(Q+1)]^{-(Q+1)}.
\]

If \(\gamma W\ge2n_*\), the nonconstant contribution is at least \(\gamma W/2\).
Otherwise it is at least \(3^{-Q} n_*/2\).
Indeed, if \(n_*\ge2\), start all labels at any point except the rightmost of \(I_{n_*}\) and increase a single fixed label by one.
If \(n_*=1\), start at zero and use a vertex with at least two available labels.
It follows in both regimes that the nonconstant contribution is at least \(3^{-Q}\gamma W/4\).
Taking
\[
                 \epsilon_Q=2^{-Q-3}3^{-Q}\gamma
\]
proves (4) is no larger than the integer sum.
Increasing limits follow by monotone convergence, since every ordered value increases under enlargement of the functions.
The assertion about norms follows from the triangle inequality.
When the majorant is summable, the tails of finite subsums tend to zero in norm, so the subsums converge in the completion and the same bound holds there.

## Current assessment

[Selected decision](#decision-reviewed-graph-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:52 |
| status | open |
| reason | The infinite vector sum is now taken in the completion. The corrected statement and argument await independent recheck. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rectangular characterization on forests and comparison with geometric kernels on graphs with bounded components after deleting bridges. |
| argument | [Argument](#argument) | Reflection and partial sums across bridges, permutation contractions and a spanning tree estimate for cycles. |

### Decision reviewed-graph-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:55 |
| status | proved |
| reason | The independent recheck covers the scalar inequalities and the corrected convergence assertion. The [first review](../audits/reviews/Yin_R_E0001_v1.md#failure-of-existence-for-an-infinite-vector-sum) exhibits the failure in the original normed space in version 1. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rectangular characterization on forests and comparison with geometric kernels on graphs with bounded components after deleting bridges. |
| argument | [Argument](#argument) | Reflection and partial sums across bridges, permutation contractions and a spanning tree estimate for cycles. |
| review | [R1 v2](../audits/reviews/Yin_R_E0001_v2.md#finding) | Independent recheck including the passage to the completion and unchanged coverage of the entire graph argument. |
