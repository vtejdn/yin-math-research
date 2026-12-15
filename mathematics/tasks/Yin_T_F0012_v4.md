---
author: Yin
---

# Brown measure convergence under Lindeberg conditions, matrix-rational extensions and stronger potential modes

This exploratory version reactivates and extends the [completed fixed-law scalar-polynomial Brown-measure contract](Yin_T_F0012_v3.md#contract), resolved at its original scope by [Yin_C_F0186_v47](../claims/Yin_C_F0186_v47.md#statement) with independent completion and post-completion reviews [Yin_R_F0190_v46](../audits/reviews/Yin_R_F0190_v46.md#all-supports-completion) and [Yin_R_F0190_v47](../audits/reviews/Yin_R_F0190_v47.md#postcompletion-whole-chain) (preserving also the earlier [completed GUE contracts](Yin_T_F0012_v2.md#contract)).
All earlier versions, completed decisions and fixed supporting chains remain preserved.

## Contract

### Exploratory objective

Investigate and determine the exact feasibility of weakening the input-entry hypotheses and strengthening the operator scope and convergence modes of [F0012 v3](Yin_T_F0012_v3.md#contract) across three coupled directions:
1. relaxing identically distributed fixed-law Hermitian Wigner entries to non-identically-distributed independent triangular arrays under off-diagonal Lindeberg conditions and minimal diagonal negligibility conditions;
2. extending the evaluated nonnormal operators from complex scalar polynomials \(P\in\mathbb C\langle x_1,\ldots,x_d\rangle\) to **matrix-valued polynomials** \(P\in M_m(\mathbb C)\langle x_1,\ldots,x_d\rangle\) and **noncommutative rational functions** evaluated on \(W^{(N)}=(W_1^{(N)},\ldots,W_d^{(N)})\) and on freely independent centered unit-variance semicircular elements \(s=(s_1,\ldots,s_d)\) in a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state \(\tau\); and
3. strengthening local planar \(L^1_{\mathrm{loc}}(\mathbb C)\) logarithmic-potential convergence and bounded-continuous weak Brown-measure convergence to **higher local \(L^q_{\mathrm{loc}}(\mathbb C)\) and expectation norm convergence** of logarithmic potentials together with **unbounded continuous test functions** and mean empirical spectral measures.

Every candidate hypothesis, regularity domain and strengthened convergence mode below is posed as an explicit feasibility question: research must determine whether it holds or fails, supplying complete proofs for all feasible regimes and rigorous counterexamples together with sharp threshold or domain classifications wherever unrestricted feasibility fails.

<a id="axis-a-lindeberg"></a>
### Axis A: Non-identically-distributed Wigner triangular arrays under Lindeberg and diagonal conditions

Use the non-identically-distributed independent Hermitian Wigner triangular-array framework \(W_1^{(N)},\ldots,W_d^{(N)}\) of [Yin_T_F0013_v2](Yin_T_F0013_v2.md#input-model), retaining the [fixed-law finite-variance model](Yin_T_F0012_v3.md#contract) as the reference baseline on which Axes B and C are first tested.
For scalar polynomials \(P_N=P(W^{(N)})\) (and subsequently across the feasible matrix-polynomial and rational classes of Axis B), determine the feasibility of every condition in the following input hierarchy:

1. **Off-diagonal Lindeberg sufficiency, heterogeneous entry geometry, and necessity.**
   Under centered unit-variance strict-upper entries (\(\mathbb E\xi_{j,ab}^{(N)}=0\), \(\mathbb E|\xi_{j,ab}^{(N)}|^2=1\)) satisfying the off-diagonal Lindeberg condition (L-off) of [Yin_T_F0013_v2](Yin_T_F0013_v2.md#input-model) (\(\Lambda_{j,N}^{\mathrm{off}}(\eta)\rightarrow 0\) for every \(\eta>0\)):
   - determine whether (L-off) suffices for local planar potential convergence and one-event full-sequence almost-sure weak convergence \(\mu_{P_N}\Rightarrow\mu_{P(s)}^{\mathrm{Br}}\) without any restriction on entrywise pseudovariances \(\rho_{j,ab}^{(N)}=\mathbb E\bigl[(\xi_{j,ab}^{(N)})^2\bigr]\), dependent real and imaginary parts, atoms, or mixed real/imaginary/oblique/planar supports varying across \((a,b)\) and \(N\); and
   - parallel to [BCH24, Theorem 1.1](../audits/literature/BCH24/Yin_U001.md#bch24-u001), determine for which polynomials \(P\) the off-diagonal Lindeberg condition \(\Lambda_{j,N}^{\mathrm{off}}(\eta)\rightarrow 0\) on genuinely active colors is also **necessary** (almost surely or in probability) for \(\mu_{P_N}\Rightarrow\mu_{P(s)}^{\mathrm{Br}}\) and for local planar potential convergence.
2. **Minimal diagonal negligibility and potential-versus-eigenvalue separation.**
   Without identical diagonal laws, uniform second moments, or diagonal Lindeberg conditions on the independent real diagonal arrays \(\{\zeta_{j,aa}^{(N)}:1\le a\le N\}\), determine the weakest feasible condition among uniform average variance, centered or uncentered truncated negligibility (D-trunc) (\(\frac{1}{N}\sum_{a=1}^N\mathbb E\min\{|\zeta_{j,aa}^{(N)}|^2/N,1\}\rightarrow 0\)), and additional logarithmic-outlier controls (\(\frac{1}{N}\sum_{a=1}^N\mathbb E\log^+(|\zeta_{j,aa}^{(N)}|/\sqrt N)\rightarrow 0\) or summable large-diagonal counts).
   In particular, determine whether one-event weak eigenvalue convergence \(\mu_{P_N}\Rightarrow\mu_{P(s)}^{\mathrm{Br}}\) and local planar logarithmic-potential convergence \(N^{-1}\log|\det(P_N-wI_N)|\rightarrow\tau\log|P(s)-w|\) share the **same** minimal diagonal condition or separate under rare large diagonal spikes (including nonnormal polynomial evaluations where a rank-one spike can perturb \(O(N)\) eigenvalues), and test vanishing-but-nonzero diagonal variances on purely imaginary colors.
3. **Cross-dimension coupling feasibility.**
   Determine whether one-event full-sequence almost-sure weak convergence under bare qualitative Lindeberg decay \(\Lambda_{j,N}^{\mathrm{off}}(\eta)\rightarrow 0\) holds for **arbitrary cross-size couplings**, or whether slow Lindeberg decay separates **nested infinite-array / independent-size couplings** from adversarial cross-size couplings (identifying the sharp quantitative rate needed when couplings are unrestricted).

<a id="axis-b-operators"></a>
### Axis B: Matrix-valued polynomials and noncommutative rational functions

Write \(\tau_m=\operatorname{tr}_m\otimes\tau\) on \(M_m(\mathcal M)\), and count finite-dimensional eigenvalues with algebraic multiplicity in \(\mu_{T_N}=\frac{1}{mN}\sum_{k=1}^{mN}\delta_{\lambda_k(T_N)}\) for \(T_N\in M_{mN}(\mathbb C)\).
Both on the fixed-law finite-variance baseline and under the feasible Lindeberg regimes of Axis A, determine the feasibility of:

1. **Matrix-valued polynomials.**
   For every fixed \(m\ge 1\) and every fixed \(P\in M_m(\mathbb C)\langle x_1,\ldots,x_d\rangle\) in selfadjoint indeterminates (for which \(P(s)-wI_m\) is automatically boundedly invertible whenever \(|w|>\|P(s)\|\), so \(w\mapsto\tau_m\log|P(s)-w|\) is subharmonic on \(\mathbb C\) and not identically \(-\infty\)), determine whether
   \[
    \frac{1}{mN}\log\bigl|\det\bigl(P(W^{(N)})-wI_{mN}\bigr)\bigr|
    \longrightarrow\tau_m\log|P(s)-w|
    \quad\text{in }L^1_{\mathrm{loc}}(\mathbb C),\qquad
    \mu_{P(W^{(N)})}\Longrightarrow\mu_{P(s)}^{\mathrm{Br}}
   \]
   hold almost surely through all dimensions \(N\) (with one probability-one event for all bounded continuous real planar test functions), including degenerate, reducible or nilpotent matrix-coefficient structures where \(P(s)-wI_m\) has nontrivial kernel atoms at isolated complex shifts.
2. **Noncommutative rational functions across candidate denominator regimes.**
   Let \(R\) be a fixed scalar or \(M_m(\mathbb C)\)-valued noncommutative rational expression in selfadjoint indeterminates, represented via a linear-pencil realization whose denominator block \(Q(x)\) is evaluated at \(s\) inside the affiliated \(*\)-algebra \(L^0(\mathcal M)\) (or \(M_q(L^0(\mathcal M))\)).
   Determine the exact feasibility boundary for finite-dimensional well-posedness and weak Brown-measure convergence \(\mu_{R(W^{(N)})}\Rightarrow\mu_{R(s)}^{\mathrm{Br}}\) across the three candidate denominator tiers:
   - **(R1) Free ellipticity (universal Hermitian full rank):** \(Q(X)\) is invertible at every Hermitian matrix tuple of every finite size ([Yin_C_F0186_v37](../claims/Yin_C_F0186_v37.md#statement)), so \(R(W^{(N)})\) is deterministically defined in every dimension \(N\);
   - **(R2) Bounded free invertibility:** \(Q(s)\) has a bounded inverse in \(M_q(\mathcal M)\) without universal finite-size invertibility — determine when \(Q(W^{(N)})\) is almost surely eventually invertible through all \(N\) (comparing rare discrete singularity events such as \(I_N-W_N\) with odd-dimension skew-symmetric blocks), and whether canonical regularization or pseudoinverse evaluation yields full-sequence almost-sure weak Brown convergence whenever exact finite-size invertibility fails on a subset of dimensions or events;
   - **(R3) Unbounded affiliated invertibility:** \(Q(s)\) is invertible in \(M_q(L^0(\mathcal M))\) with positive Fuglede--Kadison determinant \(\Delta_{\tau_q}(Q(s))>0\) (or more generally trivial kernel in \(M_q(L^0(\mathcal M))\)) while \(Q(s)^{-1}\) is unbounded (such as \(R(x)=x^{-1}\)) — determine whether empirical eigenvalue measures of unobstructed or regularized finite evaluations \(R(W^{(N)})\) still converge weakly to the affiliated Brown measure \(\mu_{R(s)}^{\mathrm{Br}}\) or fail.

<a id="axis-c-modes"></a>
### Axis C: Stronger planar potential modes and unbounded test functions

Unlike fixed-point logarithmic determinants ([Yin_L_F0061_v1](../ledger/Yin_L_F0061_v1.md#discrete-expectation-obstruction)), disk-integrated normalized logarithmic potentials \(U_N(w):=\frac{1}{mN}\log|\det(T_N-wI_{mN})|\) satisfy the deterministic lower bound \(\int_{|w|\le R}U_N(w)\,dA(w)\ge -\frac{\pi}{2}\) on every disk \(D_R=\{|w|\le R\}\), removing the discrete-atom \(-\infty\) expectation obstruction.
Both on the fixed-law finite-variance baseline and across the feasible regimes of Axes A and B, determine the exact feasibility of:

1. **Local \(L^q_{\mathrm{loc}}(\mathbb C)\) and expectation norm convergence of logarithmic potentials.**
   Determine all pairs of exponents \(q\in[1,\infty)\) and \(r\in(0,\infty)\) for which \(U_N\rightarrow U\) (\(U(w):=\tau_m\log|T-w|\)) holds:
   - almost surely in \(L^q_{\mathrm{loc}}(\mathbb C)\) through all dimensions \(N\); and
   - in expectation \(\mathbb E\bigl[\|U_N-U\|_{L^q(D_R)}^r\bigr]\rightarrow 0\) on every fixed disk \(D_R\) (testing in particular whether all \(1\le q<\infty\) and \(0<r<\infty\), or a finite moment cutoff in \((q,r)\), hold for degree-\(k\) polynomials under bare second moments / (L-off), and how heavy eigenvalue tails modify the feasible \((q,r)\) range in the rational tiers (R1)--(R3)).
2. **Unbounded continuous test functions and mean spectral measures.**
   Determine the exact growth classes of continuous real test functions \(\varphi:\mathbb C\rightarrow\mathbb R\) — testing logarithmic growth \(|\varphi(z)|\le C(1+\log^+|z|)^p\) (\(p>0\)) and power growth \(|\varphi(z)|\le C(1+|z|^r)\) (\(r>0\), including the threshold \(r=2/\deg P\) under bare second moments / (L-off) versus Wasserstein \(W_2\) / \(r=2\)) — for which:
   - one-event almost-sure convergence \(\int_{\mathbb C}\varphi\,d\mu_{T_N}\rightarrow\int_{\mathbb C}\varphi\,d\mu_T^{\mathrm{Br}}\) holds simultaneously across the test class; and
   - expectation convergence \(\mathbb E\left[\int_{\mathbb C}\varphi\,d\mu_{T_N}\right]\rightarrow\int_{\mathbb C}\varphi\,d\mu_T^{\mathrm{Br}}\) (in particular weak convergence of the mean empirical spectral measure \(\mathbb E[\mu_{T_N}]\Rightarrow\mu_T^{\mathrm{Br}}\)) holds or fails.

### Exclusions and completion criteria

Each operator \(P\) or \(R\) has fixed auxiliary dimension and fixed coefficients/structure as \(N\rightarrow\infty\); non-Hermitian elliptic random input arrays, \(N\)-dependent deterministic background matrices beyond \(I_N\), non-unit variance profiles, and a single probability-one event simultaneous over uncountably many coefficient tuples remain outside this contract (countable families such as \(\mathbb Q(i)\)-coefficient polynomials follow immediately by countable intersection whenever individual one-event convergence holds).

Completion of this exploratory Task requires definitively answering the feasibility of every candidate condition, denominator tier and convergence-mode strengthening in [Axis A](#axis-a-lindeberg), [Axis B](#axis-b-operators) and [Axis C](#axis-c-modes) — providing complete proofs for all feasible assertions, rigorous audited counterexamples together with sharp threshold or domain classifications wherever unrestricted feasibility fails, and an independent full-chain review covering the entire contract.
Resolving individual axes or benchmark sub-regimes (for example, fixed-law matrix polynomials and \(L^q_{\mathrm{loc}}\) expectation potentials, or scalar-polynomial Brown convergence under (L-off) before the affiliated rational tier (R3)) constitutes substantive intermediate progress at its responsible Claim or Ledger home without closing this exploratory contract prematurely.

## Current decision

[Selected decision](#decision-exploratory-lindeberg-rational-and-potential-modes)

## Lifecycle and completion

### Decision exploratory-lindeberg-rational-and-potential-modes

| Field | Value |
| --- | --- |
| date | 2026-12-15T10:52 |
| status | active |
| authority | Yin instructed reactivating F0012--F0014 as exploratory Tasks adopting the non-identically-distributed Lindeberg triangular-array relaxation (II-1), the determinant strengthenings (III-A), and the F0012 matrix-polynomial/rational and stronger potential/test-function extensions (III-B.1--2), requiring feasibility answers for all explored conditions. |
| reason | With fixed-law finite-variance scalar-polynomial Brown convergence completed in Yin_T_F0012_v3 by Yin_C_F0186_v47, the natural next frontier is to determine the exact feasibility of off-diagonal Lindeberg and minimal diagonal conditions (bridging to BCH24), extension from scalar polynomials to matrix-valued polynomials and noncommutative rational functions across bounded and affiliated denominator regimes, and planar L^q_loc / expectation potential and unbounded-test-function convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Exploratory feasibility and classification of Lindeberg and diagonal-negligibility Wigner triangular arrays, matrix-polynomial and noncommutative rational Brown-measure convergence, and L^q_loc / expectation potential and unbounded-test-function convergence modes. |
| support | [Completed v3 fixed-law Brown-measure resolution](Yin_T_F0012_v3.md#decision-original-brown-limit-completed) | Proved fixed-law finite-variance local planar L^1 potential convergence and one-event almost-sure weak Brown convergence for all scalar polynomials. |
| support | [Fixed-law Wigner Brown theorem](../claims/Yin_C_F0186_v47.md#statement) | Planar local L^1 ordinary-potential limit, summable bottom-singular-value integrated loss, and one-event weak convergence baseline. |
| support | [Free elliptic Wigner pencil theorem](../claims/Yin_C_F0186_v37.md#statement) | Full-sequence almost-sure and L^p logarithmic determinant convergence under universal finite-size Hermitian full rank, supplying the (R1) denominator baseline. |
| support | [Matrix-pencil exploratory input model](Yin_T_F0013_v2.md#input-model) | Shared triangular-array off-diagonal Lindeberg, diagonal negligibility, and cross-dimension coupling hierarchy. |
| support | [Audited Lindeberg circular-law benchmark](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | Sufficiency and necessity of matrix-average Lindeberg conditions for almost-sure circular-law convergence. |
