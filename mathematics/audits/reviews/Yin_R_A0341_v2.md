---
author: Yin
---

# Independent review of integral ranks and subgroup filtrations for iterated graphs of groups

## Whole finding

At 2026-12-12T21:25 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-12T21:18](../../claims/Yin_C_A0399_v2.md#decision-iterated-graph-filtrations).
I had no part in developing or repairing the proof.
I received the fixed candidate, the task scope and the locator of the accepted graph theorem in v1.
I received no previous verdict on v2 and read no drafts, development discussion or author defenses.
I reconstructed the proof and its mathematical interfaces before consulting the earlier review findings cited below.

The [argument](../../claims/Yin_C_A0399_v2.md#argument) establishes all four conclusions of the [statement](../../claims/Yin_C_A0399_v2.md#statement) with the stated quantifiers.
I found no unresolved mathematical dependency.
In particular the induction obtains agreement for subgroups that need not stabilize any vertex of the original tree.

### Input agreements and the fold

The [right-coset decomposition](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) realizes the subgroup operator identically on every summand.
It preserves spectral projections, intersections of ranges and the trace at the identity, and reflects invertibility in the affiliated ring.
Consequently finite rational expressions persist under inclusion and can be evaluated in the smaller group whenever all their group elements are there.
This yields inclusion of division closures and inheritance of the complex matrix assertion without assuming a descent equality.

The [candidate decision in v1](../../claims/Yin_C_A0399_v1.md#decision-graph-filtrations) cited by v2 and the [accepted decision in v1](../../claims/Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) select the same statement and argument.
I checked the [independent review of v1](Yin_R_A0341_v1.md#whole-finding) and reuse its coverage of those unchanged inputs, including the accepted locally indicable intersection result.
In the canonical case, conjugation identifies the two actual edge division rings since it carries one group algebra and its affiliated inversions to the other.
Each incident inclusion in a vertex with \(P\) has agreement for all matrix projections in the incident von Neumann algebra.
The general graph theorem therefore applies, also for loops, repeated incidences and infinite connected graphs.
Its output at this point gives agreement for vertices and edges, which suffices for the expected supports in (H) of [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization).
The generated division closure equals the canonical one by the subgroup inclusions and generation of the group by vertices and stable letters.
As a division ring stable under adjoints it is also the regular closure.
I verified the applicability of [the independent C398 finding](Yin_R_A0340_v1.md#whole-finding) for the universal localization in conclusion (1) with these rings.

For \(K\le H\le G\), fixed \(n\ge1\) and a projection \(p\in M_n(M_K)\), the three objective suprema are ordered because every smaller trial keeps its trace and meet.
Equality at the extremes implies equality in the middle.
The [uniqueness argument](../../claims/Yin_C_A0399_v1.md#subspace-filtrations-and-a-comparison-inequality) excludes just finitely many parameters per input and ring, since there are only \(n+1\) possible dimensions and supermodularity forces attainment at the unique winning dimension.
The same maximizer thus works at each intermediate inclusion off a finite union of exceptional sets.
This proves inheritance of \(P\) by subgroups.
For the [support consequence](../../claims/Yin_C_A0399_v1.md#equivalent-forms-of-agreement), \(p=s(\mathbb E_K(W))\) is the least subgroup projection above \(W\) by faithfulness and bimodularity.
The integral inequality of v1 forces the subgroup maximizers to dominate \(W\), hence \(p\), at generic parameters.
Their integrated trace equals \(\operatorname{tr}p\), so they equal \(p\) there.
Applying this to the graph projection of an element of \(D_G\cap U_K\) recovers the element in \(D_K\) by right division of the first column entries.

Under (4) the canonical \(D_\Omega\) is a division ring.
For a fixed \(p\) over \(M_K\), every finite permutation preserves the objective and the trial set over \(D_\Omega\).
Uniqueness therefore gives simultaneous invariance of the optimizer without any additional exceptional parameters.
Moving the finite list of copies in a reduced word to pairwise disjoint lists gives distinct elements unless the word belongs to \(K\).
Square summability of the Fourier coefficients of each bounded entry then places it in \(M_K\), and (4) puts it in \(D_K\).
The intermediate single copy gives the required agreement.
Conversely \(P(G)\) supplies every incidence of the tree of copies, so the graph theorem and its edge support conclusion give (4).
For \(K=G\) there are no elements off \(K\), and the argument also allows \(K\) trivial.

### Stage zero and the stabilizer implication

I checked [Diekert and Weiß, arXiv v3, pp. 25–31](../../literature/pdf/DW13--arxiv-v3.pdf#page=25).
Remark 3.13(ii) and the coset description give the reduced path criterion and conjugate vertex stabilizers.
Lemma 3.17 allows an infinite quotient graph.
Theorem 3.19 gives the graph presentation of the full acting group, with the lifted tree letters trivial and the other letters acting by the chosen translators.
This requires a connected tree and absence of inversions, with no freeness, faithfulness or finiteness assumption.
Corollary 3.20 applies to the kernel of a homomorphism injective on each stabilizer, since its intersections with those stabilizers are trivial.

The locally indicable base has complex strong Atiyah by Corollary 6.2 below and has no nontrivial finite cyclic subgroup.
For the larger base the normal core of a locally indicable subgroup of finite index is still locally indicable and of finite index.
The [finite-index argument of v1](../../claims/Yin_C_A0399_v1.md#transfer-from-a-normal-subgroup-of-finite-index) uses the assumed ambient division ring and the agreement for \(K\cap N\le N\) for each \(K\le G\).
The two index factors multiply to \([G:N]\), so the conclusion uses the original unnormalized trace.
This gives \(P(G)\) throughout stage zero.
If \(W\) acts on \(Y\) as in conclusion 2, its vertex groups inherit \(P\) by their embeddings into \(G\).
The graph theorem gives the rank and torsion conditions for \(W\).
The inverse image of a locally indicable finite-index subgroup has finite index even when \(f\) is not onto.
Each of its nontrivial finitely generated subgroups has either nontrivial finitely generated image, which surjects onto \(\mathbb Z\), or trivial image, in which case it acts freely on \(Y\) and is a nontrivial free group.
This proves the assertion at the same stage.

The one-point action with \(f\) an inclusion now gives subgroup closure at every established stage.
At a limit ordinal a group in the union has an earlier stage to which both assertions apply.
The one-vertex graph gives monotonicity at each successor, so the supremum of the least stages of a set of input groups is a common bound, including when that supremum is a limit.

### Construction 1 and the two extensions of a derivation

Let \(G\) act on \(X\) with vertex stabilizers at stage \(\alpha\).
They have \(P\), giving torsion-freeness and complex strong Atiyah for \(G\).
For \(W\) as in conclusion 2, pull back this action along \(f\).
At \(x\) the stabilizer \(W_x=f^{-1}(G_x)\) acts on \(Y\), and its stabilizers there are \(W_x\cap W_y\).
The restriction into \(G_x\) is injective on each intersection.
Conclusion 2 at stage \(\alpha\) puts \(W_x\) in that stage, so the presentation on \(X\) places \(W\) in stage \(\alpha+1\).
This argument works for the fold because on every conjugate of a copy it is the isomorphism on the copy followed by conjugation by the image of the conjugating element.
In particular \(\Omega_x\) has \(P\), and the action of \(\Omega\) on \(X\) supplies the first part of (4) and the graph localization.
There has been no use of agreement for \(K\le G\).

For the general derivation assertion, (5) is a complex algebra homomorphism by the Leibniz rule and the common scalar action.
The supplied vertex extensions and the triangular images of the stable letters respect the edge relations on group elements.
Conjugation by an invertible triangular image preserves sums, products and inverses, so the relations hold on the entire edge division ring.
This gives a homomorphism on the abstract graph ring, including tree edges where the letter maps to the identity.
After grouping the two diagonal blocks, a matrix to be inverted maps to a triangular matrix with both diagonal blocks equal to its actual evaluation \(L\).
If \(L\) were singular over \(D_A\), a nonzero kernel column there would contradict its invertibility over \(U_A\).
For off-diagonal block \(C\), the inverse has diagonal blocks \(L^{-1}\) and off-diagonal block \(-L^{-1}CL^{-1}\).
Thus the localization property applies for this bimodule without a flatness hypothesis.
Both diagonal homomorphisms fix the group algebra and hence its scalar division closure, so the remaining block gives a derivation.
The inverse rule determines it uniquely on this closure.

In \(B=D\otimes_{D_K}D\), the two complex scalar actions agree by centrality and balancing.
The inner formula with \(b=1\otimes 1\) vanishes on \(D_K\), so (6) and the zero derivation agree on \(\mathbb CK\) and the triangular homomorphisms glue over the amalgam.
For \(c=uau^{-1}\), expansion of \(d(c)\) gives
\[
 d(c)=c(ubu^{-1})-(ubu^{-1})c+d(u)u^{-1}c-cd(u)u^{-1}.
\]
This verifies the sign of the inner implementer on each conjugate, including copies where \(b=0\).
For the action of \(\Omega_x\) on \(Y\) each vertex stabilizer lies in such a conjugate and has \(P\) as a subgroup of \(\Omega_x\).
The restriction of \(d\) to each stabilizer algebra therefore extends by the same inner formula to the stabilizer division ring, with values in \(B\).
The graph theorem on this restricted action supplies the localization for \(D_{\Omega_x}\).
The derivation assertion first extends the restriction to \(D_{\Omega_x}\) for each \(x\), then extends \(d\) to \(D_\Omega\) using the action on \(X\).
This order avoids invoking the graph theorem for the full action of \(\Omega\) on \(Y\).

Every \(z\in D_\Omega\cap U_K\) uses finitely many copies in a scalar rational expression.
Choosing \(I\) to include them makes the extended derivation inner with implementer \(1\otimes 1\) on that expression, including inverse steps.
A permutation moving \(I\) to disjoint indices fixes \(U_K\) pointwise by its action on the subgroup algebra and affiliated functional calculus.
The moved expression represents the same element and has derivative zero.
Consequently \(z\otimes 1=1\otimes z\).
If \(z\notin D_K\), a relation \(a+zb=0\) over \(D_K\) with \(b\ne0\) would give \(z=-ab^{-1}\).
Thus \(1,z\) are right independent, so a right \(D_K\)-linear functional taking them to \(0,1\) induces a map on the balanced tensor product by applying it to the first leg and multiplying.
It sends the two equal tensors to \(1,0\), a contradiction.
This proves the missing intersection in (4), with the reverse inclusion given by the canonical subgroup maps.

### Constructions 2, 3 and 4

For a directed union the preimages of the \(A_j\) form a directed cover of \(W\) and inherit the stabilizer injectivity on \(Y\).
Induction thus gives the same stage bound for \(W\) after taking the union.
Every potential torsion element and every group-ring matrix in \(G\) is supported at one stage, which preserves the kernel trace.
In \(\Omega_j\) a reduced word with a syllable outside \(K_j\) remains reduced in \(\Omega\), since \(A_j\cap K=K_j\).
This gives injectivity, the exact intersection with \(K\) and, by finite words and directedness, the directed cover of \(\Omega\).
The graph theorem over \(K_j\) applies by \(P(A_j)\), so (4) holds for each such amalgam and its edge subgroup.
Finite support gives the rank and torsion conditions for \(\Omega\).
Unit reflection puts a given \(z\in D_\Omega\cap U_K\) in some \(D_{\Omega_j}\).
The bounded transform lies in both subgroup von Neumann algebras and has Fourier support in \(K_j\).
It recovers \(z\) in \(U_{K_j}\) since \(1-F(z)^*F(z)=(1+z^*z)^{-1}\) has full support for \(F(z)=z(1+z^*z)^{-1/2}\).
The intersection for \(\Omega_j\) then yields \(z\in D_{K_j}\subseteq D_K\).
No individual stage need contain the original projection over \(M_K\).

For a locally indicable quotient the inverse image of \(N\) in \(W\) has stage \(\alpha\) by restriction on \(Y\), and the quotient embeds in \(G/N\).
For the fold the quotient is all of \(G/N\), and \(V=f^{-1}(N)\) has \(P\) by the same argument.
An element of finite order in \(\Omega\) maps trivially in this quotient and hence lies in the torsion-free \(V\).
Proposition 6.5 below applies with kernel \(V\) and coefficient field \(\mathbb C\).
For each finitely generated subgroup of \(\Omega\) its intersection with \(V\) inherits the kernel hypotheses and its image is locally indicable.
This also proves the full matrix assertion by finite support in arbitrary cardinality.
I checked [C158 v3](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) and reuse [its independent finding](Yin_R_A0172_v3.md#locally-indicable-quotients) for (1) and the affiliated intersection (3).
In (1) substitute \((\Omega,V,K,K\cap V)\) for \((G,N,H,B)\).
The right side comes from \(P(V)\), so the left side proves the required intersection for the fold without any normality of \(K\).
The copy of \(G\) inherits the torsion and rank conclusions from \(\Omega\).

For a finite quotient the given torsion and rank hypotheses on \(G\) supply \(D_G\) before the finite-index transfer is used.
The transfer from \(P(N)\) gives \(P(G)\), hence \(P\) for the images of every vertex stabilizer of \(W\).
Their embeddings and the graph theorem on \(Y\) give the torsion and rank hypotheses on \(W\).
The preimage of \(N\) is normal of finite index and belongs to stage \(\alpha\) by restriction.
This supplies all assumptions of construction 4 for \(W\), including when the quotient is trivial.

### Consequences and scope

For the multiplication map any kernel tensor has a finite presentation with row \(X\) and column \(y\) satisfying \(Xy=0\).
The actual kernel projection \(\pi\) belongs to the matrix ring over \(D_G\) by matrix regularity.
The left support of \(y\) lies below \(\pi\) because multiplication of \(Xy=0\) by the relative inverse of \(y\) on the right gives \(X\operatorname{lp}(y)=0\).
It is a subgroup projection, so \(q=1-s(\mathbb E_K(1-\pi))\), the greatest such projection below \(\pi\), fixes \(y\).
By (2) its entries belong to \(D_K\).
Balancing \(q_{ij}\) from the second leg to the right of \(x_i\) produces the coefficients of \(Xq=0\).
This verifies the [forward multiplication argument](../../claims/Yin_C_A0158_v2.md#the-multiplication-map) directly at arbitrary cardinality.

The trace on each kernel projection is exactly the [A0001 trace](../../tasks/Yin_T_A0001_v1.md#contract) at every rectangular size.
The faithful group algebra inclusion in the actual division ring proves [A0002](../../tasks/Yin_T_A0002_v1.md#contract) on this class.
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) I checked the [criterion of C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) and [the independent inspection of its needed equivalence](Yin_R_A0172_v2.md#whole-finding).
The original C131 decision selected self-review.
The tensor equalizer detects regular closure, and balancing words and inverses reduces the tensor difference to generator differences on any finite marking.
Clearing the two outer denominators for the same \(u\) and negating the resulting tuple gives the commutator sum \(sP_e b-aP_e t\).
In the reverse direction finite-rank tensors give the balanced equality after cancellation of the two outer units.
Here every scalar kernel projection in \(D_G\) is zero or the identity, so regular and division closures coincide.
The assertion is existential for each affiliated \(u\), including unbounded \(u\), and does not prescribe a fraction pair in advance.

For conclusion 3 induction on the quotient stage starts with construction 3.
At a tree step the action pulled back to \(G\) has vertex groups mapping onto the corresponding quotient stabilizers with kernel \(N\).
The inductive conclusion for these extensions and a common ordinal bound permit construction 1.
Directed unions pull back to directed covers, and a limit introduces no new group.
This needs no splitting and makes no assertion of a fixed bound on the stage of the extension.

For conclusion 4 fixing one vertex leaves the actions on the remaining factors and exactly the required tuple stabilizers.
Induction from the empty tuple followed by the tree presentation works separately for each class.
With inversions, subdivision preserves the two vertex types and removes inversions.
A new tuple stabilizer acts on the finite nonempty set of endpoint replacements, and the kernel lies in each corresponding original finite stabilizer.
Both image and kernel are finite, so torsion-freeness makes the new stabilizer trivial, as required for \(\mathcal Q\).
This last argument uses the finite number of factors and the factorwise actions.

### Source verification and limits

I found the source coverage adequate for these uses.
I checked [Lück and Linnell, arXiv v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), Definition 2.2 and Theorem 2.3(3).
Taking adjoints sends the row equation \(vA=0\) to \(A^*v^*=0\), preserving the trace of the defining kernel projection and ranging over all complex matrices of the transposed sizes.
The module dimension of that kernel is its unnormalized projection trace.
I checked [Jaikin-Zapirain and López-Álvarez, arXiv v4, pp. 31–32](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=31), Corollary 6.2 and Proposition 6.5, against the [source unit](../literature/JZLA20/Yin_U001.md#atiyah-proof).
These concern the actual complex rank in the applications above.
I accept these established inputs and the tree results at the indicated scopes without a new full audit of the original proofs.
I also checked [Bergman and Dicks, pp. 295–299, §1 and Construction 2.1, (4) and (8)](https://msp.org/pjm/1978/79-2/pjm-v79-n2-p02-s.pdf#page=4).
Their square-zero extension of a ring by a bimodule has the equal-diagonal triangular realization used in (5).
This verifies the attribution for the localization argument proved directly in v2.

The finite extension step retains the ambient complex strong Atiyah assumption.
The stabilizer implication uses the action of all of \(W\) and injectivity on every vertex stabilizer.
Freeness of an abstract kernel alone supplies neither that action nor the graph presentation used here.
This review establishes no priority claim, no reduction of all torsion-free groups to the stated classes and no completion of the unrestricted contracts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0399_v2.md#statement) | Both classes, all four conclusions, every subgroup and matrix size, projections, multiplication and existential detection on each finite marking. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0399_v2.md#argument) | Whole proof, including all inductions, both tree actions, derivation extension, the fold, four successor constructions, all consequences and limits. |
| [Whole finding](#whole-finding) | [Graph theorem as cited](../../claims/Yin_C_A0399_v1.md#decision-graph-filtrations) | Canonical graph criterion, maximizers, agreement, support, permutations, base case and normal finite-index transfer. |
| [Whole finding](#whole-finding) | [Accepted graph theorem](../../claims/Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Same statement and proof at the preceding scopes with independent coverage. |
| [Whole finding](#whole-finding) | [Graph localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Conclusion (1) after verifying (H) for both actions with the actual division rings. |
| [Whole finding](#whole-finding) | [Subgroup intersections](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Equation (1) with kernel the preimage under the fold and arbitrary subgroup, and (3) for the directed union. |
| [Whole finding](#whole-finding) | [Affiliated inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support, meets and division closure inclusions, and reflection of units. |
| [Whole finding](#whole-finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3), with complex coefficients for torsion-free groups in the canonical representation. |
| [Whole finding](#whole-finding) | [Locally indicable inputs](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 for stage zero and Proposition 6.5 for the fold with torsion-free kernel satisfying complex strong Atiyah. |
| [Whole finding](#whole-finding) | [Tree actions](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Remark 3.13(ii), cosets and stabilizers, Lemma 3.17, Theorem 3.19 and Corollary 3.20 for actions without inversions, including infinite graphs. |
| [Whole finding](#whole-finding) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Existence of fraction and finite-rank witnesses for each affiliated input on each finite marking under the division-ring conclusion. |
| [Whole finding](#whole-finding) | [Derivation extension](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the square-zero extension and inverse rule proved directly in (5). |
| [Whole finding](#whole-finding) | [Multiplication](../../claims/Yin_C_A0158_v2.md#the-multiplication-map) | The forward implication from expected supports to tensor injectivity, checked directly without countability. |
