---
author: Yin
---

# Fixed-site subgroups in monomial approximations

## Finding

At 2026-12-30T08:27 UTC an isolated Codex reviewer who had taken no part in developing the proof independently checked the full statement, argument and examples of [C2524 v1](../../claims/Yin_C_A2524_v1.md) in the working tree, identified by its initial decision of 2026-12-30T08:24 UTC.
The reviewer received the specified version and consulted the rules and necessary mathematical passages in its direct inputs, without development discussions, earlier review findings or author responses.
All four conclusions follow with the incidence condition in part 3 understood to mean that the quotient map of the vertex restricts injectively to the incident edge image.
An abstract embedding unrelated to that map would not supply the separation used in the proof.

### Finite tests, substitution and determinants

Under the convention of [C708 (1)](../../claims/Yin_C_A0708_v1.md#column-distance) the product entry at \(x\) is \(c_g(\sigma_h x)c_h(x)\) for \(U_gU_h\).
Hence errors add along the finitely many partial products, and the inverse error equals the error in multiplying to the identity.
For outer error \(\delta\), collect all labels of that particular model and the required label products before choosing an inner test of error \(\eta\).
Both the product error and the proportion of undetected columns for a nonidentity test are at most \(\delta+\eta\).
For a good inner site, every label fixing a pair comes from a tested inner matrix fixing that site.
One finite subgroup therefore works simultaneously for the entire outer test there, with bad fraction at most \(\eta\).

The trivial subgroup is available for permutation models.
In the locally finite normal subgroup case, constant labels detect every nonidentity element and the union of the exceptional sets for the nontrivial quotient elements costs at most the test size times the quotient error.
Finite generation in the normal subgroup then gives the required finiteness.
Subgroups and directed unions preserve each finite test, while finite products add the exceptional proportions and use products of the finite subgroups.
Projection onto finitely many coordinates detecting the tested nonidentity elements suffices for arbitrary products, with the trivial group covering \(F=\{1\}\).

The ordinary implication in [C695 (4)](../../claims/Yin_C_A0695_v1.md#permutation-matrices-with-group-entries) uses only \(D(B)\).
It normalizes just the auxiliary site trace, sums the original matrix diagonal and omits the kernel when taking the logarithm.
Applying it again after adjoining a free generator proves the second determinant conclusion without needing \(D(B*\mathbb Z)\) as an assumption.

### Free letters

The action in \(F(B\times S)\rtimes B\) sends the basis element \((b,s)\) to \((ab,s)\) under \(a\in B\), as conjugation of \(bsb^{-1}\) requires.
Only words projecting trivially need the [finite \(2\)-group test and section construction of C2522](../../claims/Yin_C_A2522_v1.md#obtaining-the-finite-actions).
For each fixed letter the distinct pairs give disjoint sets \(b_i^{-1}L\) by projection to \(B\).
If the same first coordinate occurs with several letters, the lamp functions for those letters can be prescribed independently.
Conjugation moves the specified values back to \(L\), where the lamp becomes \(f_{p_i}\circ\phi\).
Left translation by \(L\) preserves functions factoring through \(\phi\), so restriction and descent give the section images of the prescribed generators and detect all selected kernel words.
Every stage has locally finite kernel over \(B\) because a finitely generated subgroup of an extension of locally finite groups has finite image and the representatives in the proof give finitely many generators for its intersection with the kernel.
In particular each finite set of lifted conjugates generates a finite subgroup, as needed at the next stage.

For the free product test the exclusions of C695 cost at most the sum of the intervening syllable errors because each preceding position map is bijective.
Off those exclusions an opposite pair cannot cancel first, even when an intervening label is trivial, since the sites then differ.
Deleting the free letters preserves positions and gives the tested \(J\)-columns off a further finite union of error sets.
At a good site all projected fixing labels thus lie in one finite subgroup.
Only after fixing the site set does one need to retain the finite list of nonidentity entries in the tower.
The inverse image of the finite subgroup is locally finite, and the fixing labels form a finite generating list.
No uniform order bound is used.
The conjugated coordinate copies give the asserted embedding by reduced words, and finite subfamilies exhaust any free product.

### Cyclic lamps

The [predecessor construction of C587](../../claims/Yin_C_A0587_v1.md#finite-cyclic-coordinates) supplies the permutation comparison.
Here the second coordinate is essential.
At \(t=\sigma_g^{-1}x\), correctness of \(U_hU_g\) gives both \(\sigma_{hg}t=\sigma_h x\) and \(c_{hg}(t)=c_h(x)d_g(x)\).
This is precisely the conjugated lamp in the regular left action.
For \(g\ne k\), the test \(k(k^{-1}g)=g\) and separation of \(k^{-1}g\) give \(\partial(U_g,U_k)>1-2\delta\) at initial error \(\delta\).
Coincident pairs correspond bijectively to agreeing columns, so the union over the finitely many support pairs costs arbitrarily little.
Projection detects nonidentity tops and puts all fixing labels over one finite subgroup at every good site.
The finite cyclic lamp kernel is locally finite and the coefficient group embeds by the separate \(X\)-slices with common top.
Reduction modulo an integer larger than all absolute lamp values in the test preserves separation for infinite cyclic lamps.

### Actions, graphs and examples

The [coset formula of C695](../../claims/Yin_C_A0695_v1.md#products-and-coset-actions) applies on a single orbit by averaging the summed boundary ratios.
On interior columns the representatives cancel, and a fixed coset with identity label forces the acting element to be the identity.
The action on an amenable quotient has the kernel as stabilizer.
The incidence assumption permits [simultaneous vertex tests](../../claims/Yin_C_A0695_v1.md#models-at-the-vertices) by finite products of the required quotient models.
In [C695 (5)](../../claims/Yin_C_A0695_v1.md#matching-two-actions-of-an-edge-group) and [(6)](../../claims/Yin_C_A0695_v1.md#the-two-labelled-actions-on-an-edge) the two endpoint factors transform by the same edge element, giving the transport relation.
The vertex element between consecutive opposite edge letters lies outside the edge image, so it stays nonidentity after multiplication on either side by elements of that image.
This covers loops and inverse orientations with only finitely many vertices and edges per test.
The resulting coefficient free product belongs to the class already proved closed under free products, so substitution applies before any determinant argument.

The [diagonal list of C700](../../claims/Yin_C_A0700_v1.md#the-diagonal-choice) includes all the chosen \(Q\)'s together and all required finite iterations.
Subgroup restriction preserves the regular trace on group matrices and hence their singular measures.
Extending lamps by zero embeds a wreath product over a subgroup in the corresponding ambient product.
The [central kernel](../../claims/Yin_C_A0700_v1.md#inputs-before-the-machine-is-chosen) is \(\mathbb Z[1/2]/2\mathbb Z\), a union of finite cyclic groups.
The quotient of \(Q\) by this kernel and [the factor \(P\)](../../claims/Yin_C_A0700_v1.md#a-second-central-generator) are residually finite, hence sofic by finite quotient tests.
Thus [C700 (6) and (8)](../../claims/Yin_C_A0700_v1.md#a-centralizing-letter-and-two-descriptions-of-its-group) give \(H\) and \(K\).
In [C700 (13)–(14)](../../claims/Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions) projection onto the \(u\)-coordinate is injective on each cyclic edge image.
The final ambient group has kernel \(W(K)^I\) with \(|I|<\infty\) and infinite cyclic quotient even though the shift acts through a finite permutation.
This proves membership also at [nonhalting indices](../../claims/Yin_C_A0700_v1.md#the-common-kernels-in-the-two-generator-construction).

The cited project passages cover the direct mathematical uses above.
The literature search description supplies no mathematical premise.
This review did not repeat that search, re-audit the upstream proofs or assess a determinant argument for invisible incidences or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2524_v1.md#statement) | All hypotheses and finite-test quantifiers, both determinant conclusions, all closure assertions and the simultaneous examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2524_v1.md#argument) | Entire proof, including the multi-letter induction, simultaneous fixing labels, cyclic lamps, actions, graph transport and applications of C700, with the direct input checks above. |
