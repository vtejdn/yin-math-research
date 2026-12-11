---
author: Yin
---

# Every affine semicircular pencil: strict Hilbert--Schmidt matrix infimum, full complex-coefficient reduction and exact MS24 recovery

## Revision overview and proof-version status

Record kind: revised proof version of [Yin_C_F0124](Yin_C_F0124_v1.md#statement) replacing the finite-dimensional inverse-comparison proof in [Yin_C_F0124_v1](Yin_C_F0124_v1.md#a-finite-dimensional-inverse-comparison) while keeping the mathematical statement, attribution provenance and all remaining proof sections unchanged.
Date: 2026-12-11.
Goal: [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
The candidate formula remains credited to Roland Speicher's 2026-09-09 blog post registered as [Spe26](../audits/literature/Spe26/Yin_U001.md) (which supplies no proof and prints a nonstrict domain on which the ordinary inverse can fail to exist, as documented in [Yin_L_F0029](../ledger/Yin_L_F0029_v1.md)).
This revision preserves [Yin_C_F0124_v1](Yin_C_F0124_v1.md) and its isolated whole-proof review [Yin_R_F0178](../audits/reviews/Yin_R_F0178_v1.md#affine-infimum-whole-proof) untouched, and retains the `v1` decision in `Current assessment` until this replacement proof and its interface pass isolated independent review.
The proof-version transition is summarized alongside related simplifications in the [affine proof-simplification ledger](../ledger/Yin_L_F0079_v1.md).

## Statement

Let \((M,\tau)\) be a finite von Neumann algebra with faithful normal tracial state, and let \(s_1,\ldots,s_n\in M\) be freely independent standard semicircular elements, allowing \(n=0\).
For selfadjoint matrices \(a,a_1,\ldots,a_n\in M_d(\mathbb C)\), set
\[
 S:=a\otimes 1+\sum_{j=1}^n a_j\otimes s_j,\qquad
 \eta(x):=\sum_{j=1}^n a_jxa_j,\qquad
 \langle x,y\rangle_2:=\operatorname{tr}_d(x^*y),
\]
with \(\Delta_d(b):=|\det b|^{1/d}\) and Fuglede--Kadison determinant \(\Delta(S)\) taken with respect to \(\operatorname{tr}_d\otimes\tau\) (allowing \(\log\Delta(S)=-\infty\)).
For \(b>0\), put \(\mathcal C_b(x):=bxb\) and define the strict Hilbert--Schmidt domain
\[
 \mathcal B_\eta:=\bigl\{b>0:\mathcal C_b-\eta\succ 0\text{ on the Hilbert--Schmidt space }M_d(\mathbb C)\bigr\}.
 \tag{1}
\]
Then \(\mathcal B_\eta\) is nonempty, \(\mathcal C_b+\eta\succ 0\) for every \(b\in\mathcal B_\eta\), and
\[
 \log\Delta(S)=\inf_{b\in\mathcal B_\eta}
   \left\{-\frac12+\log\Delta_d(b)+\frac12\langle a,(\mathcal C_b+\eta)^{-1}(a)\rangle_2\right\}.
 \tag{2}
\]
At \(a=0\), this reduces at the variational level to \(\inf_{b\in\mathcal B_\eta}\log\det b=\frac12\log\operatorname{cap}(\eta)\) and \(\Delta(\sum_j a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2d)}\), including singular covariance outputs, zero capacity and nonattainment.

For arbitrary complex matrices \(a_0,a_1,\ldots,a_n\in M_m(\mathbb C)\), applying (2) to the \(2m\times 2m\) hermitization \(\mathscr H_S=A+\sum_{j=1}^n B_j\otimes s_j\) with \(A=\left(\begin{smallmatrix}0&a_0\\a_0^*&0\end{smallmatrix}\right)\), \(B_j=\left(\begin{smallmatrix}0&a_j\\a_j^*&0\end{smallmatrix}\right)\) and \(\Theta(x)=\sum_{j=1}^n B_jxB_j\) gives
\[
 \Delta_m\Bigl(a_0+\sum_{j=1}^n a_j\otimes s_j\Bigr)
   =e^{-1/2}\inf_{b>0,\,\mathcal C_b-\Theta\succ 0}\Delta_{2m}(b)
    \exp\!\left[\frac12\operatorname{tr}_{2m}\bigl(A(\mathcal C_b+\Theta)^{-1}(A)\bigr)\right],
 \tag{3}
\]
and at \(a_0=0\) the identity \(\operatorname{cap}(\Theta)=\operatorname{cap}(\eta_0)^2\) for \(\eta_0(x)=\sum_j a_jxa_j^*\) recovers \(\Delta_m(\sum_j a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta_0)^{1/(2m)}\).

## Argument

### Spectral-calculus proof of the finite-dimensional inverse comparison

This section replaces [A finite-dimensional inverse comparison](Yin_C_F0124_v1.md#a-finite-dimensional-inverse-comparison) of `Yin_C_F0124_v1`, eliminating the Woodbury/block-elimination resolvent perturbation formula and the separate \(P=0\) case split.

**Lemma (Inverse comparison for a contractive selfadjoint perturbation of an involution).**
Let \(\mathcal H\) be a finite-dimensional Hilbert space, let \(A=A^*\in B(\mathcal H)\) satisfy \(\|A\|\le\rho<1\), and let \(J=J^*=J^{-1}\in B(\mathcal H)\) be a selfadjoint involution.
Then \(J-A\) is invertible, and \(L:=(J-A)^{-1}\) is selfadjoint and satisfies
\[
 L=(J-A)^{-1}\le(I-A)^{-1},\qquad
 \|L\|\le(1-\rho)^{-1}.
 \tag{4}
\]
If, additionally, \(\mathcal H=M_d(\mathbb C)\) with the Hilbert--Schmidt inner product, \(A\) is completely positive, and \(J(X)=UXU\) for a selfadjoint unitary \(U\in M_d(\mathbb C)\), then \(L\) is completely positive.

*Proof.*
Since \(J^2=I\) and \(\|JA\|\le\|J\|\|A\|\le\rho<1\), the operator \(I-JA\) is invertible with norm-convergent Neumann series \((I-JA)^{-1}=\sum_{k=0}^\infty(JA)^k\) and \(\|(I-JA)^{-1}\|\le(1-\rho)^{-1}\).
Factoring \(J-A=J(I-JA)\) shows that \(J-A\) is invertible with
\[
 L=(J-A)^{-1}=(I-JA)^{-1}J=\sum_{k=0}^\infty(JA)^kJ.
 \tag{5}
\]
Because \(J-A\) is selfadjoint, \(L=L^*\), and \(\|L\|\le\|(I-JA)^{-1}\|\|J\|\le(1-\rho)^{-1}\).
When \(\mathcal H=M_d(\mathbb C)\), \(A\) is completely positive and \(J(X)=UXU\) with \(U=U^*=U^{-1}\), each summand \((JA)^kJ\) is a composition of completely positive maps, and because the finite-dimensional completely positive cone is norm-closed, (5) implies that \(L\) is completely positive.

To prove the order bound \(L\le(I-A)^{-1}\), set
\[
 D_0:=I-A,\qquad
 P:=\frac{I-J}{2},\qquad
 T:=D_0^{-1/2}PD_0^{-1/2}.
\]
Because \(A=A^*\) and \(\|A\|\le\rho<1\), we have \((1-\rho)I\le D_0\le(1+\rho)I\), so \(D_0>0\) and
\[
 D_0^{-1}\ge(1+\rho)^{-1}I>\frac12 I.
\]
Because \(J=J^*\) and \(J^2=I\), \(P\) is an orthogonal projection (\(P^*=P=P^2\)) and \(J=I-2P\), so
\[
 J-A=D_0-2P=D_0^{1/2}(I-2T)D_0^{1/2}.
\]
Clearly \(T=(PD_0^{-1/2})^*(PD_0^{-1/2})\ge 0\), and its nonzero eigenvalues coincide with those of \((PD_0^{-1/2})(PD_0^{-1/2})^*=PD_0^{-1}P\).
For every nonzero \(v\in\operatorname{ran}P\), we have \(Pv=v\) and
\[
 \langle v,PD_0^{-1}Pv\rangle=\langle v,D_0^{-1}v\rangle\ge(1+\rho)^{-1}\|v\|^2>\frac12\|v\|^2,
\]
while \(PD_0^{-1}P\) vanishes on \(\ker P\).
Hence every nonzero eigenvalue of \(PD_0^{-1}P\), and therefore every nonzero eigenvalue of \(T\), lies in \([(1+\rho)^{-1},\infty)\subset(\frac12,\infty)\).
It follows that
\[
 \operatorname{spec}(T)\subseteq\{0\}\cup\Bigl(\frac12,\infty\Bigr).
\]
On the set \(\{0\}\cup(\frac12,\infty)\), the scalar function \(t\mapsto(1-2t)^{-1}\) is well-defined and satisfies \((1-2\cdot 0)^{-1}=1\) and \((1-2t)^{-1}<0<1\) for all \(t>\frac12\), so \((1-2t)^{-1}\le 1\) on \(\operatorname{spec}(T)\).
By finite-dimensional spectral calculus for the selfadjoint operator \(T\), \(I-2T\) is invertible and \((I-2T)^{-1}\le I\).
Note that this holds without any separate case split when \(P=0\) (where \(T=0\)) or \(P=I\).
Conjugating by the positive invertible operator \(D_0^{-1/2}\) gives
\[
 (J-A)^{-1}=D_0^{-1/2}(I-2T)^{-1}D_0^{-1/2}\le D_0^{-1/2}I\,D_0^{-1/2}=D_0^{-1}=(I-A)^{-1},
\]
completing the proof of (4). \(\square\)

### Assembly with the retained `v1` proof sections

The remainder of the proof of the statement is unchanged from [Yin_C_F0124_v1](Yin_C_F0124_v1.md), which passed the isolated whole-proof review [Yin_R_F0178](../audits/reviews/Yin_R_F0178_v1.md#affine-infimum-whole-proof).
Specifically:

1. In [Yin_C_F0124_v1#eliminate-the-support-corner](Yin_C_F0124_v1.md#eliminate-the-support-corner), the compression \(A=\Psi_{ee}\) on the Hilbert--Schmidt space \(M_e\) satisfies \(A=A^*\), \(\|A\|\le\rho<1\) and complete positivity, and \(J(X)=UXU\) with \(U=\operatorname{sign}(H_e)=U^*=U^{-1}\).
   The only properties of \(L=(J-A)^{-1}\) consumed there and in [Yin_C_F0124_v1#apply-the-established-positive-cone-minimum](Yin_C_F0124_v1.md#apply-the-established-positive-cone-minimum) are selfadjointness \(L=L^*\), complete positivity of \(L\), the norm bound \(\|L\|\le(1-\rho)^{-1}\) and the Hilbert--Schmidt order inequality \(L\le(I-A)^{-1}\).
   All four are established by the Lemma above.
2. Combining the Lemma above with the unchanged sections [Maximize over the deterministic mean](Yin_C_F0124_v1.md#maximize-over-the-deterministic-mean), [The support of the real resolvent contributes determinant one](Yin_C_F0124_v1.md#the-support-of-the-real-resolvent-contributes-determinant-one), [Eliminate the support corner](Yin_C_F0124_v1.md#eliminate-the-support-corner), [Apply the established positive-cone minimum](Yin_C_F0124_v1.md#apply-the-established-positive-cone-minimum) and [Connection to a freely chosen positive matrix](Yin_C_F0124_v1.md#connection-to-a-freely-chosen-positive-matrix) yields the global upper bound of [Section 2](Yin_C_F0124_v1.md#2-the-global-comparison).
3. Combining that global upper bound with the unchanged sections [Section 1](Yin_C_F0124_v1.md#1-exact-formula-and-freely-variable-domain), [Section 3](Yin_C_F0124_v1.md#3-a-physical-approximating-sequence), [Section 4](Yin_C_F0124_v1.md#4-centered-reduction-by-finite-matrix-optimization), [Section 5](Yin_C_F0124_v1.md#5-arbitrary-complex-coefficients-and-spectral-shifts), [Section 6](Yin_C_F0124_v1.md#6-relation-to-yin_c_f0121-and-proof-boundary) and [Section 7](Yin_C_F0124_v1.md#7-exact-normalization-and-degeneracy-checks) completes the proof of (2), (3) and the exact centered MS24 recovery, using the same direct external dependencies ([Yin_C_F0119](Yin_C_F0119_v1.md), [Yin_C_F0120](Yin_C_F0120_v1.md#existence-strict-convexity-along-positive-cone-paths-and-uniqueness) and [Yin_L_F0039](../ledger/Yin_L_F0039_v1.md)).

## Scope and review boundary

This revision changes only the finite-dimensional inverse-comparison lemma used inside the global comparison proof, without altering any hypothesis, strict domain boundary, normalization or conclusion of [Yin_C_F0124_v1](Yin_C_F0124_v1.md).
The original assessment remains selected from [Yin_C_F0124_v1](Yin_C_F0124_v1.md#decision-isolated-whole-review-adoption) until the replacement lemma and its assembly interface pass isolated independent review.

## Current assessment
[Selected decision](#decision-isolated-review-v2-20261211)

## Assessment history

### Decision isolated-review-v2-20261211

| Field | Value |
| --- | --- |
| date | 2026-12-11T09:57 |
| status | proved |
| reason | Adopt the independently reviewed spectral-calculus inverse-comparison replacement and its assembly with the unchanged reviewed Yin_C_F0124_v1 proof sections; the statement, strict Hilbert-Schmidt domain, attribution provenance and MS24 recovery are unchanged, and Yin_C_F0124_v1 remains preserved untouched. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Exact selfadjoint strict Hilbert-Schmidt determinant infimum, centered MS24 reduction and arbitrary complex-coefficient hermitization. |
| argument | [Spectral-calculus inverse comparison and assembly](#argument) | Replacement single-operator spectral-calculus proof of the involution inverse comparison and explicit interface assembly with the unchanged Yin_C_F0124_v1 sections. |
| argument | [Retained v1 global comparison sections](Yin_C_F0124_v1.md#affine-hs-variation-tests) | Unchanged mean-maximization, determinant-one support corner, support-corner elimination, effective minimum and trial-matrix comparison sections outside the replaced inverse-comparison lemma. |
| argument | [Retained v1 approximation, capacity and hermitization](Yin_C_F0124_v1.md#3-a-physical-approximating-sequence) | Unchanged physical approximating sequence, finite capacity reduction, arbitrary complex hermitization and normalization checks in Sections 1 through 7 of Yin_C_F0124_v1. |
| dependency | [Yin_C_F0119 affine Dyson primitive](Yin_C_F0119_v1.md#yin_c_f0119) | Regularized Dyson identity and logarithmic primitive consumed by the assembled global comparison and physical approximating sequence. |
| dependency | [Yin_C_F0120 finite positive-cone minimum](Yin_C_F0120_v1.md#existence-strict-convexity-along-positive-cone-paths-and-uniqueness) | Finite-dimensional positive-cone minimization consumed on the kernel corner and in the centered capacity reduction. |
| dependency | [Yin_L_F0039 elementary capacity identities](../ledger/Yin_L_F0039_v1.md#conventions-and-elementary-capacity-identities) | Elementary capacity duality and congruence scaling identities consumed in the centered MS24 reduction. |
| review | [Isolated v2 lemma and assembly finding](../audits/reviews/Yin_R_F0392_v1.md#c-f0124-v2-finding) | Isolated independent mathematical review of the replacement spectral-calculus lemma and its exact assembly interface with Yin_C_F0124_v1 performed at 2026-12-11T09:52 UTC. |
| review | [Retained isolated v1 whole-proof finding](../audits/reviews/Yin_R_F0178_v1.md#affine-infimum-whole-proof) | Prior isolated independent whole-proof review covering all unchanged Yin_C_F0124_v1 sections and their retained foundations at its stated scope. |
