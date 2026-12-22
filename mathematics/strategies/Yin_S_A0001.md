---
author: Yin
---
# Finite extensions through analytic crossed products

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer the complex-coefficient conjecture from a normal finite-index subgroup to its torsion-free overgroup under explicit sufficient hypotheses. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Retain the completed two-way finite-index transfer of complete deletion and compare crossed-product rational norm equations with subgroup regularity. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Compare projective-class lifting and finite-subgroup induction for finite overgroups of groups acting on trees, including groups with bounded torsion. |

## Route

| Field | Value |
| --- | --- |
| parent | [Graph-of-groups permanence, cyclic amalgamation, and scaling HNN localization](Yin_S_A0002.md#route) |
| disposition | paused |
| priority | Paused under parent Yin_S_A0002 (with no subroutes) after Yin_S_A0103 (C1167 and C1177) established sharp rank denominators on CAT(0) square-complex actions (including the Kropholler–Vankov branching prime two) and virtually compact special twists while non-commensurated two-tree stabilizer intersections (D83) stalled; the residual factor-of-three cyclic three-tree lifting test (D88) is tracked in Yin_S_A0036, and this route reopens only for a concrete prime-index norm candidate outside Linnell's class $\mathcal C$ or a finite-subcomplex criterion resolving D83. |

<a id="current-allocation"></a>
<a id="mechanism-and-missing-bridge"></a>
<a id="localization-at-many-free-subgroups"></a>
## Breakthrough Target and Mechanism

This substrategy of [Yin_S_A0002](Yin_S_A0002.md#route) transfers integer or bounded-denominator matrix ranks across finite-index extensions $H\le G$ ($[G:H]<\infty$) via analytic division-ring crossed products, simultaneous formal vertex localizations, and commensurated tree actions.
For index two ($A=D\oplus Dt$ over a subgroup division ring $D=D_{\mathbb C}(H)$), the restriction character $\chi_H([M])=\dim_D M$ satisfies $\chi_H([\operatorname{coker}T_A])=2\dim_{\mathcal N(G)}\operatorname{coker}T$, making division of $A$, $K_0$-surjectivity from $K_0(\mathbb C)$, and absence of a rational norm solution $\alpha(b)b=h$ equivalent ([L3](../ledger/Yin_L_A0003_v1.md#complete-norm-criterion-and-the-half-rank-witness)).
In general prime index, universal finite-extension permanence is equivalent to excluding $x^p=h$ in $D_H$ for every prime $p$ and infinite-order central $h\in H$ with torsion-free $H/\langle h\rangle$, while two-way finite-index transfer of complete deletion (`A0003`) holds unconditionally ([L73](../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer)).
On tree and multi-tree actions, attaching inducing free subgroups to simple torsion modules and localizing across double cosets of commensurable supports ([C655](../claims/Yin_C_A0655_v1.md#decision-reviewed-simple-restrictions), [C656](../claims/Yin_C_A0656_v1.md#which-double-cosets-can-contribute), [C657](../claims/Yin_C_A0657_v1.md#decision-reviewed-graph-extensions)) establishes sharp rank denominators on finite overgroups of single trees of virtually free groups ([C665](../claims/Yin_C_A0665_v1.md#decision-reviewed-commensurator-heart), [C671](../claims/Yin_C_A0671_v1.md#decision-reviewed-nonabelian-condition)), componentwise two-tree actions with bounded finite pair stabilizers including factor exchange ([C439](../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange), [C670](../claims/Yin_C_A0670_v1.md#decision-reviewed-finite-extensions-of-two-tree-actions)), and chains of trees whose intermediate vertex-stabilizer classes are preserved up to commensurability ([C689](../claims/Yin_C_A0689_v1.md#decision-reviewed-commensurability-chains)).

## Central Obstruction and Key Open Points

Projectives over a finite division-ring crossed product are not automatically induced from finite subgroups of $G$, and the $G$-theory surjectivity premise in [KLS17](../audits/literature/KLS17/Yin_U001.md#why-condition-3-has-not-been-cleared) cannot be assumed without cocycle verification.
Two-coset tensor and trace-norm bounds ([C36 v4](../claims/Yin_C_A0036_v4.md#decision-reviewed-two-coset-tensors), [C400](../claims/Yin_C_A0400_v1.md#decision-reviewed-controlled-trace)) exclude fixed-support scalar witnesses without ruling out general homogeneous involutions in $L^0(\mathcal N(G))$ outside Linnell's class $\mathcal C$.
On products of trees, three concrete gaps survive: comparing conjugate trees when a free support $L$ acts with nontrivial vertex and edge stabilizers on the conjugate tree ([D83](../drafts/Yin_D_A0083.md#the-intended-application-to-two-classes)), removing the residual prime factor $3$ when a finite extension transitively permutes three tree factors cyclically ([D88](../drafts/Yin_D_A0088.md#a-prime-cyclic-permutation-and-compatible-matrices)), and lifting projective classes when only triple stabilizers rather than pair stabilizers are finite.

## Next Discriminating Step and Decision Conditions

Keep this route paused under [Yin_S_A0002](Yin_S_A0002.md#route) (with no subroutes) while active graph-of-groups work in `Yin_S_A0002` concentrates on Chiodo's finite benign-edge tower ([Yin_S_A0014](Yin_S_A0014.md#route)) and edge-coset Gram comparisons ([C1131](../claims/Yin_C_A1131_v1.md#decision-reviewed-coset-comparison)), and while the residual factor-of-three cyclic three-tree denominator test ([D88](../drafts/Yin_D_A0088.md#removing-outer-fractions-from-a-middle-vertex-ring)) is tracked in [Yin_S_A0036](Yin_S_A0036.md#route) alongside [Yin_S_A0103](Yin_S_A0103.md#route).
Reopen only if a finite-subcomplex or commensurator criterion resolves off-diagonal trace cancellation for nonabelian free supports acting with nontrivial vertex and edge stabilizers on a conjugate tree ([D83](../drafts/Yin_D_A0083.md#the-intended-application-to-two-classes)), or if a concrete prime-index extension outside Linnell's class $\mathcal C$ passes the abelianized norm screen of [C36 v1](../claims/Yin_C_A0036_v1.md#an-abelianized-norm-obstruction-and-the-limit-of-integer-valuations) and admits an executable test for $x^p=h$ in $D_H$.

## Evidence Pointers

- Crossed-product criteria and $K_0$-interface: [L3](../ledger/Yin_L_A0003_v1.md#division-and-rational-closure-comparison), [L73](../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer), [C36 v2](../claims/Yin_C_A0036_v2.md#decision-reviewed-central-roots-and-intersections) ([R67 v2](../audits/reviews/Yin_R_A0067_v2.md#whole-finding)), [C36 v4](../claims/Yin_C_A0036_v4.md#decision-reviewed-two-coset-tensors), [C400](../claims/Yin_C_A0400_v1.md#decision-reviewed-controlled-trace), and [KLS17-U001](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis).
- Simultaneous tree localizations and arithmetic tree-exchange closures: [C407](../claims/Yin_C_A0407_v1.md#decision-reviewed-simultaneous-localization), [C410](../claims/Yin_C_A0410_v1.md#decision-reviewed-tree-exchange-family), [C424](../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization), [C433](../claims/Yin_C_A0433_v1.md#decision-reviewed-virtual-tree-quotients), [C439](../claims/Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) ([R381](../audits/reviews/Yin_R_A0381_v1.md#tree-exchange)), [C440](../claims/Yin_C_A0440_v1.md#decision-reviewed-commensurated-vertex), and [C441](../claims/Yin_C_A0441_v1.md#decision-reviewed-tree-geometry).
- Nonnormal overgroups, commensurability chains, and amenable edges on torsion-free nonsofic products: [C655](../claims/Yin_C_A0655_v1.md#decision-reviewed-simple-restrictions), [C656](../claims/Yin_C_A0656_v1.md#which-double-cosets-can-contribute), [C657](../claims/Yin_C_A0657_v1.md#decision-reviewed-graph-extensions) ([R607](../audits/reviews/Yin_R_A0607_v1.md#finding)), [C665](../claims/Yin_C_A0665_v1.md#decision-reviewed-commensurator-heart), [C668](../claims/Yin_C_A0668_v1.md#decision-reviewed-tree-matching)–[C671](../claims/Yin_C_A0671_v1.md#decision-reviewed-nonabelian-condition), [C689](../claims/Yin_C_A0689_v1.md#decision-reviewed-commensurability-chains), [C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel), [D83](../drafts/Yin_D_A0083.md#the-intended-application-to-two-classes), and [D88](../drafts/Yin_D_A0088.md#a-prime-cyclic-permutation-and-compatible-matrices).
