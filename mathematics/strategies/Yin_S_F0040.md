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
For rational functions under (D-trunc) without diagonal moment bounds, the [commuting part test](../claims/Yin_C_F0611_v1.md#statement), independently reviewed in [Yin_R_F0613_v1](../audits/reviews/Yin_R_F0613_v1.md#finding), allows the whole diagonal to be arbitrarily large.
A bounded number of auxiliary sites per large perturbation eigenvalue controls the denominator along the [interpolation](../claims/Yin_C_F0611_v1.md#step).
The [resulting moment criterion](../claims/Yin_C_F0613_v1.md#statement), independently reviewed in [Yin_R_F0616_v1](../audits/reviews/Yin_R_F0616_v1.md#finding), applies to exact successes and both Taylor prescriptions.
The test is necessary even with a common upper law and deterministic diagonals.
An [example at every rational exponent](../claims/Yin_C_F0613_v1.md#sharpness) uses two colors, so the resulting table gives sharp guarantees by exponent even when admissible growth must be independent of all commuting inputs.
At a singular denominator the Moore–Penrose convention can have different spectra from all nearby exact evaluations.
The [action equations for a fixed expression](../claims/Yin_C_F0615_v1.md#statement), independently reviewed in [R617](../audits/reviews/Yin_R_F0617_v1.md#finding), test all ranks including singular samples at bounded sizes.
For fixed laws this gives the [necessary and sufficient disk moment test](../claims/Yin_C_F0616_v1.md#statement) for a single prescribed denominator, independently checked in [R622](../audits/reviews/Yin_R_F0622_v1.md#finding).
The [exact zero example](../claims/Yin_C_F0616_v1.md#difference) fails this test on a bounded set of singular inputs in both free inverse regimes.
The [maximal rank increase](../claims/Yin_C_F0618_v1.md#gain) allows a common coefficient in determinant interpolation even when a direct perturbation changes the rank.
The [resulting bound](../claims/Yin_C_F0618_v1.md#statement), independently reviewed in [R620](../audits/reviews/Yin_R_F0620_v1.md#finding), uses the perturbation singular values alone at every exponent admissible for the radius, including the least one.
The [grid obstruction](../claims/Yin_C_F0611_v1.md#obstruction) concerns many simultaneous actions, so the final comparison in this interpolation uses successive rank-one changes.
The [nested criterion](../claims/Yin_C_F0620_v1.md#statement), independently reviewed in [R624](../audits/reviews/Yin_R_F0624_v1.md#finding), applies this estimate through the system of equations for any given expression.
The [probability limit including singular samples](../claims/Yin_C_F0799_v1.md#statement) now supplies the weak hypothesis for both array classes as well.
Hence the [universal disk moment criterion](../claims/Yin_C_F0805_v1.md#statement) only requires the finite radius test over every rank of the expression.
Even one disk and one pair of exponents for each input sequence suffice.
The [independent review](../audits/reviews/Yin_R_F0809_v1.md#finding) also verifies the [uniform estimates](../claims/Yin_C_F0805_v1.md#uniform) for test families with a common bound.
The [two exceptional sites](../claims/Yin_C_F0807_v1.md#statement) give any prescribed positive cutoff for moments of ordinary disk errors with bounded free inverses, and either behavior at the endpoint.
Their [independent review](../audits/reviews/Yin_R_F0811_v1.md#finding) checks the conditional probabilities, the bounds on minors even off the typical event and the logarithmic test thresholds.
For an individual array the [affine minors at the realized rank](../claims/Yin_C_F0808_v1.md#minors) give the full disk criterion.
The [integrated coefficient estimate](../claims/Yin_C_F0808_v1.md#comparison) tests every doubling envelope using a fixed power of the chosen expression.
Its [independent review](../audits/reviews/Yin_R_F0812_v1.md#finding) covers even the possibility of an unbounded target.
For the pathwise version retain weak convergence as a separate requirement.
For nested inverses under the qualitative hypotheses this is known in [a suitable extension of any given diagonal law](../claims/Yin_C_F0806_v1.md#statement).
The [nearby laws on a long centered chain](../claims/Yin_C_F0815_v1.md#near) give different nullities and disk averages even when the indicators eventually agree at every position.
For one fixed cubic drift the trace already forces an exponentially large eigenvalue.
The weak limit on the nonresonant model allows this escape.
A [single set of drifts independent of the sequences](../claims/Yin_C_F0816_v1.md#statement) gives an exact count for all sufficiently small nonzero real perturbations from either side.
With \(r\) the nullity lost and \(L\) the negative logarithm of the displacement of the scaled degree parameter, exactly \(r\) eigenvalues have log modulus above \(L\).
The unit disk average is \(2rL/n+O(\log n)\).
The [independent review](../audits/reviews/Yin_R_F0820_v1.md#finding) checks the prefix estimates, the single determinant denominator and the existence of a computable choice of drift.
The weak conclusion has a separate event for each deterministic sequence of perturbed probabilities.

<a id="long-inverses"></a>
### Inverse moments and unbounded spectral tests

For the [longer twenty-five-letter chain](../claims/Yin_C_F0826_v1.md#statement) with the original homogeneous degree comparable to \(\log n\), all finite positive singular moments and all compatible joint moments converge almost surely.
At every fixed positive weight this gives convergence in probability for continuous eigenvalue tests of polynomial growth, and almost surely for the holomorphic powers.
For general such tests almost sure convergence follows on the almost sure weak event.
The [independent review](../audits/reviews/Yin_R_F0830_v1.md#finding) checks the arbitrary exponents in the order statistics bound and the transfer to the unbounded tests.
The pathwise estimates leave moment bounds over the sample probability space open.
Retain the distinction between uniform guarantees by exponent and optimal growth for an individual expression.
The exact and Moore–Penrose conventions can have different sets of finite witnesses.
For rational functions keep the [reachable pole test](../claims/Yin_C_F0466_v1.md#statement) in view before transferring any upper growth argument.
For power growth distinguish the [degree bounds](../claims/Yin_C_F0393_v1.md#statement) from the [characteristic exponent of one affine form](../claims/Yin_C_F0467_v1.md#statement).
