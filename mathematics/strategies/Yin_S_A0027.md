---
author: Yin
---

# Passing a group with torsion to a rational corner on a torsion-free group

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Transfer a divergent integral logarithm or a complexity-controlled loss from a group with torsion to a fixed-trace rational corner on a torsion-free group. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Determine the torsion-free transfer consequences of a rational projection of trace $1/2$, available whenever complex strong Atiyah fails. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Determine when individual determinant class on torsion-free groups suffices to transfer bounded-torsion algebraic rank lattices to complex coefficients. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused under Yin_S_A0024 (with no subroutes) at the property-FW and C540 kernel-character cover barrier after C529 corner reuse in C735 and C737; reopen only if a non-amenability-forcing derivation or deformed cocycle bypasses property FW. |
| parent | [Yin_S_A0024](Yin_S_A0024.md#route) |

## Mechanism

This substrategy of [Yin_S_A0024](Yin_S_A0024.md#route) transfers determinant-loss or rank-loss constructions from groups with torsion to rational corners inside \(L^0(\mathcal N(G))\) on torsion-free groups \(G\), interfacing with [Yin_S_A0036](Yin_S_A0036.md#route) on bounded-torsion rank lattices and operating conditionally on failure of complex strong Atiyah (`A0001`), which supplies the [rational half-trace projection of C491](../claims/Yin_C_A0491_v1.md#statement).
The [lamp-corner theorem C529](../claims/Yin_C_A0529_v1.md#decision-reviewed-lamp-corner) realizes restricted direct sums of locally finite groups together with site-permutation actions inside a rational corner so that every lamp unitary becomes rational over the quotient kernel once any lift of its label is removed, while [C531](../claims/Yin_C_A0531_v1.md#decision-reviewed-torsion-cycles) pulls the action back to a torsion-free group at trace cost \(1/4\) per lamp stage.
In downstream applications, the lamp-corner mechanism of [C529](../claims/Yin_C_A0529_v1.md#decision-reviewed-lamp-corner) has already been reused in [C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) to lower the conditional torsion-free layered-circuit threshold to \(O(n\log^2(2+n))\) and in [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent) to prove abelian-subgroup rank-closure descent using only torsion-free extensions.

## Property-FW barrier, pause reason, and reconsideration conditions

Extending torsion-free pullback beyond locally finite lamp bases to arbitrary finitely presented torsion groups—such as pulling back the polynomial-cost scalar Mahler-measure witnesses of [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests), which achieve size-\(1\) small-determinant accuracy on a stably finite group with exponent-\(4\) class-\(2\) finite subgroups while requiring growing matrix size on torsion-free groups—runs into a structural rigidity barrier.
Finite-support permutation cocycles and finitely many column perturbations force virtual torsion-freeness whenever the acting group has property FW and every torsion element is detected ([C531](../claims/Yin_C_A0531_v1.md#property-fw-and-torsion), [C536](../claims/Yin_C_A0536_v1.md#decision-reviewed-finite-orbits)).
Although infinite-site isomorphisms ([C532](../claims/Yin_C_A0532_v1.md#decision-reviewed-finite-site-lift)), infinitely many finite-rank row translations over free or finite-invariant-subspace actors ([C535](../claims/Yin_C_A0535_v1.md#decision-reviewed-row-translations)), and central-section pairings ([C537](../claims/Yin_C_A0537_v1.md#decision-reviewed-finite-kernels), [C538](../claims/Yin_C_A0538_v1.md#decision-reviewed-central-sections)) widen the graded trace construction to specialized central extensions lacking finite-index torsion-free subgroups, augmentation-ideal \(\ell^2\)- or \(\mathbb F_p\)-derivations \(g\mapsto g-1\) fail to admit nonzero corners with the required Fourier supports whenever an infinite subgroup has relative property (T) ([C533](../claims/Yin_C_A0533_v1.md#decision-reviewed-relative-rigidity)), and the [kernel-character comparison C540](../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) rules out the prescribed covers on finite quotients independently of any Atiyah hypothesis even at fixed positive corner trace.

This route is therefore paused with no subroutes: its established result is the locally finite lamp-corner and central-section transfer ([C529](../claims/Yin_C_A0529_v1.md#decision-reviewed-lamp-corner), [C531](../claims/Yin_C_A0531_v1.md#decision-reviewed-torsion-cycles), [C538](../claims/Yin_C_A0538_v1.md#decision-reviewed-central-sections), reused in [C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) and [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent)), its unfinished obligation is pulling back general property-FW or Kazhdan torsion witnesses (including scalar [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) models) to fixed-size torsion-free corners, and further permutation-cover tweaks face diminishing returns against property FW and [C540](../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters).
Reconsider and reopen this route only if a non-amenability-forcing derivation or deformed cocycle bypasses property FW and the [C540](../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) kernel-character obstruction.
