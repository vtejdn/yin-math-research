---
author: Yin
---

# Comparing a regular determinant with its ordered leading coefficient

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Determine the integral lower bound on ordered groups and locate an obstruction to extending it beyond the classes already settled. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test the contribution of an infinitely generated ordered real quotient for which there is no suitable finitely generated image. |
| parent | [Yin_S_A0023](Yin_S_A0023.md#route) |

## Mechanism

On 14 December 2026 UTC this route took up the comparison of leading terms raised in [S23](Yin_S_A0023.md#locally-indicable-groups).
The parent retains the separate questions of small singular values on random fields and subgroup extensions.
For locally indicable groups [C513](../claims/Yin_C_A0513_v1.md#statement) and [C514](../claims/Yin_C_A0514_v1.md#statement) already give determinant class and the computable finite lower bound of A0006.
The stronger bound here would exclude even a single negative logarithm on the indicated class of integral matrices.

For a bi-order [C517](../claims/Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) gives an integer leading determinant coefficient for each full square submatrix of an integral matrix.
[C521](../claims/Yin_C_A0521_v1.md#decision-reviewed-ordered-tables) gives rationality of the cuts and a uniform bound on the possible exceptional primes.
The comparison with the regular logarithm is stable under ordered marked limits.
The [exact restrictions of C518](../claims/Yin_C_A0518_v1.md#decision-reviewed-height-sections) pass the comparison from the kernel of a nondecreasing real character back to the group.
The sizes of these restrictions may increase.
This alone does not provide induction along an infinite chain.

Use instead the [orbit formula of C525](../claims/Yin_C_A0525_v1.md#decision-reviewed-convex-orbits).
Only finitely many jumps contribute to the pivots of a given matrix.
The [invariant cyclic case of C523](../claims/Yin_C_A0523_v1.md#decision-reviewed-normal-cyclic-step) gives one weight on the series ring over the normalizer.
The [filtration calculation of C526](../claims/Yin_C_A0526_v1.md#decision-reviewed-graded-weights) gives another when the real quotient is finitely generated, allowing dilations.
By [C527](../claims/Yin_C_A0527_v1.md#decision-reviewed-real-jump-comparisons) a positive comparison follows even when one can only preserve the signs of finitely many specified elements at a time by an equivariant homomorphism to a finitely generated real subgroup.

## Remaining test

The quotient \(\mathbb Z[1/2]\) has no nonzero homomorphism to a free abelian group of finite rank.
In [L107](../ledger/Yin_L_A0107_v1.md#a-module-with-no-best-representative) even the cyclic outer variable permits nonattainment of a greatest degree modulo a submodule.
This obstructs using the Noetherian argument without a replacement.
For an abelian upper subgroup the [divisor calculation of C528](../claims/Yin_C_A0528_v1.md#decision-reviewed-abelian-divisors) gives the comparison even with infinite generation and dilations.
It uses the stabilizer of each valuation separately, with the ratio of logarithmic contribution to width unchanged upon factoring over a larger finite degree lattice.
For a nonabelian upper subgroup, first test a real quotient of rational rank one.
Determine whether simple modules over the skew Laurent rings of finite degree subgroups admit a comparable splitting and stabilizer argument.
A negative result on the series ring alone still requires a realization by a single group-ring matrix to disprove the ordered comparison.
A negative finite logarithm alone would leave the individual finiteness question intact.
