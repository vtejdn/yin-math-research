---
author: Yin
---

# Independent review of graph products and the single group containing all powers

## Finding

At 2026-12-16T04:34 UTC I independently reviewed for Yin the entire [C744 v1 proposal](../../claims/Yin_C_A0744_v1.md#decision-initial) at Git blob `d5eb12dfa27373e4cf087b4715268d9ecb138632`.
I worked in a separate context and took no part in developing the proof.
I received the fixed proposal, scope and applicable instructions without development dialogue, drafts, defenses or prior findings.
I identified the presentation obstruction from the proposal and C741 and reported it before receiving any response about the mathematics.
I formed my findings on the other assertions from the fixed inputs, relevant parts of [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question), upstream arguments and primary sources before consulting earlier reviews and completing the attribution checks.

Parts 1 and 2 hold, as do the graph construction, subgroup, order and torsion assertions and all three equivalent tests in (2).
The finite relative presentation assertion in part 3 is false for arbitrary \(G\).
It holds for finitely generated \(G\), so the conclusion for finitely presented \(G\) survives.
The full v1 statement cannot be accepted.
The result for each \(R=\mathbb F_p\) gives the corresponding comparison of \(\mathrm{SF}_+(J(G))\) with \(\mathrm{SF}_+^\infty(G)\) on taking all primes.
This review concerns no determinant implication, evaluation-faithfulness implication or Task completion.

### Obstruction to the relative presentation

Take \(G=\bigoplus_{i\ge1}C_2\) and denote the projection \(J(G)\to T\) by \(q\).
Every copy of \(G\) in \(J(G)\) lies in \(K\), since \(T\) is torsion-free.
Choose \(u\in F\) with \(\pi(u)\) a transposition.
Then \(t=(u^2,1)\in T\) is nontrivial and fixes every vertex.
The action has no twists, so \(t\) centralizes \(K\).

Suppose \(J(G)\) had a presentation over \(G\) with finitely many new generators and relators.
Choose a word for \(t\) in that presentation.
There is a coordinate \(i\) outside the union of the supports of the \(G\)-letters in this word and in all new relators.
Map the given \(G\) by its \(i\)-th projection into the first factor of \(C_2*T\), and send each new generator to its image under \(q\) in the second factor.
Each new relator maps to its projection under \(q\), hence to the identity, because its \(G\)-letters vanish under both maps.
This defines a homomorphism on \(J(G)\) sending \(t\) to \(t\) in the second factor by the same reasoning.
The \(i\)-th generator of \(G\) and \(t\) commute in \(J(G)\), but their images have a nonempty reduced commutator in \(C_2*T\).
This contradiction applies even if the copy of \(G\) is allowed to vary.

In the [presentation in C741](../../claims/Yin_C_A0741_v1.md#graph-products-with-a-finite-set-of-edge-orbits), the group over which one presents is the acting group, and its vertex group \(B\) has a finite presentation.
Here \(G\) occupies the vertex.
The new relations require commutations of generators of \(G\) with the stabilizer generators and pairwise commutations of transported generators at an edge.
When \(G\) is finitely generated these finite lists suffice together with a finite presentation of \(T\).
The stabilizer relations make the copy at each vertex independent of transport, and conjugation gives every edge commutation even if an edge is reversed.
The resulting copies respect the action and define the inverse homomorphism from the semidirect product.
For \(G=1\) the group is simply \(T\).

### The ring and graph arguments

With one transversal for \(N\backslash U\), the kernel ideal and its \(j\)-th power decompose as the direct sums of \(I t\) and \(I^j t\), respectively.
Normality and invariance of \(I\) under conjugation give both decompositions while preserving the order of the coefficients in \(R\).
If \(AB=I_d\), then \((I_d-BA)^2=I_d-BA\), so vanishing modulo the kernel puts all entries in every power without changing the matrix size.
For a descending series the successor kernel is the successive quotient of normal subgroups.
At a limit stage separate all distinct labels in a putative nonzero defect by taking the maximum of finitely many earlier separating ordinals.
This gives the assertion through the intersection, reaching \(RU\) when the intersection is trivial.

For \(pR=0\) the image of \(N\) in a finite product of separating finite \(p\)-groups is a finite \(p\)-group.
The augmentation ideal there is spanned over \(R\) by the differences \(b-1\).
In a product of differences with coefficients one can move the coefficients to the left in their original order.
The nilpotence bound in [C660](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) over the prime field therefore suffices.
The finite quotient detects a prescribed nonzero sum even though it need not be a quotient compatible with the action of \(U\).

For the Laurent expansion, clearing negative exponents acts by an invertible integral series on series with coefficients in any abelian group.
Substitution by \(1+X\) on polynomials has inverse substitution by \(X-1\), so no torsion restriction enters the injectivity argument.
The differences in a single factor are independent with such coefficients by inspecting the coefficient of each nonidentity element.
The alternating products give a triangular change from reduced group words with diagonal entries one and only shorter lower terms.
For a fixed alternating factor list, each block has positive degree and the list is recovered uniquely from every resulting monomial.
Fixing the other monomial blocks leaves a finite linear combination of single-block expansions, with coefficients in the additive group of \(R\).
Successive single-block injectivity recovers every coefficient, even for repeated nonconsecutive factors.
Every particular sum uses finitely many variables, and each product coefficient involves only finite decompositions of its monomial.
The augmentation is the constant term, so injectivity and the degree bound give separation.

In \(D*_{L}(L\times A)\) the two vertex groups embed under the map to \(D\times A\), since the neighbor subgroup embeds by retraction.
The normal kernel meets every conjugate of both vertex groups trivially and the tree action preserves vertex types.
It is therefore free, including when a vertex group collapses to the edge group.
For the induction, \((RA)[D]\cong R[D\times A]\) and its finite product tests over \(RA\) include the deleted vertex, with the empty remaining set testing \(RA\).
The graph with no vertices tests \(R\) itself.
Retractions onto induced finite subgraphs preserve any fixed finite counterexample supported there.
Joining the graphs gives the direct powers, while inclusion of a single vertex in each copy proves the converse for nonempty graphs.

The kernel argument also gives torsion-freeness, diffuseness and left orders by extensions, starting with free groups and the corresponding direct products as in [C740](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action).
For infinite graphs the retractions onto finite induced subgraphs separate each nonidentity element from the identity.
In an arbitrary product, choose finitely many coordinates separating all points of a given finite subset.
A witness to nonextremality moves the point to a distinct point of that subset, so its projected witness still moves it.
Two extremal projected points thus lift to two extremal points.
This supplies the diffuseness step and the other properties pass by restriction from products.

### The action and the equivalences

The translation exponent and the remaining finite permutation decide identity, since a nonzero translation moves infinitely many integers.
The presentation obtained by enumerating trivial words qualifies for the embedding theorem.
The resulting \(H\) is countably infinite and contains the finite permutations, so all three-cycles used here are conjugate, including their inverses.
The distinct transpositions \((0\,i)\) have three-cycle differences in pairs.
Surjectivity of \(\pi\) allows the second coordinate to conjugate any prescribed edge difference to any other and the first coordinate then to match the initial vertex.
Diagonal conjugation of the finitely many relator pairs generates \(\ker\pi\times1\), which together with the diagonal gives the entire identity stabilizer.
All vertex stabilizers are conjugate.
The clique embeds by deletion and gives the restricted product because words involve only finitely many vertices.
The fixed \(T\) is finitely presented, residually finite and left orderable by the free group arguments and finite products.
The extension by \(T\) thus preserves each of the three stated group properties.

For every positive \(n\), the joined graph for \(K^n\) admits the coordinate action of \(T^n\) and deletion retractions for every finite \(S\).
Its pointwise stabilizer \(L\) centralizes the entire graph product \(K_S\) and is residually finite as a subgroup of \(T^n\).
Part 2 supplies stable finiteness of \(R[K_S]\), including \(R\) for the empty set by subgroup inclusion in \(R[G]\).
Any nonzero reverse defect over \(R[K_S][L]\) survives in a finite quotient of \(L\) separating its finitely many labels.
The finite regular representation on the free right \(R[K_S]\)-module is faithful by evaluation at the identity vector, and the larger matrix size is covered by stable finiteness.
These are precisely the stabilizer rings required by [C701 (1)](../../claims/Yin_C_A0701_v1.md#statement), including \(L=T^n\) for \(S=\varnothing\).
The converse uses the unital subgroup inclusions of \(G^n\) in \(J(G)\) for every \(n\).
No step of this comparison uses the disputed presentation.

### Upstream coverage and source attribution

Restoring each initial decision selector and omitting the subsequent decision in memory reproduced the five proposal hashes in the following independent reviews.
I matched their actual bindings and arguments to the uses here.
I reuse [R611](Yin_R_A0611_v1.md#finding) for finite \(p\)-group nilpotence, [R652](Yin_R_A0652_v1.md#finding) for the arbitrary-ring deletion criterion, and [R691](Yin_R_A0691_v1.md#finding) for free groups, extension properties and the finite regular representation.
[R692](Yin_R_A0692_v1.md#finding) covers the original presentation with its own vertex group, and [R420](Yin_R_A0420_v1.md#scalar-determinant-loss) uses the same embedding theorem for a different recursive presentation.
Neither supplies the changed hypotheses in C744.

I checked the following primary passages for statements, attribution and applicability without undertaking new full audits of their proofs.
I accept [Chiodo, arXiv v4, §2.1 and Theorem 2.2, p. 3](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) for the recursive presentation above and [Diekert and Weiß, arXiv v3, Example 3.11, p. 24](../../literature/pdf/DW13--arxiv-v3.pdf#page=24), [§3.3, p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) and [Corollary 3.20, p. 31](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) for the amalgam tree and free action criterion.
[Fisher, Gardam and Sánchez-Peralta, arXiv v1, Theorem 6.1 and Claim 6.2, pp. 11–12](../../literature/pdf/FGS26.pdf#page=11) give the comparison with finitely generated residually \(p\)-finite kernel and commutative coefficients of characteristic \(p\).
[Berlai and Ferov, arXiv v2, Fact 2.2, p. 4](../../literature/pdf/BF16--arxiv-v2.pdf#page=4) matches the special amalgam.
[Kropholler and Martino, arXiv v5, Definition 2.1 and Theorem 2.4, pp. 5–6](../../literature/pdf/KM16--arxiv-v5.pdf#page=5) concern the graph-wreath product and the absolute criterion for nontrivial vertex group, which requires finite presentation of both groups.
These comparisons agree with the cited statements and do not supply the false relative assertion.

The following passages supply additional attributions for results proved locally.
[Ara and Dicks, author version of 31 March 2006, Theorem 2.11 and Remark 2.12, p. 6](../../literature/pdf/AD07--author-2006.pdf#page=6) give the Magnus–Fox group-ring injection for a free group over an arbitrary unital ring, covering the cyclic-factor case.
[Antolín and Minasyan, arXiv v3, Corollary 5.13, p. 22](../../literature/pdf/AM15--arxiv-v3.pdf#page=22) give the graph product order assertion after transporting orders through inversion.
The identity stabilizer is Mihailova's subgroup for the chosen presentation of \(H\).
The free group \(F\) has rank at least two since its quotient \(H\) is nonabelian.
[Bogopolski and Ventura, §1, arXiv v1, p. 1](https://pure.mpg.de/rest/items/item_3122747_1/component/file_3122748/content#page=1) and the [journal version, p. 407](https://ems.press/content/serial-article-files/29549?nt=1#page=1) give precisely its generators after exchanging coordinates.
The extra hypotheses of their Theorem 1.1 concern its recursive presentation and are unnecessary for this generating set.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C744 v1 proposal](../../claims/Yin_C_A0744_v1.md#decision-initial) | Fixed input, declared dependencies, comparisons and scope of the failed assertion. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0744_v1.md#statement) | All quantifiers and conclusions, including the counterexample to part 3 for arbitrary vertex group. |
| [Finding](#finding) | [Separated powers](../../claims/Yin_C_A0744_v1.md#separated-powers) | Ideal powers, fixed size, limit stages, finite p-groups and alternating expansions with additive coefficients. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_A0744_v1.md#deleting-one-vertex) | Amalgam, free kernel, induction over group rings, arbitrary graphs, powers and group properties. |
| [Finding](#finding) | [Action](../../claims/Yin_C_A0744_v1.md#a-graph-with-one-edge-orbit) | Recursive presentation, graph and stabilizers, restricted product, relative presentation obstruction and finite generation boundary. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_A0744_v1.md#all-powers-in-one-group) | Joined graph, stabilizer rings, finite quotient argument and all implications in (2). |
| [Finding](#finding) | [C660 v1](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence over the prime field. |
| [Finding](#finding) | [C740 v1](../../claims/Yin_C_A0740_v1.md#free-products-and-finite-sets-of-factors) | Orders, tree criterion and residual finiteness of free groups. |
| [Finding](#finding) | [C740 extensions](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) | Diffuseness, torsion and left orders. |
| [Finding](#finding) | [C740 finite quotients](../../claims/Yin_C_A0740_v1.md#stable-finiteness-with-the-prescribed-twists) | Regular representation for a finite factor. |
| [Finding](#finding) | [C741 v1](../../claims/Yin_C_A0741_v1.md#graph-products-with-a-finite-set-of-edge-orbits) | Transport and exactly which generators are required for its relations. |
| [Finding](#finding) | [C701 v1](../../claims/Yin_C_A0701_v1.md#statement) | Criterion (1) with arbitrary coefficients and pointwise stabilizers. |
| [Finding](#finding) | [Chiodo](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Recursive presentations and Theorem 2.2. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Stable finiteness and finite powers only. |
