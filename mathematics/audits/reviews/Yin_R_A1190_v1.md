---
author: Yin
---
# Leading coefficients, unitary lifts and an idempotent radical

## Finding

At 2026-12-22T05:43 UTC I found that the [argument of C1239 v1](../../claims/Yin_C_A1239_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1239_v1.md#statement).
I checked Git blob `6fef304c025047f289f9841230f9761992969c1f`.
The last construction gives an algebraic example with tracial leading coefficients.
Whether such a radical can occur at a marked group limit remains open.
This finding concerns the Claim alone.

I independently reviewed the proof for Yin in an isolated agent context, with no role in its development or repair.
I received the fixed input, scope and applicable requirements without development discussions, author defenses or prior verdicts.
I formed my initial findings from the statement, argument, declared inputs and source evidence before consulting assessment decisions and earlier project reviews.

### The localization and its first quotient

For two fractions with pivots \(Q_i\), the upper triangular pivot with off-diagonal block \(-C_1B_2\) contributes the cross term \(B_1Q_1^{-1}C_1B_2Q_2^{-1}C_2\) in the required order.
The remaining terms use the two diagonal inverses and the polynomial blocks.
This verifies the [C810 presentation](../../claims/Yin_C_A0810_v1.md#evaluating-the-localization) directly for either base ring.
The border has Schur complement \(A+BQ^{-1}C\), so invertibility after applying \(\theta\) suffices to invert it in \(S\).
Thus the image is division closed, and the nonunits form its kernel \(I\).
Closure of the pivot set under adjoints gives the involution.
Over \(O\) a nonzero residue entry is a unit, so elimination lifts matrix inverses.
Each word relation holds on its own set in \(\omega\).
If evaluation factored through \(D\), elimination would preserve the ranks of every polynomial matrix under the resulting division ring inclusion.
The two rank counts in C1191 (4) exclude this even if \(D\) is a proper residue subring.

The multiplication isomorphism in NR01 identifies \(X\otimes_R Y\) with \(X\otimes_S Y\) for right and left \(S\)-modules by insertion of the two copies of \(S\).
Together with first self-Tor vanishing, injectivity of \(I\otimes_R S\to S\otimes_R S\) gives \(\operatorname{Tor}_1^R(D,S)=0\).
In the other variable \(D\otimes_R I\to D\otimes_R S\) vanishes.
The connecting isomorphism thus has target \(I/I^2\), with left \(D\)-action and right \(S\)-action by naturality.
The latter factors through \(D\).
No higher Tor vanishing is needed.

Multiplication by \(I\) strictly raises each finite degree on either side, leaving precisely the residue actions on each quotient in (2).
The kernel of the coefficient at degree \(\gamma\) on \(I_{\ge\gamma}\) is \(I_{>\gamma}\) by C1191 (5).
If \(\alpha(J)\ne0\), some member of any finite generating set of \(J\) attains its least finite value.
The coefficient there vanishes on \(IJ+JI\), and the same argument applies to \(I^2\) if \(I\) has a least finite value.
For \(I=I^2\), any expression for \(x\in I\) of finite value \(\gamma\) as a finite sum of products in \(I\) must include a product of value at most \(\gamma\).
Both factors then have finite positive value and the smaller works for \(\eta\).

### Derivations

Extending a basis of \(R\) to one of \(D\) gives the prescribed linear section upon lifting the additional vectors.
In \(S/I^2\) the extra term in a product of section values is \(s(a)s(c)-s(ac)\).
Applying the product rule with \(b=\partial s\) gives its image \(ab(c)+b(a)c-b(ac)\).
Conversely the mixed terms act through \(D\) and \(\varphi\) kills \(I^2\), so (4) makes the proposed extension a derivation on every product.

For the specified \(V\), the group basis permits complex-linear extension of the restricted derivation, with the opposite multiplication in the second tensor factor as in C923.
Its extension to the actual complex regular closure restricts to \(D\), since that closure contains the scalar inverses used to generate \(D\).
Pullback agrees on the group ring and the inverse rule forces agreement on all the inverted matrix entries.
It annihilates \(I\), excluding every nonzero \(\varphi\) satisfying (4) for this target.
The action by multiplication in (2) alone gives no such identification with \(V\).

### Comparison at all values

The class-wide ray hypothesis applies to concatenated markings by direct product with product trace.
A uniform bound on the negative logarithmic integral would control the small positive mass by \(O(1/T)\) below \(e^{-T}\), excluding the assumed rank loss.
Thus C1193 gives integral ranks in this case.
For any stated lattice, C1191 (7) writes the rank of each regular expression as a difference of two polynomial ranks.
Hence a zero class gives exact zero along \(\omega\) for each fixed expression, simultaneously for any finite list.

Shalom's finite list and both unitary identities therefore hold for both tuples on a common set.
Their differences tend to zero in measure by equality of residues and in \(L^2\) by the unitary bound.
Telescoping applies to all words of the fixed Kazhdan set.
The displacement bound on \(1-T_j\) uses the representation \(Z_j(\,\cdot\,)\xi U_j(\,\cdot\,)^*\), since the invariant component contributes zero displacement.
The polar part intertwines by uniqueness, and its difference from \(T_j\) tends to zero in measure by the modulus formula.
Its initial and final projections commute with the respective tuples and lose vanishing trace.
The relative inverse identities hold in both reducing corners even at a singular matrix, which proves (7) and the zero case of (5).

Discarding a corner costs the same rank after any positive rescaling.
For the other errors, truncating a tight factor at a large bound costs arbitrarily small rank, and multiplying the remaining bounded part by a factor tending to zero in measure preserves that convergence on either side.
Thus the difference at the scale of \(r(u)\) vanishes in measure.
At equal value the chosen scale is the same, and at lower value it is eventually smaller along \(\omega\).
Either case for a nonzero difference would contradict the zero-kernel law at its own scale.
Applying (5) to differences makes substitution well defined and its strict estimate fixes every graded class.
All localized pivots reduce to units, so a star lift of \(D\) would annihilate the radical despite (5).
Likewise \(\alpha h\) preserves the value of every element, contradicting strict increase at a least generator when (6) applies with nonzero image.
A star section gives such an \(h\) by composition with \(\theta\), and sums of the indicated ideals still have zero image.

### The algebraic example

Doubling the dyadic denominator makes the first exponent even.
The first commutator coefficient is twice a cross product, so its nonzero value forces independent initial directions.
At each subsequent order the discrepancy is imaginary by unitarity, and the sum of the perpendicular planes is the full imaginary space.
Terms of degree at least three involving the new coefficient start above that order.
Thus the recursion stays within one Laurent series field for each factorization, and iterating gives countably many generators, each a commutator in the resulting nontrivial group.

A color in the smaller face determines the translating element uniquely.
This gives unique path lifting in both directions and multiplication of labels along triangles.
The endpoint records the product, and all translates occur by connectedness.
For a closed lift the reduction to singletons takes place within cones on the larger faces.
The neighbors of a third-color vertex can be joined in the other two colors, and each replacement triangle spans a face.
The remaining loop contracts through one third-color vertex.
Hence the loop group is exactly \(K\).

The Magnus coefficient uses every successive syllable, and multiplying on either side preserves the first differing homogeneous part.
The resulting order restricts to each finite alphabet, so the ordered series identifications agree under inclusion.
Four real coordinate series give a faithful quaternion series representation with nonzero leading product.
Finite left dimension then makes \(D\otimes_{\mathbb R}\mathbb H\) division.
The two-by-two representation respects both the commuting factors and adjoints.
Finite families of circular letters and their adjoints are invertible linear changes of free semicircular families.
Their Fock realizations agree on overlaps by rational generation, with the right words ensuring faithfulness on the countable model.

For \(H^*H\) the normalized law is compactly supported and has zero mass at zero.
Its formal transform converges at infinity, giving the asserted polynomial relation for \(f\) after substituting \(-s\) and multiplying by \(-s\).
Analytic continuation on \(s>0\) and removal of common powers of \(s\) give \(\mu([0,s])\le 2f(s)=O(s^{1/l})\).
At \(s=e^{-2T}\) this bounds the logarithmic upper tail of the inverse by an integrable exponential.
Borders realize the rational entries using invertible polynomial pivots.
The sum, product and block bounds of C1193 apply to the element and its inverse, controlling both signs of the logarithm.

No arrow ends at \(o\), so after triangle reductions every negative letter in an unstarred run pairs with its following positive letter and the remaining positives start at \(o\).
Reversal gives the starred decoding on a disjoint alphabet.
The free group words are linearly independent, proving injectivity on \(R\).
The tree recovers the letters in the residue and a nontrivial loop detects \(\alpha(I)\ne0\).
Perfectness kills the loop homomorphism in \(1+I/I^2\), also giving the adjoint relations modulo \(I^2\).

Real and imaginary coefficient series separate in the complex ordered field, making the complexification of \(D\) a domain and hence division by finite left dimension.
It generates and lies in the complex free field.
The real block of every full complex polynomial pivot is consequently invertible after reduction and then over \(S\).
Commutation with the block for \(\mathrm i\) puts the inverse in the complexification.
Free-field localization applies, and conjugation fixes the real rational expressions in the lifts.
Modulo the loop ideal the resulting section contains every arrow and its adjoint in its image.
It also contains every required inverse matrix entry by applying the section to the inverse over \(D\).
Thus the loop ideal equals \(I\), proving \(I=I^2\).
A loop difference with nonzero evaluation generates a principal ideal witnessing the final failure of descent.

### Source scope

I found no unresolved source dependency at these uses.
I checked the relevant arguments and independent findings [R1142](Yin_R_A1142_v1.md#finding), [R1144](Yin_R_A1144_v1.md#finding), [R881](Yin_R_A0881_v1.md#finding) and [R798](Yin_R_A0798_v1.md#finding) for C1191, C1193, C923 and C844 respectively.
For the latter I checked the [dual criterion](../literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route), [injectivity](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [free-field evaluation](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) at their recorded scopes.
I checked the block calculation, Magnus order and Kazhdan pair convention directly and compared [R762](Yin_R_A0762_v1.md#finding), [R513](Yin_R_A0513_v1.md#finding) and [R749](Yin_R_A0749_v1.md#finding).

I used the source units below for first Tor, ordered series and free-field localization.
I read the prescribed-generator construction in the proof of Theorem 3.4.5 in the 2007 draft, pp. 187–188, and the factor set in Weibel §9.3, pp. 311–312.
I checked Anderson's arXiv v3 Theorem 1 and §§2.1.3, 2.3.1–2.3.2 for algebraicity, normalized matrix state and formal transform.
I accept these external inputs at their stated scopes without a new full audit of their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1239_v1.md#statement) | All hypotheses and conclusions, including (1)–(6) and the separate algebraic example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1239_v1.md#argument) | Whole proof, including both localizations, the scaled corner comparison (7), the coefficient law and failure of descent. |
| [Finding](#finding) | [C810](../../claims/Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit) | Block fractions, order of multiplication and lifting a unit by bordering. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Division ring, graph ranks, residue, scaling, tightness and leading coefficients. |
| [Finding](#finding) | [C1193](../../claims/Yin_C_A1193_v1.md#decision-reviewed-ray-test) | Integrality for the tensor-stable family under loss and positive logarithmic moments of sums, products and blocks. |
| [Finding](#finding) | [Neeman and Ranicki](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 for the universal localization before quotienting. |
| [Finding](#finding) | [C923](../../claims/Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Actual complex regular closure and both actions on the coarse affiliated module. |
| [Finding](#finding) | [Bekka, de la Harpe and Valette](../../literature/pdf/BHV08--draft-2007.pdf#page=193) | Shalom's finite list of relations on the chosen marking. |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#scope-of-the-action-hypothesis) | Two-sided Magnus order on finite words in the countable alphabet. |
| [Finding](#finding) | [Cohn and Lewin](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Ordered series fields and free-field identification for real and complex coefficients. |
| [Finding](#finding) | [Free-field localization](../literature/Yin20/Yin_U001.md#3-free-fields-and-the-retained-localization-interface) | Full polynomial pivots on each finite complex alphabet. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Fock realization of the semicirculars and free-field evaluation on circulars and their adjoints. |
| [Finding](#finding) | [Anderson](../../literature/pdf/And14--arxiv-v3.pdf#page=1) | Theorem 1, normalized state and Stieltjes convention for positive polynomial matrices. |
| [Finding](#finding) | [Weibel](../../literature/pdf/Wei94--chapter-9.pdf#page=12) | Factor set and coboundary sign in the split square-zero extension. |
| [Finding](#finding) | [C797](../../claims/Yin_C_A0797_v1.md#a-bound-from-a-spectral-gap) | Displacement inequality on the orthogonal complement of invariant vectors. |
