---
author: Yin
---

# Sharp rank denominators on trees with finite-by-cyclic vertices

A finite subgroup in a hyperbolic overgroup usually gives a localization of the trace group at the primes dividing its order.
Here the finite subgroups lie at specified vertices of a tree of groups.
The only obstruction to replacing the proper assembly space by a free space away from the vertices comes from the two images of a loop at each edge.
A condition in the abelianization of a virtually cyclic vertex suffices to remove it.

I developed this calculation for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract) and the [cyclic edge question](../strategies/Yin_S_A0002.md#route) in [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The intended use allows finite subgroups whose orders increase, so the exact denominator matters.

## Statement

### Two types of vertices

Use a finite nonempty bipartite tree of groups, with fundamental group \(P\) and infinite cyclic edge groups.
Allow a single vertex of either type.

* An ordinary vertex \(A\) is a torsion-free word-hyperbolic group.
  The incident images are maximal infinite cyclic groups, pairwise nonconjugate in \(A\).
* At a vertex \(W\) of the other type choose
  \[
                 W=F\rtimes\langle t\rangle,\qquad
                 |F|<\infty,\qquad \langle t\rangle\cong\mathbb Z .
  \]
  The height map \(b:W\to\mathbb Z\) sends \(t\) to \(1\) and kills \(F\).
  The **admissible elements of \(W\)** are those \(u\) satisfying
  \[
            b(u)\ne0,\qquad [u]=b(u)[t]\quad\text{in }W_{\rm ab}.     \tag{1}
  \]
  The image of each incident edge generator must be admissible.
  The finite kernel may be trivial.
  Different incidences may have identical images.

Write \(L=\operatorname{lcm}_W |F|\), with empty least common multiple one.
Use the [regular rank](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) on finite matrices with group trace summed on matrix diagonals.
Let \(R_P\) denote the actual \(*\)-regular closure of \(\mathbb CP\) inside the affiliated ring \(U_P=L^0(\mathcal N(P))\).

### Denominators

The group \(P\) embeds in a word-hyperbolic group.
Every class in \(K_0(C_r^*(P))\) has trace in \(L^{-1}\mathbb Z\), and every finite matrix over \(R_P\) has rank there.
In particular
\[
                            d(P)=\ell(P)=L,                          \tag{2}
\]
where \(d\) is the least common denominator of complex group-ring ranks and \(\ell\) the least common multiple of orders of finite subgroups.

For a tree where all \(F\) are trivial, enlarging each vertex \(V\) to \(V*F_2\) by a free group of rank two gives a torsion-free word-hyperbolic overgroup.
If an original cyclic vertex is a leaf with image \(\langle t^k\rangle\), \(|k|\ge2\), then \(t\) generates a maximal cyclic group in this overgroup.

## Argument

### Geometry of the tree

Use the [Bass–Serre action and reduced word conventions](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
At an ordinary vertex a maximal cyclic group is the centralizer of any of its nonidentity elements and is malnormal by [the hyperbolic group facts in L99](../ledger/Yin_L_A0099_v1.md#the-orbits-of-the-two-cyclic-subgroups).
Its image is quasiconvex.
Indeed let \(a\) be a generator and join \(1\) to \(a^j\) by a geodesic in a Cayley graph.
The translate by \(a\) has corresponding endpoints at distance \(|a|\).
In the resulting thin quadrilateral each vertex \(y\) on the first geodesic lies within a uniform distance of the translate, including points near the two end segments.
A closest point of the translate has parameter differing from that of \(y\) by a uniformly bounded amount, by the distance to the initial endpoints.
Thus \(d(y,ay)\) is bounded independently of \(j\).
There are only finitely many possible values of \(y^{-1}ay\), so \(y\) lies in finitely many right cosets of the centralizer.
This bounds its distance to \(\langle a\rangle\), as required.

A vertex \(W\) has a Cayley graph at bounded distance from its height line, using \(t\) and all of \(F\) as generators.
The distance between two elements differs from their absolute height difference by at most one.
This gives hyperbolicity and quasiconvexity of the finite-index cyclic incident groups.
At every turn in the Bass–Serre tree through an ordinary vertex the edge stabilizers have trivial intersection.
Indeed distinct maximal cyclic subgroups with nontrivial intersection would lie in one cyclic centralizer, and equality of conjugates from the same incidence forces the two edge cosets to coincide.
Every three-edge segment has such a turn.
Consequently [C1356 on finite trees](Yin_C_A1356_v1.md#the-finite-subtrees) applies, including its enlargement by \(F_2\) when some vertices are elementary.

Finite subgroups fix a vertex and all finite subgroups in \(W\) lie in \(F\).
This proves \(\ell(P)=L\) and gives torsion-freeness of the enlarged group in the stated case.
At a cyclic leaf with \(|k|\ge2\) in the enlargement, \(t\) fixes its vertex and fixes no incident edge.
Indeed in \(\langle t\rangle*F_2\) its image in the integer quotient sending \(t\) to one and \(F_2\) to zero is outside \(k\mathbb Z\).
Its fixed subtree is just that vertex.
Every root of \(t\) centralizes it and hence belongs to this vertex group.
The same integer quotient excludes all proper roots there.

### Free and proper spaces

Write \(K_*^P\) for complex equivariant topological \(K\)-homology on proper \(P\)-CW complexes, using the colimit over finite \(P\)-subcomplexes.
Use [Lück and Reich, §§2.3 and 2.8](../audits/literature/LR05/readme.md#yin) for the homology theory, induction for subgroups and the free-space comparison.
Use [C1171](Yin_C_A1171_v1.md#orbits-and-free-actions) for finite orbit groups, induction of representations and the assembled trace at an orbit.
The trace is the one induced by the canonical trace on \(C_r^*(P)\).

Build two \(P\)-spaces over the Bass–Serre tree.
At an ordinary vertex use a contractible free \(A\)-CW complex in each space.
At \(W\) use a contractible free \(W\)-CW complex in the first space and the real line with the height action in the second.
Use the free translation line of each infinite cyclic edge group in both.
Induce these spaces to \(P\) and attach the edge cylinders to the vertex spaces by equivariant maps for the corresponding inclusions.
Such maps exist by extending from free cells to contractible targets.
At \(W\) on the second side use a map of lines with signed slope \(b(u)\).
One obtains a comparison from the first space to the second, commuting with the attachments up to equivariant homotopy since the edge domain is free.
The resulting map of double mapping cylinders can use these homotopies at the ends.

The first space models \(EP\), the second \(\underline EP\).
Indeed the underlying tree of contractible spaces is contractible, by successively attaching leaves on finite subtrees and passing to the union.
For a nontrivial finite subgroup the fixed tree is a single vertex of type \(W\) because all edge groups are torsion-free.
Its fixed space in the second model is the line there.
Stabilizers in that model are finite.

### The edge boundary

For either model \(X\) with vertex spaces \(X_V\), excision at the middle of the edge cylinders and induction give the exact sequence
\[
  \bigoplus_V K_0^V(X_V)\longrightarrow K_0^P(X)
       \xrightarrow{\partial} \bigoplus_e K_1(B\mathbb Z)
       \xrightarrow{\Delta_X} \bigoplus_V K_1^V(X_V).               \tag{3}
\]
Indeed the two halves retract onto the two types of vertex spaces, and the intersection onto the induced edge spaces.
The last map is the difference of the endpoint maps, using one orientation from the ordinary vertices to the other vertices.
The comparison of the two sequences is the identity on the edge term and on the terms of ordinary vertices.
We show
\[
                       \ker\Delta_{EP}=\ker\Delta_{\underline EP}.  \tag{4}
\]

Identify the summand \(K_1(B\mathbb Z)\) with \(\mathbb Z\) by the oriented loop.
At \(W\) in the free model the generator for an incident edge has image in \(K_1(BW)\) given, up to the incidence sign, by the loop \(u\).
The assignment of a loop class is additive under concatenation.
Indeed pinching the circle to two circles carries its reduced homology generator to the two generators, as seen by collapsing the opposite circle in each case.
Thus this assignment factors through the abelianization.
By (1) the contribution for a tuple of integers \((n_e)\) is
\[
                 \left(\sum_{e\ni W}\pm n_e b(u_e)\right)[t]_K ,
\]
where \([t]_K\) is the class of the loop \(t\) in \(K_1(BW)\).

In the proper model the image of \([t]_K\) has infinite order.
To see this use the vertices and unit intervals of the height line.
The relative group in degree one modulo the vertices is \(R_{\mathbb C}(F)\) by suspension of the open edge orbit, and the degree-one map to this relative group is injective since an orbit has zero odd group.
For the line of \(\langle t\rangle\) the corresponding relative coordinate of the oriented generator is \(1\).
The map from this line induced up to \(W\) sends its edge to the edge of the height line by \(W/1\to W/F\) on the orbit.
Its contribution is induction of \(1\) from the trivial group, the regular representation of \(F\), of dimension \(|F|>0\).
The map represents the image of the loop \(t\) by the free-space comparison and uniqueness up to equivariant homotopy on the free line.
This proves the assertion and (4), since zero in the proper model forces the indicated integer sum to vanish at each \(W\).

### The trace

Given a class in \(K_0^P(\underline EP)\), its edge boundary lifts to the same tuple in (3) for the free model by (4).
Subtracting the image of a class with this boundary leaves a sum of vertex contributions, by exactness.
The ordinary vertex contributions already come from the free model.
The group in degree zero of the height line at \(W\) is generated by its vertex orbit, since the relative group in degree zero modulo the vertices is zero.
Thus the remaining classes come from \(P/F\) over the various \(W\).

On the free model the assembly trace is integral by [Lück and Reich, (2.8)](../literature/pdf/LR05.pdf#page=25), the ordinary index on \(K_0(BP)\).
This free comparison applies also when \(P\) has torsion.
On the classes induced from \(P/F\) the trace on a representation of dimension \(a\) is \(a/|F|\) by C1171.
This gives the bound \(L^{-1}\mathbb Z\) on the entire image of assembly.

The embedding above gives a free action on the vertices of a connected hyperbolic graph of bounded valence, using a Cayley graph of the overgroup.
Apply [C1165, assembly and ranks](Yin_C_A1165_v1.md#assembly-and-ranks), which uses [C1163](Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) for surjectivity and [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) for a projection of the required trace for every finite group-ring matrix.
This proves both the asserted trace bound on \(K_0(C_r^*(P))\) and the upper bound for group-ring ranks.
[The dimension group computation](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) passes the upper bound to \(R_P\).
The average over each \(F\) has trace \(1/|F|\), proving equality in (2).

The calculation uses the homology and index statements at their indicated scope.
I checked the cited passages in the 2005 handbook chapter and used the established project inputs for the analytic and geometric results, without re-auditing their full proofs.

## Current assessment

[Selected decision](#decision-reviewed-edge-boundary)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:26 |
| status | open |
| reason | The free-space comparison at the cyclic edge loops and its rank consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The sharp trace lattice, rank denominator and the assertions about enlarging the tree. |
| argument | [Argument](#argument) | Geometric embedding, the two assembly domains, the comparison of their boundary maps and the rank conclusion. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Bass–Serre tree and finite graph normal forms. |
| dependency | [L99](../ledger/Yin_L_A0099_v1.md#the-orbits-of-the-two-cyclic-subgroups) | JMN08 on centralizers and malnormality in torsion-free hyperbolic groups. |
| dependency | [C1356](Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Embedding into the hyperbolic group of the enlarged finite tree. |
| dependency | [LR05](../audits/literature/LR05/readme.md#yin) | Equivariant homology on proper complexes, induction, the free-space comparison and diagram (2.8) on the index. |
| dependency | [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test) | Orbit induction, odd vanishing at a finite orbit and its assembled even trace. |
| dependency | [C1165](Yin_C_A1165_v1.md#assembly-and-ranks) | Assembly surjectivity and representation of ranks by reduced projection traces via C1163 and C1162. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Ranks of matrices over the actual regular closure. |

### Decision reviewed-edge-boundary

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:30 |
| status | proved |
| reason | I accept the sharp denominator and the enlargement result after checking the free and proper boundary maps, the regular representation on the height line, and the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The sharp trace lattice, rank denominator and the assertions about enlarging the tree. |
| argument | [Argument](#argument) | Geometric embedding, the two assembly domains, the comparison of their boundary maps and the rank conclusion. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Bass–Serre tree and finite graph normal forms. |
| dependency | [L99](../ledger/Yin_L_A0099_v1.md#the-orbits-of-the-two-cyclic-subgroups) | JMN08 on centralizers and malnormality in torsion-free hyperbolic groups. |
| dependency | [C1356](Yin_C_A1356_v1.md#decision-reviewed-finite-subtrees) | Embedding into the hyperbolic group of the enlarged finite tree. |
| dependency | [LR05](../audits/literature/LR05/readme.md#yin) | Equivariant homology on proper complexes, induction, the free-space comparison and diagram (2.8) on the index. |
| dependency | [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test) | Orbit induction, odd vanishing at a finite orbit and its assembled even trace. |
| dependency | [C1165](Yin_C_A1165_v1.md#assembly-and-ranks) | Assembly surjectivity and representation of ranks by reduced projection traces via C1163 and C1162. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Ranks of matrices over the actual regular closure. |
| review | [R1322](../audits/reviews/Yin_R_A1322_v1.md#finding) | Independent review of the entire argument with the induction, trace and geometry inputs at their uses. |
