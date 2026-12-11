---
author: Yin
---

# Every strictly positive selfadjoint affine pencil: matrix-inequality minimum and positivity certificate

## Revision overview and proof-version status

Record kind: revised complete proof version of the final matrix-supersolution theorem in [Yin_C_F0121_v1](Yin_C_F0121_v1.md#minimum-over-all-matrix-supersolutions) with unchanged mathematical statement and hypotheses.
Date: 2026-12-11.
Goal: [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This version preserves the original staged norm-certificate, spectral-radius-certificate and matrix-supersolution proof in [Yin_C_F0121_v1](Yin_C_F0121_v1.md) untouched as historical alternative support, and retains the reviewed `v1` decision in `Current assessment` until this candidate proof passes isolated independent review.
The proof-version transition is recorded in the [affine proof-simplification ledger](../ledger/Yin_L_F0079_v3.md).

Compared with [Yin_C_F0121_v1](Yin_C_F0121_v1.md), this version removes two pieces of auxiliary machinery:

- The proof of the least-feasible-matrix inequality \(q\le R\) (\(R\in\mathcal B\)) replaces the monotone iteration \(q_{k+1}=(a_0-\eta(q_k))^{-1}\), finite-depth Fock compressions, subtree Schur elimination, scalar orthogonal-complement extension and strong resolvent convergence with a direct four-line Cauchy--Schwarz inequality on the Fock square completion using \((I+T)^*(w\otimes\Omega)=w\otimes\Omega\).
- Global minimality and strict uniqueness of \(q\) on \(\mathcal B\) are proved simultaneously by strict concavity of \(h(t)=\frac{d}{dt}J(q+tY)=\operatorname{Tr}(F(q+tY)Y)\) along the segment from \(q\) to \(R\ne q\), removing differentiation of the gap Dyson equation, the auxiliary map \(\Phi_q\), the spectral-radius estimate \(r(\Phi_q)<1\) and the Hessian calculation at \(q\).

## Statement

Let \((M,\tau)\) be a finite von Neumann algebra with faithful normal tracial state, and let \(s_1,\ldots,s_n\in M\) be freely independent standard semicircular elements, allowing \(n=0\).
Let \(a_0,a_1,\ldots,a_n\in M_m(\mathbb C)\) be selfadjoint matrices, and set
\[
 S:=a_0\otimes 1+\sum_{j=1}^n a_j\otimes s_j\in M_m(M),\qquad
 \eta(X):=\sum_{j=1}^n a_jXa_j\qquad (X\in M_m(\mathbb C)).
\]
Write \(\varphi_m:=\operatorname{tr}_m\otimes\tau\) with \(\operatorname{tr}_m:=\operatorname{Tr}/m\), and \(E:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau\); all finite matrix traces below are unnormalized.
For every positive definite matrix \(R\in M_m(\mathbb C)\), define
\[
 F(R):=a_0-R^{-1}-\eta(R),\qquad
 L(R):=\begin{pmatrix}a_0-\eta(R)&I_m\\I_m&R\end{pmatrix},
\]
\[
 \mathcal B:=\{R>0:L(R)\ge 0\}=\{R>0:F(R)\ge 0\},\qquad
 \mathcal B_{\mathrm{str}}:=\{R>0:L(R)>0\}=\{R>0:F(R)>0\},
\]
and
\[
 J(R):=-\log\det R+\operatorname{Tr}(a_0R)-\tfrac12\operatorname{Tr}(\eta(R)R)-m.
 \tag{1}
\]
Then \(S\) is strictly positive, meaning \(S\ge\gamma I\) for some \(\gamma>0\), if and only if \(\mathcal B_{\mathrm{str}}\ne\varnothing\).
Whenever \(S\) is strictly positive,
\[
 \log\Delta_{\varphi_m}(S)
   =\frac1m\min_{R\in\mathcal B}J(R)
   =\frac1m\inf_{R\in\mathcal B_{\mathrm{str}}}J(R).
 \tag{2}
\]
Equivalently, setting
\[
 P(R):=R^{-1/2}\exp\!\left(R^{1/2}\bigl(a_0-\tfrac12\eta(R)\bigr)R^{1/2}-I_m\right)R^{-1/2}>0,
 \tag{3}
\]
one has
\[
 \Delta_{\varphi_m}(S)
   =\min_{R\in\mathcal B}\Delta_{\operatorname{tr}_m}(P(R))
   =\inf_{R\in\mathcal B_{\mathrm{str}}}\Delta_{\operatorname{tr}_m}(P(R)).
 \tag{4}
\]
The minimum over \(\mathcal B\) is attained uniquely at \(q:=E(S^{-1})\), which satisfies \(q>0\),
\[
 q^{-1}=a_0-\eta(q)\qquad(\text{that is, }F(q)=0),\qquad
 q\le R\quad\text{for every }R\in\mathcal B.
 \tag{5}
\]
The infimum over \(\mathcal B_{\mathrm{str}}\) is not attained.
Replacing \(S\) by \(-S\) gives the corresponding result for strictly negative selfadjoint pencils, whereas indefinite pencils and positive pencils whose spectrum contains zero (such as \(2+s\) with \(b=1\in\mathcal B\)) remain outside the hypotheses.

## Proof dependencies and inputs

The proof uses two direct inputs:

- [Yin_C_F0119](Yin_C_F0119_v1.md#yin_c_f0119) for the selfadjoint operator-valued Dyson equation and logarithmic-determinant primitive continued analytically from the upper half-plane across a real spectral gap of \(S\).
- [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004) for the color-preserving noncrossing-pairing formula expressing joint moments of freely independent standard semicircular elements, used to identify the GNS representation of \(W^*(s_1,\ldots,s_n)\) with the full Fock space realization \(s_j^{\mathcal F}=\ell_j+\ell_j^*\) when \(n\ge 1\).

## Argument

### Schur complement and Fock square completion

For every \(R>0\), multiplying \(L(R)\) on the left by \(\left(\begin{smallmatrix}I_m&-R^{-1}\\0&I_m\end{smallmatrix}\right)\) and on the right by its adjoint produces \(\operatorname{diag}(F(R),R)\).
Hence \(L(R)\ge 0\) if and only if \(F(R)\ge 0\), and \(L(R)>0\) if and only if \(F(R)>0\); in particular, \(\mathcal B\) and \(\mathcal B_{\mathrm{str}}\) are convex sets defined by affine matrix inequalities.

When \(n=0\), we have \(\eta=0\), \(S=a_0\otimes 1\) and \(F(R)=a_0-R^{-1}\), so \(F(R)\ge\delta I_m\) directly implies \(S\ge(R^{-1}+\delta I_m)\otimes 1>\delta I\); conversely, if \(S\ge\gamma I\), then \(a_0\ge\gamma I_m\), \(q(t):=(a_0-tI_m)^{-1}\in\mathcal B_{\mathrm{str}}\) for \(0<t<\gamma\), \(q=a_0^{-1}\in\mathcal B\), and \(a_0\ge R^{-1}\) implies \(q=a_0^{-1}\le R\) for every \(R\in\mathcal B\).

Assume now that \(n\ge 1\), and set \(\mathcal N:=W^*(s_1,\ldots,s_n)\subseteq M\).
Consider the full Fock space \(\mathcal F(\mathbb C^n):=\mathbb C\Omega\oplus\bigoplus_{k=1}^\infty(\mathbb C^n)^{\otimes k}\) with orthonormal basis \(e_1,\ldots,e_n\) of \(\mathbb C^n\), vacuum vector \(\Omega\), and left creation operators \(\ell_j\xi:=e_j\otimes\xi\), which satisfy \(\ell_i^*\ell_j=\delta_{ij}1_{\mathcal F}\) and \(\ell_j^*\Omega=0\).
With inner products conjugate-linear in the first slot and linear in the second slot, expanding \(s_{i_1}^{\mathcal F}\cdots s_{i_r}^{\mathcal F}\Omega\) for \(s_j^{\mathcal F}:=\ell_j+\ell_j^*\) matches right-to-left Dyck cancellations bijectively with color-preserving noncrossing pair partitions of \(\{1,\ldots,r\}\), matching the joint semicircular moments \(\tau(s_{i_1}\cdots s_{i_r})\) of [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004).
Since \(\tau|_{\mathcal N}\) is faithful and normal and the simple tensors \(e_{j_1}\otimes\cdots\otimes e_{j_k}\) lie in the span of polynomials in \(s_1^{\mathcal F},\ldots,s_n^{\mathcal F}\) applied to \(\Omega\) (by induction using \(e_{j_1}\otimes\cdots\otimes e_{j_k}=s_{j_1}^{\mathcal F}(e_{j_2}\otimes\cdots\otimes e_{j_k})-\delta_{j_1j_2}(e_{j_3}\otimes\cdots\otimes e_{j_k})\)), the map \(p(s)\hat 1\mapsto p(s^{\mathcal F})\Omega\) extends to a unitary \(V:L^2(\mathcal N,\tau)\to\mathcal F(\mathbb C^n)\) with \(V\hat 1=\Omega\).
Hence \(\pi(x):=V\lambda(x)V^*\) is a faithful normal \(*\)-isomorphism from \(\mathcal N\) onto \(\mathcal N_{\mathcal F}:=W^*(s_1^{\mathcal F},\ldots,s_n^{\mathcal F})\subseteq B(\mathcal F(\mathbb C^n))\) satisfying \(\pi(s_j)=\ell_j+\ell_j^*\) and \(\tau(x)=\langle\Omega,\pi(x)\Omega\rangle\) for all \(x\in\mathcal N\).
Write \(\pi_m:=\operatorname{id}_{M_m(\mathbb C)}\otimes\pi\), so that \(\langle u,E(X)v\rangle=\langle u\otimes\Omega,\pi_m(X)(v\otimes\Omega)\rangle\) for all \(X\in M_m(\mathcal N)\) and \(u,v\in\mathbb C^m\).

Given any \(R>0\), put \(c_j:=R^{1/2}a_jR^{1/2}=c_j^*\) and \(T:=\sum_{j=1}^n c_j\otimes\ell_j\in B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\).
Using \(\ell_i^*\ell_j=\delta_{ij}1_{\mathcal F}\), we have \(T^*T=\bigl(\sum_{j=1}^n c_j^2\bigr)\otimes 1_{\mathcal F}=\bigl(R^{1/2}\eta(R)R^{1/2}\bigr)\otimes 1_{\mathcal F}\) and \(T+T^*=\sum_{j=1}^n c_j\otimes s_j^{\mathcal F}\).
Because \(R^{1/2}a_0R^{1/2}=I_m+R^{1/2}\eta(R)R^{1/2}+R^{1/2}F(R)R^{1/2}\), direct expansion yields the exact square completion
\[
 \pi_m\bigl((R^{1/2}\otimes 1)S(R^{1/2}\otimes 1)\bigr)
   =(I+T)^*(I+T)+\bigl(R^{1/2}F(R)R^{1/2}\bigr)\otimes 1_{\mathcal F},
 \tag{6}
\]
where \(I:=I_m\otimes 1_{\mathcal F}\).

### Equivalence of strict positivity and strict feasibility

If \(R\in\mathcal B_{\mathrm{str}}\), then \(F(R)\ge\delta I_m\) for some \(\delta>0\).
Because \((I+T)^*(I+T)\ge 0\), (6) gives \(\pi_m((R^{1/2}\otimes 1)S(R^{1/2}\otimes 1))\ge(R^{1/2}F(R)R^{1/2})\otimes 1_{\mathcal F}\).
Conjugating by \(R^{-1/2}\otimes 1_{\mathcal F}\) yields \(\pi_m(S)\ge F(R)\otimes 1_{\mathcal F}\ge\delta I\), and faithfulness of the \(*\)-isomorphism \(\pi_m\) implies \(S\ge\delta I>0\) in \(M_m(M)\).

Conversely, suppose \(S\ge\gamma I\) with \(\gamma>0\).
For every real \(t\) with \(0\le t<\gamma\), the operator \(S-tI\ge(\gamma-t)I>0\) is strictly positive, so \(q(t):=E((S-tI)^{-1})\) is positive definite (as \((S-tI)^{-1}\ge\|S-tI\|^{-1}I\) and \(\tau\) is a state).
Continuing the selfadjoint operator-valued Dyson equation of [Yin_C_F0119](Yin_C_F0119_v1.md#yin_c_f0119) from the upper half-plane across the real spectral gap \((-\infty,\gamma)\) yields
\[
 q(t)^{-1}=a_0-tI_m-\eta(q(t)),
 \qquad\text{so}\qquad
 F(q(t))=tI_m
 \qquad (0\le t<\gamma).
 \tag{7}
\]
In particular, \(q(t)\in\mathcal B_{\mathrm{str}}\) for every \(t\in(0,\gamma)\), proving \(\mathcal B_{\mathrm{str}}\ne\varnothing\), while \(q:=q(0)=E(S^{-1})>0\) belongs to \(\mathcal B\) and satisfies \(F(q)=0\).

### Four-line Fock proof that \(q\) is the least feasible matrix

Assume \(S\ge\gamma I\) (\(\gamma>0\)) and \(n\ge 1\), and fix any \(R\in\mathcal B\).
Since \(F(R)\ge 0\), identity (6) gives
\[
 (I+T)^*(I+T)\le\pi_m\bigl((R^{1/2}\otimes 1)S(R^{1/2}\otimes 1)\bigr).
 \tag{8}
\]
Because \(T^*=\sum_{j=1}^n c_j\otimes\ell_j^*\) annihilates \(\mathbb C^m\otimes\Omega\), every vector \(w\in\mathbb C^m\) satisfies
\[
 (I+T)^*(w\otimes\Omega)=w\otimes\Omega.
\]
Fix any \(v\in\mathbb C^m\), put \(w:=R^{1/2}v\), and define
\[
 \zeta:=\pi_m\bigl((R^{1/2}\otimes 1)S(R^{1/2}\otimes 1)\bigr)^{-1}(w\otimes\Omega)
       =(R^{-1/2}\otimes 1_{\mathcal F})\pi_m(S)^{-1}(v\otimes\Omega).
\]
Then
\[
 \langle w\otimes\Omega,\zeta\rangle
   =\langle v\otimes\Omega,\pi_m(S)^{-1}(v\otimes\Omega)\rangle
   =\langle v,E(S^{-1})v\rangle
   =\langle v,qv\rangle\ge 0.
\]
Using \((I+T)^*(w\otimes\Omega)=w\otimes\Omega\), the Cauchy--Schwarz inequality in \(\mathbb C^m\otimes\mathcal F(\mathbb C^n)\), and (8) gives
\[
 \begin{aligned}
 \langle v,qv\rangle^2
   &=\bigl|\langle(I+T)^*(w\otimes\Omega),\zeta\rangle\bigr|^2
    =\bigl|\langle w\otimes\Omega,(I+T)\zeta\rangle\bigr|^2\\
   &\le\|w\otimes\Omega\|^2\,\langle\zeta,(I+T)^*(I+T)\zeta\rangle\\
   &\le\|w\|^2\,\bigl\langle\zeta,\pi_m\bigl((R^{1/2}\otimes 1)S(R^{1/2}\otimes 1)\bigr)\zeta\bigr\rangle\\
   &=\langle v,Rv\rangle\,\langle\zeta,w\otimes\Omega\rangle
    =\langle v,Rv\rangle\,\langle v,qv\rangle.
 \end{aligned}
 \tag{9}
\]
For every nonzero \(v\in\mathbb C^m\), strict positivity of \(q\) gives \(\langle v,qv\rangle>0\), so dividing (9) by \(\langle v,qv\rangle\) yields \(\langle v,qv\rangle\le\langle v,Rv\rangle\) (which holds trivially at \(v=0\)).
Therefore \(q\le R\) for every \(R\in\mathcal B\), establishing (5) (together with the already verified \(n=0\) case).

### Simultaneous global minimality and strict uniqueness

Because \(a_j=a_j^*\) for \(1\le j\le n\), the map \(\eta\) is symmetric for the unnormalized trace pairing, \(\operatorname{Tr}(\eta(X)Y)=\operatorname{Tr}(X\eta(Y))\).
Consequently, for every \(R>0\) and every Hermitian matrix \(Y\), the directional derivative of \(J\) in (1) is
\[
 DJ(R)[Y]=\operatorname{Tr}\bigl((-R^{-1}+a_0-\eta(R))Y\bigr)=\operatorname{Tr}(F(R)Y).
\]
Fix any \(R\in\mathcal B\) with \(R\ne q\), and set \(Y:=R-q\).
By (5), \(Y\ge 0\) and \(Y\ne 0\).
For \(t\in[0,1]\), put \(R_t:=q+tY>0\) and define \(h(t):=\frac{d}{dt}J(R_t)=\operatorname{Tr}(F(R_t)Y)\).
Differentiating \(F(R_t)=a_0-R_t^{-1}-\eta(R_t)\) twice with respect to \(t\) gives \(F'(R_t)=R_t^{-1}YR_t^{-1}-\eta(Y)\) and \(F''(R_t)=-2R_t^{-1}YR_t^{-1}YR_t^{-1}\), so
\[
 h''(t)
   =\operatorname{Tr}\bigl(F''(R_t)Y\bigr)
   =-2\operatorname{Tr}\bigl(R_t^{-1}YR_t^{-1}YR_t^{-1}Y\bigr)
   =-2\operatorname{Tr}\!\left(\bigl(R_t^{-1/2}YR_t^{-1/2}\bigr)^3\right).
 \tag{10}
\]
Because \(R_t>0\) and \(Y\ge 0\) is nonzero, the Hermitian matrix \(R_t^{-1/2}YR_t^{-1/2}\) is positive semidefinite and nonzero, so its cube is positive semidefinite with strictly positive trace.
Hence \(h''(t)<0\) for all \(t\in[0,1]\), meaning \(h\) is strictly concave on \([0,1]\).
At the endpoints, \(h(0)=\operatorname{Tr}(F(q)Y)=0\) by (7), while \(h(1)=\operatorname{Tr}(F(R)Y)=\operatorname{Tr}(Y^{1/2}F(R)Y^{1/2})\ge 0\) because \(F(R)\ge 0\) and \(Y\ge 0\).
Strict concavity therefore implies \(h(t)>(1-t)h(0)+th(1)\ge 0\) for every \(t\in(0,1)\), and integrating yields
\[
 J(R)-J(q)=\int_0^1 h(t)\,dt>0.
 \tag{11}
\]
This simultaneously proves global minimality and strict uniqueness of \(q\) on \(\mathcal B\).

### Value identification, strict-domain nonattainment and determinant packaging

Evaluating the selfadjoint logarithmic-determinant primitive of [Yin_C_F0119](Yin_C_F0119_v1.md#yin_c_f0119) at the spectral-gap point \(0\), where the Cauchy transform equals \(G(0)=E((-S)^{-1})=-q\), gives
\[
 \log\Delta_{\varphi_m}(S)
   =\frac1m\left(-\log\det q+\tfrac12\operatorname{Tr}(q\eta(q))\right).
\]
Multiplying \(a_0-\eta(q)=q^{-1}\) on the right by \(q\) and taking the trace yields \(\operatorname{Tr}(a_0q)=m+\operatorname{Tr}(\eta(q)q)\), so the right-hand side equals \(J(q)/m\), proving the first equality of (2).

By norm continuity of inversion on the spectral gap, the strictly feasible matrices \(q(t)=E((S-tI)^{-1})\in\mathcal B_{\mathrm{str}}\) from (7) converge to \(q\) as \(t\downarrow 0\).
Continuity of \(J\) on the positive definite cone gives \(\inf_{R\in\mathcal B_{\mathrm{str}}}J(R)=J(q)\), proving the second equality of (2).
Since \(q\) is the unique minimizer of \(J\) on the larger set \(\mathcal B\) and \(F(q)=0\) excludes \(q\) from \(\mathcal B_{\mathrm{str}}\), the strict-domain infimum is not attained.

Finally, for every \(R>0\), the matrix \(P(R)\) in (3) is positive definite and satisfies
\[
 \log\det P(R)
   =-\log\det R+\operatorname{Tr}\!\left(R^{1/2}\bigl(a_0-\tfrac12\eta(R)\bigr)R^{1/2}-I_m\right)
   =J(R),
\]
using \(\det\exp(X)=e^{\operatorname{Tr}X}\) and cyclicity of the trace.
Exponentiating (2) yields (4).

Replacing \(S\) by \(-S\) negates \(a_0,a_1,\ldots,a_n\) while leaving \(\eta\) and \(\Delta_{\varphi_m}\) unchanged, covering strictly negative pencils.
Nonstrict feasibility \(\mathcal B\ne\varnothing\) alone does not guarantee strict positivity: for the scalar pencil \(S=2+s\), \(R=1\) satisfies \(F(1)=0\) and thus belongs to \(\mathcal B\), whereas \(0\in\sigma(2+s)=[0,4]\).

## Scope and review boundary

This revision proves the exact same matrix-inequality minimum, strict-positivity equivalence, uniqueness, strict-domain nonattainment and positive determinant packaging as the final theorem of [Yin_C_F0121_v1](Yin_C_F0121_v1.md#minimum-over-all-matrix-supersolutions), while replacing the monotone iteration / Fock compression / spectral-radius / Hessian uniqueness machinery with the direct Fock Cauchy--Schwarz inequality (9) and strict concavity of the segment derivative (10)--(11).
Indefinite pencils and positive pencils containing zero in their spectrum remain excluded.
The reviewed `v1` assessment remains selected from [Yin_C_F0121_v1](Yin_C_F0121_v1.md#decision-m04-isolated-review) until this revised proof passes isolated independent review.

## Current assessment
[Selected decision](#decision-isolated-review-v2-20261211)

## Assessment history

Prior decisions are retained in [Yin_C_F0121_v1](Yin_C_F0121_v1.md#assessment-history).

### Decision isolated-review-v2-20261211

| Field | Value |
| --- | --- |
| date | 2026-12-11T18:08 |
| status | proved |
| reason | Adopt the independently reviewed direct Fock Cauchy--Schwarz and strict-concavity proof in Yin_C_F0121_v2; the final matrix-supersolution statement, strict-positivity equivalence, uniqueness, strict-domain nonattainment and determinant packaging are unchanged, and Yin_C_F0121_v1 remains preserved as historical alternative support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Exact strictly positive selfadjoint matrix-inequality minimum, strict-positivity equivalence, unique minimizer, strict-domain nonattainment and positive determinant packaging, including empty noise. |
| argument | [Direct Fock Cauchy--Schwarz and strict-concavity proof](#argument) | Complete revised proof via Schur complement, Fock square completion, strict-positivity equivalence, four-line Fock Cauchy--Schwarz inequality for q<=R, strict concavity of the segment derivative h(t) for simultaneous global minimality and uniqueness, value identification, strict-domain nonattainment and determinant packaging. |
| dependency | [Yin_C_F0119 affine Dyson primitive](Yin_C_F0119_v1.md#yin_c_f0119) | Selfadjoint operator-valued Dyson equation and logarithmic-determinant primitive continued across the real spectral gap. |
| dependency | [NS06-U004 semicircular moments](../audits/literature/NS06/Yin_U004.md#ns06-u004) | Color-preserving noncrossing-pairing joint moment formula for freely independent standard semicircular elements used for the Fock GNS isomorphism. |
| review | [Isolated v2 whole-proof finding](../audits/reviews/Yin_R_F0392_v3.md#c-f0121-v2-finding) | Complete isolated independent mathematical review of Yin_C_F0121_v2 and its direct interfaces performed at 2026-12-11T18:03 UTC. |

