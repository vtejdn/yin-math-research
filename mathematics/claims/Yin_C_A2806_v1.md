---
author: Yin
---

# Uniform bounds on powers in the triangle groups of the arithmetic circuits

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), an entry on an assigned position can have exponentially many terms after signed additions.
We count the ones on a cyclic coset using the lengths of the original labels.
The group, number of triangles and incidence degrees may vary.

## Statement

Take a group \(H\) from [C787 (2)](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) on a connected finite triangle complex of the indicated three types.
Thus in the links at vertices of the first type require simple bipartite graphs, and at the other types simple bipartite graphs of girth at least eight.
Use all the oriented edge generators, with no spanning tree relations, and the central generator \(\zeta\).
Suppose the absolute values of the integral face weights are at most \(B\ge1\).
Choose a spanning tree of radius at most \(R\) from a given vertex.
Use word length \(|\cdot|\) on all those generators and their inverses.

With an absolute constant \(C\), for \(1\ne u\in H\), \(n\in\mathbb Z\), \(L\ge0\), one has
\[
 |u^n|\le L\quad\Longrightarrow\quad
 \begin{cases}
    |n|\le C(1+R)L & u\notin\langle\zeta\rangle,\\
    |n|\le C B(1+R)^2(1+L)^2 & u\in\langle\zeta\rangle .
 \end{cases}                                                            \tag{1}
\]
In particular the [equal-weight data groups of C2801](Yin_C_A2801_v1.md#costs-and-the-final-columns) have \(B=1\) and admit \(R=2\) at every scale.

Let \(G\) be any overgroup of \(H\), \(z\in G\) of infinite order, \(y,s,w\in G\), and \(S\subseteq H\) contained in a word ball of radius \(L\) about the identity.
Then
\[
         \#\{m\in\mathbb Z:y^{-1} z^m s\in wS\}
                         \le C B(1+R)^2(1+L)^2 .                       \tag{2}
\]
There is no bound required on the gaps between these integers or on the number of terms in \(S\).

## Argument

### Lengths in the fundamental group

Use the piecewise Euclidean metric of C787 with right isosceles triangles and the subdivision by chains of faces.
Give any separate edges length one.
The universal cover of the complex with this metric is \(\mathrm{CAT}(0)\) by the link calculation and theorem checked there.
The finitely many shapes of the subdivided simplices are absolute.
In this cover the piecewise affine coordinate function of each vertex, equal to one there and zero at all other vertices, is Lipschitz with a common constant \(C_1\ge1\).
Indeed the slopes are bounded uniformly on the fixed shapes, and summing along broken segments gives this bound for the length metric.

Every nontrivial deck transformation \(g\) displaces every point by at least \(c_1=1/(4C_1)\).
At a point choose a vertex with coordinate at least \(1/3\).
If the point moved less than \(c_1\), the coordinate of this same vertex would be positive at the image point, as would the coordinate of the image vertex.
Both would therefore occur in a single subdivided simplex.
They have the same type, namely the dimension of their original face in the subdivision, so they agree.
Fixing a vertex forces a deck transformation to be trivial.

If \(M\) is the midpoint of \(x,gx\), then \(d(M,gM)\le d(x,g^2 x)/2\) by triangle comparison at the common endpoint \(gx\).
Taking the infimum and iterating with successive squares gives
\[
                       c_1\le 2^{-k} d(x,g^{2^k}x).
\]
For \(n>0\) write \(2^k=q n+r\), \(0\le r<n\).
The right side is at most \(2^{-k}(q\,d(x,g^n x)+r\,d(x,gx))\).
Taking the limit proves \(d(x,g^n x)\ge c_1 n\), also with \(|n|\) for negative \(n\) by inversion.

By the path change of generators in C787, killing the central generator gives the free product of the fundamental group and a free group on the nontrivial tree paths to the vertices.
Each original edge is a product of at most two such free letters and one element given by a based edge loop of at most \(2R+1\) edges.
In particular its free product syllable length is at most three.
If the image of \(u\) is conjugate to a cyclically reduced word of at least two syllables, the syllable length of its \(n\)-th power is at least \(2|n|\).
Indeed powers of the cyclically reduced word concatenate without cancellation, and conjugation by a fixed word changes lengths by at most twice its length.
Apply this to arbitrarily high powers of the \(n\)-th power and use subadditivity to remove that fixed error.
Hence \(2|n|\le3L\).
For an element conjugate into one factor project onto that factor.
In the free factor the length of a power is at least the absolute exponent for a nonidentity free word, while the projected length is at most \(2L\).
In the fundamental group the image moves a chosen lift of the base vertex by at most \(\sqrt2(2R+1)L\) for the given power.
Apply the displacement bound above.
These cases exhaust the nontrivial images, since one can shorten by conjugation whenever the two end syllables of a reduced word of length at least two lie in the same factor.
This proves the first case of (1).

### Bounding the correction in the central extension

Suppose \(u=\zeta^b,\ b\ne0\).
Take a word of length at most \(L\) representing \(u^n\).
After the same change of generators in the extension, send the free tree path letters to the identity.
Use the quotient in the [proof of C787 (2)](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) on based loops and the central generator.
The projected based edge loop lifts closed in the cover.
Then \(bn\) is the explicit exponent of \(\zeta\) in the word, of absolute value at most \(L\), plus the value of the face weights on the unique signed integral filling of this loop in the cover.
Indeed that value is precisely the homomorphism \(\theta\) used in that quotient.

There are at most \(N\le 2(2R+1)L\) subdivided edges, writing \(N\) for the actual number in the path.
If \(N=0\) the filling is zero.
Otherwise parameterize the path \(\gamma(s)\), \(0\le s\le1\), using time \(1/N\) and constant speed on each subdivided edge.
In the parameter square take the point \(F(s,t)\) at fraction \(t\) of the geodesic from the base lift to \(\gamma(s)\).
Triangle comparison bounds distances for fixed \(t\) by \(t\,d(\gamma(s),\gamma(s'))\).
For fixed \(s\) the speed in \(t\) is at most \(\sqrt2 N\).
Triangulate the square uniformly with \(K N\) subdivisions in each direction and one diagonal per small square, with \(K\) an absolute positive integer.
The oscillation of \(F\) on each small triangle is at most \(2\sqrt2/K\).

At each mesh vertex choose a cover vertex with largest coordinate at its image under \(F\).
Take \(K>6\sqrt2 C_1\).
On one mesh triangle all three chosen vertices have positive coordinates at the image of any corner, hence belong to a common simplex.
These choices give a simplicial map allowing degeneracies.
Three boundary sides are constant, and along each subdivided edge of the path the choices are among its endpoints and agree with the endpoints there.
Thus the oriented boundary chain is precisely the subdivided loop after choosing the orientation of the square.
The sum of the signed image triangles has total absolute coefficient sum at most \(2(K N)^2\).
Inside each original triangle all six coefficients in consistent orientations coincide by cancellation across the internal edges, since the boundary is on the old edges.
It follows that the filling gives an integral chain of old triangles with the given old boundary and at most the same total absolute coefficient sum.
By uniqueness it computes \(\theta\).
This gives \(|n|\le |bn|\le L+2B(KN)^2\) as required.

In [the construction used for C2801](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms), each original apex has a point edge to every tip and the auxiliary apex, if present, is adjacent to a tip.
Thus from one original apex every vertex is within two edges.
The weights have absolute value at most one.

### Counting a cyclic section in any larger group

Fix one exponent \(m_0\) in (2), if it exists.
For any other exponent \(m\) in that set, taking the ratio on the left by the inverse of the first element gives
\[
           s^{-1} z^{m-m_0}s\in H\cap s^{-1}\langle z\rangle s,
                    \qquad |s^{-1} z^{m-m_0}s|\le2L .
\]
If the intersection is trivial there is only one possible exponent.
Otherwise choose a generator \(u\) of the intersection.
The displayed elements are distinct powers of \(u\) for distinct \(m\).
Both bounds of (1) give (2) after increasing the absolute constant.

## Current assessment

[Selected decision](#decision-reviewed-uniform-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform power and cyclic section bounds, including the arithmetic groups at every scale. |
| argument | [Argument](#argument) | Deck transformations, free products, the signed filling on a uniform mesh, and comparison inside a coset. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Metric and universal cover, change of generators and signed filling formula for the extension in (2). |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Use of the same triangle construction for the prescribed weights. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Incidence of the apices, the tips and the extra edges, and the face weights. |

### Decision reviewed-uniform-powers

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:18 |
| status | proved |
| reason | I accept (1) and (2) and the application. The explicit constants in R2795 confirm uniformity for unbounded degrees. I also checked the item outside the supplied extracts. In [C1108 (7)](Yin_C_A1108_v1.md#triangles-and-interpolation) the exponent \(\delta_z\) is the indicator of the original grid, so the weights are zero or minus one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform power and cyclic section bounds, including the arithmetic groups at every scale. |
| argument | [Argument](#argument) | Deck transformations, free products, the signed filling on a uniform mesh, and comparison inside a coset. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Metric and universal cover, change of generators and signed filling formula for the extension in (2). |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Use of the same triangle construction for the prescribed weights. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Incidence of the apices, the tips and the extra edges, and the face weights. |
| review | [R2795](../audits/reviews/Yin_R_A2795_v1.md#finding) | Independent review of both estimates and the spanning tree radius. The weight specialization required the additional direct inspection recorded here. |
