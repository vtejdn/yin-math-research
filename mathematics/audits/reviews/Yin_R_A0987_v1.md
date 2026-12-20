---
author: Yin
---

# Independent review of maximal Sylvester rank extensions over fields

## Finding

At 2026-12-20T20:59 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1028_v1.md#statement) and [argument](../../claims/Yin_C_A1028_v1.md#argument) of C1028 v1 [registered at 2026-12-20T20:54 UTC](../../claims/Yin_C_A1028_v1.md#decision-initial).
I was a separate Codex reviewer with no role in proof development.
I received the fixed claim, the applicable rules and human scope, and access to the named inputs and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract).
I checked the argument and its inputs before comparing the relevant parts of [R981](Yin_R_A0981_v1.md#finding) and [R983](Yin_R_A0983_v1.md#finding) on two earlier claims.
I received no development discussion, author defense or prior verdict on C1028.

**Mathematical finding.**
The argument establishes all three parts and the complex characterization, including the value of (1) at a nonmaximal starting rank.
I found no unresolved mathematical step.
The conclusion concerns extensions of a fixed normalized matrix rank and leaves the broader spectral and tracial objectives of A0009 outside this finding.

### Separability and the diagonal

Passing from \(M\) to \(P\) uses the same block representation for both ranks.
It respects products, direct sums and block triangular forms, and the divisor \([P:M]\) normalizes the repeated identity over the real rank values even in positive characteristic.
On extending the restriction of scalars of \(A\) from \(k\) to \(P\), evaluation at the distinct conjugates of a primitive element gives an invertible Vandermonde change of scalar coordinates.
The sum over conjugate blocks is the common rank of a matrix over \(R\).
Every difference of corresponding block ranks is nonnegative, so the difference at the inclusion vanishes.
This works for each finite list of coefficients, with no normality requirement on \(L/k\).

When \(k_s=k\), a monic factor over \(L\) of an irreducible separable polynomial over \(k\) has all coefficients in \(L\cap k^{\rm sep}=k\).
This gives a field at each finite separable stage and hence in their directed union after tensoring with \(L\).
In \(\bar k\otimes_k L\), a common Frobenius power of any tensor with nonzero product image belongs to this field and remains nonzero, making the original tensor a unit.
In characteristic zero the field already equals the whole ring.

For a proposed annihilation \(xy=0\), the finitely generated coefficient algebra over \(\bar k\) in \(\Omega\) is a domain.
The identity holds in its tensor product with \(L\) over \(k\) by injectivity under extension of the first factor.
Preserving a nonzero first coefficient of \(y\) suffices because the second coefficients are independent over \(k\).
For \(x\), at least one coefficient combination from expanding the second factors in a basis over \(\bar k\) must be nonzero, or the product image would vanish.
Independence of that basis applies after specialization, when the new combinations lie in \(\bar k\).
Inverting the product of the two selected elements leaves a nonzero finite type algebra whose residue at any maximal ideal is \(\bar k\).
The resulting unit cannot annihilate the surviving tensor.
Thus no element inverted in \(T_{\mathfrak m}\) kills a nonzero element of \(T\), even if nilpotents occur.

### Finite matrices and the order on extensions

The first copy of \(L\) makes the diagonal map on \(T\) surjective.
Krull intersection applies to the Noetherian local ring as a finite module over itself, so the filtration on the embedded finite-dimensional \(L\otimes_k W'\) eventually vanishes.
The induced graded pieces for \(L\otimes_k W\) inject into the larger graded pieces.
In the resulting simultaneous bases the difference \(1\otimes c-c\otimes1\) increases filtration degree.
With right multiplication of rows this gives \(\dim_k W\) diagonal blocks \(D\) after deleting the complementary output columns.
The changes of basis use central scalars, and the Sylvester product and triangular axioms give (3) for rectangular matrices.
Dividing by \(\dim_k W\) and taking the infimum preserves the bound for each competitor.

Transitivity of separability gives the same comparison over \(k_s\).
Every restriction at \(k_s\) has a lift by natural extension, and comparable lifts must have identical restrictions.
Consequently the greatest element in each fiber is maximal globally and is the only maximal element above any member of that fiber.
A global greatest element forces a single fiber, and in that case composition identifies its greatest element with \(N_{L/k}(r)\).
Restriction and the natural lift are continuous affine inverses on the indicated spaces.
For their composite on all extensions, the gain at each matrix is continuous, affine and nonnegative.
The common zero set is the range of this retraction and is a closed face, since a strict convex combination can have zero gain only when both endpoint gains vanish at every matrix.

### Complex scalars

Every automorphism over \(a\) preserves the order and the fiber, hence fixes its greatest rank.
For the converse I checked the [interpolation argument](../../claims/Yin_C_A1022_v1.md#interpolation-at-a-point) for arbitrary ranks.
On a component of the closure the dense evaluations span the dual of the bounded-degree polynomial space.
Their upper bound and the filtered triangular lower bound give \(h_n\sigma(D(z))\le h_{n+l}b\) for sublevel \(b\ge0\).
A violation forces exponential growth against a polynomial bound, or is immediately impossible for \(b=0\) or degree bound \(l=0\).
This proves closedness without invariance.

Under invariance the coefficients in \(R_a\) stay fixed, and the reduced echelon basis of each space of vanishing polynomials is unique.
Its entries lie in \(a\) by the [fixed-field argument](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group), since any element outside \(a\) can be translated in a transcendence basis.
Thus the sublevel at \(\sigma(D(z))\) contains \(V_z\).

If a complex polynomial is nonzero somewhere on \(V_z\), at least one component over \(a\) in a coefficient basis is nonzero there and therefore at \(z\).
Specializing \(a[z_1,\ldots,z_s]\) with that component inverted preserves all equations of \(V_z\), and independence over \(a\) ensures the original polynomial survives.
This gives a nonempty dense set of \(a\)-points even for the complex Zariski topology.
The supremum in (2) is bounded by the matrix size and is common to the fiber.
Closedness at this supremum bounds every competitor from above, and the preceding inclusion gives equality for invariant ranks.
Every finite matrix admits such a scalar presentation, so equality on all tests is sufficient for greatestness in the fiber.

### Source coverage

I checked [JL21 in arXiv v2](../literature/JL21/readme.md#arxiv-v2) against [U002](../literature/JL21/Yin_U002.md#jl21-u002).
A normalized rank forces invariant basis number by testing rectangular mutual inverses.
The scalar units in Examples 3.5 and 5.5 act trivially on the base, so Remark 5.6 applies to every rank.
Equation (5) and Lemma 4.1 use the same left modules and row multiplication, with free rank \(\dim_k W\) and independence of the output enlargement.
I checked the limit and infimum in Theorem 6.7 through Lemmas 6.3 and 6.4.
In the containment case on [p. 19](../../literature/pdf/JL21--arxiv-v2.pdf#page=19), the induction bound uses \(C\dim(\mathcal W_1\mathcal V)\) since \(\mathcal W\mathcal V=\mathcal W_1\mathcal V\).
The extra subscript on \(\mathcal V\) in the display is harmless.

The [degree convention in U002](../literature/JL21/Yin_U002.md#degree-convention-in-the-tiling-argument) agrees with the required dimensions and decomposition on pp. 23–24.
With degree at most \(n\) for \(Q_{Y,n}\), the box \(Q_{Y,n-1}\) has side \(n\), the enlarged dimension ratio tends to one, and \(n\mid n'\) partitions exponents on the old variables into disjoint translates of that box.
The algebraic case uses bases of finite subextensions directly.
I checked Example 7.5 and the separated subspace and continuity estimates in Lemma 7.7 and Theorem 7.8.
Trimming each translate to keep the images separated costs at most \(2\delta\dim(\mathcal V)\) of the tile dimension, while the rank cost per discarded dimension is at most the row count.
This yields the lower continuity bound, and one near-minimizing subspace gives the upper bound.
Affinity follows from the common limit of normalized matrix evaluations.
Proposition 9.1 applies to the tower \(k\subseteq k_s\subseteq L\) without a finiteness assumption.
I accept these results at their stated interfaces without re-auditing the foundational bivariant dimension theory.

I checked The26b, [Lemma 31.3](../../literature/pdf/The26b--algebra-20261002.pdf#page=64), [Lemma 51.4](../../literature/pdf/The26b--algebra-20261002.pdf#page=121) and [Theorem 10.34.1(1)](../../literature/pdf/The26b/00FV--20261125.html#00FW) at the finite type, local and residue field uses above.
I accept these established inputs without a recursive proof audit.
For attribution of the local field arguments I verified the online Stacks Project, Fields, [Lemma 9.19.1](https://stacks.math.columbia.edu/tag/030N) and [Section 9.18](https://stacks.math.columbia.edu/tag/09HY) on primitive elements, [Lemmas 9.12.11–13](https://stacks.math.columbia.edu/tag/09GZ) on embeddings and separability and [Lemma 9.14.6](https://stacks.math.columbia.edu/tag/09HD) on inseparable powers.
For the fixed-field argument I checked the basis extension in the proof of [Lemma 9.26.3](https://stacks.math.columbia.edu/tag/030D) and the uniqueness of algebraic closures in [Lemma 9.10.6](https://stacks.math.columbia.edu/tag/09GP).
I found no outstanding source issue affecting the claim.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1028_v1.md#statement) | All fields, normalized ranks on unital algebras, parts 1–3, the closed face and both complex characterizations including (2) for the lift. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1028_v1.md#argument) | Whole argument from separable comparison through diagonal localization, (3), the natural extension, order and complex scalar specialization. |
| [Finding](#finding) | [JL21 U002](../literature/JL21/Yin_U002.md#jl21-u002) | Row convention, normalized infimum, extension, continuity, affinity and composition in arXiv v2. |
| [Finding](#finding) | [JL21 degree convention](../literature/JL21/Yin_U002.md#degree-convention-in-the-tiling-argument) | Lemma 7.4 and the field case of weak quasitiling. |
| [Finding](#finding) | [C1022 interpolation](../../claims/Yin_C_A1022_v1.md#interpolation-at-a-point) | Filtered compression, local intersection and dense evaluation for arbitrary ranks. |
| [Finding](#finding) | [C1022 sublevels](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) | Closedness for all real thresholds over the complex scalar algebra. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Both specializations by finite type residue fields over algebraically closed bases. |
| [Finding](#finding) | [C1024 descent](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) | Descent via reduced echelon bases and the fixed field only. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Translation of a transcendence basis element and extension to the algebraic closure. |
| [Finding](#finding) | [C541](../../claims/Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations) | Localization and the source of the filtration in C1022. |
| [Finding](#finding) | [C F91](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity for finite type algebras over a field. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition) | Uniqueness of the echelon basis in each degree. |
