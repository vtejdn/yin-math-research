---
author: Yin
---
# The integral Determinant Conjecture for discrete groups

## Contract

### Original question

Let \(G\) be any discrete group, let \(\lambda_G\) be its left regular representation on \(\ell^2(G)\), and let \(\mathcal N(G)=\lambda_G(G)''\) carry its group trace \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\).
For each integer \(k\ge 1\) and each square integral group-ring matrix \(B\in M_k(\mathbb ZG)\) acting by entrywise left convolution \(\lambda_G(B):\ell^2(G)^k\to\ell^2(G)^k\), define the unnormalized omitted-zero logarithmic Fuglede--Kadison determinant
\[
 \mathcal P_G(B):=\int_{(0,\infty)}\log t\,d\operatorname{Tr}_G\mathbf 1_{[0,t]}\bigl(|\lambda_G(B)|\bigr)\in[-\infty,\infty),
 \qquad
 \det_{\mathcal N(G)}^{(1)}(B):=\exp\bigl(\mathcal P_G(B)\bigr)\in[0,\infty),
\]
where \(\operatorname{Tr}_G:=\operatorname{Tr}_k\otimes\tau_G\) (\(\operatorname{Tr}_k(I_k)=k\)), with the convention \(\mathcal P_G(0):=0\) and \(\det_{\mathcal N(G)}^{(1)}(0):=1\).
Determine whether every discrete group \(G\), every \(k\ge 1\), and every \(B\in M_k(\mathbb ZG)\) satisfy
\[
 \mathcal P_G(B)\ge 0
 \qquad\bigl(\text{equivalently }\det_{\mathcal N(G)}^{(1)}(B)\ge 1\bigr).
\]

### Reduction to finitely generated groups and scope boundaries

