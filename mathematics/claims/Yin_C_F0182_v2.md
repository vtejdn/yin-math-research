---
author: Yin
---

# Pointwise order of the strict Hilbert--Schmidt and unrestricted affine quadratic energies

## Revision overview and proof-version status

Record kind: revised complete proof version of [Yin_C_F0182_v1](Yin_C_F0182_v1.md#statement) with unchanged mathematical statement, examples and coincidence cases (and sharpening the sufficient commutation equality condition to an exact necessary-and-sufficient characterization).
Date: 2026-12-11.
Goal: [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This version preserves the original Hermitian/skew-Hermitian block-decomposition and Schur-complement proof in [Yin_C_F0182_v1](Yin_C_F0182_v1.md) untouched as historical alternative support, and leaves `Current assessment` unselected (matching `Yin_C_F0182_v1`) until this candidate proof passes isolated independent review.
The proof-version transition is recorded in the [affine proof-simplification ledger](../ledger/Yin_L_F0079_v3.md).

Compared with [Yin_C_F0182_v1](Yin_C_F0182_v1.md), this version removes the Hermitian/skew-Hermitian \(2\times 2\) block decomposition of \(K(X)=PXP^{-1}\), the involution identities from \(KJK=J\), the block identity \(B(D+I)^{-1}B^*=A-I\) and the Schur complement \(F\), replacing them by evaluating the inner quadratic maximization for \(q_{\mathrm{gen}}(R)\) at the explicit trial matrix \(X_{jk}=\frac{2p_k}{p_j+p_k}w_{jk}\) in an eigenbasis of \(P\).

## Statement

Here \(m\) is a positive integer and the finite noise family may be empty.
For the determinant interpretation, \(s_1,\ldots,s_n\) are freely independent standard semicircular elements in a finite von Neumann algebra \((M,\tau)\) with faithful normal tracial state, and the determinant trace is \(\operatorname{tr}_m\otimes\tau\) with \(\operatorname{tr}_m:=\operatorname{Tr}/m\).
The energy comparison itself is finite-dimensional.

### Common positive coordinates

Let all coefficients of
\[
 S=a+\sum_{j=1}^n a_j\otimes s_j
\]
be selfadjoint matrices in \(M_m(\mathbb C)\), and let \(\eta(X):=\sum_{j=1}^n a_jXa_j\).
All finite matrix traces in this material are unnormalized.
Put
\[
 \mathcal B_\eta:=\{b>0:\mathcal C_b-\eta\succ 0\text{ on Hilbert--Schmidt space}\},\qquad
 \mathcal C_b(X):=bXb.
\]
For every \(R>0\), define
\[
 H_R:=I_m+\eta(R),\qquad
 b_R:=R^{-1/2}\bigl(R^{1/2}H_RR^{1/2}\bigr)^{1/2}R^{-1/2}.
 \tag{1}
\]
Then
\[
 b_RRb_R-\eta(R)=I_m.
 \tag{2}
\]
The map \(R\mapsto b_R\) is a bijection from \(\{R>0\}\) onto \(\mathcal B_\eta\), with inverse
\[
 R_b=(\mathcal C_b-\eta)^{-1}(I_m)>0.
 \tag{3}
\]
Taking determinants in (2) yields
\[
 2\log\det b_R=\log\det H_R-\log\det R.
 \tag{4}
\]
Consequently the determinant/capacity factors coincide exactly before taking any infimum.

### Quadratic energy order

Let
\[
 h_R:=(\mathcal C_{b_R}+\eta)^{-1}(a)=h_R^*,\qquad
 Z_R:=\bigl(Z\mapsto H_RZR^{-1}+\eta(Z^*)\bigr)^{-1}(a).
\]
The first inverse is complex-linear and preserves adjoints; the second is real-linear on \(M_m(\mathbb C)\).
Define
\[
 q_{\mathrm{HS}}(R):=\operatorname{Tr}(ah_R),\qquad
 q_{\mathrm{gen}}(R):=\operatorname{Re}\operatorname{Tr}(aZ_R).
\]
After the bijection (1), the logarithmic objectives are
\[
 \Phi_{\mathrm{HS}}(b_R):=\frac{\log\det H_R-\log\det R-m+q_{\mathrm{HS}}(R)}{2m},\qquad
 \Phi_{\mathrm{gen}}(R):=\frac{\log\det H_R-\log\det R-m+q_{\mathrm{gen}}(R)}{2m}.
 \tag{5}
\]
Then for every \(R>0\),
\[
 0\le q_{\mathrm{HS}}(R)\le q_{\mathrm{gen}}(R),\qquad
 \Phi_{\mathrm{HS}}(b_R)\le\Phi_{\mathrm{gen}}(R).
 \tag{6}
\]
Equality \(q_{\mathrm{HS}}(R)=q_{\mathrm{gen}}(R)\) holds if and only if \([P,w]=0\), where \(P:=b_R^{1/2}Rb_R^{1/2}\) and \(w:=b_R^{1/2}h_Rb_R^{1/2}\); in particular, the inequality can be strict even when \(\eta=0\).
The proof of (6) is purely finite-dimensional and uses neither determinant equality; the centered determinant consequence in the examples uses [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement).

## Proof dependencies and inputs

The proof uses two finite-dimensional inputs:

- [Yin_C_F0164](Yin_C_F0164_v1.md#argument) for the strict domain \(\mathcal B_\eta\), the bijection \(R\mapsto b_R\) satisfying (2)--(3), and the Hilbert--Schmidt norm bound \(\|\Psi\|_{2\to 2}<1\) for \(\Psi=\mathcal C_{b_R^{-1/2}}\eta\mathcal C_{b_R^{-1/2}}\).
- [Yin_C_F0126_v2](Yin_C_F0126_v2.md#regularized-objective-and-strict-concavity-of-the-inner-quadratic-form) (at \(\varepsilon=1\), \(Q=R\), with selfadjoint coefficients so \(\rho=\eta\)) for strict positivity and symmetry of the real quadratic form \(B_{1,R}(Z)=\operatorname{Tr}(Z^*H_RZR^{-1})+\operatorname{Re}\operatorname{Tr}(Z^*\eta(Z^*))\) and its quadratic-maximization identity \(q_{\mathrm{gen}}(R)=\max_{Z\in M_m(\mathbb C)}\{2\operatorname{Re}\operatorname{Tr}(aZ)-B_{1,R}(Z)\}\).

The remaining comparison limit concerning the reverse infimum bound stays in [Yin_L_F0054](../ledger/Yin_L_F0054_v1.md#limit-of-the-implication).

## Argument

### Direct variational trial proof

Fix \(R>0\) and abbreviate \(b:=b_R\).
Set
\[
 P:=b^{1/2}Rb^{1/2}>0,\qquad
 c:=b^{-1/2}ab^{-1/2}=c^*,\qquad
 \Psi:=\mathcal C_{b^{-1/2}}\eta\mathcal C_{b^{-1/2}},
\]
and equip the real vector space \(M_m(\mathbb C)\) with the inner product \(\langle U,V\rangle_{\mathbb R}:=\operatorname{Re}\operatorname{Tr}(U^*V)\).
By [Yin_C_F0164](Yin_C_F0164_v1.md#argument), \(\Psi\) is completely positive, Hilbert--Schmidt selfadjoint and satisfies \(\|\Psi\|_{2\to 2}<1\), so \(I+\Psi\) is positive definite on \(M_m(\mathbb C)\).
Put \(w:=b^{1/2}h_Rb^{1/2}\).
Since \(c=c^*\) and \(\Psi\) preserves adjoints, \(w=(I+\Psi)^{-1}(c)\) is Hermitian, and
\[
 q_{\mathrm{HS}}(R)=\operatorname{Tr}(ah_R)=\langle c,w\rangle_{\mathbb R}=\langle w,(I+\Psi)w\rangle_{\mathbb R}\ge 0.
 \tag{7}
\]

By (2), \(b^{-1/2}H_Rb^{-1/2}=b^{1/2}Rb^{1/2}=P\) and \(b^{-1/2}R^{-1}b^{-1/2}=P^{-1}\).
Under the bijection \(X=b^{1/2}Zb^{1/2}\) on \(M_m(\mathbb C)\), write \(K(X):=PXP^{-1}\).
Then \(\operatorname{Re}\operatorname{Tr}(aZ)=\langle c,X\rangle_{\mathbb R}\), \(\operatorname{Tr}(Z^*H_RZR^{-1})=\operatorname{Tr}(X^*PXP^{-1})=\langle X,K(X)\rangle_{\mathbb R}\) and \(\operatorname{Re}\operatorname{Tr}(Z^*\eta(Z^*))=\operatorname{Re}\operatorname{Tr}(X^*\Psi(X^*))=\langle X,\Psi(X^*)\rangle_{\mathbb R}\).
Hence the inner quadratic maximization of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#regularized-objective-and-strict-concavity-of-the-inner-quadratic-form) at \(\varepsilon=1\) transforms into
\[
 q_{\mathrm{gen}}(R)
   =\max_{X\in M_m(\mathbb C)}
    \bigl\{2\langle c,X\rangle_{\mathbb R}-\langle X,K(X)+\Psi(X^*)\rangle_{\mathbb R}\bigr\},
 \tag{8}
\]
attained uniquely at \(X_{\mathrm{opt}}:=b^{1/2}Z_Rb^{1/2}\), which solves \(K(X_{\mathrm{opt}})+\Psi(X_{\mathrm{opt}}^*)=c\).

Choose an orthonormal basis of \(\mathbb C^m\) in which \(P=\operatorname{diag}(p_1,\ldots,p_m)\) with \(p_1,\ldots,p_m>0\), and define a trial matrix \(X\in M_m(\mathbb C)\) in this basis by
\[
 X_{jk}:=\frac{2p_k}{p_j+p_k}\,w_{jk}
 \qquad (1\le j,k\le m).
 \tag{9}
\]
Because \(w=w^*\) (\(w_{kj}=\overline{w_{jk}}\)), we have \((X^*)_{jk}=\overline{X_{kj}}=\frac{2p_j}{p_j+p_k}w_{jk}\), so
\[
 X+X^*=2w,\qquad
 K(X)=PXP^{-1}=X^*.
 \tag{10}
\]
Write \(X=w+iy\), where \(y:=\frac{1}{2i}(X-X^*)=y^*\) has entries \(y_{jk}=\frac{i(p_j-p_k)}{p_j+p_k}w_{jk}\) in the chosen basis; then \(X^*=w-iy\).
Using \(c=c^*\), \(w=w^*\), \(y=y^*\), the fact that \(\Psi\) is complex-linear, adjoint-preserving and Hilbert--Schmidt selfadjoint (so \(\operatorname{Tr}(cy)\), \(\operatorname{Tr}(wy)\) and \(\operatorname{Tr}(w\Psi(y))=\operatorname{Tr}(y\Psi(w))\) are real), and (10), we obtain
\[
 \langle c,X\rangle_{\mathbb R}
   =\operatorname{Re}\operatorname{Tr}\bigl(c(w+iy)\bigr)
   =\operatorname{Tr}(cw)
   =\langle c,w\rangle_{\mathbb R},
\]
\[
 \langle X,K(X)\rangle_{\mathbb R}
   =\operatorname{Re}\operatorname{Tr}\bigl((X^*)^2\bigr)
   =\operatorname{Re}\operatorname{Tr}\bigl((w-iy)^2\bigr)
   =\operatorname{Tr}(w^2)-\operatorname{Tr}(y^2),
\]
and
\[
 \langle X,\Psi(X^*)\rangle_{\mathbb R}
   =\operatorname{Re}\operatorname{Tr}\bigl((w-iy)(\Psi(w)-i\Psi(y))\bigr)
   =\operatorname{Tr}\bigl(w\Psi(w)\bigr)-\operatorname{Tr}\bigl(y\Psi(y)\bigr).
\]
Adding the last two identities yields
\[
 \langle X,K(X)+\Psi(X^*)\rangle_{\mathbb R}
   =\langle w,(I+\Psi)w\rangle_{\mathbb R}-\langle y,(I+\Psi)y\rangle_{\mathbb R}.
\]
Substituting this trial matrix \(X\) into (8) and applying (7) gives
\[
 \begin{aligned}
 q_{\mathrm{gen}}(R)
   &\ge 2\langle c,X\rangle_{\mathbb R}-\langle X,K(X)+\Psi(X^*)\rangle_{\mathbb R}\\
   &=2\langle c,w\rangle_{\mathbb R}-\langle w,(I+\Psi)w\rangle_{\mathbb R}+\langle y,(I+\Psi)y\rangle_{\mathbb R}\\
   &=q_{\mathrm{HS}}(R)+\langle y,(I+\Psi)y\rangle_{\mathbb R}
    \ge q_{\mathrm{HS}}(R)\ge 0,
 \end{aligned}
 \tag{11}
\]
because \(I+\Psi>0\) on Hilbert--Schmidt space.
Together with (4) and (5), this proves (6).

For the equality condition, the entry formula \(y_{jk}=\frac{i(p_j-p_k)}{p_j+p_k}w_{jk}\) shows that \(y=0\) if and only if \([P,w]=0\).
If \([P,w]\ne 0\), then \(y\ne 0\), so strict positivity of \(I+\Psi\) in (11) gives \(q_{\mathrm{gen}}(R)>q_{\mathrm{HS}}(R)\).
Conversely, if \([P,w]=0\), then \(K(w)=PwP^{-1}=w\) and \(w^*=w\), so \(K(w)+\Psi(w^*)=(I+\Psi)w=c\), which forces \(X_{\mathrm{opt}}=w\) and \(q_{\mathrm{gen}}(R)=\langle c,w\rangle_{\mathbb R}=q_{\mathrm{HS}}(R)\).

### Strict example and coincidence cases

Take zero noise (\(\eta=0\)), \(m=2\),
\[
 a=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 R=\operatorname{diag}(1,4),\qquad
 b_R=\operatorname{diag}(1,1/2).
\]
Then
\[
 Z_R=aR=\begin{pmatrix}0&4\\1&0\end{pmatrix},\qquad
 h_R=b_R^{-1}ab_R^{-1}=\begin{pmatrix}0&2\\2&0\end{pmatrix},
\]
so \(q_{\mathrm{gen}}(R)=5\), \(q_{\mathrm{HS}}(R)=4\), and \(\Phi_{\mathrm{gen}}(R)-\Phi_{\mathrm{HS}}(b_R)=\frac14\).
Thus the domain bijection and identical determinant factors do not make the full objectives identical, even without noise.

If \(a=0\), both energies vanish at every trial \(R>0\); [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) and (1)--(4) then directly yield the centered [Yin_C_F0124](Yin_C_F0124_v2.md#statement) formula, including zero capacity.
For scalar selfadjoint data \(\eta(r)=\sigma r\) and \(a\in\mathbb R\), one has \(b_r^2=\sigma+r^{-1}\) and \(Z_r=h_r=\frac{a}{r^{-1}+2\sigma}=\frac{a}{b_r^2+\sigma}\), giving a complete pointwise change of variables for every scalar mean, including \(\sigma=0\).

## Scope and review boundary

This revision proves the exact same pointwise quadratic-energy and objective inequalities as [Yin_C_F0182_v1](Yin_C_F0182_v1.md) (and additionally establishes necessity as well as sufficiency of \([P,w]=0\) for equality), while replacing the Hermitian/skew-Hermitian block-operator and Schur-complement proof with the direct trial matrix (9) in the variational formula (8).
No mathematical assessment is selected here until this revised proof passes isolated independent review.

## Assessment history

### Decision isolated-review-v2-20261211

| Field | Value |
| --- | --- |
| date | 2026-12-11T18:08 |
| status | proved |
| reason | Adopt the independently reviewed direct eigenbasis trial-matrix proof in Yin_C_F0182_v2, establishing the pointwise quadratic-energy and objective inequalities together with the exact necessary-and-sufficient commutation equality characterization [P,w]=0; Yin_C_F0182_v1 remains preserved as historical alternative support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Exact common positive coordinates, pointwise quadratic-energy and objective inequalities, exact commutation equality characterization [P,w]=0, strict example and coincidence cases. |
| argument | [Direct eigenbasis trial-matrix proof](#argument) | Complete revised proof evaluating the inner quadratic maximization for q_gen(R) at the explicit trial matrix X_{jk}=(2p_k/(p_j+p_k))w_{jk} in an eigenbasis of P, together with the necessary-and-sufficient equality proof, strict counterexample and coincidence checks. |
| dependency | [Yin_C_F0164 bijection and norm bound](Yin_C_F0164_v1.md#argument) | Strict domain B_eta, bijection R to b_R, and Hilbert--Schmidt norm bound on Psi. |
| dependency | [Yin_C_F0126_v2 inner quadratic form](Yin_C_F0126_v2.md#regularized-objective-and-strict-concavity-of-the-inner-quadratic-form) | Strict positivity, symmetry and quadratic-maximization characterization of q_gen(R) at epsilon equal to 1 for selfadjoint coefficients. |
| review | [Isolated v2 whole-proof finding](../audits/reviews/Yin_R_F0392_v3.md#c-f0182-v2-finding) | Complete isolated independent mathematical review of Yin_C_F0182_v2 and its direct interfaces performed at 2026-12-11T18:03 UTC. |

## Current assessment

[Selected decision](#decision-isolated-review-v2-20261211)

