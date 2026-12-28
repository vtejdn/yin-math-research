---
author: Yin
---
# Descent over index-two subgroups of torsion-free amenable groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0002_v2](../tasks/Yin_T_A0002_v2.md#contract) | Exclude zero divisors in index-two extensions when the subgroup has a division ring. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | In this setting the same crossed product controls all complex matrix ranks. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Return the allocation to the two finite supports in S10. The wreath test has a torsion-free elementary amenable quotient with known kernel ranks. A single reflection descent leaves the iteration problem open. |
| parent | [Yin_S_A0010](Yin_S_A0010.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0010](Yin_S_A0010.md#route) | Use the crossed product to locate the obstruction when a zero divisor lies over a known division ring. |
| feedback | [L173 v3](../ledger/Yin_L_A0173_v3.md#the-projection-onto-the-top-group) | The top projection settles the locally indicable input case of the benchmark for the whole group. |

## Breakthrough Target and Mechanism

For \(N\triangleleft H\) of index two and \(D_{\mathbb C}(N)\) a division ring, [C2169 v2](../claims/Yin_C_A2169_v2.md#statement) tests whether \((tv)^2=1\) for \(t\in H\setminus N\) and \(v\in D_{\mathbb C}(N)^\times\).
An invariant height gives a character of \(H\) and an odd value on \(t^2\) rules out a solution.
An anti-invariant height gives a quotient onto the infinite dihedral group.
The [right ideal argument](../ledger/Yin_L_A0173_v3.md#how-far-the-anti-invariant-height-descends) then transfers any failure to one of the two generating reflection preimages regardless of the initial Laurent denominator degree.

## Central Obstruction and Key Open Points

A reflection preimage may have no further usable height on its index-two subgroup.
Even when such heights exist, transfer gives no descending bound on the complexity of a finite witness.
The denominator examples of [C36 v3](../claims/Yin_C_A0036_v3.md#comparison-and-limits) explain why a proof of such a bound would have to use the simultaneous hypotheses.
For \(P\wr((\mathcal B\times\mathcal B)\rtimes_\chi P)\) with locally indicable \(\mathcal B\) the [rank transfer through \(P\)](../ledger/Yin_L_A0173_v3.md#the-projection-onto-the-top-group) covers both intermediate steps by restriction.
No choice of an external example is needed for this implication.

## Next Discriminating Step and Decision Conditions

The pause covers this route and it has no children.
Resume for a concrete decreasing invariant under the reflection transfer or a new way to exclude the norm equation in the absence of such a height.
Test any proposed benchmark first for an elementary amenable quotient with integral ranks on the preimages of its finite subgroups by [C1175](../claims/Yin_C_A1175_v1.md#statement).
A bound must survive clearing denominators in the smaller subgroup before it can support induction.

## Evidence Pointers

- [C2169 v2](../claims/Yin_C_A2169_v2.md#decision-reviewed-tamari-ore-dichotomy) and [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2169-v2-finding) give the crossed product criterion and the index-four subgroup of the benchmark.
- [C36 v3](../claims/Yin_C_A0036_v3.md#the-right-ideal-and-the-exponent-of-the-conjugate) gives the conjugation argument used in [L173 v3](../ledger/Yin_L_A0173_v3.md#how-far-the-anti-invariant-height-descends).
- [C1098](../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) and [C2168 v2](../claims/Yin_C_A2168_v2.md#decision-reviewed-dpp-covolume) constrain denominator spectra and determinant size.
