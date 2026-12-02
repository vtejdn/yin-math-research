---
author: Yin
---

# Independent review of centralizers, unique roots and three-label collisions

## Whole finding

At 2026-12-02T14:54 UTC an agent outside the development of C390 independently reviewed the [fixed candidate dated 14:48](../../claims/Yin_C_A0390_v1.md#decision-roots-and-collisions-candidate) for Yin.
The complete Statement, Argument, comparisons, first remaining case and limits were inspected with their necessary fixed inputs.
The assignment supplied no development discussion, author explanation, strategy summary or previous verdict on this candidate.
D70 was not consulted, and no substantive proof repair was supplied.
The reviewer previously independently inspected C383 in [R317](Yin_R_A0317_v1.md#whole-finding), without developing C390.
That finding is reused only for the whole actual group's torsion-freeness and its stated separation of powers up to conjugacy.
It supplies no inherited review of the new centralizer or distinct-root assertions.
The relationship of this whole finding to the new fixed candidate is independent.

No unresolved mathematical gap was found in the complete candidate.
All three assertions hold, including the ambient projective centralizer for every noncentral division-algebra element, every nonzero power exponent in the actual group and every nonempty support of size at most three.
The comparisons and remaining boundaries have the exact scope stated in the candidate.

### Actual algebra and the noncentral centralizer

The [C108 actual projective model](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) was read together with the applicable [R145 finding](Yin_R_A0145_v1.md#whole-finding).
Its nine-dimensional central division algebra, center K and faithful representation of the entire actual group are the required input.
The nonzero leading term, central localization and center calculation establish that algebra at this scope.
The accepted normal-word faithfulness evidence is reused within R145's recorded scope; its earlier finite-state checks were not rerun here.
The construction is not restricted to the normalized lift of the type kernel.

The reviewer read the exact [C110 v1 splitting construction](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) and the splitting part of [R147](Yin_R_A0147_v1.md#whole-finding).
The three diagonal matrices are independent by the Vandermonde determinant on the three distinct constant conjugates, and their products with the two shift powers span all nine matrix coordinates.
Thus the splitting is for the whole algebra.
The verified coefficient Frobenius conjugation makes its characteristic polynomial and determinant descend to K for every algebra element.
Cayley--Hamilton, determinant multiplicativity and scalar scaling therefore apply without a norm-one or actual-word assumption.

For noncentral Z, the finite commutative domain K[Z] is a field.
Viewing the algebra as a left vector space over it makes its degree divide nine.
Its minimal polynomial has degree at most three by the reduced characteristic polynomial, and noncentrality excludes degree one.
The degree is consequently exactly three.
An inseparable irreducible polynomial in characteristic two has zero derivative and even degree, so this cubic is separable.
Its minimal polynomial divides the monic reduced characteristic polynomial of the same degree, hence they coincide.
After splitting, the matrix therefore has precisely three distinct eigenvalues, not merely eigenvalues among three possible roots.

The centralizer of such a diagonalizable matrix has dimension three, as is seen by writing the commuting equations in an eigenbasis.
The original centralizer equations are linear over K and retain their rank under field extension.
They therefore have dimension three already over K.
Since K[Z] is a contained three-dimensional subspace, it is the entire ordinary centralizer.
This verifies the general noncentral-element scope directly.
The corresponding [C110 v4 calculation](../../claims/Yin_C_A0110_v4.md#excluding-the-common-centralizer-degeneracy-for-actual-word-pairs) was read for comparison; its trace-zero and cubic-test hypotheses are not silently imposed on the present Z.

### The projective scalar and all distinct roots

If the class of U centralizes the class of a noncentral Z, the lift equation is conjugation of Z to alpha times Z for a nonzero scalar alpha in K.
Reduced norms give alpha cubed equal to one, because the nonzero norm of Z cancels.
This does not require the norm of Z or U to be one.
Writing alpha as a coprime rational polynomial fraction, equality of the cubes forces both polynomials to be units by unique factorization.
Their units over the field of two elements are both one.
Thus alpha is one, and U lies in the ordinary centralizer already determined.
Conversely every nonzero element of that field commutes with Z.
The asserted ambient projective centralizer is exactly the quotient of that field's multiplicative group by K's multiplicative group.

Projective faithfulness sends every nonidentity group element to a noncentral representative.
Its group centralizer embeds in this abelian ambient centralizer and is therefore abelian.
No commuting-lift assumption was used before eliminating alpha.

The [accepted C383 input](../../claims/Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching), with the reviewer's R317 actual-model and torsion inspection, gives torsion-freeness of the entire group, not just its type kernel.
If two positive m-th powers have common value one, torsion-freeness immediately identifies both roots as the identity.
Otherwise both roots centralize their common nonidentity power and hence commute by the new centralizer result.
Their quotient has m-th power one and must be the identity.
Inversion handles every negative exponent.
This checks all exponents claimed, with exponent zero excluded, and does not infer distinct-root uniqueness from the older one-element conjugacy theorem.

The equality in the actual cyclic subgroup involving c, its cube and the square of its square is a valid off-diagonal collision among distinct labels, since c has infinite order.
It correctly demonstrates that unique roots do not exclude arbitrary products of two different elements.

### The complete three-label argument

For a singleton the conclusion is immediate.
For two distinct labels, cancellation excludes mixed representations of either label's square containing that same label, and unique square roots exclude the other diagonal.
For three distinct labels, these same arguments force every hypothetical second representation to use the other two labels in one of their two orders.
Interchanging the names b and c permits the first equation to be written as a squared equals bc, without losing any case.

If b squared equals ca, associativity gives a cubed equal to b cubed in the exact displayed order.
If c squared equals ab, it instead gives a cubed equal to c cubed.
Unique cube roots contradict distinctness in each branch.
The remaining pair of orientations is precisely b squared equals ac and c squared equals ba.
The displayed chain from a squared times c to aca is valid without commuting any factors.
Cancelling the left a gives ac=ca.
Only after that conclusion is ca replaced by ac in the final cubic identity, which gives a cubed equal to b cubed and the last contradiction.
Thus every orientation is covered by the equations; no word enumeration or square-root-only argument is being substituted.

The argument permits the identity as a label and uses only cancellation and the checked square- and cube-root uniqueness.
Every nonempty subset of size at most three has the same property.
Repeated removal of any uniquely represented diagonal label therefore terminates with the empty set.
The conclusion requires no conjugate-mate condition, so it excludes the stronger certificate as well.

### Certificate and coefficient comparisons

The exact [L92 proposed interface and control](../../ledger/Yin_L_A0092_v1.md#a-falsifiable-group-basis-interface-before-further-family-solving) were read.
The certificate asks for a distinct conjugate mate and a second ordered square representation for every surviving label.
For four labels, cancellation and square-root uniqueness leave two different other labels as the necessary square factors.
A conjugacy partition with no singleton blocks has only the sizes four or two plus two.
The retained C383 inverse-power exclusion rules out a nonidentity element and its inverse in one such class; the identity cannot have a distinct conjugate mate.
These are necessary restrictions, not a realization, classification or exclusion of the four-label case.
A certificate would still not furnish coefficients of a square-zero element.

In the L92 Klein-bottle control, the normal form is the stated integer semidirect product.
The second coordinate of a finite-order element is zero, and then its first coordinate is zero, proving torsion-freeness.
The two labels a and b squared times a are distinct conjugates with equal squares, so each supplies a second diagonal representation for the other.
Their cross products are b to the negative second power times a squared and b squared times a squared, which are distinct by the same normal form.
The displayed square of their difference is consequently nonzero over the complex numbers.
The skew Laurent group ring is a domain by its highest a-degree term, since its coefficient Laurent ring is a domain and the coefficient action is an automorphism.
Thus this comparison is valid as a control in another group and is not asserted to embed in the actual Gardam group.

The reviewer read [C19](../../claims/Yin_C_A0019_v1.md#decision-cyclic-cosets) and its [R50 applicable finding](Yin_R_A0050_v1.md#whole-argument-finding).
Its already established consequence gives regular rank greater than one half for a nonzero scalar supported in at most two occupied left cosets of an infinite cyclic subgroup in a torsion-free group.
For three distinct labels, x and y belong to the same left coset of the subgroup generated by x inverse times y, which is infinite cyclic; z contributes at most one more coset.
The one- and two-label cases have a one-coset cover, or are immediate for a single group monomial.
For a bounded scalar with square zero, its closed image lies in its kernel, and finite-tracial polar decomposition gives rank at most one half.
This contradicts the retained C19 bound at precisely the claimed small-support scope.
The comparison therefore adds no new coefficient-support result and is not a premise of the new group-theoretic proof.

The division-algebra splitting, elementary field and linear-algebra arguments, finite group identities and standard finite-tracial rank facts have been checked at their actual uses above.
The accepted C108/R145, C110/R147, C383/R317 and C19/R50 inputs retain their original scope and external-foundation limits.
No new whole-source proof audit, orderability theorem, universal torsion-free unique-root theorem or coefficient solver is asserted.
Mathematical validity and the cited-source applicability have no unresolved issue for this proof chain.
The four-label classification, arbitrary-support domain question and all-torsion-free-group Task remain open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0390_v1.md#statement) | All three assertions and their quantifiers: every noncentral ordinary and ambient projective centralizer, actual nontrivial group centralizers, every nonzero power exponent and every nonempty set of at most three labels. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0390_v1.md#argument) | Whole cubic-field and separability calculation, splitting centralizer dimension, projective scalar removal, whole-group torsion-free unique roots and all three-label orientations. |
| [Whole finding](#whole-finding) | [First remaining case](../../claims/Yin_C_A0390_v1.md#the-first-remaining-case-and-the-bounded-stopping-point) | Four-label necessary product and conjugacy restrictions only, no realization or classification and no coefficient witness or arbitrary-support conclusion. |
| [Whole finding](#whole-finding) | [Coefficient comparison](../../claims/Yin_C_A0390_v1.md#relation-to-the-already-covered-coefficient-question) | Exact C19 two-coset small-support exclusion, rank consequence and its distinction from the coefficient-free certificate and Klein-bottle control. |
| [Whole finding](#whole-finding) | [Actual model](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Faithful projective representation of the entire actual group, central division algebra, dimension nine and center K, without restricting to the normalized type-kernel lift. |
| [Whole finding](#whole-finding) | [Splitting input](../../claims/Yin_C_A0110_v1.md#decision-norm-tests) | Only the full-algebra splitting, reduced characteristic polynomial and reduced norm from the splitting-matrices section; no three-term zero-product test. |
| [Whole finding](#whole-finding) | [Exact splitting passage](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) | Vandermonde and shift spanning, Frobenius descent and determinant operations for arbitrary algebra elements. |
| [Whole finding](#whole-finding) | [Earlier centralizer calculation](../../claims/Yin_C_A0110_v4.md#excluding-the-common-centralizer-degeneracy-for-actual-word-pairs) | Ordinary noncentral-element field centralizer mechanism only, with its general applicability checked directly here and no imported trace-zero or cubic-test hypothesis. |
| [Whole finding](#whole-finding) | [Torsion and conjugacy input](../../claims/Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Torsion-freeness of the whole actual group for unique powers; inverse-power nonconjugacy only for the four-label comparison; no nilpotent class-trace premise for the three main assertions. |
| [Whole finding](#whole-finding) | [R317 finding](Yin_R_A0317_v1.md#whole-finding) | Actual prior independent coverage of those unchanged C383 interfaces only, with no inherited review of C390. |
| [Whole finding](#whole-finding) | [L92 interface](../../ledger/Yin_L_A0092_v1.md#a-falsifiable-group-basis-interface-before-further-family-solving) | Exact conjugate-mate and alternative-square certificate, necessary-versus-sufficient distinction, and the explicit Klein-bottle normal-form/domain control only. |
| [Whole finding](#whole-finding) | [C19 comparison](../../claims/Yin_C_A0019_v1.md#decision-cyclic-cosets) | Previously established rank greater than one half for two occupied cyclic cosets and its application to supports of size at most three; no new arbitrary-support exclusion. |
