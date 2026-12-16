---
author: Yin
---

# Rank denominators on mixed products, graph products and finitely presented overgroups

On 16 December 2026 UTC I investigated [the product question in S47](../strategies/Yin_S_A0047.md#question-and-criterion) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract).
For a product \(G\times Y\) the [calculation in C702 (12)](Yin_C_A0702_v1.md#the-intermediate-hnn-extensions) uses finite quotients separating elements of \(G\) with finite conjugacy class.
Here we use all finite powers in the hypothesis, with no restriction on the finite quotients.
The key is to add sufficiently many commuting copies of each group to the smaller side of an inclusion.
Every particular input projection leaves all but countably many copies unused.
This permits exact comparisons of filtrations, even without a denominator bound.

## Statement

Use the rings \(M_J,U_J,D_J,R_J,E_J\), the rank group \(\Lambda(J)\), its denominator \(d(J)\), and equality of filtrations as in [C746](Yin_C_A0746_v1.md#statement).
In particular ranks refer to **complex** matrices in the left regular representation, with the canonical trace summed on matrix diagonals.
Let \(\mathscr G=(G_i)_{i\in I}\) be any set-indexed family of discrete groups.
Let \(\mathcal H\) be the smallest class containing this family and the trivial group, closed under isomorphisms and the following operations.

* Take subgroups or directed unions.
* Take graph products over arbitrary simple graphs, allowing repetitions.
  The group is the free product of the vertex groups with the added relations that groups at adjacent vertices commute.
  In particular the operation includes free products and restricted direct products.
* Take any group with a normal subgroup already in the class and free quotient of arbitrary rank.

For any discrete group \(Y\) put
\[
  B_\kappa=Y\times\bigoplus_{i\in I}G_i^{(\kappa)},\qquad
  d_* =d(B_{\aleph_0}) .
\]
The superscript in parentheses denotes the direct product with finite supports.
Thus \(d_*\) is the least common multiple of the denominators of
\[
               Y\times G_{i_1}\times\cdots\times G_{i_r}
                       \quad(r\ge 0,\ i_j\in I),                     \tag{1}
\]
including repetitions and with infinity allowed.
Indeed every matrix is over a finite subproduct, and all these products embed.
The same reasoning gives \(d(B_\kappa)=d_*\) for every infinite \(\kappa\).

1. For uncountable \(\kappa\), let \(B=B_\kappa\).
   For every \(H\in\mathcal H\) the filtrations are equal for
   \[
                                  B\le B\times H.                    \tag{2}
   \]
   This needs no assumption on \(Y\), ranks or torsion.
2. Suppose \(d_*<\infty\).
   For every infinite \(\kappa\) and \(H\in\mathcal H\),
   \[
       \Lambda(B_\kappa\times H)=\Lambda(B_\kappa),\qquad
       K_0(R_{B_\kappa})\xrightarrow{\ \simeq\ }K_0(R_{B_\kappa\times H}).
                                                                         \tag{3}
   \]
   The primitive central block projections are the same in these two regular rings and are supported on \(Y\), and the matrix size on each block is unchanged.
   We make no assertion that the division rings on the blocks are unchanged.
   In particular
   \[
                d(Y\times H)\ \text{divides }d_*.                   \tag{4}
   \]
   In fact there is one finite product \(L_0\) of the \(G_i\), possibly empty, such that for every \(H\in\mathcal H\) and **any** embedding \(L_0\hookrightarrow H\), passing from \(Y\times L_0\) to \(Y\times H\) preserves the rank group of \(B_{\aleph_0}\), induces an isomorphism on \(K_0\) of the regular closures and preserves the block projections and sizes.
   The choice of \(L_0\) may depend on \(Y\) and the initial family.
   If \(H\) contains \(\bigoplus_iG_i^{(\aleph_0)}\), there is equality in (4), and (3) and its block assertions also hold for the inclusion
   \[
                              B_{\aleph_0}\le Y\times H              \tag{5}
   \]
   given by **any** such embedding and the identity on \(Y\).
   For both (3) and (5), equality of the division and regular closures passes from the smaller group to the larger one.
   Equality of denominators in (5) holds also at infinity.
3. For every countable group \(G\) there is one two-generated group \(P\) containing \(G^{(\aleph_0)}\) such that, for **every** discrete \(Y\) and every \(j\ge1\),
   \[
         d(Y\times P^j)
             =\operatorname{lcm}_{r\ge0}d(Y\times G^r).              \tag{6}
   \]
   When finite, the comparison (5) applies with \(H=P^j\).
   One can take \(P\) finitely presented when \(G\) has a countably generated recursive presentation.
   The construction retains torsion-freeness, diffuseness and left orderability of \(G\) separately.
   In particular integral ranks on every power of \(G\) are equivalent to integral ranks on \(P\) alone, and also to integral ranks on every power of \(P\).
   One can instead start with a countable family of countable groups and use the least common multiple in (1), with the corresponding restricted product in place of \(G\) for the presentation and group hypotheses.

There is no sign assumption on any determinant in these assertions.
A bound for just one power of \(G\) does not give the right side of (6) by this proof.

## Moving coordinates in a direct product

Fix \(i\) and an uncountable \(\kappa\).
The filtrations for \(B_\kappa\le B_\kappa\times G_i\) are equal.
Indeed take an input projection \(p\) over \(M_{B_\kappa}\).
Each of its finitely many entries has square-summable Fourier coefficients and so has countable support, and every group label uses finitely many coordinates.
Thus interchanging the extra \(G_i\) with any one of uncountably many unused copies in \(B_\kappa\) fixes \(p\).
These permutations preserve the trace and act by automorphisms on the indicated rings by relabeling the regular representation.

For each projection \(W\) over \(R_{B_\kappa\times G_i}\), all its entries use only finitely many group elements in their regular expressions.
Indeed finite expressions using addition, multiplication, adjoints and relative inverses constitute the regular closure, as in [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
Swap the extra coordinate with a copy unused by both the expressions and \(p\).
The resulting projection belongs to \(R_{B_\kappa}\), since the actual relative inverses are preserved under subgroup inclusion.
Its value
\[
                       \operatorname{tr}(W\wedge p)-t\operatorname{tr}W
\]
is unchanged at every \(0<t<1\).
The supremum over projections of the regular ring is that over its rank closure, by [C417, approximation and continuity of meets](Yin_C_A0417_v1.md#operations-and-limits).
Hence the value functions agree, which suffices by [C417 (9)–(10)](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice).
This also works with any further direct factor on both sides by including it in \(Y\).

## Keeping the projective classes

Suppose \(d_*<\infty\).
All regular rings in the following direct product comparisons are semisimple Artinian by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
We use two observations.

First consider the inclusion of two products of the form \(B_\kappa\le B_\lambda\) for infinite cardinals \(\kappa\le\lambda\), using coordinate inclusions separately at every \(i\).
The same argument allows just the adjunction of one further copy of one type.
Every primitive central block projection of the larger regular ring is central in the larger von Neumann algebra, since it is bounded and commutes with the group.
It is permuted within a finite set by permutations of the copies of each type.
But it has Fourier support in a finite collection of coordinates outside \(Y\), by a finite regular expression.
If one coefficient uses any such coordinate, permutations moving that coordinate to infinitely many fresh copies give infinitely many different projections.
This proves support on \(Y\).
It also puts the projection in the smaller regular ring, by moving all coordinates in its expression into the smaller group while fixing \(Y\).
Conversely the smaller block projections are supported on \(Y\) by the same reasoning, so are central in the larger ring too.
The two block decompositions agree.

For a finite matrix idempotent over the larger regular ring, move its expression in the same manner.
This preserves its projective class in the larger ring.
Indeed the automorphism preserves each block, and on a matrix ring over a division ring the projective class is determined by the dimension over the division ring.
Equivalently, on each block the induced automorphism of \(K_0=\mathbb Z\) fixes the nonzero class of the unit.
Thus extension of scalars is surjective on \(K_0\).
It is injective because the different blocks remain separate, and each summand maps by a positive integer.
Each such integer is therefore one.
In particular the number of copies of a primitive right ideal in the unit of each block, its matrix size, is unchanged.

Second, in a chain of inclusions \(R_0\subseteq R_1\subseteq R_2\) of these semisimple Artinian rings suppose the endpoint block projections agree, belong to \(R_0\) and are central in \(R_2\), and \(K_0(R_0)\to K_0(R_2)\) is an isomorphism.
Each primitive idempotent of \(R_0\) stays primitive in \(R_2\) by the preceding positive generator calculation, hence in \(R_1\).
Matrix units of \(R_0\) keep these idempotents equivalent within each block in \(R_1\).
They still sum to its identity on that block, proving that there is no further block there and the same size occurs.
Thus the two individual maps on \(K_0\) are isomorphisms with the same block projections.
In this application intermediate group regular rings are semisimple Artinian by subgroup inclusion and the finite denominator of the endpoint.

More generally if all old central block projections remain central and there is a surjection on \(K_0\), there is an isomorphism with the same blocks and sizes.
In fact each old central block accounts for a disjoint nonempty set of new blocks.
A single positive generator cannot surject onto the sum of two or more copies of \(\mathbb Z\), and a surjection onto one copy is multiplication by one.
For regular closures as here, surjectivity also implies equality of the additive rank groups, since the trace dimensions of projectives give precisely these groups by C399 v4.

## Deleting vertices

First prove (2) and the assertions of (3) for uncountable \(\kappa\) and a single graph product \(H\) of the original groups.
The trivial group may also be used as a vertex group.
In a finite graph we prove in addition equality of filtrations between \(B\times H_T\) and \(B\times H\) for the group \(H_T\) on every induced subgraph \(T\).
The empty graph starts the induction.
Remove any vertex \(v\), with group \(A\), and write \(D\) for the remaining graph product and \(L\le D\) for the product on the neighbors of \(v\).
By the defining relations, with the indicated subgroups embedded by the retractions deleting other vertices,
\[
           B\times H=(B\times D)*_{B\times L}(B\times L\times A).   \tag{7}
\]
This is the [vertex deletion of Berlai and Ferov](../literature/pdf/BF16--arxiv-v2.pdf#page=4) with a common direct factor, also used in [C744 v2](Yin_C_A0744_v2.md#deleting-one-vertex).
The left incidence has equality of filtrations by induction.
The right incidence has it by moving coordinates, with \(L\) as an additional direct factor.
Thus [C417, part 2](Yin_C_A0417_v1.md#conclusions) gives equality for \(B\times D\) in the group of (7).
For any proper \(T\) use \(v\) outside \(T\) and then transitivity with the induction on \(D\).

When \(d_*<\infty\) the left vertex has the same rank group as \(B\) by induction, so the edge ring is rank closed.
At the right vertex first pass to \(B\times L\) by induction, then adjoin \(A\) by the projective comparison for direct products with \(Y\times L\) playing the role of \(Y\).
Hence both vertex rings have finite denominator and receive all projective classes from \(R_B\).
By [C417 (5)](Yin_C_A0417_v1.md#conclusions) the new group has the same rank group, and [C398 (4)](Yin_C_A0398_v1.md#conclusions) gives surjectivity on \(K_0\) from \(R_B\).
The block projections of \(R_B\) remain central since the added group commutes with \(B\).
The projective comparison proves all the assertions in (3).

For a directed union of groups \(H_a\), if the assertions from \(B\) hold for every \(B\times H_a\), they hold for the union.
For equality of filtrations it is enough to compare the values for projections of the actual regular ring, and each expression is defined at some stage.
The same is true of every nullity and every matrix idempotent.
Thus when \(d_*<\infty\) the rank group stays the same and all projective classes come from \(R_B\), which suffices as before.
This proves the result for all graphs by the union of finite induced subgraphs.
Only equality for the subgroup \(B\) is used at the union.

## Closure under iteration

Fix the initial \(B\) with uncountable \(\kappa\).
Consider a set of groups for which every finite product \(L\) with repetitions satisfies (2) and, when \(d_*<\infty\), (3) with the block assertions.
The initial family with the trivial group has this property by the direct product arguments and transitivity.
We give details that allow the input groups at a subsequent stage to have been constructed by different operations.

For a graph product \(H\) with vertex groups from this set, form
\[
             B'=B\times\bigoplus_v H_v^{(\kappa)}
\]
using its vertex groups \(H_v\).
The assertions for \(B\le B'\) hold by the directed union argument.
Now apply the preceding proof for a single graph with this new family, using \(B\) as the common factor \(Y\).
It gives the assertions for \(B'\le B'\times H\).
In particular when \(d_*<\infty\) the new initial denominator \(d(B')\) is \(d_*\).
By transitivity the assertions hold from \(B\) to \(B'\times H\).
Pass to the intermediate group \(B\times H\), using [comparison of the trial sets](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) and the intermediate-ring observation.
Finite products of these graph products are themselves graph products, by joining the graphs with all edges between distinct graphs.

The assertions also pass from a normal subgroup \(L\) to an extension \(H\) with free quotient.
For \(B\times L\le B\times H\) use the one-vertex graph with whole vertex edge groups in [C746](Yin_C_A0746_v1.md#filtrations-and-projectives).
This gives filtration equality and, at finite denominator, the same rank group and surjectivity on \(K_0\).
Composition from \(B\) and centrality of its block projections give (3).
Products of finitely many extensions of this kind have a finite series above the product of the kernels, with free successive quotients, by adjoining one factor at a time.
Subgroups use the intermediate comparison, and products of finitely many directed unions use the directed system of products of stages.

Explicitly one may start at the initial family and at each successor take subgroups of directed unions of groups obtained from graph products of preceding groups by a finite series of free quotients.
Use isomorphism copies throughout and take unions at limit ordinals.
At every stage the assertions hold for every finite list with repetitions by the preceding arguments.
The proof for a set of vertex groups only needs its finite lists, even if the whole stage is a proper class.
Any set of groups used in an operation occurs within one common stage by taking a supremum of ordinals.
This proves (2) and (3) at uncountable \(\kappa\).

## The smaller products

Under \(d_*<\infty\), embed \(B_{\aleph_0}\times H\) between \(B_{\aleph_0}\) and \(B_\kappa\times H\) for uncountable \(\kappa\).
The direct product comparison and (3) give the endpoint isomorphism and identical blocks.
The intermediate-ring argument gives (3) for the countable set of copies as well.
Subgroup restriction gives (4).

Given the embedding in (5), compare the two copies of \(B_{\aleph_0}\) in \(B_{\aleph_0}\times H\), one using the original coordinates and the other using those in \(H\).
They share \(Y\), and together form \(Y\) times two independent restricted products.
From **either** copy to this common subgroup the direct product comparison gives identical blocks and an isomorphism on \(K_0\).
From the original copy to the full group (3) gives the same conclusions.
It follows by composition and the intermediate-ring comparison that the second copy also has these conclusions in the full group and then in its intermediate subgroup \(Y\times H\).
This gives (5).
For a group of finite denominator the condition \(D=R\) is equivalent by [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) to membership of all the central block projections in \(D\).
These projections persist and division closures respect subgroup inclusion, proving the implication in the statement.
At infinite denominator (5) forces infinite denominator by subgroup inclusion alone.

## A finite product suffices at finite denominator

The ring \(R_{B_{\aleph_0}}\) has finitely many blocks, each of finite size.
Choose complete systems of matrix units for these blocks.
Their regular expressions use finitely many coordinates outside \(Y\), giving a finite product \(L_0\) on precisely those coordinates.
In \(R_{Y\times L_0}\) the same diagonal idempotents must be primitive since they are primitive in the larger ring.
The block identities are central, the matrix units keep the idempotents equivalent within each block, and their sum over all blocks is the identity.
Thus from \(Y\times L_0\) to \(B_{\aleph_0}\) the comparison gives identical blocks and sizes and an isomorphism on \(K_0\).

Now embed \(L_0\) in \(H\) and work in \(B_{\aleph_0}\times H\).
The subgroup formed from \(B_{\aleph_0}\) and this copy of \(L_0\) just adds finitely many coordinates of the original types.
It has the same block projections and \(K_0\) by the direct product comparison.
In this subgroup swap the original coordinates of \(L_0\) with the added ones, using the given embedding.
The block projections are supported on \(Y\) and hence fixed, and the original finite system of matrix units is taken to a system in the new \(Y\times L_0\).
It follows that the new \(Y\times L_0\) also has identical blocks and sizes and maps isomorphically on \(K_0\) to that subgroup, hence to \(B_{\aleph_0}\times H\) by (3).
Use \(Y\times H\) as intermediate group.
This proves the finite product assertion and in particular the rank group equality.
It supplies no recipe for finding \(L_0\) without the structure of the original regular closure.

## A group working for every direct factor

For countable \(G\) use \(G^{(\aleph_0)}\) as input to [C746](Yin_C_A0746_v1.md#statement).
It has a countably generated recursive presentation whenever \(G\) has one, by enumerating the presentations on disjoint lists and all cross commutations.
The resulting finitely generated group belongs to \(\mathcal H\) for the initial family consisting of \(G\) alone.
Indeed the initial restricted product is allowed, and at each HNN step [C746 (4)–(5)](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) uses a free product of copies followed by a finite series of free quotients.
The final two free generators also use a free product.
This construction preserves finite presentation in the recursive case in the sense that it supplies a finitely presented output.

Now use the **finitely generated** construction of [C745](Yin_C_A0745_v1.md#finite-presentation).
Its first corrected embedding and its last two generators use subgroups, finite powers and extensions by an infinite cyclic group, all in \(\mathcal H\).
Finite presentation passes in the stated case.
The order and torsion properties pass by C746 and [C745](Yin_C_A0745_v1.md#which-properties-pass), starting with the restricted product by the corresponding product properties.
Every \(P^j\) belongs to \(\mathcal H\) and contains the initial restricted product, so (5) proves (6) at every \(Y\).
For a countable family first take \(G=\bigoplus_i G_i\).
Its countably many copies give exactly the required restricted product after reindexing.
The assumption on a recursive presentation is on this single \(G\), for example when presentations of the family are given uniformly.

The direct product hypothesis here is stronger than integrality of each separate input.
The construction removes the additional determinant hypothesis in the [general countable integrality assertion of C745](Yin_C_A0745_v1.md#statement) for the existence of a two-generator embedding preserving integral ranks on powers.
We have not obtained the simultaneous hyperlinear or determinant comparisons of that construction for the present \(P\).
The graph product argument uses the presentation identity in Fact 2.2 at the [checked scope of the source](../audits/literature/BF16/readme.md#yin), with both incidences verified here.
The comparisons at uncountable products use the actual rank closures and no separability of a Hilbert space.

## Current assessment

[Selected decision](#decision-reviewed-mixed-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T05:06 |
| status | open |
| reason | Verify the change of family in the graph argument, the passage through intermediate regular rings and the distinction between the bounded denominator and unrestricted assertions. The uniformity in (6) requires a single embedding independent of the second factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the universal quantifier on the second factor in (6), the finite subproduct in part 2 and the two countability conditions. |
| argument | [Coordinates](#moving-coordinates-in-a-direct-product) | Arbitrary matrix inputs, countable support, approximation and equality of filtrations. |
| argument | [Blocks](#keeping-the-projective-classes) | Central block projections, class maps and the intermediate comparison. |
| argument | [Graphs](#deleting-vertices) | Both incidences in (7), finite graph induction, the projective comparison and directed unions. |
| argument | [Iteration](#closure-under-iteration) | Change of the initial family, intermediate products, free quotients, finite lists and all stages. |
| argument | [Countable products](#the-smaller-products) | Arbitrary embeddings into the second factor, both denominator cases, and passage of equality of closures. |
| argument | [Finite products](#a-finite-product-suffices-at-finite-denominator) | The same finite set of coordinates for all overgroups in the class, and arbitrary embeddings. |
| argument | [Embedding](#a-group-working-for-every-direct-factor) | Every second factor, all powers, orders, countable families and the conditions for finite presentation. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 2 for the graph (7) and whole-vertex loops. |
| dependency | [C417 continuity](Yin_C_A0417_v1.md#operations-and-limits) | Approximation, continuity of meets and rank closedness at finite denominator. |
| dependency | [C417 comparison](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Equality of value functions and intermediate groups. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Actual rings, trace groups and semisimplicity. |
| dependency | [C398](Yin_C_A0398_v1.md#conclusions) | Formula (4) for the actual vertex and graph regular rings. |
| dependency | [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Central projection criterion at finite denominator. |
| dependency | [C746](Yin_C_A0746_v1.md#statement) | Existence of the finitely generated or finitely presented input, group properties and the construction via (4)–(5). |
| dependency | [C746 loops](Yin_C_A0746_v1.md#filtrations-and-projectives) | The whole edge images for a free quotient. |
| dependency | [C745](Yin_C_A0745_v1.md#finite-presentation) | The construction on a finitely generated input, finite presentation and preservation of orders, torsion-freeness and diffuseness. |
| support | [BF16](../literature/pdf/BF16--arxiv-v2.pdf#page=4) | Fact 2.2 for the deletion amalgam. |
| support | [C702](Yin_C_A0702_v1.md#the-intermediate-hnn-extensions) | The earlier product test under finite quotient separation. |
| support | [C744 v2](Yin_C_A0744_v2.md#deleting-one-vertex) | Deletion for the different test of stable finiteness. |

### Decision reviewed-mixed-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-16T05:13 |
| status | proved |
| reason | Moving unused coordinates gives agreement for the rank closure and fixes the block projections at finite denominator. The independent review confirms passage to arbitrary iterations, a finite product uniform over the indicated embeddings and a single group working for every direct factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, the universal quantifier on the second factor in (6), the finite subproduct in part 2 and the two countability conditions. |
| argument | [Coordinates](#moving-coordinates-in-a-direct-product) | Arbitrary matrix inputs, countable support, approximation and equality of filtrations. |
| argument | [Blocks](#keeping-the-projective-classes) | Central block projections, class maps and the intermediate comparison. |
| argument | [Graphs](#deleting-vertices) | Both incidences in (7), finite graph induction, the projective comparison and directed unions. |
| argument | [Iteration](#closure-under-iteration) | Change of the initial family, intermediate products, free quotients, finite lists and all stages. |
| argument | [Countable products](#the-smaller-products) | Arbitrary embeddings into the second factor, both denominator cases, and passage of equality of closures. |
| argument | [Finite products](#a-finite-product-suffices-at-finite-denominator) | The same finite set of coordinates for all overgroups in the class, and arbitrary embeddings. |
| argument | [Embedding](#a-group-working-for-every-direct-factor) | Every second factor, all powers, orders, countable families and the conditions for finite presentation. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 2 for the graph (7) and whole-vertex loops. |
| dependency | [C417 continuity](Yin_C_A0417_v1.md#operations-and-limits) | Approximation, continuity of meets and rank closedness at finite denominator. |
| dependency | [C417 comparison](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Equality of value functions and intermediate groups. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Actual rings, trace groups and semisimplicity. |
| dependency | [C398](Yin_C_A0398_v1.md#conclusions) | Formula (4) for the actual vertex and graph regular rings. |
| dependency | [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Central projection criterion at finite denominator. |
| dependency | [C746](Yin_C_A0746_v1.md#statement) | Existence of the finitely generated or finitely presented input, group properties and the construction via (4)–(5). |
| dependency | [C746 loops](Yin_C_A0746_v1.md#filtrations-and-projectives) | The whole edge images for a free quotient. |
| dependency | [C745](Yin_C_A0745_v1.md#finite-presentation) | The construction on a finitely generated input, finite presentation and preservation of orders, torsion-freeness and diffuseness. |
| support | [BF16](../literature/pdf/BF16--arxiv-v2.pdf#page=4) | Fact 2.2 for the deletion amalgam. |
| support | [C702](Yin_C_A0702_v1.md#the-intermediate-hnn-extensions) | The earlier product test under finite quotient separation. |
| support | [C744 v2](Yin_C_A0744_v2.md#deleting-one-vertex) | Deletion for the different test of stable finiteness. |
| review | [R700](../audits/reviews/Yin_R_A0700_v1.md#finding) | Parts 1–3, mixed families, the uniform finite product and both infinite and finite denominators. |
