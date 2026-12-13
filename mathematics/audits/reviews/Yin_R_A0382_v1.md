---
author: Yin
---

# Independent review of lifting projective classes through a commensurated subgroup

## Commensurated vertex

At 2026-12-13T05:50 UTC I independently reviewed for Yin the [candidate dated 2026-12-13T05:44](../../claims/Yin_C_A0440_v1.md#decision-commensurated-vertex) in the working tree.
I received the fixed candidate, review scope and human research objective.
I had no part in development or repair and read no drafts, development discussion, proposer defenses or previous verdict on this candidate.
I reconstructed the proof from the candidate and the necessary mathematical inputs, including the source unit on the trace, and reported my initial finding before consulting the earlier project review records of those inputs.

The [argument](../../claims/Yin_C_A0440_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0440_v1.md#statement).
I found no unresolved mathematical premise.
The surjection in (1) holds for the stated smaller subgroups, including the finite intersection example.
The proof of (2) uses preservation of the whole commensurability class of \(H\).
It does not settle the three unrestricted contracts.

### The two coefficient rings

I checked [the tree presentation](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) using [R341 v2](Yin_R_A0341_v2.md#stage-zero-and-the-stabilizer-implication), including its inspection of Diekert and Weiß, arXiv v3, pp. 25–31, Theorem 3.19 and Corollary 3.20.
Without inversions, the edge stabilizer equals the intersection of its endpoint stabilizers.
Thus the hypothesis on the vertices gives finite index at both incidences.
Conversely these two indices give commensurability of adjacent stabilizers in the tree of the graph of groups, hence of any two by a finite path.
There need be no bound on valence, number of orbits or free rank, and the action can have a kernel.

I used [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) for the graph, subgroup, finite-index and simple ring assertions.
Every free group belongs to the initial stage with denominator one, by the locally indicable case or the graph on trivial groups.
The vertex groups therefore have agreement for every incidence, giving \(d(K)=1\) and membership in the hierarchy by the graph operation.
Subgroup restriction preserves integral ranks.
The finite-index bounds give \(d(G)\mid m\), and \(G\) belongs to the next stage.
Torsion-freeness now gives the single block \(D_G=M_{d(G)}(F)\) and division rings for the actual closures of subgroups of \(K\).
The [finite-index expansion](Yin_R_A0341_v4.md#finite-index-in-both-directions) uses the first block column in the affiliated representation.
It gives both the direct coset sum over \(D_K\) and the expansions for possibly nonnormal finite-index pairs inside \(K\).

For [C398](../../claims/Yin_C_A0398_v1.md#conclusions) I used [R340](Yin_R_A0340_v1.md#whole-finding) at the evaluated graph, localization and bimodule resolution.
The vertex division rings and letters lie in \(D\) and generate a ring containing \(R\).
Thus its regular closure is \(D\), so the support condition of C398 is exactly the one supplied by C399.
Expanding a vertex division ring over its intersection subgroup with \(H\) puts it in \(R D_H\), and \(H\) itself is conjugate to a representative vertex group.
Hence the evaluated graph ring is \(A\).
Matrix invertibility in the affiliated ring agrees with invertibility over \(D\) by elimination.
The [resolution (8)](../../claims/Yin_C_A0398_v1.md#a-flat-resolution-for-graph-rings) splits on either tensoring side because the final quotient is free there.
After tensoring, induction from vector spaces over the edge and vertex division rings gives free modules, proving both hereditary assertions as in [C407](../../claims/Yin_C_A0407_v1.md#the-graph-ring-before-adjoining-the-other-denominators).

For any \(K\)-commensurated \(U\le K\), finite-index expansion over \(U\cap kUk^{-1}\) places \(kD_Uk^{-1}\) in both spans \(R D_U\) and \(D_U R\).
The spans thus agree and are a ring.
In a finite relation on distinct left cosets, a [common right multiplier](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) makes the coefficients bounded and is invertible in the affiliated algebra of \(U\).
The resulting Fourier vectors have orthogonal coset supports.
This gives injectivity for \(R\otimes_{\mathbb CU} D_U\), and adjoints give the other order.
Thus (3) and its version for \(J\) compute extension and Tor by restriction of free resolutions, with the left \(R\)-module formula used for right input modules.

### The vanishing tests and the proof of (5)

I checked the one-direction arguments of [C436](../../claims/Yin_C_A0436_v1.md#decision-reviewed-two-factors) against [R378](Yin_R_A0378_v1.md#finite-presentation-inside-induced-modules).
Passing from left to right modules by the involution preserves the relevant vanishing, exactness and finiteness assertions.
For each free group \(U\) in use, the augmented sequence of its Cayley tree with diagonal coefficients over \(\mathbb C\) gives every module a free resolution of length at most one.
This works on either side, also for subgroups by restriction.
Applying C398 to a graph with one trivial vertex group and trivial edge groups gives the universal localization \(\mathbb CU\to D_U\).
Here the graph ring is already \(\mathbb CU\) and the edge support condition is automatic.
I accept [Neeman and Ranicki, arXiv v1, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) for multiplication and vanishing of the first self-Tor at these matrix localizations.

An image between modules satisfying (4) has zero tensor as a quotient and zero first Tor as a submodule by heredity.
The exact sequences then give closure under kernels, cokernels and extensions, and the tests commute with direct sums.
For finitely presented modules the kernel of a lifted map minus the target relation map splits off its finite projective domain because its image is projective.
Quotienting by the source relations gives a finite presentation of the required kernel.
Thus the finitely presented objects in (4) form a full exact abelian subcategory closed under extensions.
A nonzero finite projective survives extension by its split inclusion into a finite free module and injectivity of the coefficient map.
Consequently every nonzero object has projective dimension one.
I checked the definition on [p. 2](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and [Theorem 2.4 on p. 4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4) of Schofield, arXiv:0708.0257v1.
I accept the theorem for finite length in this category, with no chain condition on arbitrary group-ring submodules inferred.

For \(L\le U\) of finite index, \(D_U=\mathbb CU\otimes_{\mathbb CL}D_L\) on the required sides, so restriction preserves and reflects (4).
Induction uses freeness of \(D_U\) over \(D_L\).
Finite presentation restricts by finite freeness and descends by adding the coset action relations on the finite generators.
For a normal subgroup the translates of a simple subobject of the restriction of a simple object sum to a nonzero invariant subobject.
It belongs to the original category by descent and reflection, hence exhausts the original object.
Each simple summand either lies in the preceding sum or meets it trivially.
A splitting over a subgroup of finite index can be averaged over the cosets in characteristic zero.
These facts applied to the normal core give semisimplicity under restriction and, using the finite direct sum of conjugate restrictions on the core, under induction.

Let \(S=\mathbb CU\) and let \(W\) be a submodule of a finitely presented \(S\)-module.
If \(W\otimes_S D_U=0\), then \(W\) is finitely presented by the finite-coordinate argument in C436.
Indeed the preimage of \(W\) in a finite free presentation is projective, and in a split embedding in a free module the coordinates outside the finite support of the relations factor through \(W\).
They vanish by adjunction and \(S\hookrightarrow D_U\), so the splitting restricts to finitely many coordinates.
For a submodule satisfying (4) in a sum of simples, its intersections with finite subsums satisfy (4) by projection to the complement and are therefore finitely presented.
They split in the finite semisimple objects and exhaust the submodule.
A maximal independent family of simple subobjects spans it and extends to such a family of the ambient sum.
Indeed a nonzero intersection with a direct sum is detected in a finite subsum, where simplicity in the category applies.
The submodule and its quotient thus have the decompositions used in the proof.

For the finite inverse systems on columns, write a required vector as \(aF^{-1}b\) over \(S\), with \(F\) square invertible over \(D_U\), by the block construction of C407.
The columns of \(aF^{-1}\) modulo \(S^r\) define a map from the cokernel of left multiplication by \(F\), since multiplying on the right by \(F\) gives \(a\).
Taking a finite sum covers the proposed list.
The cokernels satisfy (4) by injectivity before extension and invertibility afterwards.
The image has zero tensor and has zero first Tor inside \(D_U^r/S^r\), since multiplication identifies the extended inclusion with an isomorphism and first self-Tor vanishes.
The kernel now satisfies (4) and is finitely presented by the finite-coordinate argument.
Thus the image is in \(\mathcal E_U\).
Inducing to \(R\) preserves the embedding by freeness, and (3) identifies the ambient induced quotient with the required quotient of powers.

For \(N\) simple, each term of the restriction of \(I\) to a vertex or edge stabilizer \(V\) corresponds to \(HkV\) and uses restriction to \(H\cap kVk^{-1}\), conjugation and induction from \(k^{-1}Hk\cap V\).
Both indices are finite.
The tests for \(Q\) transfer to \(V\) through \(H\cap V\).
Hence \(Q\) splits in \(I\) on each such restriction.
In the pullback over \(I/Q\), lifting through \(I\) at each vertex and inducing splits the map to \(T_0\).
For the projection to \(I\), the map \(N\to I/Q\) lifts into \(T_0\) at the vertex fixed by \(H\), and induction gives the section.
This exhibits \(Q\) as a summand of \(I\oplus T_1\).
Its finite generating set has support in a finite sum of induced simple objects, and the retraction restricts to that sum.
Induction preserves their finite projective resolutions of length at most one.
The summand is finitely presented with projective dimension at most one and hence has such a resolution.

For general \(N\), each \(Q_i\) is the kernel on \(Q\) of projection to \(I/I_i\), whose restriction satisfies (4) by the double-coset calculation.
Thus \(Q_i\) and its successive quotient satisfy (4).
Starting with \(Q_s\), finite generation passes to the top image in a simple induced layer.
The simple case gives finite presentation there, so the kernel of the composite finite free cover is finitely generated and maps onto \(Q_{i-1}\).
This descends to every layer, and extensions preserve the resolution bound.
The zero object requires no step.
This proves (5) without using any opposite tree, or assuming that submodules over \(R\) in general inherit finite generation.

### Extension of the module preserved by the idempotent

Let \(J'=J\cap H\).
The index in \(J\) suffices for \(J'\) to remain commensurated by \(G\) and for \(D_J\subseteq R D_{J'}\), proving equality of both generated rings after replacement.
There is no need for finite index in \(H\).
With the new \(J\le H\), the coset calculation and normality of \(K\) give \(A_J\subseteq A\) and invariance of \(A_J\) under \(G\).
In (6) the \(tA_J\) are independent inside the \(tD\) summands, are closed collectively under products since the cocycle lies in \(K\), and generate \(B_J\).
The multiplication map is an isomorphism of left \(\mathbb CG\), right \(A_J\) bimodules.
Thus a free resolution over \(\mathbb CG\) restricted to \(R\) computes the underlying extension and Tor groups for (6).

In the \(r=lm\) coordinates, take the preimage of the induced finite module covering the chosen generators of \(eU_0\) modulo \(U_0\).
It is finitely generated over \(R\) since \(U_0\) is finite free there.
Each double-coset term for restriction of its quotient to \(J\) satisfies (4).
Right translation transports this property to \(t^{-1}Jt\), and the common finite-index subgroup transfers it back.
Normality makes each \(P't\) an \(R\)-module, and right translation permutes the terms in \(P\), including \(P'\) at the identity coset.
The map \(e\) commutes with the right action and \(e^2=e\), so \(E\) is stable under both actions.

The sum map onto \(P/U_0\) gives zero tensor over \(\mathbb CJ\).
Since \(eU_0\subseteq P\), the map \(x+U_0\mapsto ex+P\) surjects from \(P/U_0\) to \(E/P\).
Right exactness gives zero tensor for \(E/P\) and then \(E/U_0\).
For first Tor, the ambient quotient \(A_J^r/R^r\) is induced from \(D_J^r/(\mathbb CJ)^r\).
That quotient satisfies (4) by multiplication and first self-Tor, so the double-coset calculation gives the vanishings for the ambient quotient on restriction to \(J\).
Heredity passes first Tor vanishing to \(E/U_0\).
This separates the quotient argument for tensors from the submodule argument for Tor.

By restriction, \(E/U_0\) therefore has zero tensor and first Tor with \(A_J\) over \(R\).
The sequence with submodule \(U_0\) gives (7), with the inverse of the extended inclusion realized by multiplication in \(B_J^l\) in the indicated coordinates.
Associativity through \(A_J\) gives zero tensor with \(A\).
The embedding into \(A^r/R^r\) and the ambient calculation for \(H\) give zero first Tor there as well.
Hence (5) applies to \(E/U_0\), yielding the finite resolution bound for \(E\) and its summand \(eE\) over \(R\).

A finite free cover of \(eE\) over \(\mathbb CG\) restricts to a finite free cover over \(R\).
Its kernel is finitely generated projective over \(R\) and finitely generated over \(\mathbb CG\).
For any \(\mathbb CG\)-linear surjection onto this kernel, averaging an \(R\)-linear section over \(G/K\) makes it \(\mathbb CG\)-linear since conjugation by an element of \(K\) fixes the section.
Extension of this resolution to \(B_J\) is exact in positive degrees by (6), (7) and the summand decomposition.
The multiplication identification for \(E\) respects \(e\), giving precisely \(eB_J^l\).
The Euler class of the original resolution thus lifts this arbitrary finite projective class.
This establishes (1) without requiring flatness on all modules or heredity of \(A_J\).

For the example let \(L_t=tHt^{-1}\) for the finitely many representatives.
Changing \(t\) by an element of \(K\) on the right replaces \(L_t\) by a commensurable subgroup.
The intersection of the old and new families has finite index in each family's intersection, by intersecting the finitely many corresponding finite-index restrictions.
Conjugation by \(G\) permutes the resulting classes.
The identity coset contributes a subgroup commensurable with \(H\), proving the required index in the intersection even if that representative is not the identity.

### Projective trace, the whole class and the three consequences

I checked [Ope26g](../literature/Ope26g/Yin_U001.md#ope26g-u001) against the 33-page author PDF of 24 September 2026, [pp. 2–3](../../literature/pdf/Ope26g.pdf#page=2) and [equation (10.1), p. 30](../../literature/pdf/Ope26g.pdf#page=30).
I used [R308's independent finding](Yin_R_A0308_v1.md#support-theorem) for Theorem 1.1.
Its [corollary finding](Yin_R_A0308_v1.md#torsion-free-consequences) is self-reviewed.
I checked the deduction of Corollary 1.2(i) here.
Torsion-freeness leaves only the identity class in the Hattori–Stallings trace, so the sum of the diagonal identity coefficients equals the augmented matrix trace and hence its complex rank.
The formula applies to finite projective right modules over \(\mathbb CG\).
For a bounded idempotent and the projection onto its range, the two products in opposite orders are the projection and the idempotent, giving equal trace.
For affiliated idempotents the dimension of the image is invariant under module isomorphism and additive under direct sum.
Indeed the range projection gives the same right module of columns by relative inversion.
An isomorphism between two such summands, extended by zero on the complementary summand, is an affiliated matrix with the two projections as right and left supports.
Their traces agree by polar decomposition.
Consequently dimension defines an additive map on projective classes compatible with successive extensions.
This proves integrality over \(B_J\) via (1), without evaluating augmentation or taking entrywise traces of unbounded elements there.

When \(G\) commensurates \(H\), take \(J=H\).
The crossed product \(B_H\) is free over \(A\) on both sides, so submodules of free modules restrict to projectives and averaging proves heredity on both sides.
Any inverting map extends uniquely on \(A\) to \(D\).
Conjugating the extension and transporting by the relevant automorphism of \(D\) gives the same extension by uniqueness, since the matrix set is invariant.
The cocycle factors belong to \(K\), so the extensions respect the entire crossed product and give exactly the universal property of \(B_H\to D_G\).

I checked [the lifting argument of C407](../../claims/Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) with [R349](Yin_R_A0349_v1.md#projective-classes-and-the-extension).
It applies to this injective localization at square matrices, with right modules by passage to the opposite ring.
A bordered presentation over the source induces the desired projective over the target.
The image of the presented module inside this projective has zero first Tor by heredity and the localization self-Tor calculation.
The kernel has zero tensor by the multiplication isomorphism and hence has no nonzero map to the source by injectivity.
The finite-coordinate argument then gives a finite projective relation module for the image, so its extended resolution lifts the projective class.
Only the general lifting argument is needed here.
In particular the proof uses the localization \(A\to D\) without presuming an action of \(G\) on the tree.

By both surjections the dimensions of all finitely generated projectives over \(D_G\) are integers.
The diagonal idempotents in its single matrix block have equal dimensions and their sum has dimension one, forcing \(d(G)=1\).
The rank group uses the unnormalized matrix trace, so this gives [A0001](../../tasks/Yin_T_A0001_v1.md#contract) at every rectangular size under the stated hypotheses.
The actual division ring then contains \(\mathbb CG\) faithfully, giving [A0002](../../tasks/Yin_T_A0002_v1.md#contract).
For a subgroup the right cosets give copies of its left convolution and the identity coefficient is taken in the subgroup copy.
Thus integral ranks pass to every subgroup, whose division closure is a division ring by the [complex division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) checked in [R341 v2](Yin_R_A0341_v2.md#source-verification-and-limits).

For [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion), the [original review](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
I used [R172 v2](Yin_R_A0172_v2.md#whole-finding) for the independently checked equivalence and checked its application here.
The actual division ring is closed under adjoints and relative inverses, hence equals the regular closure.
[Jaikin-Zapirain, Propositions 6.1 and 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization) identify that closure by equality of the two tensor legs over the group algebra.
Balancing words reduces to generator differences including inverses by telescoping.
Clearing both outer lists including \(u\) and negating the tuple under \(v\otimes w\mapsto(\xi\mapsto v\tau(w\xi))\) gives the commutator sum \(sP_e b-aP_e t\).
In reverse the finite-rank tensors have two \(L^2\) legs, and cancellation of the outer units after balancing gives the equality for that same \(u\).
This gives [A0003](../../tasks/Yin_T_A0003_v3.md#contract) on each finite marking of each finitely generated subgroup, for every affiliated input, with existential witnesses for that input.
For the empty marking of the trivial group the equation reduces to scalar equality.

### Source coverage and limits

I found the source coverage adequate for these uses.
I used the edition-specific inspections and unchanged arguments identified above without repeating the full external proofs, including the chain condition cited by Schofield and the support proof in Ope26g.
The [two-tree result](../../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) and [its review](Yin_R_A0381_v1.md#tree-exchange) supply a comparison only.
In its fixed-class case the stabilizers act freely on the other tree after subdivision and are commensurable by local finiteness.
The new argument needs only the indicated one-tree assumptions and does not infer preservation of a single class from an exchange of two distinct classes.
For smaller \(J\), the proof gives no general hereditary localization from \(B_J\) to the full matrix block.
This review makes no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Commensurated vertex](#commensurated-vertex) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Commensurated vertex](#commensurated-vertex) | [Statement](../../claims/Yin_C_A0440_v1.md#statement) | All hypotheses, (1), trace, finite intersection, (2), domain and finite-rank assertions. |
| [Commensurated vertex](#commensurated-vertex) | [Argument](../../claims/Yin_C_A0440_v1.md#argument) | Whole proof including (3)–(7), both restrictions, the finite module, both projective lifts and all conclusions. |
| [Commensurated vertex](#commensurated-vertex) | [Tree presentation](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Tree and graph descriptions without inversions, arbitrary quotient graphs and the free action criterion. |
| [Commensurated vertex](#commensurated-vertex) | [Graph and index](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Agreement and support, hierarchy, actual division rings, finite-index expansions, single block and trace denominator. |
| [Commensurated vertex](#commensurated-vertex) | [Graph localization](../../claims/Yin_C_A0398_v1.md#conclusions) | Evaluation, localization and the split resolution for division coefficients, including graphs of trivial groups. |
| [Commensurated vertex](#commensurated-vertex) | [Finite projectives](../../claims/Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) | Heredity, averaging and projective class lifting for an injective universal localization at square matrices. |
| [Commensurated vertex](#commensurated-vertex) | [Finite length and induction](../../claims/Yin_C_A0436_v1.md#decision-reviewed-two-factors) | One-direction cosets, (4), semisimplicity, splitting, finite inverse systems and self-Tor, checked for right modules. |
| [Commensurated vertex](#commensurated-vertex) | [Algebraic trace](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Theorem 1.1 and Corollary 1.2(i), 24 September 2026 PDF, pp. 2–3 and 30, on torsion-free complex group rings. |
| [Commensurated vertex](#commensurated-vertex) | [Finite-rank criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular-closure equivalence with simultaneous existential witnesses for each affiliated input, applied to division rings. |
| [Commensurated vertex](#commensurated-vertex) | [Two trees](../../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) | Comparison with its fixed-class case only. |
