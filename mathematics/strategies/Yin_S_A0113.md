---
author: Yin
---
# Canonical group-basis integral spaces, Hermitian mod-p^k square-zero reductions, and multi-prime frame couplings

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v4](../tasks/Yin_T_A0009_v4.md#contract) | Advance `(WM4)` toward core touchstones `Yin_T_A0001` and `Yin_T_A0004` (Stage 2 of `L167` Architecture III alongside `Yin_T_A0003` localization and `Yin_T_A0006` single-coordinate bordered pencils, with secondary spillover to `Yin_T_A0008`): replace generator-free ring axioms with canonical group-basis spaces $(\mathbb{Z}[G],G,\tau_G)$ testing mod-$p^k$ bordered-pencil pole exclusions, multi-prime integral frames, and determinantal minor-divisor entropy gaps. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Targeted Stage-2 arithmetic/modular screening branch under [S109](Yin_S_A0109.md#route) paired with [S37](Yin_S_A0037.md#route): execute a strict one-round `D` boundary-falsification probe first on bordered integer pencils over $G=\mathbb{Z}$ and on [C1697](../claims/Yin_C_A1697_v1.md#statement)'s explicit bordered system $\bigl(\begin{smallmatrix}q^2(J^2+ee^*)&qe\\qe^*&I\end{smallmatrix}\bigr)$ over $(\mathbb{Z}[G],G,\tau_G)$ to test whether bordered inversion absorbs [L167 Proposition 2](../ledger/Yin_L_A0167_v1.md#eulergausswitt-power-trace-congruences-on-torsion-free-group-matrices-and-an-explicit-commutative-lattice-barrier-to-idempotent-integrality)'s mod-$p^k$ nilpotent-lift constraint; if absorbed on $G=\mathbb{Z}$, immediately pause the mod-$p^k$ bordered-idempotent sub-branch at that barrier and restrict arithmetic coupling to [C1203](../claims/Yin_C_A1203_v1.md#statement) multi-prime integral frames and [C1646](../claims/Yin_C_A1646_v1.md#statement)/[C1648](../claims/Yin_C_A1648_v1.md#statement) determinantal minor-divisor entropy bounds. |
| parent | [Yin_S_A0109](Yin_S_A0109.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0108](Yin_S_A0108.md#route) | Retains $p$-adic minor/filtration scaling ideas ([C1250](../claims/Yin_C_A1250_v1.md#decision-reviewed-multiplicative-ranks)–[C1251](../claims/Yin_C_A1251_v1.md#decision-reviewed-all-scales)) solely where they inform noncommutative matrix localizations over $\mathbb{Z}_{(p)}[G]$, dropping commutative affinoid/Berkovich sheaf reconstruction completely under [A0009 v4](../tasks/Yin_T_A0009_v4.md#contract). |
| predecessor | [Yin_S_A0105](Yin_S_A0105.md#route) | Resolves the characteristic-blindness diagnosis of bare zero-scale rank spaces ([L166](../ledger/Yin_L_A0166_v1.md)) by anchoring the modified base structure directly on the integral group ring $(\mathbb{Z}[G],G)$. |
| feedback | [Yin_S_A0037](Yin_S_A0037.md#route) | Supplies [L167 Proposition 2](../ledger/Yin_L_A0167_v1.md#eulergausswitt-power-trace-congruences-on-torsion-free-group-matrices-and-an-explicit-commutative-lattice-barrier-to-idempotent-integrality) (Euler–Gauss–Witt mod-$p^r$ trace congruences forcing $k\ge s+1\ge 2$ and nonzero square-zero $\overline{Y}\in M_n(\mathbb{F}_p[G])$ at any $p$-adic rational idempotent trace denominator), the $\Lambda=\mathbb{Z}(1,1)\oplus\mathbb{Z}(4,0)$ barrier, and prime-power $p^a$ cyclic-module interval-width symmetry ([C1248](../claims/Yin_C_A1248_v1.md#statement)). |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Supplies the explicit bordered integer pencil realizing the single-coordinate positive contraction $D=I-e^*(J^2+ee^*)^{-1}e\in D_{\mathbb{Q}[G]}$ without prior $D_G=R_G$ assumptions ([C1697](../claims/Yin_C_A1697_v1.md#statement)), together with torsion-free determinantal entropy and maximal-minor gcd bounds ([C1646](../claims/Yin_C_A1646_v1.md#statement), [C1648](../claims/Yin_C_A1648_v1.md#statement)). |
| feedback | [Yin_S_A0099](Yin_S_A0099.md#route) | Supplies scalar-field descent toward algebraic/rational coefficients ($F(G)\subseteq\overline{\mathbb{Q}}$ via [C1055](../claims/Yin_C_A1055_v1.md#statement)) feeding rational-idempotent denominator exclusion on `A0001` and `A0004`. |

## Breakthrough Target and Mechanism

1. **Canonical group-basis space $(\mathbb{Z}[G],G,\tau_G)$ against the $\Lambda=\mathbb{Z}(1,1)\oplus\mathbb{Z}(4,0)$ Witt barrier (`A0001` and `A0004`).**
   Abstract Witt-congruent tracial $\mathbb{Z}$-orders such as $\Lambda=\mathbb{Z}(1,1)\oplus\mathbb{Z}(4,0)$ still admit trace-$1/2$ rational projections ([L167](../ledger/Yin_L_A0167_v1.md#eulergausswitt-power-trace-congruences-on-torsion-free-group-matrices-and-an-explicit-commutative-lattice-barrier-to-idempotent-integrality)), whereas anchoring on the unitary basis $G\subset\mathbb{Z}[G]$ keeps $G$ free over every $\mathbb{Z}/p^m\mathbb{Z}$, preserves $g^*=g^{-1}$ across all characteristics, and identifies $\tau_G$ simultaneously with the Archimedean Parseval diagonal and mod-$p^m$ identity-coefficient extraction.
   For any rational idempotent $E\in M_n(\mathbb{Q}[G])$ (or $E\in M_n(D_{\mathbb{Q}[G]})$ realized as a bordered Schur complement $A-BD_0^{-1}C$, such as base endpoint projections in [C1603](../claims/Yin_C_A1603_v1.md#statement) or post-Stage-1 projections once $D_G=R_G$ and $F(G)=\mathbb{Q}$) with $v_p(\tau_G(\operatorname{Tr}_n(E)))=-s\le -1$, [L167 Proposition 2](../ledger/Yin_L_A0167_v1.md#eulergausswitt-power-trace-congruences-on-torsion-free-group-matrices-and-an-explicit-commutative-lattice-barrier-to-idempotent-integrality) forces entry pole $k\ge s+1\ge 2$ and nonzero square-zero mod-$p$ reduction $\overline{Y}^2=0\in M_n(\mathbb{F}_p[G])$ against $\sum_{i,j,g}Y_{i,j,g}^2=p^{2k}\tau_G(\operatorname{Tr}_n(E))$ ([C1272](../claims/Yin_C_A1272_v1.md#statement)).
2. **Unconditional bordered-contraction and multi-prime frame interface (`C1697`, `C1203`, `C1646`, `C1648`).**
   Without assuming $D_G=R_G$, [C1697](../claims/Yin_C_A1697_v1.md#statement) already realizes the decisive scalar contraction $D=I-e^*(J^2+ee^*)^{-1}e\in D_{\mathbb{Q}[G]}$ as the Schur complement of the explicit positive bordered integer matrix $\bigl(\begin{smallmatrix}q^2(J^2+ee^*)&qe\\qe^*&I\end{smallmatrix}\bigr)$, pairing directly with multi-prime tight integral-frame rank losses ([C1203](../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes)) and the torsion-free projection entropy plus maximal-minor divisor gap ([C1646](../claims/Yin_C_A1646_v1.md#statement), [C1648 (4)](../claims/Yin_C_A1648_v1.md#arithmetic-at-the-endpoint)).

## Central Obstruction and Key Open Points

1. **Absorption of $p$-adic denominators by bordered matrix inversion $D_0^{-1}$ versus finite-support Kaplansky integrality:**
   Finitely supported projections $E=E^*=E^2\in M_n(\mathbb{Q}[G])$ already have integer trace by Kaplansky's theorem, so any fractional rational idempotent in $M_n(D_{\mathbb{Q}[G]})$ must use an infinite-series inverse $D_0^{-1}$ ($D_0\in M_m(\mathbb{Z}[G])$ invertible in $M_m(D_{\mathbb{Q}[G]})\setminus GL_m(\mathbb{Q}[G])$), and in [C1697](../claims/Yin_C_A1697_v1.md#statement) $D$ is a positive contraction rather than an idempotent.
   Whether bordered integer pencils $\bigl(\begin{smallmatrix}D_0&C\\B&A\end{smallmatrix}\bigr)$ over $(\mathbb{Z}[G],G)$ retain a genuine mod-$p^k$ defect when $v_p(\tau_G(\operatorname{Tr}_n(A-BD_0^{-1}C)))<0$—or whether bordered inversion already absorbs arbitrary $p$-adic denominators on $G=\mathbb{Z}$—must be decided before any further modular derivation.

## Next Discriminating Step and Decision Conditions

1. **One-round `D` boundary-falsification screen on bordered integer pencils over $G=\mathbb{Z}$ and `C1697` (Stage-0 gate under [S109](Yin_S_A0109.md#route)).**
   Test explicit bordered integer pencils $\bigl(\begin{smallmatrix}D_0&C\\B&A\end{smallmatrix}\bigr)$ on $G=\mathbb{Z}$ (e.g. $D_0=2I$ or $3-t-t^{-1}$ with integer-trace Schur complements) alongside [C1697](../claims/Yin_C_A1697_v1.md#statement)'s bordered system $\bigl(\begin{smallmatrix}q^2(J^2+ee^*)&qe\\qe^*&I\end{smallmatrix}\bigr)$ modulo $p^k$ to determine whether `L167` Proposition 2 imposes a non-vacuous mod-$p^k$ kernel/cokernel constraint distinguishing fractional trace $v_p(\tau_G(\operatorname{Tr}_n(E)))<0$ from integer-trace bordered inverses on $\mathbb{Z}$.
2. **Strict curtailment vs. continuation decision.**
   - If bordered inversion on $G=\mathbb{Z}$ already exhibits the same mod-$p^k$ behavior without constraining trace denominators, **immediately pause the mod-$p^k$ bordered-idempotent sub-branch** at that barrier (`ACME 0.15.3` barrier-curtailment rule; reopen only if a group-basis Parseval bound caps truncation support) and channel all remaining `(WM4)` effort into coupling [C1203](../claims/Yin_C_A1203_v1.md#statement) integral-frame prime losses with [C1646](../claims/Yin_C_A1646_v1.md#statement) projection entropy on `C1697` systems.
   - Only if a genuine mod-$p^k$ invariant separates fractional-trace bordered Schur complements from $G=\mathbb{Z}$ baselines, pair it directly with [S110](Yin_S_A0110.md#route)/[S13](Yin_S_A0013.md#route) and base endpoint projections in [C1603](../claims/Yin_C_A1603_v1.md#statement).

## Evidence Pointers

- Euler–Gauss–Witt mod-$p^r$ matrix trace congruences, forced $k\ge s+1$ square-zero reduction, and the $\Lambda=\mathbb{Z}(1,1)\oplus\mathbb{Z}(4,0)$ commutative-lattice barrier: [L167](../ledger/Yin_L_A0167_v1.md#eulergausswitt-power-trace-congruences-on-torsion-free-group-matrices-and-an-explicit-commutative-lattice-barrier-to-idempotent-integrality) and [C1272](../claims/Yin_C_A1272_v1.md#statement).
- Single-coordinate bordered positive-contraction system, multi-prime tight integral frames, cyclic-module interval symmetry, and torsion-free determinantal entropy / minor-divisor bounds: [C1203](../claims/Yin_C_A1203_v1.md#statement), [C1248](../claims/Yin_C_A1248_v1.md#statement), [C1603](../claims/Yin_C_A1603_v1.md#statement), [C1646](../claims/Yin_C_A1646_v1.md#statement), [C1648](../claims/Yin_C_A1648_v1.md#statement), and [C1697](../claims/Yin_C_A1697_v1.md#statement).
- Characteristic blindness of bare zero-scale rank spaces and separation of $\mathrm{SF}_+^\infty$ from $D$: [C753](../claims/Yin_C_A0753_v1.md#statement)–[C755](../claims/Yin_C_A0755_v1.md#statement) and [L166](../ledger/Yin_L_A0166_v1.md).
