---
author: Yin
---
# Minimal Rational States and Quantitative Observability

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_F0001_v1](../tasks/Yin_T_F0001_v1.md#yin_t_f0001) | Test quantitative observability bounds upgrading L2 minimal rational states to bounded matrix inverses and scalar division closure; refuted by Yin_C_F0012 in the two-state test. |

## Route

| Field | Value |
| --- | --- |
| disposition | refuted |
| priority | Historical refuted bounded-state subroute of Yin_S_F0002 under Yin_T_F0001_v1; its two-state test directly motivated the singular-sandwich counterexample route Yin_S_F0006. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_F0002](Yin_S_F0002.md#route) | Concrete Kronecker-state subroute for upgrading affiliated minimal realizations to bounded matrix inverses; universal bounded upgrade refuted while Yin_C_F0007 L2 state realization stands. |

<a id="s_f0005"></a>
## Breakthrough Target and Mechanism

Starting from an element $f\in M$ with finite-rank dual commutators, [Yin_C_F0005](../claims/Yin_C_F0005_v1.md#yin_c_f0005) places $f$ in the affiliated free field and [Yin_C_F0007](../claims/Yin_C_F0007_v1.md#yin_c_f0007) proves that any reachable and observable monic realization $f=uL(X)^{-1}v$ ($L(X)=I_n-\sum_i A_iX_i$) has $L^2(M,\tau)$ state rows and columns with $\operatorname{rank}[D_i,f]=\operatorname{rank}_{\mathbb C}(A_i)$ and $n\le 1+\sum_i\operatorname{rank}[D_i,f]$.
Using the finite-observation reduction in [Yin_L_F0010](../ledger/Yin_L_F0010_v1.md#kronecker-strategies) (where bounding observable rows $uA_w L(X)^{-1}$ on a spanning word set $W$ bounds the entire inverse $L(X)^{-1}$), this route tested whether finite-rank dual commutators enforce $\|\xi\|_{H^n}\le C\|L(X)\xi\|_{H^n}$ already in the first nontrivial two-state case $n=2$.

## Central Obstruction and Key Open Points

The two-state test refuted universal state boundedness: in [Yin_C_F0012](../claims/Yin_C_F0012_v1.md#yin_c_f0012), the minimal monic states and $L(X)^{-1}$ lie in $L^2(M,\tau)$ with finite-rank bounded-dual commutators and bounded compression $f\in M$, yet the hidden states are genuinely unbounded and $C^*$-distance estimates exclude every alternative bounded scalar rational expression.
Independently, fixed-origin coefficient bounds fail even at $n=1$ for the Haar resolvent $(1-2U)^{-1}$, and matrix-inverse boundedness alone does not supply scalar division-closure elimination without small norm ([Miy22-U005](../audits/literature/Miy22/Yin_U005.md#miy22-u005)) or adjoint closure ([Yin_C_F0008](../claims/Yin_C_F0008_v1.md#yin_c_f0008), [PV23-U001](../audits/literature/PV23/Yin_U001.md#pv23-u001)).

## Next Discriminating Step and Decision Conditions

Keep universal bounded-state upgrade closed as refuted under [Yin_T_F0001_v1](../tasks/Yin_T_F0001_v1.md#yin_t_f0001).
Reuse the [Yin_C_F0007](../claims/Yin_C_F0007_v1.md#yin_c_f0007) $L^2$-state and finite-rank realization identities only in model-specific settings (such as $q$-Gaussian $D$-invariant row spans in [Yin_S_F0008](Yin_S_F0008.md#route)) where model-specific structure excludes singular hidden states.

## Evidence Pointers

- Minimal $L^2$ state realizations and Kronecker observability reductions: [Yin_C_F0005](../claims/Yin_C_F0005_v1.md#yin_c_f0005), [Yin_C_F0006](../claims/Yin_C_F0006_v1.md#yin_c_f0006), [Yin_C_F0007](../claims/Yin_C_F0007_v1.md#yin_c_f0007), [Yin_L_F0010](../ledger/Yin_L_F0010_v1.md#kronecker-strategies), and [JMS21-U001](../audits/literature/JMS21/Yin_U001.md#jms21-u001).
- Scalar-elimination obligations and two-state counterexample: [Miy22-U005](../audits/literature/Miy22/Yin_U005.md#miy22-u005), [PV23-U001](../audits/literature/PV23/Yin_U001.md#pv23-u001), [Yin_C_F0012](../claims/Yin_C_F0012_v1.md#yin_c_f0012), and [Yin_R_F0054](../audits/reviews/Yin_R_F0054_v1.md).
