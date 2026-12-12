---
author: Yin
---

# Countable subgroups in the amenable assembly comparison

## Scope of the correction

On 2026-12-12 the independent reader of [C394](../claims/Yin_C_A0394_v1.md#statement) for Yin identified an unnecessary assertion in the first sentence of the [amenable proof in L94 v1](Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness).
The main research agent for Yin checked the correction and its uses for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0002](../tasks/Yin_T_A0002_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
This note does not claim independent review of L94.

For a finite matrix over \(C^*_r(G)\), choose a sequence of group-ring matrix approximations converging in norm.
The union of all their finite supports generates a **countable** subgroup \(G_0\).
The inclusion into \(C^*_r(G)\) is isometric, since the restricted left regular action is the direct sum of copies of the left regular action on the right cosets of \(G_0\), and it preserves the canonical trace.
The given matrix therefore belongs to \(M_n(C^*_r(G_0))\).
The parenthetical claim of finite generation in v1 is false.

Indeed, in the torsion-free abelian group \(G=\bigoplus_{j\ge1}\mathbb Z\) with basis \(g_j\), let \(x=\sum_{j\ge1}2^{-j}g_j\).
This converges in norm by absolute summability and has Fourier coefficient \(2^{-j}\) at every \(g_j\).
Every element of \(C^*_r(H)\) has zero Fourier coefficients off \(H\) by continuity.
No finitely generated subgroup contains this support, even though each partial sum has finitely generated support.
Even the idempotent with first row \((1,x)\) and zero second row supplies a counterexample.
For an orthogonal projection one can take the graph of \(x\), whose first column is \(\binom{1}{x}(1+x^*x)^{-1}\).
If the projection lay over \(C^*_r(H)\), the upper entry of this column would be invertible there by continuous functional calculus, and dividing the lower entry on the right by it would put \(x\) there.

Countability suffices for the [assembly input](../audits/literature/HK97/Yin_U001.md#amenable-assembly) and [integral trace on its image](../audits/literature/BCM04/Yin_U001.md#assembly-trace) used for torsion-free amenable \(G_0\).
The remainder of that reduction, including the comparison of projections within distance less than one, is unchanged.
The finitely generated subgroups used later for one finite approximant or a single group-ring element are legitimate.
The [consequences in L95](Yin_L_A0095_v1.md#f0003-f0004-amenable-boundaries-and-quasi-idempotent-barrier) use the resulting spectral conclusions.
[C394](../claims/Yin_C_A0394_v1.md#argument) applies assembly directly to a countable nilpotent group and uses the close-projection comparison.
Neither use requires the rejected assertion.
The semifir and inverse-layer discussions of v1 are separate.
