---
author: Yin
---
# Lattice bounds for functions and subspaces on an abelian subgroup

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Pass rank integrality from vertices to graphs via single-group $D(G)$ rational-filtration equality at abelian and sofic-kernel-amenable edges (C724 and C728). |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare the complex rank closure and division closure on abelian and amenable-modulo-$S(G)$ subgroups under single-group $D(G)$ without passing to multi-copy amalgams (C724, C725, and C728). |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Supply equality of the two coefficient filtrations at virtually abelian and sofic-kernel-amenable edge groups for projective induction and sharp rank denominators (C724 and C728). |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Separate the polynomial lattice-height recurrence gains guaranteed by $D(G)$ from the last-row complexity costs incurred under individual determinant class. |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Exclude nonrational abelian and amenable-modulo-$S(G)$ subgroup intersections on any $D$-positive group, leaving nonabelian locally virtually abelian subgroups inside $S(G)$ as the sole remaining subgroup test. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Establish abelian and sofic-kernel-amenable subgroup filtration equality from single-copy $D(G)$ without requiring $D(G^2)$ or $D(G*\mathbb Z)$. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused root route (decoupled from Yin_S_A0041 across A0001, A0003, and A0005–A0008, with no subroutes) after C724, C725, and C728 completed single-group $D(G)$ rational-filtration equality on all abelian subgroups and amenable quotients modulo $S(G)$; reopen only when a concrete test group presents a nonabelian locally virtually abelian subgroup inside $S(G)$. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0041](Yin_S_A0041.md#route) | Applies single-group $D(G)$ subspace heights (C676) to abelian and sofic-kernel-amenable subgroup filtration equality across A0001, A0003, and A0005–A0008. |
| predecessor | [Yin_S_A0044](Yin_S_A0044.md#route) | Separates single-group $D(G)$ lattice-height polynomial selection from the individual-determinant-class descent retained in Yin_S_A0044. |
| feedback | [Yin_S_A0002](Yin_S_A0002.md#route) | Supplies edge-filtration agreement under single-vertex $D(V)$ even when the edge is invisible in finite quotients. |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Extends Haar spectral distribution on commuting projections (C711) to full rational-filtration equality on abelian subgroups with arbitrary torsion. |

<a id="next-tests"></a>
<a id="the-remaining-subgroup-question"></a>
## Breakthrough Target and Mechanism

This paused strategy (derived from [Yin_S_A0041](Yin_S_A0041.md#route)) uses single-group $D(G)$ subspace heights ([C676](../claims/Yin_C_A0676_v1.md#statement))—where the last recurrence row can carry arbitrary frequencies and coefficient sizes at zero height penalty ([C710](../claims/Yin_C_A0710_v1.md#decision-reviewed-abelian-functions))—together with companion-matrix exponential root-weight equality ([C721](../claims/Yin_C_A0721_v1.md#decision-reviewed-root-weights)–[C723](../claims/Yin_C_A0723_v1.md#decision-reviewed-second-approximation)) and common-supremum joint tracial limits ([C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits), [C727](../claims/Yin_C_A0727_v1.md#decision-reviewed-common-supremum), [C729](../claims/Yin_C_A0729_v1.md#decision-reviewed-minimax)) to prove from single-copy $D(G)$ alone (with no $D(G^2)$ or $D(G*_A G)$ premise) that rational-filtration equality holds across every abelian subgroup $A\le G$ with arbitrary torsion ([C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion)), every conjugation-stable coefficient field $K\subseteq\mathbb C$ ([C725](../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field)), and every subgroup $H\le G$ with $H/(H\cap S(G))$ amenable and $H\cap S(G)$ virtually abelian ([C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel)).

## Central Obstruction and Key Open Points

The only local subgroup class not yet closed from single-copy $D(G)$ alone is a nonabelian **locally** virtually abelian subgroup contained entirely inside the sofic radical $S(G)$ (whereas under universal individual determinant class on all groups, directed-union continuity [C734](../claims/Yin_C_A0734_v1.md#decision-reviewed-directed-unions) covers locally virtually abelian subgroups as well).
Without a concrete target group in `A0005`, `A0007`, or `A0008` whose sofic radical contains such a nonabelian locally virtually abelian subgroup, abstract directed-union refinements enter diminishing returns.

## Next Discriminating Step and Decision Conditions

Keep this root route paused with no subroutes while active height work concentrates in [Yin_S_A0041](Yin_S_A0041.md#route) and [Yin_S_A0042](Yin_S_A0042.md#route).
Reopen only when a concrete candidate group presents a nonabelian locally virtually abelian edge or subgroup inside $S(G)$.

## Evidence Pointers

- Single-group $D(G)$ abelian and sofic-radical-amenable filtration equality chain: [C676](../claims/Yin_C_A0676_v1.md#statement), [C710](../claims/Yin_C_A0710_v1.md#decision-reviewed-abelian-functions)–[C718](../claims/Yin_C_A0718_v1.md#decision-reviewed-finite-components), [C721](../claims/Yin_C_A0721_v1.md#decision-reviewed-root-weights)–[C729](../claims/Yin_C_A0729_v1.md#decision-reviewed-minimax) ([R675](../audits/reviews/Yin_R_A0675_v1.md#finding), [R679](../audits/reviews/Yin_R_A0679_v1.md#finding)), and [D132](../drafts/Yin_D_A0132.md#comparing-the-filtrations-on-finite-sets).
