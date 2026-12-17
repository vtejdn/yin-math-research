---
author: Yin
---
# Test a Singular Sandwich Change of Generators

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_F0001_v1](../tasks/Yin_T_F0001_v1.md#yin_t_f0001) | Construct a bounded selfadjoint tuple with bounded duals whose affiliated rational output in M has finite-rank dual commutators yet lies outside the bounded scalar division closure; completed by Yin_C_F0012. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Completed counterexample route resolving the original Yin_T_F0001_v1 bounded-rationality conjecture in the negative via Yin_C_F0012. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_F0005](Yin_S_F0005.md#route) | Emerged from Yin_S_F0005's two-state observability test by turning unbounded hidden states of a singular sandwich tuple into an explicit bounded-dual counterexample. |

<a id="s_f0006"></a>
## Breakthrough Target and Mechanism

Emerging from the two-state observability failure in [Yin_S_F0005](Yin_S_F0005.md#route), this route formed a singular sandwich tuple $(h,hbh)$ from a positive operator $h$ whose spectrum approaches $0$ (with density $4t^3\,\mathrm dt$) and a free semicircular element $b$, so that $b=h^{-1}(hbh)h^{-1}\in M$ is affiliated rational with unbounded hidden states.
In [Yin_C_F0012](../claims/Yin_C_F0012_v1.md#yin_c_f0012), realizing $(h,hbh)$ via a triangular kernel with uniformly bounded row $L^2$ norms on a relative Fock space constructs bounded normalized dual operators on $L^2(M,\tau)$ for which $[D_i,b]$ has finite rank, while spectral subspaces on which both $h$ and $hbh$ are arbitrarily small in operator norm keep $b$ at positive norm distance from $C^*(1,h,hbh)$ and hence outside $\operatorname{Div}_M\mathbb C\langle h,hbh\rangle$.

## Central Obstruction and Key Open Points

All original refutation obligations under [Yin_T_F0001_v1](../tasks/Yin_T_F0001_v1.md#yin_t_f0001) are discharged, with distinct review scopes recorded for the original-contract integration ([Yin_R_F0054](../audits/reviews/Yin_R_F0054_v1.md#completion-finding-and-verification-boundaries)), the main counterexample proof ([Yin_R_F0056](../audits/reviews/Yin_R_F0056_v1.md#main-counterexample-finding)), and the later Section 8 extension ([Yin_R_F0082](../audits/reviews/Yin_R_F0082_v1.md#current-bh-extension)).
Simpler quadratic selfadjoint counterexamples (`(h,\operatorname{Re}(hz),\operatorname{Im}(hz))` in [Yin_C_F0012 v3](../claims/Yin_C_F0012_v3.md#statement)) and two-generator quadratic boundaries ([Yin_C_F0369](../claims/Yin_C_F0369_v1.md#statement)) are tracked separately under paused [Yin_S_F0013](Yin_S_F0013.md#route).

## Next Discriminating Step and Decision Conditions

No further action is required on this completed route.
Subsequent positive regularity and bounded-reconstruction criteria must include hypotheses excluding singular sandwich degeneracies such as [Yin_C_F0012](../claims/Yin_C_F0012_v1.md#yin_c_f0012).

## Evidence Pointers

- Singular-sandwich counterexample and quadratic variant: [Yin_C_F0012](../claims/Yin_C_F0012_v1.md#current-assessment) and [Yin_C_F0012 v3](../claims/Yin_C_F0012_v3.md#statement).
- Reviews and contract audits: [Yin_R_F0054](../audits/reviews/Yin_R_F0054_v1.md#completion-finding-and-verification-boundaries), [Yin_R_F0056](../audits/reviews/Yin_R_F0056_v1.md#main-counterexample-finding), [Yin_R_F0056 v3](../audits/reviews/Yin_R_F0056_v3.md#quadratic-selfadjoint-finding), and [Yin_R_F0082](../audits/reviews/Yin_R_F0082_v1.md#current-bh-extension).
