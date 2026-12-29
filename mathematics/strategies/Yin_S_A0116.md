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
| disposition | completed |
| priority | The [unified reconstruction](../claims/Yin_C_A2451_v1.md#statement) and its [full review](../audits/reviews/Yin_R_A2422_v1.md#finding) meet the route's objective. |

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
Graphs of opposite translations enforce uniqueness of a section from its value at the unit test.
This avoids choosing a restricted family of field or simple quotients, which might erase nilpotents before the recognition question can be asked.

## What the tests settled on 29 December 2026 UTC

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
[C2374](../claims/Yin_C_A2374_v1.md#statement) settles the separate bilinearity question affirmatively.
[C2376](../claims/Yin_C_A2376_v1.md#statement) obtains associativity and all missing probes from one scalar Cauchy–Schwarz inequality.
Compare also the parallel [positivity criterion](../claims/Yin_C_A2373_v1.md#statement) and [pointwise product formula](../claims/Yin_C_A2395_v1.md#statement).

[C2448](../claims/Yin_C_A2448_v1.md#statement) gives a shorter choice of primitive data when the additive group must itself be detected.
Use three observations in place of two.
The same inclusion of lower sets now forces additivity of arrows as well as multiplicativity of pullbacks.
The distinction is sharp even on a finite commutative local ring.

For the other structures, the decisive step was to take the unit ball in the dual through a short circle arc.
Fixing the scalar values inside those sets yields exactly the normalized matrix probes of [C2353](../claims/Yin_C_A2353_v1.md#intrinsic-normalized-tests).
[C2357](../claims/Yin_C_A2357_v1.md#two-levels-and-the-two-categories-of-arrows) then identifies the two Bloch levels, including the distinction between preserving the probes and preserving the product.
[C2451](../claims/Yin_C_A2451_v1.md#argument) checks that the algebraic, positive and analytic choices compose and locates the precise restrictions on the scalar functors.

The [comparison of the working milestones](../ledger/Yin_L_A0177_v1.md) records the other uses of the same observations and why some weaker tests fail.
These calibrations leave no missing premise in the reconstruction argument.
No further test is required on this route.
