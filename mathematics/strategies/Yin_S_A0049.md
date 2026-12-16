---
author: Yin
---

# Signed logarithmic-potential entropy, Gaussian-covariance duality, and amortized linear-pencil bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide individual determinant-class finiteness $\mathcal P_G(B)>-\infty$, fixed-size complexity bounds, and the generator linear-pencil specific potential-entropy rate $h_{\mathrm{pot}}(G;S)>-\infty$ across discrete and torsion-free groups via Gaussian-covariance duality, planar and torus subharmonic Riesz bounds, and amortized submodular heights. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Supply or refute microstate-free and sign-free $-C_{G,S} k$ linear-pencil logarithmic lower bounds and graph-of-groups permanence feeding complex rank continuity (C726) and algebraic-to-complex coefficient transfer (S24) on torsion-free groups. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Test $h_{\mathrm{pot}}(G;S)>-\infty$ and local subharmonic Riesz-mass bounds on the universal finitely presented torsion-free group $U$ and on representation-trivial two-generator torsion-free groups $V_*$ (C561). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Bidirectional microstate-free and sign-free potential-entropy route for A0006, A0001, and A0004; test whether the generator linear-pencil specific entropy rate $h_{\mathrm{pot}}(G;S)$ remains finite on the negative-determinant benchmark group $G_D$ (C462) and on $U$ (C480), develop amortized deficit heights extending C676 and C736 beyond $D(V)$, and pair Gaussian-covariance duality with planar subharmonic bounds at $t=0$. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#route) | Supplies the target linear-pencil bound $\mathcal P_G\ge -Ck$ needed by C726 for tracial-limit complex rank convergence and $\mathrm{DC}_{\overline{\mathbb Q}}(G)$ without requiring $D(G)$. |
| feedback | [Yin_S_A0035](Yin_S_A0035.md#route) | Complements positive-time free-Itô liberation smoothing on $[t_0,\infty)$ with static variational, subharmonic, and arithmetic bounds at $t=0$ where Fack--Kosaki singular-number perturbation blocks pure norm continuity. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | Generalizes the C676 nonnegative submodular height characterization of $D(G)$ to amortized heights carrying a per-coordinate deficit rate on groups where $D(G)$ fails or is unknown. |
| feedback | [Yin_S_A0042](Yin_S_A0042.md#route) | Extends the C691 free-sum variational saddle point and C736 scalar-coefficient-independent graph-of-groups bound beyond $D$-positive vertex groups. |

## Current question and mechanism

Because $\mathcal P_G(B)\ge 0$ fails even on torsion-free groups and is unbounded below at fixed size on $G_D$ ([C462](../claims/Yin_C_A0462_v1.md#statement)), while uniform bounds $-C_G k\log(2+\|B\|_{\ell^1})$ across growing matrix sizes fail on the finitely presented torsion-free universal group $U$ ([C478](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss), [C480](../claims/Yin_C_A0480_v1.md#statement)), no nonnegative counting entropy can equal $\mathcal P_G$ across general discrete groups.
Instead, $\mathcal P_G$ acts as a signed continuous relative entropy valued in $[-\infty,\infty)$, analogous to Voiculescu's passage from microstate free entropy $\chi$ (restricted to hyperlinear algebras) to microstate-free $\chi^*$.

For a finitely generated discrete group $G$ with finite generating set $S=\{g_1,\ldots,g_r\}$, define the generator linear-pencil specific potential-entropy rate
\[
 h_{\mathrm{pot}}(G;S)
 :=\inf_{k\ge 1,\;A_0,\ldots,A_r\in M_k(\mathbb Z)}\frac{1}{k}\,\mathcal P_G\!\Bigl(A_0+\sum_{i=1}^r A_i g_i\Bigr)\in[-\infty,0].
\]
This invariant isolates a sharp intermediate regime between $D(G)$ ($h_{\mathrm{pot}}(G;S)=0$) and individual determinant-class finiteness $\mathrm{DC}_{\mathbb Z}(G)$:
- Every word matrix $B_0\in M_{k_0}(\mathbb ZG)$ reduces via unitriangular step-by-step word linearization (with auxiliary dimension growing linearly in word-support length and independently of integer scalar coefficient magnitudes, preserving $\mathcal P_G$ identically; cf.\ [C637](../claims/Yin_C_A0637_v1.md#statement) and [C736](../claims/Yin_C_A0736_v1.md#statement)) to a degree-one integral pencil over $S$, so $h_{\mathrm{pot}}(G;S)>-\infty$ unconditionally implies $\mathrm{DC}_{\mathbb Z}(G)$ and, by [C726](../claims/Yin_C_A0726_v1.md#statement), implies $\mathrm{DC}_{\overline{\mathbb Q}}(G)$ together with complex polynomial rank and kernel-projection moment convergence along tracial limits.
- Conversely, linearizing the Hensel powers of [C462](../claims/Yin_C_A0462_v1.md#statement) or the multi-prime products of [C478](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) and [C480](../claims/Yin_C_A0480_v1.md#statement) onto fixed generators $S$ inflates the linearized matrix dimension $k$ proportionally to the word-support complexity, so none of those counterexamples refutes $h_{\mathrm{pot}}(G;S)>-\infty$ without an explicit subword-length compression check.

Three microstate-free mechanisms target $h_{\mathrm{pot}}(G;S)$ and individual determinant class $\mathcal P_G(B)>-\infty$ in both proof and refutation directions:

1. **Gaussian-covariance variational duality and Gram--Schur scalarization in $D_{\mathbb Q}(G)$.**
   By [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), individual determinant-class finiteness across all discrete groups (or across all torsion-free groups) reduces unconditionally to injective positive integral Gram matrices $A=W^*W\in M_k(\mathbb ZG)$.
   By trace concavity of $\log$ on $(\mathcal N(G),\tau_G)$, every injective $A\in M_k(\mathcal N(G))_+$ satisfies the exact Gaussian differential-entropy identity
   \[
    \mathcal P_G(A)=\operatorname{Tr}_G\log A
    =\inf_{\substack{C\in M_k(\mathcal N(G))_+\text{ invertible}\\ \operatorname{Tr}_G(AC)=k}}\bigl(-\operatorname{Tr}_G\log C\bigr).
   \]
   Furthermore, iterative $1\times 1$ Gram--Schur elimination on $A+\varepsilon I_k$ as $\varepsilon\downarrow 0^+$ decomposes $\mathcal P_G(A)=\sum_{j=1}^k\tau_G\log S_j(0)$ into $k$ bounded positive scalars $S_j(0)\in D_{\mathbb Q}(G)\cap\mathcal N(G)_+$ invertible in $U_G=L^0(\mathcal N(G))$ (cf.\ [C516](../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension)).
   This reduction to a single rational-closure scalar $x\in D_{\mathbb Q}(G)\cap\mathcal N(G)_+$ removes matrix-size coupling and isolates the scalar small-spectrum tail, while the core difficulty of controlling deep singular-value tails without microstates survives inside $D_{\mathbb Q}(G)$: in the refutation direction, the infimum over test covariances $C_n$ gives a direct certificate for $\mathcal P_G(A)=-\infty$ without computing the spectral measure of $A$, whereas in the positive direction it pairs with finite-base saddle-point compressions ([C691](../claims/Yin_C_A0691_v1.md#statement)).
2. **Amortized submodular deficit heights extending [C676](../claims/Yin_C_A0676_v1.md#statement) and [C736](../claims/Yin_C_A0736_v1.md#statement) beyond $D(G)$.**
   Relaxing the zero-deficit inequality of [C676](../claims/Yin_C_A0676_v1.md#statement) to an amortized submodular height $h(W)\ge 0$ on rational regular subspaces carrying a bounded deficit rate $\kappa\ge 0$ on degree-one integral generator pencils $T=A_0+\sum_{i=1}^r A_i g_i$,
   \[
    h\bigl(\ker(T|_W)\bigr)+h(TW)-h(W)\le\mathcal P_G(TP_W)+\kappa\,d(W),
   \]
   unlocks the height and free-sum machinery of [S41](Yin_S_A0041.md#route) and [S42](Yin_S_A0042.md#route) on groups violating $D(G)$.
   In particular, combining amortized vertex heights with the [C691](../claims/Yin_C_A0691_v1.md#statement) free-sum formula and [C736](../claims/Yin_C_A0736_v1.md#statement) chain-elimination trick tests whether $h_{\mathrm{pot}}(G;S)>-\infty$ persists across free products, HNN towers, and amenable-edge graphs of groups even when vertex groups have $h_{\mathrm{pot}}(V;S_V)<0$.
3. **Planar and torus subharmonic potential bounds versus pointwise arithmetic Riesz singularities.**
   Motivated by planar local-$L^1$ potential bounds in random-matrix Brown-measure theory ([Yin_T_F0012_v4](../tasks/Yin_T_F0012_v4.md#axis-c-modes), [C_F0186 v47](../claims/Yin_C_F0186_v47.md#statement)) and the Haar-versus-Baire dichotomy of [C635](../claims/Yin_C_A0635_v1.md#statement), the Brown potential $U_B(w):=(\operatorname{Tr}_k\otimes\tau_G)\log|B-wI_k|$ satisfies the deterministic disk-average lower bound $\int_{|w|\le R}U_B(w)\,dA(w)\ge -\frac{\pi k}{2}$ unconditionally on every discrete group $G$.
   By the subharmonic Poisson--Jensen formula (both on the spectral plane $w\in\mathbb C$ and on central torus lifts $G\times\mathbb Z^r$), any failure of $\mathcal P_G(B)>-\infty$ or $h_{\mathrm{pot}}(G;S)>-\infty$ requires locally non-integrable logarithmic Riesz-mass concentration at the arithmetic base point $w=0$ (or $\boldsymbol{\zeta}=\mathbf 1$), where $\mathbb ZG$ Hilbert--Schmidt lattice norms $\operatorname{Tr}_G(Q(A)^*Q(A))\in\mathbb Z_{\ge 1}$ (which already force finite algebraic spectrum whenever $\|A\|<4$ by Fekete--Szegő capacity) and multivariable noncommutative word derivatives constrain small-spectrum mass.

## Inputs and obstructions

Verified inputs are [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C462](../claims/Yin_C_A0462_v1.md#statement), [C480](../claims/Yin_C_A0480_v1.md#statement), [C516](../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), [C563](../claims/Yin_C_A0563_v1.md#decision-reviewed-sampling-sections), [C635](../claims/Yin_C_A0635_v1.md#statement), [C637](../claims/Yin_C_A0637_v1.md#statement), [C676](../claims/Yin_C_A0676_v1.md#statement), [C691](../claims/Yin_C_A0691_v1.md#statement), [C726](../claims/Yin_C_A0726_v1.md#statement), and [C736](../claims/Yin_C_A0736_v1.md#statement).
Two obstructions govern the boundary of this route:
- First, on the universal finitely presented torsion-free group $U$, [C480](../claims/Yin_C_A0480_v1.md#statement) achieves $\mathcal P_U(A_N)\le -k_N N/4$ with $N^2<k_N\le N^{1242}$ and $\|A_N\|_{\ell^1}\le N^{10000}$ via embedded direct powers $K^l\hookrightarrow U$; if the word lengths of the embedded generators of $K^l$ inside $U$ admit a unitriangular linearization onto the fixed generators of $U$ of total dimension $k'_N=o(k_N N)$, then $h_{\mathrm{pot}}(U;S_U)=-\infty$ already fails on $U$, whereas $k'_N\gtrsim k_N N$ identifies an exact word-length barrier protecting $h_{\mathrm{pot}}(U;S_U)>-\infty$.
- Second, single-variable integer polynomial tests $\operatorname{Tr}_G(Q(A)^2)\ge 1$ cease to constrain sparse dyadic tails once $\|A\|\ge 4$ (as witnessed in the rank completion by `C534`), so positive lower bounds at $\|A\|\ge 4$ must genuinely use finite word-support noncommutativity or graph-of-groups decomposition rather than univariate spectral capacity alone.

## Next step and decision conditions

1. **Benchmark test of $h_{\mathrm{pot}}(G;S)$ on $G_D$ ([C462](../claims/Yin_C_A0462_v1.md#statement)) and word-length audit of $U$ ([C480](../claims/Yin_C_A0480_v1.md#statement)).**
   Compute the unitriangular linearized dimension $k'_N$ of the [C480](../claims/Yin_C_A0480_v1.md#statement) sequence $A_N$ over the fixed generating set of $U$ (via the `C413` embedding $K^l\hookrightarrow U$), and test on $G_D$ ([C462](../claims/Yin_C_A0462_v1.md#statement)) and the negative-determinant central extensions of [S48](Yin_S_A0048.md#route) whether $h_{\mathrm{pot}}(G;S)>-\infty$ holds or diverges to $-\infty$.
   Refuting $h_{\mathrm{pot}}(U;S_U)>-\infty$ immediately rules out universal $-Ck$ linear-pencil hypotheses in [S24](Yin_S_A0024.md#route) and feeds [C563](../claims/Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) section-sampling toward an individual $\mathcal P=-\infty$ candidate; proving $h_{\mathrm{pot}}(G_D;S)>-\infty$ confirms that $h_{\mathrm{pot}}>-\infty$ strictly survives failure of $D(G)$ while driving [C726](../claims/Yin_C_A0726_v1.md#statement).
2. **Amortized deficit-height equivalence and free-product / graph-of-groups permanence without $D(V)$.**
   Test whether $h_{\mathrm{pot}}(G;S)\ge -\kappa$ is equivalent to an amortized submodular height on $R_{\mathbb Q}(G)$-subspaces extending [C676](../claims/Yin_C_A0676_v1.md#statement), and determine via [C691](../claims/Yin_C_A0691_v1.md#statement) and [C736](../claims/Yin_C_A0736_v1.md#statement) whether $h_{\mathrm{pot}}(V;S_V)>-\infty$ (or $\mathrm{DC}_{\mathbb Z}(V)$) passes from vertex groups $V$ failing $D(V)$ to free products $V_1*V_2$ and amenable-edge graphs of groups.
3. **Gaussian-covariance test states and fixed-size subharmonic Riesz bounds.**
   Formalize the Gram--Schur scalarization equivalence $\mathrm{DC}_{\mathbb Z}(G)\Longleftrightarrow \forall x\in D_{\mathbb Q}(G)\cap\mathcal N(G)_+\cap U_G^\times,\;\tau_G\log x>-\infty$; test high-entropy trial covariances $C_n\in M_k(\mathcal N(G))_+$ with $\operatorname{Tr}_G(W^*WC_n)\le k$ on candidate divergence groups, and pair disk/torus Poisson--Jensen bounds with Fack--Kosaki singular-number truncation to bridge the $t\in[0,t_0(\varepsilon)]$ boundary layer of [S35](Yin_S_A0035.md#route).
