---
author: Yin
---
# Twisting the regular representation along relations

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Determine regular ranks of mixed complex group-ring pencils over amalgams and HNN extensions, starting with the first Schur step and its repeated-denominator extensions. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare unitary corner-deformation rank bounds with endpoint kernel-projection jumps on mixed amalgamated pencils. |

## Route

| Field | Value |
| --- | --- |
| parent | [Graph-of-groups permanence, cyclic amalgamation, and scaling HNN localization](Yin_S_A0002.md#route) |
| disposition | paused |
| priority | Paused under parent Yin_S_A0002 (with no subroutes) after C170 v4 completed the punctured mixed-Schur endpoint comparison and C377 v12, C382 v9, and C454 settled all complex matrix ranks and cyclic universal localizations on the congruence double and scaling HNN classes. |

<a id="current-allocation"></a>
## Breakthrough Target and Mechanism

This paused substrategy of [Yin_S_A0002](Yin_S_A0002.md#route) deforms the regular representation along relator-preserving unitary phases so that singular auxiliary specializations bound regular ranks of mixed amalgamated pencils from below via vertex corner maps ([L69](../ledger/Yin_L_A0069_v1.md#second-priority-for-an-individual-schur-complement)).
It establishes full regular rank across finite-abelianization noncentral amalgams ([C118](../claims/Yin_C_A0118_v1.md#statement)), tensor-interchanging mixed relations ([C122](../claims/Yin_C_A0122_v1.md#statement)), repeated mixed denominators ([C123](../claims/Yin_C_A0123_v1.md#statement)), two- and three-state mixed cycle borders ([C165](../claims/Yin_C_A0165_v1.md#two-and-three-states-with-two-vertex-contributions-on-every-arrow)), and arbitrary $\Gamma(6)$-lifted four-coset translations with edge Laurent polynomials ([C170 v2](../claims/Yin_C_A0170_v2.md#statement), [C170 v3](../claims/Yin_C_A0170_v3.md#statement)).

## Central Obstruction and Key Open Points

Vertex corners alone do not determine mixed rank: already on $F(a_1,a_2)\times\langle b\rangle$ with $q=a_1+a_2$, $c=1-b$, and $p=q+c$, the rows $(p,-q-f)$ and $(-q-g,p)$ ($f,g\in\mathbb C[b^{\pm 1}]$) share identical vertex corners of nullity $d$ while their determinant $(2c-f-g)q+c^2-fg$ gives rank $1$ at $f=g=c$ and rank $2$ otherwise.
In general size $2n$, the universal punctured-endpoint theorem [C170 v4](../claims/Yin_C_A0170_v4.md#statement) shows that $f_1(z)=zs_1I_n+cI_n-X$ and $g_2(z)=za_2I_n+cI_n$ have full rank $2n$ for all $z\ne 0$ while jumping to $n+\operatorname{rk}_N X$ at $z=0$, retaining the full unreduced vertex rank $\operatorname{rk}_N X$ at the endpoint, while all congruence-double and scaling-HNN targets are now settled unconditionally in [Yin_S_A0002](Yin_S_A0002.md#route).

## Next Discriminating Step and Decision Conditions

Keep this route paused with no subroutes.
Reopen only when a concrete nonsofic amalgam or HNN pencil outside the covered edge classes of [Yin_S_A0002](Yin_S_A0002.md#route) admits an infinite relator-compatible unitary phase family separating its mixed corners without endpoint collapse to an unknown vertex rank.

## Evidence Pointers

- Corner-deformation rank certificates: [C118](../claims/Yin_C_A0118_v1.md#statement), [C121 v4](../claims/Yin_C_A0121_v4.md#statement), [C122](../claims/Yin_C_A0122_v1.md#statement), [C123](../claims/Yin_C_A0123_v1.md#statement), [C165](../claims/Yin_C_A0165_v1.md#eliminating-each-vertex-cycle), [C170 v1](../claims/Yin_C_A0170_v1.md#two-triangular-vertex-corners), [C170 v2](../claims/Yin_C_A0170_v2.md#statement) ([R284](../audits/reviews/Yin_R_A0284_v1.md#whole-argument-and-native-certificate), [`trial1.json`](../computations/programs/Yin_J_A0012/inputs/trial1.json)), [C170 v3](../claims/Yin_C_A0170_v3.md#statement) ([R286](../audits/reviews/Yin_R_A0286_v1.md#whole-fixed-classification-and-arbitrary-lift-argument)), and [L69](../ledger/Yin_L_A0069_v1.md#second-priority-for-an-individual-schur-complement).
- Punctured-endpoint rank-jump obstruction: [C170 v4](../claims/Yin_C_A0170_v4.md#statement) ([R288](../audits/reviews/Yin_R_A0288_v1.md#whole-punctured-family-and-endpoint-argument)).
