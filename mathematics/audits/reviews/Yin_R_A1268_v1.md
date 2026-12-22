---
author: Yin
---

# Simultaneous edge tests and preservation of integral ranks and determinant class

## Finding

At 2026-12-22T21:33 UTC I independently reviewed for Yin the entire [C1315 v1 candidate](../../claims/Yin_C_A1315_v1.md#decision-initial) registered at 2026-12-22T21:30 UTC.
I worked in a separate agent context and took no part in developing the proof.
For this initial review I received the candidate locator and scope without proposer discussion, author defenses or prior findings on C1315.
I first examined its statement, argument, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs, then consulted findings on the supporting claims alone.

Both conclusions follow with the stated assumptions on \(k\) and on the finite mixed products, including the version with locally indicable images, the iteration and the examples.
I found no unresolved mathematical step in this scope.
The result gives individual finiteness under the second hypothesis and supplies neither a sign nor a uniform estimate.
I make no Task completion assessment.

### The two enlargements

Restriction to a subgroup gives copies of the same operator on the right cosets, with the group trace read on the identity coset.
Hence the singular measures and ranks agree with the summed matrix trace, also for singular rectangular matrices.
This proves inheritance and allows every matrix on a directed union to be tested at one stage.
In [C1191 (7)](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) the two ranks computing the rank of a scalar division expression use matrices over the same group ring by conjugation stability.
The integral rank of a nonzero scalar expression is one, giving an [affiliated inverse](../literature/JZ19/Yin_U001.md#regular-closure-definitions) which belongs to the division closure.
Conversely elimination over the division ring gives integral ranks.
For a locally indicable quotient every finitely generated subgroup with finite abelianization projects trivially, since a nontrivial image would map onto \(\mathbb Z\).
Thus C513 part 1 applies for ranks alone, and part 2 applies with the additional logarithmic hypothesis.

For any finite set of exceptional sites the omitted coordinates are uniquely filled by \(f(p)\).
This inverse to restriction is multiplicative at every site, even for nonabelian targets.
Unions of finite sets give a directed system, so (1) with repetitions suffices for \(Y\times L\).
The relabeling under \(\beta\) has inverse given by \(\beta^{-1}\) and preserves the prescribed values because \((f\circ\beta^{-1})(\beta p)=f(p)\).
A swap acts within copies of one target, preserves multiplication and changes only finitely many exceptions.
The coordinate shift preserves the first coordinate and translates the exceptional set, so a finite orbit forces that set to be empty.
This also covers the empty family of targets.

For C1314 use ambient group \(Y\times L\), identity embedding and identity transporters.
For each incidence take the trivial centralizing subgroup and the finite permutation image on the left cosets of \(Y\times U\).
The kernel of the coset action lies in \(Y\times U\), so the inverse image of the image of \(Y\times U\) is exactly \(Y\times U\), including for nonnormal \(U\).
The loop presentation forces every letter to commute with \(Y\) and leaves precisely the defining relations of \(M\) after deleting that factor.
C1314 gives both individual implications with the original trace.
In particular its proof descends the projection to the original size before deducing integrality in (5), and the factor \(1/q\) in (6) preserves finiteness for each finite system of paths.
Its separate uniform comparison is unnecessary, so unbounded indices and arbitrarily many loops cause no restriction.

### Finite orbits and the graph injection

Every automorphism of \(L\) permutes all finite-index subgroups and carries the letter relations to those for their images.
The inverse permutation with the inverse automorphism gives the inverse on \(M\).
The letter shift is independent of the coordinate shift.
For an element outside \(L\), widely spaced shifts of a reduced expression have pairwise disjoint sets of letters, so the inverse of one followed by another has no pinch at the junction and has positive reduced length.
Likewise \(t_{U,0}x t_{U,0}^{-1}\) lies outside \(L\) for \(x\in L\setminus U\), since appending any label in \(L\) preserves the reduced pair.

Every point of a finite orbit has finite orbit under each generator.
The two shifts consequently put the entire orbit inside \(i(P)\).
For \(U\) pulled back from \(H\), conjugation as above then forces \(p\in H\), while a swap of unequal values would create exceptions and leave \(i(P)\).
The lifted action of \(\Gamma\) forces \(\Gamma p\) finite.
Conversely every generator fixes \(i(E)\), using explicitly that \(\Gamma\) fixes \(E\) pointwise.
This proves both required orbit assertions without invariance of any chosen list of tests under the other automorphisms.

Write \(a\) for the lift of \(\alpha_e\) and \(\Lambda\) for this incidence action group.
The terminal subgroup and action are \(a^{-1}i(E)\) and \(a^{-1}\Lambda a\), so \(a\) carries the terminal embedding to the initial one.
This gives C1296 its full vertex groups \(M\) and the required actions at both incidences, even on a loop.
Its free extension has kernel \(Y\times M\) and locally indicable quotient.
Two extra free letters acting trivially on \(M\) exclude every nontrivial free projection from a finite conjugacy orbit, as at least one of the letters has powers giving distinct conjugates.
Inside the kernel the finite-orbit set is exactly \(Y\) times the specified subgroup, fixed pointwise.
Thus the [centralizer comparison](../../claims/Yin_C_A1293_v1.md#compatible-embeddings) needs just one copy of \(Y\).

In the original graph the two incidence maps agree after transport, so its vertex embeddings and unchanged crossing symbols respect the larger graph relations.
Intersecting the two larger incidence images with their embedded vertex groups gives \(i(E\cap P_1)\) and \(a^{-1}i(E\cap P_2)\).
By (3) these are exactly the original incidence images, so neither kind of reversal acquires a pinch.
Positive reduced length therefore survives, and length zero uses vertex injectivity.
Any purported relation in an infinite graph would use finitely many defining relations and can be tested after adjoining the finite tree paths connecting their vertices to the base.
Subgroup inheritance now gives the conclusion.
For the separate comparison with C1313, finite intersections of the chosen finite-index subgroups form a decreasing net indexed by finite test sets.
The finite-index doubles have common denominator one by C1314 and have finite logarithms under the second hypothesis, exactly what C1313 requires.

### Additional targets and iteration

In \(Q'\) conjugating \((0,q)\) by the unit lamp at \(D\) gives \((\delta_D-\delta_{qD},q)\).
Equality with \((0,q)\) is precisely membership in \(D\), including for nonnormal \(D\).
A nontrivial finitely generated subgroup projecting trivially lies in the lamp group and maps onto an infinite cyclic group by a nonzero coordinate projection onto its image.
Otherwise use local indicability of its image in \(Q\).
Thus every finite product involving the added targets follows by successive locally indicable extensions.

At a successor stage each new graph factor requires, with all remaining factors fixed, only products replacing it by one old \(P\) and finitely many old targets.
Induction on the number of such factors handles repetitions.
Subgroup, directed union and extension factors reduce to old factors as in C1296, and the remaining graph products are joined by all cross edges with the single fixed factor adjacent to every vertex.
That vertex is never removed in the [missing-edge induction](../../claims/Yin_C_A1294_v1.md#making-the-subgroup-of-neighbors-into-a-centralizer).
Finite lists at a limit lie together at an earlier stage, and the stages of a set of inputs have an ordinal upper bound.

For \(Q=P\) the identity paired with an idempotent endomorphism, an automorphism or an inner automorphism tests the corresponding retract, fixed subgroup or centralizer.
This uses equalizers even when an automorphism has nontrivial finite orbits.
For the common retract both embeddings are injective by their respective unchanged coordinate and agree on the diagonal copy of \(R\).
The proposed endomorphism fixes exactly that copy and has image there, verifying (3).
All required powers of \(B\times C\) with \(Y\) are among the assumed products.
On full copies of \(P\), taking only the finite-index tests with intersection \(A\) gives \(E=A\).

### Source coverage

I found the cited sources sufficient at these uses.
For normal forms I relied on the [DW13 v3 account](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), Proposition 3.7 and Corollary 3.9 on p. 23 and Remark 3.13(ii) on p. 25.
Its [free tree action criterion](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank), Corollary 3.20 on p. 31, applies to subgroups of free groups on their Cayley trees.
I checked the interfaces above and reused [R1267](Yin_R_A1267_v1.md#finding), [R1247](Yin_R_A1247_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding) and [R1266](Yin_R_A1266_v1.md#finding) at their unchanged scopes for the finite quotient, fixed factor, extension and intersection results.
I did not re-audit the original source proofs or repeat the underlying analytic inductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1315_v1.md#statement) | Both choices of property, (1)–(3), arbitrary graphs and tests, locally indicable images, iteration and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1315_v1.md#argument) | Whole argument including both enlargements, the joint action, transport, injection and mixed product induction. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup restriction of ranks and singular measures. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Parts 1 and 2 for locally indicable quotients at the two respective hypotheses. |
| [Finding](#finding) | [C1293](../../claims/Yin_C_A1293_v1.md#the-two-row-matrices) | Division criterion for integral ranks over the given field. |
| [Finding](#finding) | [C1314](../../claims/Yin_C_A1314_v1.md#statement) | Individual implications for all finite-index loops on the single vertex with the fixed factor. |
| [Finding](#finding) | [C1296 graph step](../../claims/Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed) | Both fixed-factor comparisons, especially the graph with prescribed incidence actions and transporters. |
| [Finding](#finding) | [C1296 iteration](../../claims/Yin_C_A1296_v1.md#iterating-the-comparisons) | Closure operations, successor and limit stages with arbitrary repetitions. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal forms for the commuting letters and both orientations in the graph injection. |
| [Finding](#finding) | [C1313](../../claims/Yin_C_A1313_v1.md#passage-to-an-intersection) | Finite path tests in infinite graphs and the comparison for doubles by decreasing intersections. |
