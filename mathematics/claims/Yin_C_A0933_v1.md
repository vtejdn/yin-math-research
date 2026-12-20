---
author: Yin
---

# Rank transport through a graph and a test by copies

The rank of a linear system cut along an edge is obtained by an optimization over subspaces on the edge.
Changing the representation can introduce additional trial subspaces.
We compare the two optima by conditioning every trial on the image of the source lattice.
This works for cocycles of affiliated units, even when the change of representation sends orthogonal projections to nonselfadjoint idempotents.

## Statement

### Coefficients and cocycles

Let \(J\) be a discrete group acting by trace-preserving automorphisms \(\alpha,\beta\) on von Neumann algebras \(M,N\) with faithful normal tracial states.
Use the same notation for the actions on affiliated algebras.
Let \(B\subseteq L^0(M)\) be a unital star-regular complex algebra closed in rank distance and invariant under \(\alpha\).
Fix a unital complex algebra homomorphism \(f:B\to L^0(N)\) preserving all matrix ranks.
Suppose
\[
 c_g\in L^0(N)^\times,\qquad
 c_{gh}=c_g\beta_g(c_h),\qquad
 f(\alpha_g(b))=c_g\beta_g(f(b))c_g^{-1}
                  \quad(g,h\in J,\ b\in B).
\]
For \(L\le J\), use the tracial crossed products \(M[L],N[L]\) and their group unitaries \(u_g,v_g\) as in [C421](Yin_C_A0421_v1.md#rings-inside-finite-tracial-algebras).
Write
\[
    S_L=B\rtimes_{\alpha,{\rm alg}}L,\qquad
    B[L]=\overline{\mathcal R(S_L,L^0(M[L]))}^{\,{\rm rk}},
    \qquad
    \Phi_L:S_L\longrightarrow L^0(N[L]),
       \quad b u_g\longmapsto f(b) z_g,\quad z_g=c_g v_g.          \tag{1}
\]
Here \(\mathcal R\) is the star-regular closure.
All matrices use summed traces.
No integrability assumption is imposed on the \(c_g\) or the elements of \(B\).

Write \(\mathsf R(L)\) for preservation of the ranks of all finite rectangular matrices over \(S_L\) by (1).
When it holds, the map has a unique rank-preserving algebra extension to \(B[L]\), also denoted by \(\Phi_L\).
In particular both the following embeddings of the lattice of source projections over \(B[L]\) are available:
\[
      i_L^0 W=W\quad\text{over }M[L],\qquad
      i_L^1 W=\operatorname{lp}(\Phi_L(W))\quad\text{over }N[L].
\]
Here \(\operatorname{lp}\) denotes the range projection.
For \(a=0,1\) and a projection \(P\) over the respective ambient algebra, condition on that lattice using [C932 (1)](Yin_C_A0932_v1.md#conditional-dimensions).
Denote the **source** projection obtained at level \(t\) by \(W_t^{a,L}(P)\).

For \(K\le L\), write \(\mathsf F_a(K,L)\) if, for every matrix size and every \(P\) over the corresponding smaller ambient algebra, one has
\[
                W_t^{a,L}(P)=W_t^{a,K}(P)\quad
                               \text{for almost every }0<t<1.       \tag{2}
\]
The case \(a=0\) is the original filtration comparison and is defined independently of \(\mathsf R(L)\).
The case \(a=1\) is used only when \(\mathsf R(L)\) holds.
Write \(\mathsf F\) for the conjunction of the two conditions.

### A graph and its incidences

Suppose \(J\) is the fundamental group of a connected graph of groups with injective edge homomorphisms, with the [tree and stable letter conventions of C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports).
Suppose \(\mathsf R(L)\) at each vertex \(L\) and \(\mathsf F(K,L)\) at each incidence of an edge subgroup \(K\) in its vertex \(L\).
Then
\[
        \mathsf R(J),\qquad \mathsf F(L,J)
              \quad\text{for every vertex and edge subgroup }L .    \tag{3}
\]
The assertions include arbitrary conjugates.
There is no rank denominator hypothesis and no finiteness assumption on the graph or its groups.

### Copies over a subgroup

Suppose \(\mathsf R(J)\) and \(\mathsf F_0(H,J)\) for \(H\le J\).
On
\[
                    \Omega=*_{H,\,j\ge1} J_j
\]
pull back both actions and the cocycle by the fold \(\Omega\to J\) identifying all copies.
The group operators in (1) are now the actual crossed product unitaries for \(\Omega\).
Then
\[
                \mathsf F_1(H,J)\quad\Longleftrightarrow\quad
                              \mathsf R(\Omega).                    \tag{4}
\]
In particular the test uses ranks on finite systems, without requiring that the ranges in the image lattice be closed under orthogonal complements.

## Argument

### Passage to the completed source

The formulas define a homomorphism by covariance and the cocycle rule.
Algebraic sums over \(B\) embed in the source affiliated algebra.
For finitely many \(b_s\in B\) the common left denominator \((I+\sum_s b_s b_s^*)^{-1}\) and its products with the \(b_s\) belong to \(B\cap M\), by regularity and the bounded transform of the row.
This denominator is an affiliated unit.
After clearing, ordinary Fourier coefficients give uniqueness, as in [C421](Yin_C_A0421_v1.md#tracial-forms-of-the-projection-and-copy-arguments).
The bounded star algebra \((B\cap M)\rtimes_{\rm alg}L\) has the same star-regular closure as \(S_L\).
Under \(\mathsf R(L)\), [C922](Yin_C_A0922_v1.md#decision-reviewed-graph-transport) therefore gives the unique extension to this closure.
It agrees with (1) by the same denominator, since its image remains an affiliated unit.

Rank-Cauchy sequences in a finite tracial affiliated algebra converge in rank.
Indeed they converge in measure by the [measure completeness theorem](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
For each fixed term, lower semicontinuity of the rank of the difference from it under this convergence gives rank convergence by the Cauchy bound, as in [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
Thus the isometry extends uniquely as a rank isometry, and sums and products pass to the limit by the product bound.
The source is still star-regular by [C417 (8)](Yin_C_A0417_v1.md#operations-and-limits).
The maps agree on subgroups by uniqueness, using the trace-preserving inclusions on both sides.
In particular \(\mathsf R\) passes to subgroups.

Conjugation by \(u_g\) identifies the source data for \(L\) and \(gLg^{-1}\).
In the target use the algebra isomorphism by \(z_g\), which takes \(L^0(N[L])\) onto \(L^0(N[gLg^{-1}])\).
It preserves rank by the product inequality and the inverse map.
On subspaces this is **left multiplication** by \(z_g\), since the right factor \(z_g^{-1}\) does not change a range.
This action and its inverse preserve dimension, sums and intersections.
The intertwining holds by (1) on the algebraic rings and then by the extension just proved.
In particular \(\mathsf R,\mathsf F_a\) are invariant under conjugacy of the data.
The same reasoning applies to identifications between copies of groups carrying the transported actions and cocycle.

### Comparing the values

For either embedding \(i=i_L^a\) and any \(P\) in its ambient algebra one has
\[
 \begin{split}
 \dim P&=\int_0^1\dim W_t^{a,L}(P)\,dt,\\
 \dim(P\wedge iV)&\le
           \int_0^1\dim\big(W_t^{a,L}(P)\wedge V\big)\,dt             \tag{5}
 \end{split}
\]
for every source projection \(V\) over \(B[L]\).
The first identity is [C932 (2)](Yin_C_A0932_v1.md#conditional-dimensions).
For the second, apply the first to \(P\wedge iV\) and use order preservation and exactness on \(iV\).
The functions being integrated decrease.

Condition (2) is equivalent to equality of the maxima in C932 (1) on the two lattices for the stated inputs and all parameters.
Indeed integrate the dimensions from the parameter to one to get the values.
Conversely use uniqueness of the larger optimizer away from the countable exceptional set.
In particular the condition is transitive, and equality of the values at the ends of three nested lattices gives equality with the intermediate lattice on the same inputs.
The condition is also equivalent to
\[
       \dim(P\wedge i_L^a V)
           \le\int_0^1\dim\big(W_t^{a,K}(P)\wedge V\big)\,dt          \tag{6}
\]
for all smaller inputs \(P\) and all source projections \(V\) over \(B[L]\).
One implication is (5).
For the other, split the integral at \(s\), bound the first part by \(s\dim V\) and the second by the integral of the dimensions of \(W_t^{a,K}(P)\) above \(s\).
The latter integral is the smaller maximum at \(s\).
This bounds every larger trial by that maximum.
It suffices to prove (6) on a rank-dense set of \(V\)'s.
Indeed the two embeddings preserve dimension and meets, hence the rank distance on projections by [C932 (4)](Yin_C_A0932_v1.md#the-spectral-distribution).
An intersection dimension changes by at most this distance by comparison with the common subspace.

### One cut and the two rows

We first prove (3) for an amalgam of two groups or one HNN extension.
Use the two crossed product models in [C421](Yin_C_A0421_v1.md#two-types-of-graphs) separately in source and target.
Across a tree edge the two vertex algebras are free over the edge crossed product by the group normal form.
For a stable letter \(g\) with \(g K_2 g^{-1}=K_1\) and previous vertex \(L\), the two free algebras in the source are
\[
        M_2(M[L]),\qquad T M_2(M[K_1]) T^{-1},\qquad
                  T=\operatorname{diag}(I,u_g^{-1})
\]
over the diagonal \(M[K_1]\oplus M[K_2]\).
Here \(M_2\) means two-by-two matrices with summed trace.
In the target the free algebras use \(N,v_g\) in these same positions.
The unitary \(\operatorname{diag}(I,v_g^{-1})\) establishes freeness there.
For the **algebra map** on the second source ring use
\[
               T'=\operatorname{diag}(I,z_g^{-1}),\qquad
     T Y T^{-1}\longmapsto T'\Phi_{K_1}(Y)(T')^{-1}.               \tag{7}
\]
This is inside the affiliated ring of the second target algebra because
\(T'=\operatorname{diag}(I,v_g^{-1})\operatorname{diag}(I,c_g^{-1})\).
It preserves ranks.
On the edge diagonal it agrees with the first map by the conjugation rule.
No freeness of algebras obtained by a nonunitary change of the ambient tracial representation is assumed.

Let \(X\) be a matrix over \(S_J\), and use \(X^0=X,\ X^1=\Phi_J(X)\) before any extension on \(J\).
For \(a=0,1\) and a projection \(P\) over the first vertex ambient algebra, put
\[
                h_a(P)=\dim(\ker X^a\cap P).
\]
The two-row calculation of [C399 v4 (11)](Yin_C_A0399_v4.md#cutting-a-graph) gives
\[
       h_a(P)=\max_Q\big\{
            \dim((Q\oplus P)\wedge P_1^a)
              +\dim(Q\wedge P_2^a)-\dim Q\big\}.                    \tag{8}
\]
Here \(Q\) ranges over amplified edge subspaces in the corresponding ambient algebra, separately in the two diagonal corners for an HNN extension.

We specify the common systems in this use of (8).
Express \(X\) by products and sums of the two sides, and split products by auxiliary coordinates with each new value determined by the input.
For the HNN case put \(X\) in the first corner and impose zero on the extra input corner.
The off-diagonal matrix unit conjugated by \(T\) supplies \(u_g\) or \(u_g^{-1}\), which is moved into the first corner with a scalar matrix unit.
Under (7) this supplies \(z_g\) or \(z_g^{-1}\).
Thus the *same* splitting on the two sides evaluates to the two matrices, whether or not ranks are known on the group being formed.
Let \(L_1^a,L_2^a\) be the rows of equations on the enlarged list of unknowns, with separate equations on each side and a shared variable for a sum from the two sides.
Let \(D\) select the original input.
Then
\[
         P_1^a=\pi_{\ker\left(\begin{smallmatrix}
                         L_1^a&0\\ D&-I
                           \end{smallmatrix}\right)},\qquad
                      P_2^a=\pi_{\ker L_2^a}.
\]
In the first term of (8) the final variable equals \(D x\) and belongs to \(P\).
Equivalently add the equation \((I-P)D x=0\) to the first row before the two-row calculation.
The formula follows by the [two-row identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) on the shared variables.
One can first multiply each affiliated row \(L_0\) on the left by \((I+L_0L_0^*)^{-1}\) to work with bounded operators with the same kernels.
The original variable projection is an isomorphism on the system of affiliated solutions of the original equations with witnesses, hence preserves dimension there.
The trace on the first corner is the original summed trace.

The two \(P_i^0\) are over the respective source regular rings.
Their two images as ranges are exactly \(P_i^1\), by the kernel rule in [C932](Yin_C_A0932_v1.md#the-image-lattice) applied to the two separate rows, using (7) in the second HNN row.
This does not require the image of a kernel projection to be orthogonal.

### Two upper bounds and equality

For \(Q\) attaining (8) take its filtration \(Q_t\) on the edge using side \(a\).
In the HNN case take the direct sum of the two edge filtrations.
For either row these are also the corresponding source trials in (5).
For the first row this uses both the incidence comparison and the direct sum rule, with \(P_t=W_t^{a,L}(P)\) on the chosen first vertex.
For an amalgam the second row uses the other incidence.
For an HNN extension send the second row back to ordinary matrices over \(K_1\).
On source inputs this sends the second corner by \(u_g\), on target inputs by \(z_g\).
The conjugation rule proved above identifies the two filtrations on that corner after this change of coordinates, since the meets and dimensions are preserved.
The direct sum rule on \(K_1\) gives the assertion for the whole diagonal.
All comparisons are up to null sets of levels for the finitely many fixed inputs.

Apply (5) to the two positive terms in (8) and the dimension identity to the negative term.
We get
\[
 \begin{split}
 h_a(P)&\le \int_0^1\big\{
     \dim((Q_t\oplus P_t)\wedge P_1^0)
          +\dim(Q_t\wedge P_2^0)-\dim Q_t\big\}\,dt\\
       &\le\int_0^1 h_0(P_t)\,dt .                                  \tag{9}
 \end{split}
\]
All three terms of the integrand are separately monotone.
At \(P=I\) the last integral equals \(h_0(I)\).
For \(a=0\) equality therefore holds throughout, and the source trials in (9) maximize (8) almost everywhere.
In particular there is a maximizing **source edge** trial over the regular coefficient ring, here \(B[K]\) or the two such rings.
Map it into the target.
Both intersection dimensions and the subtracted dimension remain the same by the image lattice property for the two rows and their common edge.
This proves \(h_1(I)\ge h_0(I)\).
The other bound follows from (9).
We have proved \(\mathsf R(J)\) on this cut.

### Passing all subspaces across the cut

For \(V\) a projection over the star-regular closure of \(S_J\), take a finite system over the bounded source algebra whose kernel projects in a list of coordinates onto \(V\), as in [C421](Yin_C_A0421_v1.md#tracial-forms-of-the-projection-and-copy-arguments).
The target system projects onto \(i_J^1 V\) by [C922](Yin_C_A0922_v1.md#dimension-and-transport-of-systems), or by applying the image lattice rule to its kernel and coordinate map over \(B[J]\).
If \(j\) coordinates are auxiliary, the dimension of the intersection of this image with \(P\) is \(h_a(P\oplus I_j)\) for this system minus the dimension of its kernel with visible part zero.
That last dimension is the same on both sides by \(\mathsf R(J)\).
Thus (9) with the direct sum rule gives precisely (6) from the chosen vertex to \(J\), for each embedding.
Taking range supports of rank approximants gives a rank-dense set of such projections by [C417](Yin_C_A0417_v1.md#operations-and-limits).
This proves \(\mathsf F\) from a vertex and hence, by transitivity, from either edge incidence.

For finite connected graphs use tree edges first and then the stable letters.
The comparisons at the next incidence follow by transitivity from those for the previous vertices.
For an arbitrary graph, a finite matrix over the algebraic crossed product uses a finite connected subgraph with the needed connecting paths.
These embed by the [tree presentation](Yin_C_A0399_v3.md#classes-and-tree-actions).
This proves \(\mathsf R(J)\) since both crossed product inclusions preserve the ambient traces.
The projections used in the coordinate argument each use a finite subgraph as well, which can include the tested vertex or edge.
Equality of the characterizing values follows by the same density in (6).
Conjugation handles all translates.
This finishes (3).

### The fold

If the target comparison holds in (4), use (3) on the ray of copies with all edge groups \(H\).
This proves \(\mathsf R(\Omega)\).

Conversely assume \(\mathsf R(\Omega)\).
By [the source graph comparison of C421](Yin_C_A0421_v1.md#two-types-of-graphs), the hypothesis \(\mathsf F_0(H,J)\) gives \(\mathsf F_0(H,\Omega)\).
In particular
\[
                    B[\Omega]\cap L^0(M[H])=B[H]                  \tag{10}
\]
by [C421 (7)](Yin_C_A0421_v1.md#tracial-forms-of-the-projection-and-copy-arguments).
For a projection \(P\) over \(N[H]\), consider \(W_t^{1,\Omega}(P)\).
Every finite permutation of the copies acts on both crossed products preserving the traces and fixing the two copies of the base algebras and their respective \(H\)-subalgebras.
The extension of \(\Phi_\Omega\) intertwines the permutations by (1) and uniqueness.
The **source** optimizer is fixed because it is the largest one.
Every group element outside \(H\) has infinite orbit by moving the indices of a reduced word to disjoint lists.
The square-summable Fourier coefficients of each bounded source projection entry are therefore supported on \(H\), so the projection is over \(M[H]\).
It lies over \(B[H]\) by (10).
The maximum in the full group thus equals that in \(H\), and the value over any one copy of \(J\) is intermediate.
This proves \(\mathsf F_1(H,J)\) by the value criterion and completes (4).

## Current assessment

[Selected decision](#decision-reviewed-graph-cocycles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:17 |
| status | open |
| reason | Test compatibility on a common subgroup after applying a cocycle of affiliated units. Compare the two optima by conditioning the same edge trial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank extension and filtration comparisons for the indicated crossed products, all graphs satisfying the two incidence comparisons, conjugation and the equivalence on countably many copies. |
| argument | [Argument](#argument) | Source rank completion, idempotent image lattices, two free rows, the two separate stable letter changes, descent of edge trials, all projected systems, arbitrary graphs and the source intersection on the fold. |
| dependency | [C932](Yin_C_A0932_v1.md#conditional-dimensions) | Complete image lattice, conditional projection levels, dimension, exactness, distance and order. |
| dependency | [C922](Yin_C_A0922_v1.md#decision-reviewed-graph-transport) | Unique representation on the actual star-regular closure, including images of finite systems. |
| dependency | [C421](Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Crossed product conventions, inclusions, denominator clearing, tracial graph models, source graph comparison and source intersection. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, regularity and approximation of projections. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank lower semicontinuity under convergence in measure. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Measure completeness. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree presentations and subgroup conventions. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#cutting-a-graph) | Two-row restriction identity before descent, with the input selection equation. |
| dependency | [C398](Yin_C_A0398_v1.md#the-two-hnn-corners) | HNN corners and [the graph convention](Yin_C_A0398_v1.md#coefficients-and-edge-supports). |
| dependency | [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Maximum formula for two rectangular rows free over a common tracial algebra. |

### Decision reviewed-graph-cocycles

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:23 |
| status | proved |
| reason | Both rows descend to the same edge levels. An optimal source trial then transports the reverse inequality. Permutation invariance of the source optimizer on the fold detects the full target comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank extension and filtration comparisons for the indicated crossed products, all graphs satisfying the two incidence comparisons, conjugation and the equivalence on countably many copies. |
| argument | [Argument](#argument) | Source rank completion, idempotent image lattices, two free rows, the two separate stable letter changes, descent of edge trials, all projected systems, arbitrary graphs and the source intersection on the fold. |
| dependency | [C932](Yin_C_A0932_v1.md#conditional-dimensions) | Complete image lattice, conditional projection levels, dimension, exactness, distance and order. |
| dependency | [C922](Yin_C_A0922_v1.md#decision-reviewed-graph-transport) | Unique representation on the actual star-regular closure, including images of finite systems. |
| dependency | [C421](Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Crossed product conventions, inclusions, denominator clearing, tracial graph models, source graph comparison and source intersection. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, regularity and approximation of projections. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank lower semicontinuity under convergence in measure. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Measure completeness. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree presentations and subgroup conventions. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#cutting-a-graph) | Two-row restriction identity before descent, with the input selection equation. |
| dependency | [C398](Yin_C_A0398_v1.md#the-two-hnn-corners) | HNN corners and [the graph convention](Yin_C_A0398_v1.md#coefficients-and-edge-supports). |
| dependency | [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Maximum formula for two rectangular rows free over a common tracial algebra. |
| review | [R891](../audits/reviews/Yin_R_A0891_v1.md#finding) | All incidences and conjugates, rank completion, both HNN corners, source and target comparisons and both implications for the countable amalgam. |
