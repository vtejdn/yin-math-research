---
author: Yin
---

# Stable finiteness of graph products and a finite presentation containing all direct powers

On 16 December 2026 UTC I investigated [the stable finiteness question in A0008](../tasks/Yin_T_A0008_v2.md#original-question) along [S46](../strategies/Yin_S_A0046.md#question-and-criterion).
The purpose is to keep an unbounded number of commuting copies of a group in a finite presentation while retaining its stable finiteness tests.
In the [graph-wreath construction of Kropholler and Martino](../literature/pdf/KM16--arxiv-v5.pdf#page=5), the graph only needs finitely many edge orbits for the finite presentation criterion.
We can use just one edge orbit and still have an infinite complete subgraph.
The vertex groups need not be locally embeddable in finite groups.

The independent reviewer of [v1](Yin_C_A0744_v1.md#statement) found that finite generation of the vertex group is essential for the relative assertion there and supplied the obstruction below.
This version keeps the group and ring assertions and gives the exact relative criterion.

## Statement

Let \(R\) be any associative ring with identity, with coefficients commuting with group elements.
For a group \(G\) consider the condition
\[
                 R[G^n]\text{ is stably finite for all }n\ge1.      \tag{1}
\]
Stable finiteness means that in every square matrix size \(AB=I\) implies \(BA=I\).

1. If \(N\triangleleft U\) and the augmentation ideal of \(RN\) has separated powers, stable finiteness of \(R[U/N]\) implies that of \(RU\).
   This works at each given size with direct finiteness at that size.
   It applies without finite generation to free products of free abelian groups for all \(R\), and to every group separated by finite \(p\)-group quotients for \(pR=0\).
   It also applies through a descending series of \(U\)-normal subgroups with these successive properties, taking intersections at limit ordinals.
2. Take a graph product \(K\) of groups \(G_x\) at the vertices of any simple graph, with commuting relations on every edge.
   If \(R[\prod_{x\in S}G_x]\) is stably finite for every finite subset \(S\) of the vertices, including the empty set, then \(RK\) is stably finite.
   If all the vertex groups are a given \(G\) and there is at least one vertex, (1) is equivalent for \(K\) and \(G\).
3. There is a fixed finitely presented group \(T=F\times F\) with \(F\) a finitely generated free group, and an action of \(T\) on a countable graph with a single vertex orbit, a single unoriented edge orbit, finitely generated vertex stabilizers and an infinite complete subgraph.
   Put \(K\) equal to the graph product of copies of an arbitrary group \(G\) over this graph, with \(T\) permuting the copies without twists.
   Then
   \[
                  J(G)=K\rtimes T
   \]
   contains the restricted direct product of countably many copies of \(G\).
   It is finitely presented over the given base vertex copy of \(G\) by adding finitely many generators and relations if and only if \(G\) is finitely generated.
   For **each** \(R\) and arbitrary \(G\) the following are equivalent.
   \[
       R[J(G)]\text{ is stably finite},\qquad
       R[J(G)^n]\text{ is stably finite for all }n\ge1,\qquad
       \text{(1) holds for }G .                                     \tag{2}
   \]
   It is torsion-free, diffuse or left orderable whenever \(G\) has the respective property.
   Thus for any finitely presented \(G\) the entire test (1) occurs as stable finiteness on a single finitely presented group containing all the original powers.

The first assertion compares with [Fisher, Gardam and Sánchez-Peralta, Theorem 6.1 and Claim 6.2, pp. 11–12](../literature/pdf/FGS26.pdf#page=11).
Their theorem assumes a finitely generated kernel separated by finite \(p\)-groups and a commutative ring of characteristic \(p\).
They pass to a characteristic finite-index subgroup of the kernel.
Here the finite quotients of \(N\) will only detect elements of \(RN\), and need not extend to \(U\).
No assertion of residual finiteness of \(U\) is made.

## Separated powers

Let \(I\) be the kernel of \(RN\to R\) given by summing coefficients.
Separated powers mean \(\bigcap_{j\ge1} I^j=0\).
The kernel of \(RU\to R[U/N]\) is \(I RU\) by grouping coefficients on the cosets \(N t\).
Since conjugation by \(U\) preserves \(I\), one has \((I RU)^j=I^j RU\).
The same decomposition into cosets shows that these ideals have zero intersection.
For \(AB=I_d\) over \(RU\) the idempotent \(P=I_d-BA\) is zero in the quotient by hypothesis.
Since \(P=P^j\), every entry lies in every power of the kernel ideal, proving \(P=0\).
For a descending series use this argument on the successive quotient maps starting with \(R[U/N]\).
At a limit stage a finite list of distinct labels modulo the intersection is already distinct at some earlier stage, so the defect cannot reappear.
For the conclusion on \(RU\) the series must end at the trivial group.

If \(pR=0\) and \(N\) is separated by finite \(p\)-groups, each nonzero element of \(RN\) has nonzero image in \(RB\) for such a quotient \(B\), by taking a finite product to separate its coefficients.
The augmentation ideal of \(RB\) is nilpotent, by [the finite group argument in C660](Yin_C_A0660_v1.md#filtered-regular-matrices) over the prime field and scalar multiplication by \(R\).
Indeed as an additive group the ideal consists of sums of coefficients times \(b-1\), and these differences commute with coefficients.
This proves separation in \(RN\).

For a free abelian group \(A\) write its group ring over \(\mathbb Z\) as Laurent polynomials in a basis.
Expand each basis element at \(1\), using \(x\mapsto1+X\) and \(x^{-1}\mapsto\sum_{j\ge0}(-X)^j\).
There is an injective expansion on group-ring elements with coefficients even in any abelian group, interpreted additively.
For a finite sum multiply by a monomial to clear negative powers.
The expansion of this monomial is a unit with integral coefficients and translation of polynomial variables by one has an integral inverse.
Only finitely many variables are involved.
The differences \(g-1\) for \(g\ne1\) in \(A\) form a basis of its integral augmentation ideal, and their expansions have zero constant coefficient.

For \(N=*_{i\in I_0}A_i\), with each \(A_i\) free abelian, take the same expansions with variables commuting inside a factor and no interchanges between different factors.
Monomials now have unique lists of consecutive nonconstant commutative blocks from alternating factors.
Series multiply by total degree, and \(R\) commutes with the variables.
The empty word and the products
\[
            (g_1-1)\cdots(g_m-1),\qquad
      1\ne g_j\in A_{i_j},\qquad i_j\ne i_{j+1}
\]
give an \(R\)-basis by the free product normal form.
Indeed the leading group word has length \(m\) and all the other terms have shorter syllable length.
Each displayed product expands into monomials with its exact list of factors.
For a fixed list the expansion is injective by applying the abelian calculation block by block.
Specifically, if all product coefficients vanish, fix all but one block of a monomial and use independence of the expansions of the differences in the remaining block, over the additive group of \(R\).
Repeat over the other blocks.
Thus the expansion of \(RN\) is injective.
Every entry of \(I^j\) has zero terms below degree \(j\), proving separation.
This includes the ordinary free group case of the Magnus expansion, for which the coefficient argument is needed here even in positive characteristic.

## Deleting one vertex

For a finite graph remove a vertex with group \(A\), let \(D\) be the graph product on the remaining vertices and \(L\le D\) that on its neighbors.
Then
\[
                    K=D*_{L}(L\times A).
\]
This follows immediately from the defining commuting relations and the retraction onto each induced subgraph.
See also [Berlai and Ferov, Fact 2.2, p. 4](../literature/pdf/BF16--arxiv-v2.pdf#page=4).
The canonical surjection \(K\to D\times A\) is injective on both vertex groups of this amalgam.
Hence its kernel is free, since it acts freely on the Bass–Serre tree.
The [tree argument in C740](Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) applies.
Use part 1 to pass from \(R[D\times A]\) to \(RK\).
Induction on the remaining graph with coefficient ring \(RA\) gives the needed hypothesis on \(R[D\times A]\), since every required finite product there is a tested product including the removed vertex.
For infinite graphs every finite computation lies on an induced finite subgraph, which embeds by deletion.
Powers are graph products by joining every two different copies of the vertex set by all possible edges.
This proves part 2 including the converse by subgroup inclusion in the repeated group case.

The same surjection also proves preservation of torsion-freeness, diffuseness and left orders for graph products by induction on a finite subgraph, since its kernel is free and the properties pass through extensions by [C740](Yin_C_A0740_v1.md#the-extension-and-its-action).
For an infinite graph use its embedding by all deletions into the product of its finite induced graph products.
An arbitrary product of diffuse groups is diffuse since any finite set can be distinguished on finitely many coordinates, also testing the two translates witnessing failure of extremality at each nonextremal point.
Left orders on products and their restriction to subgroups were recalled in C740.

## A graph with one edge orbit

We give the acting group explicitly up to the use of an embedding theorem.
Take the group of permutations of \(\mathbb Z\) generated by translation by one and the transposition of zero and one.
This contains all finitely supported permutations by taking translates of the transposition.
Trivial words can be enumerated since one can move translations to the end and multiply a finite list of finitely supported permutations.
By [Chiodo, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3), in the [scope used in C478](Yin_C_A0478_v1.md#one-fixed-group), this group embeds in a finitely presented group \(H\).
Only the existence of a finitely presented container for this one group is needed.
We do not require residual finiteness or any order on \(H\).

Take a finite presentation \(F\to H\) with \(F\) free of finite rank, and denote the quotient map by \(\pi\).
Use \(H\) as vertex set and join distinct \(x,y\) when \(x^{-1}y\) is conjugate in \(H\) to the three-cycle on \(0,1,2\).
This is symmetric since that cycle is conjugate to its inverse by a transposition.
The transpositions \(x_i=(0\,i)\) for \(i>0\) form an infinite complete subgraph, since \(x_i^{-1}x_j\) is a three-cycle for \(i\ne j\).
On \(H\) let
\[
                     (a,b)x=\pi(a)x\pi(b)^{-1}
                               \qquad ((a,b)\in F\times F).
\]
This is transitive on vertices.
On ordered pairs it changes the difference \(x^{-1}y\) by conjugation by \(\pi(b)\), and a choice of \(a\) can then send \(x\) to any specified vertex.
Hence all edges form one orbit.
The stabilizer of the identity is
\[
                 \{(a,b):\pi(a)=\pi(b)\}.
\]
It is generated by the diagonal pairs of free generators and \((r,1)\) for the finitely many defining relators \(r\).
Indeed conjugating by diagonal pairs generates \(\ker\pi\times1\) from the latter, and \((a,b)=(ab^{-1},1)(b,b)\).
For finitely generated \(G\), use one copy of this group at the identity vertex and a finite presentation of \(T\).
Impose commutation of the specified finite generators of \(G\) with the finite stabilizer generating list just found, and of those generators of \(G\) with a translate of that list of generators of \(G\) across one edge.
This is the [orbit presentation of C741](Yin_C_A0741_v1.md#graph-products-with-a-finite-set-of-edge-orbits), in agreement with [Kropholler and Martino, Theorem 2.4](../literature/pdf/KM16--arxiv-v5.pdf#page=6) for the absolute statement when \(G\ne1\).
The complete subgraph gives the required restricted product by deletion.
The order and torsion conclusions follow from part 2's kernel argument since \(T\) is left orderable.

## The relative obstruction

Suppose that \(G\) is not finitely generated but \(J(G)\) is presented over its base vertex copy by finitely many added generators and relations.
Write one nonidentity diagonal element of the stabilizer in those generators and elements of \(G\).
Take the finitely generated subgroup \(G_0\) of \(G\) generated by all elements of \(G\) in this word and in the added relations.
Use the same added generators and relations over \(G_0\) to define \(V\).
The composite \(G_0\to V\to J(G)\) is injective by the base vertex embedding.
Hence \(G_0\to V\) is injective.
By the presentations
\[
                            J(G)=G*_{G_0} V.
\]
The chosen stabilizer word lies in \(V\) and not in \(G_0\), since it projects to a nonidentity element of \(T\).
For \(g\in G\setminus G_0\), its commutator with this word is a reduced word with four syllables in the amalgam, hence nontrivial by [amalgam normal form](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
But the stabilizer centralizes the whole base vertex copy, a contradiction.
This proves the converse.

## All powers in one group

Assume (1) for \(G\).
To use [C701 (1)](Yin_C_A0701_v1.md#statement) for \(J(G)^n\), use the joined graph for the \(n\) copies.
A pointwise stabilizer \(L\) of a finite set of vertices is a subgroup of \(T^n\) and hence residually finite.
It acts trivially on those vertex groups.
For their finite graph product \(K_S\), part 2 gives stable finiteness over \(R\).
Consequently \(R[K_S\times L]\) is stably finite by taking a finite quotient of \(L\) separating the finitely many relevant labels in any alleged failure and using the finite regular representation as in [C740](Yin_C_A0740_v1.md#stable-finiteness-with-the-prescribed-twists).
The deletion criterion proves stable finiteness of \(R[J(G)^n]\).
Conversely stable finiteness already on \(J(G)\) restricts to all finite powers of \(G\) on the complete subgraph.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-power-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T04:31 |
| status | open |
| reason | The correction limits the finite relative presentation assertion to finitely generated vertex groups and proves its converse. Check both cases and all the unchanged ring and action properties. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three transfers, their ring and finite-generation hypotheses, and the equivalences (2) over a single group. |
| argument | [Ideal](#separated-powers) | Group extension, limits, arbitrary residually finite p-kernel in characteristic p, and expansion for arbitrary coefficient rings and free products of free abelian groups. |
| argument | [Deletion](#deleting-one-vertex) | Free kernel over one direct product, iteration with noncommutative coefficients, and order and torsion properties. |
| argument | [Action](#a-graph-with-one-edge-orbit) | Single edge orbit, infinite complete subgraph, point stabilizers and the presentation over a finitely generated vertex group. |
| argument | [Powers](#all-powers-in-one-group) | Deletion on the infinite graph and finite quotients of the pointwise stabilizer on every power. |
| dependency | [C660](Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence for the finite p-group algebra. |
| dependency | [C740](Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) | Order and residual finiteness of free groups, tree kernel and extensions. |
| dependency | [Chi14](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Theorem 2.2, embedding a specified recursively presented group. |
| dependency | [C741](Yin_C_A0741_v1.md#graph-products-with-a-finite-set-of-edge-orbits) | Relative presentation. |
| dependency | [C701](Yin_C_A0701_v1.md#statement) | Deletion criterion for the action on the vertex set. |
| support | [FGS26](../literature/pdf/FGS26.pdf#page=11) | Theorem 6.1 and Claim 6.2 in the finitely generated case with commutative coefficients. |
| support | [BF16](../literature/pdf/BF16--arxiv-v2.pdf#page=4) | Fact 2.2 for the deletion amalgam. |
| support | [KM16](../literature/pdf/KM16--arxiv-v5.pdf#page=6) | Graph-wreath finite presentation, Theorem 2.4. |
| argument | [Relative obstruction](#the-relative-obstruction) | Normal form and impossibility for a vertex group which is not finitely generated. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form for an amalgam. |

### Decision reviewed-power-tests

| Field | Value |
| --- | --- |
| date | 2026-12-16T04:50 |
| status | proved |
| reason | The proof gives the required separation for arbitrary coefficients in the stated cases and the tree kernel for each vertex deletion. The action has one edge orbit and an infinite complete subgraph. The independent review confirms both the finite presentation over a finitely generated vertex group and the obstruction for every other vertex group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three transfers, their ring and finite-generation hypotheses, and the equivalences (2) over a single group. |
| argument | [Ideal](#separated-powers) | Group extension, limits, arbitrary residually finite p-kernel in characteristic p, and expansion for arbitrary coefficient rings and free products of free abelian groups. |
| argument | [Deletion](#deleting-one-vertex) | Free kernel over one direct product, iteration with noncommutative coefficients, and order and torsion properties. |
| argument | [Action](#a-graph-with-one-edge-orbit) | Single edge orbit, infinite complete subgraph, point stabilizers and the presentation over a finitely generated vertex group. |
| argument | [Powers](#all-powers-in-one-group) | Deletion on the infinite graph and finite quotients of the pointwise stabilizer on every power. |
| dependency | [C660](Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence for the finite p-group algebra. |
| dependency | [C740](Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) | Order and residual finiteness of free groups, tree kernel and extensions. |
| dependency | [Chi14](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Theorem 2.2, embedding a specified recursively presented group. |
| dependency | [C741](Yin_C_A0741_v1.md#graph-products-with-a-finite-set-of-edge-orbits) | Relative presentation. |
| dependency | [C701](Yin_C_A0701_v1.md#statement) | Deletion criterion for the action on the vertex set. |
| support | [FGS26](../literature/pdf/FGS26.pdf#page=11) | Theorem 6.1 and Claim 6.2 in the finitely generated case with commutative coefficients. |
| support | [BF16](../literature/pdf/BF16--arxiv-v2.pdf#page=4) | Fact 2.2 for the deletion amalgam. |
| support | [KM16](../literature/pdf/KM16--arxiv-v5.pdf#page=6) | Graph-wreath finite presentation, Theorem 2.4. |
| argument | [Relative obstruction](#the-relative-obstruction) | Normal form and impossibility for a vertex group which is not finitely generated. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form for an amalgam. |
| review | [R695 v2](../audits/reviews/Yin_R_A0695_v2.md#finding) | All three assertions on the corrected input, including both directions of the relative criterion. |
| support | [BV10](../literature/pdf/BV10--arxiv-v1.pdf#page=1) | Classical generation of the Mihailova fiber subgroup. |
| support | [CR16](../literature/pdf/CR16--arxiv-v1.pdf#page=34) | Ordinary Magnus expansion and the order on a free group. |
| support | [AM15](../literature/pdf/AM15--arxiv-v3.pdf#page=22) | Corollary 5.13 on orders for graph products, passing between the two sides by inversion. |
