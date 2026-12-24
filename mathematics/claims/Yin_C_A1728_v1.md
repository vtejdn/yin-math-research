---
author: Yin
---
# Three terms detected by motions in dimension three

An infinite group of Euclidean motions with finite irreducible linear part gives a finite test for three marked terms.
Apart from eight explicit lines of scores, one can retain only isolated matched edges and cycles with nonidentity returns.
The test includes reflections and nondiscrete translation subgroups.

I obtained the result for Yin on 24 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [J16](../computations/programs/Yin_J_A0016/readme.md) and the cover method of [C1501](Yin_C_A1501_v1.md#characters-and-permutation-orbits).

## Statement

Let \(Q=\langle x,y\rangle\) be torsion-free with \(1,x,y\) distinct.
Suppose \(Q\) acts by Euclidean motions
\[
                        t\longmapsto P_g t+c_g
\]
on \(\mathbb R^3\) with infinite image and finite irreducible linear image \(P(Q)\).
In particular \(c_{gh}=c_g+P_gc_h\).
Use \(A,B,C\) as labels for \(1,x,y\).
We allow right translation of all three labels by the inverse of one and reordering so the first is again the identity.

We have at least one of the following outcomes.

1. On a finite transitive \(Q\)-set with stabilizer \(H\), choose representatives \(z_i\) for the sheets \(i\in Q/H\).
   There are a homomorphism \(\chi:H\to\mathbb R\) and real row and column constants \(p_j,b_i\) with
   \[
                    \chi(z_{g i}^{-1}g z_i)+p_{g i}-b_i\le0
                              \qquad(g=1,x,y).
   \]
   The equality graph, with edges from column \(i\) to row \(g i\), covers all vertices by disjoint single edges and cycles.
   Every cycle has nonidentity return in \(Q\), multiplying the labels on forward steps and their inverses on backward steps successively on the left.
2. There are unit vectors \(t_i\) on \(m\) axes as specified below, with \(t_{i+m}=-t_i\) for \(0\le i<m\).
   The action permutes these vectors by \(P_g t_i=t_{g i}\).
   The permutations \(X,Y\) for \(x,y\) and the scores
   \[
                         w_g(i)=\langle c_g,t_{g i}\rangle
   \]
   have one of the forms in the table.
   The score pair \(w_x,w_y\) is the displayed pair times a common nonzero real scalar, up to adding a gradient \(u_{g i}-u_i\).
   Display only the images of \(0,\ldots,m-1\) and the first \(m\) scores.
   A permutation commutes with the antipodal map and the displayed score representatives change sign at antipodes.

For \(m=3\) take the three coordinate axes in a suitable orthonormal basis.
For \(m=6\) the Gram matrix on the first six vectors is \(I+S/\sqrt5\), where \(S\) has zero diagonal, off-diagonal entries \(+1\) incident to index zero or on the cycle \(1,2,3,4,5,1\), and \(-1\) elsewhere off the diagonal.
Write \(h=\sqrt5-1\).
The row names give the model and the zero-based marking number in J16.

| Row | \(m\) | \(X\) | \(Y\) | \(w_x\) | \(w_y\) |
| --- | --- | --- | --- | --- | --- |
| B5 | 3 | \(0,2,4\) | \(1,0,5\) | \(0,1,0\) | \(0,0,0\) |
| B6 | 3 | \(0,2,4\) | \(1,3,2\) | \(1,2,0\) | \(0,0,1\) |
| B8 | 3 | \(3,2,1\) | \(1,3,5\) | \(1,0,0\) | \(0,0,0\) |
| B10a | 3 | \(1,2,0\) | \(2,0,4\) | \(1,-1,0\) | \(0,0,0\) |
| B10b | 3 | \(1,2,0\) | \(2,0,4\) | \(0,1,-1\) | \(0,0,0\) |
| H7 | 6 | \(6,7,11,10,9,8\) | \(7,8,6,11,3,4\) | \(h,-h,0,2,2,0\) | \(0\) |
| H9 | 6 | \(6,7,11,10,9,8\) | \(7,3,4,8,6,11\) | \(h,-h,0,2,2,0\) | \(0\) |
| H10 | 6 | \(6,7,11,10,9,8\) | \(2,10,1,0,3,11\) | \(h,-h,0,2,2,0\) | \(0\) |

In the first outcome the two unique product conclusions and the homogeneous block bounds of [C1501](Yin_C_A1501_v1.md#statement) hold.
In particular any sum of three nonzero scalar multiples of the labels acts injectively on \(\ell^2(Q)\), and its ordinary logarithmic determinant is at least the logarithm of the smallest coefficient modulus.
The table makes no assertion of failure.

## Argument

### Axes of the finite image

Pass from the linear image to \(D=\{\det(P_g)P_g:g\in Q\}\le SO(3)\).
This preserves invariant subspaces.
Let \(N=|D|\) and consider the unit vectors fixed by nonidentity rotations in \(D\).
Each nonidentity rotation fixes two such poles and each pole stabilizer is cyclic, acting on its perpendicular plane.
If \(d_j\) are the stabilizer orders by orbit, counting the pairs of a pole and a nonidentity rotation fixing it gives
\[
                      \sum_j(1-1/d_j)=2-2/N.
\]
There are at most three orbits.
A single orbit is impossible, and two would both have size one by the equality, contradicting irreducibility.
Sorting the three orders gives \(2,2,r\) or \(2,3,r\) with \(r=3,4,5\), since their reciprocals sum to more than one.
In the first case \(N=2r\) and the orbit of size two preserves a line, by the difference of the two vectors.
Thus \(N=12,24,60\), respectively.

For \(N=12,24,60\) take the orbit of stabilizer order \(2,4,5\), respectively.
It is unique for that order and is closed under negation, so also invariant under \(P(Q)\).
It gives \(m=3,3,6\) antipodal pairs.
Choose one unit vector on each axis.
The sum of their rank-one orthogonal projections commutes with \(D\), so its eigenspaces give that the sum equals \((m/3)I\).
For \(m=3\) this gives orthogonality.
For \(m=6\) a stabilizer of order five permutes the five other axes transitively, since its generator has no other invariant line.
Thus the squared inner products on different axes equal \(1/5\) by evaluating the sum of projections.
Orient so the first vector has all five inner products positive.
The Gram matrix \(G\) satisfies \(G^2=2G\), hence \(S=\sqrt5(G-I)\) satisfies \(S^2=5I\).
The entries in row zero of this last equality force exactly two positive neighbors of each vertex among the last five.
That graph must be a five-cycle, as claimed.

The permutation representation on all the vectors is faithful on the linear image since the axes span.
Its order modulo simultaneous negation is \(N\), by the kernel of \(P\mapsto\det(P)P\).

### Score space

Write \(V\) for the space of lists \((\langle b,t_i\rangle)_i\) with \(b\in\mathbb R^3\).
It has dimension three.
Both generator scores are in \(V\) by orthogonality.
The lists obey
\[
                        w_{g k}(i)=w_g(k i)+w_k(i).
\]
Gradients of lists in \(V\) form a three-dimensional subspace of \(V^2\), because the common fixed space is zero.
The score pair cannot be a gradient.
Otherwise the cocycle identity would make all scores zero on the kernel of \(P\), hence all translations there zero, giving a finite image.
Right normalization still gives generators since the original labels include the identity, so the argument applies in every normalization.

For a vector \(z\in\mathbb Z^{2m}\) use its orbit with \((g z)_{g i}=z_i\).
At a site \(s\) in the orbit give the edge \(g\) the score
\[
                       W_g(s)=\sum_i s_i w_g(i).
\]
The cocycle identity holds on this orbit.
By [the orbit construction in C1501](Yin_C_A1501_v1.md#characters-and-permutation-orbits), restricting to a stabilizer gives a character whose cover scores differ by a gradient.
A gradient on the initial lists also induces a gradient here.
All gradients sum to zero on a perfect matching.
By [C1496](Yin_C_A1496_v1.md#inducing-the-matrix-and-selecting-edges), row and column constants can realize the union of all maximum score perfect matchings as the equality graph.
These arguments need only the cocycle identity on the initial lists, even if those sites form several orbits.

### Exact assignment calculation

Here are the scope, method and results of [J16](../computations/programs/Yin_J_A0016/readme.md).
Use [solid.py](../computations/programs/Yin_J_A0016/solid.py) with the explicit [J15](../computations/programs/Yin_J_A0015/readme.md) input.
For \(m=3\) take all signed permutations of the three axes.
For \(m=6\) take all signed permutations preserving \(S\).
They form groups of orders 48 and 120 by enumeration.
Every such permutation preserves the Gram matrix and hence comes from an orthogonal transformation.
For ordered pairs, mark off simultaneous conjugates of all six right normalizations and check that all pairs have been marked.
Keep the representatives with the required order \(N\) modulo simultaneous negation.
If the linear image has order \(M\), the counts are as follows.

| \(m\) | \((N,M)\) and number of pairs after reduction |
| --- | --- |
| 3 | \((12,12)\) gives 2, \((12,24)\) gives 3, \((24,24)\) gives 4, \((24,48)\) gives 3 |
| 6 | \((60,60)\) gives 10, \((60,120)\) gives 22 |

To span \(V\) use the rows of \(I\) or \(\sqrt5 I+S\), respectively, extended by their negatives.
In the pair space take the gradients first, then scan the same spanning lists separately in the two coordinates and retain those that increase rank.
Elimination checks the gradient rank three and obtains three further basis vectors in each case.
Their linear combinations give the representative pairs modulo gradients with parameter \(v\in\mathbb R^3\setminus\{0\}\).
All coefficients are in \(\mathbb Z[\sqrt5]\).
Elimination and ray normalization may multiply a list by a common nonzero factor, always positive for rays.
For instance to rationalize the first nonzero coordinate one multiplies by its conjugate or its negative, whichever is positive.
All order comparisons are exact by signs and comparison of integer squares.

Use the following seeds in order, padding with zeros to \(2m\) entries.

* For \(m=3\) use \((1),(1,1,1),(-1,-1,-1),(1,1),(2,1),(1,2,4)\).
* For \(m=6\) use \((1),(1,1,1),(1,1),(1,2),(2,2,1),(1,-1,2),(1,3,5,7)\).

Cover the parameter space by the relatively open signed coordinate orthants of all positive dimensions.
Throughout the calculation a cone means strictly positive combinations of its listed independent rays.
On a given orbit, use a maximizing matching at the sum of those rays.
If the matching is optimal at each ray, a competing matching ties anywhere inside exactly when it ties at every ray.
Thus the optimal union is constant there.
Otherwise the difference from a better matching at a ray takes both signs on the rays, since the current matching maximizes at the sum.
Split by that difference.
For two opposite signs replace the two rays by the ray of equality in their span inside their sector, retaining neither or one of the old two in the three respective cones.
The two-coordinate ratio partitions the original cone by these choices.
Continue this split until no mixed signs remain, then retest the new cones.
In particular the calculation includes lower-dimensional ties.

Use the [assignment and cycle tests of J15](../computations/programs/Yin_J_A0015/lifts.py).
The primal and dual checks verify optimality in the ordered ring here just as for integer scores.
Contract the matched edges and keep tight alternative arrows lying on directed cycles by reachability.
These are exactly the additional edges of the optimal union by alternating exchange.
Accept if the remaining arrows form vertex-disjoint cycles and each return word, omitting identity letters, is a positive power of a word acting nontrivially on the original \(2m\) vertices.
The test includes power one.
Such a return is nonidentity in \(Q\) by torsion-freeness.
If the test fails, try the next orbit.

In the two models the calculation certifies 1400 and 47736 cones this way.
All remaining cones are rays, numbering 10 and 18.
On each remaining ray in the second model scale the representative to the actual ray vector in the program, so all scores lie in \(\mathbb Z[\sqrt5]\).
Since these lists differ from scaled cocycle scores by gradients, the lists on all words still satisfy the cocycle identity and respect every relation of \(Q\).
Taking the rational coordinate \(a+b\sqrt5\mapsto a\) therefore gives another admissible system of lists.
Test the orbits of \((1)\) and \((1,2,4,8,-2,6)\) with these new scores.
This certifies 12 of the 18 rays.
The resulting exceptions in both models give precisely the two signs of the rows of the statement after expansion in the chosen bases.
The calculation checks the sets of remaining directions explicitly.
This proves the alternatives.

Finally, the first outcome gives the assertions for products and homogeneous blocks by [the selection proof in C1501](Yin_C_A1501_v1.md#consequences-of-the-selection).
That proof applies to any finite index, and right normalization preserves these conclusions as explained there.

## Current assessment

[Selected decision](#decision-reviewed-solid-motions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:44 |
| status | open |
| reason | The solid models and the exact assignment calculation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite irreducible linear image, the eight lines of exceptional scores and the consequences of a successful selection. |
| argument | [Argument](#argument) | Axes by pole counting, cocycle scores, exact covering of parameter space and a rational coordinate on exceptional rays. |
| dependency | [C1501](Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Orbit characters, right normalization, unique products and homogeneous block bounds given a selection, without a degree restriction on that selection. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Realizing the optimal union by levels. |
| dependency | [J16](../computations/programs/Yin_J_A0016/readme.md) | Full two-model calculation with [solid.py](../computations/programs/Yin_J_A0016/solid.py) and the [J15](../computations/programs/Yin_J_A0015/readme.md) support files. |

### Decision reviewed-solid-motions

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:50 |
| status | proved |
| reason | I accept the proof. The two Gram models include orientation reversing symmetries and the exact tests cover all parameter directions, with the remaining eight lines stated separately. The [proof of Etingof, Theorem 10.2, Lecture 5, p. 22](../literature/pdf/Eti09.pdf#page=22) gives the classical pole count and stabilizer triples for a nontrivial finite rotation group. This supplies attribution for the self-contained count above. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite irreducible linear image, the eight lines of exceptional scores and the consequences of a successful selection. |
| argument | [Argument](#argument) | Axes by pole counting, cocycle scores, exact covering of parameter space and a rational coordinate on exceptional rays. |
| dependency | [C1501](Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Orbit characters, right normalization, unique products and homogeneous block bounds given a selection, without a degree restriction on that selection. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Realizing the optimal union by levels. |
| dependency | [J16](../computations/programs/Yin_J_A0016/readme.md) | Full two-model calculation with [solid.py](../computations/programs/Yin_J_A0016/solid.py) and the [J15](../computations/programs/Yin_J_A0015/readme.md) support files. |
| review | [R1688](../audits/reviews/Yin_R_A1688_v1.md#finding) | Isolated inspection of both alternatives, the cited selection interfaces and the full exact computation, including an independent check of the marking and return tests. |
