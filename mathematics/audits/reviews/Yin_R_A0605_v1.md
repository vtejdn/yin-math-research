---
author: Yin
---

# Independent review of induction and restriction for simple torsion modules over free groups

## Finding

At 2026-12-15T16:52 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0655_v1.md#statement) and [argument](../../claims/Yin_C_A0655_v1.md#argument) of C655 v1, Git blob `ef64f10bb208935f89e55b3d0f56e865232674e6`.
I worked in a separate context and took no part in development or repair.
I received the fixed input, scope and research objectives, without drafts, development discussion, author defenses or a prior verdict on the candidate.
I reconstructed the argument and reported my initial finding before consulting independent findings on its unchanged inputs.

The whole statement follows, including simultaneous validity of (3) and (4) for all infinite-index subgroups of the same \(L\) and both directions of the cyclic criterion.
The [torsion-free](../../tasks/Yin_T_A0001_v1.md#contract) and [bounded-torsion](../../tasks/Yin_T_A0005_v1.md#contract) contracts ask for trace restrictions on all finite matrices.
This result concerns particular modules over free groups and supplies no completion finding for either contract.

### Algebraic inputs

Trivial stabilizers give the quotient graph presentation by [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) and [R341 v2](Yin_R_A0341_v2.md#whole-finding), including infinite quotients.
I checked [R340](Yin_R_A0340_v1.md#whole-finding) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) at the scalar specialization.
The graph ring has precisely the free letters off the spanning tree, and the support projections in (H) have entries in \(\mathbb C\).
Thus C398 gives the actual division ring, its universal localization description and positive self-Tor vanishing.
[Neeman and Ranicki, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) identifies the multiplication map on the self-tensor product.
Right cosets preserve the affiliated subgroup operations, and a [bounded common left multiplier](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) that is an affiliated unit separates the coefficients on distinct \(Bg\) by their Fourier supports.
Adjoints give the other injection in (5), and the finite-index expansion of C399 v4 gives both surjections without normality.

I checked the one-sided arguments in [R378](Yin_R_A0378_v1.md#two-factors) without using any hypothesis on a second action.
Tensoring the tree resolution over the ground field gives heredity on both sides.
For a map between objects of (1), the image inherits zero tensor from the source and zero first Tor from the target by heredity.
The two exact sequences give closure under kernels and cokernels, and extensions preserve both vanishings.
The kernel of the lifted difference map splits off its finite projective domain because its image is projective, so quotienting by the source relations preserves finite presentation.
A nonzero projective survives scalar extension by its split embedding in a free module.
These checks give exactly [Schofield's well-placed category](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) with each nonzero object of projective dimension one.
I checked and accept [Theorem 2.4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4) for the opposite ring, giving length in this category.
The coset basis makes induction exact and faithful at every index, and extension from \(D_B\) to \(D_F\) is exact.
At finite index (5) computes both vanishings on restriction of a free resolution, which also preserves finite presentation.

### Normalization and intertwiners

I checked the reduction, functoriality and weak rank test of C435 against [R377](Yin_R_A0377_v1.md#intrinsic-edges).
Composing coefficient conjugation with the adjoint reverses multiplication, fixes complex scalars and sends \(g\) to \(g^{-1}\), carrying the right action on the tree and both homological tests to the left conventions here.
On the barycentric subdivision the black and white sums have equal rank since the differential becomes invertible.
For a nonzero proper black assignment, equality of its dimension with that of its boundary would give a square invertible restriction over \(D_F\), and hence an invertible quotient there.
The original restriction and quotient have free sources embedding after extension, so both kernels vanish and the sequence of cokernels is exact in (1).
The restricted cokernel contains a nonzero vertex space by the injective edge maps and the finite subtree argument.
It cannot exhaust the simple object since reduction only decreases its smaller total edge dimension and uniqueness would recover the original dimension.

Each incidence orbit has its own matrix, including distinct incidences at a loop.
Projecting a subspace to the separate input blocks preserves the image span and can only increase the input dimension.
If the projections fill the input, the image span fills the output.
For positive semidefinite \(Z\), factoring through \(Z^{1/2}\) gives \(\operatorname{ran} T(Z)=\sum_e C_e\operatorname{ran} Z\).
Thus for \(n\ge2\) strict expansion gives [Gurvits's Definition 2.3, (9)](../../literature/pdf/Gur04.pdf#page=5).
I checked [Theorem 4.7, pp. 464–465](../../literature/pdf/Gur04.pdf#page=17) with the [corrected normalization](../literature/Gur04/Yin_U003.md#exact-statement) and accept its attainment and uniqueness conclusions.
Independent input phases preserve the determinant constraint and the objective, forcing the unique minimizer to be block diagonal.
Full output makes \(T(H)\) positive definite, and the two unital identities for the scaled map and its adjoint give (6) at each lift by freeness.
For \(n=1\) the sum of squared moduli is positive, so direct rescaling suffices.

In (7), \(qCp=Cp\) gives \(\|qC\|_{\rm HS}^2-\|Cp\|_{\rm HS}^2=\|qC(I-p)\|_{\rm HS}^2\) by orthogonal splitting of the input.
The resulting weak inequality gives injectivity by C435 (3), and summing (6) gives equal dimensions, proving the converse.
For a module map, intrinsicity gives a graph subdiagram using common signs.
Its dimensions on both colors are those of the source, so every square in (7) vanishes.
Hence \(qC=Cp\) and the adjoint identity holds as well.
The off-diagonal blocks in the given direction intertwine both systems.
If all vanished, the graph projections would be block diagonal, forcing the map to vanish on the generating vertex spaces.

### Supports and the two Hom groups

The walk algebra at a nonzero fiber is unital and closed under adjoints.
Generating from a minimal nonzero invariant subspace returns exactly that space at the initial vertex.
Every nonzero reducing subfamily reaches it by an adjoint walk, so minimality there forces equality everywhere.
Orthogonal complements remain reducing, and exhausting the countably many vertices requires only finitely many nonzero summands at each vertex.
No completion of a direct sum is involved.
The kernel and image of an intertwiner are reducing, so a nonzero component between irreducibles is an isomorphism and preserves support.
Projecting in both directions between two decompositions therefore identifies their sums for each support.

Connectedness follows by splitting components, and projection of the omission property together with midpoint injectivity excludes leaves.
The action is unitary in the transported bases, so it permutes the support sums.
Two nonempty invariant parts would each give a reduced normalized diagram of finite orbit data with a nonzero cokernel by vertex injectivity.
Their direct sum contradicts simplicity.
For a fixed support \(U\), equality of \(k^{-1}U\) for two translates of a vertex into \(U\) places those translates in one \(L\)-orbit.
Only finitely many supports meet that vertex, and there are finitely many active \(J\)-orbits, so \(L\backslash U\) is finite.
The leafless subtree is infinite, making \(L\) infinite and finitely generated free.
The summand on \(U\) still satisfies (6), and its translates give the induced resolution indexed by \(J/L\).
This proves (2), and induction would preserve a proper nonzero subobject and its nonzero quotient.

For simple \(W\) the translated diagrams over \(L/B\) are locally finite sums since each active representative can reach a given vertex by at most one element of \(L\).
They form a reduced normalized diagram with finite orbit data.
In either direction a nonzero graph component would identify an irreducible support of one translate with \(U\).
Every translating element stabilizes \(U\), so the original diagram for \(W\) would cover \(U\) by finitely many \(B\)-orbits.
Even one free \(L\)-orbit there contains infinitely many \(B\)-orbits.
Exact induction and left exactness of Hom in each variable extend the contradiction to all \(W\) by length.
For the trivial subgroup the category contains only zero.

### The restriction map

The first injection in (5) on each coordinate embeds the extended restricted differential in the invertible differential over \(D_L\).
A relation over \(D_B\) lifting a kernel element therefore uses a finite free source summand with injective extended differential into a finite target summand containing the lift and all needed images.
Its cokernel \(W_0\) has zero first Tor.
Heredity passes this to \(W_1\) and also to \(W_0/W_1\), the latter by inclusion in a direct sum of copies of \(D_B\) and self-Tor vanishing.
After extension the quotient map is surjective and its composite with the extended inclusion is an isomorphism by multiplication.
The Tor sequence now gives zero tensor for \(W_1\).
In a finite free presentation of \(W_0\), the preimage of \(W_1\) is projective and embeds as a summand of a possibly larger free module.
All coordinates outside the finite support of the relation generators factor through \(W_1\) and vanish by adjunction into \(D_B\).
Restricting the retraction to the remaining finite coordinates proves finite presentation of \(W_1\).
The class of the lift now lies in this object of \(\mathcal E_B\), so (8) kills its image in the restriction.
This uses neither finite generation of \(B\) nor flatness of \(D_B\) over \(P_B\).

### Cyclic induction and source coverage

For cyclic \(L\) the division closure is the fraction field of the Laurent polynomial ring.
A common nonzero annihilator of finite generators gives a finite-dimensional quotient after clearing Laurent powers.
Conversely the matrix \(tI-A\) for an invertible generator \(A\) presents the representation since both positive and negative powers reduce to constants.
The characteristic polynomial annihilates it and commutative localization is exact.
An eigenline is thus a subobject and simplicity forces dimension one.
For noncyclic \(L\) a finite-index subgroup \(B\) has rank \(1+[L:B]\bigl(\operatorname{rank}L-1\bigr)>1\) by counting vertices and unoriented edges of the covering.
This is [Diekert and Weiß, arXiv v3, Proposition 3.5](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) and [Corollary 3.21](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) with trivial stabilizers.

Only the left adjunction is needed, by evaluation on \(1\otimes v\) with inverse \(f\mapsto(g\otimes v\mapsto gf(v))\).
For \(H=L\cap gAg^{-1}\), the map \(\ell\otimes w\mapsto\ell g\otimes w\) identifies the term induced from \(H\) with the direct sum over the \(L\)-orbit of \(gA\) by the conjugated action and coset bases.
The resulting projections detect every nonzero map into that sum.
For trivial \(H\) the term is free and (1) excludes any nonzero map from \(N\) by adjunction into \(D_L\).
For nontrivial \(H\), (3) applies by the rank calculation.
In reverse, the image of the inducing representation would contain an eigenvector with nonzero eigenvalue.
Its finite support in \(J/L\) is permuted, so a positive power fixes a supported coset and gives a nonzero coefficient killed by a nonzero linear Laurent polynomial over the conjugated cyclic subgroup.
This contradicts (4).
The zero representation is immediate, and the identity map rules out any character induction in the noncyclic case.
For a character induction the identity coset itself supplies the example of an eigenline upon restriction.

I verified the following attributions in addition to the citations in the reviewed blob.
In Webb's author text of 23 February 2016, [Lemma 4.3.7(1), p. 58](../../literature/pdf/Web16--author.pdf#page=65) treats arbitrary unital ring maps.
[Propositions 4.3.1–2, pp. 54–56](../../literature/pdf/Web16--author.pdf#page=61) and [Theorem 5.2.1, p. 77](../../literature/pdf/Web16--author.pdf#page=84) give the coset descriptions and Mackey decomposition in the finite group setting.
The orbit calculation above checks the arbitrary group use directly, with no identification of induction with coinduction.
The kernel and image test for irreducibles is the argument of [Schur's lemma, Theorem 2.1.1, p. 14](../../literature/pdf/Web16--author.pdf#page=21) applied to entire reducing families.
For the cyclic case I checked the local Eisenbud scan at [Lemma 2.4 and Proposition 2.5, p. 66](../../literature/pdf/Eis95.pdf#page=76) and [§4.1 and the proof of Theorem 4.3, pp. 119–120](../../literature/pdf/Eis95.pdf#page=128).
The printing of that scan is unspecified.
[R377](Yin_R_A0377_v1.md#sources-and-limits) records Cohn's Corollary 7.11.8 for heredity, also proved by the tree resolution here.
The finite generation part of the kernel argument is comparable to [Schofield, Theorem 2.6, p. 5](../../literature/pdf/Sch07--arxiv-v1.pdf#page=5) for hereditary universal localizations and was checked directly above.
I found no unresolved mathematical input or outstanding identification for the uses checked.
I used the cited source inspections at their recorded depths and checked statements and applicability without a full re-audit of external proofs or their references.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0655_v1.md#statement) | All hypotheses, category assertions, (2)–(4) for one pair, both cyclic alternatives and the restriction example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0655_v1.md#argument) | Whole proof, including both module conventions, (5)–(8), exact scaling, supports, induction, arbitrary subgroup restriction and both cyclic Hom tests. |
| [Finding](#finding) | [Tree actions](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Quotient graph presentation with trivial stabilizers and no finiteness assumption. |
| [Finding](#finding) | [Group closures](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Actual free group division closures, subgroup inclusions and finite-index expansion. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Scalar graph rings, automatic (H), division ring, universal matrix localization and positive self-Tor. |
| [Finding](#finding) | [Intrinsic diagrams](../../claims/Yin_C_A0435_v1.md#decision-reviewed-intrinsic-edges) | Reduction, uniqueness, vertex embeddings, functoriality and the weak rank test in (3) under reversal of sides. |
| [Finding](#finding) | [Cosets and finite presentation](../../claims/Yin_C_A0436_v1.md#decision-reviewed-two-factors) | One-sided coset separation, length category and finite-coordinate argument only. |
| [Finding](#finding) | [Common denominators](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Bounded left and right multipliers for finite coefficient lists. |
| [Finding](#finding) | [Neeman and Ranicki](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the multiplication isomorphism and first self-Tor. |
| [Finding](#finding) | [Schofield, p. 2](../../literature/pdf/Sch07--arxiv-v1.pdf#page=2) | Both hereditary hypotheses and the definition of a well-placed subcategory. |
| [Finding](#finding) | [Schofield, p. 4](../../literature/pdf/Sch07--arxiv-v1.pdf#page=4) | Theorem 2.4 for finite length of the stated exact category. |
| [Finding](#finding) | [Gurvits](../literature/Gur04/Yin_U003.md#exact-statement) | Theorem 4.7 for the strict rank condition in dimension at least two, uniqueness and the doubly stochastic scaling. |
