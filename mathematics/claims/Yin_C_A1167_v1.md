---
author: Yin
---
# Sharp complex rank denominators from finite parts of a square complex

Finite subcomplexes of a nonpositively curved square complex still have nonpositive curvature.
This allows one to keep a finite set of relations of a group action while replacing the acting group by a hyperbolic group with a compact quotient.
The replacement comes with a map to the original group that is injective on each finite subgroup.
This last property controls the denominator even at the prime two.

I developed this construction as a delegated researcher for Yin on 21 December 2026 UTC, in discussion with the main researcher.
The question came from the [branched covers in C1165](Yin_C_A1165_v1.md#branched-covers) for [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The argument uses the [marked convergence of complex ranks](Yin_C_A0476_v1.md#statement) and the [comparison of coefficient fields on powers](Yin_C_A0905_v1.md#bounded-torsion-and-the-regular-ring).
It applies to finite group-ring matrices.

## Statement

Let \(H\) be a discrete group acting by cubical automorphisms on a nonempty \(\mathrm{CAT}(0)\) cube complex \(Y\) of dimension at most two.
Use unit Euclidean cubes with the induced length metric.
Assume that vertex stabilizers are finite and that

\[
 \text{no isometric copy of }\mathbb R^2\text{ in }Y
 \text{ is contained in finitely many } H\text{-orbits of closed cubes}.       \tag{1}
\]

In particular (1) holds if \(Y\) is Gromov hyperbolic.
There is no bound on vertex valence, no requirement that the action be free and no compactness condition on the quotient.
All the hypotheses pass to every subgroup of \(H\).

1. For a finite tuple \(h\) in \(H\) put \(J=\langle h\rangle\).
   For every positive integer \(R\) there is a word-hyperbolic group \(P_R\) acting properly and cocompactly on a \(\mathrm{CAT}(0)\) cube complex of dimension at most two, a surjection \(f_R:P_R\rightarrow J\) injective on each finite subgroup and a tuple \(u_R\) above \(h\) satisfying
   \[
        w(u_R)=1\quad\Longleftrightarrow\quad w(h)=1
        \qquad(|w|\le R).                                            \tag{2}
   \]
   Here words use the tuple and its inverses.
   The group \(P_R\) is residually finite and virtually the fundamental group of a compact special cube complex.
   The tuple need only generate a subgroup of \(P_R\).
   In particular every finitely presented subgroup of \(H\) is a retract of such a \(P_R\) up to isomorphism, and is word-hyperbolic.

2. Let \(G\) be a finite direct product of groups satisfying the hypotheses, including a single such group.
   Then \(G\) is locally embeddable into finite groups.
   Thus for every finite subset there is an injective map to a finite group preserving products whenever both factors and the product lie in the subset.
   The omitted-zero logarithmic determinant satisfies
   \[
                \mathcal P_G(A)\ge 0
            \qquad(A\in M_k(\mathbb ZG),\quad k\ge1).                 \tag{3}
   \]
   For any fixed tuple in \(G\), take the product of the constructions in part 1 on its coordinate tuples and use the tuple of corresponding lifts.
   The ranks of each fixed complex word matrix on these lifted tuples converge to its rank on the original tuple.

3. Suppose in addition that \(d=\ell(G)\) is finite, where \(\ell\) is the least common multiple of the orders of all finite subgroups.
   For every \(j\ge1\) and every finite rectangular matrix \(A\) over \(\mathbb C[G^j]\),
   \[
                         d^j\operatorname{rk}_{G^j}(A)\in\mathbb Z .   \tag{4}
   \]
   This denominator is the least possible common one at each power.
   The converging ranks of part 2 are eventually equal to the original rank for each fixed test.
   On each power the actual star-regular closure of the complex group ring inside the affiliated algebra is semisimple Artinian and equals the actual division closure.

Use left convolution and the group trace summed on matrix diagonals.
Rank means the trace of the range projection.
For (3) integrate the logarithm on the positive singular values only, with this trace, as in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For the closures use the rings of [C905](Yin_C_A0905_v1.md#bounded-torsion-and-the-regular-ring).

For example, the groups \(H_W\) of [Kropholler and Vankov](../audits/literature/KV23/readme.md#yin) with nonempty \(W\) have sharp denominator \(p^j\) on their \(j\)-th powers, including \(p=2\).
Every subgroup satisfies (3) and (4) with its own least common multiple, as do finite products of such subgroups.
The statements concern ordinary group rings and impose no conclusion on arbitrary matrices of exponentially decaying functions.

## Argument

### Passing to a group of lifts

Choose a vertex \(o\) in \(Y\) and edge paths \(\gamma_a\) from \(o\) to \(h_a o\) for the entries of the tuple.
Use the reverse of \(h_a^{-1}\gamma_a\) for the inverse letter.
Concatenating the paths translated by the preceding partial products gives a path \(\gamma_w\) from \(o\) to \(w(h)o\).
For each word of length at most \(R\) that represents the identity, include a filling disk of its loop in \(Y\).

These finitely many paths and disks can be taken in a finite connected subcomplex \(B\).
Indeed \(Y\) is cubical by [Leary, Theorem C.4](../literature/pdf/Lea13--arxiv-v3.pdf#page=31), so [Theorem A.7](../literature/pdf/Lea13--arxiv-v3.pdf#page=25) identifies its CW and metric homotopy types.
Its metric contraction to \(o\) along geodesics gives simple connectivity also in the CW topology.
Take the disks in that topology.
A compact subset meets only finitely many open cells, since otherwise one point from each of infinitely many of them would form a closed discrete subset by closure finiteness and the weak topology.
Include \(o\) even for an empty tuple.

Put \(C=\bigcup_{g\in J}gB\).
It is connected since the translates of the chosen paths join the orbit of \(o\).
Each vertex lies in only finitely many of the translates, since the vertex stabilizers are finite and \(B\) has finitely many vertices.
Thus \(C\) is locally finite, and \(J\) acts cocompactly on it.
Equip \(C\) with its intrinsic cubical metric.
Its vertex links are subgraphs of simple graphs without triangles, hence are flag.
This is the use of dimension at most two.
By the [cubical link criterion](../audits/literature/Lea13/Yin_U001.md#lea13-u001), the universal cover \(q:\widehat C\rightarrow C\) with its lifted length metric is \(\mathrm{CAT}(0)\).
It is proper by local finiteness and the unit square geometry.
For instance from a fixed vertex the combinatorial distance on vertices extends by linear interpolation on edges and bilinear interpolation on squares to a \(\sqrt2\)-Lipschitz function.
Each metric ball therefore meets only cells with vertices in a finite combinatorial ball.

Use the group
\[
  P_R=\{(g,v):g\in J,\quad v\in\operatorname{Aut}(\widehat C),
                           \quad qv=gq\}
\]
with componentwise composition and cubical automorphisms \(v\).
Every \(g\) lifts, with a choice of lift determined by its value at any one point.
Thus projection to \(g\) is a surjection \(f_R\) with the deck transformations as its kernel.
The action on \(\widehat C\) is cocompact since the deck group acts transitively on each fiber.
Vertex stabilizers inject into the original finite stabilizers, and the action is proper since a compact set meets only finitely many cells.
A finite subgroup fixes a point of \(\widehat C\) by [Leary, Theorem B.11](../literature/pdf/Lea13--arxiv-v3.pdf#page=29).
Its intersection with the deck group is trivial.

Fix \(\widehat o\) above \(o\).
For \(u_{R,a}\) take \(h_a\) paired with the lift sending \(\widehat o\) to the endpoint of the path lifting \(\gamma_a\) from \(\widehat o\).
The inverse letter works with the prescribed inverse path.
Inductively \(w(u_R)\widehat o\) is the endpoint of the lift of \(\gamma_w\).
Each of the selected relations therefore gives a deck transformation fixing \(\widehat o\), hence the identity.
The reverse implication in (2) follows under \(f_R\) without a length bound.

### Planes in lifted subcomplexes

The map \(\widehat C\rightarrow Y\) is isometric on each cube and injective on the links at each point.
It need not preserve all local geodesics.
We show that its restriction to any isometrically embedded Euclidean plane is an isometric embedding.

First such a plane in \(\widehat C\) is a union of closed squares.
Its image is closed by completeness.
In any open square that it meets, the intersection is relatively open as well as closed.
Indeed an isometry of a small planar disk into a Euclidean square agrees with a rigid motion, as is seen by fixing three noncollinear points.
Hence each such open square is entirely in the plane.
Every point of the plane is approached by points in open squares, since no open disk embeds isometrically in the locally finite one-skeleton.
Local finiteness now gives the assertion.

At a vertex of the plane the four quadrants give a simple circuit of four edges in the ambient link, which maps to a simple circuit in the link of \(Y\).
Each link edge has length \(\pi/2\), and the ambient graph has no circuit shorter than \(2\pi\).
Consequently opposite directions in this circle have angular distance at least \(\pi\) in the full link of \(Y\).
Indeed a shorter joining path and a semicircle would contain a circuit shorter than \(2\pi\).
At an interior point of an edge, the two distinct incident half-planes of the plane map to distinct pages of the local union of half-planes.
Their two semicircles again form a circle of length \(2\pi\) with no shorter path between its opposite points.

This angular test makes each straight segment in the plane a local geodesic in \(Y\).
To see it in a small conical neighborhood, send a direction to its link distance from one of the opposite directions, capped at \(\pi\), using \(\pi\) on other components.
Together with the radial coordinate this gives a map into a Euclidean half-plane in polar coordinates which does not increase lengths, by the angular bound on each sector.
The opposite radii go to opposite rays.
Paths leaving the neighborhood cannot shorten sufficiently small subsegments.
Inside open squares the test is immediate.
Local geodesics in a \(\mathrm{CAT}(0)\) space are geodesics.
Indeed two adjacent geodesic segments minimizing across a neighborhood of their joint minimize together, since the comparison triangle would otherwise shorten the distance between two nearby points on opposite sides.
Subdivision proves the assertion for a compact local geodesic.

The resulting isometric plane in \(Y\) would lie in \(C\), contradicting (1).
The [Flat Plane Theorem, Bridson and Haefliger, III.H.1.5](../literature/pdf/BH99.pdf#page=423) applies to the proper cocompact space \(\widehat C\), proving hyperbolicity.
We did not need that theorem for the possibly nonproper space \(Y\).

By the [Švarc–Milnor lemma](../literature/pdf/Loh17--author.pdf#page=147) and [quasi-isometry invariance of hyperbolicity](../literature/pdf/Loh17--author.pdf#page=227), \(P_R\) is finitely generated and word-hyperbolic.
If \(J\) is finitely presented, take \(h\) to be a finite list of presentation generators and choose \(R\) to cover the defining relators.
Then (2) defines a section of \(f_R\).
This gives a retract, and the section is a quasi-isometric embedding since both homomorphisms are Lipschitz for word distances.
Hence \(J\) is word-hyperbolic by the embedding part of the same [Corollary 7.2.13](../literature/pdf/Loh17--author.pdf#page=227).

### Special cube complexes and finite groups

Even if the action has a kernel, we can use an effective action by attaching a separate pendant unit edge at \(g\widehat o\) for each \(g\in P_R\), permuting the new edges by left translation.
This preserves properness, cocompactness and dimension at most two.
The new complex deformation retracts onto the old one and the added link vertices are isolated, so it remains \(\mathrm{CAT}(0)\).
For a non-elementary \(P_R\), [Agol's Corollary 1.2](../literature/pdf/Ago13--arxiv.pdf#page=1) gives linearity, hence residual finiteness by [Malcev's theorem](../audits/literature/Nic13/Yin_U001.md#nic13-u001).
For an elementary group this follows directly.
A finite group works, and an infinite virtually cyclic group has a normal infinite cyclic subgroup of finite index by taking a core.
The multiples of this cyclic subgroup are normal of finite index and intersect trivially.

A normal subgroup of finite index can now be chosen to act freely.
Indeed finitely many closed cubes represent all the orbits, each setwise stabilizer is finite and we can separate all their nonidentity elements in a single finite quotient.
Its kernel acts freely since an element fixing a point stabilizes the cube containing the point in its relative interior.
This subgroup is still word-hyperbolic by its proper cocompact action.
By [Agol's Theorem 1.1](../literature/pdf/Ago13--arxiv.pdf#page=1) a further finite-index subgroup acts specially.
The quotient for this free action is compact special and has that subgroup as its fundamental group.

Finite direct products of virtually compact special groups are virtually compact special.
In [Haglund and Wise's Definitions 2.3 and 2.4](../literature/pdf/HW12.pdf#page=6), a special cube complex has a combinatorial local isometry into the Artin cube complex of a simplicial graph.
The latter is the union of the coordinate subtori indexed by cliques, with one circle for each vertex.
The product of two such targets is the target of the graph join, since a clique in the join is precisely a union of one clique from each factor, allowing empty cliques.
The product of the local isometries is a combinatorial local isometry.
Taking products of the compact special complexes and of the finite-index subgroups proves the assertion.
Residual finiteness also passes to finite products.

For any tuple \(h\) of elements of \(G\), apply the construction to its tuples of coordinates.
Write \(P_R\) now for the product of those groups of lifts and \(u_R\) for the corresponding tuple in the product.
The coordinate maps give a homomorphism \(P_R\rightarrow G\) injective on each finite subgroup.
Its image need not equal \(\langle h\rangle\), but (2) holds for the tuple.
The marked groups \(J_R=\langle u_R\rangle\) therefore converge to \(J=\langle h\rangle\).

In particular, take \(h\) to list a prescribed finite subset with the identity included.
With \(R\ge3\), all the required equalities of products hold on the lifted entries and distinct entries remain distinct.
A finite quotient of \(P_R\) still separates these finitely many entries, proving local embeddability into finite groups.

### Transfer of the ranks

For clarity, (3) follows directly from this local embeddability.
For an integral square matrix \(A\), take the finite subsets to contain the identity and successively larger word balls on its support and inverses.
Transfer the labels of \(A\) to the resulting finite groups.
The spectral measures of the absolute values, with the summed matrix trace, have common mass \(k\) and a common compact support in \([0,\infty)\), by the sum of absolute coefficients.
Their even moments of each fixed order eventually agree with the corresponding moment of \(|A|\), since products of bounded length and equality to the identity are preserved.
Polynomial approximation in the squared variable gives weak convergence.

In a finite group \(F\) each logarithmic integral is nonnegative.
The product of nonzero eigenvalues of the integral Gram matrix is a positive integer by the characteristic polynomial, with the empty product equal to one.
The required integral is its logarithm divided by \(2|F|\).
The function equal to \(\log t\) for \(t>0\) and zero at \(t=0\) is upper semicontinuous and bounded above on the common compact interval.
Truncating it below and applying the upper bound for integrals under weak convergence, then removing the truncation, proves (3).

Every \(J_R\) is residually finite, so the same proof gives (3) there.
[C476, part 3](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) applies to the marked convergence with common constant zero.
It gives convergence for every fixed complex word matrix.
Computing on \(P_R\) and \(G\) in place of \(J_R\) and \(J\) does not change ranks, by the decomposition over right cosets of the respective subgroups.

Suppose \(d<\infty\).
Least common multiples multiply on finite direct products with bounded torsion.
Each finite subgroup embeds in the product of its projections, and products of finite subgroups attain the required valuations prime by prime.
In particular \(\ell(P_R^j)\) divides \(d^j\), since finite subgroups of \(P_R\) embed in \(G\).
[Schreve's Theorem 1.2](../literature/pdf/Sch14a--arxiv-v2.pdf#page=2) applies to every \(P_R^j\).
In the [integral formulation on p. 1](../literature/pdf/Sch14a--arxiv-v2.pdf#page=1) this gives the kernel lattice with denominator \(\ell(P_R)^j\).
Padding a rectangular matrix to square adds only an integer to the kernel dimension.
Subtracting the kernel dimension from the input width gives the same lattice for ranks.
On \(P_R\), [C905](Yin_C_A0905_v1.md#decision-reviewed-power-growth) thus gives the complex rank lattice with denominator \(\ell(P_R)\) and hence also with denominator \(d\).
The convergence just proved takes place in the discrete set \(d^{-1}\mathbb Z\), so the ranks are eventually equal to the limit.
This proves (4) at \(j=1\), since any finite support can be included in a tuple.

Applying the result to the product \(G^j\) gives (4) at every power.
Averaging over finite subgroups of \(G^j\) gives projections with trace the reciprocal of the subgroup order, proving minimality of the denominator.
Now \(B(G)=d\) in the notation of C905, which gives the two conclusions about the closures.

### The branched covers

In [Kropholler and Vankov, Section 4](../literature/pdf/KV23.pdf#page=5), \(H_W\) acts by cubical automorphisms on the two-dimensional \(\mathrm{CAT}(0)\) complex \(Y_W\).
By [Lemma 4.1 and its proof](../literature/pdf/KV23.pdf#page=6) this space is hyperbolic, hence contains no isometric Euclidean plane.
The stabilizer calculation in [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) gives finite stabilizers and \(\ell(H_W)=p\) for nonempty \(W\).
For \(W=\varnothing\) the action is free and the least common multiple is one.
Restriction to any subgroup preserves the geometric assumptions.
The computation of the denominator uses no periodicity of the branch set.

## Source checks

I checked the cited link and topology results in Leary's [arXiv v3](../audits/literature/Lea13/readme.md#yin), including the use of the CW topology without local finiteness, and the statement of the Flat Plane Theorem on printed p. 400 of Bridson and Haefliger.
I checked the proper-action and quasi-isometry hypotheses in Corollaries 5.4.2 and 7.2.13 of Löh's author draft and the two separate hypotheses on p. 1 of [Agol's arXiv v1](../audits/literature/Ago13/readme.md#yin).
I used [Schreve's arXiv v2](../audits/literature/Sch14a/readme.md#yin) for the integral matrix statement and the published definitions of Haglund and Wise for products.
I checked the description of \(Y_W\) and the stabilizers against printed pp. 105–107 of Kropholler and Vankov.
I use the external theorems at the level of their statements and the specified application checks, without a new audit of their proofs.

## Current assessment

[Selected decision](#decision-reviewed-square-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:10 |
| status | open |
| reason | The passage from finite parts of the action to the lift groups, the exclusion of planes and the rank comparison on products need independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the subgroup and finite product scopes, the exact denominators, closures and branched covers. |
| argument | [Argument](#argument) | Lifting and relation control, flat planes, residual finiteness, products, traces and coefficients. |
| dependency | [Lea13](../literature/pdf/Lea13--arxiv-v3.pdf#page=25) | Theorem A.7 on the CW topology, Theorem B.11 on finite subgroups and Theorem C.4 on cubical complexes. |
| dependency | [Lea13 link criterion](../audits/literature/Lea13/Yin_U001.md#lea13-u001) | Theorems B.8 and C.9 on links in dimension at most two and the metric on the universal cover. |
| dependency | [BH99](../literature/pdf/BH99.pdf#page=423) | III.H.1.5 for the proper cocompact lifted complex. |
| dependency | [Loh17](../literature/pdf/Loh17--author.pdf#page=147) | Corollaries 5.4.2 and 7.2.13 for the orbit map, the Cayley graph and the section of a retraction. |
| dependency | [Ago13](../literature/pdf/Ago13--arxiv.pdf#page=1) | Theorem 1.1 on a free action and Corollary 1.2 in the non-elementary case. |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of finitely generated linear groups. |
| dependency | [HW12](../literature/pdf/HW12.pdf#page=6) | Definitions 2.3 and 2.4 in the product construction. |
| dependency | [Sch14a](../literature/pdf/Sch14a--arxiv-v2.pdf#page=2) | Theorem 1.2 in the integral matrix formulation on p. 1. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Fixed complex word matrices in marked groups with uniform determinant bound. |
| dependency | [C905](Yin_C_A0905_v1.md#decision-reviewed-power-growth) | Integral tests on all powers, complex rank denominators and equality of the two actual closures. |
| dependency | [KV23](../literature/pdf/KV23.pdf#page=5) | Section 4, including the space and the proof of Lemma 4.1. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Stabilizers and least common multiple for the branched cover examples. |

### Decision reviewed-square-actions

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:16 |
| status | proved |
| reason | I accept the statements after checking the construction on finite portions, the geometry at a flat, transfer of complex ranks, finite products and the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the subgroup and finite product scopes, the exact denominators, closures and branched covers. |
| argument | [Argument](#argument) | Lifting and relation control, flat planes, residual finiteness, products, traces and coefficients. |
| dependency | [Lea13](../literature/pdf/Lea13--arxiv-v3.pdf#page=25) | Theorem A.7 on the CW topology, Theorem B.11 on finite subgroups and Theorem C.4 on cubical complexes. |
| dependency | [Lea13 link criterion](../audits/literature/Lea13/Yin_U001.md#lea13-u001) | Theorems B.8 and C.9 on links in dimension at most two and the metric on the universal cover. |
| dependency | [BH99](../literature/pdf/BH99.pdf#page=423) | III.H.1.5 for the proper cocompact lifted complex. |
| dependency | [Loh17](../literature/pdf/Loh17--author.pdf#page=147) | Corollaries 5.4.2 and 7.2.13 for the orbit map, the Cayley graph and the section of a retraction. |
| dependency | [Ago13](../literature/pdf/Ago13--arxiv.pdf#page=1) | Theorem 1.1 on a free action and Corollary 1.2 in the non-elementary case. |
| dependency | [Nic13](../audits/literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of finitely generated linear groups. |
| dependency | [HW12](../literature/pdf/HW12.pdf#page=6) | Definitions 2.3 and 2.4 in the product construction. |
| dependency | [Sch14a](../literature/pdf/Sch14a--arxiv-v2.pdf#page=2) | Theorem 1.2 in the integral matrix formulation on p. 1. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Fixed complex word matrices in marked groups with uniform determinant bound. |
| dependency | [C905](Yin_C_A0905_v1.md#decision-reviewed-power-growth) | Integral tests on all powers, complex rank denominators and equality of the two actual closures. |
| dependency | [KV23](../literature/pdf/KV23.pdf#page=5) | Section 4, including the space and the proof of Lemma 4.1. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Stabilizers and least common multiple for the branched cover examples. |
| review | [R1118](../audits/reviews/Yin_R_A1118_v1.md#finding) | All hypotheses including vertex stabilizers without local finiteness, the retraction, the finite group comparisons and the sharp rank on products. |
