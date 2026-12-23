---
author: Yin
---
# Recovering ranks from local changes of infinite cyclic lamps

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Decide whether an integral rank on a torsion-free acting group can become fractional on its restricted wreath product with a free abelian lamp. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test the same mechanism on recursively presented groups through their finitely presented torsion-free overgroups. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Pursue elimination for repeated variables first. The finite dependence of each observed kernel supplies an unconditional input even for acting groups with no known approximation. |

## Mechanism

Change the value of one lamp in a regular orbit.
This changes each linearized matrix by a finite-rank operator on a Hilbert space over the acting group.
[C1376](../claims/Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel) proves that each fixed finite-dimensional observation of the kernel depends rationally on only finitely many lamps.
For a [single column and row](../claims/Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function) the rank equals the least of a finite list of ranks over the acting group, even for certain dependent functions of one lamp.

[C1379](../claims/Yin_C_A1379_v1.md#a-fixed-linear-subspace-for-each-orbit-of-parts) replaces local graphs of several observations by their fixed linear spans and computes the exact cost of restoring the lamp equations.
This treats independent variables of width at most two with one exception of width at most three.
The result also applies at larger widths when the variables admit a suitable partition on either side.
The [embedding consequence](../claims/Yin_C_A1376_v1.md#clearing-denominators) preserves a rank defect if one occurs for a recursively presented torsion-free acting group.

## Obstruction and next step

[Two terms of width three](../claims/Yin_C_A1379_v1.md#an-infinite-component-with-two-terms-of-width-three) already connect infinitely many observations in both orientations for one displayed factorization.
In that example the kernel still has one freely chosen input at every position.
Test whether one can split the observed rows so that changing a variable shared by several sets of rows admits a lift vanishing on the other affected rows.
Then test whether the rational dependence of each finite image forces such a decomposition after adding auxiliary equations.
Even full transfer would leave acting groups with an original rank defect and general extensions to be addressed.
