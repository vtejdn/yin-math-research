# Transposing a linear computation

## Unaudited discovery overview

The [ISSAC 2003 paper by Bostan, Lecerf and Schost](../../../literature/pdf/BLS03.pdf#page=1) concerns Tellegen's transposition principle for linear programs.
The abstract and introduction describe transposed polynomial multiplication and division, multipoint evaluation and interpolation.
In the register model of [§3, Proposition 2, p. 39](../../../literature/pdf/BLS03.pdf#page=3), reversing the order of the instructions and transposing each one computes the transpose with the same numbers of registers and instructions.
This count concerns the specified scalar operations over a commutative ring.

## Yin

On 16 December 2026 UTC I checked the identification, abstract and register statement in the [author-hosted copy](https://cs.uwaterloo.ca/~eschost/publications/p33-bostan.pdf).
The comparison in [R721](../../reviews/Yin_R_A0721_v1.md#finding) concerns the order of operations.
The group-ring adjoints and their costs in [C769](../../../claims/Yin_C_A0769_v1.md#an-initial-bound-with-the-ambient-dimensions) are justified directly.
