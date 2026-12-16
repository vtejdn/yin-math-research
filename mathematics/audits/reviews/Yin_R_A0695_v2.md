---
author: Yin
---

# Independent review of the graph product and the relative presentation of all powers

## Finding

At 2026-12-16T04:40 UTC I independently reviewed for Yin the entire [C744 v2 proposal](../../claims/Yin_C_A0744_v2.md#decision-initial) at Git blob `2a1f18a4faf5bd49492e9711c8ee90df5fd8421e`.
I worked in a separate context and took no part in development or repair.
The fixed proposal itself identifies the earlier objection and includes the obstruction.
I assessed all parts afresh from this version, the relevant [A0008 v2 question](../../tasks/Yin_T_A0008_v2.md#original-question), the applicable rules, the necessary upstream mathematics and the sources, without opening v1, its review, research discussions, drafts or defenses.
I formed the first findings before consulting the independent reviews of the upstream arguments.

All three assertions hold, including the necessity of finite generation for the relative presentation over the given vertex group.
The same action works for every group and each choice of coefficient ring.
For the prime fields this realizes the stable finiteness tests on all powers of the input group on one group.
The conclusion makes no transfer of the determinant bound or of rational evaluation faithfulness and supplies no completion finding for A0008.

### Extension and separation

With one lift \(t\) of each coset, the kernel of the quotient map of group rings is \(\bigoplus_t I t\).
Conjugation fixes coefficients and preserves augmentation, so its \(j\)-th power is \(\bigoplus_t I^j t\).
Hence the defect \(1-BA\), idempotent by \(AB=1\), vanishes entrywise by separation, with no change of matrix size.
At a successor stage the kernel group is the earlier normal subgroup modulo the next one.
At a limit stage each pair of distinct labels of a nonzero defect entry separates before the limit, so one earlier stage works for all pairs, including the vacuous test for a single label.
To recover the original group the terminal normal subgroup must be trivial.

For \(pR=0\) the image of a product of finitely many separating maps from \(N\) is a finite \(p\)-group.
Separating the distinct labels of a given nonzero element of \(RN\) keeps its image nonzero.
In [C660](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) the central element \(c\) of order \(p\) gives \((c-1)^p=0\), so induction through the central quotient proves nilpotence over the prime field.
Every product of differences over \(R\) allows the coefficients to be collected in their original order on the left.
This transfers nilpotence to that finite image and detects zero intersection back in \(RN\), without extending a quotient of \(N\) to \(U\).

For each free abelian factor a finite Laurent sum can be shifted to a polynomial.
The expanded shifting monomial is a unit in the series ring, while translation by one is invertible on polynomials.
Both operations and their inverses act on arbitrary additive coefficients through integral scalars.
For the free product the alternating products of differences are triangular with leading coefficient one in the reduced word basis.
Every other term has fewer syllables, which proves spanning by induction and independence by maximal length.
Each nonconstant block contributes positive degree and adjacent blocks belong to distinct factors, so monomials from different block lists cannot cancel.
For a given list, freezing all other monomials leaves a finite relation on the differences in one factor with coefficients in the additive group of \(R\).
Their independence successively removes the blocks and forces every coefficient to vanish.
All these tests use finitely many variables, and a monomial has finitely many factorizations at any given number of factors.
Consequently the expansion is faithful even with additive torsion, and the lower degree bound on \(I^j\) proves separation.
The trivial group and zero ring give zero augmentation ideals.

### Deletion, orders and direct powers

The inclusion of any induced subgraph splits by killing the omitted vertex groups.
In the one-vertex decomposition the map to \(D\times A\) embeds both \(D\) and \(L\times A\), since \(L\) embeds in \(D\).
Thus its normal kernel meets every conjugate vertex stabilizer trivially and acts without inversions on the tree, hence is free of possibly infinite rank.
Induction with coefficient ring \(RA\) tests precisely products including \(A\), since the remaining group labels commute with \(RA\).
The empty graph tests \(R\), and in the constant nonempty case this follows already by the unital inclusion in \(RG\).
A finite collection of matrix entries uses a finite induced graph.
Joining the graphs for any fixed positive number of copies gives their direct product, and the powers of any one vertex group embed in the corresponding powers of the graph product.

The free kernel and the quotient give the torsion and order assertions by [C740](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) and its [extension argument](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action).
In particular, extremality of an image first forces a translating element into the kernel, where a right translate identifies the fiber with the kernel for the left action.
For an infinite product a finite projection injective on the given finite set preserves nonextremality, since each witnessing translate stays distinct from the original point.
Thus two extremal image points lift, and the finite induced deletions separate the elements of the infinite graph product.
The acting group has a left order, hence is diffuse and torsion-free, so the final extension preserves each asserted property.

### Orbits and both directions of the relative criterion

The adjacent transpositions generate all finitely supported permutations, and a nonzero residual translation cannot be a finitely supported permutation.
The described reduction therefore decides which words are trivial.
I accept [Chiodo, Theorem 2.2](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) for this recursive presentation, using just the embedding in a finitely presented group.
The ambient group \(H\) is countable and nonabelian.
Differences of distinct indicated transpositions are three-cycles, all conjugate to the chosen cycle and to its inverse already in the embedded subgroup.
For ordered edges one can first choose \(\pi(b)\) conjugating the two differences and then set \(\pi(a)=x'\pi(b)x^{-1}\) to send \(x\) to \(x'\).
The diagonal generators conjugate the relator pairs to generate \(\ker\pi\times 1\), which together with the diagonal gives exactly the stabilizer.

For finitely generated \(G\) all its original relations are available in the base copy.
Only the finite presentation of \(T\), the finitely many stabilizer commutations and the generator pairs on one edge need be added.
As in [C741](../../claims/Yin_C_A0741_v1.md#graph-products-with-a-finite-set-of-edge-orbits), conjugating a base copy is independent of the chosen transporter because two choices differ on the right by a stabilizer element.
The edge commutations then hold everywhere, giving the inverse homomorphism even with edge reversals.
This includes \(G=1\).
For finitely presented \(G\) the base relations can also be taken finite.

Conversely, in any proposed finite relative presentation a word for a nonidentity diagonal element and the added relators involve just a finitely generated \(G_0\).
Its inclusion into \(J(G)\) factors through \(V\), proving injectivity into \(V\).
The universal properties identify the presentation with \(G*_{G_0}V\), since compatible maps on the two factors are exactly maps on \(G\) and the extra generators respecting the added relations.
The word in \(V\) has nontrivial projection to \(T\), whereas \(G_0\) has trivial projection.
If \(G\) is not finitely generated, an element outside \(G_0\) and this word thus give four alternating syllables outside the edge subgroup in their commutator.
Normal form prevents the commutator from vanishing, contradicting the untwisted stabilizer action.

### The single group test

For \(J(G)^n\) the joined graph has coordinatewise \(T^n\)-action and every finite deletion required by [C701 (1)](../../claims/Yin_C_A0701_v1.md#statement).
The full pointwise stabilizer of \(S\) centralizes \(K_S\) and is residually finite as a subgroup of a finite product of free groups.
This includes \(S=\varnothing\) with stabilizer \(T^n\).
In a reverse defect over the direct product, a finite quotient separating the distinct stabilizer labels of a nonzero entry keeps the entry nonzero.
The finite group acts by left multiplication on the free right \(R[K_S]\)-module of that finite rank, giving the faithful regular representation used in [C740](../../claims/Yin_C_A0740_v1.md#stable-finiteness-with-the-prescribed-twists).
Part 2 supplies stable finiteness at all enlarged sizes, so the deletion criterion applies.
Conversely, deletion onto the complete subgraph splits the inclusion of the restricted direct product, whose finite coordinate subgroups give every \(G^n\) in \(J(G)\).

### Independent coverage and source attribution

I checked the relationships and bindings in [R611](Yin_R_A0611_v1.md#finding), [R652](Yin_R_A0652_v1.md#finding), [R691](Yin_R_A0691_v1.md#finding) and [R692](Yin_R_A0692_v1.md#finding).
Restoring each initial selector and omitting the later decisions in memory reproduced the reviewed proposal blobs of C660, C701, C740 and C741 respectively.
I reuse their unchanged coverage only for the finite \(p\)-group argument, the deletion theorem, the free group, order, extension and finite quotient facts and the orbit presentation mechanism.
The [C377 v5 input](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) and [R304 v5](Yin_R_A0304_v5.md#general-prime-finding) identify the general normal form and tree results.
I checked [Diekert and Weiß, Proposition 3.7 and Corollary 3.9](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), [Remark 3.13(ii)](../../literature/pdf/DW13--arxiv-v3.pdf#page=25), [the coset description](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) and [Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) directly and accept these statements for the one-edge amalgams here.
They require neither finite vertex groups nor finite index of the free kernel.

[Fisher, Gardam and Sánchez-Peralta, Theorem 6.1 and Claim 6.2](../../literature/pdf/FGS26.pdf#page=11) use the stated commutative coefficients, finite generation for the characteristic quotient and the finite \(p\)-kernel calculation.
[Clay and Rolfsen, Lemmas 3.2–3.3 and Theorem 3.4](../../literature/pdf/CR16--arxiv-v1.pdf#page=34) identify the ordinary Magnus expansion and order, and [Wade, Proposition 4.4](../../literature/pdf/Wad15--arxiv-v2.pdf#page=8) gives the partially commuting group map for finite sets of variables.
The coefficient independence above is needed separately for the group ring.
[Berlai and Ferov, Fact 2.2](../../literature/pdf/BF16--arxiv-v2.pdf#page=4) gives the deletion amalgam, [Antolín and Minasyan, Corollary 5.13](../../literature/pdf/AM15--arxiv-v3.pdf#page=22) gives the order assertion by inversion, and [Mghirbi and Douglas, Lemma 2.4](../../literature/pdf/MD26b.pdf#page=6) records the diffuse extension argument.
[Kropholler and Martino, Definition 2.1 and Theorem 2.4](../../literature/pdf/KM16--arxiv-v5.pdf#page=5) concern the graph-wreath product and the absolute presentation for nontrivial common vertex group on a nonempty graph.
The stabilizer calculation also has a known attribution missing from the proposal.
It is the Mihailova subgroup of [Bogopolski and Ventura, Introduction, arXiv v1, p. 1](https://pure.mpg.de/rest/items/item_3122747_1/component/file_3122748/content#page=1), also [published p. 407](https://ems.press/content/serial-article-files/29549?nt=1#page=1).
The free rank is at least two, and interchanging coordinates gives their generating list.
Their additional hypotheses for a recursive presentation of the subgroup are unnecessary here.
These comparisons identify results proved locally.
I checked original statements and their applicability without a full review of the external proofs or a priority search.
I found no unresolved mathematical reliance.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C744 v2 proposal](../../claims/Yin_C_A0744_v2.md#decision-initial) | Fixed input, all declared arguments, dependencies and comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0744_v2.md#statement) | All three parts, quantifiers, ring conventions, each group property and both equivalences. |
| [Finding](#finding) | [Powers of ideals](../../claims/Yin_C_A0744_v2.md#separated-powers) | Fixed sizes, normal series, finite p-group detection and arbitrary additive coefficients. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_A0744_v2.md#deleting-one-vertex) | Free kernel, induction, arbitrary graphs, powers and preservation of the three group properties. |
| [Finding](#finding) | [Action](../../claims/Yin_C_A0744_v2.md#a-graph-with-one-edge-orbit) | Embedding, graph, stabilizers, infinite clique and sufficiency of finite generation. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_A0744_v2.md#the-relative-obstruction) | Necessity for every finite relative presentation over the specified copy. |
| [Finding](#finding) | [All powers](../../claims/Yin_C_A0744_v2.md#all-powers-in-one-group) | Deletions, all pointwise stabilizers, regular embedding and the converse. |
| [Finding](#finding) | [C660 v1](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence over the prime field. |
| [Finding](#finding) | [C740 v1](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) | Orders, free tree action and residual finiteness of free groups. |
| [Finding](#finding) | [C740 extensions](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) | Torsion, left orders and diffuseness. |
| [Finding](#finding) | [C740 finite quotients](../../claims/Yin_C_A0740_v1.md#stable-finiteness-with-the-prescribed-twists) | Regular representation over arbitrary unital coefficient rings. |
| [Finding](#finding) | [C741 v1](../../claims/Yin_C_A0741_v1.md#graph-products-with-a-finite-set-of-edge-orbits) | Transport and presentation on orbit representatives. |
| [Finding](#finding) | [C701 v1](../../claims/Yin_C_A0701_v1.md#statement) | Criterion (1) on the joined graph including the empty set. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form and free action inputs only. |
| [Finding](#finding) | [Chiodo](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Theorem 2.2 for the two permutation generators. |
| [Finding](#finding) | [FGS26](../../literature/pdf/FGS26.pdf#page=11) | Theorem 6.1 and Claim 6.2, pp. 11–12. |
| [Finding](#finding) | [BF16](../../literature/pdf/BF16--arxiv-v2.pdf#page=4) | Fact 2.2 with the link subgroup. |
| [Finding](#finding) | [KM16](../../literature/pdf/KM16--arxiv-v5.pdf#page=6) | Theorem 2.4 on absolute finite presentation. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | All powers and prime fields only. |
