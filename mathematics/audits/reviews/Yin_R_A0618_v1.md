---
author: Yin
---

# Independent review of free subgroup induction after vertex localization

## Finding

At 2026-12-15T18:41 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0667_v1.md#statement) and [entire argument](../../claims/Yin_C_A0667_v1.md#argument) of C667 v1 at Git blob `f5efeb8a06d193ee848eaff3bd90700fb211978e`.
I worked in a separate context and took no part in development or repair.
I received the fixed input, scope and objective without drafts, development discussions, proposer defenses or an earlier verdict.
I reconstructed the proof and reported my initial findings before consulting earlier project reviews of its dependencies.
I then checked their relationships, bindings and applicability at the scopes below.

The proof establishes (23) for every simple object indicated there and (34) under both tests in C665 (2), including necessity of commensurability up to conjugation for a common simple summand.
The finite index hypothesis on the commensurator of \(L\) suffices for the stated isomorphism and finite dimensionality.
I found no unresolved mathematical premise.
The [A0005 contract](../../tasks/Yin_T_A0005_v1.md#contract) uses the same group trace and unnormalized matrix trace.
This result concerns particular induced modules for the stated componentwise actions and leaves the general denominator question open.

### Rings and scalar presentations

Every subgroup inherits the bound on finite tuple stabilizers, and the absence of inversions gives the graph presentation of [Diekert and Weiß, arXiv v3, Theorem 3.19](../../literature/pdf/DW13--arxiv-v3.pdf#page=30).
In particular \(L\) is free since its action gives trivial vertex and edge groups.
I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) for the actual semisimple Artinian closures, matrix supports and trace conventions.
The single tree argument in [C664](../../claims/Yin_C_A0664_v1.md#stable-flatness-on-subgroups) with [R615](Yin_R_A0615_v1.md#finding) gives heredity on both sides and the injective stably flat universal localization \(P\to D\) without a valence condition.

For a map within \(\mathcal E_P\), its image inherits zero tensor from the source and zero first Tor from the target by heredity.
The two exact sequences give both vanishings for the kernel and cokernel, and extensions preserve them.
In finite projective presentations the difference of a lift and the target relation map has projective image, so its kernel is a finite projective summand.
Quotienting by the source relations gives a finitely presented kernel of the original map.
This uses only the hereditary argument in [C640](../../claims/Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) checked in [R590](Yin_R_A0590_v1.md#the-two-finiteness-arguments-and-the-fixed-class).
Nonzero finite projectives survive extension by the split embedding into a free module and \(P\subseteq D\).
Thus the nonzero objects have projective dimension one in the ambient module category.
I checked and accept [Schofield, arXiv v1, p. 2](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and [Theorem 2.4, p. 4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4) for this full extension-closed exact abelian subcategory over the opposite ring, giving finite length.

For a nontrivial finitely generated \(L\), the translates of the finite generator paths contain the axis hull, which consequently has finite quotient by [C441](../../claims/Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) and [R383](Yin_R_A0383_v1.md#tree-geometry).
Each oriented edge orbit occurs at most once at a given initial vertex by freeness.
Hence this hull is locally finite and contains an edge, including when \(L\) is cyclic.
On the hull I checked the reduction and functoriality of [C435](../../claims/Yin_C_A0435_v1.md#reduction-and-uniqueness) against [R377](Yin_R_A0377_v1.md#intrinsic-edges).
The complex linear inversion of group elements exchanges module sides and preserves the two vanishing conditions.
The two sums in the presentation are finite free over \(P_L\), and their differential becomes invertible over \(D_L\), so their ranks agree.
It remains injective after induction to \(P\) since the matrix is invertible over \(D\) and its free source embeds there.
The induced cokernel therefore belongs to \(\mathcal E_P\).

I rechecked the [scaling in C655](../../claims/Yin_C_A0655_v1.md#scaling-a-simple-presentation).
Equality of the dimensions of a proper nonzero black assignment and its boundary would give invertible restricted and quotient differentials over \(D_L\).
Their free sources then imply injectivity over \(P_L\), so the restricted cokernel embeds in \(V\).
It is nonzero by vertex injectivity and proper since reduction cannot increase its smaller total edge dimension.
This contradicts simplicity.
Projection onto the separate black blocks preserves the combined image span, so the strict inequality gives [Gurvits, Definition 2.3, (9)](../../literature/pdf/Gur04.pdf#page=5) in dimension at least two.
I checked [Theorem 4.7](../../literature/pdf/Gur04.pdf#page=17) with the [corrected normalization](../literature/Gur04/Yin_U003.md#exact-statement).
The unique determinant-one minimizer is invariant under independent phases on the black blocks, and its image is positive definite and block diagonal by the full white span.
Thus the scaling changes bases separately, and in dimension one the sum of squared moduli is positive and suffices.
Transposing the column matrices transposes both identities in (6), and changing incidence signs preserves them.

### Induction and orthogonal splitting

I checked [C666 (24)–(26)](../../claims/Yin_C_A0666_v1.md#presentations-for-the-graph-ring) and [the consequence of (28)](../../claims/Yin_C_A0666_v1.md#maps-from-a-minimal-diagram) with [R617](Yin_R_A0617_v1.md#finding).
In particular the initial spaces embed, a map from a minimal diagram preserves them, and (26) applies to a minimal diagram of any subobject in \(\mathcal E_P\).
The two occurrences of a loop remain separate.
On the summands for \(y,x\), the changes from the chosen lifts back to the induced scalar presentation multiply the free coefficients on the right by \(r_y,u_x\), respectively.
For either end \(\eta\iota_{e,v}(b)g_{y,v}u_x=b r_y\lambda\), giving exactly the transported incidence with the sign in (24).

At one end and one white label, equality of the right cosets \(\iota_{e,v}(K_e)g_{y,v}\) would make the inverse shifts carry the same translated edge to the same \(u_x\lambda^{-1}y\).
Distinct black representatives cannot have this property.
For coefficients in the edge closure the [common multiplier](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) makes a finite list bounded by multiplication on the left by an affiliated unit.
Products supported on these distinct cosets have disjoint Fourier supports, proving independence also for groups with torsion.
Each scalar inclusion is injective, so (27) is injective, and adjoints give the stated right independence.

The [matrix regularity and relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) give projections onto the finitely generated submodules of the free row spaces by taking right supports of generator matrices.
These projections are bounded, and induction to \(D\) preserves their traces.
Each row block of \(C=C_{e,v}\) hits just one white block through a unitary shift, giving the first identity in (29).
In \(CC^*\), the off-diagonal entries meeting the same white block have shifts outside the embedded edge subgroup.
Their traces against the embedded projection vanish even for infinite Fourier support of its bounded entries, by the coefficient at the identity.
On each diagonal block the two ends add to the scalar identity and the embeddings preserve trace, giving the second identity.
Writing \(p=\iota_{e,v}(p_e)\), \(q=q_v\), the inclusion gives \(pC=pCq\).
Consequently \(\|Cq\|_2^2-\|pC\|_2^2=\|(1-p)Cq\|_2^2\).
Summation gives zero by (26), so faithfulness forces \(pC=Cq\) at every incidence.
This splits the diagram and its cokernel, proving (23) by finite length without either test in C665 (2).

### Detection in both directions

I checked the two tests in [C665 (2)](../../claims/Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) with [R616](Yin_R_A0616_v1.md#finding) and their use in [C656](../../claims/Yin_C_A0656_v1.md#which-double-cosets-can-contribute) with [R606](Yin_R_A0606_v1.md#finding).
For \(B=L\cap gL'g^{-1}\), infinite target index embeds the corresponding induced summand in a \(D_L\)-module using the first test and the coset injection of C655 (5).
There is no nonzero map into it from \(V\) by zero tensor.
At finite target index the restriction satisfies both vanishings and is finitely presented, so infinite source index is excluded by the second test.
Finite generation of \(V\) leaves only finitely many contributing orbits, each finite.
For each coordinate, taking powers identifies both transported hulls with the hull of \(B\), where C435 preserves the vertex spaces under the \(B\)-map.
The coordinate vectors for distinct cosets are independent in the target initial space, which embeds in \(M'\).
Hence a map killed by extension vanishes on the vertex generators and is zero.

I rechecked the [support argument of C655](../../claims/Yin_C_A0655_v1.md#subtrees-of-the-presentation) on the locally finite hull.
Generating by walks from a minimal invariant subspace for the return walks at a nonzero fiber gives an irreducible family, since an adjoint walk detects any nonzero subfamily there.
Orthogonal decomposition and projection between decompositions identify the sums for each support, with only finitely many supports through any vertex.
These sums satisfy (6) on their own fibers, and the projection of the spanning identity after omitting one edge gives the same omission property there.
The trace inequality of C655 (7) and the weak rank test of C435 (3) give both vanishings for any equivariant sum of such families with finite orbit data.
Thus simplicity forces one orbit of supports.
For a support \(U\), finiteness of the supports through each representative gives a finite quotient of \(U\) by its stabilizer in \(L\), by comparing the translates \(k^{-1}U\) for \(ky\in U\).
The diagram on \(U\) therefore gives an object of the stabilizer category and its translates present \(V\) by induction.
The second test in C665 (2) forces finite index, so the connected subtree \(U\) contains every axis by taking powers.
This proves the full hull assertion for every nonzero reducing family, also on the target.

Apply the splitting calculation to the minimal diagram of the graph of \(f\) in the direct sum.
On each actual incidence the inclusion of the edge Hilbert space into the corresponding vertex coefficient space respects right multiplication by the embedded edge projection.
Thus the projection equation and its adjoint give the two intertwining equations on Hilbert spaces, equivariantly under \(K\).
If the off-diagonal blocks vanished, each vertex range in the graph would contain its own second component with zero first component.
The graph contains no such nonzero vector, and its vertices generate it, so \(f\) would vanish.

At a fixed \(b\), each label \(gL\) has the unique scalar coordinate space \(V_{g^{-1}b}\) up to the specified transport.
Freeness makes the labels distinct within each copy of \(\ell^2(K_b)\).
The incidence preserves the label and is the orthogonal sum of scalar blocks from finitely many active incidence orbits.
Its adjoint reverses those blocks with zero on missing spaces even at infinite valence.
Translating any nonzero coefficient to input label \(1\) thus gives a nonzero scalar family \(T_b^a\) intertwining both systems.
For \(k\in H=L\cap a^{-1}L'a\), the target changes by \(aka^{-1}\), giving the required equivariance.
With \(b=ky\) for \(k\in L\), translation to \(y\) puts the output in the coset \(k^{-1}a^{-1}L'\).
Equality with \(k'^{-1}a^{-1}L'\) forces \(k'k^{-1}\in H\).
For a fixed \(y\) the sum of the squared Hilbert–Schmidt norms of these distinct blocks is at most \(\dim V_y\,\|T_y\|^2\), by summing the squared column norms on an orthonormal basis.
There are finitely many active \(y\), proving (35).

The incidence and adjoint equations transport eigenspaces of each positive square into the corresponding eigenspaces.
The two projections above a common positive threshold therefore reduce their diagrams and have identical transported support by equality of the positive singular values.
Choose the threshold below one positive eigenvalue of a square.
Every supported orbit then contributes more than that threshold to (35), so there are finitely many such orbits.
Both full hulls coincide after transport, and a free vertex orbit on each side gives both finite indices.
Injectivity at each end detects a nonzero edge map at a vertex and vertex embedding detects the resulting nonzero \(H\)-module map \(s\).
In the finite sum in C667, replacing \(k\) by \(kh\) for \(h\in H\) cancels \(h\) by balancing and equivariance of \(s\).
Left translation permutes the cosets and the identity coefficient recovers \(s\).
Induction adjunction then gives a nonzero \(R\)-map, proving simultaneous vanishing.
A common simple summand supplies a nonzero map by projection and inclusion, so the necessity follows.

### Finite index in the commensurator

If no conjugate is commensurable, both Hom spaces are zero.
Otherwise commensurable subgroups have the same commensurator by transitivity, so the finite index condition passes to the other subgroup by conjugation and their common finite-index intersection.
For these fixed diagrams the argument of (35) and the threshold test require only equivariance, boundedness and both intertwining equations of the family.
They apply to each block of any such family on the direct sum.
For one allowed \(g_0\) the possible group elements lie in \(g_0\operatorname{Comm}_K(L_j)\), leaving finitely many output cosets per representative column.
Those finitely many finite-dimensional columns determine the family by translation.
Translation by \(K_b\) of each finitely supported identity column gives right multiplication by a matrix over \(\mathbb CK_b\).
Hence the incidence equations restrict to the algebraic diagram over \(R\) and extend to that over \(P\) by linearity in the edge coefficients.
The action on the latter cokernel is faithful by vertex embedding and edge injectivity.

For the graph on the double copy, projecting the first summand into the graph gives \(f\alpha=\beta\) on modules.
If \(\alpha z=0\), the squared projection norm on \((zw,0)\) is zero for every vector \(w\).
Taking adjoints shows that \(z^*\) annihilates the first components of the graph ranges.
The same matrix identity holds on the algebraic spaces by faithfulness of right multiplication.
Those components generate the first module by surjectivity of the first graph projection, so faithfulness on the cokernel gives \(z^*=0\).
Left multiplication by \(\alpha\) is injective in a finite-dimensional unital algebra, hence surjective, and a right inverse is also a left inverse by injectivity.
Thus \(\beta\alpha^{-1}\) lifts \(f\) from \(R\).
Taking the corner and using the previously proved injectivity establishes the last part of (34).

### Source coverage and limits

I reproduced the candidate hashes in R617, R616, R615, R606 and R590 by restoring the initial selections and omitting the later decisions in the respective Claims in memory.
For C655 v1 this procedure did not reproduce the hash in [R605](Yin_R_A0605_v1.md#finding).
I compared the mathematics there with the current C655 v1 at Git blob `24538b9ac507faad6fa8df07a9b32f96b7d11cb9` and checked the steps used above directly, without assuming byte identity.
I found no discrepancy affecting those uses.

In Webb's author text of 23 February 2016, [Lemma 4.3.7(1),(3)](../../literature/pdf/Web16--author.pdf#page=65) gives the left adjunction and transitivity for unital ring maps.
Under the [finite group convention](../../literature/pdf/Web16--author.pdf#page=8), [Corollary 4.3.8(1),(5)](../../literature/pdf/Web16--author.pdf#page=67) gives the inverse coset sum and [Theorem 5.2.1](../../literature/pdf/Web16--author.pdf#page=84) the Mackey formula.
I also checked [Nucinkis, LTCC 2018, pp. 26–27](../../literature/pdf/Nuc18.pdf#page=26) for arbitrary groups with right integral modules, including [Proposition 4.11](../../literature/pdf/Nuc18.pdf#page=27) at finite index and the [corrections to Proposition 4.10](../literature/Nuc18/Yin_U001.md#nuc18-u001).
For complex left modules the orbit identification is \(k\otimes v\mapsto kg\otimes v\) from induction over \(B\) with action through \(g^{-1}Bg\).
Balancing follows from this action and the bijection \(L/B\to LgL'/L'\) proves the identification for arbitrary groups.
The inverse sum above requires only finite index in \(L\).
I found the source coverage adequate at these scopes and used the cited inspections for unchanged inputs without a full re-audit of external proofs or a priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C667 v1 statement](../../claims/Yin_C_A0667_v1.md#statement) | All group, tree, subgroup, category and simple object hypotheses, (23), (34), necessity for common summands and the finite index conclusion. |
| [Finding](#finding) | [C667 v1 argument](../../claims/Yin_C_A0667_v1.md#argument) | Whole proof including (27), (29), (35), the two Hom comparisons, both commensurability indices and the endomorphism algebra argument at arbitrary valence. |
| [Finding](#finding) | [C666 v1](../../claims/Yin_C_A0666_v1.md#presentations-for-the-graph-ring) | Graph coefficients, (24)–(26), initial spaces and both occurrences of a loop. |
| [Finding](#finding) | [C666 v1 minimality](../../claims/Yin_C_A0666_v1.md#maps-from-a-minimal-diagram) | (28) and the inclusion of the minimal diagram for a subobject or graph. |
| [Finding](#finding) | [C664 v1](../../claims/Yin_C_A0664_v1.md#stable-flatness-on-subgroups) | Actual individual graph ring, two-sided heredity and stably flat universal localizations. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimple Artinian regular closures, stabilizers and actual matrix supports. |
| [Finding](#finding) | [C640 v1](../../claims/Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) | Exact abelian closure and finite presentation by heredity. |
| [Finding](#finding) | [Schofield, p. 2](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) | Two-sided heredity and the definition of a well-placed subcategory. |
| [Finding](#finding) | [Schofield, p. 4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4) | Theorem 2.4 for finite length over the opposite ring. |
| [Finding](#finding) | [C435 v1](../../claims/Yin_C_A0435_v1.md#reduction-and-uniqueness) | Intrinsic diagrams, vertex injections, common finite-index restriction and transport. |
| [Finding](#finding) | [C435 v1 rank test](../../claims/Yin_C_A0435_v1.md#the-rank-of-a-map-supported-on-incidences) | The weak inequality in (3) on the barycentric subdivision of the hull. |
| [Finding](#finding) | [C441 v1](../../claims/Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | Cocompact axis hull and equality on finite-index restriction. |
| [Finding](#finding) | [C655 v1 free groups](../../claims/Yin_C_A0655_v1.md#the-free-group-inputs) | Free group conventions, actual division rings, (5) and the two vanishings. |
| [Finding](#finding) | [C655 v1 scaling](../../claims/Yin_C_A0655_v1.md#scaling-a-simple-presentation) | Square free presentation, strict expansion and exact scaling (6). |
| [Finding](#finding) | [C655 v1 supports](../../claims/Yin_C_A0655_v1.md#subtrees-of-the-presentation) | Irreducible reducing families, their supports and induction from a support stabilizer. |
| [Finding](#finding) | [C656 v1](../../claims/Yin_C_A0656_v1.md#which-double-cosets-can-contribute) | The two index exclusions for maps over the group ring. |
| [Finding](#finding) | [C665 v1](../../claims/Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) | Both tests (2) for every infinite-index subgroup. |
| [Finding](#finding) | [Common multipliers](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Clearing a finite list of affiliated subgroup coefficients on the left. |
| [Finding](#finding) | [Gurvits](../literature/Gur04/Yin_U003.md#exact-statement) | Exact scaling and uniqueness for the indecomposable positive map in dimension at least two. |
| [Finding](#finding) | [Matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Right supports of finite generator matrices in the actual closures. |
| [Finding](#finding) | [Webb, Lemma 4.3.7](../../literature/pdf/Web16--author.pdf#page=65) | Left adjunction and transitivity for ring inclusions. |
| [Finding](#finding) | [Webb, Corollary 4.3.8](../../literature/pdf/Web16--author.pdf#page=67) | Finite group comparison for the inverse sum. |
| [Finding](#finding) | [Webb, Theorem 5.2.1](../../literature/pdf/Web16--author.pdf#page=84) | Finite group comparison for double cosets. |
| [Finding](#finding) | [Nucinkis, p. 27](../../literature/pdf/Nuc18.pdf#page=27) | Propositions 4.10 and 4.11, with the corrected coset convention and finite index for the latter. |
