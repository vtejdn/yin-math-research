---
author: Yin
---

# Rank of integral perturbations on a graph with freely labelled incidences

I obtained this result for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
The scalar counting argument of [C2504](Yin_C_A2504_v1.md#statement) does not give the same estimate with several variables at one vertex.
I use a finite sequence of spaces of coefficients to approximate all the subspaces in a rank maximization at once.
This makes the coordinate choices of [C2507](Yin_C_A2507_v1.md#statement) applicable at all incidences.

## Statement

### Perturbations on sets of bounded size

Let \(D\) be a division ring with \(\mathbb C\) in its center.
Use right dimensions, ordinary matrix rank \(r\) over \(D\) and on \(D[F]\) for a free group the greatest normalized Sylvester matrix rank extending it.
There are \(N\ge1\) sites \(v\), with input and output sizes \(n_v,m_v\) between one and a fixed integer \(b\).
Use a finite list of nonempty subsets \(C\) of sites, each of size at most \(b\), allowing repetitions as distinct members.
Take a different free generator \(u_{vC}\) at every incidence \(v\in C\).
These letters commute with \(D\).

Fix a finite list of possible \(m_v\)-by-\(n_v\) matrices \(X_v\), and a finitely generated additive subgroup \(\Lambda\) of \(D\).
For a positive integer \(q\) form a block matrix \(\widehat T\) with entries
\[
  \widehat T_{vv}=a_v=X_v+qY_v,\qquad
  \widehat T_{vw}=q\sum_{C\ni v,w} B^C_{vw} u_{vC}u_{wC}^{-1}
                           \quad(v\ne w).                             \tag{1}
\]
All \(Y_v,B^C_{vw}\) have entries in \(\Lambda\) and the indicated shapes.
Set \(B^C_{vv}=0\).
Then for every \(\delta>0\) and all sufficiently large \(q\) depending only on the fixed data and \(\delta\),
\[
                \boxed{\quad r(\widehat T)\ge
                     \sum_v r(X_v)-\delta N.\quad}                    \tag{2}
\]
There is no bound required on the number of sets through a site, their total number or the integer coefficients used in \(\Lambda\).

### The simple graph without letters

Suppose \(D\) is a unital complex \(*\)-division subring of the affiliated ring of a finite von Neumann algebra with a faithful normal tracial state.
In this case (2) holds for the spatial rank with the regular trace on the free group and unnormalized matrix traces.
Let \(T\) over \(D\) have the same diagonal as in (1), with arbitrary off-diagonal blocks over \(q\Lambda\).
Use the simple graph with one edge for either or both nonzero directions between distinct sites.
For \(L\ge1\) integral let \(W\) be any set meeting every cycle of length at most \(2L\).
With the same uniformity of the threshold for \(q\), increasing \(b\) to at least two,
\[
            r(T)\ \ge\ \sum_{v\notin W} r(X_v)
                  -\left(\delta+\frac{5b}{L+1}\right)(N-|W|).         \tag{3}
\]
In particular a fixed positive deficit per site forces linearly many vertex-disjoint cycles of bounded length.

This applies to fixed **rectangular** coefficients in \(X\otimes I+q\sum_i A_i\otimes Y_i\) with integral scalar matrices \(Y_i\), even after any grouping of corresponding positions into sites of uniformly bounded size.
In the complex group ring case it suffices that all complex regular matrix ranks be integral.

## Argument

### Incidence variables and the free rank

Use [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) with vertex and edge rings \(D\) and all maps the identity.
A bouquet gives the indicated greatest rank.
It restricts to the greatest rank on any subset of the free generators, since killing all other letters is a retraction and any competing rank on the smaller ring pulls back to one on the larger ring.

Use the bipartite graph with sites and members \(C\) as vertices and incidences as edges.
Let \(\lambda=\sqrt q\).
Use one pair of input columns \(x_{vC},y_{vC}\) of lengths \(n_v,m_v\) per incidence in the coordinates at \(C\).
At the site use both columns multiplied on the left by \(u_{vC}\).
Write the equations below in each vertex's own coordinates, suppressing this change.
At a nonisolated site \(v\) equate the \(x_{vC}\) with a reference copy \(x_v\) there and impose
\[
                     a_v x_v+\lambda\sum_{C\ni v} y_{vC}=0.
\]
At \(C\) use the equations
\[
                     y_{vC}-\lambda\sum_{w\in C}B^C_{vw} x_{wC}=0
                                               \quad(v\in C).        \tag{4}
\]
Isolated sites just have \(a_v x_v=0\).
Eliminating \(y\) by (4) and the repeated \(x\)'s by the equality rows gives (1).
All eliminated pivots are units, so the input count minus rank is unchanged.

At a vertex \(z\) of the incidence graph write \(A_z\) for the corresponding local stack, using just the coefficients over \(D\).
For the moment set isolated sites aside.
Then with \(n=\sum_v n_v\) on the remaining sites,
\[
  n-r(\widehat T)=
     \max_{W_{vC}}\left\{\sum_{v,C}\dim W_{vC}
                  -\sum_z\dim A_z\Big(\bigoplus_{vC\ni z}W_{vC}\Big)\right\}.
                                                                    \tag{5}
\]
Here \(vC\ni z\) means that the incidence has endpoint \(z\), and \(W_{vC}\le D^{n_v}\oplus D^{m_v}\) is arbitrary.
Indeed work in each connected component and multiply all equations at a vertex and change all input coordinates at a member by vertex units so that the new labels are one on a spanning tree.
The change is \(u_{vC}\mapsto s_v^{-1}u_{vC}s_C\) for suitable tree words \(s\), obtained recursively from the empty root word.
The new chord labels are the images of the old ones under a free group automorphism fixing the tree letters, since each is multiplied on each side by tree words.
The greatest rank is invariant under this automorphism and has the restriction just proved.
Now [C983 (3)](Yin_C_A0983_v1.md#incidence-formula) applies with each incidence oriented from the site to the member.
The formulas there give exactly right subspaces by elimination on the left regular module, with every subspace realized by a basis matrix.
The maximum is attained by integrality.

### Removing members and sites

For each incidence let \(P_{vC}\) be the projection of \(W_{vC}\) to the \(x\) coordinates, and \(K_{vC}\) the space of \(y\) with \((0,y)\in W_{vC}\).
Write their dimensions as \(d_{vC},k_{vC}\).
Put \(S_v=\bigcap_{C\ni v}P_{vC}\) with dimension \(s_v\).
Let \(h_v\) be the image dimension of the last site equation on trial vectors satisfying its equality rows.
For an isolated site take \(S_v=D^{n_v}\) and \(h_v=r(a_v)\).
The equality rows have image dimension \(\sum_{C\ni v}d_{vC}-s_v\), since their kernel permits precisely a common value in \(S_v\) and independent fibers \(K_{vC}\).
At a member define
\[
            c_C=\dim A_C\Big(\bigoplus_{v\in C}W_{vC}\Big)
                                        -\sum_{v\in C}k_{vC}\ge0,
\]
as the image contains the sum of the vertical spaces in their separate output positions.
Hence with isolated sites restored the objective in (5) is
\[
                            \sum_v(s_v-h_v)-\sum_C c_C.              \tag{6}
\]

If \(c_C=0\), then \(W_{vC}=P_{vC}\oplus K_{vC}\) at every incidence of \(C\).
Indeed the \(v\) output on inputs from this incidence alone is \(y_{vC}\), since \(B^C_{vv}=0\).
It must lie in \(K_{vC}\).
Delete this member, keeping all other trial spaces.
At each affected site the common input space can only grow.
On the old common input space the new final row image is contained in the old one since the deleted \(y\) can be taken zero.
Allowing the new common inputs increases this image dimension by at most the increase in \(s_v\).
Thus the objective cannot decrease, including when a site becomes isolated.

Starting with a maximizing trial, delete all such members.
The rank of (1) can only decrease by (5) and (6).
There remain at most \(bN\) members because all their costs were positive integers, the maximum nullity is nonnegative, and \(\sum_v s_v\le bN\).
Remove also all sites of degree greater than \(d\) for a fixed positive integer \(d\), retaining the principal block on the rest.
There were at most \(b^2N/d\) such sites, so at most \(b^3 N/d\) is lost from \(\sum_v r(X_v)\).
Restrict the members accordingly, discarding empty ones.
The resulting rank is at most the preceding rank by compression and the restriction property of the free rank.
Choose \(d\) so the lost sum is at most \(\delta N/2\).
It suffices to prove (2) for bounded site degrees with loss \(\delta/2\) per remaining site.

### Restricting the bases in (5)

Here is a general approximation argument for subspace inclusions.
Consider finitely many input and output spaces over \(D\) of dimensions at most \(H\), with linear maps from inputs to outputs.
Require a family of subspaces \(U_i\) in these spaces to satisfy \(A U_i\subseteq U_l\) for each map \(A:i\to l\).
Their objective is the sum of the input subspace dimensions minus the sum of the output subspace dimensions.
Suppose all matrix entries of the maps lie in one fixed finite-dimensional complex space \(V\subset D\) containing one.
For any \(\epsilon>0\), imposing admissibility as in [C2507](Yin_C_A2507_v1.md#statement) for a sufficiently large **fixed** complex space loses at most \(\epsilon\) times the number of spaces in the maximum objective.
Only \(H,V,\epsilon\) enter this choice.

Construct an increasing finite sequence \(V_0=V,V_1,\ldots,V_J\) of finite-dimensional complex spaces so that, for \(U,R\) admissible for \(V_j\) and any indicated \(A\), the spaces
\[
                      U\cap A^{-1}R,\qquad R+A U
\]
are admissible for \(V_{j+1}\).
For the first space, choose basis matrices \(B,C\) of \(U,R\) and take a kernel basis of \([AB,-C]\) by the closure assertion of [C2507](Yin_C_A2507_v1.md#decision-reviewed-simultaneous-pivots).
Project onto the first coordinates and apply \(B\).
Use the resulting spanning columns or a basis sublist.
The second space uses the columns of \(C,AB\).
All finite products of the bounded lists of coefficient spaces used here have finite-dimensional complex span.

Fix an optimal family \(U_i\).
For \(0<t<1\) irrational, at level \(j\) in each ambient space maximize
\[
                 \dim(U_i\cap B)-t\dim B                              \tag{7}
\]
over \(B\) admissible for \(V_j\).
Only finitely many pairs of dimensions occur.
Thus maximizers exist and their dimension is unique at this \(t\).
Its integral in \(t\) from zero to one equals \(\dim U_i\).
Indeed the maximum value is continuous piecewise linear, equals \(\dim U_i\) at zero and zero at one by availability of the whole space and zero, and its derivative is minus the maximizing dimension away from finitely many ties.

Call a space bad at \(j<J\) if its optimum in (7) strictly increases at \(j+1\) for this \(t\).
It is bad at most \((H+1)^2\) times.
For every map joining two good spaces the chosen maximizers \(B_i,B_l\) satisfy \(A B_i\subseteq B_l\).
To prove this, replace them by \(B_i\cap A^{-1}B_l,B_l+A B_i\), available at the next level.
The drop of the first dimension equals the rise of the second, by taking the image modulo \(B_l\).
The drop of the first intersection dimension in (7) is at most the rise of the second intersection dimension, since \(A U_i\subseteq U_l\).
Thus the sum of the two scores cannot decrease.
Neither score can increase by goodness, so both new dimensions agree with the old by irrationality.
This proves the inclusion.

Set bad input spaces to zero and bad output spaces to the whole space, preserving all inclusions.
This costs at most \(H\) per bad space.
Averaging over the first \(J\) levels and integrating the dimensions in \(t\) gives the promised bound when \(H(H+1)^2/J\le\epsilon\).
Only finitely many scores and dimensions per space are compared in this integration.
All new spaces are admissible for \(V_J\).

### Counting the selected coordinates

With site degree bounded by \(d\), use this argument on the incidences as inputs and on the local stacks as outputs, imposing the inclusion for every individual block from an incidence to a vertex.
For fixed input subspaces the smallest possible output subspaces are exactly the local images in (5).
All dimensions are bounded in terms of \(b,d\) and all map entries belong to a fixed finite-dimensional complex space, regardless of \(\lambda,q\) and the integers in the coefficients.
The number of spaces is at most \((1+2d)\) times the number of sites, since each nonempty member uses an incidence.
Thus a fixed space of allowed basis entries suffices with loss at most \(\delta/2\) per site.
Keep isolated sites separate.

Apply (1) of C2507 to every possible local stack on these admissible input spaces, using the same coordinates at both ends of each incidence.
There are only finitely many test shapes and fixed matrices after ordering the incidences, by the bounds on degrees and sizes and the finite lists of diagonal terms and generators of \(\Lambda\).
Here the varying terms may have factors \(q\) and \(\lambda\).
The [coordinate selection proof](Yin_C_A2507_v1.md#choosing-coordinates-before-the-test) applies unchanged to these two factors together.
Use the scores for the integer \(q\).
Along any sequence of failures the auxiliary valuation has \(v(q)=1\) and \(2v(\lambda)=1\) by \(\lambda^2=q\), so all varying terms again reduce to zero.
The integral normalized bases in the fraction ring then give exactly the same rank inequality.

At a site of positive degree \(d_v\) the constant stack has rank \(d_v n_v-(n_v-r(X_v))\) and uses only \(x\) columns.
Its restriction to the complementary columns has rank at most the number of unselected \(x\) columns.
The output dimension is therefore at least the number of selected \(x\) coordinates there minus \(n_v-r(X_v)\).
At a member the constant stack consists of the \(y\) coordinates, giving at least the number of selected \(y\) coordinates.
Each selected coordinate is counted once.
The restricted objective is at most \(\sum_v(n_v-r(X_v))\).
For an isolated site apply C2507 with full input to get \(r(a_v)\ge r(X_v)\).
Combining with the two error bounds proves (2).

### Deleting the short cycles

The spatial realization follows from [C1128 (1)](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity).
Take one member per edge in the simple graph.
The letters \(u_{vC}u_{wC}^{-1}\), one per edge in a chosen orientation, freely generate since killing the second generator of each pair leaves distinct free generators.
Their joint law is regular.
On the sites outside \(W\) apply [C2506 (2)](Yin_C_A2506_v1.md#decision-reviewed-weighted-edges) to compare the actual rank with this labelled rank.
For affiliated entries, first multiply each scalar row on the left by the inverse of one plus the sum of its entries times their adjoints.
This makes the row bounded by its polar decomposition, with the same effect after labelling, and preserves both ranks and the zero pattern.
The loss in this comparison is at most \(5b(N-|W|)/(L+1)\), giving (3) by (2) and principal compression.
An empty complement is immediate.

If \(r(T)\le\sum_v r(X_v)-\gamma N\) for fixed \(\gamma>0\), take \(\delta,L\) so \(\delta+5b/(L+1)<\gamma/2\).
Then \(b|W|\ge\gamma N/2\).
The union of sites in a maximal disjoint family of cycles of length at most \(2L\) is such a \(W\), giving at least \(\gamma N/(4bL)\) cycles.

For the grouped rectangular case take the finite list of diagonal repetitions of \(X\) and the additive subgroup generated by all entries of the \(A_i\).
The sizes scale by at most the grouping bound.
A deficit proportional to the original number of positions is also proportional to the number of sites, and the two counts differ by at most this fixed factor.
In the complex group ring case take the actual regular closure as in [C2504](Yin_C_A2504_v1.md#decision-reviewed-singular-forest).

## Current assessment

[Selected decision](#decision-reviewed-incidence-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:41 |
| status | open |
| reason | Independent verification is pending for the incidence optimization, uniform approximation of subspaces and rank estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound (2), spatial interpretation, (3), cycle packing and grouped and group applications. |
| argument | [Argument](#argument) | Greatest rank, incidence equations, cost pruning, finite sequence of coefficient spaces, local tests and transfer. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank and incidence maximum (3) over a division ring. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Spatial realization (1) for the free group on incidences. |
| dependency | [C2504](Yin_C_A2504_v1.md#decision-reviewed-singular-forest) | Regular closure for integral group ranks. |
| dependency | [C2506](Yin_C_A2506_v1.md#decision-reviewed-weighted-edges) | Simple graph rank comparison (2) on the principal restriction. |
| dependency | [C2507](Yin_C_A2507_v1.md#decision-reviewed-simultaneous-pivots) | Closure assertion and proof of (1) with the same choices for both positive powers of the modulus. |

### Decision reviewed-incidence-rank

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:45 |
| status | proved |
| reason | I accept the proof because the finite sequence of coefficient spaces controls all incidence inclusions at a single level and the local tests count each chosen coordinate once. The review verifies the pruning estimate and the two powers of the modulus. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound (2), spatial interpretation, (3), cycle packing and grouped and group applications. |
| argument | [Argument](#argument) | Greatest rank, incidence equations, cost pruning, finite sequence of coefficient spaces, local tests and transfer. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank and incidence maximum (3) over a division ring. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Spatial realization (1) for the free group on incidences. |
| dependency | [C2504](Yin_C_A2504_v1.md#decision-reviewed-singular-forest) | Regular closure for integral group ranks. |
| dependency | [C2506](Yin_C_A2506_v1.md#decision-reviewed-weighted-edges) | Simple graph rank comparison (2) on the principal restriction. |
| dependency | [C2507](Yin_C_A2507_v1.md#decision-reviewed-simultaneous-pivots) | Closure assertion and proof of (1) with the same choices for both positive powers of the modulus. |
| review | [R2481](../audits/reviews/Yin_R_A2481_v1.md#finding) | Independent verification of the full incidence argument, both rank bounds, all applications and the five inputs. |
