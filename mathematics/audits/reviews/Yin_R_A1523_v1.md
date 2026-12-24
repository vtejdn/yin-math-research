---
author: Yin
---
# Rank and averaged logarithms for ordered matrices over a number field

## Finding

At 2026-12-24T03:21 UTC an independent agent for Yin reviewed the entire [proposal of 2026-12-24T03:19](../../claims/Yin_C_A1561_v2.md#decision-initial), including its example.
The reviewer had no part in developing the argument and used the fixed submission, its mathematical prerequisites and the applicable rules in isolation, without prior findings on the submission, other versions, development discussions or defenses.
The proof establishes (1)–(3) with the stated correction for every admissible clearing matrix.

### Norms and averaging

Each rational function uses only finitely many indeterminates.
Clearing denominators preserves linear independence of a scalar field basis over the rational function field, so the power basis calculation in C516 gives the product in (1) by successive separable extensions.
Every embedding repeats with the same multiplicity on extension.
The normalized weight is therefore unchanged, and the shift commutes with the norm.
In a product of series only a shift of the first factor's leading coefficient intervenes before ordinary multiplication.
Thus C1554's determinant argument applies, with zero cost for signs and shears, and the invertible constant term calculation follows by taking Schur complements at degree zero.
On a single coordinate the log modulus of the norm integrates to the sum of the conjugate circle means, including for fractions.

After removing the entire factor in the chosen variable, expand in monomials of the other variables.
The coefficients generate the unit ideal in the univariate Laurent ring.
The same Bézout identity in each embedding precludes a common nonzero root for that list.
Specializing the variable at any nonzero complex number therefore leaves a product of nonzero polynomials in the other variables.
The norm has no such univariate factor, and its lowest coefficient is the product of the lowest coefficients since all lowest exponents agree.
This verifies exactly the hypothesis and the coefficient needed for C1555 (3) to give (4).

For a row or column the remainder determinant vanishes by divisibility and degree.
The rank calculation of [C1553](../../claims/Yin_C_A1553_v1.md#the-first-nonzero-coefficient-row) makes the corresponding transformed remainder entry zero, while the quotient determinant is nonzero.
The first nonzero coefficient of that determinant selects the same smaller square in every embedding.
For the ordered scalar the outer factor stays on the left and the remaining coefficients belong to the logarithmic ring of the height kernel.
In both inductions the extracted factors contribute their exact averaged circle means, and (4) applies to the residual polynomial before passing to the shorter list.

### Rank and the terminal matrices

The shift and coordinate sum give independent heights, and the \(v^{-j}uv^j\) for distinct \(j\) have separate heights on their subgroup by projection to the base.
The quotient is itself torsion-free and satisfies the same hypotheses.
Left clearing in \(u\) preserves rank and adds equal averaged and formal costs, and identity padding adds precisely the missing dimensions to both ranks.
The coefficient minors in C1556 settle the cases with minimum rank at most two.
When both coefficient ranks are three, the constant kernels and filtered row bases are obtained over \(K\) and \(K(a)\).
Comparing coefficients in distinct variables or testing proportionality of numerator and denominator commutes with each embedding.
Thus the common line and the first failure of equal constant ratio coefficients are detected uniformly.
In the infinite agreement case the normalized leading denominators are one, so specializing away from the finite set of row poles gives the rational column changes over \(K(v)\) and the zero rectangle.
C567 applies to the quotient with torsion-free abelian base and ordered cyclic shift over \(\mathbb C\).
Elimination over \(D_K\) retains all pivots in that larger series ring.

In the full case each constant or single-coordinate change has equal averaged and formal cost.
At height zero the separate rows allow at most one repeated coordinate, which can be placed last.
In the other case \(0,j+l,k+l\) are distinct, so equality of the two ratio coefficients in separate coordinates would give a common constant pair, excluded at degree \(l\).
The resulting nonzero difference and independence of \(p_2,p_3\) force the commuting determinant to be nonzero.
Multiplying the last pivot on the right by \(p_2(u)\) restores the cost of the preceding pivot and gives \(D_3p_2(u)-D_2p_3(u)\) in the required order.
The two averaged estimates thus cover both terminal matrices, and C513 applies with an invertible height zero coefficient.

### Right clearing and sources

Right multiplication by \(H\) preserves the order of the two variables and is invertible in both evaluations.
Clearing separate denominators on the left and right reduces any identity between ordered presentations to an identity on distinct \(u^iv^j\), already distinct in the quotient.
Ordinary elimination in \(K(v)\) gives the averaged log modulus of the initial coefficient of \(\det H\), while cyclic integration gives the averaged circle mean of that determinant.
The summed trace gives precisely this determinant cost without division by the matrix size.
Subtracting the analytic cost and adding the formal cost gives \(-\kappa_K(\det H)\).
For \(Z=(1-2v)^{-1}\) and \(H=1-2v\) the formal weight of \(Z\) is zero, the correction is \(\log 2\), and the actual logarithm is \(-\log 2\).

The cited project results cover the required inputs at the scopes below.
I found no missing source for a substantive step.
I used the recorded source checks for the division-ring determinant in [C517](../../claims/Yin_C_A0517_v1.md#argument), the [analytic division ring](../literature/JZLA20/Yin_U001.md#atiyah-proof) and the [logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms), without reauditing the original external proofs.
This finding concerns the fixed comparison and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1561_v2.md#statement) | All weight assertions, rank in every embedding through size three and the full logarithm bound for every allowed right clearing. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1561_v2.md#argument) | Entire proof including (4), both averaged inductions, uniform rank tests, the costs of both clearings and the scalar example. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Power basis and conjugate splitting for the norm. |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#decision-reviewed-quotient-divisibility) | Analytic rank in the shifted abelian quotient and its comparison with series rank over complex scalars. |
| [Finding](#finding) | [C1554](../../claims/Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Base weight, first coefficients, elimination and invertible constant terms. |
| [Finding](#finding) | [C1555](../../claims/Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | Coefficient estimate and both analytic inductions at the steps extended to averaged costs. |
| [Finding](#finding) | [C1556](../../claims/Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | Rank alternatives, shared elimination choices, terminal determinants and pivot order. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units, multiplicativity, shears and the height zero inequality. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle means for nonzero rational functions and the example. |
