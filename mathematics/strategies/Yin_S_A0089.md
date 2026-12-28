---
author: Yin
---

# Rank variation inside a regular ring and central polynomial kernels

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Determine all rank extensions by a central polynomial variable over an arbitrary rank-closed star-regular ring of affiliated operators, including those defined over the rationals. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Stationarity within the rank-complete ring eliminates the purely transcendental part from every abstract kernel comparison. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0088](Yin_S_A0088.md#route) | Derived directly from completed parent step Yin_S_A0088 under umbrella root Yin_S_A0050. |
| feedback | [S80](Yin_S_A0080.md#route) | [C976](../claims/Yin_C_A0976_v1.md#a-first-variation) detects a possible rank increase. A change of variable that witnesses it may itself have full rank. |
| feedback | [S66](Yin_S_A0066.md#route) | The division ring argument of [C898](../claims/Yin_C_A0898_v1.md#how-many-copies-can-be-generated) uses the action on a finite list of independent vectors. |
| feedback | [S83](Yin_S_A0083.md#route) | The projection comparison of [C991](../claims/Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) uses rank completeness. Its central cuts need not see all measurable functions of the center. |

## Breakthrough Target and Mechanism

Instead of searching for a generic internal unitary, seek a point at which the first variation is zero between the kernel and the adjoint kernel in every direction.
A nonzero compressed derivative can be restricted to the range of its right support at each occurrence.
If the cost of the new direction is bounded by the gain times the number of occurrences, one can take a rank limit of improvements.
For the matrix with blocks \(x_j T^i\) at such a point, translate the adjoint kernel by the entire ring.
Its span should use only central coefficients and force a polynomial identity on part of the kernel.
On any remaining finite polynomial part compare the action of an irreducible central polynomial with copies of its companion by dividing the polynomial difference by the difference of the variables.

## Central Obstruction and Key Open Points

A first variation is insufficient for general pencils.
For example at zero the lower right Schur complement of \(\left(\begin{smallmatrix}1&x\\x&0\end{smallmatrix}\right)\) is quadratic in \(x\).
The proposed use needs a specific system on successive powers.
The center can have no scalar root for an irreducible polynomial, as over the rationals, and its projections need not form a finite partition.
The restriction theorem [JL20, Proposition 5.9](../audits/literature/JL20/readme.md#yin) treats simple Artinian rings.
The test for the natural extension in [JZ19, Proposition 7.7](../audits/literature/JZ19/Yin_U001.md#natural-rank-extensions) requires all square matrix pencils of one particular kind.

## Next Discriminating Step and Decision Conditions

[L152](../ledger/Yin_L_A0152_v1.md) gives the variation, the companion reduction for general centers and the full restriction theorem.
[S90](Yin_S_A0090.md#route) uses the theorem on a coefficient ring without any complex rank denominator assumption.

## Evidence Pointers

[C993](../claims/Yin_C_A0993_v1.md#the-increasing-sequence) and [C982](../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) are the inputs for the reduction of rectangular matrices without any operator representation of the extended rank.
[Halperin, §§5 and 7](../audits/literature/Hal62/readme.md#yin) gives the earlier separation of the purely transcendental part and the parts at individual irreducibles, and a decomposition using successive images of varying lengths.
[Halperin, Theorem 1.1](../audits/literature/Hal63/readme.md#yin) treats elementary divisors and similarity with extra ring assumptions. We need the projective comparison even for noncommutative division ring corners and a calculation on arbitrary Sylvester extensions.
