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
| priority | Test exact square-multiplier certificates on the complete inverse-closed seven-generator alphabet, after the six-dimensional coefficient space has been resolved. |

## Current allocation

The [five-label obstruction](../claims/Yin_C_A0095_v3.md#statement), independently checked in [R269](../audits/reviews/Yin_R_A0269_v1.md#whole-finding), excludes the triple relation on that exact full support by a single nonzero coefficient.
The [six-label calculation](../claims/Yin_C_A0095_v4.md#statement), independently checked in [R271](../audits/reviews/Yin_R_A0271_v1.md#whole-finding), has a nonempty premise and gives exact normality certificates.
Its 336 multiplier questions give 160 memberships and 176 nonmembers; each nonzero self-commutator coefficient has a successful multiplier.
A failed individual multiplier is not failure of that sufficient criterion or a genuine-adjoint solution.

The [two-square strengthening](../claims/Yin_C_A0095_v5.md#statement), independently checked in [R274](../audits/reviews/Yin_R_A0274_v1.md#whole-finding), now proves
\(\operatorname{ad}_D^3(Y)=0\Rightarrow[D,Y]=0\)
for any two elements of the span of \(a,a^{-1},b,b^{-1},b^2,b^{-2}\), with arbitrary independent complex coefficients including zeros.
For each of the eight opposite coefficient pairs, both unstarred variables have a square certificate; this removes every nonvanishing assumption without a coefficient-face search.
The actual relator collisions are retained, and the support subgroup has no real character because the original exponent rows \((5,-2),(1,8)\) have determinant \(42\).
This completes that entire fixed subspace test, without excluding arbitrary finite annihilators of its elements.

The next bounded input is the full inverse-closed alphabet of the seven-triangle presentation: all seven generators and their inverses.
This tests whether the preceding coefficient mechanism survives all generator interactions, rather than extending a list of long words in the old characteristic-two representation.
The exact polynomial space has \(14\binom{16}{3}=7840\) bidegree-\((3,1)\) columns, 153664 uncollected triple-commutator occurrences and 392 self-commutator occurrences.
First construct the actual integer coefficient rows, verify them by recursive expansion, and retain the full-support selfadjoint control and the six-label specialization.
For each self-commutator coefficient, test squared multipliers for every unstarred variable occurring in it.
Success for all of those variables would give the same zero-safe argument for arbitrary independent coefficients; partial success must retain its exact uncovered scope.
Start with direct short row combinations and sparse exact elimination, retaining reconstruction identities or exact separating functionals.
Bound the first elimination attempt by 120 seconds and 500000 stored nonzero entries; hitting that limit means an unfinished exact certificate calculation, not nonmembership or a mathematical counterexample.
Do not launch nonlinear or Groebner solving or enlarge the support in this unit.
The [characteristic-transfer route](Yin_S_A0009.md#current-allocation) remains deferred until a new actual-image input or verified collected source tuple is available.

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
