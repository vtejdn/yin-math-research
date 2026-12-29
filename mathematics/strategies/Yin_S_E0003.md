---
author: Yin
---
# Dyadic unitary squaring flows, block-Toeplitz Verblunsky window doubling, and amortized trajectory heights

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_E0002_v1](../tasks/Yin_T_E0002_v1.md#contract) | Operator-algebraic renormalization route exploiting basis-coordinate Walsh unitary squaring recurrences, bounded-rank block-Toeplitz Verblunsky window doubling, and amortized non-$D(G)$ trajectory heights toward Completion Criterion 1. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Bound C2207 dyadic unitary power-trace series and C2210/C2230 dyadic height-window compressions unconditionally via finite-support $\mathcal{B}$-coordinates, and remove the $D(G)\ge 0$ sign assumption from C2294/C2296 dyadic-recursion obstructions. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Operator-RG and multi-height Toeplitz secondary root for Yin_T_E0002_v1; run two low-cost discriminating probes (Walsh inversion-versus-shift dispersion and amortized C2294 Toeplitz deficit on C755's non-D(G) hyperbolic group H_p) before multi-round expansion. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Synthesizes C2207, C2210, C2230, and C2290–C2296 beyond C2209's basis-blind unitary-subring barrier and C2294/C2296's pre-assumed $D(G)\ge 0$ subspace-height hypothesis. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | Extends C406 bounded-rank Hankel boundary crossings and C676/C769 amortized pencil heights from single-cut realizations to dyadic window-doubling compressions $P^{[2^j]}$. |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Connects dyadic spectral recursion $U(X\oplus X)U^*=X^2\oplus e/2$ (C2292 and C2296) and local unitary Brown-disk repulsion (C2264) to quantitative finite-expression complexity barriers without $D(G)$. |

## Breakthrough Target and Mechanism

Break [C2209](../claims/Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions)'s basis-blind single-unitary congruence barrier and [C2294](../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights)/[C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion)'s $D(G)\ge 0$ sign barrier by coupling exact dyadic renormalization symmetries directly to the **finitely supported $\tau$-orthonormal basis coordinates $\mathcal{B}$** (also bridging toward near-unit Brown-measure repulsion in [Yin_T_E0004_v1](../tasks/Yin_T_E0004_v1.md#contract) and bounded-rank Hankel commutators in [Yin_T_E0003_v1](../tasks/Yin_T_E0003_v1.md#contract)):
1. **Walsh dyadic squaring inversion-versus-shift RG ([C2207](../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers))**: on the four-phase Walsh unitary $U=R_4 R_4'\in M_{128k}(2^{-12}\Lambda[\mathbb{Z}^4])$ with $-\mathcal{P}(B)\asymp\sum_{j\ge 0}(T_{2^j}-D)$ ($T_l=\mathrm{t}(U^l)>T_{ml}>D$), the reflection identity $(U^m)^*=R_4 U^m R_4$ with $m$-independent finite $\mathcal{B}$-support $S_4=\operatorname{supp}_{\mathcal{B}}(R_4)$ yields the exact Fourier RG recurrence
   \[
     T_{2^{j+1}}=\sum_{b\in\mathcal{B}}\mathrm{t}_{\mathbb{Z}^4}\bigl(A_j(b)A_j(b^{-1})\bigr)
     =\sum_{s_1,s_2\in S_4}\sum_{b\in\mathcal{B}}\mathrm{t}_{\mathbb{Z}^4}\bigl(A_j(b)\Phi(s_2)^* A_j(s_1^{-1}b s_2^{-1})^*\Phi(s_1)^*\bigr),
   \]
   coupling inversion $b\leftrightarrow b^{-1}$ (which fixes every $2$-torsion element $b=b^{-1}$ in [C1114](../claims/Yin_C_A1114_v1.md#statement) and [C2209](../claims/Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions) while moving every $b\ne 1$ on projectively torsion-free $\mathcal{B}$) with $4096^{2^j}$-integrality and Parseval conservation $\sum_{b\in\mathcal{B}}\lVert A_j(b)\rVert_{\mathrm{HS}}^2=128k$.
2. **Block-Toeplitz Szegő–Verblunsky dyadic window doubling ([C2210](../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) and [C2230](../claims/Yin_C_A2230_v1.md#decision-reviewed-height-displacements))**: compressing the unitary graph projection $P=\pi_{\ker L}$ ($L=[-(Dz+C),\ D+Cz]$, $T_0=(I-A^*A)(I+A^*A)^{-1}$) to dyadic height intervals $P^{[2^j]}=I_{2^j}P I_{2^j}$ keeps the boundary defect rank $\operatorname{rk}_{\mathcal{A}}(P^{[2^j]}(I_{2^j}-P^{[2^j]}))\le 2k$ **uniformly bounded across all $2^j\to\infty$** ([C406](../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings)) while telescoping $\Lambda_j:=L_-(P^{[2^j]})-r(A)\log 4=-\mathrm{t}\log(I-T_0^{2^{j+1}})$ via
   \[
     \Lambda_0=\Lambda_r+\sum_{j=0}^{r-1}(\Lambda_j-\Lambda_{j+1})
     =\Lambda_r+\sum_{j=0}^{r-1}\mathrm{t}\log\bigl(I+T_0^{2^{j+1}}\bigr),
     \qquad\lim_{r\to\infty}\Lambda_r=0\quad(\ker A=0).
   \]
3. **Amortized trajectory subspace heights without $D(G)$ ([C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights), [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height), [C2294](../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights), and [C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion))**: replace `C676`'s nonnegative $D(G)$ subspace height on length-$n$ Toeplitz trajectories $\mathcal{L}_n(\lambda)$ by amortized per-step deficit accounting (`C769`), exploiting the gap between super-exponential dyadic eigenvalue-height growth $\sum_{j=0}^J b_j 2^j\log 2$ and linear-in-$n$ Toeplitz pencil complexity to obstruct [C2292](../claims/Yin_C_A2292_v1.md#decision-reviewed-finite-chains) dyadic chains even when $D(G)$ fails ([C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples)).

## Central Obstruction and Key Open Points

- **Separating $T_{2^j}\asymp j^{-2}$ returns near $b=1$ from $j^{-1+\gamma}$ trapping**: on signed torsion-free $\mathbb{Z}\wr\mathbb{Z}$, identity-neighborhood returns still produce $T_{2^j}-D\asymp j^{-2}$, so bounding $\sum_j(T_{2^j}-D)$ via the Walsh RG map must couple $b\ne b^{-1}$ dispersion off $\{1\}$ with finite-support $4096^{2^j}$-integrality rather than forbidding near-identity concentration outright.
- **Per-window negative deficit scaling and affiliated-versus-rational realization**: naive letter counting in [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height) across a window of width $2^j$ charges $O(2^j k)$ negative deficit unless rank-$\le 2k$ boundary localization compresses the active deficit to $O(k)$ per doubling step, while bridging [C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) from rational-closure witnesses $X\in R_{\mathbb{C}}(G)$ to general affiliated chains $(X,C,V)\in\mathcal{N}(G*F_2)$ in [C2292](../claims/Yin_C_A2292_v1.md#decision-reviewed-finite-chains) remains open when $A$ has continuous spectrum.

## Next Discriminating Step and Decision Conditions

Run two focused probes before committing multi-round derivations:
1. **Probe 3A (Walsh RG inversion-versus-shift dispersion)**: compare the exact Fourier identity $A_j(b^{-1})=\sum_{s_1,s_2\in S_4}\Phi(s_2)^* A_j(s_1^{-1}b s_2^{-1})^*\Phi(s_1)^*$ on `C2207`'s unitary $U$ between `C1114`/`C2209`'s $2$-torsion input ($b=b^{-1}$) and a torsion-free scalar signed trinomial $A=1+\sigma_1 b_1+\sigma_2 b_2$.
2. **Probe 3B (Amortized boundary and Toeplitz deficit on non-$D(G)$ hyperbolic $H_p$)**: compute the actual negative determinant deficit of the length-$n$ Toeplitz trajectory $\mathcal{L}_n(\lambda)$ (`C2294`) and the rank-$\le 2k$ Verblunsky boundary reflection space $\operatorname{ran}(P^{[2^j]}(I_{2^j}-P^{[2^j]}))$ on [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples)'s torsion-free $\neg D(H_p)$ matrix $A$.
- **Continuation condition**: promote whichever half (`3A` or `3B`) shows bounded/summable per-step cost—specifically, if `Probe 3B` shows $O(n)$ (rather than super-exponential) negative deficit along $\mathcal{L}_n(\lambda)$ on $H_p$, immediately extend `C2294` and `C2296` unconditionally to non-$D(G)$ torsion-free hyperbolic groups.
- **Redirection condition**: if the negative deficit on `C755`'s $H_p$ scales as $O(2^j)$ across dyadic windows $P^{[2^j]}$, hand that exponentially growing deficit directly to [Yin_S_E0004](Yin_S_E0004.md#route) as a non-$D(G)$ torsion-free divergence cascade candidate and curtail `3B` on `Yin_S_E0003`.

## Evidence Pointers

- Positive dyadic unitary power traces, basis-blind unitary-subring congruences, local unitary logarithms, and Hankel/contraction delay equivalences: [L175](../ledger/Yin_L_A0175_v1.md#two-quantities-on-the-same-contraction), [C2087](../claims/Yin_C_A2087_v1.md#decision-reviewed-hankel-cost), [C2207](../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers), [C2209](../claims/Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions), [C2212](../claims/Yin_C_A2212_v1.md#decision-reviewed-loss-entropy), [C2264](../claims/Yin_C_A2264_v1.md#decision-reviewed-local-logarithms), and [C2290](../claims/Yin_C_A2290_v1.md#decision-reviewed-projection-delays).
- Bounded-rank Hankel crossings, logarithmic height compressions, dyadic right-translation displacements, diffuse-factor chains, and trajectory subspace heights: [C406](../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings), [C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height), [C2210](../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing), [C2230](../claims/Yin_C_A2230_v1.md#decision-reviewed-height-displacements), [C2292](../claims/Yin_C_A2292_v1.md#decision-reviewed-finite-chains), [C2294](../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights), and [C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion).
