---
author: Yin
---
# Finite parts of a square complex and sharp complex rank denominators

## Finding

At 2026-12-21T22:13 UTC I independently checked the full statement and argument of [C1167 v1](../../claims/Yin_C_A1167_v1.md#statement) for Yin, Git content hash `b3e9c15b5c1865e3e7cebad6bf3aec5b8849765d`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and scope without development dialogue or author defenses.
I formed my initial findings from the mathematics and source passages before consulting assessments or prior project reviews.
I find all three parts and the branched cover applications proved under the stated hypotheses.
This finding concerns the Claim alone.

### Lifts and planes

Leary's Theorems C.4 and A.7 allow the fillings in the CW topology even at vertices of infinite valence.
One point from each of infinitely many distinct open cells would give a closed discrete subset of a compact disk image, since every subset of these points meets each closed cell in a finite set.
Thus finitely many closed cells suffice.
For any vertex in the union of translates, the elements moving a given vertex of \(B\) there form at most one coset of a finite stabilizer.
This gives local finiteness, and the chosen paths give connectivity, including the case of the single vertex for an empty tuple.
In dimension at most two, deletion of link edges cannot create a triangle or leave a higher clique unfilled.
The universal cover is therefore \(\mathrm{CAT}(0)\).
The interpolation used to prove properness has each partial derivative bounded by one on a square, so the claimed bound on combinatorial distance holds throughout a metric ball.

Lifts of the translated letter paths concatenate with precisely the successive chosen automorphisms, including the inverse letters.
For the short relations the resulting lift closes because the filling lies in \(C\).
A deck transformation fixing its starting point is trivial.
Projection detects every nonrelation.
The deck group is transitive on each fiber, and finite vertex stabilizers upstairs and local finiteness give a proper action with compact quotient.
A finite subgroup fixes a point by Theorem B.11, so projection is injective on that subgroup even with a kernel in the original action.

An isometrically embedded plane is closed and its intersection with each open square is relatively open by local Euclidean rigidity.
A small disk cannot lie in the locally finite union of edges, so the plane consists of whole closed squares.
At each vertex of the plane the incident squares in it give four quadrants with disjoint interiors and total angle \(2\pi\).
Their link circle stays simple under the covering and subcomplex maps.
Any shorter path between opposite directions would give two distinct simple paths of total length less than \(2\pi\), contradicting the girth bound.
The same test works for the two distinct pages at an edge.
The capped link distance is 1-Lipschitz on each sector's arc, so the radial map preserves the two opposite rays without increasing lengths.
This certifies local minimality across each joint.
The comparison triangle argument promotes this to global minimality for every straight segment.
Thus a plane upstairs would give a plane in finitely many \(H\)-orbits of cubes, including when the inclusion of the subcomplex itself fails to be locally isometric.

The Flat Plane Theorem applies upstairs, where properness and cocompactness have both been proved.
I checked Löh's two corollaries and [Theorem 7.2.10](../../literature/pdf/Loh17--author.pdf#page=225) for the passage to geodesic Cayley graphs.
Covering all finite presentation relators gives a section, and the two word metric bounds follow from the section and its left inverse.
The quasi-isometric embedding therefore gives hyperbolicity of the retract.

### Finite quotients and products

The pendant edges carry a faithful permutation action and only finitely many meet any given vertex.
They add one orbit and isolated link vertices.
Agol's linearity corollary applies in the non-elementary case, with finite generation for Malcev's theorem already established.
The cyclic core argument supplies residual finiteness for the infinite elementary case, and the finite case is immediate.
The kernel separating the nonidentity elements in representative cube stabilizers is normal, so it avoids their conjugates as well.
This rules out point stabilizers even at inverted cubes.
Agol's Theorem 1.1 now yields a free special action of a finite-index subgroup and a compact special quotient with the asserted fundamental group.

For products, clique subtori correspond under the graph join and the local isometries remain local isometries with the product metrics.
The projections of a finite subgroup are finite, so coordinatewise injectivity there gives injectivity on the subgroup.
Equality of short words is likewise coordinatewise.
The lifted tuple can generate a proper subgroup of the product.
Relations of length at most three suffice for multiplication on the chosen finite set, and residual finiteness separates all its distinct lifts simultaneously.

### Determinants, ranks and the examples

The local embeddings preserve the identity, inverses and all partial products in the chosen balls.
This gives eventual equality of each fixed Gram moment with a common norm bound and total mass \(k\).
In a finite model the nonzero Gram eigenvalues have positive integral product, including the empty product.
Taking singular values and the group trace divides its logarithm by twice the group order.
The omitted-zero logarithm truncated below is bounded and upper semicontinuous on the common interval.
The upper limit inequality gives a nonnegative integral for every truncation in the limit, and monotone convergence after subtraction from a common upper bound removes the truncation.

I checked the marked convergence argument against [R418](Yin_R_A0418_v1.md#finding), the power comparison against [R862](Yin_R_A0862_v1.md#finding) and the stabilizer calculation against [R1116](Yin_R_A1116_v1.md#finding).
Restoring the initial selectors and omitting the subsequent decisions reproduced the recorded hashes for C476 and C1165.
I used those reviews at the indicated applications without repeating all underlying proofs.
The marked groups in C476 are the subgroups generated by the tuples and have common determinant constant zero.
Right cosets give copies of each convolution operator, with the identity vector in the original subgroup copy.
Thus convergence holds in the ambient groups for each fixed complex test.

Schreve gives the integral kernel lattice on every power of the virtually compact special product.
Padding changes the kernel trace by the number of added columns, and subtraction from the input width gives the rank lattice.
Projection to the factors bounds the least common multiple on a product from above, and products of finite subgroups attain each required prime exponent.
Thus C905 applies on all powers of each \(P_R\) with its own least common multiple, which divides \(d\).
Convergence in \(d^{-1}\mathbb Z\) implies eventual equality for each fixed test.
Applying the same result to \(G^j\) gives the common denominator \(d^j\), and the traces of finite subgroup averages force every common denominator to be divisible by \(d^j\).
The resulting finite growth rate \(B(G)=d\) yields semisimplicity and equality of the two actual closures by C905.

In KV23 the proof of Lemma 4.1 gives hyperbolicity of the completed square complex itself.
The link monodromy factors through the cyclic group of order \(p\), and Lemma 4.2 detects a nontrivial generator at each branch vertex.
Together with the finite subgroup fixed point property this gives least common multiple \(p\) for nonempty \(W\) and one for empty \(W\).
Restriction preserves the geometric hypotheses, with the denominator recomputed in each subgroup.
The conclusion includes \(p=2\) for finite group-ring matrices and makes no assertion for general decaying entries.
I checked the external statements and their applicability in the cited editions, including the indicated steps in KV23, without a full audit of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1167_v1.md#statement) | All three parts, retracts, subgroups, products, exact denominators, closures and branched covers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1167_v1.md#argument) | Whole proof from the finite fillings and exclusion of planes through finite quotients, marked limits and all powers. |
| [Finding](#finding) | [Lea13](../../literature/pdf/Lea13--arxiv-v3.pdf#page=25) | Theorems A.7, B.11 and C.4 on pp. 25, 29 and 31 for topology, fixed points and cubical structure. |
| [Finding](#finding) | [Lea13 link criterion](../literature/Lea13/Yin_U001.md#lea13-u001) | Theorems B.8 and C.9 and the universal covering metric on pp. 28 and 33. |
| [Finding](#finding) | [BH99](../../literature/pdf/BH99.pdf#page=423) | III.H.1.5 on the proper cocompact universal cover. |
| [Finding](#finding) | [Loh17](../../literature/pdf/Loh17--author.pdf#page=147) | Corollaries 5.4.2 and 7.2.13 for the orbit map and the section into a hyperbolic group. |
| [Finding](#finding) | [Ago13](../../literature/pdf/Ago13--arxiv.pdf#page=1) | Theorem 1.1 for the free action and Corollary 1.2 for non-elementary groups. |
| [Finding](#finding) | [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) | Malcev's theorem for finitely generated linear groups, v1, p. 1. |
| [Finding](#finding) | [HW12](../../literature/pdf/HW12.pdf#page=6) | Definitions 2.3 and 2.4 for compact special products via graph joins. |
| [Finding](#finding) | [Sch14b](../../literature/pdf/Sch14b--arxiv-v2.pdf#page=2) | Theorem 1.2 and the integral kernel trace convention on p. 1, applied on every power. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 3 for fixed rectangular complex word matrices with common determinant constant zero. |
| [Finding](#finding) | [C905](../../claims/Yin_C_A0905_v1.md#decision-reviewed-power-growth) | Integral tests on all powers, complex rank lattice, finite growth and equality of the actual closures. |
| [Finding](#finding) | [KV23](../../literature/pdf/KV23.pdf#page=5) | Section 4, pp. 105–107, completed complex, hyperbolicity in Lemma 4.1 and the loop of Lemma 4.2. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Vertex stabilizers, finite subgroup orders and the empty branch set. |
