---
author: Yin
---
# Integral obstructions on finite direct powers

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Detect failure of integrality by rational matrices on bounded direct powers of the original group. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test signed integral products, alternating tensors of left supports, and direct-power rational rank descent on finitely presented torsion-free groups. |

## Route

| Field | Value |
| --- | --- |
| parent | [Characteristic transfer through the integral product table](Yin_S_A0009.md#route) |
| disposition | paused |
| priority | Paused under parent Yin_S_A0009 (with no subroutes); direct-power scalar-field and determinant-permanence questions proceed in Yin_S_A0024 and Yin_S_A0037 while the alternating translation-segment Gram filter remains in reserve for concrete zero-product support candidates. |

## Breakthrough Target and Mechanism

This paused substrategy of [Yin_S_A0009](Yin_S_A0009.md#route) descends complex and degree-$d$ number-field matrix-rank integrality on $G$ to rational expressions on bounded direct powers $G^k$ ($k\le\lfloor\log_2 d\rfloor+1$ via external alternation in [C96 v1](../claims/Yin_C_A0096_v1.md#statement) and [C97 v2](../claims/Yin_C_A0097_v2.md#statement), preserving finite presentability on each fixed $G^k$ unlike $G\wr\mathbb Z$) and screens candidate zero-product support pairs $(A,B)$ directly on $G$ without real characters.
Specifically, for distinct left labels $g_1,\ldots,g_a\in G$ and unit vector $v$ supported on finite $B\subset G$, $\|\mathcal A(g_1,\ldots,g_a)v^{\otimes a}\|_2^2=a!\det\Gamma(v)$ where $\Gamma_{ij}(v)=\langle g_iv,g_jv\rangle$ obeys $c^*\Gamma(v)c\ge(1-\rho(M))\|c\|_2^2$ for the symmetric path-cosine matrix $M_{ii}=0$, $M_{ij}=\cos(\pi/(L_{ij}+1))$ with $L_{ij}$ the longest left-$g_i^{-1}g_j$ segment in $B$.
Hence $\rho(M)<1$ (or $\rho(M)=1$ with unequal segment lengths on full-support $v$) excludes every complex zero product on $(A,B)$, eliminating all three-label supports of segment lengths at most two and forcing at least two three-term progressions ([C98 v1](../claims/Yin_C_A0098_v1.md#statement), [C98 v2](../claims/Yin_C_A0098_v2.md#statement-and-counts)).

## Central Obstruction and Key Open Points

Noncanonical-trace abelian and quaternion countermodels ([C100](../claims/Yin_C_A0100_v1.md#statement), [C102](../claims/Yin_C_A0102_v1.md#statement)) and canonical-trace free word-ball approximations on arbitrary finite radii ([L65](../ledger/Yin_L_A0065_v1.md#scope)) prove that direct-power coefficient descent removes complex scalars only by transferring the full analytic difficulty to rational rank integrality on $G^k$, which finite moment lists cannot supply without a determinant bound (now managed in [Yin_S_A0024](Yin_S_A0024.md#route) and [Yin_S_A0037](Yin_S_A0037.md#route)).
On the original group, the path-cosine bound alone gives no exclusion once $\rho(M)>1$.

## Next Discriminating Step and Decision Conditions

Keep this route paused with no subroutes.
Reopen only when a concrete unresolved zero-product support pair $(A,B)$ is isolated in [Yin_S_A0009](Yin_S_A0009.md#route) or [Yin_S_A0010](Yin_S_A0010.md#route) to run the segment-length and extremal sine-eigenvector compatibility test at $\rho(M)\le 1$, or if a canonical-trace invariant distinguishes $D_{\mathbb Q}(G^k)$ from arbitrary-radius word-ball models without assuming $D(G)$.

## Evidence Pointers

- Direct-power alternation and field-partner constraints: [C96 v1](../claims/Yin_C_A0096_v1.md#statement), [C96 v2](../claims/Yin_C_A0096_v2.md#statement), [C97 v2](../claims/Yin_C_A0097_v2.md#statement), [C100](../claims/Yin_C_A0100_v1.md#statement), [C102](../claims/Yin_C_A0102_v1.md#statement), [C104 v1](../claims/Yin_C_A0104_v1.md#statement)–[C104 v3](../claims/Yin_C_A0104_v3.md#statement), [C107](../claims/Yin_C_A0107_v1.md#statement), [L65](../ledger/Yin_L_A0065_v1.md#scope), and [L66](../ledger/Yin_L_A0066_v1.md).
- Original-group alternating Gram and three-label progression filters: [C98 v1](../claims/Yin_C_A0098_v1.md#statement), [C98 v2](../claims/Yin_C_A0098_v2.md#statement-and-counts), [C99](../claims/Yin_C_A0099_v1.md#statement), and [C101](../claims/Yin_C_A0101_v1.md#statement).