For any \(B\in M_k(\mathbb ZG)\), the union of the supports of its entries generates a finitely generated subgroup \(H\le G\), and right-coset decomposition of \(\ell^2(G)\) gives \(\mathcal P_H(B)=\mathcal P_G(B)\).
It therefore suffices to resolve the question for finitely generated discrete groups.
No soficity hypothesis and no bound on finite-subgroup orders are imposed in the primary question; for sofic groups \(\mathcal P_G(B)\ge 0\) is already established (Elek--Szabó; Knebusch, as cited in [C347 v7](../claims/Yin_C_A0347_v7.md#statement)).

In the regularized logarithmic determinant expansion as \(\varepsilon\downarrow 0^+\),
\[
 \operatorname{Tr}_G\log\bigl(\lambda_G(B)^*\lambda_G(B)+\varepsilon I_k\bigr)
   =\bigl(\dim_{\mathcal N(G)}\ker\lambda_G(B)\bigr)\log\varepsilon
    +2\,\mathcal P_G(B)
    +\int_{(0,\infty)}\log\Bigl(1+\frac{\varepsilon}{t^2}\Bigr)\,d\operatorname{Tr}_G\mathbf 1_{[0,t]}\bigl(|\lambda_G(B)|\bigr),
\]
this Task governs the constant term \(2\,\mathcal P_G(B)\), whereas the leading \(\log\varepsilon\)-slope \(\dim_{\mathcal N(G)}\ker\lambda_G(B)\) is governed by the companion Atiyah Tasks [Yin_T_A0001](Yin_T_A0001_v1.md#contract) (torsion-free) and [Yin_T_A0005](Yin_T_A0005_v1.md#contract) (bounded torsion).
The strictly weaker logarithmic-finiteness condition \(\mathcal P_G(B)>-\infty\) (\(\det_{\mathcal N(G)}^{(1)}(B)>0\), sufficient on word-problem degree \(0'\) to bridge finitely presented and general torsion-free strong Atiyah in [C447](../claims/Yin_C_A0447_v1.md#statement) eq. (9)) is tracked as a downstream structural distinction rather than substituted for the literal \(\mathcal P_G(B)\ge 0\) contract.

### Completion criteria

Either prove \(\mathcal P_G(B)\ge 0\) for every discrete group \(G\), every \(k\ge 1\), and every \(B\in M_k(\mathbb ZG)\), or establish a complete, rigorously verified counterexample specifying a discrete group \(G\), an integer \(k\ge 1\), and a matrix \(B\in M_k(\mathbb ZG)\) with \(\mathcal P_G(B)<0\) (\(\det_{\mathcal N(G)}^{(1)}(B)<1\)).
To complete this Task, every group-existence, modular-factorization, and spectral-determinant input in the proof or counterexample chain must either be proved directly or be supported by a complete local source-proof audit, together with an independent full-chain review covering the exact contract.

## Starting evidence

Non-sofic groups are known to exist, and conditionally on external non-sofic / non-directly-finite inputs the literal inequality \(\mathcal P_G(B)\ge 0\) already admits counterexample constructions that await end-to-end source-proof verification for Task completion.
Specifically, [C434](../claims/Yin_C_A0434_v1.md#statement) (independently reviewed at its conditional scope in [R376](../audits/reviews/Yin_R_A0376_v1.md#rational-determinants)) proves that on Chiodo's fixed finitely presented torsion-free universal group \(U\) ([C413](../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group)), every positive rational \(r\in\mathbb Q_{>0}\) (in particular \(0<r<1\), yielding \(\mathcal P_U(B)=\log r<0\)) is realized as \(\det_{\mathcal N(U)}(B)=r\) by an injective matrix \(B\in M_2(\mathbb Z[U])\) with bounded summable inverse \(B^{-1}\in M_2(\ell^1(U))\), accepting the Main Theorem of Mghirbi and Douglas ([MD26-U001](../audits/literature/MD26/Yin_U001.md#md26-u001), existence of a finitely presented torsion-free group \(H\) with \(X_0 Y_0=1\ne Y_0 X_0\) in \(\mathbb F_p[H]\)) at statement level without auditing its geometric and probabilistic existence proof.
A separate September 2026 preprint (`Ope26b` in [references.bib](../literature/references.bib), compared in [C434](../claims/Yin_C_A0434_v1.md#why-a-projection-does-not-suffice)) constructs a counterexample with order-three torsion and has likewise not received a full proof audit here.

Consequently, completing a negative resolution of the literal \(\mathcal P_G(B)\ge 0\) contract (even on a finitely presented torsion-free group) reduces directly to auditing or supplying a self-contained proof of one required modular direct-finiteness failure (or auditing an explicit non-sofic determinant counterexample chain), while the bounded \(\ell^1\)-invertibility of the [C434](../claims/Yin_C_A0434_v1.md#statement) witnesses leaves \(\mathcal P_G(B)>-\infty\) and the fixed-orbit determinant collapse alternative (5) of [C413](../claims/Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail) open.

## Current decision

[Selected decision](#decision-negative-resolution)

## Lifecycle and completion

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T10:10 |
| status | active |
| authority | Yin adopted Scheme A and assigned the integral Determinant Conjecture for discrete groups as an independent companion A-series Task alongside the bounded-torsion strong Atiyah Task. |
| reason | Non-sofic groups are known to exist, making end-to-end verification of non-sofic integral determinant counterexamples and their distinction from logarithmic finiteness an explicit standalone research objective. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Nonnegativity of the omitted-zero logarithmic Fuglede-Kadison determinant for all finite square integral group-ring matrices over discrete groups, resolved by a complete proof or fully audited counterexample. |

### Decision negative-resolution

| Field | Value |
| --- | --- |
| date | 2026-12-13T11:37 |
| status | completed |
| authority | Yin instructed fixing the required mathematical materials under ACME rules, completing Task A0006, and then upgrading A0006 to investigate lower bounds. |
| reason | The unrestricted integral Determinant Conjecture for discrete groups is resolved negatively: Claim Yin_C_A0462_v1 and the complete local source-proof audits Ope26a/Yin_U001 and Ope26b/Yin_U001, verified end to end by independent review Yin_R_A0404_v1, exhibit a finitely generated discrete group G_D, odd matrix size n = 2d+1, and rationally invertible integral matrices A_m in M_n(Z[G_D]) with P_{G_D}(A_m) = -m k_0 theta log 2 < 0, relying on Linnik's classical least-prime theorem as sole external input. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Negative resolution of P_G(B) >= 0 (det_{N(G)}^{(1)}(B) >= 1) across discrete groups G and square integral group-ring matrices B in M_k(ZG). |
| support | [Negative resolution and norm-scaling claim](../claims/Yin_C_A0462_v1.md#decision-proved) | Explicit family A_m in M_{2d+1}(Z[G_D]) with P_{G_D}(A_1) < 0, inf_B P_{G_D}(B) = -infinity, and two-sided logarithmic l^1-norm calibration. |
| dependency | [Characteristic-two direct-finiteness proof audit](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001) | Complete Sections 1--6 proof audit of Theorem 1.1 of Ope26a, verified independently in Yin_R_A0404_v1#ope26a-source-proof-finding. |
| dependency | [Group-ring determinant counterexample proof audit](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001) | Complete Sections 1--5 proof audit of Ope26b, verified independently in Yin_R_A0404_v1#ope26b-source-proof-finding. |
| review | [Independent full-chain completion review](../audits/reviews/Yin_R_A0404_v1.md#c462-and-a0006-completion-finding) | Independent end-to-end verification of Ope26a, Ope26b, Yin_C_A0462_v1, and exact match to the A0006 v1 contract. |
