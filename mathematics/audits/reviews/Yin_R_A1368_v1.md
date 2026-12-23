---
author: Yin
---
# Simultaneous cyclic and malnormal quasiconvex coefficients

## Finding

At 2026-12-23T12:50 UTC I independently reviewed the full statement and argument of [C1412 v1 at its initial decision](../../claims/Yin_C_A1412_v1.md#decision-initial) for Yin.
I worked in a separate context, took no part in developing the proof and received the fixed proposal, its mathematical prerequisites at the uses below and the applicable rules.
I saw no proposer discussion, defense or earlier review of this proposal.
The proof establishes all three parts and the graph and subgroup conclusions.

### The enlarged class and the cyclic fields

Distinct maximal cyclic incidences on the ordinary side have trivial intersection even after conjugacy by uniqueness and the choice of representatives.
At \(W\) the absolute difference of two heights differs from the word distance for \(F\cup\{t,t^{-1}\}\) by at most one, and nonzero height gives finite index for the cyclic image.
Thus the second tree case of C1411 applies, including after the auxiliary vertex changes.
The ordinary groups enter the comparison of the two spaces in C1366 only by identical free models.
At \(W\) the signed sum of the incident heights weighted by the edge coordinates multiplies the class of the height loop in both models.
Its relative coordinate in the proper model is the nonzero regular representation of \(F\).
This keeps the boundary kernels equal.
The free trace and the residual orbit traces therefore give the bound \(L^{-1}\mathbb Z\) on the assembly image.
The action supplies surjectivity and reduced projection representatives via C1165, including for groups with torsion.
This uses the sharper image calculation of C1366, since the localized trace bound in C1165 alone would allow higher powers of primes.
Taking the identity input in C399 v4 (8) preserves the bound under each regular closure.

I checked both inductions of C1367 with the function sets defined over the enlarged class.
Every required ordinary element is a power of a primitive one.
Reducing to an incidence or adding a cyclic leaf preserves the old generators, and each realization of a function uses a fresh ordinary vertex with just one primitive incidence.
The finite extensions preserve the abelianization condition, including the second attachment using the even permutation.
The restrictions still apply to the same concave rank function because the enlarged groups before attaching the new leaves are amalgams over the old \(W\).
In the notation of C1367 the two denominator bounds divide \(Ln\) and \(Ln|D|\), respectively.
The rank increments give \(Ld\beta\in\mathbb Z\) for two consecutive \(d\), hence \(L\beta\in\mathbb Z\).
The endpoint argument with two primes gives \(Lr(1)\in\mathbb Z\).
The single ordinary vertex case has \(L=1\), and the cyclic vertex itself witnesses the reverse inclusion identifying the function field with \(E(\mathbb Z)\).

The resulting substitution rule suffices for the factorial union of C1368, rational scaling and the character twists.
The character with kernel \(C\) forces the largest optimizer onto \(C\), and the finite rotation projections give the direct sum in (2) for every finite index.
For the listed infinite cyclic groups, the new generator at each leaf fixes only that vertex because the edge image there is proper.
Any root preserves this singleton, giving primitivity even when the previous center was cyclic.
The different leaf orbits keep the next list nonconjugate.
At any finite stage the centralizer of a nonzero power of the chosen generator is exactly the current maximal cyclic group by C1411.
This proves both the required group intersection and the support assertion for the optimizer, since a finite conjugation orbit implies commutation with such a power.
The affiliated intersection and primitive formula then identify the field on the rational line.
One finite list suffices for all entries of a matrix or trial together with the cyclic input.
This gives the rank and comparison assertions for (3), whose generators are preserved by every group embedding in the class.

### Realizations, permutations and the graph

In \(G*_L A\) the turn through a vertex of type \(A\) uses two distinct cosets of \(L\) there.
Malnormality on that side kills the common stabilizer of the two edges, proving malnormality of \(G\) without any such assumption on \(L\le G\).
The case of no distinct translates is vacuous.
Transitivity and preservation of quasiconvex orbits now give a common realization for any pair in (4), with the same maps on the affiliated algebra of \(H\).
In each intersection inverses stay in \(U_H\) by preservation of supports and relative inverses.
Precomposition gives naturality, and the cyclic identification follows from agreement and C1126 (8).
The trivial group gives scalars.

For (5) successive attachments realize any finite collection of entries in one \(E^0(P)\), since the next subgroup needs only its preserved quasiconvex orbit on the old side.
Thus integral ranks and the cyclic trial bound pass to (5).
When the orbit of \(G\) is quasiconvex, this very \(P\) qualifies in (4) for \(G\), giving one inclusion, and the term indexed by \(G\) gives the other.
This includes the Cayley graph of a torsion-free word-hyperbolic group and gives invariance under automorphisms.

For a malnormal quasiconvex \(H\) the finite amalgams of copies still qualify in (4).
Their directed union of coefficient rings is a division ring, hence discrete for rank distance, and permutations take each stage ring onto the corresponding stage ring by (3).
Reduced words outside \(H\) can be carried into disjoint finite sets of factors whose amalgams intersect only in \(H\).
The largest optimizer is fixed even at a parameter with several maximizers.
The Fourier coefficients of each bounded entry are square-summable, so they vanish on every infinite orbit and the entry belongs to \(M_H\).
All entries belong to a common finite stage and therefore to \(B_H\).
This bounds the original trial by the maximum over \(B_H\), and the opposite inequality follows inside (5).
Equality of maximal values for all parameters gives agreement by C1126.
The argument also covers \(H=1\) and \(H=P\).

At every edge naturality gives the same ring under the prescribed identification.
The enlarged rings contain the corresponding regular closures, so the two local agreements give the support condition of C398 by C1126.
Formula (2) of C398 therefore gives integral ranks by division ring elimination at the vertices.
Neither proper powers on both sides nor overlapping incidences affect this argument.
Finite connected subgraphs with the required tree paths suffice for each matrix.
Finite subgroups fix vertices, and right cosets preserve ranks in every subgroup.
Thus the division criterion applies, the resulting division closure is already star-regular, and C131 gives the unrestricted test for every finite marking of a finitely generated subgroup.

I found no missing source input at the stated uses.
I relied on the accepted project results at the indicated interfaces, checking the adaptations above without re-auditing the original external proofs.
This finding concerns C1412 v1 only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1412_v1.md#statement) | All hypotheses, (1)–(5), naturality and agreement, examples, arbitrary graphs and all subgroup conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1412_v1.md#argument) | Whole proof from the enlarged rotation induction through both realizations, permutation invariance and graph localization. |
| [Finding](#finding) | [C1411](../../claims/Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Cyclic orbits, maximal cyclic groups, the bipartite trees and preservation of quasiconvex orbits in one-sided amalgams. |
| [Finding](#finding) | [C1366](../../claims/Yin_C_A1366_v1.md#decision-reviewed-edge-boundary) | Free and proper models, boundary kernels and assembly image trace with the new ordinary vertices. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Assembly surjectivity and projection traces for finite group-ring matrices on the new trees. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension group identity (8) for the actual regular closures. |
| [Finding](#finding) | [C1367](../../claims/Yin_C_A1367_v1.md#decision-reviewed-cyclic-rotations) | Both inductions, character restrictions, endpoint and field identification under the change of ordinary groups. |
| [Finding](#finding) | [C1368](../../claims/Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Rational scaling and twists, root stages, affiliated intersections, cyclic comparison and finite subgraphs. |
| [Finding](#finding) | [C1126](../../claims/Yin_C_A1126_v1.md#decision-reviewed-graph-coefficients) | Largest optimizers, equality of maxima, intersection and edge support for enlarged coefficients. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Hypothesis (H) and stable vertex trace formula (2). |
| [Finding](#finding) | [C399 v2](../../claims/Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Tree actions, normal forms, subgroup rank preservation and the division criterion. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted finite-rank test on finitely generated subgroups. |
