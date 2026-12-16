---
author: Yin
---

# Independent review of the simultaneous embedding and rank denominator

## Finding

At 2026-12-16T05:04 UTC I independently reviewed for Yin the entire [C746 v1 proposal](../../claims/Yin_C_A0746_v1.md#decision-initial) at Git blob `3cfa6d3ba4d4794b3d995c2652f0a345ae67a990`.
I worked in a separate context and took no part in development or repair.
I formed and reported my initial findings from the fixed proposal, the relevant contracts, the necessary mathematical inputs, the cited originals and the applicable rules before consulting earlier reviews of the inputs.
I did not consult development dialogue, drafts, strategies or author defenses.

The argument proves all four assertions for the same embedding.
The transfer of generation by finite subgroup classes in part 3 uses the finite denominator hypothesis of (2).
For infinite denominator the conclusion about ranks is \(d(P)=\infty\), without a claim about equality of the two rank groups or surjectivity on \(K_0\).
This finding concerns the stated progress on [A0005](../../tasks/Yin_T_A0005_v1.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
None of the three universal questions is decided here.

### The group and the embedding

In (4) both maps of \(A\) have first coordinate the inclusion in \(D\).
For \(a\in A\) the relation \(as=sa\theta(a)\) makes the terminal coset of the edge at \(uA\) independent of its representative.
In \(Q\), replacing \(d\) by \(da\) leaves \(dsd^{-1}\) fixed, and conjugation by \(D\) permutes these words as it permutes \(D/A\).
The proposed inverse sends \(s\) to the basis letter fixed by \(A\) at its own coset, and the compositions fix the generators.
This proves the semidirect product description even for a nonnormal \(A\).

The projection to \(Q\) identifies the two sets of \(N\)-orbits with \(Q/D\) and \(Q/A\) by the double coset formula for a normal subgroup.
The incidences descend to those of the tree of \(Q\).
Intersecting the stabilizers with \(N\) gives the trivial group on every edge and \(uGu^{-1}\) at the vertex represented by \(u\).
The entire quotient tree lifts, with the original vertex selected by translating the lift by an element of \(N\).
There are no extra free generators, so (5) holds with the actual base copy of \(G\).

The finite series for \(D\) pulls back along \(Q\to D\) above the free kernel.
It makes \(Q\) torsion-free, diffuse and left orderable.
For the order and diffuseness assertions I checked the free group and extension arguments in [C740](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) and its [fiber argument](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) with [R691](Yin_R_A0691_v1.md#finding).
Positive elements of the kernel together with elements of positive image give the extension order without any invariance under the quotient.
If both translates of a point with extremal image remain in the set, the translating element lies in the kernel.
A right translate then identifies the fiber with the kernel.
For free products I checked the edgeless graphs of [C744 v2](../../claims/Yin_C_A0744_v2.md#deleting-one-vertex) with [R695 v2](Yin_R_A0695_v2.md#finding).
Retractions onto finite induced subgraphs separate the elements, and a retraction injective on a finite set preserves each witness of nonextremality there.
Thus (5) and the extension by \(Q\) preserve each property separately when it holds for \(G\).

Every finite subgroup maps trivially to \(Q\) and fixes a vertex by the center of the finite orbit hull and absence of inversions.
No nonidentity element of the base \(G\) fixes another vertex, since it would fix the first edge towards it.
Consequently a conjugator carrying a nontrivial subgroup into \(G\) stabilizes its vertex, and the \(G\)-coordinate acts there by the required conjugation.
The trivial subgroup needs only the identity conjugator.
Both statements compose through intermediate groups by first conjugating into the preceding group or replacing the action of the conjugator there.

The powers of \(b\) in a reduced product of powers of the \(c_i\) are separated by nonzero powers of \(a\).
This proves freeness and hence permits arbitrary assignments of the \(g_i\).
The words \(c_i^{-1}s^{-1}c_i s\) recover all generators, and commutation of their images with \(a,b\) extends the conjugacy equations to products and inverses in \(A\).
For a recursive enumeration one can discard repetitions of generator names, pad empty stages and wait for the finitely many names in each relator to appear while continuing the enumeration.
The substitution therefore yields both a recursive presentation on three symbols and an effective map on the original generator names, including when the list is finite or empty.

In the second step the redundant symbols give a free factor \(F\) of \(F'\), and injectivity of \(G\to T\) gives \(F\cap\ker\pi=B\).
For \((u,v)\in K\) the decomposition \((uv^{-1},1)(v,v)\) proves generation by the indicated diagonal and relator pairs, since every conjugation of the first component can be realized along the diagonal.
Thus the centralizer extension (6) is finitely presented.
The free kernel over \(H\) and the two free quotients in the series \(1\le F'\times 1\le H\) supply the required series independently of \(T\).

Inside the first coordinate \(F\cap K=B\).
In an alternating reduced product each segment \(t^{-1}ft\) or \(tft^{-1}\) has \(f\) outside \(B\), hence outside \(K\), so no pinch occurs.
The normal form proves the asserted amalgam, on which the two definitions of \(\theta\) agree along \(B\).
Even before imposing any relators of \(G\), conjugating \(b\in B\) on the first side yields \(b\bar b\) by the commutations with \(D\).
Conjugating its equal representative \(t^{-1}bt\) on the second side yields \(b\).
All omitted relators therefore hold.
The finite lists of equations and the resulting embedding require no test for membership in \(K\) or \(B\).

In the tree for the last free product, edge stabilizers are trivial and the added factor is torsion-free.
The same fixed vertex argument proves the finite subgroup and conjugation assertions for this last step.
Inside the rank-two factor, commuting with any nonzero power of a basis letter forces membership in its cyclic subgroup by reduced words.
Outside the factor such commutation would force stabilization of its vertex.
Thus each nonidentity element has infinitely many conjugates, and adjoining these two letters preserves the claimed presentation range.

### The analytic and algebraic conclusions

I checked [C417](../../claims/Yin_C_A0417_v1.md#conclusions) with [R359](Yin_R_A0359_v1.md#rank-filtrations) for the rank closure, its filtration and the graph and quotient assertions.
For a trivial edge every matrix input projection \(p\) already belongs to the trial lattice.
The bound by the smaller trace gives the value \((1-t)\operatorname{tr}p\) only when the two traces agree and the meet has this common trace, forcing equality of projections.
This works for all \(0<t<1\), including the zero and identity inputs.
It gives filtration equality for \(G\le N\).
Free groups of arbitrary rank arise from graphs with a trivial vertex, so the extension series puts \(Q\) in the quotient class of C417.
Since \(G\cap N=G\), (6) there gives equality for \(G\le V\) without any denominator condition.
The terminal two loops use trivial edges again.

The maximal values for \(K\le G\le P\) are nondecreasing along the inclusions of trial sets and the last two values agree on each input from \(K\).
The [comparison of maxima](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) therefore gives both directions of the asserted equivalence, allowing exceptional parameters separately for each input.
Intersecting \(E_P\cap U_G=E_G\) with the actual \(U_K\) proves (1), even when the filtrations for \(K\le G\) do not agree.

The trivial edge rings of (5) are rank closed.
Consequently equation (5) of C417 applies with the original regular rings, and the same theorem verifies the edge support hypothesis of [C398](../../claims/Yin_C_A0398_v1.md#conclusions), whose projective surjections I checked with [R340](Yin_R_A0340_v1.md#whole-finding).
The sum of the identical nullity groups is \(\Lambda(G)\), and each element of the direct sum of the vertex \(K_0\) groups uses only finitely many vertices.

When \(d(G)<\infty\), the starting group \(N\) thus has the same finite denominator.
At every successive step a lift of each basis element of the free quotient gives a section by freeness.
The loop incidences have the whole preceding group as image and the induced automorphisms preserve the trace, relative inverses and maximization.
The edge regular ring is rank closed by the preceding finite denominator.
Thus C417 and C398 apply with target the actual regular closure at each step, preserving the additive group and giving a surjection on \(K_0\).
In \(R_V\) conjugating an idempotent by \(u_x\) identifies its image module with that of the original idempotent by multiplication by \(u_x\) on columns.
The single base copy therefore suffices after extension to \(R_V\).
The two final loops again satisfy the closed edge condition.
Composition gives (2) and carries any generating classes induced from finite subgroups to the corresponding classes in \(P\).

The subgroup inclusions preserve nullities by right cosets with the sum of the matrix diagonal traces.
A subgroup of \(d^{-1}\mathbb Z\) containing \(1\) has finite denominator, so an infinite denominator cannot become finite.
For a finite subgroup \(H\), the complement of its averaging projection has nullity \(1/|H|\).
When the orders are bounded these reciprocals generate \(\ell(G)^{-1}\mathbb Z\) by the least common multiple formula.
Together with nonnegativity this identifies the assertion in A0005 with \(d(G)=\ell(G)\) and that in A0001 with \(d(G)=1\) in the torsion-free case.

I checked the dimension and semisimplicity statements of [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) and the single block implication of [C412](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) with [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks).
A central idempotent \(e\) commutes with its range projection \(p\in R_P\), and \(ep=p,\ pe=e\) force \(e=p\).
It is bounded and commutes with \(P\), so its square-summable coefficients are constant on conjugacy classes and vanish off the identity.
There is just one block, which gives \(D_P=R_P\) without a torsion restriction.
Matrix units identify its primitive column modules, so the dimension group is \(n^{-1}\mathbb Z\) for a block of size \(n\), regardless of whether the chosen diagonal idempotents are orthogonal projections.
C399 identifies this group with \(\Lambda(P)\), forcing \(n=d(G)\).
Finite denominators make both regular closures rank closed, proving (3) by (1).

The [C131 v1 equivalence](../../claims/Yin_C_A0131_v1.md#statement) has a separate [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits) beyond its original self-review.
I checked the tensor balancing and the sign \(sP_e b-aP_e t\) for the right multiplication commutators.
The witnesses are existential for the same possibly unbounded input and may change with the ambient group and marking.
For finitely generated torsion-free \(G\) of finite denominator the two equations on \(U_G\) thus test \(R_G\) and \(R_P\cap U_G=R_G\), respectively.
On \(U_P\) the second equation tests \(D_P\).
Complete deletion for \(G\) remains equivalent to the extra equality \(D_G=D_P\cap U_G\).

### Sources

I checked [Chiodo, arXiv v4, §2.1 and Theorem 2.2](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) for the enumeration convention and uniform algorithm producing a finite presentation and explicit embedding.
The three-generator recursive presentation satisfies that hypothesis.
The conclusion on orders in that theorem is unused.
I checked [Diekert and Weiß, arXiv v3, pp. 21–27](../../literature/pdf/DW13--arxiv-v3.pdf#page=21), including [Proposition 3.3 on p. 22](../../literature/pdf/DW13--arxiv-v3.pdf#page=22), Proposition 3.7, Corollary 3.9, Remark 3.13 and the left coset formulas on p. 26.
Their orientation agrees with the relation \(s^{-1}as=a\theta(a)\).
Their [Lemma 3.17 and Theorem 3.19](../../literature/pdf/DW13--arxiv-v3.pdf#page=29) apply to the connected tree with the restricted action without inversions, including an infinite quotient tree.
I accept these external inputs at the level of their statements, conventions and applicability without a separate audit of their proofs.

[Leary, Lemma 2.2, printed p. 1386](../../literature/pdf/Lea18.pdf#page=4) uses the same amalgam, graph of the map and elimination in the homological version of the Higman rope trick.
Here (6) provides the required finitely presented auxiliary group directly.
[Bogopolski and Ventura, introduction](../../literature/pdf/BV10--arxiv-v1.pdf#page=1) give the fiber subgroup generators with the coordinates exchanged for any finite presentation on at least two generators.
Their additional presentation hypotheses are unnecessary for this observation.
The [published abstract of Bludov and Glass](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/plms/pdp008) confirms the right-orderable Higman analogue.
I use it only for attribution, without inferring an extension of a prescribed order or any of the analytic assertions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C746 v1 proposal](../../claims/Yin_C_A0746_v1.md#decision-initial) | Fixed input, all assertions, arguments, dependencies and comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0746_v1.md#statement) | Both presentation ranges, all four parts, every subgroup and the finite denominator restrictions. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Both edge maps, semidirect product, tree quotient, free product, conjugation and group properties. |
| [Finding](#finding) | [Embedding](../../claims/Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation) | Recursion, redundant letters, fiber subgroup, doubled free group and omitted relations. |
| [Finding](#finding) | [Conjugacy](../../claims/Yin_C_A0746_v1.md#the-terminal-free-product) | Infinite conjugacy classes and preservation of the preceding assertions. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_A0746_v1.md#filtrations-and-projectives) | Both coefficient choices, denominator, projectives, restrictions, one block and both tests. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0746_v1.md#sources-and-scope) | Theorem use, construction precedents and the Bludov and Glass attribution checked at the level of the published abstract. |
| [Finding](#finding) | [Chi14](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Recursive inputs and explicit embedding in Theorem 2.2. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=21) | Normal form, vertex embeddings, incidences and left action on pp. 21–27. |
| [Finding](#finding) | [DW13 quotient](../../literature/pdf/DW13--arxiv-v3.pdf#page=29) | Lift and tree action theorem on pp. 29–30. |
| [Finding](#finding) | [C740 orders](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) | Free group orders and extensions. |
| [Finding](#finding) | [C740 extensions](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) | Extremality and the diffuse extension argument. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#deleting-one-vertex) | Free products of arbitrary families preserving all three properties. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 1–3, actual intersections, both graph coefficient choices and the quotient class. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#conclusions) | Hypothesis (H) and both projective surjections in (4). |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Dimension group and semisimplicity at finite denominator. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Equality of closures with one block. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#statement) | Regular-closure membership and the unrestricted equation for all affiliated inputs. |
| [Finding](#finding) | [Lea18](../../literature/pdf/Lea18.pdf#page=4) | Rope trick in the proof of Lemma 2.2. |
| [Finding](#finding) | [BV10](../../literature/pdf/BV10--arxiv-v1.pdf#page=1) | Generation of the fiber subgroup. |
