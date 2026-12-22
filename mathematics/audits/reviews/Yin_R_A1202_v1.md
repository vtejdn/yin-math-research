---
author: Yin
---
# Independent review of Berkovich points from one bounded matrix rank

## Finding

At 2026-12-22T07:35 UTC I found that the [argument of C1251 v1](../../claims/Yin_C_A1251_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1251_v1.md#statement) at Git blob `8c69d09d16623994e680a5b693aa22201f8be790`.
I reviewed the proof for Yin as a separate agent in an isolated context, without participating in its development.
I formed the initial findings from the calibration question, the fixed statement and argument, their mathematical inputs and the cited passages before reading assessments or prior review conclusions.
The finding concerns this commutative calibration and gives no Task completion verdict.

### Comparisons and the two spectra

I checked the exact rules of [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) and the classification in [C1250](../../claims/Yin_C_A1250_v1.md#decision-reviewed-multiplicative-ranks), including their corresponding coverage in [R1137 v2](Yin_R_A1137_v2.md#finding) and [R1201](Yin_R_A1201_v1.md#finding).
In the exact case the [marked block calculation](../../claims/Yin_C_A1068_v1.md#exact-observation) works for rectangular mark substitutions, and the [unmarked one](../../claims/Yin_C_A1059_v1.md#exact-constraints) applies on both sides by transposition.
The bilateral differences recover the same rank on empty fittings by the square off-diagonal test in C1186.
In C1250 the tensor power bound and elimination determine the rank even with a nonzero kernel.
The ordered pivot sizes over the valuation ring give the minor ratios, with \(s_j\le d_j^{1/j}\) controlling continuity at a vanishing denominator.
For the enlarged preorder the power inequalities imply divisibility in every pivot column and vanishing in each remaining column.

In the added comparisons the tracial backgrounds have width one, so (12) of C1186 with \(X=1\) compares the two column values directly.
In (6) the empty fittings and \(U=1\) have exactly the same effect.
Only minors of size one can contribute, giving (1) of C1251.
Conversely the ratio to a nonzero largest entry lies in the valuation ring and gives a factorization supported on that entry.
When the maximum is zero the image of \(b\) vanishes, including for an empty list.
Transposition, composition and commutativity preserve the required factorizations and central substitutions.
The points therefore form precisely the indicated subspace in either pointwise topology.

### All scales and the deformation

The grading separates components even over a ring with zero divisors.
Monomial multiplication shifts the coefficient array injectively, and localization recovers every coefficient \(a\) as \((az_a)/z_a\).
Positivity permits division, and the normalization forces (5) even when \(x(a)=0\).
The common monomial for a finite inequality works with repeated labels and with no terms on the right.
The base-field equalities are exactly the conditions on the ratios.
For the zero ring both point sets are empty.

In the Gauss calculation any other maximizing pair with the same sum would have to decrease one of the two least indices in the chosen lexicographic order.
The unique largest summand survives addition, and a zero maximum forces the product maximum to vanish.
The bounds on the generators and on integers suffice on the whole subring.
The component comparisons give the reverse of the ultrametric bound, so they select precisely the section.

After substitution every coefficient of a single monomial is bounded in value by its constant term.
Thus (6) preserves all monomial values and fixes the section, since there the largest monomial value already equals the constant coefficient value of the substituted polynomial.
The inverse translations by \(1\) and \(-1\) are both nonexpanding for the coefficient maximum at \(t=1\), giving \(H_1=j\rho\).
At \(t=0\) only the constant term contributes.
Each coordinate uses finitely many variables, proving joint continuity even for an infinite index set.
Pullback along a unital map commutes with the ratios even if labels coalesce.
On the sections the terminal retraction then gives the identity and composition laws by \(\rho j=\mathrm{id}\).

### Unit ball and obstruction

The nontrivial base value supplies the contracting scalar \(\lambda\).
Each coordinate of the extension uses a fixed power of \(\lambda\), so localization is continuous in the indicated topology.
For \(a\ne0\) the least integer in the proof exists even when it is negative.
Failure of the bound at \(n-1\) gives the strict upper estimate for \(x(a)^k\), and the factor \(|\lambda|_K^{-1/k}\) tends to one.
Restriction of a dominated seminorm gives the inverse on the unit ball.

For arbitrary preorders, in the scalar tracial test both penalty matrices are the same \(1\times1\) zero matrix.
Reflexivity and the inverse unit give equality.
In the bilateral test the entries of the transformed first row are \(-aT=-d\) and \(b-aL=f\).
Reversibility equates the fitted terms, which cancel when (8) is applied in the two allowed mark orders.
The right calculation uses (7) and (9) with the corresponding permutation assumption.
Normalization gives one in each case.

### Source scope

I verified [JSY22, arXiv v2, pp. 3–4](../literature/JSY22/Yin_U001.md#ordinary-seminorms) against the original.
The affine convention uses all extending multiplicative seminorms and pointwise convergence in a real closed field setting with an order-compatible absolute value.
C1251 explicitly adopts that convention for more general base fields.
I also checked [Thu11, Leuven slides, PDF pp. 4–5](../../literature/pdf/Thu11.pdf#page=4) for completeness of the field and the unit-radius Gauss norm, and [PDF pp. 15–16](../../literature/pdf/Thu11.pdf#page=15) for the split torus section and deformation by orbits of subgroups near the identity.
These passages support the stated attributions.
The arbitrary-ring formulas and deformation are proved locally, with no external retraction theorem or source proof required.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1251_v1.md#statement) | Both spectra, both initial preorders, inequalities, all scales, base conditions, deformation, pullback on sections, unit ball and unit obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1251_v1.md#argument) | Whole proof including comparison closures, localization, Gauss formula, endpoints, continuity, scaling, both unit tests and source attributions. |
| [Finding](#finding) | [C1250](../../claims/Yin_C_A1250_v1.md#decision-reviewed-multiplicative-ranks) | Both classifications by minors, pointwise homeomorphisms and factorization over the valuation ring for the two preorders. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Definitions 1–3, exact recognition at zero penalty, arbitrary-preorder comparisons, normalization and splitting in both orientations. |
