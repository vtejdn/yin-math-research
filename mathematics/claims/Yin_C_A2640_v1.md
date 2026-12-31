---
author: Yin
---

# Bounding the logarithm by the first Betti number of the base graph

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I want the complexity in the graph test to be independent of all subdivisions.
[C1483](Yin_C_A1483_v1.md#statement) implements integral matrices by cubic bipartite covers.
Here degree at most three suffices and we preserve the first Betti number exactly when converting a signed component.
In the reverse direction I use the branch vertex count of [C266 v3](Yin_C_A0266_v3.md#reducing-the-branch-vertices) and keep the sign of the kernel volume corrections.

## Statement

### Graph convention

Let \(\mathcal G\) be any class of discrete groups closed under subgroups.
In particular one can take all subgroups of a fixed group, all groups, or all torsion-free groups.
Use a finite connected bipartite multigraph, one signed group element per edge, from a column \(j\) to a row \(i\).
The matrix \(B\) sums these terms at each position.
Write
\[
                        r=|E|-|V|+1
\]
for the first Betti number, counting parallel edges and retaining separate occurrences even if two terms cancel.
The derived graph uses a copy of the group at each vertex and sends \(x\) to \(gx\) along an edge labelled \(g\), ignoring the sign for connectivity.
With only positive edges this is an ordinary unweighted bipartite graph cover.
We allow rectangular \(B\), taking
\[
                 \mathcal P(B)=\int_{(0,\infty)}\log t\,d\mu_{|B|}(t)
\]
on the regular Hilbert spaces with the matrix trace **summed**, omitting zero.
The adjacency logarithm is \(2\mathcal P(B)\) by the two diagonal blocks of the squared adjacency and polar decomposition.
All logarithms of zero matrices are zero with this convention.

### Equivalent tests

Fix any integer \(g_0\ge4\).
The following graph tests use only **simple connected unweighted bipartite bases of degree at most three and girth at least \(g_0\)**, with connected derived graphs and labels in a group from \(\mathcal G\).
Trees have infinite girth.

* Individual finiteness of the logarithm on these graphs is equivalent to individual finiteness on every square integral matrix over every group in \(\mathcal G\).
* A finite lower bound on \(\mathcal P(B)\) depending only on \(r\) on these graphs is equivalent to a finite lower bound on square integral matrices depending only on their order and absolute coefficient sum, throughout \(\mathcal G\).
  The transfers preserve explicit bounds.
  The first Betti number on the graph side is allowed to be arbitrarily small compared with the matrix order on that side.

More precisely suppose \(\mathcal P(A)\ge-F(k,N)\) for all square inputs of order at most \(k\) and absolute coefficient sum at most \(N\).
Use nonnegative nondecreasing bounds, taking finite maxima if needed.
For any signed component as above, even with no degree or girth restriction and without requiring connectedness of the derived graph,
\[
                     \mathcal P(B)\ge -r F(5r,6r)                    \tag{1}
\]
for \(r\ge1\), and \(\mathcal P(B)\ge0\) on trees.
For torsion-free groups the bound is zero also at \(r=1\).
For \(r\ge2\) in that class one can use
\[
           \mathcal P(B)\ \ge\
              -\lfloor r/2\rfloor\,F(2r-2,3r-3).                     \tag{2}
\]
The right side comes from components of minimum degree at least three, with at most \(3(r-1)\) terms in all.
In particular at \(r=2\) only a scalar sum of three signed group elements can remain.

Conversely, suppose the graph test gives \(\mathcal P(B)\ge -J(r)\), using a nonnegative nondecreasing function.
For a square integral \(A\) of order \(k\) with \(N=\|A\|_{\ell^1}\) one can take
\[
           \mathcal P(A)\ge -2k J(N)
                      - k\log\!\big(6(1+6g_0)(1+N)^3\big).           \tag{3}
\]
For injective \(A\) the last term can be dropped entirely.
In particular no assumption about integer ranks or the determinant sign for the whole group is used.

## Argument

### Metric correction for adjacency

Use the selfadjoint dilation \(\mathcal A=\left(\begin{smallmatrix}0&B\\B^*&0\end{smallmatrix}\right)\), including when the two sizes differ.
We record the effect of replacing a selfadjoint matrix \(S\) by \(T=W^*SW\) with \(W\) boundedly invertible of logarithm zero.
Let \(p\) be the kernel projection of \(S\).
With the inherited trace on \(p\),
\[
                \mathcal P(T)=\mathcal P(S)+
                   \mathrm t_p\log(p W^{-*}W^{-1}p).                  \tag{4}
\]
Indeed by the metric calculation of C347 v7, right multiplication of \(S\) by \(W\) adds the logarithmic volume \(H_p(W^{-1})\) on the kernel.
Here \(H_p(Z)=\tfrac12\mathrm t_p\log(pZ^*Zp)\).
The projection onto the closure of the range of \(SW\) is still \(1-p\), so left multiplication by \(W^*\) adds \(H_{1-p}(W^*)=H_p(W^{-1})\) by the complementary formula there.
Only those metric identities are used, valid without the determinant hypothesis of the separate arithmetic assertion.
They allow \(\mathcal P(S)=-\infty\).
Thus the correction depends only on the map from the old kernel to the new kernel.
If this map is given by adjoining further coordinates while retaining the original ones, the correction is nonnegative.
If its squared norm is at most \(C\ge1\), it costs at most \(\mathrm t(p)\log C\).

In particular let a signed monomial entry \(X\) be the sole term at its position.
Eliminate its row and column by block shears, retaining the usual Schur complement
\[
           \begin{pmatrix}X&Y\\ Z&D\end{pmatrix}
                       \ \longmapsto\ D-ZX^{-1}Y .
\]
On selfadjoint dilations this is congruence by the two coordinate shears and permutations, with a split invertible pivot block of logarithm zero.
The kernel map from the split matrix back to the original one appends the eliminated coordinates determined by the pivot equations, keeping every remaining coordinate.
For example the new column coordinate is \(-X^{-1}Yv\) on a column kernel vector \(v\), and the row formula uses the adjoint.
The shears and permutations have logarithm zero by C513.
Thus (4) gives
\[
             \mathcal P\!\begin{pmatrix}X&Y\\Z&D\end{pmatrix}
                         \ge\mathcal P(D-ZX^{-1}Y).                  \tag{5}
\]

### Removing low degrees

Keep signed terms individually, using monomial multiplication and allowing unused zeros.
Drop isolated vertices at no cost.
If a vertex has degree one, pivot on its term by (5).
This deletes it and its neighbor, introducing no new term since either \(Y\) or \(Z\) is zero.
If a vertex has degree two with distinct neighbors, arrange it as a row by taking adjoints if necessary and pivot on one of its two terms.
All other terms on the eliminated column are transferred to the surviving neighbor of that row, multiplied by one signed group element.
The graph change contracts the two-edge path from one neighboring column to the other.
Parallel edges are retained.
Neither move increases the sum of first Betti numbers, since edge and vertex deletions cannot increase it and a path contraction between distinct vertices preserves it.
The process terminates since each pivot reduces the number of vertices.

For torsion-free groups also remove a vertex of degree two on parallel edges.
If their sum is zero delete the two terms.
Otherwise arrange the matrix as
\[
                       \begin{pmatrix}X&0\\ Z&D\end{pmatrix},
                  \qquad X=\pm g\pm h .
\]

Here \(X\) is injective with nonnegative logarithm.
For equal labels use the nonzero sum of the signs.
For distinct labels use the circle law of \(g^{-1}h\) as in C2639 (3), with either choice of sign.
The kernel of the displayed matrix is exactly \(0\oplus\ker D\).
For \(c>0\), compare \(\tfrac12\mathrm t\log(I+cT^*T)\) for this matrix \(T\) with the same expression for \(X\oplus D\).
Replace \(Z\) by \(zZ\).
On the unit circle this is a pair of unitary row and column multiplications, so by subharmonicity from C512 the value at one dominates the value at zero.
Subtract half the common rank times \(\log c\) from both sides and let \(c\to\infty\).
On each positive singular value this leaves the decreasing limit of \(\tfrac12\log(s^2+1/c)\), so the inequality holds for the omitted logarithms, even at minus infinity.
Thus one can remove the pair of vertices at no loss in a lower bound while deleting their incident edges.
Continue all available reductions until none applies.

For any remaining nonempty component with first Betti number \(l\) the minimum degree is at least two and
\[
                       \sum_x(\deg x-2)=2l-2 .
\]
Thus \(l\ge1\) and there are at most \(2l-2\) vertices of degree at least three.
In the torsion-free case all remaining vertices are of this kind.
Hence \(l\ge2\) and the number of edges is at most \(3l-3\).
For \(l=2\) this forces just two vertices and three edges.
In general a component of degree two throughout must be a parallel pair, since a degree-two vertex with two distinct neighbors was removed.
Otherwise every degree-two vertex uses two incidences of branch vertices.
The total valence at the latter is at most \(2(2l-2)+2l-2=6l-6\).
Hence there are at most \(3l-3\) more vertices, giving at most \(5l-5\) vertices in total and \(6l-6\) edges.

Pad each remaining rectangular matrix to a square with zero rows or columns, preserving its positive singular spectrum.
The absolute coefficient sum after collecting terms is at most the number of edges.
The sum of the \(l\)'s is at most \(r\).
There are at most \(r\) nonempty components, or \(\lfloor r/2\rfloor\) in the torsion-free case.
This gives (1) and (2) by additivity, and the zero lower bound when nothing remains.
Individual finiteness passes from square inputs to graph tests already by the same zero padding.

### Replacing a signed component by a simple positive graph

Start now with \(A\), expanding each collected integer coefficient into unit terms of its sign, giving \(N\) edges.
The case \(N=0\) is immediate.
Work separately on each nonisolated connected component.
There are at most \(2k\) of them, each with first Betti number at most \(N\).
Choose one spanning tree in each and make its labels trivial by unitary changes at vertices, ignoring signs when forming the tree products.
Over the subgroup generated by the remaining labels, the derived graph is connected, since every generator is a product around a based closed walk.
The restriction to this subgroup preserves every spectral measure in use by decomposition into right cosets.
It is allowed by the hypothesis on \(\mathcal G\).
All later graph changes take place over this subgroup.

Use the path construction of C2639 (4), now with individually prescribed terminal signs.
For a vertex of valence \(l\) choose a sign on each incidence, with the two signs at each old edge multiplying to its prescribed sign.
Use a path on sites \(0,\ldots,2m\) with all edge labels trivial, attaching the incidences at distinct even sites \(2j\) with \((-1)^j\) the desired sign.
Taking the smallest available increasing index of the required parity gives \(m\le2l-1\).
Use the old group labels on the edges joining the terminals, now with positive weights only.
The even vertices at this path have the color of the old vertex.
Each old edge joins different paths, and distinct terminals at both ends of any original parallel edges prevent repeated edges.
The graph is simple, bipartite, and of maximum degree at most three.
Connectivity of the two graphs and the first Betti number of the base are preserved by contraction of the inserted tree paths with trivial labels.

As in C2639, use congruence with the alternating column in the even coordinates, leaving all but the first coordinate vector as a complement.
This is unimodular.
The odd equations are the adjacent sums with unimodular restriction \(J\) to the even complement.
Eliminate the block \(\left(\begin{smallmatrix}D&J^*\\J&0\end{smallmatrix}\right)\) of the complement and odd coordinates.
It has logarithm zero by column interchange and triangular elimination.
Its inverse has top left block zero, so the resulting matrix is exactly the original signed adjacency on this component.
Indeed the alternating column uses the prescribed signs at the two terminals of each old edge.
All shears have logarithm zero.

For a kernel vector \(x\) on the original vertices, the extension given by this congruence has even entries \((-1)^j x_v\) on the path for vertex \(v\).
The odd equations force these values and the retained value at zero is \(x_v\).
The new odd entries are alternating partial sums of incoming old edge contributions by solving the even equations from the first end of each path.
The last equation holds precisely by the old signed equation.
Each of these partial sums has norm at most \(N\|x\|\) because each incident contribution is one unitary applied to a signed entry of \(x\).
There are at most \(4N\) odd entries in all, and the even copies cost at most \(2N\|x\|^2\) in squared norm.
Thus the squared norm of the extension is between \(\|x\|^2\) and \(6N^3\|x\|^2\).

Finally subdivide each edge of this graph to length \(4g_0+1\), putting the label at one end.
The graph now satisfies the required girth bound.
The identity paths leave closed walk products and the first Betti number unchanged.
By the pair eliminations of C2639 each such path introduces only invertible pivots of logarithm zero and gives the same effective edge.
The lifted kernel along the path has the two endpoint values repeated up to signs and unitary factors, alternating between the two, by the interior equations.
It adds \(2g_0\) copies of the squared norm at each endpoint.
The total further factor in squared norm is therefore at most \(1+6g_0\).

### Returning the bound

Compose the congruences, adjoining each split pivot as an extra summand when composing.
On the original adjacency kernel, (4) now has as its map precisely the extension just described, since each step keeps the indicated coordinates and the split pivot has zero kernel.
Over all components the sum of the kernel dimensions is at most \(2k\).
The total correction for the adjacencies is therefore between zero and \(2k\log(6(1+6g_0)(1+N)^3)\).
For injective square \(A\), the adjoint is injective too by polar decomposition and finiteness, so the correction vanishes.
Divide by two to return to the biadjacencies and use the graph bound on at most \(2k\) components.
This proves (3), including the injective variant.
The same finite corrections preserve finiteness in both directions.

No passage to a quotient group is needed.
In particular, testing a fixed group permits connected lifts with subgroups as their label groups, since the square assertion on that group and on the class of all its subgroups is the same by the regular trace restriction.
The result reduces the complexity question to bounding the loss at each first Betti number.
It supplies neither such a bound in general nor a simultaneous control of all the terms of a growing family.

## Current assessment

[Selected decision](#decision-reviewed-first-betti-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:42 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence to individual and uniform tests on connected graph covers of prescribed degree and girth, bounds (1)–(3) in the first Betti number and torsion-free improvement. |
| argument | [Argument](#argument) | Metric correction, elimination of low degrees, count of branch vertices, signed terminals, subdivision and the norm of the entire kernel extension. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Left and right multiplication formulas and the complementary logarithm identity, with unnormalized corner trace. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity and logarithms of bounded invertible shears. |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonic comparison for the triangular block at every positive regularization. |
| dependency | [C2639](Yin_C_A2639_v1.md#decision-reviewed-minimum-graph-rank) | The path replacement, subdivision, circle law of infinite-order elements and spanning tree argument. |
| support | [C266 v3](Yin_C_A0266_v3.md#decision-support-cycles-and-the-complete-bipartite-minor) | Precedent for using leaf pivots and the total valence excess in the term graph. |
| support | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Previous implementation by cubic bipartite covers, including enlargement of the group and the cost of the cubic completion. |

### Decision reviewed-first-betti-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:46 |
| status | proved |
| reason | The kernel terms have the required signs and the path extension has controlled norm. The independent review confirmed both transfers at fixed girth and the sharper torsion-free bound. The wording at (4) now refers explicitly to the range projection, as in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence to individual and uniform tests on connected graph covers of prescribed degree and girth, bounds (1)–(3) in the first Betti number and torsion-free improvement. |
| argument | [Argument](#argument) | Metric correction, elimination of low degrees, count of branch vertices, signed terminals, subdivision and the norm of the entire kernel extension. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Left and right multiplication formulas and the complementary logarithm identity, with unnormalized corner trace. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity and logarithms of bounded invertible shears. |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonic comparison for the triangular block at every positive regularization. |
| dependency | [C2639](Yin_C_A2639_v1.md#decision-reviewed-minimum-graph-rank) | The path replacement, subdivision, circle law of infinite-order elements and spanning tree argument. |
| support | [C266 v3](Yin_C_A0266_v3.md#decision-support-cycles-and-the-complete-bipartite-minor) | Precedent for using leaf pivots and the total valence excess in the term graph. |
| support | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Previous implementation by cubic bipartite covers, including enlargement of the group and the cost of the cubic completion. |
| review | [R2622](../audits/reviews/Yin_R_A2622_v1.md#finding) | All statements, the metric identity, both reductions and costs through the singular and injective cases. |
