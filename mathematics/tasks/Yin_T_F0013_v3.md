---
author: Yin
---

# Determinant limits, parity classification and Lindeberg conditions for matrix-valued affine Wigner pencils

This version refines the completion boundary of the [exploratory reactivation contract](Yin_T_F0013_v2.md#contract), while preserving both [Yin_T_F0013_v2](Yin_T_F0013_v2.md#contract) and the [completed fixed-law dimension-limsup contract](Yin_T_F0013_v1.md#contract) intact in fixed history.
The original v1 contract remains resolved at its stated scope by [Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#statement) under independent reviews [Yin_R_F0389_v15](../audits/reviews/Yin_R_F0389_v15.md#all-affine-scalar-contracts) and [Yin_R_F0389_v16](../audits/reviews/Yin_R_F0389_v16.md#completed-determinant-chain).
Per human authorization on 2026-12-16, completion of this exploratory Task is scoped to universal model-wide feasibility answers across all candidate conditions and strengthenings, complete proofs of all fixed-law strengthenings, and rigorous counterexamples paired with sharp benchmark threshold, diagonal-offset and bordered-minor characterizations wherever unrestricted triangular-array feasibility fails, without requiring an exhaustive tuple-by-tuple algebraic classification over arbitrary multi-color tuples \((A_0,\ldots,A_d)\) of accidental single-level Lindeberg sufficiency or necessity.

## Contract

### Exploratory objective

Investigate and determine the exact model-wide feasibility of two coupled extensions of [F0013 v1](Yin_T_F0013_v1.md#contract) for matrix-valued affine Hermitian Wigner pencils
\[
 L_N=A_0\otimes I_N+\sum_{j=1}^d A_j\otimes W_j^{(N)},\qquad
 L=A_0\otimes 1+\sum_{j=1}^d A_j\otimes s_j,\qquad
 \tau_m=\operatorname{tr}_m\otimes\tau,
\]
where \(d,m\ge 1\) and \(A_0,A_1,\ldots,A_d\in M_m(\mathbb C)\) are fixed independently of \(N\) (not necessarily selfadjoint, with \(A_0\) possibly singular or zero), and \(s_1,\ldots,s_d\) are freely independent centered semicircular elements of variance one in a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state \(\tau\):
1. weakening the identically distributed fixed-law Wigner entries to non-identically-distributed independent triangular arrays governed by off-diagonal Lindeberg conditions and relaxed diagonal negligibility conditions; and
2. strengthening the conclusion from the almost-sure upper limit \(\limsup_{N\rightarrow\infty}\frac{1}{mN}\log|\det L_N|=\log\Delta_{\tau_m}(L)\) to an exact blockwise parity dichotomy for ordinary limits \(\lim\), almost-sure convergence along all unobstructed dimensions, and \(L^p\) mean convergence of the finite-dimensional Fuglede--Kadison determinants \(\Delta_{mN}(L_N):=|\det L_N|^{1/(mN)}\).

Every candidate condition and strengthened conclusion below is posed as a universal feasibility question across the stated model: research must determine whether it holds across all fixed coefficient tuples or fails, proving every universally feasible regime and supplying a rigorous counterexample together with a sharp benchmark threshold, diagonal-offset criterion or structural minor dichotomy wherever unrestricted feasibility fails.

<a id="input-model"></a>
### Exploratory triangular-array input model and conditions to test

Fix \(d\ge 1\).
On a common probability space, for each dimension \(N\ge 1\), form \(d\) independent \(N\times N\) Hermitian random matrices \(W_1^{(N)},\ldots,W_d^{(N)}\).
Within each matrix \(W_j^{(N)}\), the strict upper entries \(\{W_{j,ab}^{(N)}=\xi_{j,ab}^{(N)}/\sqrt N:1\le a<b\le N\}\) are complex random variables, the diagonal entries \(\{W_{j,aa}^{(N)}=\zeta_{j,aa}^{(N)}/\sqrt N:1\le a\le N\}\) are real random variables, the lower entries satisfy \(W_{j,ba}^{(N)}=\overline{W_{j,ab}^{(N)}}\), and all strict-upper and diagonal entries across \(1\le j\le d\) are mutually independent within dimension \(N\).
The entry distributions may vary arbitrarily with \((N,a,b)\), may be purely atomic, and need not have independent real and imaginary parts.
Retain the [fixed-law finite-variance baseline](Yin_T_F0013_v1.md#input-model) (\(\xi_{j,ab}^{(N)}\stackrel{d}{=}\xi_j\) with \(\mathbb E\xi_j=0\), \(\mathbb E|\xi_j|^2=1\), and \(\zeta_{j,aa}^{(N)}\stackrel{d}{=}\zeta_j\) with \(\mathbb E\zeta_j=0\), \(\mathbb E\zeta_j^2<\infty\)) as the reference submodel on which all strengthened conclusions in the next subsection must first be settled across every fixed coefficient tuple.

Beyond fixed laws, determine the universal feasibility of every condition in the following candidate hierarchy:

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
   - whether (L-off) suffices universally across fixed coefficient tuples with non-shrunk free determinant (even when diagonals vanish or have bounded variance, or when entrywise pseudovariances \(\rho_{j,ab}^{(N)}:=\mathbb E\bigl[(\xi_{j,ab}^{(N)})^2\bigr]\) and support directions vary arbitrarily), or fails and requires an explicit structural or bordered-minor criterion; and
   - parallel to the necessity direction of [BCH24, Theorem 1.1](../audits/literature/BCH24/Yin_U001.md#bch24-u001), whether \(\Lambda_{j,N}^{\mathrm{off}}(\eta)\rightarrow 0\) on active colors is universally **necessary** (almost surely or in probability) for prescribed-level determinant convergence, establishing necessity on natural factorized benchmark classes and providing a rigorous counterexample where single-level determinant convergence holds while (L-off) fails completely, without requiring an arbitrary multi-color tuple-by-tuple necessity or accidental-sufficiency classification.
2. **Relaxed diagonal negligibility without identical laws or diagonal Lindeberg conditions.**
   Test and determine the feasibility and sharp boundaries on the independent real diagonal arrays \(\{\zeta_{j,aa}^{(N)}:1\le a\le N\}\) across the candidates:
   - *(Uniform or normalized variance benchmarks)* \(\mathbb E\zeta_{j,aa}^{(N)}=0\) with \(\sup_{N\ge 1}\frac{1}{N}\sum_{a=1}^N \mathbb E\bigl[(\zeta_{j,aa}^{(N)})^2\bigr]<\infty\), as well as the weaker uncentered normalized second-moment bound \(\sup_{N\ge 1}\frac{1}{N}\sum_{a=1}^N\sum_{j=1}^d\mathbb E|W_{j,aa}^{(N)}|^2<\infty\);
   - *(Centered or uncentered truncated negligibility)* dropping uniform second moments and testing whether centering \(\mathbb E\zeta_{j,aa}^{(N)}=0\) itself can be dropped under
     \[
      \frac{1}{N}\sum_{a=1}^N \mathbb E\min\!\left\{\frac{|\zeta_{j,aa}^{(N)}|^2}{N},\,1\right\}\longrightarrow 0
      \qquad (N\rightarrow\infty);
      \tag{D-trunc}
     \]
   - *(Logarithmic outlier control)* testing whether (D-trunc) — and even adjoining vanishing average expected positive logarithm \(\frac{1}{N}\sum_{a=1}^N\mathbb E\log^+\bigl(|\zeta_{j,aa}^{(N)}|/\sqrt N\bigr)\rightarrow 0\) — still permits rare single-entry diagonal spikes that alter \(\frac{1}{mN}\log|\det L_N|\) or \(\mathbb E[\Delta_{mN}(L_N)^p]\), and identifying the exact uncentered diagonal logarithmic offset and necessary-and-sufficient probability, almost-sure and \(L^p\) root-moment diagonal criteria on unobstructed benchmark and sparse-direction/column pencils;
   - *(Vanishing-variance transition on purely imaginary colors)* determining feasibility and the exact odd-dimension asymptotic transition scale when active strict-upper entries lie on (or approach) the purely imaginary axis while diagonal or off-diagonal symmetry-breaking amplitudes tend to zero without vanishing identically, interpolating between [Yin_C_F0385_v13](../claims/Yin_C_F0385_v13.md#statement) and [Yin_C_F0385_v14](../claims/Yin_C_F0385_v14.md#statement).
3. **Cross-dimension coupling feasibility under triangular-array decay.**
   Determine whether almost-sure determinant conclusions under qualitative decay \(\Lambda_{j,N}^{\mathrm{off}}(\eta)\rightarrow 0\) and controlled diagonals remain equivalent to probability or dimension-limsup guarantees across **arbitrary cross-size couplings** (as in the fixed-law model), or whether triangular arrays separate probability, dimension-limsup, sparse-subsequence, coupling-specific almost-sure and arbitrary-coupling all-size almost-sure regimes; where unrestricted arbitrary-coupling equivalence fails, establish sharp benchmark summability thresholds.

<a id="strengthened-conclusions"></a>
### Exploratory strengthened determinant conclusions to test

Use ordinary determinants and Fuglede--Kadison determinants including zero mass, with \(\log 0=-\infty\) and \(\exp(-\infty)=0\).
By [Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#statement), \(\log\Delta_{\tau_m}(L)=\tau_m\log|L|\) is finite if and only if no complex subspace \(U\subset\mathbb C^m\) satisfies \(\dim(A_0U+\cdots+A_dU)<\dim U\), and otherwise \(\det L_N=0\) identically for every \(N\) and \(\Delta_{\tau_m}(L)=0\).
Both on the fixed-law finite-variance baseline across all coefficient tuples and across the triangular-array regimes above, determine the feasibility of each of the following three strengthenings:

1. **Complete parity dichotomy upgrading \(\limsup\) to \(\lim\).**
   When \(\tau_m\log|L|>-\infty\), determine whether convergence of \(\frac{1}{mN}\log|\det L_N|\rightarrow\tau_m\log|L|\) in probability admits a complete necessary-and-sufficient blockwise parity classification:
   - Under fixed laws, prove or refute that \(\frac{1}{mN}\log|\det L_N|\rightarrow\tau_m\log|L|\) in probability through **all** dimensions \(N\) if and only if no irreducible diagonal block in a tight-subspace unitary triangularization of \((A_0,\ldots,A_d)\) has odd auxiliary size \(q_a\) and falls into the exact alternating skew-symmetric class of [Yin_C_F0385_v14](../claims/Yin_C_F0385_v14.md#forms) and [Yin_C_F0186_v11](../claims/Yin_C_F0186_v11.md#scalar-affine-statement) (in which case \(\det L_N=0\) deterministically for every odd \(N\), while \(\frac{1}{2mK}\log|\det L_{2K}|\rightarrow\tau_m\log|L|\) in probability through all even dimensions \(2K\)).
   - Under non-identically-distributed triangular arrays, determine whether asymptotically vanishing symmetry-breaking perturbations of an odd-size alternating block can produce finite but non-convergent (or shifted-limit) odd-dimensional normalized logarithms while even dimensions converge, whether even-dimension convergence and \(\limsup_{N\rightarrow\infty}\frac{1}{mN}\log|\det L_N|=\tau_m\log|L|\) can also fail under (L-off), and characterize probability convergence and dimension-limsup equality via small bordered minors.
2. **Almost-sure convergence along all unobstructed dimensions.**
   Determine whether convergence in probability and dyadic almost-sure convergence upgrade to **almost-sure convergence along all unobstructed dimensions** \(N\in\mathcal N_{\mathrm{good}}\) (\(\mathcal N_{\mathrm{good}}=\mathbb N\) outside the odd-alternating obstruction and \(\mathcal N_{\mathrm{good}}=2\mathbb N\) inside it):
   - first in the fixed-law finite-variance model across all fixed coefficient tuples under arbitrary cross-size couplings, equivalently proving summability of the single-size deviations
     \[
      \sum_{N\in\mathcal N_{\mathrm{good}}}
      \mathbb P\!\left(\left|\frac{1}{mN}\log|\det L_N|-\tau_m\log|L|\right|>\varepsilon\right)<\infty
      \qquad (\forall\varepsilon>0)
     \]
     via the [marginal coupling equivalence](../claims/Yin_C_F0190_v1.md#decision-coupling-criteria-reviewed);
   - and second in the triangular-array model under (L-off) and (D-trunc), testing universal feasibility and establishing benchmark color-count/diagonal-variance and diagonal-offset summability thresholds separating coupling-specific or probability convergence from arbitrary-coupling all-dimension almost-sure convergence.
3. **\(L^p\) mean convergence of normalized Fuglede--Kadison determinants.**
   Although discrete atomic laws obstruct fixed-shift expectation convergence \(\mathbb E\bigl[\frac{1}{mN}\log|\det L_N|\bigr]\rightarrow\tau_m\log|L|\) ([Yin_L_F0061_v1](../ledger/Yin_L_F0061_v1.md#discrete-expectation-obstruction)), determine the exact range of exponents \(p\in(0,\infty)\) — testing both \(0<p\le 2\) and \(2<p<\infty\) without moments of order above two — for which
   \[
    \mathbb E\bigl|\Delta_{mN}(L_N)-\Delta_{\tau_m}(L)\bigr|^p\longrightarrow 0
    \qquad (N\in\mathcal N_{\mathrm{good}},\ N\rightarrow\infty)
   \]
   holds (including \(\Delta_{\tau_m}(L)=0\) across all \(N\)), both unconditionally in the fixed-law finite-variance model and conditionally or via exact diagonal moment criteria in the triangular-array model.

<a id="completion-criteria"></a>
### Scope, cross-Task interfaces and completion criteria

This Task keeps \(d,m\) and the matrix tuple \((A_0,\ldots,A_d)\) fixed as \(N\rightarrow\infty\), and retains selfadjoint Hermitian structure within each random input matrix \(W_j^{(N)}\); non-Hermitian elliptic inputs, \(N\)-dependent deterministic background matrices beyond \(A_0\otimes I_N\), non-unit off-diagonal variance profiles, exhaustive tuple-by-tuple multi-color classifications of accidental triangular-array convergence or single-level Lindeberg necessity, and simultaneous probability-one events across uncountably many coefficient tuples lie outside this contract.
Positive results here transfer to prescribed-point scalar polynomial determinants in [Yin_T_F0014_v3](Yin_T_F0014_v3.md#contract) through the [exact word-chain linearization](../ledger/Yin_L_F0061_v2.md#linearization-transfer), whereas negative assertions must also be tested directly on scalar polynomials there; planar spectral convergence remains the separate subject of [Yin_T_F0012_v4](Yin_T_F0012_v4.md#contract).

Completion of this exploratory Task requires a definitive mathematical resolution — with complete proofs for all fixed-law strengthenings and universally feasible array assertions, rigorous audited counterexamples paired with sharp benchmark threshold, diagonal-offset and bordered-minor characterizations wherever unrestricted triangular-array feasibility fails, and an independent full-chain review covering the entire contract — that answers every feasibility question in items 1--3 of the [input model](#input-model) and items 1--3 of the [strengthened conclusions](#strengthened-conclusions).

## Current decision

[Selected decision](#decision-exploratory-affine-completed)

## Lifecycle and completion

### Decision exploratory-universal-boundary-active

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:29 |
| status | active |
| authority | Yin authorized completing F0013 and F0014 at the universal model-wide feasibility and benchmark-threshold boundary without requiring an arbitrary multi-color tuple-by-tuple algebraic classification of accidental single-level (L-off) sufficiency or necessity. |
| reason | Preserving Yin_T_F0013_v2 intact in fixed history while stating the authorized universal-feasibility and benchmark-threshold boundary explicitly allows exact clause-by-clause completion verification by an isolated independent reviewer. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Universal model-wide feasibility resolution of triangular-array (L-off), diagonal negligibility and cross-size coupling conditions, together with complete fixed-law parity, all-unobstructed-dimension almost-sure and all-p Fuglede--Kadison determinant convergence for matrix-valued affine Wigner pencils. |
| support | [Preserved v2 exploratory contract](Yin_T_F0013_v2.md#contract) | Prior exploratory reactivation contract retained in fixed history. |
| support | [Completed v1 fixed-law limsup resolution](Yin_T_F0013_v1.md#decision-original-affine-limsup-completed) | Proved fixed-law arbitrary-coupling dimension-limsup baseline and even-dimensional probability convergence. |
| support | [General fixed-law affine pencil theorem](../claims/Yin_C_F0385_v15.md#statement) | Tight-subspace triangularization, shrunk-subspace dichotomy and blockwise support classification under fixed finite-variance laws. |
| support | [Marginal coupling criteria](../claims/Yin_C_F0190_v1.md#decision-coupling-criteria-reviewed) | Equivalence between arbitrary-coupling almost-sure convergence and summable single-dimension deviation probabilities. |
| support | [Parity and discrete-expectation obstructions](../ledger/Yin_L_F0061_v1.md#real-affine-obstruction) | Odd-dimension skew-symmetric singularity and discrete fixed-shift logarithmic expectation divergence. |
| support | [Audited Lindeberg circular-law benchmark](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | Sufficiency and necessity of matrix-average Lindeberg conditions in the non-Hermitian circular-law setting. |

### Decision exploratory-affine-completed

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:46 |
| status | completed |
| authority | Yin authorized completing F0013 and F0014 at the universal model-wide feasibility and benchmark-threshold boundary. The responsible agent evaluated the complete synthesis Yin_C_F0385_v20 and the isolated independent full-chain completion finding Yin_R_F0395_v5. |
| reason | Yin_C_F0385_v20 and its independently reviewed supporting chain prove all three fixed-law strengthenings across every complex matrix tuple and resolve every triangular-array (L-off), diagonal-negligibility and cross-size coupling feasibility question by audited counterexamples and sharp reachable-set, small-bordered-minor, diagonal-offset and multi-color summability characterizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Complete universal-feasibility and benchmark-threshold contract for matrix-valued affine Wigner pencils across items 1--3 of the input model and items 1--3 of the strengthened conclusions. |
| support | [Consolidated affine-pencil feasibility synthesis](../claims/Yin_C_F0385_v20.md#statement) | Fixed-law blockwise parity, all-unobstructed-dimension almost-sure limits and all-p Fuglede--Kadison determinant convergence together with triangular-array counterexamples, small-bordered-minor equivalence, uncentered diagonal offsets and coupling thresholds. |
| support | [Synthesis interface verification](../claims/Yin_C_F0385_v20.md#argument) | Verification of normalizations, shrunk-subspace identity, fixed-law completeness and clause-by-clause array coverage. |
| support | [Preserved v2 exploratory contract](Yin_T_F0013_v2.md#contract) | Prior exploratory reactivation contract preserved intact in fixed history. |
| support | [Completed v1 fixed-law limsup resolution](Yin_T_F0013_v1.md#decision-original-affine-limsup-completed) | Original fixed-law dimension-limsup baseline preserved intact. |
| review | [Independent full-chain and completion review](../audits/reviews/Yin_R_F0395_v5.md#f0013-f0014-feasibility-completion) | Isolated independent audit confirming mathematical soundness of Yin_C_F0385_v20 and complete discharge of every clause of Yin_T_F0013_v3. |
