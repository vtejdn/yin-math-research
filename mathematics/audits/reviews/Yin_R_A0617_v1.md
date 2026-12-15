---
author: Yin
---

# Independent review of induction between graph rings and vertex products

## Finding

At 2026-12-15T18:34 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0666_v1.md#statement) and [entire argument](../../claims/Yin_C_A0666_v1.md#argument) of C666 v1 at Git blob `77096b9721593d7bd0450ad3a2b9ed9fb1c015dc`.
I was a separate agent with no role in developing or repairing the proof.
I received the fixed input, review scope and applicable rules in isolation from development discussions, drafts and defenses.
I checked the proof against its mathematical inputs and reported my initial findings before reading earlier independent reviews.
I then checked the earlier bindings and the applicability of the unchanged arguments cited below.

The proof establishes all three subgroup assertions and the stated extensions of the product, localization and finite extension results.
I found no unresolved mathematical premise.
The [A0005 contract](../../tasks/Yin_T_A0005_v1.md#contract) uses the same left regular representation, group trace and unnormalized matrix trace.
Here the group acts componentwise without inversions on a nonempty finite list of nonempty trees with uniformly bounded finite tuple stabilizers.
The review covers this Claim and leaves the unrestricted denominator question open.

### Coefficients and diagrams

Every subgroup inherits the bound, and fixing a vertex or edge allows one to drop that tree when checking the bound on the remaining factors.
Every finite subgroup fixes a vertex in each tree by taking the center of the hull of a finite orbit and using absence of inversions.
Thus \(\ell(K)\) is finite.
I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
Its conclusions 3 and 4 give the actual semisimple Artinian closures, the subgroup support property and (7) with permutation kernel \(K\).
In particular (H) of [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) holds.
I checked the graph presentation, block linearization and sequence (8) with [R340](Yin_R_A0340_v1.md#whole-finding).
The arbitrary-tree part of [C664](../../claims/Yin_C_A0664_v1.md#decision-reviewed-vertex-products) with [R615](Yin_R_A0615_v1.md#finding) gives the individual localizations, heredity of the graph rings and the Tor comparisons before any use of products.

For (24) identify the source in the tensored sequence of C398 by sending \(1\otimes u\) to \(1\otimes t_e^{-1}u\) in the second incidence convention.
The two outputs are \(1\otimes u\) and \(-t_e\otimes t_e^{-1}u\) for the full diagram.
This sequence splits on the right before tensoring because its quotient is the free right module \(P\).
The transport description follows by identifying along the spanning tree and imposing the conjugacy relation on each remaining letter.

At an edge the pushout of the two injections contains both old endpoint spaces with intersection precisely the common edge space.
At a vertex the induced inclusion in the pushout is split over the vertex ring, and its cokernel is the sum in (25).
On each corresponding quotient the map \(z\mapsto 1\otimes z\) is injective by a right \(F_e\)-linear retraction of \(F_e\subseteq E_v\).
This proves injectivity also on the new edge spaces.
Every old vertex element enters each incident edge at the next stage, so the unions give isomorphisms on the restricted spaces and preserve each earlier intersection.
Maps into any full diagram extend uniquely by the pushout properties, identifying the resulting module with the cokernel in (24).
The original differential embeds in the full one by exact induction from the semisimple coefficients and is therefore injective.
The terms are projective by induction of projectives, also for infinite sums.
The two occurrences of a loop give separate summands in (25).

Expanding finitely many relations uses only finitely many finite walks.
The added transport generators can be eliminated in their order of definition, including reverse traversals since the letters are units.
Passing to images gives a surjection on cokernels whose composite with evaluation is the original isomorphism.
Hence this step preserves the presentation while making the incidences injective.
Each space remains finitely generated over its own coefficient ring.
For these spaces induction to \(D\) preserves nonzero objects by the same split unit argument.
The projective trace is positive there, additive and unchanged by conjugation or induction in stages.
The trace group calculation of C399 v4 puts it in \(\ell(K)^{-1}\mathbb Z\).
Extending (24) for an object of \(\mathcal E_P\) gives an isomorphism on the two terms, proving (26).

### Minimality and maps

Discreteness gives a minimum of the total edge dimension among finite presentations of this form.
A complement to the incident span at any vertex would survive as a summand after tensoring with \(D\).
For a map in (28) the spanning property therefore gives \(\operatorname{im} h=E_v\otimes_{F_e}\operatorname{im} k\), with pure tensors at the unit determining \(k\) uniquely.
Both kernels remain finitely generated by semisimplicity, and all other incidences at this vertex land in \(\ker h\).
In the quotient complex the selected incidence induces an isomorphism by transitivity, with the sign and invertible transport of that end.
Even for a loop the opposite term vanishes.
The quotient is exact, so passing to the kernels preserves the cokernel and strictly decreases the edge sum if \(h\ne0\).
This proves the exclusion for arbitrary \(U\).

A common finite target stage contains all images of the finite generating sets of the source vertex spaces.
At the least such stage \(n>0\), the two transported images of a source edge coincide and hence lie in the target edge space at stage \(n\).
Modulo stage \(n-1\) their image at a given endpoint lies in the \(1\otimes-\) copy within the summand for that incidence by the edge pushout.
Projection onto each incidence thus satisfies (28), forcing every component to vanish.
An element of a direct sum is determined by these projections even at infinite valence.
This contradicts leastness, and at stage zero the intersection identifies the required edge space.
At an isolated vertex the incident span is zero and forces the minimal vertex space to vanish.

### Induction and faithful flatness

I checked separately the use of [C664 after (11)](../../claims/Yin_C_A0664_v1.md#reduction-on-each-double-coset) for arbitrary \(J,H\).
Common bounded multipliers on the left in \(J\) and on the right in the original \(H\) separate a finite relation by disjoint Fourier supports.
They are units in the affiliated algebras and can be removed separately on each double coset.
For the resulting row and column \(v,w\) with \(vw=0\) put \(p=v^{[-1]}v\) and \(L=J\cap uHu^{-1}\).
The projection \(q=s(\mathbb E_L(p))\) lies over \(D_L\), and faithfulness on the complementary compression gives \(v=vq\).
Since \(pw=0\) and \(\mathbb E_{uHu^{-1}}(p)=\mathbb E_L(p)\), clearing \(w\) on the right and applying this expectation gives \(qw=0\).
Moving \(q\) across the tensor proves injectivity.
These steps use neither finite index nor (10).

The orbit of \(x=u_x^{-1}v\) corresponds to \(K_vu_xH\), and the edge calculation has the same order of factors.
At the endpoint \(\lambda x\) the element \(g_y=\eta^{-1}r_y\lambda u_x^{-1}\) fixes \(v\).
Conjugating an edge stabilizer element through this product gives exactly the balancing action via \(\lambda^{-1}H_y\lambda\) on \(W_x\).
Multiplication by \(\eta\) in the differential restores the factor \(r_y\lambda u_x^{-1}\), giving the induced presentation.
For \(N\) as in (30), its finite generation places the image inside a finite sum of simple \(D_H\)-modules, which embeds in \(D_H^m\).
Inducing the conjugated vertex injections over the semisimple intersection rings and then applying double coset injectivity coordinatewise gives \(b\otimes z\mapsto b u_x z\) jointly on all labels at \(v\).
The edge maps into \(D^m\) work with \(r_y\) and factor through each transported endpoint, so both incidences are injective.

Write \(C=P(H)\) and \(M=P\otimes_C N\).
Heredity embeds \(\operatorname{Tor}_1^C(D_H,N)\) into the zero group for \(D_H^m\).
Further extension to \(D\) is exact over \(D_H\), and the induced projective presentation now gives \(\operatorname{Tor}_1^P(D,M)=0\).
For the image \(I\) of \(M\to D\otimes_P M\), heredity and stable flatness similarly give zero first Tor.
The surjection \(D\otimes_P M\to D\otimes_P I\) has a left inverse from the inclusion of \(I\) followed by multiplication.
It is thus an isomorphism and the kernel \(Z\) of the original map has zero tensor and first Tor.
The module \(M\) is finitely presented by extension of the finite presentation.
I checked the [finiteness observation of C640](../../claims/Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) with [R590](Yin_R_A0590_v1.md#finding).
In a finite free presentation the preimage of \(Z\) is projective, and in a split free embedding its coordinates outside the finite support of the relations vanish by \(\operatorname{Hom}_P(Z,P)\subseteq\operatorname{Hom}_P(Z,D)=0\).
The splitting restricts to that finite support, proving finite presentation of \(Z\).
This argument works on either side.
By minimality the vertex spaces of \(Z\) map into the initial spaces of \(M\), which inject into \(D^m\) through \(D\otimes_P M\).
Thus all those source spaces vanish, proving (30).

For arbitrary \(N\) the full diagram over \(C\) gives a projective resolution before induction.
At a fixed incidence and label \(x\), absence of inversions identifies the translated stabilizer of \(y\) with \(J\cap g_y Lg_y^{-1}\) in the notation of (31).
The inverse \(g_y^{-1}\) sends the incident representative to \(u_x\lambda^{-1}y\).
Equal double cosets would put the translated edges in one \(L\)-orbit, hence the original labels in one \(H\)-orbit.
Testing each incidence separately also covers loops.
For \(W=D_L\), conjugating its copy by \(g_y\) turns (31) into the preceding double coset map inside \(K_v\), with the final \(g_y\) implementing the right \(D_L\)-action.
Tensoring over \(D_L\) preserves the injection for every \(W\), and restriction to the induced edge spaces is injective by semisimplicity.
Distinct \(x\) have distinct target summands.
Now (24) gives zero first Tor for \(P,N\) over \(C\), and the embedded initial vertex space gives the injection \(z\mapsto u_x\otimes z\) for any chosen label.
Left multiplication by \(u_x^{-1}\) recovers the unit.
This proves faithful flatness with no finiteness hypothesis on \(N\).
The adjoint preserves all the rings concerned and exchanges the module sides in both assertions.

### Multiplication and products

The epimorphism \(P_H\to C\) identifies the two balancings in (32) by inserting \(C\otimes_{P_H}C=C\).
The block linearization of C398 applies over \(P_H\) by the full matrix localization of C664.
For the right module generated by the entries of \(uF^{-1}\) and the unit, reduction modulo \(C\) makes the row annihilate \(F\).
Thus the indicated cokernel maps onto \(N/C\) and becomes zero over \(D_H\).
The sequence of \(C\subseteq D_H\) gives zero first Tor of \(D_H/C\) against \(D_H\) by stable flatness, and heredity passes this to \(N/C\).
The kernel of the cokernel surjection therefore has zero tensor and is finitely presented by the same observation of C640.
The quotient \(N/C\) and then \(N\) are finitely presented.
The two vanishings for \(N/C\) identify \(N\otimes_C D_H\) and hence \(N\otimes_C D\) by multiplication with \(D_H\) and \(D\), respectively.
Applying (30) before mapping to \(D_H\otimes_C P\) proves (32) without assuming that this last map from \(N\otimes_C P\) is injective.
Adjoints give the other order.
For \(a\in P\cap D_H\), injectivity of multiplication gives \(1\otimes a=a\otimes1\) in \(P\otimes_C D_H\).
Passing to \(P\otimes_C(D_H/C)\) kills the right side, and the unit injection gives \(a+C=0\).
For the two-subgroup consequence the bounded transform has Fourier support in the intersection and the inverse transform recovers the affiliated operator there, so C399 v4 (3) gives the stated intersection of closures.

In (33) each first-tree stabilizer \(H\) has \(D_H\subseteq A\), including at an edge.
Induction from \(P_H\) preserves free resolutions, and the right \(D_H\)-module \(D/A\) is flat.
The degree-one obstruction on each term vanishes since (32) embeds \(D_H\otimes_{P_H}B\) in \(D_H\otimes_{P_H}D=D\) and (9) gives zero first Tor against \(D\).
In higher degrees both arguments restrict to modules over the second-tree \(P(H)\), since \(P(H)\subseteq B\).
The comparison in (9) and heredity kill those groups.
The augmented first-tree sequence therefore gives (33), and (8) gives the pair assertion.

For a commensurated end subgroup \(J\), (10) reduces the mixed pair to \(A_i,D_J\) over \(P_J\).
Here (32) handles multiplication, and over the hereditary \(P(J)\) first Tor embeds into that for \(D,D_J\), zero by comparison and (9).
The reverse order follows by adjoints and two commensurated ends alone are covered by C664.
In [the word induction](../../claims/Yin_C_A0664_v1.md#longer-products-and-simultaneous-localization) the interior ring \(A\) is hereditary.
The pair assertion makes the extended resolution of an appended letter a resolution of the product \(Y\) with \(A\).
For the preceding word \(X\), first Tor over \(A\) of \(X,Y\) embeds in that of \(D,D\), and contraction gives \(X\otimes_A D=D\).
Hence first Tor of \(D/X,D\) vanishes, and that of \(D/X,Y\) injects into it.
This gives the multiplication injection for the longer word.
Padding by units puts every finite relation in one tensor and gives the actual simultaneous localization.
Filtered unions of these word spaces preserve the result for sublists, including repeated lists and empty blocks contributing \(R\).
The subsequent hereditary localization and stable flatness arguments of C664 now apply unchanged.

In [C664 (12)](../../claims/Yin_C_A0664_v1.md#finite-extensions-and-the-remaining-projective-map) retain \(K\trianglelefteq G\) of finite index.
Expanding over the intersection by C399 v4 gives \(R[D_J]=R[D_{J'}]\) for commensurable \(J,J'\le K\).
Preservation of the combined set of classes therefore makes \(S\) invariant, which suffices for covariance by uniqueness of the localization maps.
The two coset expansions, restriction of resolutions and averaging over \(G/K\) apply without requiring a permutation of the individual tree rings.
The [hereditary lifting argument](../../claims/Yin_C_A0407_v1.md#hereditary-rings-and-the-two-maps-on-projective-classes) applies to \(\Lambda\hookrightarrow D_G\), giving the last surjection on projective classes.
This gives no surjectivity assertion for \(K_0(\mathbb CG)\to K_0(\Lambda)\).

### Sources and limits

I found the source coverage adequate for these uses.
Restoring only the initial decisions and selectors of C664 and C640 reproduces the respective candidate hashes in R615 and R590.
I used those findings for unchanged inputs and checked the extensions in C666 separately.
The [scalar statement in C435](../../claims/Yin_C_A0435_v1.md#statement) concerns a free action and supplies a comparison only.
I checked [Diekert and Weiß, arXiv v3, Theorem 3.19, p. 30](../../literature/pdf/DW13--arxiv-v3.pdf#page=30) for the action without inversions and [Fisher and Sánchez-Peralta, Definition 3.1, pp. 166–167](../../literature/pdf/FSP26.pdf#page=14) for the two incidence maps and the tree letters.
For the orbit calculation I compared [Nucinkis, pp. 26–27, Propositions 4.8–4.10](../../literature/pdf/Nuc18.pdf#page=26) with the [right-module corrections](../literature/Nuc18/Yin_U001.md#nuc18-u001).
Inversion of representatives converts the right convention to the left one here.
The injectivity over division closures uses the projection argument above.
I checked [Schofield, arXiv v1, pp. 2–4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and [Lemma 4.1, p. 9](../../literature/pdf/Sch07--arxiv-v1.pdf#page=9) for the final injective localization of a two-sided hereditary ring, passing to the opposite ring for left modules.
I used the existing inspections for [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [common bounded multipliers](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) and [Neeman and Ranicki, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing).
The corollary supplies multiplication and first self-Tor for universal localizations, with higher vanishing justified separately.
I did not re-audit the complete external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C666 v1 statement](../../claims/Yin_C_A0666_v1.md#statement) | All subgroup, module, tree and finite extension hypotheses and conclusions, including both sides and arbitrary valence. |
| [Finding](#finding) | [C666 v1 argument](../../claims/Yin_C_A0666_v1.md#argument) | Whole proof including (24)–(26), (28), (30)–(33), intersections, mixed ends, simultaneous localization and the two projective maps. |
| [Finding](#finding) | [C664 v1](../../claims/Yin_C_A0664_v1.md#decision-reviewed-vertex-products) | Individual graph localizations, (8)–(12), comparisons, double cosets, induction on words and the hypotheses needed in the finite extension. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Graph presentation, trace of projectives, linearization and split sequence (8) with incidence conventions. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Semisimplicity, actual closures, subgroup support and intersections, trace group, tree denominator and finite index expansion. |
| [Finding](#finding) | [C640 v1](../../claims/Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) | The hereditary finiteness observation on both sides for an embedded ring, with no stabilizer restriction on this step. |
| [Finding](#finding) | [C435 v1](../../claims/Yin_C_A0435_v1.md#statement) | Scalar diagrams as motivation only. |
