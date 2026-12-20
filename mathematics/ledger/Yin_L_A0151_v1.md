---
author: Yin
---

# From conditional atoms to a quadratic test for all internal ranks

On 20 December 2026 UTC the main research agent for Yin pursued [S87](../strategies/Yin_S_A0087.md#route) and the remaining internal comparison of [S81](../strategies/Yin_S_A0081.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
There are two distinct restrictions on the letters.
One can prescribe the subalgebra in which each unitary must lie.
One can also prescribe a conjugacy class within that subalgebra.
In both cases we compare to the largest rank subject to commutation with the corresponding relative commutants.

## A classical conditional distribution test

[C1007](../claims/Yin_C_A1007_v1.md#decision-reviewed-conditional-atoms) and [R965](../audits/reviews/Yin_R_A0965_v1.md#finding) locate the largest atom of a commuting unitary by a decreasing dyadic maximum of conditional probabilities.
It is attained at a central unitary, even without countable generation of the original algebra.
Vanishing of this maximum gives an independent uniform coordinate generating the abelian extension over the center.
The converse and comparison with [Delbaen](../audits/literature/Del20/readme.md#yin) use conditional probabilities.
The trace of the maximum is exactly the largest normalized loss of rank relative to a generic endomorphism test at every fixed width.

[C1008](../claims/Yin_C_A1008_v1.md#decision-reviewed-atom-order) and [R966](../audits/reviews/Yin_R_A0966_v1.md#finding) compare all reduced tree evaluations of such commuting letters by these same conditional atoms.
Comparison on scalar cuts is equivalent to comparison on all matrices of words.
The reduced rank is the greatest among arbitrary Sylvester ranks satisfying the scalar upper bounds and the fixed coefficient rank.
On pencils with one letter the directed discrepancy per input column is exactly the largest positive conditional difference integrated over its positive cut.
With several letters the sum bound is sharp.

## Prescribed conjugations

The initial idea of differentiating the conjugation produced two terms that could cancel.
Passing to a tree retains the marginal algebra at every leaf.
This changes which operators must move.
[C1009](../claims/Yin_C_A1009_v1.md#decision-reviewed-conjugations) and [R967](../audits/reviews/Yin_R_A0967_v1.md#finding) show that for arbitrary families conjugated as a whole only the central parts where their entries can move need be tested.
The absence of corner embeddings on these parts for all ordered pairs is necessary and sufficient for attaining the reduced ranks.
The proof of sufficiency uses [L150](Yin_L_A0150_v1.md) on a block diagonal subalgebra.
For necessity one commutator vanishes identically in all the internal evaluations, while its two ordered products in the reduced graph are orthogonal and one is nonzero.
The argument includes a single leaf.

[C1010](../claims/Yin_C_A1010_v1.md#decision-reviewed-prescribed-laws) and [R968](../audits/reviews/Yin_R_A0968_v1.md#finding) apply this to the largest ranks allowed by commutation, with a prescribed conjugacy class per letter.
Linear tests first require the full commutant and exclude all central atoms of the prescribed laws.
Then the quadratic obstruction is the only one.
In a factor of type II₁ arbitrarily small conjugations of given diffuse unitaries attain all free ranks over the rank closure of any countably generated complex star-regular coefficient ring, with their individual spectral laws fixed.
The assertion about all complex parameters is relative to the chosen generating list.

## The abelian part when the letters can vary freely

[C1011](../claims/Yin_C_A1011_v1.md#decision-reviewed-abelian-words) and [R969](../audits/reviews/Yin_R_A0969_v1.md#finding) show that in a diffuse abelian algebra it suffices to exclude embeddings into the relative commutant across disjoint cuts.
A one-occurrence estimate gives all finite alternating tests by independent phases and a sum of the costs over a partition.
A power alone always lies in the commutant.
The [preprint endpoint check](../audits/literature/Pop14b/Yin_U001.md#pop14b-u001) concerns this single exception in two intermediate lemmas.
For a diffuse maximal abelian algebra the criterion is singularity, and the proof recovers the explicit tests of Theorem 4.1(a) for sequences of such singular inclusions.

[C1012](../claims/Yin_C_A1012_v1.md#decision-reviewed-unitary-groups) and [R970](../audits/reviews/Yin_R_A0970_v1.md#finding) combine the abelian part with the remaining summand in a single projection test.
For the diagonal algebra \(Q=\bigoplus_i Q_i\) and its commutant \(D\) in the matrix amplification, one needs exactly
\[
                        qQq\nprec (I-q)D
                                 \qquad(q\in Q\text{ a projection}).
\]
The right hand side is the compressed commutant, including for noncentral \(q\).
Equivalently there is no extra scalar identity with at most two occurrences, even testing only positive powers.
This suffices for simultaneous realization of the largest ranks on any countable list of fixed matrices.
If there is no minimal projection in \(Q\), it also suffices to realize those ranks with arbitrary complex parameters from the whole coefficient ring specified above and separately to approximate the Haar tree trace.
Otherwise the criterion forces a single letter and every minimal projection is central in the ambient algebra.
On that projection each individual choice of scalar fails one linear test if the coefficients can be selected afterwards.
