---
author: Yin
---
# Coupled cubic pencils and coefficient-field exclusions: independent proof review

## Whole finding

At 2026-12-01T17:48 UTC, an agent outside the substantive development of C_A0110_v2 independently checked its complete [statement](../../claims/Yin_C_A0110_v2.md#statement) and [argument](../../claims/Yin_C_A0110_v2.md#argument) for Yin.
No mathematical development dialogue, exploration notes, drafts or author explanations were supplied or consulted.
The first whole-file read incidentally exposed the target's open candidate assessment, which contains no acceptance or earlier mathematical verdict; it was not used as evidence.
The reviewer formed the checks below from the fixed proof and its necessary inputs before consulting the existing independent finding on the older representation input.

The argument establishes the stated necessary conditions and coefficient-field exclusions for exact supports \(\{1,u,v\}\subset H\), in both characteristics and for both annihilator sides.
No blocking mathematical error was found.
This conclusion covers the complete new argument, with the older representation theorem reused at the precise independently reviewed scope described below.
It neither accepts the target on its author's behalf nor establishes a new excluded group support beyond the earlier adjoint test.

### Representation input and finite annihilators

The reviewer read the division-algebra construction, normalization and residual-two quotient construction in [C_A0108](../../claims/Yin_C_A0108_v1.md#argument).
Its faithful representation and residual-two separation are accepted fixed inputs, with the normal-form and presentation work supplied by the unchanged independent [R_A0145 finding](Yin_R_A0145_v1.md#whole-finding).
That finding explicitly covers the exact C_A0108 statement and argument and their rewriting dependencies.
The present review checks their applicability to arbitrary distinct \(1,u,v\in H\); it does not claim a new execution of the finite-state or rewriting computations reported there.

The splitting matrices in [C_A0110_v1](../../claims/Yin_C_A0110_v1.md#argument) respect \(Xc=c^2X\), and their conjugation under the constant-field Frobenius gives characteristic polynomials in \(K=\mathbb F_2(s)\).
Their determinants give \(\operatorname{Nrd}(\rho(h))=1\) after the stated signed-exponent normalization.
Faithfulness makes \(U-1\), \(V-1\) and \(U-V\) nonzero and hence invertible in \(D\).
The torsion-free deduction in [the coefficient-reduction section](../../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients) is valid: residual-two separation eliminates the odd part of finite order, and a two-power torsion lift is trivial in a division ring of characteristic two.

For an ambient right annihilator, left multiplication by the row preserves each right coset \(Ht\), so a nonzero component can be translated into \(k[H]\).
For an ambient left annihilator, the analogous decomposition uses \(tH\) and left translation.
The chosen component can have smaller support, which only strengthens the eventual bound by the size of the original annihilator support.

The twisting map preserves multiplication in the actual group order.
A finite two-group quotient can separate the annihilator's support; each surviving coefficient is a nonzero scalar times an invertible representation matrix.
The augmentation ideal of its group algebra is nilpotent, and so is the corresponding matrix ideal.
Consequently invertibility of the augmented twisted row would lift to a two-sided inverse, contradicting either zero-product order.
This verifies the claimed singularity test for every finite-dimensional representation, on both sides, rather than only for the natural representation.

### The common cubic and the pencil comparison

The trivial representation gives \(a+b+c=0\), and hence \(r=b/c\notin\{0,1\}\).
In the splitting field with \(s\) transcendental over the coefficient field, singularity gives \(p_Z(r)=0\).
Clearing denominators and comparing powers of \(s\) makes \(r\) algebraic over \(\mathbb F_2\).
Its minimal polynomial remains irreducible over \(K\).
Because \(K[Z]\) is a field and the reduced characteristic polynomial has degree three, that polynomial is a power of one irreducible polynomial whose degree divides three.
The linear possibility would put the constant \(r\) in \(K\cap\bar k=\mathbb F_2\), which is excluded.
Thus \(p_Z\) is the minimal polynomial of \(r\) and is one of the two stated irreducible cubics.
This rechecks the necessary part of [the constant-eigenvalue argument](../../claims/Yin_C_A0110_v1.md#the-constant-eigenvalue).

The identity \((AB)^{-\mathsf T}=A^{-\mathsf T}B^{-\mathsf T}\) proves that the contragredient is a representation in the original group order.
Transposing its singular row yields the displayed pencil in \(U^{-1},V^{-1}\), without changing the scalar ratio \(r\).
The same irreducibility argument applies to \(Z^\vee\), so both characteristic polynomials equal the same minimal polynomial of \(r\).
Separate membership in the two-element list would not suffice.

Norm multiplicativity gives \(F(u^{-1})=F(u)\) and \(F(v^{-1})=F(v)\).
At \((1,1)\), the actual ordered identity \(U^{-1}(U+V)V^{-1}=U^{-1}+V^{-1}\) gives the third equality of pencil values.
A homogeneous cubic vanishing at these three points has the claimed form \(\lambda xy(x+y)\).
Its common root \((r,1)\), with \(r(r+1)\ne0\), forces \(\lambda=0\).
Conversely
\[
 f(x,y)=F(u)y^3p_Z(x/y),\qquad
 f^\vee(x,y)=F(u)y^3p_{Z^\vee}(x/y),
\]
with the usual homogeneous interpretation at \(y=0\).
Their nonzero common leading coefficient proves the stated equivalence under the earlier condition 1.
The evaluations \(p_Z(0)=p_Z(1)=1\), followed by multiplication by \(U^{-1}\), also prove that the earlier common-norm condition already follows from condition 1.

### The trace identity

Cayley--Hamilton for a norm-one degree-three element in characteristic two gives the displayed formula for \(\operatorname{adj}(U-1)\).
Write \(A(U,V)\) for the coefficient of \(x^2y\) in \(f\).
Direct expansion, using \(\operatorname{Trd}(I)=1\), gives
\[
 A(U,V)=t_{uv}+t_{u^{-1}v}+(t_u+1)t_v+t_{u^{-1}}+1.
\]
Replacing \((U,V)\) by \((U^{-1},V^{-1})\) gives the corresponding coefficient in \(f^\vee\).
The sum of these coefficients is
\[
 t_{uv}+t_{u^{-1}v^{-1}}+t_{u^{-1}v}+t_{uv^{-1}}
 +t_ut_v+t_{u^{-1}}t_{v^{-1}}+t_u+t_{u^{-1}}+t_v+t_{v^{-1}}.
\]
For every norm-one lift, \(F(h)=t_h+t_{h^{-1}}\).
Cyclicity of reduced trace identifies the first four terms with \(F(uv)+F(u^{-1}v)\), in precisely the group orders used in equation (3).
The remaining four single traces give \(F(u)+F(v)\).
This proves equation (3) without assuming that \(U\) and \(V\) commute.
Putting the three equal norms equal to \(q\) gives equation (4), since \(q+q+q=q\) in characteristic two.
The possibility \(uv=1\) causes no division by \(F(uv)\) and creates no omitted case.

### Coefficient fields, all finite places and both sides

In characteristic two the actual ratio \(r\) belongs to the coefficient field and generates its copy of \(\mathbb F_8\).
No algebraic-closure assumption on the original coefficient field is needed.
The finite-field corollary follows from the degrees of finite subfields.

The reviewer checked the three compressed minors, the monic eliminant, the fiber multiplicity count and the required arithmetic portion of [C_A0101](../../claims/Yin_C_A0101_v1.md#argument).
The partial translation matrices have no cycles by torsion-freeness.
The monic quotient therefore produces a degree-\(b^2\) eliminant with constant term one, and independent evaluation functionals count the joint normalized rows with that same bound.
Every row ratio is an algebraic unit; the distinct embeddings of the normalized row field produce distinct admissible rows, yielding \([K_0:\mathbb Q]\le b^2\).
A kernel over an extension descends by matrix rank to a nonzero kernel over \(K_0\).
At any chosen finite place, scaling that finite kernel vector by a coordinate of least valuation leaves at least one unit, while all three normalized row coefficients remain units.
Thus reduction gives a nonzero zero product with all three row labels at every place above two, not merely at one selected place.
The archimedean estimate and phase comparison in C_A0101 are not premises of this review and were not re-audited here.

For a characteristic-zero left annihilator, group inversion is a linear anti-automorphism and produces the right-annihilator equation required by C_A0101.
It preserves the scalar coefficients, their normalized field and the support cardinality.
Inverting again after reduction restores the original row labels and gives a left annihilator to which the characteristic-two argument applies.
For arbitrary characteristic-zero fields, the finitely generated field of coefficients of the proposed finite product embeds into \(\mathbb C\), as used explicitly in C_A0110_v1.
Alternatively the checked integral minors already imply the same algebraic-unit and degree conclusions before such an embedding.
There is consequently no unnoticed restriction of the statement to initially complex coefficients.

For every \(w\mid2\), the reduced ratio lies in \(\kappa(w)\) and generates \(\mathbb F_8\), so \(3\mid f_w\).
The identity \([K_0:\mathbb Q]=\sum_{w\mid2}e_wf_w\) proves the asserted divisibility of the global degree.
If the normalized coefficients lie in a larger number field \(L\), then \(K_0\subseteq L\), and the residue degree of the place below any chosen place of \(L\) divides that chosen residue degree.
One place of \(L\) with degree not divisible by three therefore contradicts the necessary condition.
If \([L:\mathbb Q]\) is not divisible by three, the same degree-sum identity supplies at least one such place.
The argument does not assert that every residue field is exactly \(\mathbb F_8\), or impose any claimed divisibility on its ramification index.

### Scope and source limits

Every substantive step of C_A0110_v2 has been checked at its stated finite algebraic scope, including the comparison and remaining-question paragraphs.
The adjoint determinant's possible implication of \(\lambda=0\) remains unresolved; neither independence of the test nor an actual group pair passing the previous tests is claimed.
The reference to C_A0109 is a boundary comparison and is not a premise establishing a Hilbert-space conclusion here.
No unrestricted three-label theorem, arbitrary regular Hilbert-space kernel statement or completion of A0002 follows from this review.

The new argument uses the identified local inputs and elementary field, determinant and trace identities; no additional unverified literature assertion was needed.
The normal-form and presentation foundations are reused through the explicitly identified earlier independent finding, rather than reported as newly computed evidence.
This is a proof review, not a new historical attribution survey or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0110_v2.md#statement) | All stated necessary conditions, both characteristics and sides, number-field and residue-degree quantifiers, and finite-support limitations. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0110_v2.md#argument) | The complete argument, equations (1)--(6), dependence of the tests, coefficient-field corollaries and remaining comparison limits. |
| [Whole finding](#whole-finding) | [Representation statement](../../claims/Yin_C_A0108_v1.md#statement) | Exact degree-three division algebra, faithful lift, norm-normalization interface and residual-two type kernel used by this proof. |
| [Whole finding](#whole-finding) | [Representation argument](../../claims/Yin_C_A0108_v1.md#argument) | Read division-algebra, normalization and residual-two constructions; normal-form foundations reused at the bound prior finding's scope. |
| [Whole finding](#whole-finding) | [Earlier independent representation finding](Yin_R_A0145_v1.md#whole-finding) | Reused unchanged coverage of C_A0108, including its presentation and complete normal-form dependencies; no new execution of its finite computations. |
| [Whole finding](#whole-finding) | [Earlier necessary conditions](../../claims/Yin_C_A0110_v1.md#statement) | Conditions 1 and 2, the exact representation and finite left/right annihilator hypotheses; the adjoint condition is only a comparison. |
| [Whole finding](#whole-finding) | [Splitting and norms](../../claims/Yin_C_A0110_v1.md#argument) | Splitting matrices, reduced norm and trace conventions, and norm-one normalization; no reliance on the power-family example. |
| [Whole finding](#whole-finding) | [Twisting and reduction](../../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients) | Torsion-freeness, coset components, arbitrary characteristic-zero fields, both annihilator sides and all finite-dimensional representations. |
| [Whole finding](#whole-finding) | [Constant eigenvalue](../../claims/Yin_C_A0110_v1.md#the-constant-eigenvalue) | Algebraicity over the constant field, irreducible cubic selection and derivation of the three equal norms. |
| [Whole finding](#whole-finding) | [Elimination statement](../../claims/Yin_C_A0101_v1.md#statement) | Algebraic-unit ratios, joint row-field degree at most the square of the finite support size, kernel descent and reduction at every finite place. |
| [Whole finding](#whole-finding) | [Compressed minors](../../claims/Yin_C_A0101_v1.md#three-square-submatrices) | Acyclic partial translations, leading monomials and exclusion of zero row coordinates. |
| [Whole finding](#whole-finding) | [Eliminant and row count](../../claims/Yin_C_A0101_v1.md#computing-a-monic-eliminant-and-counting-the-rows) | Monic unit eliminant and fiber multiplicity count used for the joint degree bound. |
| [Whole finding](#whole-finding) | [Arithmetic consequences](../../claims/Yin_C_A0101_v1.md#arithmetic-and-archimedean-consequences) | Only the algebraic-unit, field-degree, kernel-descent and finite-place reduction paragraphs; the archimedean and phase claims are excluded. |
