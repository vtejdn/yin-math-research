---
author: Yin
---
# Recovering one-variable factors in the full logarithmic determinant

## Finding

At 2026-12-24T02:54 UTC I independently checked the complete statement and argument of [C1555 through its initial decision](../../claims/Yin_C_A1555_v1.md#decision-initial), including the rational row case and both orders of matrix elimination.
I worked in an isolated agent context with no role in proof development.
I received the fixed proposal and consulted its mathematical prerequisites at the invoked scope, without proposer discussions, defenses or prior findings on this submission.
Both inequalities, the finiteness assertions and presentation independence pass.

### Coefficients and ranks

I checked the weight directly from [C1554](../../claims/Yin_C_A1554_v1.md#statement).
Every calculation uses finitely many variables, and a prime survives adjoining another Laurent variable since its quotient remains a domain.
After removing a monomial, the circle mean of a nonzero one-variable Gaussian Laurent polynomial is the logarithm of the modulus of its leading coefficient plus the sum of \(\log^+|a|\) over its roots \(a\) with multiplicity.
All these contributions are nonnegative.
After removing the entire primitive factor in \(x_1\), every nonzero coefficient retains the same scalar and all the remaining one-variable factors, up to monomials.
Its additional Gaussian Laurent factor has nonnegative weight, proving (3) even when the scalar has negative logarithm.

The last height gives the infinite order required of the unrestricted generator in C1553.
In the row case division of each left Laurent power preserves the later words, so all quotient, remainder and coefficient matrices have the required successive placements.
As \(f_1(0)\ne0\), Laurent divisibility of the remainder determinant by \(f_1\) implies ordinary polynomial divisibility in \(x_1\).
Its degree bound forces zero, and multilinearity gives \(\Delta/f_1\) for the quotient determinant.
The constant divisor and the absent variable require no remainder.

For size \(n\), exact rank in C1553 bounds the remainder square's rank by \(n-1\).
After right multiplication by \(M_Q^{-1}\) and a shear, this rank is \(n-1+\rho((S M_Q^{-1})_1)\), so faithfulness kills the extra entry.
The integer bound matters here since a positive support trace could be less than one.
Right division of a column instead gives the extra entry \((M_Q^{-1}S)_1\) after left multiplication.
In both cases the corresponding transformation of \(M\) leaves the scalar \(f_1(g_1)\) and an identity block.
In C1553 the same rank calculation makes every earlier scalar pivot coefficient zero after inversion of the first nonsingular coefficient square.
After translation the resulting height polynomial has constant term one, so the full logarithm of that square survives as a lower bound.
Its commuting determinant is the selected coefficient up to sign, giving the induction by (3).

For one generator the Haar integral of the ordinary log absolute determinant controls the negative singular logarithms since the positive parts are bounded.
In the rational row case the diagonal matrix of row denominators is a logarithmic unit.
It clears the rows on the left even when several use the last generator, and contributes precisely the sum of their circle means to the full logarithm and, over \(\mathbb Q(i)\), to the weight.

### Ordered fractions

With common denominators \(d_j\), the difference of two presentations expands in ordered products of \(g_j^{a_j}d_j(g_j)^{-1}\).
The scalar coefficients are those of the commuting numerator difference and vanish separately.
Zeros or poles on the circle have integrable logarithmic singularities by the scalar circle formula, so these operations take place in the logarithmic ring.
Only the first rational factor needs to be extracted on the left.
Take the least \(k\) with \(H_k\ne0\) and put \(B_l=T(H_l\prod_{j>1} f_j)\).
Left translation by \(g_1^{-k}\) gives terms \(g_1^{l-k}B_l\) for \(l\ge k\).
Moving the powers to the right conjugates the coefficients inside the height kernel and leaves \(B_k\) unchanged.
This coefficient is a logarithmic unit by induction, including a nonzero scalar at the last step.
C513 therefore gives its full logarithm as a lower bound, which suffices for complex coefficients and gives (2) over \(\mathbb Q(i)\) since \(\beta(H_k)\ge0\).

### Source scope

I found no missing source input at this scope.
I used the [recorded Hungerford references](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) for Gaussian factorization and the [Haagerup and Schultz source inspection](../literature/HS07/Yin_U001.md#affiliated-logarithms) for the logarithmic ring with summed matrix trace, without reauditing the original publications.
The [affiliated rank calculation](../../claims/Yin_C_A1548_v1.md#eliminating-a-column-and-a-row) applies to the inverses used here.
This review uses only the weight definition and its elementary properties from C1554 through its initial decision and makes no assessment of the skew series assertion or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1555 statement](../../claims/Yin_C_A1555_v1.md#statement) | All successive heights, matrix and rational row cases, ordered evaluations, complex finiteness and both Gaussian rational bounds. |
| [Finding](#finding) | [C1555 argument](../../claims/Yin_C_A1555_v1.md#argument) | Whole proof including (3), Laurent division, rank elimination on both sides, induction and presentation independence. |
| [Finding](#finding) | [C1553](../../claims/Yin_C_A1553_v1.md#decision-reviewed-successive-variables) | Exact ranks, logarithmic units and comparison with the first nonsingular coefficient square. |
| [Finding](#finding) | [C1554](../../claims/Yin_C_A1554_v1.md#decision-initial) | Weight on Gaussian rational functions, its additivity, monomial invariance and one-variable values only. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup traces, logarithmic units, shears, multiplicativity and the height zero inequality. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Scalar circle formula for linear factors, including roots on the circle. |
