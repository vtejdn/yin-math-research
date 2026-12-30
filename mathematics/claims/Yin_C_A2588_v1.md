---
author: Yin
---

# Finitely presented groups with the determinant bound and no nontrivial homomorphism to a sofic group

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S42](../strategies/Yin_S_A0042.md#route) for Yin.
In the examples of [C2587](Yin_C_A2587_v1.md#choosing-the-invisible-edges) every homomorphism to a sofic group kills the prescribed edges.
Here it kills all the vertex groups as well in one case.
The construction uses only free abelian amalgamations after adjoining an infinite cyclic direct factor to a free product.
This allows the measured determinant argument on the full group.

## Statement

There is a computable sequence of finite presentations of infinite torsion-free groups \(P_i\), on a fixed number of generators, with all the following properties.
Use the word problem on the indicated generators and let \(M_i\) be a standard effective enumeration of empty-input machines.

1. There is one deterministic algorithm solving the word problem in polynomial time in the binary length of \(i\) plus the explicit word length.
   The marked groups converge effectively to a torsion-free sofic group.
2. If \(M_i\) halts, \(P_i\) is sofic.
   Otherwise **every homomorphism from \(P_i\) to any sofic group is trivial**.
   In the latter case the same holds for any metric ultraproduct of finite unitary subgroups, with the normalized Hilbert–Schmidt distances, or of finite projective unitary subgroups with the corresponding quotient distances.
   This last assertion concerns finite subgroups at the individual coordinates.
3. For each \(i\) every finite matrix over \(\mathbb C P_i\) has integer regular rank.
   Every finite list chosen from the groups \(P_i\), allowing repetitions, satisfies the product of actions condition [C2586 (1)](Yin_C_A2586_v1.md#statement).
   In particular all these groups satisfy \(\mathsf B\), the measured determinant condition on their respective Bernoulli shifts with independent uniform labels, as in C2535.
   Every countable graph product on the \(P_i\) and countable sofic groups satisfies \(\mathsf B\) too.

Consequently, using left regular convolution, the trace summed on matrix diagonals and zero omitted,
\[
                 \mathcal P_G(T)\ge0                                 \tag{1}
\]
for every finite matrix over \(\mathbb ZG\) for any of the groups in the Bernoulli assertion.
This gives a common answer to both lower-bound questions in A0006 on these groups.
In particular one can impose all three conditions while requiring that no nonidentity element be detected by sofic images, by choosing any nonhalting index.
We do not claim integer ranks on all the graph products in part 3.

On these inputs existence of a nontrivial homomorphism to a sofic group is equivalent to soficity and to halting.
Absence of such a homomorphism is not semidecidable even with the indicated word algorithm supplied.
The computation of the presentation has no polynomial time assertion.

## Argument

### Making one element suffice for normal generation

Use the perfect torsion-free group \(D\) of [C1622](Yin_C_A1622_v1.md#an-explicit-torsion-free-extension-of-a-finite-perfect-group).
It is a fixed finitely presented subgroup of a rational vector space extended by \(A_5\), with finite rank translation lattice \(L\) of finite index and \(D/L=A_5\).
Choose a lift \(a\) of a three-cycle.
It has infinite order, and its normal closure maps onto \(A_5\) since the three-cycles are conjugate there and generate it.
The quotient by this normal closure is therefore an image of the abelian group \(L\), hence trivial by perfectness.
In any homomorphism on \(D\) that makes \(a\) central, the image of \(D\) is consequently cyclic and thus trivial.

Start with a two-generator torsion-free group \(H=\langle b,c\rangle\) with both generators nontrivial and \(w=[c^{-1}b c,b]\ne1\), where \([x,y]=xyx^{-1}y^{-1}\).
We will take the family in C590 with additional tests specified below.
Put
\[
  J=H*\langle r\rangle,\qquad
  X=\{r,br,cr\},\qquad u=w r w r w r^{-2}.
\]
All added cyclic factors in this construction are infinite.
The three displayed elements generate \(J\).
Each has infinite order by the exponent of \(r\).
The word \(u\) is cyclically reduced of syllable length six.

To \(J\times\langle t\rangle\) attach, for each \(x\in X\), a fresh copy of \(D\times\langle z\rangle\) by identifying
\[
                              a=x,\qquad z=xt .                      \tag{2}
\]
These are injective identifications of free abelian groups of rank two.
Indeed \(x,t\) are independent commuting infinite order elements, \(x,xt\) give another basis, and \(a,z\) are independent in their direct product.
Write \(K\) for the resulting group.
By graph normal form the vertex groups embed.
The presentation is finite whenever the given one for \(H\) is.

Every homomorphism on \(K\) killing \(t\) identifies the images of \(a\) and \(z\) in each attachment.
It therefore makes that \(a\) central in the image of \(D\).
By the first paragraph it kills each attached \(D\), then each \(z\) and \(x\), hence all of \(K\).
In particular \(t\) normally generates \(K\).

The pair \(u,t\) generates a free abelian group of rank two.
Take the amalgam \(P(H)\) of two copies of \(K\) using the swap in this subgroup, so that
\[
                       u_1=t_2,\qquad t_1=u_2 .                       \tag{3}
\]
This is the fundamental group of a finite tree of the indicated vertex groups.
We use the normal form and tree conventions of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).
It is infinite by vertex inclusion and torsion-free since a finite order element fixes a vertex, by the center of the finite subtree spanned by a finite orbit and absence of inversions.
This also gives torsion-freeness of the initial free product.

If every map from \(H\) to a sofic group kills \(w\), then every such map from \(P(H)\) kills both \(u\)'s, since setting \(w=1\) gives \(u=1\).
Thus it kills both \(t\)'s and the entire group.
In this case \(P(H)\) is perfect, since any nonzero finitely generated abelian quotient is sofic.
By [C658 (1)](Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group), images in the indicated metric ultraproducts of finite subgroups are then abelian and hence trivial.
If \(H\) is sofic, so are \(J\), the vertex groups and \(P(H)\), by successive amalgamation over amenable groups as in [Elek and Szabó, Theorem 1](../literature/pdf/ES10--arxiv-v2.pdf#page=2).
Here \(D\) is virtually abelian, and direct products of sofic groups use products of permutation models.

Whenever \(H\) satisfies \(\mathsf B\), \(P(H)\) satisfies \(\mathsf B\) by [C2536](Yin_C_A2536_v1.md#statement) for the free product and the tree, using [C2535](Yin_C_A2535_v1.md#conclusions) for \(D\) and for adjoining a cyclic direct factor.
This argument gives (1) without rank hypotheses.

### Word lengths during reduction

Here we give the uniformity needed to add tests of the new groups to the choice in C590.
Use the word algorithm for \(H\) as an oracle.
At a central vertex \(J\times\langle t\rangle\) let \(\chi\) count the signed exponent of \(r\) on \(J\).
For \(j\in J\) let \(\psi(j)\) be the number of \(r^{-2}\) syllables minus the number of \(r^2\) syllables in its reduced free product form.
This is a split quasimorphism as in [Rolli, arXiv v2, Proposition 4](../literature/pdf/Rol13--arxiv-v2.pdf#page=7) and [Section 3.1](../literature/pdf/Rol13--arxiv-v2.pdf#page=11).
Directly,
\[
                       |\psi(jj')-\psi(j)-\psi(j')|\le3
\]
since inverse syllables cancel in the sum and there is at most one merger of noninverse syllables.
Thus the function
\[
             F(jt^k)=|\chi(j)-k|+|k|+2|\psi(j)|
\]
is subadditive up to an additive error of six.
We only need its values on the attaching subgroups.

* For \(x\in X\), \(\chi(x^n)=n\) and \(|\psi(x^n)|\le1\).
  The pure powers of \(r\) have at most one syllable, and for \(br,cr\) the cyclic words and their inverses use only unit steps of \(r\).
  Thus \(F(x^nt^k)\) differs from \(|n-k|+|k|\) by at most two.
* The powers \(u^n\) have \(\chi(u^n)=0\), \(\psi(u^n)=n\) by their reduced words.
  Hence \(F(u^nt^k)=2(|n|+|k|)\), invariant under the swap (3).

At an attached vertex use the realization \(d=(v,g)\in D\) in C1622 with \(g\in A_5\) acting by coordinate permutations in the rational vector space.
Write \(v(d)\) for its translation vector and \(\lambda=\|v(a^3)\|/3>0\) in the Euclidean norm.
Use
\[
                  F(d z^k)=\|v(d)\|/\lambda+|k| .
\]
This is subadditive by the isometric action.
Since \(a^3\) is a nonidentity translation, writing \(p=3l+j\) with \(0\le j<3\) shows
\[
                      \big|\|v(a^p)\|/\lambda-|p|\big|\le C
\]
with a fixed constant for all integers \(p\).
In (2) the word \(x^nt^k\) corresponds to \(a^{n-k}z^k\), so the change of \(F\) across any edge is bounded by an absolute constant for the fixed construction.

Represent the input of length \(N\) by a based path, inserting paths to the respective vertices and back along the fixed finite tree.
There are \(O(N)\) vertex syllables and edge traversals.
In a reduction the sum of all the \(F\)'s is initially \(O(N)\).
It increases by at most a constant at each merger of vertex syllables and each pinch moving a syllable across an edge.
There are \(O(N)\) such operations by decrease in the number of edges or syllables, merging neighboring labels at the same vertex.
Hence each pair of exponents transported across an edge has absolute values \(O(N)\).
For (2) this uses \(|n|\le|n-k|+|k|\).
We can write out the new words explicitly.
Even counting the total length of all these replacements gives only \(O((1+N)^2)\).

The tests at a central vertex use free product reduction and the oracle for \(H\).
For powers of \(x\), read the exponent by \(\chi\) and test the corresponding power.
For \(u\) use \(\psi\) and check equality the same way.
These operations take polynomial time with the oracle, including building the candidate powers since the two counts are bounded by the explicit word length.
At an attached vertex use the translation coordinates and the finite permutation component, which require only sums, permutations and tests in a fixed denominator lattice.
Membership in \(\langle a\rangle\) and its exponent can be tested using the three possible residues modulo three and comparison of the remaining translation with a multiple of \(v(a^3)\).
The separate \(z\)-coordinate is immediate.
Scanning for pinches and reducing to the final graph normal form thus takes polynomial time and makes polynomially many queries, all of polynomial length with bounds independent of \(H\).
This gives a total algorithm whenever the input word algorithm is total.
It also preserves effective marked convergence here, since for each length only group words through a computably bounded length in \(H\) are used.
Equivalently one can simulate the algorithm on the limit on the finite list of input words at that length, recording enough initial word tests in \(H\) to reproduce every answer.

### Choosing the family

Use the construction of [C590](Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations) with the additional disjuncts of [C2535](Yin_C_A2535_v1.md#simultaneous-choice-of-the-family) and [C2586](Yin_C_A2586_v1.md#simultaneous-selection).
For its tentative groups \(H=G(x,i)\), including the cyclic input substitute in that construction, the two generators are \(a,b_0\) there and \(w\) is their word (2) of C590.
The asserted nonidentity follows before making the diagonal choice, by the nontrivial commutator on the two overlapping coordinates in [C590](Yin_C_A0590_v1.md#making-the-word-uniform).
In particular both generators are nonidentity.
At the limit group the same word is nontrivial.
The word algorithms just proved therefore apply throughout.

Before choosing the diagonal program add both of the following tests to the event \(\mathcal E(x)\).

* Reject a failure of the product action condition in C2586 on any finite list of the \(P(G(x,i))\), with repetitions.
* Reject a failure of the effective integer rank tests of [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) for any individual \(P(G(x,i))\).

The first disjunct is uniform by the finite table calculation of C2586 and the word algorithms.
It includes the singleton test giving the integral determinant sign.
Under this sign the rank tests are equivalent to integrality of all complex ranks by C559, including algebraic multiplication models and passage to complex entries.
The enumerated finite interval violations there can be used without knowing the sign, since if it fails the first disjunct already holds.
This gives a uniform semidecision of the enlarged event.

At the selected program \(d_*\), if \(\mathcal E(d_*)\) held then all the encoded machines would halt as in C590 (5).
The positive case there makes all \(H=G(d_*,i)\) sofic with integer complex ranks.
It excludes all earlier disjuncts, including those of C2535 and C2586 by the corresponding sofic cases.
Then the \(P(H)\) are sofic by the first construction, so C2586, part 2 excludes the first new disjunct.

For the other one, \(J=H*\langle r\rangle\) in this positive case has integer ranks by [C454 (2)](Yin_C_A0454_v1.md#statement) for torsion-free sofic vertex groups and trivial edge, with the cyclic case given by the ordinary Laurent ranks on the circle.
The product with \(\langle t\rangle\) retains integer ranks by [C509 (1)](Yin_C_A0509_v1.md#statement), since the rank is the limit of successive differences of integer interval ranks over \(J\).
The attached groups \(D\times\langle z\rangle\) are torsion-free virtually abelian and have integer ranks by [C1389 (2)](Yin_C_A1389_v1.md#coefficients-and-ranks), taking the meromorphic field there and just group ring entries.
The tree for \(P(H)\) has these sofic vertex groups and free abelian edges, so C454 (2) gives integer ranks on \(P(H)\).
This contradicts the enlarged event.

Consequently all assertions of the earlier selection remain true.
Put \(P_i=P(G(d_*,i))\).
The new conditions give part 3, using C2586 for finite graphs and the directed union of finite induced subgraphs for countable ones.
Part 1 follows from the algorithms above and C590, using the same construction at its torsion-free sofic marked limit.
The input \(M_i\) halts exactly in the sofic case for \(G(d_*,i)\), and in the other case its \(w\) is killed by all maps to sofic groups.
The first construction proves part 2 in both cases.
In particular nonhalting is equivalent to absence of nontrivial maps to sofic groups.
The last semidecision assertion follows from the nonenumerability used in C590.

### Comparison

I used the nonsofic examples and limits in C590, the [comparison with finite unitary models in C659](Yin_C_A0659_v1.md#statement), the graph constructions in C2536 and C2587 and the [public discovery check](Yin_C_A2516_v1.md#argument).
For amalgamated soficity I used the [source record for ES10](../audits/literature/ES10/readme.md#unaudited-discovery-overview), with Theorem 1 applied finitely many times.
The further search on split quasimorphisms and groups with no sofic images on 30 December 2026 UTC supplied the attribution to Rolli for the elementary syllable estimate.
The group construction does not use a conclusion about arbitrary unitary ultraproducts.

## Current assessment

[Selected decision](#decision-reviewed-no-sofic-images)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:24 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bernoulli bounds, individual rank integrality, marked limits and polynomial word problems on both sides of the sofic dichotomy. |
| argument | [Argument](#argument) | Normally generating vertex, swapped double, movement of exponents through the tree, strengthened program and the positive case. |
| dependency | [C1622](Yin_C_A1622_v1.md#decision-reviewed-weighted-substitution) | Perfect torsion-free virtually abelian group, lattice coordinates and finite presentation. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms, the coset tree and vertex inclusions. |
| dependency | [C658](Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) | Abelian images in metric ultraproducts of finite unitary and projective unitary subgroups. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant sign, cyclic products and simultaneous selection. |
| dependency | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Bernoulli condition on graphs over amenable edges. |
| dependency | [C590](Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Uniform algorithm, prescribed word, limit and the finite presentation selection. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Joint action tests, their enumeration and sofic case, and passage to graph products. |
| dependency | [C559](Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) | Semidecision of the combined determinant and integer rank test for one group. |
| dependency | [C454](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Integer rank on graphs of torsion-free sofic groups with amenable edges. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Limit of successive interval rank differences in a cyclic extension. |
| dependency | [C1389](Yin_C_A1389_v1.md#decision-reviewed-torus-expansions) | Integer ranks on the torsion-free virtually abelian factors. |
| dependency | [ES10](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for free products of sofic groups with amenable amalgamation. |
| support | [Rol13](../literature/pdf/Rol13--arxiv-v2.pdf#page=7) | Attribution of the signed syllable sum estimate to Proposition 4 with trivial real coefficients. |
| support | [C2587](Yin_C_A2587_v1.md#decision-reviewed-invisible-edges) | Earlier examples with prescribed subgroups in the kernel of all sofic images. |

### Decision reviewed-no-sofic-images

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:29 |
| status | proved |
| reason | R2567 verifies the collapse of both vertices, injective edge maps and torsion, polynomial control of the two kinds of exponents, the enlarged selection and every application of rank and determinant permanence. The finite subgroup restriction for the two metric ultraproducts is retained. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bernoulli bounds, individual rank integrality, marked limits and polynomial word problems on both sides of the sofic dichotomy. |
| argument | [Argument](#argument) | Normally generating vertex, swapped double, movement of exponents through the tree, strengthened program and the positive case. |
| dependency | [C1622](Yin_C_A1622_v1.md#decision-reviewed-weighted-substitution) | Perfect torsion-free virtually abelian group, lattice coordinates and finite presentation. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms, the coset tree and vertex inclusions. |
| dependency | [C658](Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) | Abelian images in metric ultraproducts of finite unitary and projective unitary subgroups. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant sign, cyclic products and simultaneous selection. |
| dependency | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Bernoulli condition on graphs over amenable edges. |
| dependency | [C590](Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Uniform algorithm, prescribed word, limit and the finite presentation selection. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Joint action tests, their enumeration and sofic case, and passage to graph products. |
| dependency | [C559](Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) | Semidecision of the combined determinant and integer rank test for one group. |
| dependency | [C454](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Integer rank on graphs of torsion-free sofic groups with amenable edges. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Limit of successive interval rank differences in a cyclic extension. |
| dependency | [C1389](Yin_C_A1389_v1.md#decision-reviewed-torus-expansions) | Integer ranks on the torsion-free virtually abelian factors. |
| dependency | [ES10](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for free products of sofic groups with amenable amalgamation. |
| support | [Rol13](../literature/pdf/Rol13--arxiv-v2.pdf#page=7) | Attribution of the signed syllable sum estimate to Proposition 4 with trivial real coefficients. |
| support | [C2587](Yin_C_A2587_v1.md#decision-reviewed-invisible-edges) | Earlier examples with prescribed subgroups in the kernel of all sofic images. |
| review | [R2567](../audits/reviews/Yin_R_A2567_v1.md#finding) | Independent check of the entire statement and argument, all direct applications and the two cited external passages. |
