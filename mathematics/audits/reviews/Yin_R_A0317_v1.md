---
author: Yin
---

# Independent review of nilpotent class traces and cyclic coefficient matching

## Whole finding

At 2026-12-02T11:28 UTC, an agent outside the development of C_A0383_v1 independently reviewed the complete [fixed candidate](../../claims/Yin_C_A0383_v1.md#decision-class-trace-candidate) for Yin.
The inspected input is the candidate dated 2026-12-02T11:15, including its whole Statement, Argument, separate conditional K1 comparison and source/task limitations.
The assignment supplied the fixed claim, necessary dependencies and authority boundaries without development dialogue, exploration notes, author explanations or prior conclusions on C383.
The reviewer did not consult D52 or request an explanation from its author.
After forming the obligations from C383 and reading C108's argument, the reviewer consulted [R145](Yin_R_A0145_v1.md#whole-finding) only for the already accepted C108 dependency and its normal-form interface.
No earlier finding on C383 is adopted as this review's conclusion.

No unresolved mathematical gap was found in assertions 1--3 or in the separate conditional K1 implication, at the exact scopes stated in the candidate.
The review covers the whole new argument while accepting the explicitly identified classical foundations and the existing C108 result at the scopes below.
It supplies no proof of an all-support domain theorem and no completion finding for A0002.

### Classical trace input and scalar reduction

The reviewer directly inspected the retained [Bas76 journal original](../../literature/pdf/Bas76.pdf), printed pp.159, 166--167, 176--177 and 182--183 / PDF pp.6, 13--14, 23--24 and 29--30.
Sections 2.1--2.3 define the additive commutator quotient, use right modules and give the unnormalized diagonal sum for a finite free module.
Section 5.1 identifies the group-algebra quotient with the free module on conjugacy classes, over an arbitrary commutative coefficient ring.
For the rank-one right module, left multiplication by D consequently has trace [D].
These are precisely the conventions used by C383, including infinite conjugacy classes with only finitely many occupied coefficients.

Proposition 8.6 on printed p.183 applies to a subgroup of a finite-dimensional general linear group over any field and requires conjugacy inside that subgroup.
It uses infinitely many distinct primes and prime-power exponents, rather than a cofinite-prime antecedent.
The reviewer checked its complete proof on that page: uniqueness of Jordan decomposition and prime-to-characteristic unipotent roots permit the common unipotent part; excluding primes from the finite collection of finite-order eigenvalue ratios preserves the semisimple centralizer; two coprime prime-power exponents then give equality through a Bezout identity.
In the last step, both matrices are recovered from their equal powers, so no unjustified commutation between two different matrices is needed.
All conjugators used to obtain the final conjugacy remain in G.
The finite union of exceptional prime sets over pairs in a fixed finite collection of distinct conjugacy classes therefore gives the exact injectivity input used by C383.

The distinction between the literal condition (C) on printed p.182 and the stronger finite-collision conclusion is real.
The candidate uses Proposition 8.6 directly and does not infer a cofinite injectivity conclusion from literal (C).
The source's finite-projective-resolution lifting and general module argument are not inputs to the scalar proof and were not independently audited here.
Sections 7.1--7.2 were checked for the Frobenius convention, but the cyclic-word proof in C383 was also checked directly.

The ring B is finitely generated over the integers even after adjoining the finitely many nonzero trace-coordinate inverses.
It is a characteristic-zero domain, so its rational localization is nonzero and of finite type over the rationals.
The standard finite-type-field specialization used in the candidate produces a number field image; injectivity of this specialization on B is not required for the argument about rational-prime units.
For each algebraic image generator, multiplying by a suitable nonzero integer makes it integral, and one integer N works for the finite list.
For a prime not dividing N, an ideal of the ring of integers over that prime remains proper after N is inverted.
A unital map carries a unit to a unit, so such a prime cannot have been a unit of B.
This verifies the asserted finite set of invertible rational primes without assuming that B itself is a number ring.

For any remaining prime p at least the nilpotence exponent, the quotient k=B/pB is nonzero and D to the p-th power reduces to zero.
Every nonconstant orbit of p-tuples under cyclic rotation has exactly p elements; its scalar coefficient is unchanged, and the corresponding group products are conjugate.
Thus only constant tuples contribute to the commutator quotient.
Grouping them by the original conjugacy class gives the p-th powers of the class sums by Frobenius in the commutative ring k.
This calculation works when k has zero divisors or nilpotents.
The group-algebra commutator quotient is still free on conjugacy classes, since commutators span exactly the differences of conjugate basis elements.
The separated class powers force each reduced nonzero trace coordinate to have zero p-th power, contradicting its invertibility in the nonzero ring k.
The argument also covers empty trace support and D=0 without introducing an extra hypothesis.
The representation field used by Proposition 8.6 has no required relation to the complex group-algebra coefficient field.

### Actual group model and torsion

The reviewer read the full [C108 argument](../../claims/Yin_C_A0108_v1.md#argument) and checked the inputs selected by its [accepted decision](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model).
They supply the actual seven-triangle presentation, central division algebra of dimension nine, nonzero constant coefficient of each letter, faithful projective representation of the entire group, faithful lift on the type kernel and separating finite 2-group quotients of that kernel.
The inspected central products, normalization by the signed exponent, normal-word rank argument and Laurent-series quotients match these interfaces.
The [C105 normal-form argument](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) and [C106 predecessor table](../../claims/Yin_C_A0106_v1.md#argument) were read at their actual uses in C108.
The existing R145 covers their finite joining and rank checks as well as C108 itself; that existing accepted evidence is reused, and its finite enumeration is not represented as a new run by this reviewer.
No C108 dependency assumes the torsion-freeness or power-conjugacy conclusion newly proved in C383.

For a finite-order h in the type kernel, write its order as \(2^r q\), with q odd.
Every finite 2-group quotient kills the odd-order part h to the power \(2^r\).
Residual 2-finiteness therefore gives h to that power equal to the identity.
Its faithful division-ring image in characteristic two has a nilpotent difference from the identity, which must be zero.
Hence the type kernel is torsion-free, and any finite-order element of the whole group has cube equal to the identity.

At s=0 the central localization embeds in the skew Laurent-series division ring, and an actual word representative is a unit of valuation zero because the constants of all its letters are nonzero.
If its cube is central, the constant coefficient kappa satisfies kappa cubed equal to one in the field of eight elements, so kappa=1 since its multiplicative group has order seven.
The central cube-root recursion has coefficient three, equal to one in characteristic two, at every new degree.
The uniqueness assertion in the full noncommutative principal-unit group is also valid: at the first differing degree, the two cubes differ by three times that coefficient, because all other contributions involve lower coefficients.
This uses constant coefficient one; it does not assert an unrestricted unique-root property of the division algebra.
Equality to the central series root makes the original representative commute with the entire division algebra, so its center calculation places it in K.
Projective faithfulness then excludes the purported nonidentity torsion element.
The nine-dimensional conjugation representation has kernel exactly the center, giving the asserted faithful GL9 representation of the group, without a characteristic-changing embedding of its complex group algebra.

### All integer powers and finite transverse support

For unequal positive exponents m and n, conjugacy gives a matching of the eigenvalues with multiplicity.
Following a cycle of length r in that matching gives a nonzero exponent m^r-n^r annihilating the corresponding eigenvalue multiplicatively.
Thus every eigenvalue is a root of unity; a common matrix power is unipotent, and a further power of two is the identity.
The faithful representation and torsion-freeness exclude this.
Taking inverses covers two negative exponents.

In the equal-opposite case, conjugation of x to alpha times its inverse preserves the field F=K(x), fixes K and has square equal to the identity on F.
The dimension of F over K divides nine because the division algebra is a finite left F-vector space.
A nontrivial automorphism of order two would make the degree over its fixed field equal to two, contradicting that odd degree.
This fixed-field fact requires no separability hypothesis on F over K.
The trivial-automorphism case yields x squared in K, so the degree also is at most two and hence equals one.
That contradicts the nontrivial projective power of the infinite-order element g.
For unequal opposite magnitudes, applying the conjugacy relation twice yields conjugate positive powers with exponents m squared and n squared, forcing m=n and reducing to the excluded case.
Torsion-freeness separates exponent zero from the other powers.

Every conjugacy class therefore contains at most one power of a fixed nonidentity g.
Taking the coordinate of the zero universal trace at the class of g^n gives exactly P_n plus the stated sum of transverse coefficients.
Each w can contribute to at most one integer n, proving the bound on J even if some coefficients vanish or several transverse words belong to one conjugacy class.
The identity is absent from W because W is disjoint from the cyclic subgroup, so P_0=0.
The support inclusion and the empty-W case follow with no restriction on the magnitudes or signs of the exponents.
No step deletes a term while preserving nilpotence or infers sufficiency of class balance.

### Conditional K1 implication

The reviewer checked the [Wei94 definition](../literature/Wei94/Yin_U001.md#wei94-hochschild-boundary) against Section 9.1.1 on printed p.300 / PDF p.1 of the retained chapter.
It gives HH0(A)=A/[A,A] with the convention used in C383.
For K1 the accepted convention is stable general linear matrices modulo the elementary subgroup.
The calculation concerns polynomial matrices with a central indeterminate, so formal differentiation, evaluation and the displayed polynomial inverse are well defined over the possibly noncommutative algebra A.

Writing U0=U(0) and V0=V(0), the product-rule expression is
\[
 (UV)(0)^{-1}(UV)'(0)
 =V_0^{-1}U_0^{-1}U'(0)V_0+V_0^{-1}V'(0).
\]
The difference between traces of XY and YX is a sum of additive commutators of entries, proving conjugation invariance in HH0(A) and hence additivity of ell.
Stabilization adds a zero contribution.
For an elementary matrix the derivative is off diagonal and the potential product term contains e_ij squared, which vanishes for i different from j; hence its trace contribution is zero even when its polynomial has a nonzero constant term.
Thus ell descends to K1(A[z]) and vanishes on the constant subgroup.
For a nilpotent D, the finite geometric-series inverse verifies invertibility of 1-zD, its specialization is the identity and ell equals minus [D].
The stated implication from NK1(A)=0 is therefore valid.
Neither its converse nor vanishing of NK1 for the actual group algebra has been used.
The square-zero matrix-unit example correctly has zero universal trace and proves that zero trace does not imply the element is zero.

### Accepted foundations, source completeness and scope

The elementary external foundations are accepted at their stated scopes, with their necessary statements and applicability checked rather than their entire textbook proof chains re-audited.
In the retained [Hun74 printing](../literature/Hun74/readme.md#yin-edition), Lemma V.2.10(ii), printed p.249 / PDF p.275, gives the fixed-field degree assertion by taking the trivial subgroup inside the finite order-two subgroup.
Theorem VII.4.6(iii) and Corollary VII.4.7(iii), printed p.360 / PDF p.386, provide Jordan form over an algebraically closed field; the candidate's power and unipotent calculations were then checked directly.
Lemma VIII.7.3, printed pp.411--412 / PDF pp.437--438, verifies the finite-type specialization foundation used in the Zariski-lemma step: a proper ideal in a polynomial ring over the rationals has a zero in an algebraic closure, and for a maximal ideal the resulting residue field embeds there and is finite over the rationals by finite generation.
Theorem VIII.5.7, printed p.397 / PDF p.423, supplies the subring of integral elements, and the Lying-over Theorem VIII.5.9, printed p.398 / PDF p.424, supplies a prime of the ring of integers over a rational prime.
The denominator scaling and exclusion of primes dividing N are direct calculations checked above.
These standard inputs are not new project results, a proof repair, or a claim that the whole book has been audited.
The specific source interface, Bass Proposition 8.6, received the complete direct original-proof inspection described above.
No unresolved source-applicability issue remains for this candidate's adopted chain.

The comparison with [C95 v10](../../claims/Yin_C_A0095_v10.md#statement) correctly distinguishes an arbitrary cyclic axis and finite transverse set under nilpotence from the genuine-adjoint cubic normality theorem for its specified twelve-letter family.
The comparison with [C110 v8](../../claims/Yin_C_A0110_v8.md#statement) correctly declines to impose the new nilpotent coefficient condition on an arbitrary left factor having a different hypothesis.
Summing class coordinates gives augmentation and abelian-character constraints and also the class-trace constraints in every finite quotient.
The proof uses no converse based merely on residual finiteness and claims no strict improvement over all finite-quotient tests.
Determination of J for a new W and elimination of surviving class-balanced candidates remain separate mathematical work.
The [A0002 contract](../../tasks/Yin_T_A0002_v1.md#contract) concerns all torsion-free groups and actual zero divisors; the reviewed necessary condition does not meet that completion criterion.
No formal proof-assistant verification or new computer enumeration is asserted by this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0383_v1.md#statement) | Entire assertions 1--3, all hypotheses and quantifiers, unnormalized class trace, arbitrary finite cyclic Laurent support and transverse W, and the stated necessary-condition limits. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0383_v1.md#argument) | Complete scalar prime reduction, actual-model torsion exclusion, faithful linear representation, all-sign power conjugacy separation, exact coefficient matching and the separate conditional K1 calculation, under the explicitly accepted dependencies and foundations in this finding. |
| [Whole finding](#whole-finding) | [Conditional K1 comparison](../../claims/Yin_C_A0383_v1.md#conditional-k1-comparison) | Product rule modulo additive commutators, elementary and stabilization invariance, the stable K1 convention, nilpotent polynomial inverse and the conditional NK1 implication; no actual-group NK1 vanishing. |
| [Whole finding](#whole-finding) | [Source and task limits](../../claims/Yin_C_A0383_v1.md#source-scope-and-remaining-task-boundary) | Exact Bass use, accepted foundations, finite-quotient and character comparisons, C95/C110 distinctions and non-completion of the all-group domain contract. |
| [Whole finding](#whole-finding) | [Bass source input](../literature/Bas76/Yin_U001.md#bas76-u001) | Directly checked original Proposition 8.6 statement and entire proof, trace convention and scalar Frobenius interface; no general-module or general-condition-(C) proof verdict. |
| [Whole finding](#whole-finding) | [Accepted C108 decision](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Applicability of the complete actual projective model, center and dimension, nonzero letter constants, type-kernel faithful lift and residual 2-finiteness; established C108 and normal-form evidence reused as specified above. |
