---
author: Yin
---

# Division, determinant class and bounds for marked graph products

## Finding

At 2026-12-22T18:20 UTC I independently reviewed for Yin the entire [C1294 v1 candidate](../../claims/Yin_C_A1294_v1.md#decision-initial) registered at 2026-12-22T18:17 UTC.
I worked in a separate agent context and took no part in proof development.
For this initial review I received the candidate locator and scope without proposer discussion, defenses or prior findings on the candidate.
I formed my findings from the statement, argument, applicable rules, mathematical inputs and [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) before consulting the reviews of the supporting claims.

The argument establishes both individual transfers, the family equivalences with repetitions and the uniform comparison (1) with its stated consequences.
In case 1 the allowed sets govern the original vertex marks as well as the returned marks.
I found no unresolved mathematical step in this scope.
This review makes no completion assessment for A0006.

### The first induction

Retractions onto induced subgraphs are defined on each vertex group and respect all the prescribed commutations.
Each finite matrix uses finitely many vertex groups.
Restriction to their graph product preserves the full singular law and rank by [right cosets](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), with the trace summed on matrix diagonals.
This also gives the finite-subset hypotheses from one full product for a finite graph.

The [deletion amalgam](../../claims/Yin_C_A0744_v2.md#deleting-one-vertex) imposes exactly the commuting relations involving \(v\) in addition to those of \(D\).
Both embeddings in \(P_0\) restrict to \(a\mapsto(a,1)\) on \(K\).
Making \(v\) adjacent to every other vertex removes at least one missing edge, keeping all the original vertex groups.
The complete graph requires only the given direct product hypothesis.

The separate automorphisms preserve the defining relations in both directions.
For a nonidentity free word one can choose a basis letter of which it is not a power.
After removing initial and final powers of that letter, the nonempty middle word separates the powers in its successive conjugates, giving infinitely many distinct conjugates.
Thus an element of \(P\) with finite \(F\)-orbit projects trivially to \(F\), and the independent action on \(G_v\) then forces that coordinate to be trivial.

For a nonneighbor \(i\), the stabilizer of the identity coset in \(D'/K_i\) is precisely \(K_i\), which commutes with \(G_i\).
This gives the map from \(D\) to the displayed semidirect product.
Changing a representative \(a\) to \(ak\) with \(k\in K_i\) leaves the reverse conjugation map unchanged.
Left translation on the cosets corresponds to conjugation by \(D'\), and the two composites fix \(D'\) and every generating copy.
The separate action on \(G_i\) preserves the coset sequence and keeps every syllable nontrivial.
Distinct values at any one syllable therefore give distinct reduced words, even though the same automorphism acts at all occurrences.
The deletion endomorphisms commute on the vertex generators and their product retains exactly \(K\).
Since \(F\) fixes \(K\) pointwise, both incidence images meet C1293 (2) with \(S=F\).

Every nontrivial finitely generated subgroup of \(F\) is free and maps onto \(\mathbb Z\).
Thus every finitely generated subgroup of \(P\) with finite abelianization lies in \(P_0\).
[C513](../../claims/Yin_C_A0513_v1.md#singular-matrices-and-the-group-consequences), part 1, gives division alone, and part 2 gives the additional determinant conclusion under its extra hypothesis.
The [compatible embeddings](../../claims/Yin_C_A1293_v1.md#compatible-embeddings) now have identity transporter and the same conjugation-stable field, so the two individual implications apply.
For the rank convention, [C1191 (7)](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) expresses scalar regular ranks as differences of matrix ranks over that field.
A nonzero scalar of integral rank has full support on both sides, hence is an affiliated unit.

### The induction for the finite list

Fixing the assignment of the \(d\) marks to vertices leaves at most \(d\) vertices and finitely many adjacency patterns.
A visit to \(v\) costs two crossings, including for an inverse letter.
Substituting the intervening words in the loops preserves their order and the original polynomial parameters.
In [C1293 (4)](../../claims/Yin_C_A1293_v1.md#uniform-comparison) the label choices consequently reduce to vertex occurrences and elements of \(F\).
In particular the selection bound there controls the number of subgroup labels regardless of their lengths.
The individual induction has already provided integral ranks on \(P\) over either allowed field.

In [C1271 (1)](../../claims/Yin_C_A1271_v1.md#statement) the tuple \(h\) of each included pair generates a nontrivial subgroup of finite abelianization and the tested square matrix is injective.
The subgroup projects trivially to \(F\) by the same indicability argument.
For each word in \(h\), moving the free labels to the right acts on a signed vertex occurrence by the product of the preceding free labels in order.
The action preserves its group and its allowed set, including under inverses.
The product of the free group labels in each such word equals the identity in \(F\).
This verifies equality after substitution in the entire test matrix and preservation of its logarithm over \(P_0\).
For excluded pairs the substituted loss can be added by nonnegativity, even if the discarded free component is nontrivial.

Numbering the transformed occurrences separately gives fixed word descriptions before any evaluation.
Every recursive call uses an induced subgraph of the graph for \(P_0\), hence strictly fewer missing edges.
Disjoint label positions allow the returned tests to coexist on one direct product of the original marked vertices, extending by identities in unused positions.
A complete graph uses \(X\) directly.
When there are no marks, the trivial product suffices.
Unions of the polynomial sets dominate all the separate heights, including at zeros, and finite sums and products of the constants suffice also for infinite losses.
This checks computability of the list and bounds without deciding which pairs to retain at a given marking.

### Repetitions and coefficient growth

A nonempty finite support in \(\mathbb Z\) has trivial translation stabilizer.
The single-position sets contain the identity and are invariant under translation and inversion.
The coordinate-zero retractions split the graph product inclusion, and a finite matrix on the enlarged direct product uses only finitely many positions in each vertex.
The repeated-product hypothesis therefore supplies case 1 there.

If the entire returned tuple has \(M\) marks, take one copy for each distinct occupied pair of vertex and position across all tests.
There are at most \(M\) such pairs, with \(M\) effectively bounded by the list construction.
Repeated marks at one pair share a copy.
If all \(M>0\) marks are trivial one may place them in a single factor from a marked vertex.
For \(M=0\) the empty product suffices.
The bound counts returned marks and need not be the original number \(d\).
In case 1 each marked vertex needs at most one copy.

Complete graphs give both family converses and the uniform converse for the stated marking lengths.
Substitution at bounded length gives finitely many templates and does not cover unbounded coordinate counts in the converse.
For integer coefficients of total absolute sum \(S\) before collection, every nonzero polynomial value has modulus at least one and all values and test coefficient sums are bounded by fixed powers of \(2+S\) times constants.
The resulting height and each transferred logarithmic cost are \(O(\log(2+S))\) at fixed shape, term count and vertex length.
With no parameters the height is a fixed constant.

### Source coverage

I found the source coverage sufficient at these uses.
I checked [BF16 v2, Fact 2.2](../../literature/pdf/BF16--arxiv-v2.pdf#page=4) for the deletion and [DW13 v3, Proposition 3.7 and Corollary 3.9](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), [Remark 3.13(ii)](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) and [Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) for the normal form and free subgroups.
The [reduced path test in C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) applies to a star with trivial edge groups on the finitely many copies in any word.
Two different reduced words give a nonempty reduced word after cancellation in their quotient.
I accepted these source results at statement and applicability depth.
I checked the project interfaces and reused [R456](Yin_R_A0456_v1.md#finding), [R1244](Yin_R_A1244_v1.md#finding) and [R1222](Yin_R_A1222_v1.md#finding) for the unchanged underlying proofs.
I did not re-audit the original source proofs or run the finite search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1294_v1.md#statement) | Both individual implications and family equivalences, (1), allowed markings, repetitions, bounded lengths and coefficient growth. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1294_v1.md#argument) | Whole argument including both inductions, centralizers, finite lists and the count of occupied pairs. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#deleting-one-vertex) | Deletion retractions, amalgam and faithful embeddings of the factors. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced loops for ordinary free products. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Division alone and with determinant class for the locally indicable quotient. |
| [Finding](#finding) | [C1293](../../claims/Yin_C_A1293_v1.md#statement) | Compatible embeddings, finite orbits, both individual conclusions and (4) with prescribed labels. |
| [Finding](#finding) | [C1271](../../claims/Yin_C_A1271_v1.md#statement) | Both fields, integral ranks, computable pairs, inclusion conditions and polynomial costs in (1). |
