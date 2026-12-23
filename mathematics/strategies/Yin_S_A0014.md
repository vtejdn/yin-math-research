---
author: Yin
---
# Edge-filtration descent across Higman–Chiodo HNN towers for universal finitely presented torsion-free groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test whether a tower of amalgams and HNN extensions from free groups builds Chiodo's universal finitely presented torsion-free group \(U\), localizing any first loss of integrality to an edge. |

## Route

| Field | Value |
| --- | --- |
| parent | [Graph-of-groups permanence, cyclic amalgamation, and scaling HNN localization](Yin_S_A0002.md#route) |
| disposition | refuted |
| priority | The fixed subgroup in C1359 v2 excludes the proposed tower, even with arbitrary edge groups. No search for its first bad edge remains. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0030](Yin_S_A0030.md#route) | C561 establishes the outer equality of rank groups for \(U\le V(U)\). Its input still includes the whole question about \(U\). |
| feedback | [Yin_S_A0051](Yin_S_A0051.md#route) | Completed symmetric ascending-HNN two-window bounds and reduced graph laws (C836, C838, and C839) together with boundary-free Chebyshev GNS ball vacuum recovery (L110 v6 Proposition 3). |
| feedback | [Yin_S_A0069](Yin_S_A0069.md#route) | Tests singular-inverse kernel transport and relation-Jacobian factorization across $R_{\mathbb CG}$ (L127) under open milestone `(N2)`. |
| feedback | [Yin_S_A0052](Yin_S_A0052.md#route) | Supplies KVV upper-triangular cotangent and $\mathcal B(\ell^2(G))/\mathcal F(\ell^2(G))$ Fox–Sylvester comparisons (C841–C843 and L163 Proposition 2) across HNN conjugacy relations. |

## Breakthrough Target and Mechanism

The assertion under test was that \(U\) can be built from finitely generated free groups by a finite tower of amalgams and HNN extensions over finitely generated benign subgroups.
This was the premise of the second proposed test in [L163](../ledger/Yin_L_A0163_v1.md#refined-axioms-milestones-and-touchstones).
The intended argument would start with integral ranks at the base, apply edge descent at each stage and test the first unresolved pair by the coset comparisons in [C1131](../claims/Yin_C_A1131_v1.md#decision-reviewed-coset-comparison).
The equality for the outer embedding in [C561](../claims/Yin_C_A0561_v1.md#the-subgroup-filtrations) does not give such a base.

## Central Obstruction and Key Open Points

[C1359 v2](../claims/Yin_C_A1359_v2.md#what-changes-in-the-universal-embedding) refutes the assertion independently of how one chooses the tower.
Universality places the nontrivial finitely presented torsion-free group \(P_0\) inside \(U\).
Every homomorphism from \(P_0\) to a group constructed by the proposed operations is trivial, even with the much larger starting class and closure operations in [the target definition](../claims/Yin_C_A1359_v2.md#target-groups).
In particular no such target can contain \(U\).

There is also a direct check on the specific construction.
[Chiodo, Theorem 3.9](../audits/literature/Chi14/readme.md#yin) forms a recursive free product before embedding it in a finitely presented group.
One factor is already isomorphic to \(U\).
Inclusions in both directions give equality of the matrix rank groups.
The initial rank question survives even if all the subsequent embeddings preserve the rank group.

## Next Discriminating Step and Decision Conditions

Retire the search for a first edge in this tower.
A successor would need a source of integrality for groups outside the target class, or a mechanism bypassing the rank hypothesis on the recursive input.
General edge comparison and relation-Jacobian tests on independently specified groups remain available in [S2](Yin_S_A0002.md#route) and [S69](Yin_S_A0069.md#route).
The obstruction supplies no nonintegral rank.

## Evidence Pointers

The [adopted argument](../claims/Yin_C_A1359_v2.md#decision-reviewed-local-development) and its [independent review](../audits/reviews/Yin_R_A1315_v1.md#finding) cover the target operations and the two embeddings.
For the original tests see [C413](../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit), [C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) and the separate embedding in [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding).
