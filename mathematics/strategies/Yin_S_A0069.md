---
author: Yin
---
# Transport of exact kernels under derivatives and twists

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Determine when the tangent of an algebra representation on a singular matrix extends across the actual star-regular closure, and test this on the regular group representations. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Test every defining relation against the compressed derivative at a hypothetical smallest fractional matrix, keeping all the relations on a common Hilbert space. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused in reserve under paused parent Yin_S_A0050 (with child Yin_S_A0071 completed) after L127, L129, C921, and C923 established the two-sided coarse relation-Jacobian lifting criterion for arbitrary groups while showing that coarse factorization over $R_{G\times G^{\mathrm{op}}}$ uses no torsion-freeness hypothesis and finite-elementary-tensor compression hits the unit-circle continuous-spectrum barrier (C842–C843); reopen once active Yin_S_A0014 explicitly extracts the first non-retractive benign free-edge HNN step $(G_{j_*},C_{j_*})$ of Chiodo's tower $U$ as a concrete presentation testbed for Touchstone `T2`. |
| parent | [S50](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S68](Yin_S_A0068.md#route) | A small column with zero augmentation can have nonvanishing harmonic derivative at fixed size. The two regular actions instead put different group labels in orthogonal subspaces of the coarse bimodule. |
| feedback | [S64](Yin_S_A0064.md#route) | The common diagonal shift does not follow from independent coordinates of a tensor power; use the actual diagonal Fox map as a source of restrictions at a fixed pair of kernels (now consolidated with common-orbit product bounds in sibling [S72](Yin_S_A0072.md#route)). |
| feedback | [S52](Yin_S_A0052.md#route) | Compare exact factorization through the relation matrix on affiliated columns with the stronger requirement of a finite-rank gauge. |
| feedback | [S14](Yin_S_A0014.md#route) | Supplies the first explicit nonsofic/free-edge benign HNN step $(G_{j_*},C_{j_*})$ in Chiodo's finite tower for $U$ as the concrete finitely presented testbed (Touchstone `T2`). |

## Breakthrough Target and Mechanism

Represent the graph of any expression using a relative inverse by a finite system on the original ring.
An infinitesimal lift through a square-zero extension has to carry every kernel vector to an actual solution of the lifted system.
Test whether this single condition on matrices suffices to lift all graph systems including their intersections.
For a group use the regular coordinate of a diagonal twist to make the lifted derivative closable in tracial square norm.
A separate route uses spectral calculus for a polynomial bound on the growth of the twisting representation.

## Central Obstruction and Key Open Points

An arbitrary rank-preserving representation need not preserve adjoints.
A formal solution on the complement of a kernel does not by itself control relations between different expressions for a singular inverse.
An identity in the affiliated tensor product can lose precisely the algebraic information needed for a finite-rank statement.
Higher triangular extensions and twists with unbounded coefficients do not reduce to the first-order calculation without an additional argument.

## Next Discriminating Step and Decision Conditions

[L127](../ledger/Yin_L_A0127_v1.md) gives the lifting criterion and the coarse extension for every group, and [L129](../ledger/Yin_L_A0129_v1.md) separates smooth transport, the logarithm and the flag test.
[S71](Yin_S_A0071.md#route) solves the comparison through the specified quotient class, allowing arbitrary affiliated cocycles there.
Identify the kernel in the change of universal differential modules and test whether the bounded and affiliated Fox solutions detect it.
Track the distinction between tensoring a kernel and taking the kernel after tensoring.
The [deterministic coefficients](../ledger/Yin_L_A0133_v1.md#deterministic-rows) can be tested after all deterministic affiliated left multiples on the free directions.
Compare these row modules with the ordinary gradients and the relation submodule of the original group.
Keep this route paused in reserve (with child `S71` completed) alongside [S52](Yin_S_A0052.md#route) while active [S14](Yin_S_A0014.md#route) decomposes Chiodo's finite presentation tower $U$, and reopen once `S14` writes down the explicit critical benign HNN step $(G_{j_*},C_{j_*})$ on which finite-elementary-tensor relation-Jacobian transport can be tested against `C1131`.

## Evidence Pointers

[C837](../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) represents the graphs on affiliated columns.
[C841](../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix) gives the diagonal action.
[C921](../claims/Yin_C_A0921_v1.md#decision-reviewed-linear-fox) gives the one-sided test.
[L163](../ledger/Yin_L_A0163_v1.md#proposition-unification-and-defect-limits) identifies square-zero graph transport with the coordinate-free upper-triangular defect $\Delta_{\mathcal V}$ and links it to Touchstone `T2`.
[BJZ24, Conjecture 2 and Theorem 1.1](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) specify the twisted rank question and the sofic result.
