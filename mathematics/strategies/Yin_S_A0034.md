---
author: Yin
---
# Random-matrix microstate anti-concentration, CM-field S-unitary bounds, and variational free-product permanence

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Derive omitted-zero determinant lower bounds and complexity bounds on hyperlinear and linearly sofic groups via positive-probability random-matrix microstate anti-concentration and CM-field or Galois-average $S$-unitary microstate bounds (C636, C641, and C658), while microstate-free variational free-product permanence proceeds in promoted root Yin_S_A0042. |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Isolate the singular-value tail, algebraic-denominator, and Galois-conjugate proportion conditions separating Lück's integral determinant bound $D(G)$ from complexity-controlled negativity on hyperlinear unitary models. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused (with no subroutes; variational free-product permanence promoted to active root Yin_S_A0042) after C658 excluded fixed positive Galois-conjugate proportions outside sofic groups, C1108 with C1114 settled general-group determinant-class failure, and C2484–C2491 proved that linear-sofic / complex rank ultraproducts kill nontrivial central elements on finitely presented torsion-free diffuse hyperbolic central extensions; reopen only when a concrete hyperlinear candidate in A0007 v4 presents an explicit CM-field $S$-unitary or vanishing-proportion Galois microstate model (D99). |

<a id="current-question-and-mechanism"></a>
<a id="finite-images-and-galois-averages"></a>
## Breakthrough Target and Mechanism

This main strategy derives omitted-zero determinant lower bounds on hyperlinear and linearly sofic groups by controlling small singular values of finite-dimensional unitary microstate models (with microstate-free variational free-product permanence separated as independent root [Yin_S_A0042](Yin_S_A0042.md#route)).
Upper semicontinuity of the omitted-zero logarithm on bounded intervals handles singular inputs directly without auxiliary free products ([C641](../claims/Yin_C_A0641_v1.md#singular-limits)).
For unitary microstates defined over totally real or CM fields with generator denominator $q$, [C636](../claims/Yin_C_A0636_v1.md#statement) and [C641](../claims/Yin_C_A0641_v1.md#denominators-and-traces) prove $\mathcal P_G(B(G))\ge -r(c^{-1}L(B)\log q+(c^{-1}-1)\log^+\|B\|_{\ell^1})$ whenever a positive fraction $c>0$ of Galois embeddings recovers the regular trace on average (or controls relator rank errors via stable word length), while [C658](../claims/Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) proves that averaging any fixed positive proportion of Galois embeddings across finite unitary images recovers the regular trace only on sofic groups.

## Central Obstruction and Key Open Points

Moment convergence of unitary microstates alone leaves negative logarithmic tails uncontrolled (illustrated for transcendental coefficients by [C635](../claims/Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness)), and on the single-prime torsion-free HNN presentations of [C642](../claims/Yin_C_A0642_v1.md#two-torsion-free-groups) any fixed denominator prime to $p$ forces a positive fraction of rank error on at least one relator.
Because `C658` rules out fixed positive Galois proportions on nonsofic finite-unitary models, hyperlinear nonsofic models can retain Galois trace control only at vanishing proportions (where [D99](../drafts/Yin_D_A0099.md#how-small-a-proportion-of-galois-embeddings-suffices) derives the candidate minor-counting threshold $a(c)^2=(c/(1+\log(1+\log(1/c))))^2$) or must operate as single-embedding distributions lacking simultaneous conjugate trace bounds.

<a id="next-step-and-decision-conditions"></a>
## Next Discriminating Step and Decision Conditions

Keep this route paused (with no subroutes) while microstate-free subspace-height and free-product permanence analyses proceed in [Yin_S_A0041](Yin_S_A0041.md#route) and [Yin_S_A0042](Yin_S_A0042.md#route) and fixed-size torsion-free determinant tests proceed in [Yin_S_A0049](Yin_S_A0049.md#route) and [Yin_S_A0110](Yin_S_A0110.md#route) (note also that [C2484](../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels)–[C2487](../claims/Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) rule out general regular-rank recovery via linear soficity; [L178](../ledger/Yin_L_A0178_v1.md)).
Reopen only when a concrete hyperlinear group candidate in `A0007 v4` admits an explicit CM-field $S$-unitary microstate family at vanishing Galois proportion testing the threshold $a(c)^2$ of [D99](../drafts/Yin_D_A0099.md#how-small-a-proportion-of-galois-embeddings-suffices) beyond [C658](../claims/Yin_C_A0658_v1.md#decision-reviewed-finite-unitary), or a positive-probability random-unitary anti-concentration mechanism without conjugate averaging.

## Evidence Pointers

- Positive-probability, CM-field, Galois-proportion, and linear-sofic rank-ultraproduct theorems: [C467](../claims/Yin_C_A0467_v1.md#statement), [C635](../claims/Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness), [C636](../claims/Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds), [C641](../claims/Yin_C_A0641_v1.md#denominators-and-traces) ([R592](../audits/reviews/Yin_R_A0592_v1.md#finding)), [C642](../claims/Yin_C_A0642_v1.md#two-torsion-free-groups) ([R593](../audits/reviews/Yin_R_A0593_v1.md#finding)), [C658](../claims/Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) ([R609](../audits/reviews/Yin_R_A0609_v1.md#finding)), [C2484](../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels)–[C2487](../claims/Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank), [D99](../drafts/Yin_D_A0099.md#how-small-a-proportion-of-galois-embeddings-suffices), and [L178](../ledger/Yin_L_A0178_v1.md).
- Free-product variational reductions separated to independent root [Yin_S_A0042](Yin_S_A0042.md#route): [C691](../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula), [C693](../claims/Yin_C_A0693_v1.md#decision-reviewed-free-products), [C695](../claims/Yin_C_A0695_v1.md#statement), and [CF26-U001](../audits/literature/CF26/Yin_U001.md#cf26-u001).
