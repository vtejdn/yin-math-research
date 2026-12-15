---
author: Yin
---

# Direct-power determinant permanence, p-adic completed rational evaluations, and same-group modular stable finiteness

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0008_v1](../tasks/Yin_T_A0008_v1.md#contract) | Settle direct-product permanence \(D(G)\Longleftrightarrow D^\infty(G)\) and single-group modular stable finiteness and \(p\)-adic rational evaluation faithfulness (Branch 1 of the intrinsic characterization contract). |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Determine whether the integral determinant bound on a single group \(G\) transfers to all finite direct powers \(G^b\) and mixed direct products, and characterize injectivity of the \(p\)-adic-to-analytic rational evaluation homomorphism. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Test whether integral rank and determinant bounds on a torsion-free group persist on finite direct powers and force positive-characteristic matrix stable finiteness on \(G\) itself. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Decide direct-power determinant and rank stability on finitely presented torsion-free groups where positive-characteristic one-sided inverse lifts would obstruct direct-power closure. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Unified route for single-group versus direct-power determinant permanence, p-adic completed rational evaluations, and same-group modular stable finiteness; test finitary linear actions in the witness characteristic and single-copy Witt-carry defect elimination. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0017](Yin_S_A0017.md#route) | Absorbs same-group modular direct-finiteness Schur elimination (C464, C469, C473, and C474) and rational determinant-majorant separation (C466). |
| predecessor | [Yin_S_A0025](Yin_S_A0025.md#comparing-the-two-evaluations) | Carries the \(p\)-adic completed rational evaluation homomorphism, modular inverse error powers, and radical character bounds separated from multi-prime circuit compression. |
| predecessor | [Yin_S_A0032](Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question) | Carries the unfinished direct-power and mixed-product determinant and rank permanence questions after completion of the finitely presented nonsofic separation in C590. |

## Current question and mechanism

Three previously separate investigations reduce to one shared algebraic-analytic problem on a discrete group \(G\):

1. **Single-group versus direct-power determinant bound (\(D(G)\stackrel{?}{\Longrightarrow}D(G^b)\)) and modular stable finiteness.**
   By [C473](../claims/Yin_C_A0473_v1.md#decision-reviewed-coset-coefficients) and [C591 v2](../claims/Yin_C_A0591_v2.md#statement), if \(G\) satisfies Lück's integral determinant bound \(\mathcal P_{G^b}(X)\ge 0\) on **all finite direct powers** \(G^b\) (\(b\ge 1\)), then \(\mathbb F_p G\) is stably finite for every prime \(p\) (no matrices \(A_0,B_0\in M_r(\mathbb ZG)\) can satisfy \(A_0 B_0\equiv I_r\not\equiv B_0 A_0\pmod p\)).
   Conversely, any group satisfying \(D(G)\) on a single copy while failing matrix stable finiteness over some \(\mathbb F_p\) would refute direct-power permanence of \(D(-)\).
   On \(G\) itself without passing to \(G^b\), the block Schur elimination of [C474](../claims/Yin_C_A0474_v1.md#decision-reviewed-schur-realization) and [C591 v2](../claims/Yin_C_A0591_v2.md#a-bound-for-one-group) bounds the extra nullity of a weakly invertible lift and forces \(\det_{\mathcal N(G)}(h)\ge p\) for every affiliated-invertible \(h\in\mathbb ZG\) whose mod-\(p\) reduction lies in the two-sided defect ideal \(\mathcal I=(I_r-B_0 A_0)\triangleleft\mathbb F_p G\).
2. **Injectivity of the \(p\)-adic completed rational evaluation homomorphism.**
   Let \(\mathcal E_p(G)\) be the closure of \(\mathbb ZG\) inside the \(p\)-adic completion \(\widehat{\mathbb ZG}_{(p)}=\varprojlim_m(\mathbb Z/p^m\mathbb Z)G\) under matrix inversions whose mod-\(p\) reduction is invertible.
   Under \(D(G)\), [C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) constructs a surjective homomorphism \(\mathrm{ev}_p:\mathcal E_p(G)\rightarrow\mathrm{ev}_\infty(\mathcal E_p(G))\subseteq U_G\), and [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) proves that \(\mathrm{ev}_p\) is injective at **every** prime \(p\) whenever \(D(G^b)\) holds for all \(b\ge 1\) (including groups with arbitrary torsion, discharging condition (3) of [C582](../claims/Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) in [Yin_S_A0013](Yin_S_A0013.md#rational-coefficients-and-subgroup-cosets)).
   If \(\mathrm{ev}_p\) failed injectivity at finite precision on some group satisfying \(D(G)\), some finite power \(G^b\) would already violate \(D(G^b)\).

## Verified inputs and current obstructions

- **Modular inverse error powers and Witt-carry growth:**
  For a lifted one-sided inverse \(A U_0\equiv I_k\pmod p\) with defect \(R_1=p^{-1}(I_k-A U_0)\), the powers of the forward error cannot stay inside any virtually cyclic ([C581](../claims/Yin_C_A0581_v1.md#reduction-modulo-an-integer)) or virtually nilpotent ([C583](../claims/Yin_C_A0583_v1.md#decision-reviewed-coset-equations)) subgroup, and at least one coset support count in [C584](../claims/Yin_C_A0584_v1.md#one-sided-inverses-at-increasing-precision) grows linearly with precision \(m\), corresponding to the super-carry regime \(\|R_1\|_{\ell^1}\ge 1\) in the dual-weight Witt filtration of [L109](../ledger/Yin_L_A0109_v1.md#dual-weight-witt-vector-carry-filtration-for-p-adic-modular-inverses).
  On a single group \(G\), [C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) restricts any two-term residue in \(\ker\mathrm{ev}_p\) to \(p=2\) with relative order two.
- **Radical structure and single-copy sufficiency classes:**
  Any nonzero element of \(\ker\mathrm{ev}_p\) with nonzero mod-\(p\) residue must have at least two support elements in each occupied fiber over \(G/R_{\mathrm{sof}}(G)\) ([C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations)), and restriction to \(R_{\mathrm{sof}}(G)\) retains \(D(-)\) ([C604](../claims/Yin_C_A0604_v1.md#decision-reviewed-higher-precision)).
  Character and commutator bounds handle finite conjugacy classes ([C592](../claims/Yin_C_A0592_v1.md#decision-reviewed-finite-orbits)), nonnormal finite subgroups of locally finite normal subgroups ([C594](../claims/Yin_C_A0594_v1.md#decision-reviewed-arbitrary-action), [C595](../claims/Yin_C_A0595_v1.md#decision-reviewed-finite-lattices)), two Prüfer factors ([C597](../claims/Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier)), perfect locally finite subgroups via twisted traces ([C600](../claims/Yin_C_A0600_v1.md#decision-reviewed-diagonal-products), [C601](../claims/Yin_C_A0601_v1.md#decision-reviewed-twisted-traces)), slow-growth involutions ([C614](../claims/Yin_C_A0614_v1.md#the-two-projections-for-an-involution)), solvable-quotient separation ([C612](../claims/Yin_C_A0612_v1.md#decision-reviewed-one-copy-lattices)), large abelian-section commutator images ([C615](../claims/Yin_C_A0615_v1.md#decision-reviewed-commutator-images)), and finitary permutation or prime-to-\(p\) linear actions ([C618](../claims/Yin_C_A0618_v1.md#decision-reviewed-finitary-traces), [C619](../claims/Yin_C_A0619_v1.md#decision-reviewed-finitary-permutation-quotients)).
- **Remaining barriers:**
  1. For a prescribed support envelope, [C603](../claims/Yin_C_A0603_v1.md#decision-reviewed-computable-rank-gap) and [C606](../claims/Yin_C_A0606_v1.md#decision-reviewed-sharp-completed-tests) reduce testing to a single computable power \(G^b\), but unbounded word-length products in [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) have no uniform power exponent \(b\), and unrestricted integer families on two Prüfer groups outside \(\mathcal E_p(G)\) evade character-fiber sums.
  2. When \(R_{\mathrm{sof}}(G)\) acts only by **finitary linear transformations in characteristic \(p\) itself**, normalizing the vector-permutation trace introduces powers of \(p\) in denominators that spoil \(p\)-adic integrality ([C619](../claims/Yin_C_A0619_v1.md#decision-reviewed-finitary-permutation-quotients)).

## Next step and decision conditions

1. **Characteristic-\(p\) finitary linear radical test (proof vs counterexample gate):**
   Test a locally finite group \(R\) admitting a faithful finitary linear representation over \(\mathbb F_p\) (such as \(\operatorname{SL}_\infty(\mathbb F_p)\) or an infinite-dimensional transvection group embedded as the sofic radical of a finitely generated group) to determine whether single-copy \(D(G)\) forces \(\ker\mathrm{ev}_p=0\) via polynomial invariants of unipotent blocks, or whether a pair \((G_1,G_2)\) of \(D\)-positive groups can violate \(D(G_1\times G_2)\) (compare the free-product permanence probe in [Yin_S_A0034](Yin_S_A0034.md#route)).
2. **Order-two residue exclusion on a single group:**
   Resolve the surviving two-term residue case at \(p=2\) with relative order two in [C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) using only single-group determinant inequalities on \(G\).
3. **Internal conjugate replacement for external coordinates:**
   Test whether the independent direct-power coordinates in [C473](../claims/Yin_C_A0473_v1.md#decision-reviewed-coset-coefficients) and [C600](../claims/Yin_C_A0600_v1.md#decision-reviewed-diagonal-products) can be simulated inside a single non-abelian group \(G\) by HNN or wreath-like internal conjugates on non-commuting supports.
