---
author: Yin
---

# Independent review of integral ranks for affine and unipotent actions and extensions with a free kernel

## Unipotent extensions

At 2026-12-13T03:28 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0428_v1.md#statement) and [entire argument](../../claims/Yin_C_A0428_v1.md#argument) of the [working candidate dated 03:25 UTC](../../claims/Yin_C_A0428_v1.md#decision-unipotent-extensions).
I was a separate agent with no role in the proof development.
I received the fixed work, assignment and human objective, without drafts, development discussions or defenses.
I reconstructed the argument and reported my initial findings before consulting prior project reviews of its inputs.
I also checked the clarification specifying even powers in the example and the reviewed decision on the unchanged first and leading term calculations.

The proof establishes the full statement under the standing hypotheses that \(Q\) is torsion-free, sofic and satisfies complex strong Atiyah.
I found no unresolved mathematical dependency at this scope.
In particular, no restriction on the action or splitting is needed for free kernels of ranks two through four.
For a general kernel in (2), the two displayed kernel hypotheses give torsion-freeness of \(G\) and the domain property of \(\mathbb CG\).
The rank argument applies to \(G/Z(H)\) and reaches \(G\) under the specified additional conditions.

### Representations and the two rank estimates

For a quotient of a layer \(W\) by an invariant \(K\), the map sending \(w+K\) to \((v\mapsto w\wedge v)\) on \(\det K\) has kernel zero by extending a basis of \(K\).
This gives precisely the tensor with the inverse determinant in the proof, including the cases \(K=0\) and \(K=W\).
Intersecting the filtration with a subspace or taking its image in a quotient gives the required subspaces or quotients of the individual layers.
In characteristic zero the exterior power embeds in a tensor power.
Distributing the latter over finite sums preserves the allowed factors, and a determinant character has dimension one.
Any finitely many vectors needed in a finite-image factor lie in the finite-dimensional span of their orbits.
Tensoring is exact over the field, so refining the induced tensor filtration gives the pairs of layers claimed.
The perfect wedge pairing then gives duals in every positive dimension.
The zero space, pullbacks, direct sums and concatenation for extensions give the remaining cases.
These arguments apply after complexification without demanding a rational splitting as representations.

