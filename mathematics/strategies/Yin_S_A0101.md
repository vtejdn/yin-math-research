---
author: Yin
---
# Conditional expectations of integral kernel projections and finite equations

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide whether the divergent negative logarithm of a central conditional expectation of an integral kernel projection or of a single infinite-support diagonal entry (`C1079`, `C2571`, and `C2622`) can be transferred to a single finite-support integral matrix over a torsion-free group. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused independent root route (promoted from child of Yin_S_A0049 on 1 January 2027 UTC via L178, with no subroutes): after `C2571` and `C2622` realized injective $\mathcal P=-\infty$ operators on torsion-free groups by adding one infinite-support entry ($\lvert u+u^{-1}\rvert^r I_k$ / central expectation $E\pi_{\ker T}-\tfrac{1}{2}I$, or one smooth dyadic scalar $D\in\ell^1(\mathbb Z^6)$ with $\mathcal P(D)=0$), every tested finite-support integral or rational Schur replacement hit quantitative approximation, lamp-degree, and locally indicable limit barriers (`C1079`, `C1081`, `C2572`–`C2599`, `C2618`, `C2623`–`C2631`, `C2708`–`C2720 v2`, and `C2792`–`C2796`). Reopen only for a distorted lamp embedding lacking controlled first-lamp separation or word substitutions exceeding the locally indicable radius of `C2795`. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0100](Yin_S_A0100.md#route) | Uses two-scale solution-space image comparisons (`C1076`) prior to the singular limit. |
| predecessor | [Yin_S_A0049](Yin_S_A0049.md#route) | Promoted from a child subroute of Yin_S_A0049 to an independent paused root route on 1 January 2027 UTC, consolidating the 30–31 December 2026 central-expectation and single-infinite-support diagonal replacement campaign (`C2570`–`C2796` in [L178](../ledger/Yin_L_A0178_v1.md#conditional-expectations-and-single-infinite-support-diagonal-replacements)). |
| feedback | [Yin_S_A0023](Yin_S_A0023.md#route) | Compares rank separation of individual central averages with earlier finite lamp-coordinate truncations. |

## Breakthrough Target and Mechanism

This root route seeks to pass from a divergent negative logarithmic integral produced by integrating out one central parameter (or adding one infinite-support abelian convolution entry on the diagonal) to a genuine finite-support matrix over $\mathbb ZG$ on a torsion-free group $G$:

1. **Averaged kernel projections and single-modulus diagonal divergence (`C1079`, `C2570`–`C2571`).**
   Integrating out one central parameter gives an injective average of an integral kernel projection with $\mathcal P=-\infty$ already on $D$-positive groups ([C1079](../claims/Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging)).
   Combining the central-average shifts of [C2570](../claims/Yin_C_A2570_v1.md#decision-reviewed-central-average) across all scales of `C1114`, [C2571](../claims/Yin_C_A2571_v1.md#decision-reviewed-single-modulus) constructs on a fixed two-generator finitely presented torsion-free group $G$ a selfadjoint $A_r\in M_k(\mathbb ZG)$ such that $H_r=A_r+|u+u^{-1}|^r I_k$ (for any odd $r\ge 1$) is injective with $b_{H_r}(e^{-t})\ge c_r t^{-1+10^{-10}}$ and $\mathcal P_G(H_r)=-\infty$, realized equivalently via a positive injective central expectation $EV$ of a rational unitary or the interior shift $E\pi_{\ker T}-\tfrac{1}{2}I$ of an integral kernel projection over $G\times\langle v\rangle$.
2. **Single smooth dyadic zero-logarithm diagonal divergence (`C2619`–`C2622`).**
   Replacing both first returns by a common geometric clock ([C2619](../claims/Yin_C_A2619_v1.md#decision-reviewed-geometric-clock)–[C2621](../claims/Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding)), [C2622](../claims/Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) constructs on a finitely generated torsion-free group $\Gamma$ a single injective selfadjoint scalar $D\in\ell^1(\mathbb Z^6)$ in an abelian normal subgroup $N$ having $\mathcal P_\Gamma(D)=0$, dyadic rational Fourier coefficients, doubly exponential ambient word-length decay, and power-law small-singular-value bounds on all $\mathbb CN$-polynomial matrices $T(D)$, such that $Y=A+DI_k$ ($A\in M_k(\mathbb Z\Gamma)$) is injective with $\mathcal P_\Gamma(Y)=-\infty$.

## Central Obstruction and Key Open Points

Every tested mechanism for replacing the central average or single infinite-support entry ($|u+u^{-1}|^r$ or $D$) by a finite-support integral Schur complement hits a proved quantitative obstruction ([L178](../ledger/Yin_L_A0178_v1.md#conditional-expectations-and-single-infinite-support-diagonal-replacements)):
- **Finite resolvent-column, rank-closure, and free-block obstructions (`C1079`, `C1081`, `C2572`, `C2580`, `C2711`, `C2717`):**
  Ranks retained by finitely many resolvent columns have summable power-space increments ([C1079](../claims/Yin_C_A1079_v1.md#how-many-directions-survive-in-finitely-many-columns)) and no element of $E_{\mathbb C}(G)$ agrees on even one nonzero direction with the averaged first entry in [C1081](../claims/Yin_C_A1081_v1.md#decision-reviewed-averaged-entries); free-tree repeated scalar complements and order-$k$ Walsh free blocks satisfy uniform lower bounds ([C2572](../claims/Yin_C_A2572_v1.md#decision-reviewed-free-tree) and [C2580](../claims/Yin_C_A2580_v1.md#decision-reviewed-free-blocks)); and subgroup expectations of full Walsh projections obey power bounds at zero while divergence remains trapped at the interior shift $1/2$ ([C2711](../claims/Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) and [C2717](../claims/Yin_C_A2717_v1.md#decision-reviewed-walsh-subgroups)).
- **Interval-accuracy, lamp-degree, and locally indicable clock-limit barriers (`C2573`–`C2574`, `C2591`–`C2599`, `C2618`, `C2623`–`C2631`, `C2708`–`C2720 v2`, `C2792`–`C2796`):**
  Bounded-term left fractions leave relative error $\ge (j+1)^{-1/2}$ ([C2574](../claims/Yin_C_A2574_v1.md#decision-reviewed-interval-fractions)), positive-arc coset means collapse to propagation ([C2598](../claims/Yin_C_A2598_v1.md#decision-reviewed-cyclic-cells)–[C2599](../claims/Yin_C_A2599_v1.md#decision-reviewed-positive-powers)), separate-letter rational matrix interval expressions leave error $\ge e^{-C2^j}$ versus the required $e^{-cP_j}$ ([C2595](../claims/Yin_C_A2595_v1.md#decision-reviewed-matrix-intervals)), common formulas on initial inputs and translate sums require lamp degrees exceeding every power of $\log P_j$ ([C2618](../claims/Yin_C_A2618_v1.md#decision-reviewed-first-marker-cost)), two-region torus Schur approximations and integrated first-moment graph bounds exclude transfer whenever the first lamp has controlled separation or bounded-derived-length images ([C2708](../claims/Yin_C_A2708_v1.md#decision-reviewed-uniform-characters)–[C2720 v2](../claims/Yin_C_A2720_v2.md#decision-reviewed-integrated-observation)), and fixed rational substitutions on `C2619`'s clock letters converge to locally indicable limits with $\mathcal P\ge 0$ even for word lengths linear in the depth ([C2792](../claims/Yin_C_A2792_v1.md#bounds)–[C2796](../claims/Yin_C_A2796_v1.md#sign-in-the-limit)).

## Next Discriminating Step and Decision Conditions

Keep this route paused as an independent root route (with no subroutes) while active `A0006 v2` work concentrates in [Yin_S_A0049](Yin_S_A0049.md#route), [Yin_S_A0110](Yin_S_A0110.md#route), and [Yin_S_A0117](Yin_S_A0117.md#route).
Reopen only under one of three concrete structural changes:
1. An ambient torsion-free group embedding the six-lamp support of `C2622` without controlled separation of the first lamp (for instance via exponential subgroup distortion evading [C2714](../claims/Yin_C_A2714_v1.md#decision-reviewed-orbit-expansion), [C2716](../claims/Yin_C_A2716_v1.md#decision-reviewed-first-direction), and [C2720 v2](../claims/Yin_C_A2720_v2.md#decision-reviewed-integrated-observation));
2. A clock or marker substitution in `C2619`–`C2631` whose word lengths exceed the linear-depth locally indicable radius of [C2795](../claims/Yin_C_A2795_v1.md#uniform-estimates)–[C2796](../claims/Yin_C_A2796_v1.md#sign-in-the-limit) or whose leading data instructions cross the fifteenth-power reverse-degree threshold of [C2630](../claims/Yin_C_A2630_v1.md#decision-reviewed-first-output)–[C2631](../claims/Yin_C_A2631_v1.md#decision-reviewed-backward-periods); or
3. A shared-letter non-vanishing initial system bypassing the exact box vanishing and commutator costs of [C1079](../claims/Yin_C_A1079_v1.md#expressions-with-relative-inverses), [C1081](../claims/Yin_C_A1081_v1.md#decision-reviewed-averaged-entries), and [C2595](../claims/Yin_C_A2595_v1.md#decision-reviewed-matrix-intervals).

## Evidence Pointers

- Two-scale image formula and initial averaged kernel-projection obstructions: [C1076](../claims/Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows), [C1079](../claims/Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging) ([R1036](../audits/reviews/Yin_R_A1036_v1.md#finding)), and [C1081](../claims/Yin_C_A1081_v1.md#decision-reviewed-averaged-entries) ([R1039](../audits/reviews/Yin_R_A1039_v1.md#finding)).
- Single-modulus $|u+u^{-1}|^r I_k$ and smooth dyadic zero-logarithm $DI_k$ divergence versus finite-support replacement barriers: [L178](../ledger/Yin_L_A0178_v1.md#conditional-expectations-and-single-infinite-support-diagonal-replacements), [C2570](../claims/Yin_C_A2570_v1.md#decision-reviewed-central-average)–[C2574](../claims/Yin_C_A2574_v1.md#decision-reviewed-interval-fractions), [C2580](../claims/Yin_C_A2580_v1.md#decision-reviewed-free-blocks), [C2591](../claims/Yin_C_A2591_v1.md#decision-reviewed-auxiliary-cost)–[C2599](../claims/Yin_C_A2599_v1.md#decision-reviewed-positive-powers), [C2618](../claims/Yin_C_A2618_v1.md#decision-reviewed-first-marker-cost)–[C2623](../claims/Yin_C_A2623_v1.md#decision-reviewed-geometric-guard), [C2630](../claims/Yin_C_A2630_v1.md#decision-reviewed-first-output)–[C2631](../claims/Yin_C_A2631_v1.md#decision-reviewed-backward-periods), [C2708](../claims/Yin_C_A2708_v1.md#decision-reviewed-uniform-characters)–[C2720 v2](../claims/Yin_C_A2720_v2.md#decision-reviewed-integrated-observation), and [C2792](../claims/Yin_C_A2792_v1.md#bounds)–[C2796](../claims/Yin_C_A2796_v1.md#sign-in-the-limit).
