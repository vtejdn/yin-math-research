---
author: Yin
---
# Kaplansky's zero-divisor conjecture over the complex numbers for torsion-free amenable groups

## Contract

### Original question restricted to torsion-free amenable groups

Let \(G\) range over all torsion-free amenable discrete groups, and let \(\mathbb C[G]\) denote the complex group algebra of finitely supported complex functions on \(G\) under convolution.
Determine whether every torsion-free amenable discrete group \(G\) satisfies
\[
 \forall \alpha,\beta\in\mathbb C[G],\qquad
 \alpha\beta=0\ \Longrightarrow\ \alpha=0\ \text{or}\ \beta=0.
\]
Equivalently, determine whether \(\mathbb C[G]\) is a domain for every torsion-free amenable discrete group \(G\).

### Reduction to finitely generated groups and scope exclusions

Every subgroup of an amenable discrete group is amenable.
For any proposed nonzero pair \(\alpha,\beta\in\mathbb C[G]\) with \(\alpha\beta=0\), the subgroup \(H:=\langle\operatorname{supp}(\alpha)\cup\operatorname{supp}(\beta)\rangle\le G\) is a finitely generated torsion-free amenable group, and \(\mathbb C[H]\subseteq\mathbb C[G]\) preserves both nonvanishing and \(\alpha\beta=0\).
It therefore suffices to resolve the conjecture for finitely generated torsion-free amenable groups.

Non-amenable torsion-free groups (covered in the broader historical version [Yin_T_A0002_v1](Yin_T_A0002_v1.md#contract), where positive-characteristic hyperbolic zero-divisor families such as [MD26/Yin_U001](../audits/literature/MD26/Yin_U001.md#md26-u001) reside) are excluded from this revised contract.

### Completion criteria

Either prove that \(\mathbb C[G]\) has no nonzero zero divisors for every torsion-free amenable discrete group \(G\), or exhibit a torsion-free amenable group \(G\) and two nonzero finite sums \(\alpha,\beta\in\mathbb C[G]\) satisfying \(\alpha\beta=0\) (verifying torsion-freeness, amenability, nonvanishing of both factors, and the exact zero product).
Completion requires a full proof or counterexample chain with no unresolved mathematical dependencies, together with an independent full-chain review covering this exact contract.

## Exact equivalence with amenable strong Atiyah and starting baseline

1. **Equivalence with the complex strong Atiyah conjecture on torsion-free amenable groups.**
   By Tamari's theorem, whenever \(G\) is amenable and \(\mathbb C[G]\) is a domain, \(\mathbb C[G]\) satisfies the left and right Ore conditions, so its classical Ore skew field of fractions \(\operatorname{Frac}(\mathbb C[G])\) coincides with the affiliated division closure \(D_G=\operatorname{Div}_{L^0(\mathcal N(G))}(\mathbb C[G])\) ([Yin_L_A0001_v1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface), [Lin06/Yin_U001](../audits/literature/Lin06/Yin_U001.md#lin06-u001)).
   Consequently, on the class of torsion-free amenable discrete groups, this Task is **strictly equivalent** to the complex-coefficient strong Atiyah conjecture ([Yin_T_A0001](Yin_T_A0001_v1.md#contract) restricted to amenable groups), and a positive resolution automatically establishes complete deletion of the local commutation condition ([Yin_T_A0003](Yin_T_A0003_v3.md#contract)) throughout the torsion-free amenable class ([C133](../claims/Yin_C_A0133_v1.md#statement), [C161](../claims/Yin_C_A0161_v1.md#statement)).
2. **Established elementary amenable and residual baselines.**
   The conjecture is already proved for all torsion-free elementary amenable groups ([KLM88](../audits/literature/KLM88/readme.md#yin), Theorem 1.4; [Lin93/Yin_U001](../audits/literature/Lin93/Yin_U001.md#lin93-u001)) and for torsion-free groups that are residually torsion-free elementary amenable ([Sch00/Yin_U001](../audits/literature/Sch00/Yin_U001.md#sch00-u001); [JZ19/Yin_U001](../audits/literature/JZ19/Yin_U001.md#jz19-u001), Corollary 1.2(1)).
   Moreover, every amenable group is sofic and satisfies both Lück's integral determinant bound \(\mathcal P_G(B)\ge 0\) ([ES05/Yin_U001](../audits/literature/ES05/Yin_U001.md#es05-u001)) and Baum--Connes \(C^*\)-assembly surjectivity ([HK97/Yin_U001](../audits/literature/HK97/Yin_U001.md#hk97-u001)).
   The active open frontier therefore lies on non-elementary torsion-free amenable groups outside those residual classes, pursued via triple-commutator normality, locally bounded nilpotence-index windows, and \(C^*\)-assembly pinching ([Yin_S_A0010](../strategies/Yin_S_A0010.md)) together with polynomial-action extension permanence ([Yin_S_A0015](../strategies/Yin_S_A0015.md)).

## Current decision

[Selected decision](#decision-amenable-scope)

## Lifecycle and completion

### Decision amenable-scope

| Field | Value |
| --- | --- |
| date | 2026-12-13T15:43 |
| status | active |
| authority | Yin explicitly instructed restricting Task A0002 to torsion-free amenable groups. |
| reason | On torsion-free amenable groups, absence of complex scalar zero divisors is strictly equivalent by Ore localization to the complex strong Atiyah conjecture, isolating the non-elementary amenable frontier from non-amenable hyperbolic zero-divisor constructions. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Absence of nonzero zero divisors in the complex group algebra of every torsion-free amenable discrete group. |
| support | [Earlier general torsion-free contract](Yin_T_A0002_v1.md#decision-initial) | Historical broader torsion-free formulation retained for non-amenable comparisons. |
