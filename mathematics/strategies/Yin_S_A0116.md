---
author: Yin
---

# Simultaneous translations of two additive characters

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v6](../tasks/Yin_T_A0009_v6.md#contract) | Reconstruct unital rings without scalar or involution assumptions and test the independent structures on the same spaces, including the Bloch specialization. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | First test whether the same two-point relation forces both the product and the arrows, even for quotients and noncentral inclusions. Then test the analytic specialization before expanding the optional milestones. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S104](Yin_S_A0104.md#route) | [L166](../ledger/Yin_L_A0166_v1.md) explains the loss of orientation, scalar information and multiplication on unlabelled scalar spectra. |
| feedback | [S106](Yin_S_A0106.md#route) | [C1281 v2](../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) recovers multiplication by testing a quadratic inequality at sizes one and two. |

## Mechanism

On 29 December 2026 UTC I chose a test with values in the single circle group.
Keep the compact group of additive characters, the character evaluating at one and a closed subgroup for each **pair of points**.
Use the joint orbit closure under one common right multiplier and discard the multipliers.
A continuous endomorphism moving every pair into its subgroup is a candidate section.
Graphs of opposite translations should enforce uniqueness of a section from its value at the unit test.
This avoids choosing a restricted family of field or simple quotients, which might erase nilpotents before the recognition question can be asked.

## Tests and decisions

Check whether inclusion of pair orbits under pullback is sufficient for multiplicativity of arbitrary maps of the dual groups.
Test forgetting the pairing or its handedness, using a field and its additive lookalikes and a finite ring with unequal dimensions of the two annihilators of its radical.
A failure for full pairs would require testing longer tuples or a different mechanism before considering enrichments.

For the analytic comparison, recover linear functionals from one-parameter subgroups of the same character group.
Test whether unit-preserving contraction at its own matrix level extracts each matrix state and whether the two-point relation still detects the envelope-preserving arrows.
Distinguish a norm test without involution from a square inequality using the involution.
Demand explicit losses under omission of each extra structure and treat generalized order, weights and differential observations as separate tests whose relevance depends on these results.

## What the two tests settled on 29 December 2026 UTC

[C2346](../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) proves that a single preorder on pairs and the unit character suffice for every unital associative ring.
The converse uses transfer of linear relations in place of a density assumption.
One input at a time loses even the distinction between two fields.
I therefore keep pairs as the base comparison, including for non-stably-finite rings, and use localization as an operation on it.

[C2349](../claims/Yin_C_A2349_v1.md#decision-reviewed-balls-and-associativity) answers the internal question about automatic algebraicity in the negative.
On a Euclidean ball, contact of each real envelope at every exposed point forces isometric three-dimensional probes whenever the ball has dimension at least two.
Their orientations give a bilinear cross product.
Dimension seven admits such probes and fails associativity.
The search for a cross product on imaginary octonions led to [Bae02](../audits/literature/Bae02/readme.md) for the classical comparison.
This test makes it essential to check compatibility of the observed envelopes with the recovered associative product.
The general question of automatic bilinearity alone remains distinct.
