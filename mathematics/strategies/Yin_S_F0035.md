---
author: Yin
---
# Ordinary spectral shifts of cyclic linearizations of scalar polynomials

## Task associations

| Task | Scope |
| --- | --- |
| [Finite-variance Brown convergence](../tasks/Yin_T_F0012_v3.md#contract) | Full-sequence almost-sure weak convergence for a general fixed polynomial and every permitted cross-size coupling. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Completed cyclic-linearization planar-potential route resolving full-sequence arbitrary-coupling almost-sure weak Brown convergence for all fixed scalar polynomials of fixed-law finite-variance Wigner matrices via Yin_C_F0186_v47. |

<a id="the-full-polynomial-as-one-spectral-problem"></a>
<a id="a-planar-test-away-from-the-structural-zero"></a>
<a id="discrete-continuation-through-matrix-evaluations"></a>
## Breakthrough Target and Mechanism

Unlike corner-parameter linearizations (which transfer determinant limsups at one shift without equating full-sequence planar Brown events, [Yin_L_F0061 v2](../ledger/Yin_L_F0061_v2.md#linearization-transfer)), the cyclic path construction ([Yin_C_F0359_v1](../claims/Yin_C_F0359_v1.md#construction)) embeds $1+P/\lambda$ ($\lambda=4(R+1)$ on $|w|\le R$) into a single $mN\times mN$ affine pencil $T_N$ with ordinary spectral shift $tI$ ($t=(1+w/\lambda)^{1/D}\in\Omega_R$ bounded away from $0$ and the branch cut) satisfying $U_{P_N}(w)-U_p(w)=m[U_{T_N}(t)-U_{T(s)}(t)]$ and recovering the full scalar Brown measure under $t\mapsto t^D$.
Because uniform $N^{-B}$-clipped deviations are summable over $\Omega_R$ ([Yin_C_F0359_v2](../claims/Yin_C_F0359_v2.md#clip)), [Yin_C_F0359_v2](../claims/Yin_C_F0359_v2.md#equivalence) proves that arbitrary-coupling almost-sure weak Brown convergence of $P_N$ is equivalent to summability of positive planar deviations of $\int_{\Omega_R}\frac{1}{mN}\sum_j\log^+\frac{N^{-B}}{s_j(tI-T_N)}\,\mathrm dA(t)$ for any one $B>0$.
Combining unequal-border principal trims ([Yin_C_F0366_v1](../claims/Yin_C_F0366_v1.md#statement), [Yin_C_F0367_v1](../claims/Yin_C_F0367_v1.md#statement)–[Yin_C_F0367_v4](../claims/Yin_C_F0367_v4.md#decision-two-powers-trims-reviewed)), noncommuting finite-matrix residue detectors that survive where scalar commuting residues vanish identically (such as $[x,y]x$, [Yin_L_F0070 v3](../ledger/Yin_L_F0070_v3.md#matrix-detector), [Yin_L_F0070 v4](../ledger/Yin_L_F0070_v4.md#schur), [Yin_C_F0362_v5](../claims/Yin_C_F0362_v5.md#decision-commutator-terminal-reviewed)–[Yin_C_F0362_v23](../claims/Yin_C_F0362_v23.md#decision-one-sided-product-reviewed)), and the child routes [Yin_S_F0036](Yin_S_F0036.md#route) and [Yin_S_F0037](Yin_S_F0037.md#route), [Yin_C_F0186_v47](../claims/Yin_C_F0186_v47.md#area) closes this planar terminal integral for all fixed scalar polynomials.

## Central Obstruction and Key Open Points

Padded identity channels in cyclic pencils have zero variable coefficients, bounded deterministic blocks can annihilate full-volume right directional maps ([Yin_L_F0069 v4](../ledger/Yin_L_F0069_v4.md#counterexample)) or mixed left determinants ($1+x^3y^3+yx$, [Yin_C_F0377_v1](../claims/Yin_C_F0377_v1.md#decision-mixed-area-obstruction-reviewed)), and commuting scalar residue tests vanish identically on commutator polynomials such as $[x,y]x$.
All of these fixed-law obstructions were overcome via asymmetric $(a,b)$ channel trims ($a+b>p$), finite-matrix detector substitutions, and joint spectral-node area comparison in [Yin_C_F0186_v47](../claims/Yin_C_F0186_v47.md#area); non-i.i.d. `(L-off)+(D-trunc)` triangular-array almost-sure summability is tracked separately in [Yin_S_F0039](Yin_S_F0039.md#route).

## Next Discriminating Step and Decision Conditions

This route and both child routes ([Yin_S_F0036](Yin_S_F0036.md#route), [Yin_S_F0037](Yin_S_F0037.md#route)) are completed under [Yin_T_F0012_v3](../tasks/Yin_T_F0012_v3.md#contract).
Route all remaining triangular-array `(L-off)+(D-trunc)` almost-sure summability and necessity questions under [Yin_T_F0012_v4](../tasks/Yin_T_F0012_v4.md#contract) to [Yin_S_F0039](Yin_S_F0039.md#route).

## Evidence Pointers

- Cyclic linearization equivalence, clipped planar concentration, and all-polynomial completion: [Yin_C_F0186_v40](../claims/Yin_C_F0186_v40.md#argument), [Yin_C_F0186_v47](../claims/Yin_C_F0186_v47.md#area), [Yin_C_F0359_v1](../claims/Yin_C_F0359_v1.md#statement), [Yin_C_F0359_v2](../claims/Yin_C_F0359_v2.md#equivalence), and [Yin_L_F0061 v2](../ledger/Yin_L_F0061_v2.md#linearization-transfer).
- Unequal-border trims, finite-matrix residue detectors, and polynomial family progressions: [Yin_C_F0362_v1](../claims/Yin_C_F0362_v1.md#statement)–[Yin_C_F0362_v23](../claims/Yin_C_F0362_v23.md#decision-one-sided-product-reviewed), [Yin_C_F0363_v1](../claims/Yin_C_F0363_v1.md#statement)–[Yin_C_F0363_v4](../claims/Yin_C_F0363_v4.md#quotient), [Yin_C_F0366_v1](../claims/Yin_C_F0366_v1.md#statement), [Yin_C_F0367_v1](../claims/Yin_C_F0367_v1.md#statement)–[Yin_C_F0367_v4](../claims/Yin_C_F0367_v4.md#decision-two-powers-trims-reviewed), [Yin_C_F0377_v1](../claims/Yin_C_F0377_v1.md#decision-mixed-area-obstruction-reviewed), [Yin_L_F0069 v1](../ledger/Yin_L_F0069_v1.md#compression)–[Yin_L_F0069 v4](../ledger/Yin_L_F0069_v4.md#counterexample), [Yin_L_F0070 v1](../ledger/Yin_L_F0070_v1.md#quartic)–[Yin_L_F0070 v4](../ledger/Yin_L_F0070_v4.md#schur), [Yin_D_F0045](../drafts/Yin_D_F0045.md), and [Yin_R_F0377 v2](../audits/reviews/Yin_R_F0377_v2.md#commutator-cubic-detector).
