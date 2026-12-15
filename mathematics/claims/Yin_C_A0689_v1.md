---
author: Yin
---

# Finite overgroups preserving a chain of commensurability classes

On 15 December 2026 UTC I investigated the finite extensions left by [the two-tree result](Yin_C_A0670_v1.md#statement) for [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
Even if the overgroup has no specified action, a commensurated vertex group supplies a coset graph on which the overgroup acts.
Passing through finitely generated subgroups makes it possible to use [the rigidity theorem of Mosher, Sageev and Whyte](../literature/pdf/MSW03--arxiv-v2.pdf#page=4).
Only the last two trees need the arbitrary finite extensions of C670.
Different chains can also be used together for induction on projective classes.

## Statement

Use [C640 (1)–(3)](Yin_C_A0640_v1.md#rings-and-trace-groups) for the actual division and regular closures \(D_V,R_V\), the rank denominator \(d(V)\), the least common multiple \(\ell(V)\) of the orders of the finite subgroups and the center-valued conclusion.
Use left convolution, canonical trace and unnormalized matrix trace.
For a discrete group \(V\) write
\[
  I(V)=\operatorname{im}\left(\bigoplus_{F\le V,\ |F|<\infty}
             K_0(\mathbb CF)\longrightarrow K_0(D_V)\right)
\]
using extension of scalars on finitely generated projective right modules.
Say \(B\sim C\) if their intersection has finite index in both, and write \([B]\) for this commensurability class.
All trees are nonempty simplicial trees and actions are simplicial unless specified.

### A chain

Let \(\ell(G)<\infty\), and take subgroups
\[
             G\ge K=K_0\ge K_1\ge\cdots\ge K_r,\qquad
             [G:K]<\infty,\qquad r\ge0.                            \tag{1}
\]
Here the subscript on \(K_i\) indexes groups, whereas \(K_0(-)\) denotes the projective class group.
Suppose that

* for \(0\le i<r\) there is an action of \(K_i\) on a tree with all vertex stabilizers commensurable with \(K_{i+1}\),
* \(K_r\) acts componentwise on two trees with every vertex pair stabilizer finite,
* for \(1\le i\le r\) and \(g\in G\) one has \(gK_i g^{-1}\sim K_i\).

Then
\[
  D_G=R_G\ \text{is semisimple Artinian},\qquad
  I(G)=K_0(D_G),\qquad d(G)=\ell(G),                              \tag{2}
\]
and the center-valued conclusion holds.
In particular \(K_0(\mathbb CG)\to K_0(D_G)\) is surjective, and for torsion-free \(G\) the ring \(D_G\) is a division ring.
There is no assumption of normality of \(K\), local finiteness of the trees, cocompactness or actions by \(G\) on them.
In both trees at the end the intersection of two adjacent vertex stabilizers may have infinite index in each.

### Combining different chains

Suppose only the first two conditions on the actions in (1), and suppose \(K\) commensurates each \(K_i\).
Take any nonempty family of such chains in \(G\), allowing different finite-index subgroups \(K\).
For a chain \(\mathcal F\) write
\[
       G_{\mathcal F}=\{g\in G:gK_i g^{-1}\sim K_i
                                  \text{ for } 1\le i\le r\},
  \qquad m_{\mathcal F}=[G:G_{\mathcal F}],\qquad
          c=\gcd_{\mathcal F}m_{\mathcal F} .
\]
Then \(D_G=R_G\) is semisimple Artinian and
\[
 \begin{split}
   c\,K_0(D_G)&\subseteq I(G),\\
   \ell(G)\mid d(G)&\mid
     \gcd_{\mathcal F}\big(m_{\mathcal F}\ell(G_{\mathcal F})\big)
           \mid c\,\ell(G).
 \end{split}                                                       \tag{3}
\]
In particular (2) and the center-valued conclusion hold if for each prime some chain has orbit size prime to it.
The projective assertion in (3) uses the action on the central idempotents of the actual regular closure.

### Permutations of trees

Suppose \(G\) acts on \(l\ge2\) trees by individual isomorphisms and permutations with uniformly bounded finite stabilizers of vertex tuples.
For the kernel \(K\) of the permutation action suppose the stabilizers on each tree are mutually commensurable, as holds on locally finite trees.
Each ordered choice of \(l-2\) distinct factors gives a chain for (3) by successive intersections of stabilizers of vertices in those factors.
The last two factors for any one such choice need no commensurability assumption.
With all choices available, \(c\) divides \(l!/2\).
Consequently
\[
                  d(G)\mid (l!/2)\ell(G).                          \tag{4}
\]
For \(l=3\) only an extra factor of three can occur in this bound.
For three trees (2) and the center-valued conclusion hold as soon as one tree has mutually commensurable vertex stabilizers in \(K\) and that class is fixed by \(G\).
In particular no condition on the other two trees is needed if the first is locally finite and fixed as a factor.

## Argument

### Recovering one tree in a finitely generated group

Let \(J\) be finitely generated and \(L\le J\) have finite index.
Suppose \(L\) acts on a tree \(Y\) with all vertex stabilizers commensurable with a subgroup \(H\le L\) commensurated by \(J\).
We claim \(J\) itself acts without inversions on a tree with all vertex stabilizers commensurable with \(H\).

Subdivide to remove inversions.
This preserves the hypothesis because the stabilizer of a midpoint contains the intersection of the endpoint stabilizers with index at most two.
Take \(v\in Y\), a vertex, and replace \(H\) in the proof by \(L_v\), which is commensurated by \(J\) by transitivity of commensurability.
Take a finite symmetric generating set of \(L\), which exists by finite index.
The translates by \(L\) of the finite tree spanned by \(v\) and its images under the generators form a connected invariant subtree \(Y_0\).
Indeed the paths for a word in the generators connect \(v\) to \(Lv\), and every translate meets this orbit.
There are finitely many vertex and edge orbits.
At a vertex there are finitely many orbits of incident edges under the vertex stabilizer, by considering oriented edges with that origin.
Each such orbit is finite since adjacent stabilizers are commensurable and their intersection fixes the edge.
Thus \(Y_0\) has bounded valence.

If \(Y_0\) is finite, then \(H\) has finite index in \(J\) and one point suffices.
If it is infinite, it contains a line.
Indeed take longer and longer segments, move their middle vertices to a finite set of representatives and take successively constant subsegments about one of these vertices by local finiteness.
There are now two cases.

If no vertex has three unbounded complementary components, the line is unique.
Two distinct lines would have an endpoint of their common interval with three infinite directions, or the joining segment in the disjoint case would supply such a vertex.
Thus \(L\) acts on the line.
The kernel \(N_0\) is commensurable with \(H\), since it has index at most two in any stabilizer on the line.
There are only finitely many conjugates in \(J\) of \(N_0\) by normality in \(L\).
All are commensurable with \(H\), so their intersection \(N\) is normal in \(J\) and commensurable with \(H\).
The quotient \(Q=J/N\) is infinite virtually cyclic.
Indeed \(L/N_0\) acts faithfully on the line and is infinite by finiteness of the number of vertex orbits.
The subgroup \(L/N\) is an extension of \(L/N_0\) by a finite group, so a lift of a generator of an infinite cyclic subgroup of finite index generates a subgroup of finite index in \(Q\).

For clarity, take a normal infinite cyclic group \(\langle t\rangle\le Q\) of finite index \(a\) by intersecting the finitely many conjugates of an infinite cyclic subgroup of finite index.
Write \(g t g^{-1}=t^{\epsilon(g)}\), where \(\epsilon(g)=\pm1\), and for representatives of its left cosets put
\[
    g r_i=r_{\pi_g i} t^{a_i(g)},\qquad
    b(g)=\sum_{i=1}^{a}\epsilon(r_{\pi_g i})a_i(g).
\]
Since \(a_i(gh)=a_{\pi_h i}(g)+a_i(h)\) and \(\epsilon(r_{\pi_g j})=\epsilon(g)\epsilon(r_j)\), we have \(b(gh)=b(g)+\epsilon(g)b(h)\).
Also \(b(t)=a\).
Thus \(g x=\epsilon(g)x+b(g)\) gives an action on the simplicial line with finite stabilizers, since they intersect the translation subgroup \(\langle t\rangle\) trivially.
After lifting and subdividing, all stabilizers are commensurable with \(N\).

In the remaining case \(Y_0\) is bushy, meaning that every point is a bounded distance from a vertex with at least three unbounded complementary components.
Indeed the orbit of any one such vertex is cobounded.
Form a connected graph \(X\) on the left cosets \(J/H\), with an edge between \(jH\) and \(jsH\) for \(j\in J\) and each generator \(s\) of a finite symmetric generating set of \(J\), ignoring loops and repetitions.
Each ball is finite since the neighbors at \(H\) for \(s\) form at most one \(H\)-orbit, of size \([H:H\cap sHs^{-1}]\).
The left action of \(J\) is transitive, and the \(L\)-orbit of \(H\) is cobounded by writing \(J\) as a finite union of \(L\)-cosets \(Lj\).

The map \(lH\mapsto lv\) is a bijection of this orbit with a cobounded orbit in \(Y_0\).
It and its inverse send pairs at bounded distance to pairs at bounded distance, uniformly for each bound, by transitivity on the orbits and finiteness of balls in both graphs.
They are quasi-isometries with the induced distances.
Indeed on a path of minimal length in either graph, choose at each vertex an orbit point within the coboundedness constant, using the given endpoints for a path between orbit points.
Consecutive choices are uniformly close, so their images are uniformly close.
This gives a linear upper bound both ways.
Extend to the two graphs by the same nearest-orbit choices to get quasi-inverses \(u:X\to Y_0\), \(v':Y_0\to X\).

The maps \(y\mapsto u(jv'(y))\) form a cobounded quasi-action of \(J\), since \(v'u\) and \(uv'\) are a bounded distance from the respective identities and \(J\) acts transitively on the vertices of \(X\).
The quasi-isometry constants and the composition errors are uniform in \(j\) by isometry on \(X\).
By [MSW03, Theorem 1 and the following remark](../literature/pdf/MSW03--arxiv-v2.pdf#page=4), there is an isometric action of \(J\) on another bounded valence bushy tree \(Z\) and a quasi-isometry \(Z\to Y_0\) coarsely equivariant for the quasi-action.
Composing with \(v'\) gives \(f:Z\to X\) with \(d(f(jz),jf(z))\) uniformly bounded, using \(v'u\) again.
One may take vertices of \(Z\) at the points of valence different from two and join consecutive ones, as in [C441](Yin_C_A0441_v1.md#groups-quasi-isometric-to-a-product-of-two-bushy-trees).
Bushiness bounds the lengths between these vertices and precludes a terminal ray with no such vertices.
Subdivide to remove inversions.

For any resulting vertex \(z\), with stabilizer \(B\), the \(B\)-orbit of \(f(z)\) is bounded.
So is the \(B\)-orbit of \(H\) in \(X\), hence finite.
Conversely \(H\) fixes \(H\) in \(X\), so \(f(Hz)\) is bounded, whence \(Hz\) is bounded by the quasi-isometric lower estimate.
This orbit is finite since the original tree is locally finite and the new vertices lie among the old vertices and edge midpoints.
Thus \(B\cap H\) has finite index in both groups.
This proves the claim.

### Induction down the chain

First \(G\) belongs to the [hierarchy \(\mathcal B\) of C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences), even if the last condition in (1) is dropped.
Finite groups belong by finite extension of the trivial group.
At the bottom \(K_r\) belongs by two applications of the graph operation to the actions on the two trees, as in [C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications).
Finite vertex pair stabilizers have uniformly bounded order by \(\ell(G)<\infty\), and on subdivision for inversions the kernel of the permutations of the endpoint sets fixes old vertices.
In the remaining tree actions subdivision preserves commensurability as before.
If \(K_{i+1}\) belongs to the hierarchy, so do all groups commensurable with \(K_{i+1}\) by [subgroup closure](Yin_C_A0399_v4.md#the-iteration) and finite extension.
Then \(K_i\) belongs by the graph operation.
Here and below we use the graph of groups of the action without inversions, with stabilizer vertex groups and injective edge homomorphisms, as in [C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction).
This gives membership up to \(K\) and then \(G\).

We prove (2) under all three conditions by induction on \(r\).
For \(r=0\) it is [C670](Yin_C_A0670_v1.md#statement), including finite-index subgroups that are not normal.
Let \(r>0\), and first consider a finitely generated \(J\le G\).
Take \(L=K\cap J\) and \(H=K_1\cap J\).
The hypotheses of the tree construction hold on restricting the first action to \(L\).
Indeed intersections with a fixed subgroup preserve commensurability, and for \(j\in J\) we have \(jHj^{-1}=jK_1j^{-1}\cap J\).
For any vertex stabilizer \(B\) of the resulting \(J\)-tree, \(B\cap K_1\) thus has finite index in \(B\).
Use the chain
\[
               B\ge B\cap K_1\ge\cdots\ge B\cap K_r .
\]
Restrict the actions of the \(K_i\) to \(B\cap K_i\).
The vertex stabilizer conditions follow by intersection with \(B\), the conjugation conditions by \(bB b^{-1}=B\) for \(b\in B\), and the last pair stabilizers are subgroups of finite stabilizers.
Since \(\ell(B)\mid\ell(G)\), induction applies to \(B\).

Now \(B\in\mathcal B\) and \(d(B)=\ell(B)<\infty\), so the filtrations of [C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) agree at every incidence of the graph of groups for \(J\).
By [the graph formula there](Yin_C_A0399_v4.md#the-two-operations) we have \(d(J)=\operatorname{lcm}_B d(B)=\ell(J)\).
For the last equality, each finite subgroup fixes a vertex, since the finite tree spanned by an orbit has invariant center and there are no inversions.
Also \(D_J=R_J\) is semisimple Artinian by membership in \(\mathcal B\).
By the graph assertion for the actual vertex and edge closures, [C398 (4)](Yin_C_A0398_v1.md#conclusions) gives a surjection
\[
                 \bigoplus_B K_0(D_B)\longrightarrow K_0(D_J)
\]
where one representative for each orbit suffices.
Composition with induction for the vertex groups gives \(I(J)=K_0(D_J)\).

Every finite matrix involves a finitely generated subgroup, and the rank there is unchanged in \(G\) by coset decomposition.
Together with the finite subgroup averaging projections this proves \(d(G)=\ell(G)\).
By [C399 v4, conclusion 3](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) we get the ring assertion.
Every idempotent over \(D_G\) is already over some \(D_J\), by the [finite expressions for a directed union](Yin_C_A0399_v4.md#the-iteration).
The idempotent equation holds there by inclusion.
Extending the expression for its class in \(I(J)\) proves \(I(G)=K_0(D_G)\).
The [projective implication of KLS17, Theorem 3.7](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) now gives the center-valued conclusion as in [C640](Yin_C_A0640_v1.md#from-ordinary-projective-induction-to-the-sharp-denominator).
Surjectivity from \(K_0(\mathbb CG)\) follows by factoring the maps from finite groups through it.
For torsion-free \(G\), [C399 v4 (6)](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) has matrix size one.

### The central idempotents and the index

We give the transfer argument for any \(G\in\mathcal B\) with \(d(G)<\infty\).
By [C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) every central idempotent \(e\) of \(D_G=R_G\) is a projection in \(\mathcal N(G)\) and has Fourier support in the subgroup \(\Delta\) of elements with finite conjugacy class.
Let \(T\) consist of the torsion elements of \(\Delta\).
It is a finite normal subgroup by [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
In fact
\[
                             e\in\mathbb CT.                         \tag{5}
\]
Indeed \(e\in R_\Delta\) by [C399 v4 (3)](Yin_C_A0399_v4.md#the-two-operations) and its conclusion 3 for all subgroups.
Thus \(e\in R_W\) for a finitely generated \(W\le\Delta\), and is central there.
The center \(Z(W)\) has finite index by intersecting the centralizers of the generators.
It is finitely generated, for example by rewriting words with finitely many coset representatives.
Each infinite-order element \(w\in W\) has an infinite-order power in \(Z(W)\).
A unitary character of this finitely generated abelian group detects the power by the structure theorem.
Inducing the character up to \(W\) gives a finite-dimensional unitary representation detecting \(w\), since the induced representation contains that character on restriction.
As \(d(W)\mid d(G)\), [C412 (2)–(3)](Yin_C_A0412_v1.md#finite-dimensional-unitary-representations) proves (5).

Let \(T\le L\le G\) have index \(m=[G:L]<\infty\), and assume \(I(L)=K_0(D_L)\).
The [coset map of C399 v4](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) takes \(D_G\) to \(M_m(D_L)\) and multiplies unnormalized trace by \(m\) on projections.
Apply this map to a matrix projection \(q\) supported on a primitive central idempotent \(e\) of \(D_G\), and extend scalars from \(D_L\) to \(D_G\).
By (5) we have \(e\in D_L\).
It is central in \(D_G\), so it acts as the diagonal matrix with entries \(e\) on the coset coordinates, even if \(L\) is not normal.
The resulting class is consequently in the same simple block as \([q]\), with \(m\) times its trace since subgroup inclusion preserves trace.
The trace is injective on the class group of this block, an infinite cyclic group with positive trace on a minimal right ideal.
Thus the class equals \(m[q]\).
The class lies in \(I(G)\) because the intermediate class lies in \(I(L)\).
Such projection classes generate \(K_0(D_G)\), since a matrix idempotent has the same image as its range projection over a regular closure, and projections split by the central blocks.
This proves
\[
                         m\,K_0(D_G)\subseteq I(G).                  \tag{6}
\]

### The indices in the applications

For each chain in (3), \(K\le G_{\mathcal F}\) by hypothesis.
Applying (2) to \(G_{\mathcal F}\) gives \(I(G_{\mathcal F})=K_0(D_{G_{\mathcal F}})\) and \(d(G_{\mathcal F})=\ell(G_{\mathcal F})\).
Finite-index transfer [C399 v4 (4)](Yin_C_A0399_v4.md#the-two-operations) gives \(d(G)<\infty\) and the upper bound by each \(m_{\mathcal F}\ell(G_{\mathcal F})\).
Membership in \(\mathcal B\) gives the ring assertion.
The lower divisibility follows from finite subgroup averaging projections.
Every \(t\in T\) centralizes a subgroup of finite index in \(G\).
Its intersection with any \(K_i\) has finite index in both \(K_i\) and \(tK_i t^{-1}\), so \(T\le G_{\mathcal F}\).
We may therefore use (6) for each chain and take integer linear combinations, giving (3).
The last divisibility follows from \(\ell(G_{\mathcal F})\mid\ell(G)\).
When \(c=1\) use the same projective implication as in (2).

In the permutation case, every finite subgroup of \(K\) fixes a tuple after subdivision in each factor.
The stabilizer of any such tuple has a subgroup of index at most \(2^l\) fixing an old tuple by fixing the old endpoints of each subdivided edge.
This proves \(\ell(K)<\infty\), hence \(\ell(G)<\infty\) by finite index.
Write \(H_i\) for the stabilizer in \(K\) of a chosen vertex of factor \(i\).
For an ordered list \(i_1,\ldots,i_{l-2}\) as stated, take \(K_j=\bigcap_{h=1}^j H_{i_h}\) and the action on factor \(i_{j+1}\) for \(j<l-2\).
Conjugation by \(K\) preserves the classes and the restricted vertex stabilizers are commensurable with the indicated next intersections.
The final pair stabilizers are finite by hypothesis.
The group fixing the ordered list lies in \(G_{\mathcal F}\), since \(K\) is normal and changing the chosen vertices preserves commensurability.
Thus \(m_{\mathcal F}\) divides the orbit size of the list.
When every list can be used, \(c\) divides the sum of those orbit sizes taken once per orbit, which is \(l!/2\).
For three trees a preserved class gives a chain of length one with \(m_{\mathcal F}=1\).

To compare the hypotheses, take \(K\) to be the direct product of three free groups of rank two and let an involution exchange the last two factors.
The semidirect product satisfies (2) by fixing the first class in the product of the Cayley trees.
Even a finite-index subgroup of this group cannot act componentwise on two trees with finite pair stabilizers.
Indeed it contains \(\mathbb Z^3\) by taking powers of infinite-order elements in the three factors.
After subdivision, on each tree this abelian group fixes a vertex or preserves a line and acts on it by translations.
For the first alternative, if all its generators fix vertices, their commuting actions preserve one another's fixed subtrees.
Taking the nearest point to a fixed vertex in a previously obtained common fixed subtree gives a common fixed vertex by induction.
Otherwise the axis of a translating generator is invariant and no element commuting with the translation reverses it, by the [axis calculation in C441](Yin_C_A0441_v1.md#argument).
At most two integer translation homomorphisms leave a common kernel containing an infinite cyclic group fixing a vertex pair.
This contradicts finiteness.
The example distinguishes the hypotheses from those of C670, without claiming a previously undecided rank for this group.
The case of a cyclic permutation of three distinct classes of orbit size three still allows the factor three in (4) unless another chain or the finite subgroup orders in (3) eliminate it.

## Current assessment

[Selected decision](#decision-reviewed-commensurability-chains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:24 |
| status | open |
| reason | The argument constructs actions in finitely generated subgroups, then combines projective induction using the finite subgroup supporting all central idempotents. The hypotheses on the successive stabilizers, the equivariance up to bounded distance and the integral index calculation require review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A chain](#a-chain) | Invariant commensurability classes on the initial part and unrestricted finite extension at the pair of final trees. |
| statement | [Combining different chains](#combining-different-chains) | Index bounds on the projective cokernel and on denominators. |
| statement | [Permutations of trees](#permutations-of-trees) | Ordered choices, their orbit counts and the three-factor case. |
| argument | [Argument](#argument) | Tree construction, graph induction, central idempotents and finite-index calculation. |
| dependency | [C670](Yin_C_A0670_v1.md#statement) | The arbitrary finite overgroup of an action on a pair of trees with uniformly bounded finite pair stabilizers. |
| dependency | [Mosher, Sageev and Whyte](../literature/pdf/MSW03--arxiv-v2.pdf#page=4) | Theorem 1 and the remark on pp. 118–119 for the cobounded quasi-action on a bounded valence bushy tree. |
| dependency | [C441](Yin_C_A0441_v1.md#groups-quasi-isometric-to-a-product-of-two-bushy-trees) | Vertices of a metric tree and the [axis calculation](Yin_C_A0441_v1.md#argument) for the example. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction) | The graph of groups of the tree action, using Diekert and Weiß, Theorem 3.19. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | Membership and subgroup closure, all incidence comparisons, ring and trace conclusions, directed unions and coset representation. |
| dependency | [C398 (4)](Yin_C_A0398_v1.md#conclusions) | Projective generation for the graph of regular closures. |
| dependency | [C412](Yin_C_A0412_v1.md#finite-dimensional-unitary-representations) | Fourier support and its restriction on a finitely generated subgroup of the subgroup of finite conjugacy classes. |
| dependency | [C640](Yin_C_A0640_v1.md#rings-and-trace-groups) | Definitions and [the use of induction on classes](Yin_C_A0640_v1.md#from-ordinary-projective-induction-to-the-sharp-denominator). |
| dependency | [KLS17](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) | The projective implication in Theorem 3.7 for the actual semisimple division closure. |

### Decision reviewed-commensurability-chains

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:31 |
| status | proved |
| reason | The argument and independent review give integral induction from finite subgroups through the successive stabilizers. The index transfer works on each simple summand and applies also to nonnormal subgroups. The three-tree application bounds the remaining possible divisor without asserting that it occurs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A chain](#a-chain) | Invariant commensurability classes on the initial part and unrestricted finite extension at the pair of final trees. |
| statement | [Combining different chains](#combining-different-chains) | Index bounds on the projective cokernel and on denominators. |
| statement | [Permutations of trees](#permutations-of-trees) | Ordered choices, their orbit counts and the three-factor case. |
| argument | [Argument](#argument) | Tree construction, graph induction, central idempotents and finite-index calculation. |
| dependency | [C670](Yin_C_A0670_v1.md#statement) | The arbitrary finite overgroup of an action on a pair of trees with uniformly bounded finite pair stabilizers. |
| dependency | [Mosher, Sageev and Whyte](../literature/pdf/MSW03--arxiv-v2.pdf#page=4) | Theorem 1 and the remark on pp. 118–119 for the cobounded quasi-action on a bounded valence bushy tree. |
| dependency | [C441](Yin_C_A0441_v1.md#groups-quasi-isometric-to-a-product-of-two-bushy-trees) | Vertices of a metric tree and the [axis calculation](Yin_C_A0441_v1.md#argument) for the example. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction) | The graph of groups of the tree action, using Diekert and Weiß, Theorem 3.19. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | Membership and subgroup closure, all incidence comparisons, ring and trace conclusions, directed unions and coset representation. |
| dependency | [C398 (4)](Yin_C_A0398_v1.md#conclusions) | Projective generation for the graph of regular closures. |
| dependency | [C412](Yin_C_A0412_v1.md#finite-dimensional-unitary-representations) | Fourier support and its restriction on a finitely generated subgroup of the subgroup of finite conjugacy classes. |
| dependency | [C640](Yin_C_A0640_v1.md#rings-and-trace-groups) | Definitions and [the use of induction on classes](Yin_C_A0640_v1.md#from-ordinary-projective-induction-to-the-sharp-denominator). |
| dependency | [KLS17](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) | The projective implication in Theorem 3.7 for the actual semisimple division closure. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=102) | The structure theorem invoked in the proof of (5) is II, §2, Theorem 2.1, p. 76 for the finitely generated abelian center. |
| support | [Mosher, Sageev and Whyte](../literature/pdf/MSW03--arxiv-v2.pdf#page=14) | The uniform composition bound in §3.1 and finite generation in §3.2 at the use of Theorem 1. |
| review | [R640](../audits/reviews/Yin_R_A0640_v1.md#finding) | All hypotheses and steps of (2)–(6), the transfer, source uses and comparison with the two-tree setting. |
