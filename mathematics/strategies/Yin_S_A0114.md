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
| disposition | paused |
| priority | Paused (with no subroutes) at the [C1359 v2](../claims/Yin_C_A1359_v2.md#consequences) `(FA)` / non-wreath downstream barrier after [C1376](../claims/Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel), [C1379](../claims/Yin_C_A1379_v1.md#a-fixed-linear-subspace-for-each-orbit-of-parts), [C1383](../claims/Yin_C_A1383_v1.md#overlapping-sets), and [C1395](../claims/Yin_C_A1395_v1.md#statement) pushed local abelian-lamp elimination to six neighboring variables: even full wreath-product transfer $G\mapsto G\wr\mathbb Z^d$ requires integer ranks on the acting group $G$ and a $\mathbb Z^d$-quotient absent on universal `(FA)` and representation-trivial groups ($P_{\mathrm{fp}}$, $U$, and $V_*$). Reconsider only if an overgroup construction reduces `(FA)` / non-splitting torsion-free test groups to restricted wreath products over integer-rank acting bases. |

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
[C1383](../claims/Yin_C_A1383_v1.md#overlapping-sets) resolves that example by splitting the observations and lifting each tuple with zero at all the other changed entries.
For a [single term of width four](../claims/Yin_C_A1383_v1.md#one-term-of-width-four), a rank outside the proposed formula requires a dependence among at most five lines on two cyclic cosets, on both sides.
[C1395](../claims/Yin_C_A1395_v1.md#statement) now forces dependence on at least six neighboring variables for a nonintegral rank if the acting group has integer ranks.
For graphs with no short cycles the local equations on each orientation give a pencil with deficient row rank at every constant value.
Test whether both pencils can be singular under the orthogonality of their edge equations, and whether triangles or intersections sharing a line at a four-cycle corner permit a joint normalization.
Even full transfer would leave acting groups with an original rank defect and general extensions to be addressed.
