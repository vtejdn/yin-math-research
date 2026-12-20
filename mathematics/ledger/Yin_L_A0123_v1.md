---
author: Yin
---

# Three tests against the regular trace

On 20 December 2026 UTC the main research agent for Yin developed [S65](../strategies/Yin_S_A0065.md#route) after [the scalar comparison of factorial measures](Yin_L_A0120_v1.md).
The question was which parts of that comparison can use the same test for all the competing laws of [the torsion-free amalgam](../claims/Yin_C_A0834_v1.md#simultaneous-alternatives).
Each cited proof has an independent review bound in its selected decision.

## Normal extension

For a fixed tracial representation of a finitely generated torsion-free group, let \(\Delta\) be the subgroup of finite conjugacy classes.
Take the common central zero projection \(q\) of the center-valued word traces outside \(\Delta\).
[C908](../claims/Yin_C_A0908_v1.md#decision-reviewed-regular-comparison) splits the discrepancy against the regular trace into the mass away from \(q\) and a comparison of ordinary measures on \(\widehat\Delta\).
With regular restriction to the subgroup, the total variation discrepancy is \(1-\tau(q)\).
The proof uses extremality of ranks only to force disjoint factorial measures for **different** extreme ranks.
It does not identify tracial extremality with extremality among Sylvester ranks.

The fixed amalgam exhibits both contributions separately.
The substituted free pairs have zero normal cut despite regular restriction to the lattice.
The [reduced competitors](../claims/Yin_C_A0835_v1.md#statement) have a regular free pair and a singular contribution in the lattice variables.
Thus passing to the free pair alone would miss a change of weight even though it detects every substituted pair.

For an arbitrary group and a positive normal functional on a finite tracial representation, [C911](../claims/Yin_C_A0911_v1.md#decision-reviewed-class-decay) gives a separate coefficient criterion.
Conjugation averages approximate the functional composed with the center-valued trace in predual norm.
Normal extension requires normality on \(\Delta\) and decay on each other class separately.
When the first condition holds and extension fails, a finite family of conjugations meets a fixed positive threshold starting at every point of an infinite class.
On a finitely generated group this supplies at least linearly many such points in large balls.
The constants can depend on the functional.

## Common polynomials

For comparison in measure [C909](../claims/Yin_C_A0909_v1.md#decision-reviewed-regular-sequence) uses only the marked group.
It takes conjugation averages of an increasing list of elements, then a small power of the complementary contraction.
A rate on the infinite conjugacy graphs is needed only at the regular representation.
On the other side the convergence of each fixed power suffices before increasing the power.
This distinction permits a single sequence despite the absence of a common rate at the competing representations.
The first sequence uses membership in \(\Delta\) as mathematical information.
Ordinary polynomial approximants without inverses are possible in measure under the stated marginal bounds.

A separate question is convergence in operator norm.
For the free pair I first considered powers of averages of \(v^j(uv^{-N})^q v^{-j}\) with \(N,q\) from a competing model.
The mean at that model is nonzero.
A trace difference alone would not give a lower bound at every spectral point, and the required parameters vary.
Instead use the function \(W\) in the construction of the pair.
Averaging conjugates of \((uW^*)^q\) by powers of \(v\) has **scalar norm limits** in both laws.
Their difference violates weak containment of the regular pair in the competitor.

[C913](../claims/Yin_C_A0913_v1.md#decision-reviewed-free-norm-test) then treats all unitary representations of the free group.
A rational contraction for each possible failure enters one list.
Requiring a separate regular operator norm certificate at each stage would complicate the finite choices.
It suffices to check a rational regular trace of a square, since the free conjugates restore the regular norm after combining all the factors.
The word budget is linear, with exponential convergence to zero in each failing representation.
In a representation weakly containing the regular pair only the norm has to tend to one.
The fixed finite tests in C833 preclude a uniform rate over the failing examples.

On the free pair the ordinary positive words have identical traces in the two laws.
This rules out simultaneous separation by convergence in trace norm without inverses.
The two additional marks of the amalgam express the inverses as positive words of bounded length, so the very same norm test has an ordinary polynomial form there.
The distinction between markings disappears again in measure.

## Scope of the tests

These conclusions distinguish failures of normal extension, a particular direction of weak containment, and the effect of restricting to a semigroup of words.
They do not give an arithmetic lattice for the canonical rank.
For additional conditions on the translates of a group-ring kernel see [L124](Yin_L_A0124_v1.md).
The derivative of the measurement leads to a different question about extension by an upper right entry, treated in [L125](Yin_L_A0125_v1.md).
