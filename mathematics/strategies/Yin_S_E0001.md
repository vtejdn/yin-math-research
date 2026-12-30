---
author: Yin
---
# Multi-copy Hopf-Hadamard resolvent box renormalization and cross-scale phase-cancelling Freiman dispersion

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_E0002_v1](../tasks/Yin_T_E0002_v1.md#contract) | The comparison on S4 completed E0002 under criterion 2(b) and settled the test using unweighted absolute boxes. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | The positive route for signed trinomials and four-dimensional reflection pencils remains paused pending renewed assignment and a signed or rank-sensitive estimate outside E6. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | No current allocation after completion of E0002. Reconsider the signed variation test under the conditions below. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Lifts single-scale L169 and C2167 v2 resolvent conductance and bilinear $\ell^1$ polarization to multi-scale Hopf-Hadamard tensor boxes after C2170 v2 refuted single-scale differential inequalities on signed torsion-free wreath pencils. |
| feedback | [Yin_S_A0110](Yin_S_A0110.md#route) | Replaces single-parameter $G$-only variational evaluation of $M(c)$ by basis-locked multi-copy diagonal comultiplication $D_0^{(q)}$ across dyadically separated good scales, preventing free-subordination collapse. |
| feedback | [Yin_S_A0099](Yin_S_A0099.md#route) | Couples C935(3) torsion-free regular Kneser support growth and C2166 v2 Hopf-square three-web differences directly to positive multi-scale resolvent densities rather than static zero-divisor projections. |
| feedback | [Yin_S_A0111](Yin_S_A0111.md#route) | Transfers multi-copy diagonal tensor separation beyond C2277's bounded-order non-regular trace barrier by anchoring cross-scale correlators in the exact $\tau$-orthonormal monomial basis $\mathcal{B}_0$ of [Yin_T_E0002_v1](../tasks/Yin_T_E0002_v1.md#contract) ($\mathcal{B}_0=G$ in the untwisted group-ring case). |

## Breakthrough Target and Mechanism

For \(\psi(s)=\tau(1+e^sD)^{-1}\), take the levels \(\psi(s_k)=2^{-k}\) for all sufficiently large \(k\) and put \(\Delta_k=s_{k+1}-s_k\).
The target is to bound \(\sum_k 2^{-k}\Delta_k\) on projectively torsion-free lattices, starting with the signed trinomials in [C2154](../claims/Yin_C_A2154_v1.md#decision-reviewed-path-count) and the four-dimensional signed reflection pencils of [C2151](../claims/Yin_C_A2151_v1.md#decision-reviewed-reflection-walks).
This would also test the higher tensor powers of the basis diagonal in [E0001](../tasks/Yin_T_E0001_v1.md#contract).

For ordinary integral group rows use the notation of [E6](../claims/Yin_C_E0006_v1.md#rows-and-observations).
In a level interval of width at least \(2\log 2\) one can choose a good point \(t_k\) with \(-\psi'(t_k)/\psi(t_k)\le(\log2)/\Delta_k\) by integrating the logarithmic derivative.
The normalized scalar resolvents at such points \(t_j<t_k\) have inner product at most \(4\cdot2^{-(k-j)/2}\), since \(\tau(U_{t_j}U_{t_k})\le\psi(t_k)\) and each squared norm is at least half the corresponding trace.
The proposed observables are
\[
  \Gamma_{j,k}(b)=z_{t_j}(b)\otimes\overline{z_{t_k}(b)},\qquad
  W^{t_j,t_k}_{a,d}(b)=z_{t_j}(ab)\otimes\overline{z_{t_k}(db)} .
\]
The mixed cancellation estimate [E6 (2)](../claims/Yin_C_E0006_v1.md#regular-rows-and-the-structural-identities) holds without any torsion assumption.
A common scalar phase field cancels in \(\Gamma_{j,k}\).
In a signed trinomial, approximate cancellation among the three translates at a single scale still allows the relative phases to change across scales.

## Central Obstruction and Key Open Points

The missing estimate would charge this change of phase to a summable cost that controls \(\Delta_k\).
Almost orthogonality of scalar resolvents alone gives no such charge for the translated solution columns.
Qualitative support growth from [C935](../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) leaves the quantitative problem of how much mass escapes the peak.
Juškevičius–Šemetulskis on concentration and Breuillard–Green–Tao on approximate groups remain unaudited search leads for that problem.

## Current scope of the comparison

On 29 December 2026 UTC the suggested test was whether
\[
               \mathcal B_2(j,k)=\sum_b p_{z_{t_j}}(b)p_{z_{t_k}}(b)
\]
could have divergent sum over \(j<k\) on the interval examples and finite sum on the signed wreath.
[The box estimate in E6](../claims/Yin_C_E0006_v1.md#marked-and-uniform-observations) gives a finite sum for every fixed row with nonzero last column at those good levels.
In particular the unweighted test cannot tell whether the intervals are too wide.
[The construction on S4](Yin_S_E0004.md#route) also gives actual divergent rows passing all upper estimates in the two spatial classes of E6.
It rules out inferring confinement of the scalar walk to finite subgroups from divergence alone.
It does not settle exact signed summation or a bound restricted to a particular trinomial template.

## Next Discriminating Step and Decision Conditions

The pause covers this route and any work under it.
For renewed work on A0006, first require a way to use information beyond the two upper classes and stable tests of [E6](../claims/Yin_C_E0006_v1.md#definition-of-the-class-of-tests).
One candidate is an exact estimate of \(\sum_a\|\Gamma_{j,k}(a\,\cdot)-\Gamma_{j,k}\|_1\) for the three support letters, using signed relations before absolute values are taken.
Compare the signed wreath in [C2170 v2](../claims/Yin_C_A2170_v2.md#statement) with the original inputs of [C1114](../claims/Yin_C_A1114_v1.md#statement) and [C2179](../claims/Yin_C_A2179_v1.md#statement).
If using increments \(z_{t_k}-z_{t_{k+1}}\), check which signed terms survive, since [E2](../claims/Yin_C_E0002_v1.md#one-row-for-all-fields) already covers absolute products of differences.
Continue only if the resulting bound distinguishes the divergent inputs through a torsion-free step and pays for the widths.

## Evidence Pointers

- Exact subordination collapse to $M(c)$, good-scale resolvent conductance and bilinear $\ell^1$ polarization, collision sandwich, and signed wreath $s^{-2}$ survival: [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g), [L173 v2](../ledger/Yin_L_A0173_v2.md#three-pillar-separation-and-negative-obstructions), [L173 v3](../ledger/Yin_L_A0173_v3.md#what-the-regular-trace-sees), [C1849](../claims/Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp), [C2167 v2](../claims/Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance), and [C2170 v2](../claims/Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles).
- Torsion-free regular Kneser growth, Hopf-square three-web differences, signed reflection and excess-path-one trinomial reductions, and finite-support versus torsion barriers: [C935](../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser), [C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail), [C2151](../claims/Yin_C_A2151_v1.md#decision-reviewed-reflection-walks), [C2154](../claims/Yin_C_A2154_v1.md#decision-reviewed-path-count), [C2166 v2](../claims/Yin_C_A2166_v2.md#decision-reviewed-hopf-fiber-bridges), [C2179](../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals), [C2277](../claims/Yin_C_A2277_v1.md#decision-reviewed-diagonal-orders), and [C2280](../claims/Yin_C_A2280_v1.md#decision-reviewed-angular-changes).
