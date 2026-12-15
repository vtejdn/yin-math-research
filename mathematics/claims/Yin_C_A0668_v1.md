---
author: Yin
---

# Matching the two tree actions on a cocompact subgroup and the alternative of an invariant line

A delegated researcher for Yin developed these arguments on 15 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The main researcher combined the two geometric cases and the application of [C665](Yin_C_A0665_v1.md#application-to-graphs-of-groups) to a family of transported actions.
We use [C657](Yin_C_A0657_v1.md#rings-and-rank-denominators) for the notation concerning the true matrix rank denominator \(d(G)\), the finite-subgroup denominator \(\ell(G)\) and the projective comparison.
Throughout the coefficient field is \(\mathbb C\), with left convolution, canonical trace and its unnormalized matrix extension.

## Statement

### Two classes of elliptic elements

Let \(\Lambda\) act componentwise without inversions on a product \(S_1\times S_2\) of two locally finite unbounded trees without leaves, neither a line.
Suppose that the product action has finitely many cell orbits and finite vertex pair stabilizers.
Let \(\Lambda\) also act componentwise on two arbitrary nonempty trees \(T_1,T_2\) with finite vertex pair stabilizers.
Subdivide the second pair if necessary, which preserves finiteness by the action of a stabilizer on the endpoint sets.
Use these subdivided trees for all fixed-vertex assertions.
Write
\[
        E_\Lambda(X):=\{\gamma\in\Lambda:\gamma
                              \text{ fixes a vertex in }X\}.
\]
Then for a unique permutation \(\pi\) of the two indices,
\[
                   E_\Lambda(T_i)=E_\Lambda(S_{\pi(i)})
                                      \qquad(i=1,2).                 \tag{11}
\]
The two sets for the two different indices in each pair are distinct.
The argument will also show that each original vertex stabilizer fixes a vertex in the corresponding new tree.

### The two possibilities for a commensurator

Let \(K\) act without inversions on two nonempty trees \(A,B\), with a uniform finite bound on the orders of the stabilizers of vertex pairs.
Consider any other pairs of \(K\)-trees satisfying these conditions.
There is no valence bound.
We allow torsion in \(K\).
As in [C665](Yin_C_A0665_v1.md#statement), use a free subgroup of finite index in the stabilizer of a representative of every orbit of vertices of each tree.
Such subgroups exist by [C640](Yin_C_A0640_v1.md#coefficients-at-a-vertex).

Let \(L\) be a finitely generated nonabelian subgroup of one of these free groups for \(A\).
It fixes a vertex \(x\) of \(A\) and acts freely on \(B\) by the pair stabilizer bound.
Write \(H:=\operatorname{Comm}_K(L)\) and suppose \([H:L]=\infty\).
There are two cases.

* There is a finitely generated subgroup of \(H\) containing \(L\) acting cocompactly on a product of invariant subtrees of \(A,B\), both unbounded, locally finite, without leaves and with branching.
  Then \(L\) fixes a vertex on one tree of every other pair and acts freely on the other.
* The group \(H\) preserves a line in \(A\).
  There are \(F\le L\) of finite index and \(z\in H\) such that
  \[
                F\times\langle z\rangle\le H,\qquad
                [H:F\times\langle z\rangle]<\infty .                \tag{1}
  \]
  Both \(F\) and \(\langle z\rangle\) are normal in \(H\).
  The group \(F\) fixes the line pointwise, and \(z\) translates on the line and fixes a vertex of \(B\).
  For each other pair, \(z\) translates on exactly one of its two trees.
  On the tree where \(z\) is elliptic, \(F\) acts freely.
  On the other tree \(F\) acts on the axis of \(z\) by translations given by a homomorphism to \(\mathbb Z\).

Here \(F_2\) denotes a free group of rank two.
In this last case, for an overgroup in which \(K\) is normal of finite index, the two factors in (1) may even be taken normal in the commensurator of \(L\) in the overgroup.

### A graph of conjugate tree actions

Let \(K\trianglelefteq G\) have finite index, with \(K\) acting componentwise on two trees \(T_1,T_2\) with uniformly bounded finite vertex pair stabilizers.
Allow arbitrary valence and subdivide to remove inversions.
Suppose \(K\) contains no copy of \(F_2\times\mathbb Z\).
Consider the graph with vertices
\[
                     (gK,i),\qquad i\in\{1,2\},
\]
carrying the \(K\)-actions \(T_i^g\) obtained from \(k\mapsto g^{-1}kg\) on \(T_i\).
Use one representative per coset, taking \(1\) for \(K\).
Changing representatives gives equivariantly isomorphic actions.
Join two vertices when all vertex pair stabilizers on that pair of trees are finite.
The bound on any such pair is automatic from \(\ell(K)<\infty\), and each original or transported pair forms an edge.
Left multiplication on cosets yields a graph action of \(G/K\).

Consider the subgroups \(\Lambda\le K\) acting cocompactly on a product \(S_1\times S_2\) of invariant unbounded subtrees of \(T_1,T_2\) without leaves, neither a line.
Such subtrees are locally finite.
Indeed there are finitely many edge orbits on the product, and for each fixed incident vertex pair the number of incident edges in any one orbit is bounded by twice its finite stabilizer order.
By (11) each \(\Lambda\) gives a two-coloring of the graph, assigning the color \(j\) to an action whose elliptic set in \(\Lambda\) is \(E_\Lambda(S_j)\).
Adjacent vertices have opposite colors, since otherwise an infinite-order element of \(A_j\) would fix a vertex in both trees.
Here \(T_i\) itself has color \(i\) by projection onto \(S_i\).

Assume for every such \(\Lambda\) that
\[
                   E_\Lambda(T_1^g)=E_\Lambda(T_1)
                                     \qquad(g\in G).                 \tag{12}
\]
It suffices to check this for the chosen coset representatives, since replacing a representative conjugates the action on the same tree by a tree automorphism.
We claim that [C657, (3) and (4)](Yin_C_A0657_v1.md#rings-and-rank-denominators) and the center-valued conclusion hold, including for groups with torsion.
In particular (12) holds if the graph is connected and its bipartition is preserved part by part by \(G/K\).
If no such \(\Lambda\) exists the condition is empty.
If the graph is connected but parts can be exchanged, the only possible outstanding factor in \(d(G)/\ell(G)\) from this comparison is two.
The same is true for a common coloring preserved up to permutation of colors when the tested collection is nonempty.

## Argument

### The lattice and the source theorem

We use [Monod and Shalom, MS04, Theorem 4.1, p. 22](../literature/pdf/MS04--author.pdf#page=22) of the 53-page author version.
For a lattice in a product of at least two locally compact \(\sigma\)-compact groups with dense projection to each factor, a non-elementary action on a simplicial tree extends on an invariant subtree to a continuous action of the product through a single factor.
The [dense projection convention, pp. 1–2](../literature/pdf/MS04--author.pdf#page=1) and [elementary action convention, §4.3, p. 26](../literature/pdf/MS04--author.pdf#page=26) are important.
The latter allows a fixed vertex, invariant edge, fixed end or invariant pair of ends.
We accept the theorem with these conventions after checking the statement and applicability, without auditing its proof.

Let \(N\) be the kernel on \(S_1\times S_2\), finite by the pair stabilizer hypothesis.
Take \(P_i\) to be the closure of the projection of \(\Lambda\) on \(S_i\) in the topology of pointwise convergence on vertices.
These groups have compact open vertex stabilizers, since a rooted automorphism is determined by compatible permutations of the finite balls, and a compatible family preserving adjacency gives an automorphism.
They are \(\sigma\)-compact by the countable vertex sets.
In \(P:=P_1\times P_2\) the image \(\Lambda/N\) is discrete, as its intersection with a compact open pair stabilizer is finite and one can shrink to separate these finitely many elements.
It is cocompact, since the orbit of a fixed vertex pair under \(P\) meets just finitely many \(\Lambda\)-orbits and the stabilizer in \(P\) is compact.
Its two projections are dense by construction.

For clarity, write \(D:=\Lambda/N\) here and verify invariant covolume directly.
On the compact quotient \(P/D\) there is a compact open subgroup \(U\) acting freely.
Indeed write \(P=CD\) for compact \(C\), using the orbit argument and inversion.
Take a neighborhood \(O\) of the identity with \(D\cap O=\{1\}\).
By compactness of \(C\) choose a compact open group \(U\) small enough that \(c^{-1}Uc\subseteq O\) for all \(c\in C\).
Such groups form a neighborhood basis by fixing finite balls.
For each compact open subgroup acting freely, partition \(P/D\) into its finitely many open orbits and give them equal mass with total one.
Passing to a smaller compact open subgroup splits each orbit into the same number of pieces by freeness.
Intersecting two groups shows compatibility of the assignments.
These finite partitions form a basis, and the compatible assignments define a Borel probability.
For example, use the decreasing groups in \(U\) fixing successive balls and subdivide \([0,1)\) into nested half-open intervals of the assigned lengths.
Each nested choice of orbits determines one point by compactness and separation, so pushing forward Lebesgue measure gives the specified masses.
Every other compact open subgroup acting freely contains some group in this decreasing sequence.
Translation sends uniform partitions to those for the conjugate groups, giving invariance.
This proves the lattice hypothesis even in the presence of the original finite kernel.

### Matching the directions

For each \(j\) fix \(s_j\in S_j\) and put \(A_j:=\Lambda_{s_j}\).
These groups are commensurated by \(\Lambda\), since a vertex stabilizer has finite orbits on a locally finite tree.
The action of \(A_j\) on the opposite \(S\)-tree is cocompact by taking the slice at \(s_j\), and has uniformly bounded finite vertex stabilizers by the original finite orbit hypothesis.
Thus each \(A_j\) contains a finitely generated nonabelian free subgroup of finite index by [C640, the finite permutation construction](Yin_C_A0640_v1.md#coefficients-at-a-vertex) and the quotient graph.
Indeed a trivial group could not act cocompactly on that unbounded tree.
For a cyclic group acting freely and cocompactly its translation axis would have bounded distance to every vertex.
Any off-axis vertex would give a ray escaping from the axis by the absence of leaves, so the tree would be a line.

At least one \(T\)-action is non-elementary.
Otherwise after passage to finite index each action either fixes a vertex or preserves an end.
On a tree with a preserved end, each group element takes a ray to that end to a ray agreeing eventually up to an integer shift.
The shifts add under composition, so any commutator fixes a tail of the ray.
Thus every commutator of this finite-index subgroup fixes a vertex on both trees and has finite order, contrary to two noncommuting elements of a free subgroup as above.

For any non-elementary \(T_i\)-action, first restrict to the fixed subtree of \(N\).
It is nonempty by finiteness and absence of inversions, invariant by normality, and the restricted action remains non-elementary since an invariant vertex, edge, end or pair of ends there gives one in the original tree.
The group \(\Lambda\) is countable by the finite stabilizers and the countable original product.
One can further restrict to the hull of an orbit, as in MS04 p. 22.
Use MS04 for the resulting action of \(\Lambda/N\).
If the extension factors through \(P_j\), then \(A_j\) has finite orbits on the resulting invariant subtree, by compactness of the stabilizer of \(s_j\) in \(P_j\) and discreteness of vertices.
It therefore fixes a vertex of \(T_i\).
On the other \(T\)-tree a finite-index free subgroup of \(A_j\) now acts freely by the finite pair stabilizers.
That action is non-elementary, since a nonabelian free group acting freely can neither preserve a line nor fix an end by the shift calculation.
MS04 therefore applies on the other tree too.
Its corresponding original index cannot be \(j\), as \(A_j\) is infinite.
This gives the permutation and the fixed vertices.

If \(\gamma\) fixes a vertex of \(S_j\), a positive power belongs to \(A_j\) by local finiteness, so \(\gamma\) is elliptic on the corresponding \(T_i\).
For the converse take a finite-index free subgroup \(F\) of the other \(A\)-group.
It acts freely on \(T_i\).
By [C441, the axis hull argument](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) its hull in \(T_i\) is \(\Lambda\)-invariant and \(F\)-cocompact, hence locally finite.
Every element fixing a vertex of \(T_i\) fixes a vertex \(w\) in this hull by projection.
Also \(A_j\) fixes a vertex of the hull and consequently \(\Lambda_w\cap A_j\) has finite index in \(A_j\).
The group \(\Lambda_w\) is virtually free, since it acts on the other \(T\)-tree with finite stabilizers bounded in order by \(\ell(\Lambda)<\infty\).
The bound follows by fixing pairs in the original product and counting their finitely many orbits.
Inside \(\Lambda_w\) the infinite finitely generated subgroup \(\Lambda_w\cap A_j\) is commensurated.
It has finite index there by the [free group argument of C665](Yin_C_A0665_v1.md#the-graph-case), passing to a free subgroup of finite index.
Thus a positive power of \(\gamma\) belongs to \(A_j\), proving (11).
The original elliptic sets meet only in finite-order elements and each contains elements of infinite order.
This proves uniqueness.

### The case distinction

The axis hull \(U\) of \(L\) in \(B\) is \(H\)-invariant, locally finite, leafless and \(L\)-cocompact by [C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer).
It is unbounded and has branching since \(L\) is free nonabelian and acts freely.
Choose \(y\in U\).
By the [two-direction construction of C657](Yin_C_A0657_v1.md#two-directions-and-a-cocompact-product) the stabilizer \(H_y\) is infinite and contains an element \(t\) translating on \(A\).
In fact if \(H_y\) were finite, the finite number of \(L\)-orbits of \(Hy\) would give finite index in \(H\).
The group \(H_y\) acts on \(A\) with uniformly bounded finite vertex stabilizers, so a nonidentity member of a free subgroup of finite index acting freely there gives \(t\).

For any \(h\in H\) put \(J:=\langle L,t,h\rangle\).
The [orbit hull argument of C657](Yin_C_A0657_v1.md#two-directions-and-a-cocompact-product) applies even though \(h\) need not fix \(y\).
Indeed a vertex on a segment \([p x,q x]\) for \(p,q\in J\) has stabilizer in \(J\) containing \(L\cap p L p^{-1}\cap q L q^{-1}\) with finite index, by counting orbits on \(U\) as above.
This intersection has finite index in \(L\).
The finite generating set gives finitely many orbits of edges and vertices in the hull of \(Jx\).
Each edge stabilizer has finite index in both endpoint stabilizers by their commensurability.
The hull is thus locally finite and its product with \(U\) is \(J\)-cocompact, by the cocompactness on \(U\) of each vertex stabilizer.
Pass to the hull of the translation axes of \(J\) in \(A\) to remove leaves.
This keeps cocompactness and contains the axis of \(t\).

If such a hull has branching the first case holds.
The [comparison of elliptic elements in (11)](#matching-the-directions) applies to \(J\) with any other pair.
Every element of \(L\) is elliptic in the tree corresponding to \(A\), so finite generation gives a fixed vertex by the [fixed subtree argument of C665](Yin_C_A0665_v1.md#a-local-consequence-of-the-condition-on-elements).
Every nonidentity element of \(L\) is hyperbolic on the tree corresponding to \(B\).

Otherwise each hull is the same line, the axis of \(t\).
This proves that all of \(H\) preserves that line, denoted by \(S\).
In particular there cannot be a branching leafless axis hull for another such subgroup containing a translation.
More generally an invariant unbounded leafless branching subtree with cocompact action cannot be preserved together with a line by a group containing a translation on the line.
Such a subtree contains that translation axis, yet its distance from the axis is unbounded, contrary to cocompactness.

### A direct product of finite index

Write \(Q\) for the pointwise stabilizer of \(S\) in \(H\).
The group \(L\) fixes the projection of \(x\) onto \(S\), so \(Q\cap L\) has index at most two in \(L\).
It has finite index in \(Q\) by the same orbit count on \(U\), since \(Q\) fixes a vertex of \(S\) and pair stabilizers are finite.
In particular \(Q\) is finitely generated.
Choose a characteristic subgroup \(F\) of finite index in \(Q\) contained in \(Q\cap L\).
For this take the intersection of all subgroups of the specified index \([Q:Q\cap L]\), a finite family by the permutation actions of a finite generating set.
Then \(F\) is normal in \(H\) and is free nonabelian of finite index in \(L\).

For each generator \(q\) of \(Q\), the conjugates \(t^j q t^{-j}\) fix \(S\) pointwise and have the same displacement at \(y\).
Only finitely many are possible by local finiteness of \(U\) and finiteness of the stabilizer of a vertex pair.
Consequently one positive power \(z_0\) of \(t\) centralizes \(Q\).
The subgroup \(F\times\langle z_0\rangle\) has finite index in \(H\), since \(F\) has finite index in \(Q\) and a nonzero translation generates a finite-index subgroup of any subgroup of the isometry group of a simplicial line containing it.
The normal core in \(H\) of this direct product has center exactly its intersection with \(\langle z_0\rangle\).
Indeed its projection to \(F\) has finite index and is nonabelian, with trivial center.
For the last assertion a nonidentity central element would have its translation axis in a Cayley tree preserved by the free subgroup, forcing it to be cyclic.
Take \(z\) generating that intersection.
It is a power of \(z_0\), its cyclic subgroup is normal in \(H\), and (1) follows.

If \(K\) is normal of finite index in an overgroup \(G\), one may arrange normality of both factors even in \(\operatorname{Comm}_G(L)\).
Take the preceding core in that group, where the direct product still has finite index.
For \(F\) take the intersection of its conjugates by representatives modulo \(H\).
They form the full finite list of conjugates and are all commensurable with \(L\).

### Axes in other pairs

Consider another pair \(T,T'\).
The element \(z\) cannot be elliptic in both, by the pair stabilizer bound.
It cannot translate on both either.
In that event \(F\) would act by translations on both axes because it centralizes \(z\).
Its commutator subgroup would fix a vertex pair, impossible since it contains an element of infinite order.
Thus, after interchanging \(T,T'\) if necessary, \(z\) translates on \(T\) and fixes a vertex on \(T'\).

Choose the orientation of its axis in \(T\) making its signed displacement \(m>0\).
The action of \(F\) there is by translations with signed displacement \(\chi:F\to\mathbb Z\).
Let
\[
 F_1:=\ker(\chi\bmod m),\qquad
 F_\chi:=\{f z^{-\chi(f)/m}:f\in F_1\}.
\]
Then \(F_1\) has finite index in \(F\), \(F_\chi\) fixes this axis pointwise and
\[
                  F_1\times\langle z\rangle
                          = F_\chi\times\langle z\rangle .          \tag{2}
\]
If \(1\ne f\in F\) were elliptic on \(T'\), it would fix a vertex there together with \(z\), by projecting a fixed vertex of \(f\) to the \(f\)-invariant fixed subtree of \(z\).
Then \(f^m z^{-\chi(f)}\) fixes a vertex pair and has infinite order by its projection to \(F\).
This contradiction proves that \(F\) acts freely on \(T'\), and \(L\) does also by taking powers and using torsion-freeness.

### Checking the nonabelian supports

Take the graph of groups on \(T_1\) and the finite-index free \(J_x\le K_x\) at its vertices given by [C657](Yin_C_A0657_v1.md#subtrees-used-for-the-geometric-tests).
Write \(H_L=\operatorname{Comm}_G(L)\) as in C665 and \(\mathscr X\) for the infinite-order elements with a positive power in a \(G\)-conjugate of a \(J_x\).
Fix a finitely generated nonabelian \(L\le J_x\).
Suppose there were \(a\in H_L\cap\mathscr X\) with no positive power in \(L\).
After taking a power we can suppose that \(a\in K\) and is elliptic in some \(T_1^g\).
It translates on \(T_1\) by the [graph calculation of C665](Yin_C_A0665_v1.md#the-graph-case).
Then \([N:L]=\infty\) for \(N:=K\cap H_L\), since a finite index would put a positive power of \(a\) in \(L\).
In the case distinction take \(h=a\).
The hull cannot be a line even for this single \(h\) because the direct product construction applies within \(\langle L,t,a\rangle\) whenever that hull is a line.
Indeed that subgroup preserves the line, contains \(L,t\), has finite pair stabilizers, and its actions on the axis and on the locally finite hull have precisely the properties used there.
This would contradict the exclusion of \(F_2\times\mathbb Z\).
Hence \(\Lambda=\langle L,t,a\rangle\) is one of the tested subgroups.
Condition (12) contradicts the two behaviors of \(a\).
This verifies the condition on elements for nonabelian supports.

### The cyclic supports and the remaining factor

Let \(1\ne b\in J_x\) and use \(N:=\operatorname{Comm}_K(\langle b\rangle)\) and \(U\subseteq T_2\) its invariant axis.
For \(y\in U\), the subgroup \(N_y\) is finite or virtually cyclic.
Otherwise it contains two generators of a nonabelian free subgroup, by its action on \(T_1\) with uniformly bounded finite stabilizers.
After passing to the subgroup preserving the orientation of \(U\) one can make both generators orientation preserving.
Each one then centralizes a positive power of \(b\), since commensuration identifies nonzero powers and the signed translations on \(U\) determine their exponents.
A common power of \(b\) gives \(F_2\times\mathbb Z\), since the free subgroup fixes \(y\) while \(b\) translates.
Now [C657, allowing products of two lines](Yin_C_A0657_v1.md#allowing-products-of-two-lines) gives the second cyclic alternative.
The proof there needs the geometric exclusion only to obtain this conclusion about \(N_y\).
Apply [C665 (1) and the graph case](Yin_C_A0665_v1.md#the-graph-case) and [C640, two-tree assembly](Yin_C_A0640_v1.md#two-tree-assembly) to prove the claim.

If the graph is connected and there is a tested \(\Lambda\), all these colorings coincide since the color of \((K,1)\) is prescribed.
The subgroup \(G^+\) preserving them part by part has index at most two and contains \(K\).
The argument for (12) applies to \(G^+\) since the relevant elements and representatives are now restricted to this subgroup.
Thus \(d(G^+)=\ell(G^+)\).
If the parts are exchanged then
\[
             \ell(G^+)\mid\ell(G)\mid d(G)\mid 2\ell(G^+)
\]
by [C399 v4, finite index](Yin_C_A0399_v4.md#the-two-operations) and the averaging projections of finite subgroups.
Only a factor two can remain, and it can remain only if the two finite-subgroup denominators agree.
This also applies when the graph is disconnected but all tested subgroups give the same coloring and the group preserves or exchanges its parts.
No transitivity of infinite intersection of commensurated subgroups is assumed.

## Current assessment

[Selected decision](#decision-reviewed-tree-matching)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:37 |
| status | open |
| reason | The matching of elliptic sets in a cocompact subgroup would leave only a line as an exception to the free or elliptic alternatives in a transported pair. The geometric comparison and its application await independent assessment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matching (11), the two commensurator cases including (1) and the extra normality assertion, the graph test (12) and the bound in the common coloring case. |
| argument | [Argument](#argument) | Lattice, elliptic sets, cocompact subgroups, the invariant line, the conjugate tree tests and the index-two comparison. |
| dependency | [Monod and Shalom, Theorem 4.1](../literature/pdf/MS04--author.pdf#page=22) | Extension on a subtree through one factor for the non-elementary action of the lattice, with the conventions on pp. 1–2 and 26. |
| dependency | [C640](Yin_C_A0640_v1.md#coefficients-at-a-vertex) | Free subgroups of finite index given the bound on finite stabilizers. |
| dependency | [C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | The invariant axis hull and its compact quotient. |
| dependency | [C665](Yin_C_A0665_v1.md#the-graph-case) | Commensurator in a virtually free group, fixed vertices and the application of the conditions on elements. |
| dependency | [C657](Yin_C_A0657_v1.md#two-directions-and-a-cocompact-product) | Product of two subtrees with finite quotient and the corresponding tests for a cyclic subgroup. |
| dependency | [C640, assembly](Yin_C_A0640_v1.md#two-tree-assembly) | The assembly input for finite overgroups in the application. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | Rank denominators at finite index. |

### Decision reviewed-tree-matching

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:49 |
| status | proved |
| reason | The independent review verifies the action and lattice hypotheses, the elliptic sets, both commensurator possibilities, and the graph test and index-two bound. I accept these assertions with no extra condition on the valence of the target trees. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matching (11), the two commensurator cases including (1) and the extra normality assertion, the graph test (12) and the bound in the common coloring case. |
| argument | [Argument](#argument) | Lattice, elliptic sets, cocompact subgroups, the invariant line, the conjugate tree tests and the index-two comparison. |
| dependency | [Monod and Shalom, Theorem 4.1](../literature/pdf/MS04--author.pdf#page=22) | Extension on a subtree through one factor for the non-elementary action of the lattice, with the conventions on pp. 1–2 and 26. |
| dependency | [C640](Yin_C_A0640_v1.md#coefficients-at-a-vertex) | Free subgroups of finite index given the bound on finite stabilizers. |
| dependency | [C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | The invariant axis hull and its compact quotient. |
| dependency | [C665](Yin_C_A0665_v1.md#the-graph-case) | Commensurator in a virtually free group, fixed vertices and the application of the conditions on elements. |
| dependency | [C657](Yin_C_A0657_v1.md#two-directions-and-a-cocompact-product) | Product of two subtrees with finite quotient and the corresponding tests for a cyclic subgroup. |
| dependency | [C640, assembly](Yin_C_A0640_v1.md#two-tree-assembly) | The assembly input for finite overgroups in the application. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | Rank denominators at finite index. |
| review | [R619](../audits/reviews/Yin_R_A0619_v1.md#finding) | Independent assessment of the whole statement and proof, including MS04 in the author version and the virtual direct product in the line case. |
