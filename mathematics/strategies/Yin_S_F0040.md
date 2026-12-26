---
author: Yin
---

# From bounded tests to sharp growth conditions

## Task associations

| Task | Scope |
| --- | --- |
| [F0012](../tasks/Yin_T_F0012_v4.md#contract) | Determine the diagonal conditions separating weak convergence from ordinary potentials, and the sharp guarantees for continuous unbounded tests in Axes A and C, retaining the operator and domain distinctions in Axis B. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine how singular denominators and diagonal spikes affect the almost-sure and mean test classes beyond the bounded second moment estimates. |
| parent | [Planar convergence and the prescribed-level obstruction](Yin_S_F0039.md#structural-separation-of-planar-and-prescribed-level-problems) |

## Mechanism and scope

The [almost-sure planar theorem](../claims/Yin_C_F0592_v1.md#statement) supplies the weak hypothesis for every fixed matrix polynomial under (L-off) and (D-trunc).
The [removal of invisible directions](../claims/Yin_C_F0521_v1.md#remove) gives the same conclusion under the corresponding projected truncation.
For polynomials the remaining scalar has a [sharp diagonal upper bound](../claims/Yin_C_F0573_v1.md#statement), independently checked in [Yin_R_F0576_v1](../audits/reviews/Yin_R_F0576_v1.md#finding).
Its [vanishing criteria](../claims/Yin_C_F0573_v1.md#criteria) quantify over all admissible upper laws with the diagonal laws fixed.
The [interval of offsets](../claims/Yin_C_F0573_v1.md#example) precludes imposing the corresponding equality on each array.
For exact rational outputs on success events, retain the event convention throughout.

The [logarithmic powers](../claims/Yin_C_F0575_v1.md#statement), independently checked in [Yin_R_F0578_v1](../audits/reviews/Yin_R_F0578_v1.md#finding), distinguish one large eigenvalue from a growing collection produced by a single spike.
The [visible-direction trace argument](../claims/Yin_C_F0575_v1.md#spike) works for each matrix polynomial whose finite characteristic polynomial depends on the inputs.
The [reflection cycle](../claims/Yin_C_F0575_v1.md#cycle) gives a stronger obstruction for nonnormal products but loses a factor growing with size per step.

## Next discriminating steps

The [prescribed spectral block](../claims/Yin_C_F0577_v1.md#statement), independently checked in [Yin_R_F0580_v1](../audits/reviews/Yin_R_F0580_v1.md#finding), gives a counterexample throughout the [remaining second moment range](../claims/Yin_C_F0575_v1.md#remaining).
It classifies individual almost-sure tests for the two indicated products and includes [probability failures below the first moment](../claims/Yin_C_F0577_v1.md#lower).
The [growth envelope table](../claims/Yin_C_F0578_v2.md#individual) now distinguishes cancellation on a finite spectrum from integrability against the mean probabilities.
Its [corrected case](../claims/Yin_C_F0578_v2.md#mean) allows an exceptional diagonal with undefined expectation, as permitted by the stated diagonal log moment condition.

For higher moments the [integral criterion](../claims/Yin_C_F0578_v2.md#statement) is sharp for each matrix polynomial with a visible direction, with the almost-sure weak premise where indicated.
The [independent re-review](../audits/reviews/Yin_R_F0581_v2.md#finding) confirms the full scope and resolves the [original objections](../audits/reviews/Yin_R_F0581_v1.md#finding).
For bounded average raw diagonal second moments the [exact envelope table](../claims/Yin_C_F0581_v1.md#statement), independently checked in [Yin_R_F0584_v1](../audits/reviews/Yin_R_F0584_v1.md#finding), gives the sharp guarantees by degree.
The dyadic integral in the almost-sure row distinguishes arbitrary arrays from fixed laws.
The mean and probability rows use no almost-sure weak premise.
The [leading coefficient argument](../claims/Yin_C_F0581_v1.md#edge) applies separately to every polynomial with a pure highest-degree word having a coefficient with a nonzero eigenvalue.
The [finite spectral exponent](../claims/Yin_C_F0588_v1.md#statement), independently checked in [Yin_R_F0591_v1](../audits/reviews/Yin_R_F0591_v1.md#finding), improves the degree test when the auxiliary channels lower the growth of the eigenvalues.
Its [stable finite witness](../claims/Yin_C_F0588_v1.md#spike) allows an arbitrary background of small relative norm.
The sharpness proof for one large input uses a scalar direction attaining the exponent in one color.
For mixed words the same witness may require several large entries in particular positions.
The [independent product classification](../claims/Yin_C_F0590_v1.md#statement), independently checked in [Yin_R_F0593_v1](../audits/reviews/Yin_R_F0593_v1.md#finding), separates powers of the eigenvalues from powers of the singular values even for two colors.
For every number of distinct factors, the product admits all continuous tests in probability and up to quadratic growth in mean.
The [rational spectral test](../claims/Yin_C_F0591_v2.md#statement) uses a bounded number of physical sites and controls eigenvalue tails without controlling the inverse norm.
The [independent re-review](../audits/reviews/Yin_R_F0594_v2.md#finding) checks the corrected Schur identity after the [objection to the initial proof](../audits/reviews/Yin_R_F0594_v1.md#finding).
The [mean potential criterion](../claims/Yin_C_F0593_v1.md#statement), independently checked in [Yin_R_F0597_v1](../audits/reviews/Yin_R_F0597_v1.md#finding), uses boundedness of the spectral radii on each bounded exact input set, across sizes.
This characterizes all positive finite disk moments under the given second moment assumptions and supplies sharp power and continuous envelope guarantees by spectral exponent.
Fixed input laws with densities can give infinite moments even with all raw moments finite.

The [diagonal criteria](../claims/Yin_C_F0594_v1.md#statement), independently checked in [Yin_R_F0598_v1](../audits/reviews/Yin_R_F0598_v1.md#finding), give necessary and sufficient conditions on a given array for every polynomial.
The [three couplings](../claims/Yin_C_F0594_v1.md#example) show why the single-site exceedance series alone does not determine the almost-sure ordinary potential limit.
For rational functions under (D-trunc) without moment bounds, test whether spectral growth can be bounded independently of the size of the diagonal.
Use bounded strict upper inputs first to distinguish growth on orbit directions from growth already detected by commuting tuples.
For rational functions keep the [reachable pole test](../claims/Yin_C_F0466_v1.md#statement) in view before transferring any upper growth argument.
For power growth distinguish the [degree bounds](../claims/Yin_C_F0393_v1.md#statement) from the [characteristic exponent of one affine form](../claims/Yin_C_F0467_v1.md#statement).
