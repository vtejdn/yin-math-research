---
author: Yin
---
# Dyadic unitary squaring flows, block-Toeplitz Verblunsky window doubling, and amortized trajectory heights

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_E0002_v1](../tasks/Yin_T_E0002_v1.md#contract) | E0002 was completed by the comparison on S4. Its obstruction leaves exact dyadic recursions at unbounded word length open. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Bound C2207 dyadic unitary power-trace series and C2210/C2230 dyadic height-window compressions unconditionally via finite-support group-basis (or monomial-basis $\mathcal{B}_0$) coordinates, and remove the $D(G)\ge 0$ sign assumption from C2294/C2296 dyadic-recursion obstructions. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Proposed for a separate A0006 assignment. Compare dyadic inversion and shift with the growth of the Toeplitz boundary cost. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Synthesizes C2207, C2210, C2230, and C2290–C2296 beyond C2209's basis-blind unitary-subring barrier and C2294/C2296's pre-assumed $D(G)\ge 0$ subspace-height hypothesis. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | Extends C406 bounded-rank Hankel boundary crossings and C676/C769 amortized pencil heights from single-cut realizations to dyadic window-doubling compressions $P^{[2^j]}$. |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Connects dyadic spectral recursion $U(X\oplus X)U^*=X^2\oplus e/2$ (C2292 and C2296) and local unitary Brown-disk repulsion (C2264) to quantitative finite-expression complexity barriers without $D(G)$. |

## Breakthrough Target and Mechanism

Work over an arithmetic monomial-basis tracial $*$-algebra $(\Lambda\subset\mathcal{A},\mathcal{B}_0,\tau)$ as in [Yin_T_E0002_v1](../tasks/Yin_T_E0002_v1.md#contract), where $\mathcal{B}_0\subset\mathcal{U}(\mathcal{A})$ is the $\tau$-orthonormal unitary monomial basis (written $\mathcal{B}_0$ to distinguish it from the locally indicable factor group $\mathcal{B}$ in `A0006`), projectively torsion-free means $b^n\notin\mathbb{C}\cdot 1$ for all $b\in\mathcal{B}_0\setminus\{1\}$ and $n\ge 1$, and in the untwisted group-ring case $\mathcal{B}_0=G$, $\Lambda=\mathbb{Z}[G]$, and $\Lambda[\mathbb{Z}^4]=\mathbb{Z}[G\times\mathbb{Z}^4]$.
Break [C2209](../claims/Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions)'s basis-blind single-unitary congruence barrier and [C2294](../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights)/[C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion)'s $D(G)\ge 0$ sign barrier by coupling exact dyadic renormalization symmetries directly to the **finitely supported $\tau$-orthonormal basis coordinates $\mathcal{B}_0$** (also bridging toward near-unit Brown-measure repulsion in [Yin_T_E0004_v1](../tasks/Yin_T_E0004_v1.md#contract) and bounded-rank Hankel commutators in [Yin_T_E0003_v1](../tasks/Yin_T_E0003_v1.md#contract)):
1. **Walsh dyadic squaring inversion-versus-shift RG ([C2207](../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers))**: on the four-phase Walsh unitary $U=R_4 R_4'\in M_{128k}(2^{-12}\Lambda[\mathbb{Z}^4])$ with $-\mathcal{P}(B)\asymp\sum_{j\ge 0}(T_{2^j}-D)$ ($T_l=\mathrm{t}(U^l)>T_{ml}>D$), the reflection identity $(U^m)^*=R_4 U^m R_4$ with $m$-independent finite $\mathcal{B}_0$-support $S_4=\operatorname{supp}_{\mathcal{B}_0}(R_4)$ yields the exact Fourier RG recurrence
   \[
     T_{2^{j+1}}=\sum_{b\in\mathcal{B}_0}\mathrm{t}_{\mathbb{Z}^4}\bigl(A_j(b)A_j(b^{-1})\bigr)
     =\sum_{s_1,s_2\in S_4}\sum_{b\in\mathcal{B}_0}\mathrm{t}_{\mathbb{Z}^4}\bigl(A_j(b)\Phi(s_2)^* A_j(s_1^{-1}b s_2^{-1})^*\Phi(s_1)^*\bigr),
   \]
   coupling inversion $b\leftrightarrow b^{-1}$ (which fixes every $2$-torsion element $b=b^{-1}$ in [C1114](../claims/Yin_C_A1114_v1.md#statement) and [C2209](../claims/Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions) while moving every $b\ne 1$ on projectively torsion-free $\mathcal{B}_0$) with $4096^{2^j}$-integrality and Parseval conservation $\sum_{b\in\mathcal{B}_0}\lVert A_j(b)\rVert_{\mathrm{HS}}^2=128k$.
2. **Block-Toeplitz Szegő–Verblunsky dyadic window doubling ([C2210](../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) and [C2230](../claims/Yin_C_A2230_v1.md#decision-reviewed-height-displacements))**: compressing the unitary graph projection $P=\pi_{\ker L}$ ($L=[-(Dz+C),\ D+Cz]$, $T_0=(I-A^*A)(I+A^*A)^{-1}$) to dyadic height intervals $P^{[2^j]}=I_{2^j}P I_{2^j}$ keeps the boundary defect rank $\operatorname{rk}_{\mathcal{A}}(P^{[2^j]}(I_{2^j}-P^{[2^j]}))\le 2k$ **uniformly bounded across all $2^j\to\infty$** ([C406 v1](../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings), [C406 v2](../claims/Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction)) while telescoping $\Lambda_j:=L_-(P^{[2^j]})-r(A)\log 4=-\mathrm{t}\log(I-T_0^{2^{j+1}})$ via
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

[The tests of E6](../claims/Yin_C_E0006_v1.md#definition-of-the-class-of-tests) allow arbitrary fixed marked balls and positive tolerances on signed products of the indicated resolvents.
The dyadic trajectories below use arbitrarily long words with exact relations.
The comparison does not settle their costs.

On a separate assignment, test the two proposals before expanding either one.

1. For the unitary in [C2207](../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers), compare the inversion formula for \(A_j(b^{-1})\) above on the inputs of [C1114](../claims/Yin_C_A1114_v1.md#statement) and [C2209](../claims/Yin_C_A2209_v1.md#statement) and on a torsion-free signed trinomial.
   A useful distinction would have to survive the odd-prime examples in [C2179](../claims/Yin_C_A2179_v1.md#statement), where inversion also has no nonidentity fixed point.
2. On the torsion-free hyperbolic example in [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), compare the negative determinant contribution of the length-\(n\) trajectory in [C2294](../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) with that of the boundary space of rank at most \(2k\).
   If a linear bound in \(n\) holds, check the exact uniformity needed to apply the recursion of [C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) without assuming \(D(G)\).
   If the cost still grows like the window width, check whether it comes from the same boundary term at successive scales before inferring any divergence.

## Evidence Pointers

- Positive dyadic unitary power traces, basis-blind unitary-subring congruences, local unitary logarithms, and Hankel/contraction delay equivalences: [L175](../ledger/Yin_L_A0175_v1.md#two-quantities-on-the-same-contraction), [C2087](../claims/Yin_C_A2087_v1.md#decision-reviewed-hankel-cost), [C2207](../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers), [C2209](../claims/Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions), [C2212](../claims/Yin_C_A2212_v1.md#decision-reviewed-loss-entropy), [C2264](../claims/Yin_C_A2264_v1.md#decision-reviewed-local-logarithms), and [C2290](../claims/Yin_C_A2290_v1.md#decision-reviewed-projection-delays).
- Bounded-rank Hankel crossings, logarithmic height compressions, dyadic right-translation displacements, diffuse-factor chains, and trajectory subspace heights: [C406 v1](../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings), [C406 v2](../claims/Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction), [C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height), [C2210](../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing), [C2230](../claims/Yin_C_A2230_v1.md#decision-reviewed-height-displacements), [C2292](../claims/Yin_C_A2292_v1.md#decision-reviewed-finite-chains), [C2294](../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights), and [C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion).
