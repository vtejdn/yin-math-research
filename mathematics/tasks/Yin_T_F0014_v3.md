---
author: Yin
---

# Prescribed-point determinant limits, parity classification and Lindeberg conditions for scalar Wigner polynomials

This version refines the completion boundary of the [exploratory scalar reactivation contract](Yin_T_F0014_v2.md#contract), while preserving both [Yin_T_F0014_v2](Yin_T_F0014_v2.md#contract) and the [completed fixed-law scalar dimension-limsup contract](Yin_T_F0014_v1.md#contract) intact in fixed history.
The original v1 contract remains resolved at its stated scope by [Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#scalar) under independent reviews [Yin_R_F0389_v15](../audits/reviews/Yin_R_F0389_v15.md#all-affine-scalar-contracts) and [Yin_R_F0389_v16](../audits/reviews/Yin_R_F0389_v16.md#completed-determinant-chain).
Per human authorization on 2026-12-16, completion of this exploratory Task adopts the universal model-wide feasibility and benchmark-threshold boundary of [Yin_T_F0013_v3](Yin_T_F0013_v3.md#contract), requiring complete proofs for all fixed-law scalar strengthenings across every \((P,z)\), actual scalar-polynomial counterexamples wherever unrestricted triangular-array feasibility fails, and sharp benchmark threshold, diagonal-offset and bordered-minor characterizations, without requiring an exhaustive multivariate \((P,z)\)-by-\((P,z)\) classification of accidental single-point Lindeberg sufficiency or necessity.

## Contract

### Exploratory objective and candidate input conditions

Fix \(d\ge 1\), an arbitrary scalar-coefficient polynomial \(P\in\mathbb C\langle x_1,\ldots,x_d\rangle\) in selfadjoint indeterminates (not necessarily selfadjoint, with degree and coefficients independent of \(N\)), and an arbitrary prescribed point \(z\in\mathbb C\), including constants and the value \(z=P(0)\).
Let \(s_1,\ldots,s_d\) be freely independent centered semicircular elements of variance one in a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state \(\tau\), and write \(P_N:=P(W_1^{(N)},\ldots,W_d^{(N)})\) and \(p:=P(s_1,\ldots,s_d)\).

Adopt the exploratory non-identically-distributed Hermitian Wigner triangular-array framework and universal-feasibility candidate hierarchy of [Yin_T_F0013_v3](Yin_T_F0013_v3.md#input-model) — retaining the fixed-law finite-variance submodel as baseline across all \((P,z)\), and testing universal scalar feasibility of the off-diagonal Lindeberg condition (L-off) with arbitrary entrywise pseudovariances and mixed support directions, single-point necessity of (L-off) on active colors (establishing necessity on factorized scalar benchmark classes and supplying an explicit scalar counterexample where (L-off) fails), the relaxed diagonal negligibility candidates (uniform or normalized second-moment benchmarks, centered or uncentered truncated negligibility (D-trunc), logarithmic outlier control, and vanishing-variance perturbations on purely imaginary colors), and coupling-specific versus arbitrary cross-size couplings.
Because word-chain linearizations of scalar polynomials form a structured subclass of matrix-valued affine pencils ([Yin_L_F0061_v2](../ledger/Yin_L_F0061_v2.md#linearization-transfer)), every positive feasibility result in [Yin_T_F0013_v3](Yin_T_F0013_v3.md#contract) transfers to this Task, whereas every negative triangular-array feasibility answer must be realized directly on actual scalar evaluations \(P_N-zI_N\) (rather than merely on non-linearization matrix pencils) to determine whether scalar polynomials enjoy wider unrestricted feasibility.

<a id="strengthened-conclusions"></a>
### Exploratory strengthened scalar conclusions to test

Use ordinary determinants and Fuglede--Kadison determinants including zero mass, with \(\log 0=-\infty\) and \(\Delta_N(P_N-zI_N):=|\det(P_N-zI_N)|^{1/N}\).
For a constant polynomial \(P=c\), all dimensions have the exact deterministic value \(\log|c-z|\), including \(-\infty\) at \(c=z\); for every nonconstant scalar polynomial \(P\) and every \(z\in\mathbb C\) (including \(z=P(0)\)), \(\log\Delta_\tau(p-z)=\tau\log|p-z|\) is finite ([Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#scalar)).
Both on the fixed-law finite-variance baseline across all \((P,z)\) and across the triangular-array regimes of the input hierarchy, determine the exact feasibility of each of the following strengthenings:

1. **Scalar parity classification and absence of parity obstructions away from \(z=P(0)\).**
   For nonconstant \(P\), determine the necessary and sufficient conditions on \((P,z)\) and the input laws under which \(\frac{1}{N}\log|\det(P_N-zI_N)|\rightarrow\log\Delta_\tau(p-z)\) in probability through **all** dimensions \(N\) rather than only even dimensions:
   - In the fixed-law model, prove or refute that **every prescribed point \(z\ne P(0)\)** is free of odd-dimension parity obstructions for all admissible fixed entry laws (\(\mathcal N_{\mathrm{good}}(P,z)=\mathbb N\)), and establish the exact word-chain block parity dichotomy at \(z=P(0)\) separating all-dimension convergence (\(\mathcal N_{\mathrm{good}}(P,P(0))=\mathbb N\)) from deterministic odd-dimension vanishing \(\det(P_N-P(0)I_N)=0\) with all-even-dimension convergence (\(\mathcal N_{\mathrm{good}}(P,P(0))=2\mathbb N\));
   - In the triangular-array model under (L-off), determine whether \(z\ne P(0)\) (even outside the free spectrum of \(p\)) prevents singularity or logarithmic divergence on scalar polynomials, determine the exact odd-dimension asymptotic transition scale at \(z=P(0)\) under vanishing diagonal or off-diagonal symmetry-breaking perturbations while even dimensions and the dimension-limsup hold, and characterize scalar probability convergence and dimension-limsup equality via small bordered minors and benchmark reachable-spectrum classifications (including scalar polynomials of a complex linear form).
2. **Almost-sure convergence along all unobstructed dimensions.**
   Determine whether \(\frac{1}{N}\log|\det(P_N-zI_N)|\rightarrow\log\Delta_\tau(p-z)\) holds **almost surely along all unobstructed dimensions** \(N\in\mathcal N_{\mathrm{good}}(P,z)\):
   - first in the fixed-law finite-variance model across every \((P,z)\) under arbitrary cross-size couplings (with \(\mathcal N_{\mathrm{good}}(P,z)=\mathbb N\) for all \(z\ne P(0)\)), equivalently proving summability \(\sum_{N\in\mathcal N_{\mathrm{good}}(P,z)}\mathbb P\bigl(\bigl|\frac{1}{N}\log|\det(P_N-zI_N)|-\log\Delta_\tau(p-z)\bigr|>\varepsilon\bigr)<\infty\) for every \(\varepsilon>0\) ([Yin_C_F0190_v1](../claims/Yin_C_F0190_v1.md#decision-coupling-criteria-reviewed));
   - and second in the triangular-array model under (L-off) and (D-trunc), testing whether probability convergence and dimension-limsup equality imply arbitrary-coupling all-dimension almost-sure convergence on scalar polynomials, or whether actual scalar polynomials exhibit sharp color-count/diagonal-variance and uncentered diagonal-offset summability thresholds separating probability, dimension-limsup, coupling-specific almost-sure and arbitrary-coupling almost-sure convergence.
3. **\(L^p\) mean convergence of scalar Fuglede--Kadison determinants \(\Delta_N(P_N-zI_N)\).**
   For a nonconstant polynomial of degree \(k=\deg P\ge 1\), bare second moments bound \(\Delta_N(P_N-zI_N)^{2/k}\) directly via single normalized Hilbert--Schmidt norms, whereas for \(k\ge 2\) exponents \(p>2/k\) exceed the naive single-trace power.
   Determine the exact feasible exponent range \(p\in(0,\infty)\) — deciding whether \(0<p\le 2/k\) is a barrier or whether
   \[
    \mathbb E\bigl|\Delta_N(P_N-zI_N)-\Delta_\tau(p-z)\bigr|^p\longrightarrow 0
    \qquad (N\in\mathcal N_{\mathrm{good}}(P,z),\ N\rightarrow\infty)
   \]
   holds across **all** \(0<p<\infty\) without requiring moments of order above two — unconditionally in the fixed-law finite-variance model, conditionally from probability convergence under normalized diagonal second-moment control for triangular arrays, and via exact uncentered diagonal moment criteria (contrasted with scalar diagonal-spike counterexamples) when diagonal second moments are unbounded.

<a id="completion-criteria"></a>
### Scope and completion criteria

The polynomial \(P\) and complex shift \(z\) are fixed individually; simultaneous validity on one probability-one event across all \(z\in\mathbb C\) or across uncountably many polynomials, as well as an exhaustive multivariate \((P,z)\)-by-\((P,z)\) classification of accidental triangular-array convergence or single-point (L-off) necessity beyond the established benchmark classes, lies outside this contract, and planar weak eigenvalue convergence remains in [Yin_T_F0012_v4](Yin_T_F0012_v4.md#contract).
Completion of this exploratory Task requires answering every universal feasibility question imported from [Yin_T_F0013_v3](Yin_T_F0013_v3.md#input-model) and every strengthened scalar assertion in items 1--3 above — by complete proofs for all fixed-law scalar strengthenings and universally feasible array assertions, rigorous audited scalar-polynomial counterexamples paired with sharp benchmark threshold, diagonal-offset and bordered-minor characterizations wherever unrestricted triangular-array feasibility fails, and an independent full-chain review covering the entire contract.

## Current decision

[Selected decision](#decision-exploratory-scalar-completed)

## Lifecycle and completion

### Decision exploratory-scalar-boundary-active

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:29 |
| status | active |
| authority | Yin authorized completing F0013 and F0014 at the universal model-wide feasibility and benchmark-threshold boundary without requiring an arbitrary multivariate (P,z)-by-(P,z) classification of accidental single-point (L-off) sufficiency or necessity. |
| reason | Preserving Yin_T_F0014_v2 intact in fixed history while stating the authorized scalar universal-feasibility and benchmark-threshold boundary explicitly allows exact clause-by-clause completion verification by an isolated independent reviewer. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Universal model-wide scalar feasibility resolution of triangular-array (L-off), diagonal negligibility and cross-size coupling conditions, together with complete fixed-law (P,z) parity classification (including absence of parity obstruction for all z != P(0)), all-unobstructed-dimension almost-sure limits, and all-p scalar Fuglede--Kadison determinant convergence. |
| support | [Preserved v2 exploratory scalar contract](Yin_T_F0014_v2.md#contract) | Prior exploratory scalar reactivation contract retained in fixed history. |
| support | [Completed v1 fixed-law scalar limsup resolution](Yin_T_F0014_v1.md#decision-original-scalar-limsup-completed) | Proved fixed-law arbitrary-coupling prescribed-point limsup baseline, including z = P(0). |
| support | [Prescribed-point scalar theorem](../claims/Yin_C_F0385_v15.md#scalar) | Finiteness of nonconstant free scalar logarithms at every z, even-dimensional probability convergence and word-chain transfer. |
| support | [Matrix-pencil exploratory input model](Yin_T_F0013_v3.md#input-model) | Shared triangular-array off-diagonal Lindeberg, diagonal negligibility and cross-dimension coupling hierarchy at the authorized boundary. |
| support | [Exact linearization and Brown separation](../ledger/Yin_L_F0061_v2.md#linearization-transfer) | Sufficiency of affine matrix pencils for positive scalar determinant limits and non-implication of Brown convergence from pointwise upper limits alone. |

### Decision exploratory-scalar-completed

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:46 |
| status | completed |
| authority | Yin authorized completing F0013 and F0014 at the universal model-wide feasibility and benchmark-threshold boundary. The responsible agent evaluated the complete scalar synthesis Yin_C_F0385_v20 and the isolated independent full-chain completion finding Yin_R_F0395_v5. |
| reason | Yin_C_F0385_v20 and its independently reviewed supporting chain prove the fixed-law scalar parity dichotomy (with absence of parity obstruction for all z != P(0)), arbitrary-coupling almost-sure convergence along all unobstructed dimensions, and all-p Fuglede--Kadison determinant convergence across 0 < p < infinity, while realizing every negative triangular-array feasibility answer and sharp threshold directly on actual scalar polynomials. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Complete universal-feasibility and benchmark-threshold contract for prescribed-point scalar Wigner polynomials across the imported triangular-array hierarchy and items 1--3 of the strengthened scalar conclusions. |
| support | [Consolidated scalar-polynomial feasibility synthesis](../claims/Yin_C_F0385_v20.md#scalar) | Fixed-law z != P(0) parity absence, P(0) dichotomy, all-unobstructed-dimension almost-sure limits and all-p scalar Fuglede--Kadison determinant convergence together with direct scalar counterexamples and sharp thresholds. |
| support | [Synthesis interface verification](../claims/Yin_C_F0385_v20.md#argument) | Verification of constant branch, word-chain multiplier m_P, zero-tuple drift exclusion for z != P(0), and scalar realizations of all array counterexamples and thresholds. |
| support | [Matrix-pencil exploratory input model](Yin_T_F0013_v3.md#input-model) | Shared triangular-array (L-off), diagonal negligibility and cross-size coupling hierarchy. |
| support | [Preserved v2 exploratory scalar contract](Yin_T_F0014_v2.md#contract) | Prior exploratory scalar reactivation contract preserved intact in fixed history. |
| support | [Completed v1 fixed-law scalar limsup resolution](Yin_T_F0014_v1.md#decision-original-scalar-limsup-completed) | Original fixed-law prescribed-point scalar limsup baseline preserved intact. |
| review | [Independent full-chain and completion review](../audits/reviews/Yin_R_F0395_v5.md#f0013-f0014-feasibility-completion) | Isolated independent audit confirming mathematical soundness of Yin_C_F0385_v20 and complete discharge of every clause of Yin_T_F0014_v3. |