I checked the [polynomial ring](../../claims/Yin_C_A0426_v1.md#the-polynomial-ring) and [Taylor representation](../../claims/Yin_C_A0427_v1.md#two-finite-matrices-at-each-order), reusing [R368](Yin_R_A0368_v1.md#twisted-polynomials) and [R369](Yin_R_A0369_v1.md#taylor-ranks) for the unchanged proofs.
The former supplies a graded domain with the monomials as a right basis over the actual division closure \(D(Q)\) under exactly (F).
The latter applies to every rational action of positive finite dimension.
In logarithmic coordinates the column of coefficients of the linear form associated to \(a\) becomes \(\rho(g)a\) under substitution by \(g\).
Thus left multiplication by the displayed exponential times \(g\) on the truncated ring acts by the Taylor matrix, including the group coefficient on the right of each output monomial.
Eliminating over \(D(Q)\) preserves the affiliated rank by invertible row and column operations and gives the right dimension \(a_k\).
The trace gives rank one to a single pivot.

The projection from the image at order \(j+1\) to the image at order \(j\) is onto by input lifting, since the discarded degree cannot contribute below \(j\).
Its kernel identifies with \(I_j\), also for \(j=0\) with zero lower image.
For a lifted input representing \(u\in I_j\), all possible changes in the output have degree at least \(j+1\).
Right multiplication by a homogeneous \(v\in S_t\) shifts these changes past degree \(j+t\), and associativity gives exactly \(uv\) at that degree.
This proves the graded right module assertion without taking an inverse limit.

Successive coordinate projections of the remaining kernels give exact sequences in each degree.
Every nonzero image contains some nonzero homogeneous \(p\) of fixed degree \(t\), and \(w\mapsto pw\) is right \(D(Q)\)-linear and injective on each \(S_{j-t}\).
Each such image therefore contributes between \(h_{j-t}\) and \(h_j\) in degree \(j\), with zero lower bound when \(j<t\).
Adding these bounds gives the first pair of inequalities in (3), and summing over \(0\le j<k\) gives the second pair.
For \(j\ge t\) and \(k>t\) the two ratios for a shift are
\[
 \frac{h_{j-t}}{h_j}=\prod_{r=1}^{d-1}\left(1-\frac{t}{j+r}\right),
 \qquad
 \frac{b_{k-t}}{b_k}=\prod_{r=0}^{d-1}\left(1-\frac{t}{k+r}\right).
\]
Each deficit is bounded by the sum of the subtracted fractions.
The finitely many earlier indices can be absorbed in the constants, and the first product is empty for \(d=1\).
Thus the common limit is the number \(l\) of nonzero images, including \(l=0\) for the zero matrix.
The [Taylor rank formula](../../claims/Yin_C_A0427_v1.md#rank-formula) identifies it with \(\operatorname{rk}_G A\), bounded by the number of inputs and outputs.
The permutation construction there works on the subgroup generated by each finite set of labels and translations after clearing their denominators and those of the generator actions and inverses.
This supplies soficity without reducing the whole additive rational group modulo a prime.
Torsion projects trivially to \(Q\) and then vanishes in the additive kernel.
For \(d=0\) only \(Q\) remains.

### Triangular groups and the passage to marked limits

Deleting the initial block leaves a split extension by the additive space of maps from the tail to \(W_0\).
The lift with diagonal blocks \(\rho_0(g),P\) acts by \(X\mapsto\rho_0(g)XP^{-1}\).
The tail flag is invariant under the smaller triangular group and its layers are pulled back from \(Q\).
The tensor with the dual tail satisfies (F), so the affine result applies at every induction step, beginning with one block and covering zero blocks as well.

For \(x,y\) over \(g,h\), put \(u_x=M(x)\delta(g)^{-1}\).
Then \(u_{xy}=u_x\delta(g)u_y\delta(g)^{-1}\).
This verifies the homomorphism even with nonfaithful diagonal action or nonsplit extension.
The \(Q\)-coordinate detects every element outside \(H\), and on \(H\) the triangular part equals the given matrix.
Direct sums combine finitely many such tests, with the trivial representation sufficient if there are no kernel tests.
Thus no torsion survives and no single faithful representation is required.

On each finite marking all relators persist in the images and every nonrelator survives eventually.
Taking a finite model for the \(j\)-th image with error at most \(1/j\) on the radius \(j\) ball proves soficity of the limit.
The image groups inherit soficity by substitution of words and integer ranks by the [coset representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), also checked in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
Left convolution restricts to identical copies on right cosets and the group trace uses the identity coset.
For a fixed matrix choose the same word lifts throughout.
Inversion on the group basis converts left column action to right row action by the matrix with transposed indices and inverted words, preserving the complex coefficients and the sum of diagonal traces.
Thus [JZ19, Corollary 1.4](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) gives convergence through sofic marked groups.
Integer ranks have integer limit, and the kernel dimension is \(n\) minus this rank.
Finite supports suffice even for uncountable groups.

### Detection in the augmentation quotients

The first nonzero superdiagonal of a unitriangular matrix scales by the exponent under positive powers, excluding torsion in every detecting target.
The linear extension of a size \(k\) representation sends the augmentation ideal into strictly upper triangular matrices and kills its \(k\)-th power.
Consequently the \(B_k\) separate elements of \(H\).
Separation by torsion-free targets excludes torsion in \(H\), and every torsion element of \(G\) must lie in \(H\) since \(Q\) is torsion-free.
Modulo the square, \(h-1\) is additive in \(h\) and the reverse map sends each difference to its abelianization class, killing products of two differences.
This checks the rational form of the [first moment](../../claims/Yin_C_A0425_v1.md#the-first-moment-on-the-kernel-of-a-group-quotient).
The products of \(j\) differences span the degree \(j\) quotient and each factor can be taken modulo the square.
Thus (4) is an equivariant surjection from a finite-dimensional tensor power.
Inner actions are trivial there and (F) passes to its image.
Together with degree zero this proves finiteness of every \(B_k\) without finite generation of \(H\).
If \(V_H=0\), all these quotients reduce to the scalars and separation forces \(H=1\).

Conjugation on \(B_k\) factors through \(G/Z(H)\) because \(Z(H)\) centralizes \(H\) and is characteristic in the normal subgroup \(H\).
Each noncentral \(h\) moves some \(u\), and separation applied to \(huh^{-1}u^{-1}\) detects this in a quotient.
These are precisely the tests needed for the nonidentity elements of \(H/Z(H)\).
Additional representations for the center suffice to test all of \(H\).
In the split case the operators \(L_h\rho(g)\) multiply according to the semidirect law, preserve the filtration and act on its layers through \(g\), since \(L_h-I\) raises degree.
Evaluation on the unit separates all kernel elements.
For an automorphism subgroup take \(Q\) to be its given image on \(V_H\).
Every nonidentity element of the kernel of this map moves an element of \(H\), so the same \(B_k\) supply the required tests and the layers factor through this \(Q\).

For free groups the [truncated series calculation](../../claims/Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) and [R334](Yin_R_A0334_v1.md#marked-limits-and-the-free-case) apply over \(\mathbb Z\) and hence over \(\mathbb Q\).
The word taking one letter from each successive syllable has nonzero coefficient equal to the product of the signed exponents, since adjacent letters differ.
Decreasing degree order makes left multiplication upper unitriangular.
A reduced word commuting with a basis element is its power, as seen by removing initial and terminal powers of that letter and comparing conjugates.
Two different basis elements therefore give trivial center in rank at least two.
The abelianization action automatically satisfies (F) through rank four, and the larger finite ranks retain the stated hypothesis.
In rank one the center is all of \(H\), so the argument for the quotient alone gives no new rank conclusion for the extension.

### The center in the nonsplit case

Put \(A=Z(H)\) and \(P=G/A\).
The preceding separation argument gives all three base hypotheses for \(P\), independently of the domain assertion for \(G\).
Conjugation on \(B_k\) is a \(P\)-action whose layers are pulled back from \(Q\).
The logarithms of central elements add because the differences commute in the nilpotent ideal, and the truncated exponential inverts the logarithm there.
Equivariance makes \(N_k\) normal in \(G\).
Compatibility with truncation and separation give \(N_{k+1}\subseteq N_k\) and \(\bigcap_k N_k=1\).
The image \(A_k\) is torsion-free abelian, and clearing denominators identifies its rationalization with its span in \(B_k\).
This span inherits (F) as a \(P\)-subrepresentation.

The kernel of \(G/N_k\rightarrow P\) is \(A/N_k\simeq A_k\), with exactly the conjugation action just checked.
The [leading term calculation](../../claims/Yin_C_A0425_v1.md#leading-terms-for-an-abelian-kernel) applies even if \(A_k\) is infinitely generated.
Distinct exponents in each finite support remain distinct in the complexification and a separating functional gives a nonsingular Vandermonde system.
Hence each nonzero factor has a nonzero least homogeneous part across its cosets.
At the sum of the two least degrees the section cocycle contributes only its constant term, and the first label acts on the second polynomial.
This is the product in the group-algebra part of the domain from C426 applied to \(P\).
It rules out a zero product with two nonzero factors, including \(A_k=0\).
For two nonzero elements of \(\mathbb CG\), finitely many nonidentity differences of support elements survive simultaneously for sufficiently large \(k\).
Their images are therefore nonzero and a zero product would still map to zero.
This last inference needs neither rank convergence nor a splitting of \(G/N_k\).

I compared the [initial C425 decision](../../claims/Yin_C_A0425_v1.md#decision-first-order-tests) cited by the candidate with the [reviewed decision](../../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests).
Both specify the same statement and proof, including (11)–(12).
I used [R367](Yin_R_A0367_v1.md#first-order-tests) for the unchanged inputs, including its check of Milne, Chapter II, Lemma 2.6, and verified the coefficient and action changes above.

### Consequences and the two prime orders

The subgroup argument also preserves torsion-freeness and the domain property, the latter by inclusion of group algebras.
For each torsion-free group with integral ranks the [division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) gives a division ring inside the affiliated algebra, excluding zero divisors.
On every finite generating marking of a finitely generated subgroup, each element of that division ring has kernel projection zero or the identity.
The [C131 criterion](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) therefore identifies the unrestricted equation with division-closure membership in both directions.
I checked the tensor and projection arguments and used the [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits) for the equivalence originally self-reviewed in C131.
The existential bounded fractions and finite-rank tuple refer to the same affiliated operator, including unbounded inputs.
No inference from the domain property alone is needed.

For the example I checked the [congruence group calculation](../../ledger/Yin_L_A0001_v2.md#the-containing-pro-three-group).
The filtration by powers of three has elementary abelian successive quotients and completeness gives the inverse limit.
The nine entries give analytic coordinates on \(I+3M_3(\mathbb Z_3)\), a compact open subset on which the determinant is a unit.
Cubing raises the minimum valuation of the difference from the identity by exactly one, while powers prime to three preserve it.
Thus \(\Gamma(3)\) embeds in a torsion-free group covered by [JZ19, Corollary 1.2(4)](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups).
Its finite modular images also separate every finite list, providing soficity.
The two permutation representations have finite image and the natural representation has dimension three.
The diagonal matrices and their inverses preserve the integral lattices, and block multiplication and inversion preserve integral upper blocks.
The even powers \(q^{2n}=I+6nE_{12}\) act trivially on \(S_2\) and have distinct dual actions.
The element \(q\) fixes \(e_3,e_3^*\) and its two finite reductions have orders two and five, giving those exact orbit sizes on the respective blocks.
In each finite \(p\)-group image at least one orbit collapses since the new sizes divide both the old sizes and a power of \(p\).
Writing the two differences as \(I+X,I+Y\), one has \(X^2=Y^2=YX=0\).
Their commutator is \(I+XY\) with the nonzero outer product shown, yet it vanishes in every such image and therefore in every pro-\(p\) target.
This verifies the obstruction to separating that element by those homomorphisms alone.

### Source and conclusion boundaries

I accept LL18, Theorem 2.3(3), arXiv v3, pp. 9–10, and JZ19, journal pp. 466–470, at the interfaces checked above.
I used the recorded edition-specific inspections in [R368](Yin_R_A0368_v1.md#sources-and-limits-of-inspection), [R369](Yin_R_A0369_v1.md#sources-and-limits), [R334](Yin_R_A0334_v1.md#source-evidence-and-limits) and the JZ19 source unit.
The [constant cases](../literature/JZ19/Yin_U001.md#constant-function-defect) need no finite field-degree assertion for constants.
The [cutoff correction](../literature/JZ19/Yin_U001.md#lemma-910-2-completion) and its [independent inspection](Yin_R_A0003_v1.md#whole-argument-finding) cover distinct eigenvalues with the full tensor codomain.
The [historical citation question](../literature/JZ19/Yin_U001.md#exact-rank-to-length) leaves the mathematical extension statement supported.
I checked source applicability using these records without a fresh audit of the original papers or FL06.
This review makes no priority finding and leaves open the unrestricted [Atiyah](../../tasks/Yin_T_A0001_v1.md#contract), [zero-divisor](../../tasks/Yin_T_A0002_v1.md#contract) and [deletion](../../tasks/Yin_T_A0003_v3.md#contract) questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Unipotent extensions](#unipotent-extensions) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Unipotent extensions](#unipotent-extensions) | [Statement](../../claims/Yin_C_A0428_v1.md#statement) | All group and action hypotheses, (1), every branch of (2), automorphisms, subgroups, zero products and deletion. |
| [Unipotent extensions](#unipotent-extensions) | [Argument](../../claims/Yin_C_A0428_v1.md#argument) | Whole argument through (1)–(4), all separation and filtration constructions, the nonsplit center and the example with the explicit even powers. |
| [Unipotent extensions](#unipotent-extensions) | [Working candidate](../../claims/Yin_C_A0428_v1.md#decision-unipotent-extensions) | Statement, proof and direct inputs of the 03:25 UTC decision. |
| [Unipotent extensions](#unipotent-extensions) | [Polynomial domain](../../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Both graded domains under (F), right coefficients and multiplication. |
| [Unipotent extensions](#unipotent-extensions) | [Taylor formula](../../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) | Rational affine action, finite models, logarithmic coordinates and the actual normalized rank limit. |
| [Unipotent extensions](#unipotent-extensions) | [Initial first-order tests](../../claims/Yin_C_A0425_v1.md#decision-first-order-tests) | First augmentation quotient and (11)–(12) in the original cited argument. |
| [Unipotent extensions](#unipotent-extensions) | [Reviewed first-order tests](../../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) | Same first quotient over the rationals and the nonsplit leading term rule on every central image. |
| [Unipotent extensions](#unipotent-extensions) | [Separated free groups](../../claims/Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Truncated unitriangular representations of free groups only. |
| [Unipotent extensions](#unipotent-extensions) | [Sofic limits](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Corollary 1.4 with fixed complex word lifts, both action conventions and unnormalized matrix trace. |
| [Unipotent extensions](#unipotent-extensions) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of supported regular ranks by the coset decomposition. |
| [Unipotent extensions](#unipotent-extensions) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) in the torsion-free complex case. |
| [Unipotent extensions](#unipotent-extensions) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Both implications for every affiliated input on each finite generating marking under the division-ring conclusion. |
| [Unipotent extensions](#unipotent-extensions) | [Congruence group](../../ledger/Yin_L_A0001_v2.md#the-containing-pro-three-group) | Torsion, reduction, subgroup and complex strong Atiyah hypotheses for the example. |
