---
author: Yin
---

# Prescribed-point determinant limits, parity classification and Lindeberg conditions for scalar Wigner polynomials

This exploratory version reactivates and extends the [completed fixed-law scalar dimension-limsup contract](Yin_T_F0014_v1.md#contract), resolved at its original scope by [Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#scalar) with independent reviews [Yin_R_F0389_v15](../audits/reviews/Yin_R_F0389_v15.md#all-affine-scalar-contracts) and [Yin_R_F0389_v16](../audits/reviews/Yin_R_F0389_v16.md#completed-determinant-chain).
The v1 contract, its completed decision and its fixed supporting chain remain preserved.

## Contract

### Exploratory objective and candidate input conditions

Fix \(d\ge 1\), an arbitrary scalar-coefficient polynomial \(P\in\mathbb C\langle x_1,\ldots,x_d\rangle\) in selfadjoint indeterminates (not necessarily selfadjoint, with degree and coefficients independent of \(N\)), and an arbitrary prescribed point \(z\in\mathbb C\), including constants and the value \(z=P(0)\).
Let \(s_1,\ldots,s_d\) be freely independent centered semicircular elements of variance one in a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state \(\tau\), and write \(P_N:=P(W_1^{(N)},\ldots,W_d^{(N)})\) and \(p:=P(s_1,\ldots,s_d)\).

Adopt the exploratory non-identically-distributed Hermitian Wigner triangular-array framework and candidate condition hierarchy of [Yin_T_F0013_v2](Yin_T_F0013_v2.md#input-model) — retaining the fixed-law finite-variance submodel as baseline, and testing the off-diagonal Lindeberg condition (L-off) with arbitrary entrywise pseudovariances and mixed support directions, necessity of (L-off) on active colors, the relaxed diagonal negligibility candidates (uniform variance, centered or uncentered truncated negligibility (D-trunc), logarithmic outlier control, and vanishing-variance diagonals on purely imaginary colors), and nested/independent versus arbitrary cross-size couplings.
Because word-chain linearizations of scalar polynomials form a structured subclass of matrix-valued affine pencils ([Yin_L_F0061_v2](../ledger/Yin_L_F0061_v2.md#linearization-transfer)), every positive feasibility result in [Yin_T_F0013_v2](Yin_T_F0013_v2.md#contract) transfers to this Task, whereas any candidate input condition or strengthening that fails on general degenerate matrix pencils must be tested specifically on scalar evaluations \(P_N-zI_N\) to determine whether scalar polynomials enjoy strictly wider feasibility.

<a id="strengthened-conclusions"></a>
### Exploratory strengthened scalar conclusions to test

Use ordinary determinants and Fuglede--Kadison determinants including zero mass, with \(\log 0=-\infty\) and \(\Delta_N(P_N-zI_N):=|\det(P_N-zI_N)|^{1/N}\).
For a constant polynomial \(P=c\), all dimensions have the exact deterministic value \(\log|c-z|\), including \(-\infty\) at \(c=z\); for every nonconstant scalar polynomial \(P\) and every \(z\in\mathbb C\) (including \(z=P(0)\)), \(\log\Delta_\tau(p-z)=\tau\log|p-z|\) is finite ([Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#scalar)).
Both on the fixed-law finite-variance baseline and across the feasible triangular-array regimes of the input hierarchy, determine the exact feasibility of each of the following strengthenings:

1. **Scalar parity classification and absence of parity obstructions away from \(z=P(0)\).**
   For nonconstant \(P\), determine the exact necessary and sufficient conditions on \((P,z)\) and the input laws under which \(\frac{1}{N}\log|\det(P_N-zI_N)|\rightarrow\log\Delta_\tau(p-z)\) in probability through **all** dimensions \(N\) rather than only even dimensions:
   - Specifically test whether **every prescribed point \(z\ne P(0)\)** is free of odd-dimension parity obstructions for all admissible input arrays (as \(P(0)-z\ne 0\) gives invertibility at the zero tuple), so that odd-dimension singularity can occur only at the single parameter \(z=P(0)\);
   - At \(z=P(0)\), classify the exact polynomial and entry-support structures (such as \(P(x,y)=xy-yx\) at \(z=0\) in [Yin_L_F0061_v1](../ledger/Yin_L_F0061_v1.md#real-affine-obstruction), or factorizations with an alternating skew factor) that force odd-dimension vanishing \(\det(P_N-P(0)I_N)=0\) while all even dimensions converge, and determine whether non-identically-distributed triangular arrays with vanishing symmetry-breaking terms introduce any additional odd-dimension failure at \(z=P(0)\) or elsewhere, while testing when the dimension-limsup equality \(\limsup_{N\rightarrow\infty}\frac{1}{N}\log|\det(P_N-zI_N)|=\log\Delta_\tau(p-z)\) remains valid.
2. **Almost-sure convergence along all unobstructed dimensions.**
   Determine whether \(\frac{1}{N}\log|\det(P_N-zI_N)|\rightarrow\log\Delta_\tau(p-z)\) holds **almost surely along all unobstructed dimensions** \(N\in\mathcal N_{\mathrm{good}}(P,z)\) (in particular testing \(\mathcal N_{\mathrm{good}}(P,z)=\mathbb N\) whenever \(z\ne P(0)\) and \(\mathcal N_{\mathrm{good}}(P,P(0))=2\mathbb N\) on the odd-singular branch):
   - first in the fixed-law finite-variance model under arbitrary cross-size couplings, equivalently testing summability \(\sum_{N\in\mathcal N_{\mathrm{good}}(P,z)}\mathbb P\bigl(\frac{1}{N}\log|\det(P_N-zI_N)|<\log\Delta_\tau(p-z)-\varepsilon\bigr)<\infty\) for every \(\varepsilon>0\) ([Yin_C_F0190_v1](../claims/Yin_C_F0190_v1.md#decision-coupling-criteria-reviewed));
   - and second under the feasible triangular-array Lindeberg and diagonal-negligibility regimes, comparing nested infinite-array couplings with arbitrary cross-size couplings.
3. **\(L^p\) mean convergence of scalar Fuglede--Kadison determinants \(\Delta_N(P_N-zI_N)\).**
   For a nonconstant polynomial of degree \(k=\deg P\ge 1\), singular-value majorization and bare second moments (or (L-off) with controlled diagonals) directly bound \(\Delta_N(P_N-zI_N)^{2/k}\) via normalized Hilbert--Schmidt norms, whereas for \(k\ge 2\) exponents \(p>2/k\) exceed the naive single-trace power.
   Determine the exact feasible exponent range \(p\in(0,\infty)\) — specifically testing whether \(0<p\le 2/k\) is a hard barrier under bare second moments / Lindeberg or whether geometric-mean averaging across the \(N\) singular values upgrades uniform integrability and
   \[
    \mathbb E\bigl|\Delta_N(P_N-zI_N)-\Delta_\tau(p-z)\bigr|^p\longrightarrow 0
    \qquad (N\in\mathcal N_{\mathrm{good}}(P,z),\ N\rightarrow\infty)
   \]
   to all \(0<p<\infty\) (matching the GUE range of [Yin_C_F0186_v3](../claims/Yin_C_F0186_v3.md#statement)) without requiring moments of order above two.

### Scope and completion criteria

The polynomial \(P\) and complex shift \(z\) are fixed individually; simultaneous validity on one probability-one event across all \(z\in\mathbb C\) or across uncountably many polynomials is not required here, and planar weak eigenvalue convergence remains in [Yin_T_F0012_v4](Yin_T_F0012_v4.md#contract).
Completion of this exploratory Task requires answering the feasibility of every candidate input condition imported from [Yin_T_F0013_v2](Yin_T_F0013_v2.md#input-model) and every strengthened scalar assertion in items 1--3 above — by complete proofs for all feasible regimes, rigorous audited scalar-polynomial counterexamples and sharp threshold or \((P,z)\)-dichotomy classifications wherever unrestricted feasibility fails, and an independent full-chain review covering the entire contract.
Partial resolutions settling fixed-law all-dimension almost-sure limits, the \(z\ne P(0)\) parity theorem, the \(p>2/\deg P\) threshold, or the Lindeberg dimension-limsup count as substantive progress at their responsible Claim or Ledger homes without closing this exploratory contract prematurely.

## Current decision

[Selected decision](#decision-exploratory-scalar-lindeberg-and-limits)

## Lifecycle and completion

### Decision exploratory-scalar-lindeberg-and-limits

| Field | Value |
| --- | --- |
| date | 2026-12-15T10:52 |
| status | active |
| authority | Yin instructed reactivating F0012--F0014 as exploratory Tasks adopting the non-identically-distributed Lindeberg triangular-array relaxation and the determinant parity, all-unobstructed-dimension almost-sure, and L^p root-determinant strengthenings, requiring feasibility answers for all explored conditions. |
| reason | With the fixed-law prescribed-point scalar limsup completed in Yin_T_F0014_v1 by Yin_C_F0385_v15, the decisive open scalar determinant questions are the feasibility of off-diagonal Lindeberg and minimal diagonal conditions (including whether scalar polynomials admit weaker thresholds than general degenerate matrix pencils), exact parity classification separating z != P(0) from z = P(0), all-unobstructed-dimension almost-sure convergence, and the sharp L^p exponent range for scalar Fuglede--Kadison determinants beyond 2/deg(P). |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Exploratory feasibility and classification of Lindeberg and diagonal-negligibility triangular arrays, (P,z) parity dichotomy, all-unobstructed-dimension almost-sure limits, and L^p scalar Fuglede--Kadison determinant convergence at prescribed complex points. |
| support | [Completed v1 fixed-law scalar limsup resolution](Yin_T_F0014_v1.md#decision-original-scalar-limsup-completed) | Proved fixed-law arbitrary-coupling prescribed-point limsup baseline, including z = P(0). |
| support | [Prescribed-point scalar theorem](../claims/Yin_C_F0385_v15.md#scalar) | Finiteness of nonconstant free scalar logarithms at every z, even-dimensional probability convergence, and word-chain transfer. |
| support | [Matrix-pencil exploratory input model](Yin_T_F0013_v2.md#input-model) | Shared triangular-array off-diagonal Lindeberg, diagonal negligibility, and cross-dimension coupling hierarchy. |
| support | [Exact linearization and Brown separation](../ledger/Yin_L_F0061_v2.md#linearization-transfer) | Sufficiency of affine matrix pencils for prescribed-point scalar determinants and non-implication of Brown convergence from pointwise upper limits alone. |
