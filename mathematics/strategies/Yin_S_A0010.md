---
author: Yin
---
# Normality from a triple commutator in a torsion-free group algebra

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0002](../tasks/Yin_T_A0002_v1.md#contract) | Test the fixed-group domain assertion by the equivalent normality condition on a single finite group-ring element. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary A0002 test: exact quadratic-multiplier certificates on the inverse-closed six-label support a, inverse a, b, inverse b, b squared and its inverse. |

## Current allocation

The [five-label obstruction](../claims/Yin_C_A0095_v3.md#statement), independently checked in [R269](../audits/reviews/Yin_R_A0269_v1.md#whole-finding), completes the preceding exact-support test.
The triple commutator has coefficient \(c_{a^{-1}}^2c_{b^2}\overline{c_b}\) at \(d^{-1}\), so its premise cannot hold on that full support.
This is a vacuous normality implication, not a classification of arbitrary finite annihilators.

One researcher now tests the inverse-closed support \(S=\{a,a^{-1},b,b^{-1},b^2,b^{-2}\}\) in the same actual Gardam group of C105 and C108.
The support generates that group and admits no nonzero real character; the two defining exponent rows \((5,-2)\) and \((1,8)\) have determinant \(42\).
The quartic expansion includes the actual relator equality \(aba^2=b^2a^{-2}b\), so this is not a free-word calculation.
Full-support selfadjoint elements now satisfy the triple relation, giving a nonempty premise and an exact control for the coefficient calculation.

Use the [character-free coefficient test](../claims/Yin_C_A0095_v2.md#a-finite-certificate-without-characters), keeping all 336 bidegree-\((3,1)\) monomials and all 5184 uncollected triple-commutator occurrences.
Check the full integer expansion against recursive commutators and the selfadjoint control.
For each nonzero self-commutator coefficient, test its 21 quadratic unstarred multipliers against the rational span of the triple-commutator coefficients.
Retain exact coefficient identities or a precise row-space obstruction, not only numerical ranks.
One successful monomial multiplier for each nonzero self-commutator coefficient suffices on full support; failure of another multiplier is not failure of that sufficient criterion.

A successful certificate proves normality for this whole exact-support family with the usual adjoint.
It does not exclude arbitrary finite annihilators of every element on that support or automatically cover coefficient faces.
A failed linear certificate is not a genuine-adjoint solution: any later candidate must satisfy \(w_i=\overline{z_i}\) and be checked in the actual group ring.
Only a verified nonnormal triple-commutator solution, followed by its explicit nonzero nilpotent and vanishing power, would produce a finite complex counterexample.
Stop this six-label calculation at its exact return before enlarging the support or invoking a nonlinear or Groebner solver.
The [characteristic-transfer route](Yin_S_A0009.md#current-allocation) retains its unproved actual-image and source-tuple requirements.

For the usual adjoint and \(\partial_D X=[D,X]\), [C_A0095](../claims/Yin_C_A0095_v1.md#statement) proves that the fixed torsion-free group ring is a domain exactly when every \(D\) with \(\partial_D^3(D^*)=0\) is normal.
The factorial commutator estimate becomes exact nilpotence after restriction of scalars and passage to an integral matrix group ring.
Conversely a square-zero element automatically satisfies the cubic relation and violates normality.
The known prime-ring criterion keeps this reduction in the same group.

The power three is consequential.
If \(H=[D,D^*]\) and \([D,H]=0\), then traciality gives \(\tau(H^2)=\tau(D^*(HD-DH))=0\).
Since \(H=H^*\), faithfulness gives normality for every bounded operator in a finite tracial von Neumann algebra under this shorter relation.
The triple relation permits nonnormal square-zero operators in a matrix algebra, so a proof for scalar torsion-free group rings must use their additional structure.

One can compute both group-ring expressions for a specified actual support using its products and inverse labels.
The [extreme-layer argument](../claims/Yin_C_A0095_v1.md#testing-the-extreme-layers-of-one-element) excludes a minimal nonnormal witness on two character layers when the highest layer consists of one element.
For additional layers test whether successive extremal coefficients force commutation or produce a strictly smaller nonnormal witness.
A character defined on the subgroup of the support suffices.
The case where there is no nonconstant real grading on the support needs a separate mechanism.
The [layer and coefficient tests](../claims/Yin_C_A0095_v2.md#statement) now exclude a singleton extreme above a sufficiently large character gap and a three-layer support with reciprocal singleton extremes at minimum support.
For an ungraded support the same result gives a finite rational linear test on the collected word coefficients.
The [affine Serre calculation](../ledger/Yin_L_A0063_v1.md) further places the spectral measure of the self-commutator derivation at \(D\) in nonnegative frequencies and gives the exact trace transported across each spectral cut.
Test whether scalar group support can force that transport to vanish when the rational linear test is inconclusive.

The [single-prime route](Yin_S_A0009.md) supplies a second source of candidate pairs \(D,F\) via the integral defects of a modular one-sided inverse.
A noncommuting finite-dimensional adjoint orbit in the actual group algebra already implies a nonzero nilpotent.
For groups on which a finite complex nilpotent has yet to be found, neither the source equations modulo \(p\) nor formal word collisions establish that orbit condition.
