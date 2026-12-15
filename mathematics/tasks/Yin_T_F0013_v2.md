---
author: Yin
---

# Determinant limits, parity classification and Lindeberg conditions for matrix-valued affine Wigner pencils

This exploratory version reactivates and extends the [completed fixed-law dimension-limsup contract](Yin_T_F0013_v1.md#contract), which is resolved at its original scope by [Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#statement) with independent completion and post-completion reviews [Yin_R_F0389_v15](../audits/reviews/Yin_R_F0389_v15.md#all-affine-scalar-contracts) and [Yin_R_F0389_v16](../audits/reviews/Yin_R_F0389_v16.md#completed-determinant-chain).
The v1 contract, its completed decision and its fixed supporting chain remain preserved.

## Contract

### Exploratory objective

Investigate and determine the exact feasibility of two coupled extensions of [F0013 v1](Yin_T_F0013_v1.md#contract) for matrix-valued affine Hermitian Wigner pencils
\[
 L_N=A_0\otimes I_N+\sum_{j=1}^d A_j\otimes W_j^{(N)},\qquad
 L=A_0\otimes 1+\sum_{j=1}^d A_j\otimes s_j,\qquad
 \tau_m=\operatorname{tr}_m\otimes\tau,
\]
where \(d,m\ge 1\) and \(A_0,A_1,\ldots,A_d\in M_m(\mathbb C)\) are fixed independently of \(N\) (not necessarily selfadjoint, with \(A_0\) possibly singular or zero), and \(s_1,\ldots,s_d\) are freely independent centered semicircular elements of variance one in a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state \(\tau\):
1. weakening the identically distributed fixed-law Wigner entries to non-identically-distributed independent triangular arrays governed by off-diagonal Lindeberg conditions and relaxed diagonal negligibility conditions; and
2. strengthening the conclusion from the almost-sure upper limit \(\limsup_{N\rightarrow\infty}\frac{1}{mN}\log|\det L_N|=\log\Delta_{\tau_m}(L)\) to an exact blockwise parity dichotomy for ordinary limits \(\lim\), almost-sure convergence along all unobstructed dimensions, and \(L^p\) mean convergence of the finite-dimensional Fuglede--Kadison determinants \(\Delta_{mN}(L_N):=|\det L_N|^{1/(mN)}\).

Every candidate condition and strengthened conclusion below is posed as an explicit feasibility question: research must determine whether it holds across all fixed coefficient tuples or fails, proving each feasible regime and supplying a rigorous counterexample together with the sharp threshold or structural dichotomy wherever unrestricted feasibility fails.

<a id="input-model"></a>
### Exploratory triangular-array input model and conditions to test

Fix \(d\ge 1\).
On a common probability space, for each dimension \(N\ge 1\), form \(d\) independent \(N\times N\) Hermitian random matrices \(W_1^{(N)},\ldots,W_d^{(N)}\).
Within each matrix \(W_j^{(N)}\), the strict upper entries \(\{W_{j,ab}^{(N)}=\xi_{j,ab}^{(N)}/\sqrt N:1\le a<b\le N\}\) are complex random variables, the diagonal entries \(\{W_{j,aa}^{(N)}=\zeta_{j,aa}^{(N)}/\sqrt N:1\le a\le N\}\) are real random variables, the lower entries satisfy \(W_{j,ba}^{(N)}=\overline{W_{j,ab}^{(N)}}\), and all strict-upper and diagonal entries across \(1\le j\le d\) are mutually independent within dimension \(N\).
The entry distributions may vary arbitrarily with \((N,a,b)\), may be purely atomic, and need not have independent real and imaginary parts.
Retain the [fixed-law finite-variance baseline](Yin_T_F0013_v1.md#input-model) (\(\xi_{j,ab}^{(N)}\stackrel{d}{=}\xi_j\) with \(\mathbb E\xi_j=0\), \(\mathbb E|\xi_j|^2=1\), and \(\zeta_{j,aa}^{(N)}\stackrel{d}{=}\zeta_j\) with \(\mathbb E\zeta_j=0\), \(\mathbb E\zeta_j^2<\infty\)) as the reference submodel on which all strengthened conclusions in the next subsection must first be tested.

Beyond fixed laws, determine the feasibility of every condition in the following candidate hierarchy:

1. **Off-diagonal Lindeberg condition and heterogeneous entry geometry.**
   Assume \(\mathbb E\xi_{j,ab}^{(N)}=0\) and \(\mathbb E|\xi_{j,ab}^{(N)}|^2=1\) for all \(1\le j\le d\) and \(1\le a<b\le N\), together with the matrix-average off-diagonal Lindeberg condition: for every fixed \(\eta>0\) and each \(1\le j\le d\),
   \[
    \Lambda_{j,N}^{\mathrm{off}}(\eta)
    :=\frac{2}{N(N-1)}\sum_{1\le a<b\le N}
      \mathbb E\!\left[|\xi_{j,ab}^{(N)}|^2\mathbf 1\bigl(|\xi_{j,ab}^{(N)}|>\eta\sqrt N\bigr)\right]
    \longrightarrow 0
    \qquad (N\rightarrow\infty).
    \tag{L-off}
   \]
   Determine:
   - whether (L-off) suffices without imposing any uniformity or convergence condition on the entrywise pseudovariances \(\rho_{j,ab}^{(N)}:=\mathbb E\bigl[(\xi_{j,ab}^{(N)})^2\bigr]\) or entrywise support directions (allowing real, purely imaginary, oblique-line and planar entries to mix across \((a,b)\) and vary with \(N\)), or whether heterogeneous support geometry requires an additional structural hypothesis; and
   - parallel to the necessity direction of [BCH24, Theorem 1.1](../audits/literature/BCH24/Yin_U001.md#bch24-u001), for which coefficient tuples \((A_0,\ldots,A_d)\) the condition \(\Lambda_{j,N}^{\mathrm{off}}(\eta)\rightarrow 0\) on active colors is also **necessary** (almost surely or in probability) for determinant convergence.
2. **Relaxed diagonal negligibility without identical laws or diagonal Lindeberg conditions.**
   Test and determine the weakest feasible condition on the independent real diagonal arrays \(\{\zeta_{j,aa}^{(N)}:1\le a\le N\}\) among the candidates:
   - *(Uniform variance benchmark)* \(\mathbb E\zeta_{j,aa}^{(N)}=0\) and \(\sup_{N\ge 1}\frac{1}{N}\sum_{a=1}^N \mathbb E\bigl[(\zeta_{j,aa}^{(N)})^2\bigr]<\infty\);
   - *(Centered or uncentered truncated negligibility)* dropping uniform second moments (and testing whether \(\mathbb E\zeta_{j,aa}^{(N)}=0\) itself can be dropped) in favor of
     \[
      \frac{1}{N}\sum_{a=1}^N \mathbb E\min\!\left\{\frac{|\zeta_{j,aa}^{(N)}|^2}{N},\,1\right\}\longrightarrow 0
      \qquad (N\rightarrow\infty);
      \tag{D-trunc}
     \]
   - *(Logarithmic outlier control)* testing whether (D-trunc) alone permits rare exponentially large single-entry diagonal spikes that alter \(\frac{1}{mN}\log|\det L_N|\), and whether adjoining an explicit logarithmic tail condition such as \(\frac{1}{N}\sum_{a=1}^N\mathbb E\log^+\bigl(|\zeta_{j,aa}^{(N)}|/\sqrt N\bigr)\rightarrow 0\) (or a summable bound on large-diagonal counts) is necessary and sufficient;
   - *(Vanishing-variance transition on purely imaginary colors)* testing feasibility when active strict-upper entries lie on (or approach) the purely imaginary axis while \(\mathrm{Var}(\zeta_{j,aa}^{(N)})\rightarrow 0\) without vanishing identically, interpolating between the fixed positive-diagonal-variance regime of [Yin_C_F0385_v13](../claims/Yin_C_F0385_v13.md#statement) and the exact zero-diagonal skew regime of [Yin_C_F0385_v14](../claims/Yin_C_F0385_v14.md#statement).
3. **Cross-dimension coupling feasibility under triangular-array decay.**
   Determine whether almost-sure conclusions under bare qualitative decay \(\Lambda_{j,N}^{\mathrm{off}}(\eta)\rightarrow 0\) remain feasible for **arbitrary cross-size couplings** (as in the fixed-law contract), or whether arbitrarily slow Lindeberg decay separates **nested infinite-array couplings** and **independent-size couplings** from adversarial cross-size couplings; where bare decay fails under arbitrary couplings, identify the sharp quantitative decay or summability condition that restores arbitrary-coupling validity.

<a id="strengthened-conclusions"></a>
### Exploratory strengthened determinant conclusions to test

Use ordinary determinants and Fuglede--Kadison determinants including zero mass, with \(\log 0=-\infty\) and \(\exp(-\infty)=0\).
By [Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#statement), \(\log\Delta_{\tau_m}(L)=\tau_m\log|L|\) is finite if and only if no complex subspace \(U\subset\mathbb C^m\) satisfies \(\dim(A_0U+\cdots+A_dU)<\dim U\), and otherwise \(\det L_N=0\) identically for every \(N\) and \(\Delta_{\tau_m}(L)=0\).
Both on the fixed-law finite-variance baseline and across the feasible triangular-array regimes above, determine the feasibility of each of the following three strengthenings:

1. **Complete parity dichotomy upgrading \(\limsup\) to \(\lim\).**
   When \(\tau_m\log|L|>-\infty\), determine whether convergence of \(\frac{1}{mN}\log|\det L_N|\rightarrow\tau_m\log|L|\) in probability admits a complete necessary-and-sufficient blockwise parity classification:
   - Under fixed laws, test whether \(\frac{1}{mN}\log|\det L_N|\rightarrow\tau_m\log|L|\) in probability through **all** dimensions \(N\) if and only if no irreducible diagonal block in the unitary tight-subspace triangularization of \((A_0,\ldots,A_d)\) has odd auxiliary size \(q_a\) and falls into the exact alternating skew-symmetric class of [Yin_C_F0385_v14](../claims/Yin_C_F0385_v14.md#forms) and [Yin_C_F0186_v11](../claims/Yin_C_F0186_v11.md#scalar-affine-statement) (in which case \(\det L_N=0\) deterministically for every odd \(N\), while \(\frac{1}{2mK}\log|\det L_{2K}|\rightarrow\tau_m\log|L|\) in probability through all even dimensions \(2K\)).
   - Under non-identically-distributed triangular arrays, determine whether asymptotically vanishing symmetry-breaking perturbations of an odd-size alternating block can produce finite but non-convergent odd-dimensional normalized logarithms, and classify when the dimension-limsup equality \(\limsup_{N\rightarrow\infty}\frac{1}{mN}\log|\det L_N|=\tau_m\log|L|\) and the even-dimension limit still hold.
2. **Almost-sure convergence along all unobstructed dimensions.**
   Determine whether convergence in probability and dyadic almost-sure convergence upgrade to **almost-sure convergence along all unobstructed dimensions** \(N\in\mathcal N_{\mathrm{good}}\) (\(\mathcal N_{\mathrm{good}}=\mathbb N\) outside the odd-alternating obstruction and \(\mathcal N_{\mathrm{good}}=2\mathbb N\) inside it):
   - first in the fixed-law finite-variance model under arbitrary cross-size couplings, which by the [marginal coupling equivalence](../claims/Yin_C_F0190_v1.md#decision-coupling-criteria-reviewed) and the pathwise upper bound is equivalent to summability of the single-size lower-deviation probabilities
     \[
      \sum_{N\in\mathcal N_{\mathrm{good}}}
      \mathbb P\!\left(\frac{1}{mN}\log|\det L_N|<\tau_m\log|L|-\varepsilon\right)<\infty
      \qquad (\forall\varepsilon>0);
     \]
   - and second under the feasible triangular-array Lindeberg and diagonal conditions, comparing nested infinite-array couplings with arbitrary cross-size couplings.
3. **\(L^p\) mean convergence of normalized Fuglede--Kadison determinants.**
   Although discrete atomic laws obstruct fixed-shift expectation convergence \(\mathbb E\bigl[\frac{1}{mN}\log|\det L_N|\bigr]\rightarrow\tau_m\log|L|\) ([Yin_L_F0061_v1](../ledger/Yin_L_F0061_v1.md#discrete-expectation-obstruction)), determine the exact range of exponents \(p\in(0,\infty)\) — testing both \(0<p\le 2\) via \(\Delta_{mN}(L_N)^2\le\operatorname{tr}_{mN}(L_N^*L_N)\) and \(2<p<\infty\) without moments of order above two — for which
   \[
    \mathbb E\bigl|\Delta_{mN}(L_N)-\Delta_{\tau_m}(L)\bigr|^p\longrightarrow 0
    \qquad (N\in\mathcal N_{\mathrm{good}},\ N\rightarrow\infty)
   \]
   holds (including \(\Delta_{\tau_m}(L)=0\) across all \(N\)), both in the fixed-law finite-variance model and under the feasible triangular-array conditions.

### Scope, cross-Task interfaces and completion criteria

This Task keeps \(d,m\) and the matrix tuple \((A_0,\ldots,A_d)\) fixed as \(N\rightarrow\infty\), and retains selfadjoint Hermitian structure within each random input matrix \(W_j^{(N)}\); non-Hermitian elliptic inputs, \(N\)-dependent deterministic background matrices beyond \(A_0\otimes I_N\), non-unit variance profiles, and simultaneous probability-one events across uncountably many coefficient tuples lie outside this contract.
Positive results here transfer to prescribed-point scalar polynomial determinants in [Yin_T_F0014_v2](Yin_T_F0014_v2.md#contract) through the [exact word-chain linearization](../ledger/Yin_L_F0061_v2.md#linearization-transfer), whereas counterexamples on non-linearization pencils must be tested separately before inferring failure for scalar polynomials; planar spectral convergence remains the separate subject of [Yin_T_F0012_v4](Yin_T_F0012_v4.md#contract).

Completion of this exploratory Task requires a definitive mathematical resolution — with complete proofs for all feasible assertions, rigorous audited counterexamples and sharp threshold or dichotomy classifications for any candidate assertions that fail in unrestricted form, and an independent full-chain review covering the entire contract — that answers the feasibility of every explored condition in items 1--3 of the [input model](#input-model) and items 1--3 of the [strengthened conclusions](#strengthened-conclusions).
Settling individual sub-questions (such as the fixed-law all-dimension almost-sure and \(L^p\) upgrades, or the Lindeberg dimension-limsup before all-dimension almost-sure convergence) constitutes substantive intermediate progress at its responsible Claim or Ledger home without closing this exploratory contract prematurely.

## Current decision

[Selected decision](#decision-exploratory-lindeberg-and-limit-strengthening)

## Lifecycle and completion

### Decision exploratory-lindeberg-and-limit-strengthening

| Field | Value |
| --- | --- |
| date | 2026-12-15T10:52 |
| status | active |
| authority | Yin instructed reactivating F0012--F0014 as exploratory Tasks adopting the non-identically-distributed Lindeberg triangular-array relaxation and the determinant parity, all-unobstructed-dimension almost-sure, and L^p root-determinant strengthenings, requiring feasibility answers for all explored conditions. |
| reason | With the fixed-law dimension-limsup equality completed in Yin_T_F0013_v1 by Yin_C_F0385_v15, the decisive open matrix-pencil questions are whether the fixed-law hypothesis can be relaxed to off-diagonal Lindeberg and minimal diagonal negligibility conditions and how far limsup upgrades to an exact parity-classified limit, all-unobstructed-dimension almost-sure convergence, and L^p convergence of finite-dimensional Fuglede--Kadison determinants. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Exploratory feasibility and classification of off-diagonal Lindeberg and diagonal-negligibility triangular arrays, exact parity dichotomy, all-unobstructed-dimension almost-sure determinant limits, and L^p Fuglede--Kadison determinant convergence for matrix-valued affine Wigner pencils. |
| support | [Completed v1 fixed-law limsup resolution](Yin_T_F0013_v1.md#decision-original-affine-limsup-completed) | Proved fixed-law arbitrary-coupling dimension-limsup baseline and even-dimensional probability convergence. |
| support | [General fixed-law affine pencil theorem](../claims/Yin_C_F0385_v15.md#statement) | Unitary tight-subspace triangularization, shrunk-subspace dichotomy, and blockwise support classification under fixed finite-variance laws. |
| support | [Marginal coupling criteria](../claims/Yin_C_F0190_v1.md#decision-coupling-criteria-reviewed) | Equivalence between arbitrary-coupling almost-sure convergence and summable single-dimension deviation probabilities. |
| support | [Parity and discrete-expectation obstructions](../ledger/Yin_L_F0061_v1.md#real-affine-obstruction) | Odd-dimension skew-symmetric singularity and discrete fixed-shift logarithmic expectation divergence. |
| support | [Audited Lindeberg circular-law benchmark](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | Sufficiency and necessity of matrix-average Lindeberg conditions in the non-Hermitian i.i.d.-variance circular-law setting. |
