---
author: Yin
---

# An index for the kernel on a tree with non-self-adjoint division ring coefficients

I obtained this result for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
The comparison is the Aomoto index for scalar self-adjoint Jacobi operators in [Banks, Garza-Vargas and Mukherjee, Theorems 3.1 and 3.3](../literature/pdf/BGVM20--arxiv-v2.pdf#page=8), also discussed in [L15 (20)](../ledger/Yin_L_A0015_v1.md#a-geometric-index-mechanism-beyond-algebraicity).
Here incidence ranks give the exact index when each edge has two nonzero entries, with no symmetry of their values.
They also bound the kernel when some entries occur in only one direction.

## Statement

### Boundaries of singular trees

Use a finite von Neumann algebra \(\mathcal M\) with faithful normal tracial state, the summed trace on matrices and range dimension \(r\).
Work over a unital complex \(*\)-division subring \(D\) of the affiliated ring \(L^0(\mathcal M)\).
Take \(T\in M_N(D)\) for \(N\ge1\) and put \(a_v=T_{vv}\), \(b_{vw}=T_{vw}\) for \(v\ne w\).
On the \(N\) indices use the simple undirected graph with edge \(e=\{v,w\}\) if \(b_{vw}\ne0\) or \(b_{wv}\ne0\).
Orient each edge once.
Form \(\widehat T\) with the same diagonal and entries
\[
        \widehat T_{vw}=b_{vw}\otimes u_e,\qquad
        \widehat T_{wv}=b_{wv}\otimes u_e^{-1}
                  \quad(e\text{ oriented from }v\text{ to }w),
\]
keeping nonedges zero.
Use the regular generators of the free group on the edges for the \(u_e\) in a separate tensor factor, with the product state.
Write \(\hat\nu=N-r(\widehat T)\).

Take all subsets \(Z\) inducing a forest such that every component \(K\) of this forest has \(T_{KK}\) singular.
Include the empty set and count singletons as trees.
Write \(c(Z)\) for the number of components and define two subsets of the exterior by
\[
 \begin{split}
 \partial_1 Z&=\{w\notin Z:\exists v\in Z,\ b_{wv}\ne0\},\\
 \partial_2 Z&=\{w\notin Z:\exists v\in Z,\ b_{wv}\ne0,\ b_{vw}\ne0\}.
 \end{split}
\]
Then
\[
 \boxed{
 \max_Z\big(c(Z)-|\partial_1 Z|\big)
       \ \le\ \hat\nu\ \le\
 \max_Z\big(c(Z)-|\partial_2 Z|\big).
 }                                                                  \tag{1}
\]
The right maximum can even be restricted to sets for which every \(T_{KK}\) has a right kernel vector nonzero at every site in \(K\).
In particular, when every edge has both entries nonzero, the two maxima equal \(\hat\nu\), using the ordinary exterior vertex boundary, with or without this extra restriction.
For a forest one also has \(N-r(T)=\hat\nu\).

### Large integral multiples

Fix \(X,A_1,\ldots,A_s\in D\) with \(X\ne0\) and consider
\[
             T=X\otimes I_N+q\sum_i A_i\otimes Y_i,\qquad
             Y_i\in M_N(\mathbb Z),\qquad q\ge2
                                                                    \tag{2}
\]
for integers \(q\), allowing arbitrary heights.
For every fixed integer \(d\ge1\) and all sufficiently large \(q\) depending only on \(d\) and the fixed coefficients,
\[
                         \hat\nu\le \frac{N}{d+1}.                   \tag{3}
\]
This holds also on every principal submatrix with its own size in place of \(N\).
In particular one can take coefficients in \(\mathbb CG\) when the left regular ranks of all matrices over \(\mathbb CG\) are integral.

## Argument

### Gauging and an incidence presentation

On any spanning forest a diagonal conjugacy by group words makes all edge letters on the forest equal to one.
Indeed choose the word at a root and then solve \(s_v^{-1}u_e s_w=1\) along the forest.
The new chord labels freely generate their subgroup because killing the forest generators sends them back to the original chord generators when the root words are trivial.
Their trace law is therefore regular.
This proves the assertion for forests.

On any \(Z\) in (1), include its edges in the spanning forest.
A nonzero right kernel vector on each component, extended by zero, now gives one independent column over the affiliated ring.
These columns together have a left inverse by disjoint supports and invertibility of each selected nonzero coordinate in \(D\).
Their images under the conjugated matrix are supported on \(\partial_1 Z\).
Rank-nullity gives the lower bound.

For the upper bound work one connected component at a time since ranks and both objectives add over disjoint graphs.
An isolated vertex contributes one exactly for \(a_v=0\).
Assume there is an edge and use the gauged labels, now written \(u_e\) including the tree values one.
Take the graph of rings with all vertex and edge rings \(D\) and all maps the identity.
Its ring is \(D[F]\) for the free group on the chords.
The rank on \(D\) is ordinary division ring rank by elimination.
The indicated spatial rank on \(D[F]\) is the greatest extension by [C1128 (1)](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity).

Give each oriented edge \(e\) from \(v\) to \(w\) a two-coordinate input \(z_e\) ordered by \(v,w\).
At its two ends use the local coordinates
\[
       (x_{ve},y_{ve})^{\mathsf T}=u_e z_e,\qquad
       (x_{we},y_{we})^{\mathsf T}=\operatorname{swap}(z_e).
\]
At each vertex \(v\) choose a reference edge \(e_0\) there and take as outputs of the local map \(A_v\)
\[
       x_{ve}-x_{ve_0}\quad(e\ni v,\ e\ne e_0),\qquad
       a_v x_{ve_0}+\sum_{e=\{v,w\}} b_{vw}y_{ve}.                    \tag{4}
\]
After imposing the equalities the \(x\)'s specify one value per vertex, and every \(y\) is the neighbor's value transported by its edge label or inverse.
The resulting kernel has dimension \(\hat\nu\), since the reconstruction and the reference coordinate selection are inverse module maps on the affiliated solutions.

This is the incidence matrix of [C983 (3)](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum).
Take right \(D\)-subspaces \(W_e\le D^2\) of dimension \(p_e\).
In the local image at each end use the indicated ordering or swap, now without a group letter.
Then
\[
    \hat\nu=\max_{(W_e)}
          \left(\sum_e p_e-\sum_v\dim_D A_v\Big(\bigoplus_{e\ni v}W_e\Big)\right).
                                                                    \tag{5}
\]
Indeed on the left regular module of the division ring the linear systems with witnesses in that formula give precisely right subspaces, with dimensions computed by elimination.
Every such subspace is the image of its basis matrix.

### Counting the edges which tie two coordinates together

For each endpoint write \(d_{ve}\) for the dimension of the projection of \(W_e\) onto its coordinate at \(v\).
Call the edge coupled if \(d_{ve}+d_{we}-p_e=1\).
In this case \(W_e\) is the graph of left multiplication by an invertible slope from one coordinate to the other.
In all other cases it is the product of its coordinate images and this difference is zero.

Put \(s_v=\min_{e\ni v}d_{ve}\).
The equalities in (4) leave dimension
\[
                        s_v+\sum_{e\ni v}(p_e-d_{ve})
\]
since the possible common coordinate has dimension \(s_v\) and each fiber has the indicated free dimension.
Write \(k_v\in\{0,1\}\) for the rank of the last row there on this space.
Thus the dimension of the local image is \(\sum_{e\ni v}d_{ve}-s_v+k_v\).
The objective of (5) is
\[
                        \sum_v(s_v-k_v)-\#\{\text{coupled edges}\}.    \tag{6}
\]

Consider the spanning subgraph of coupled edges, retaining isolated vertices.
Each connected component contributes at most one to (6), and it contributes positively exactly when it is a tree with \(s_v=1,\ k_v=0\) throughout.
Let \(Z\) be the union of the positive components for a maximizing trial.
Any additional edge within \(Z\) would have a full product space.
At an end with nonzero coefficient its neighbor variable would then be free even with all own coordinates zero, contradicting \(k_v=0\).
So \(Z\) induces precisely these trees.

Give a root of each tree value one and propagate by the invertible slopes along its edges.
Use zero neighbor value on every exterior edge in each local trial on the tree, possible by the product condition.
All last rows vanish by \(k_v=0\).
The propagated values give the required nowhere zero vector for \(T_{KK}\).

If \(w\in\partial_2 Z\), take a witnessing edge to \(v\in Z\).
It is a product edge with \(d_{ve}=1\).
Then \(d_{we}=0\) since \(b_{vw}\ne0\) and \(k_v=0\).
Also \(k_w=1\) since \(b_{wv}\ne0\) and the neighbor variable at \(w\) on this edge is free.
Thus \(s_w-k_w=-1\).
A component of the coupled subgraph containing \(h\ge1\) such exterior vertices contributes at most \(1-2h\le-h\) by connectedness.
All remaining components outside \(Z\) contribute at most zero.
This proves the upper bound in (1).

### Excluding small trees

Multiply all fixed coefficients on the left by
\[
                     (1+XX^*+\textstyle\sum_i A_i A_i^*)^{-1}
\]
to make them bounded.
The multiplier belongs to \(D^\times\), and boundedness follows by the row polar decomposition.
This preserves all ranks, kernels and supports of entries in the sense of the zero pattern, before and after the free labels are inserted.
Now \(r(X)=1\) for the transformed coefficient.
Apply [C2493 (5)](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) on each fixed square shape \(h\le d\), with denominator one, the word radius there chosen large enough to include these shapes and \(0<\delta<1/d\) sufficiently small.
A principal matrix of size \(h\) has rank at least \((1-\delta)h>h-1\) for large \(q\), uniformly in the integer entries.
Its rank is integral over \(D\).
Thus every singular component in (1) costs at least \(d+1\) vertices, proving (3).

For the group case use the [dimension group argument of C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
The actual \(*\)-regular closure has integral projection traces in every size.
Each nonzero member has both supports one and its relative inverse there is an inverse, so this closure is a division ring.

## Current assessment

[Selected decision](#decision-reviewed-singular-forest)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:24 |
| status | open |
| reason | Independent verification is pending for the boundary formula and the bound on singular components. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both bounds, the restricted maximum, equality assertions and the application to large integral multiples. |
| argument | [Argument](#argument) | Gauge, incidence matrix, local dimension count, boundary losses and exclusion of small components. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension group in the actual regular closure for the group application. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank incidence formula (3) for a finite graph over one division ring. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Spatial realization (1) for the free group on chords. |
| dependency | [C2493](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Arithmetic estimate (5) for bounded scalar shapes. |

### Decision reviewed-singular-forest

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:28 |
| status | proved |
| reason | I accept the incidence calculation and the exterior loss because a positive component forces nonzero invertible slopes throughout a tree, and every exterior vertex joined both ways costs one dimension. The independent review confirms the uniform exclusion of small singular components. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both bounds, the restricted maximum, equality assertions and the application to large integral multiples. |
| argument | [Argument](#argument) | Gauge, incidence matrix, local dimension count, boundary losses and exclusion of small components. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension group in the actual regular closure for the group application. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank incidence formula (3) for a finite graph over one division ring. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Spatial realization (1) for the free group on chords. |
| dependency | [C2493](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Arithmetic estimate (5) for bounded scalar shapes. |
| review | [R2476](../audits/reviews/Yin_R_A2476_v1.md#finding) | Independent verification of both boundaries, the restricted maximum, the equality cases, the arithmetic and group applications and all four inputs. |
