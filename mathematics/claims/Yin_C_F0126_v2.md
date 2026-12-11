---
author: Yin
---

# All complex affine semicircular pencils: unrestricted positive-matrix infimum with a unique inner complex maximum; direct full MS24 recovery

## Revision overview and proof-version status

Record kind: revised complete proof version of [Yin_C_F0126](Yin_C_F0126_v1.md#statement) with unchanged mathematical statement and hypotheses.
Date: 2026-12-11.
Goal: [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This version preserves the original complete proof in [Yin_C_F0126_v1](Yin_C_F0126_v1.md#the-inner-quadratic-form-is-positive-for-every-trial-matrix) untouched as historical alternative support and retains its reviewed decision in `Current assessment` until this candidate proof passes isolated independent review.
The proof simplification and its comparison with related proof-version transitions and structural obstructions are recorded in the [affine proof-simplification ledger](../ledger/Yin_L_F0079_v1.md).

Compared with [Yin_C_F0126_v1](Yin_C_F0126_v1.md), this version simplifies three core steps while keeping the statement, setting, regularization rescaling, MS24 recovery and bounded-inverse attainment unchanged:

- The proof of strict positivity \(P>0\) at every regularized critical point replaces the polar-factor unitary extension, the completely positive map norm identity \(\|\Psi\|=\|\Psi(I)\|\) and the Neumann series with a four-line trace inequality using the spectral projection \(\mathbf{1}_{[0,\infty)}(U^*U-I)\).
- The identification of every regularized critical point with the physical Dyson solution replaces the auxiliary signed block matrix \(q\) and both explicit block-inverse calculations with the chiral real Dyson action \(\Psi_\varepsilon\) on the real subspace \(\mathcal S=\{X\in M_{2m}(\mathbb C):J_{2m}X^*J_{2m}=-X\}\), whose gradient \(\mathcal G\) satisfies \(\mathcal G^*\in\mathcal S\).
- The evaluation of the minimum value \(F_\varepsilon(Q_0)=2m\log\Delta_\varepsilon(S)\) follows in one line by tracing the Dyson equation directly inside \(\Psi_\varepsilon(\mathcal R)\), without separate block-trace rearrangements.

## Statement

Let \((M,\tau)\) be a finite von Neumann algebra with faithful normal tracial state, and let \(s_1,\ldots,s_n\in M\) be freely independent standard semicircular elements.
Allow \(n=0\) for the deterministic case.
For arbitrary complex matrices \(a,a_1,\ldots,a_n\in M_m(\mathbb C)\), set
\[
 S:=a\otimes 1+\sum_{j=1}^n a_j\otimes s_j,\qquad
 \eta(X):=\sum_{j=1}^n a_jXa_j^*,\qquad
 \rho(X):=\sum_{j=1}^n a_jXa_j.
\]
Write \(\operatorname{tr}_m:=\operatorname{Tr}/m\) and \(\varphi:=\operatorname{tr}_m\otimes\tau\).
All finite traces and determinants in the optimization formulas below are unnormalized.

For every freely chosen positive definite \(R\in M_m(\mathbb C)\), put
\[
 H_R:=I+\eta(R),\qquad
 \mathcal T_R(Y):=H_RYR^{-1}+\rho(Y^*),\qquad
 Z_R:=\mathcal T_R^{-1}(a).
\]
As proved below, \(\mathcal T_R\) is invertible as a real-linear operator on \(M_m(\mathbb C)\) for every \(R>0\), so \(Z_R\) is uniquely defined.
The Fuglede--Kadison determinant formula is
\[
 \Delta_\varphi(S)=e^{-1/2}\inf_{R>0}
   \left[\frac{\det(I+\eta(R))}{\det R}\right]^{1/(2m)}
   \exp\!\left[\frac1{2m}\operatorname{Re}\operatorname{Tr}(a^*Z_R)\right].
 \tag{B}
\]
The infimum may be zero.
Equivalently, setting
\[
 \mathcal V(R):=\log\det H_R-\log\det R-m+\operatorname{Re}\operatorname{Tr}(a^*Z_R),
\]
one has the extended-real logarithmic identity
\[
 \log\Delta_\varphi(S)=\frac1{2m}\inf_{R>0}\mathcal V(R),
 \tag{A}
\]
where the value \(-\infty\) in (A) corresponds to \(\Delta_\varphi(S)=0\) in (B).
Every positive definite matrix \(R>0\) is admissible; there is no remaining regularization parameter, Hilbert--Schmidt feasibility constraint or prescribed Dyson equation on the trial matrices.
General attainment is not asserted.
If \(S\) is boundedly invertible in \(M_m(M)\), then the infimum is attained at \(R_*=E[(S^*S)^{-1}]\), where \(E:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau\).

When \(a=0\), one has \(Z_R=0\) identically for every \(R>0\), and
\[
 \inf_{R>0}\frac{\det(I+\eta(R))}{\det R}
   =\inf_{B>0}\frac{\det\eta(B)}{\det B}
   =:\operatorname{cap}(\eta),
 \tag{C}
\]
including singular outputs and zero capacity, so (B) reduces directly to the centered MS24 determinant formula \(\Delta_\varphi(\sum_j a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}\) at its full coefficient scope.

## Proof dependencies and inputs

The only external project dependency is [Yin_C_F0119](Yin_C_F0119_v1.md#yin_c_f0119), which supplies, for every \(\varepsilon>0\), existence and uniqueness of the resolvent solution \(G_\varepsilon=E[(i\varepsilon I_{2m}-H_S)^{-1}]\) of
\[
 G_\varepsilon^{-1}=i\varepsilon I_{2m}-H_a-\Theta(G_\varepsilon),
 \qquad \operatorname{Im}G_\varepsilon<0,
\]
for the hermitization \(H_S=\left(\begin{smallmatrix}0&S\\S^*&0\end{smallmatrix}\right)\) with \(H_a=\left(\begin{smallmatrix}0&a\\a^*&0\end{smallmatrix}\right)\), \(B_j=\left(\begin{smallmatrix}0&a_j\\a_j^*&0\end{smallmatrix}\right)\) and \(\Theta(X)=\sum_{j=1}^n B_jXB_j\), together with the exact regularized logarithmic primitive
\[
 2m\log\Delta_\varepsilon(S)
   =-\log|\det G_\varepsilon|
    +\frac12\operatorname{Re}\operatorname{Tr}_{2m}\bigl(\Theta(G_\varepsilon)G_\varepsilon\bigr),
\]
where \(\log\Delta_\varepsilon(S):=\frac12\varphi\log(S^*S+\varepsilon^2 I_m)=\frac12\varphi\log(SS^*+\varepsilon^2 I_m)\).
All remaining steps use only finite-dimensional linear algebra, multivariable calculus, trace positivity and scalar spectral calculus.
Neither the completely positive map norm identity, polar decomposition, the centered MS24 determinant identity, [Yin_C_F0120](Yin_C_F0120_v1.md#yin_c_f0120) nor [Yin_C_F0124](Yin_C_F0124_v1.md#statement) is used as a premise.

## Argument

### Regularized objective and strict concavity of the inner quadratic form

Fix \(\varepsilon>0\).
For every freely chosen \(Q>0\) in \(M_m(\mathbb C)\), define
\[
 C_Q:=\varepsilon^2 I+\eta(Q)>0,\qquad
 \mathcal L_Q(Y):=C_QYQ^{-1}+\rho(Y^*),
 \tag{1}
\]
and consider the real quadratic form on \(M_m(\mathbb C)\) given by
\[
 B_Q(Y):=\operatorname{Tr}(Y^*C_QYQ^{-1})+\operatorname{Re}\operatorname{Tr}(Y^*\rho(Y^*)).
\]
Equip \(M_m(\mathbb C)\) with the real inner product \(\langle X,Y\rangle_{\mathbb R}:=\operatorname{Re}\operatorname{Tr}(X^*Y)\).
For each \(1\le j\le n\), put \(W_j:=Q^{-1/2}Y^*a_jQ^{1/2}\).
Trace cyclicity and Hilbert--Schmidt Cauchy--Schwarz yield
\[
 \bigl|\operatorname{Tr}(Y^*a_jY^*a_j)\bigr|
   =|\operatorname{Tr}(W_j^2)|
   \le\operatorname{Tr}(W_j^*W_j)
   =\operatorname{Tr}(Y^*a_jQa_j^*YQ^{-1}).
 \tag{2}
\]
Summing over \(j\) and using \(C_Q=\varepsilon^2 I+\eta(Q)\) gives
\[
 B_Q(Y)\ge\varepsilon^2\operatorname{Tr}(Y^*YQ^{-1})>0
 \qquad (Y\ne 0).
 \tag{3}
\]
Notice that (3) holds also when \(n=0\), since then \(\eta=\rho=0\) and \(C_Q=\varepsilon^2 I\).

The map \(Y\mapsto C_QYQ^{-1}\) is selfadjoint for the complex Hilbert--Schmidt inner product, hence also for \(\langle\cdot,\cdot\rangle_{\mathbb R}\).
For the second term, trace cyclicity gives
\[
 \operatorname{Re}\operatorname{Tr}\bigl(X^*\rho(Y^*)\bigr)
   =\sum_{j=1}^n\operatorname{Re}\operatorname{Tr}(X^*a_jY^*a_j)
   =\sum_{j=1}^n\operatorname{Re}\operatorname{Tr}(Y^*a_jX^*a_j)
   =\operatorname{Re}\operatorname{Tr}\bigl(Y^*\rho(X^*)\bigr),
\]
so \(Y\mapsto\rho(Y^*)\) is real-linear and selfadjoint for \(\langle\cdot,\cdot\rangle_{\mathbb R}\).
Consequently \(\mathcal L_Q\) is real-linear, selfadjoint and strictly positive definite on \((M_m(\mathbb C),\langle\cdot,\cdot\rangle_{\mathbb R})\), with directional derivative \(DB_Q(Y)[\delta Y]=2\langle\mathcal L_Q(Y),\delta Y\rangle_{\mathbb R}\).
In particular \(\mathcal L_Q\) is invertible as a real-linear operator on \(M_m(\mathbb C)\), and
\[
 Y_Q:=\mathcal L_Q^{-1}(a)
 \tag{4}
\]
depends smoothly on \(Q>0\) and is the unique maximizer of \(Y\mapsto 2\operatorname{Re}\operatorname{Tr}(a^*Y)-B_Q(Y)\), with maximum value \(\operatorname{Re}\operatorname{Tr}(a^*Y_Q)\ge 0\) (by testing \(Y=0\)).

Define the regularized objective on the open positive definite cone by
\[
 \begin{aligned}
 F_\varepsilon(Q)
 &:=\log\det C_Q-\log\det Q+\operatorname{Tr}Q-m+\operatorname{Re}\operatorname{Tr}(a^*Y_Q)\\
 &\phantom{:}=\log\det C_Q-\log\det Q+\operatorname{Tr}Q-m
    +\max_{Y\in M_m(\mathbb C)}\bigl\{2\operatorname{Re}\operatorname{Tr}(a^*Y)-B_Q(Y)\bigr\}.
 \end{aligned}
 \tag{5}
\]
Then \(F_\varepsilon\) is smooth on \(\{Q>0\}\).
Since \(C_Q\ge\varepsilon^2 I\) and the inner maximum is nonnegative,
\[
 F_\varepsilon(Q)\ge m\log\varepsilon^2-\log\det Q+\operatorname{Tr}Q-m.
 \tag{6}
\]
Because \(\lambda-\log\lambda\to+\infty\) as \(\lambda\downarrow 0\) and as \(\lambda\to+\infty\), every sublevel set of \(F_\varepsilon\) is contained in a compact subset of \(\{Q>0\}\).
Therefore \(F_\varepsilon\) attains a global minimum in \(\{Q>0\}\).

### Chiral real Dyson action and decoupled Schur representation

Put \(J_{2m}:=\operatorname{diag}(I_m,-I_m)\) and define the real vector subspace
\[
 \mathcal S:=\bigl\{\mathcal R\in M_{2m}(\mathbb C):J_{2m}\mathcal R^*J_{2m}=-\mathcal R\bigr\}.
\]
Writing \(\mathcal R\) in \(m\times m\) blocks shows that \(\mathcal S\) consists precisely of all matrices of the form
\[
 \mathcal R_\varepsilon(P,Y,Q)
   :=\begin{pmatrix}i\varepsilon P&Y\\Y^*&iQ/\varepsilon\end{pmatrix},
 \qquad P=P^*,\quad Q=Q^*,\quad Y\in M_m(\mathbb C).
 \tag{7}
\]
Note that \(\mathcal S\) is closed under taking adjoints: if \(J_{2m}X^*J_{2m}=-X\), then taking adjoints yields \(J_{2m}XJ_{2m}=-X^*\), i.e., \(J_{2m}(X^*)^*J_{2m}=-X^*\).

Consider the open subset \(\mathcal U_\varepsilon\subset\mathcal S\) defined by the conditions \(Q>0\) and \(M:=P+YQ^{-1}Y^*>0\).
The coordinate map \(\Phi_\varepsilon:\{M>0\}\times M_m(\mathbb C)\times\{Q>0\}\to\mathcal U_\varepsilon\) given by
\[
 \Phi_\varepsilon(M,Y,Q):=\mathcal R_\varepsilon(M-YQ^{-1}Y^*,Y,Q)
\]
is a smooth diffeomorphism onto \(\mathcal U_\varepsilon\), with inverse \(\mathcal R_\varepsilon(P,Y,Q)\mapsto(P+YQ^{-1}Y^*,Y,Q)\).
For every \(\mathcal R=\Phi_\varepsilon(M,Y,Q)\in\mathcal U_\varepsilon\), the Schur complement of the lower-right block \(iQ/\varepsilon\) is
\[
 i\varepsilon P-Y(iQ/\varepsilon)^{-1}Y^*
   =i\varepsilon(P+YQ^{-1}Y^*)
   =i\varepsilon M,
\]
so
\[
 \det\mathcal R=\det(iQ/\varepsilon)\det(i\varepsilon M)=(-1)^m\det M\det Q\ne 0.
\]
Hence every \(\mathcal R\in\mathcal U_\varepsilon\) is invertible, with \(-\log|\det\mathcal R|=-\log\det M-\log\det Q\).

On \(\mathcal U_\varepsilon\), define the chiral real Dyson action
\[
 \Psi_\varepsilon(\mathcal R)
   :=-\log|\det\mathcal R|
     -\frac12\operatorname{Re}\operatorname{Tr}_{2m}\bigl(\Theta(\mathcal R)\mathcal R\bigr)
     +\operatorname{Re}\operatorname{Tr}_{2m}\bigl((H_a-i\varepsilon I_{2m})\mathcal R\bigr)
     -2m.
 \tag{8}
\]
Direct block multiplication with \(\Theta\left(\begin{smallmatrix}X_{11}&X_{12}\\X_{21}&X_{22}\end{smallmatrix}\right)=\left(\begin{smallmatrix}\eta(X_{22})&\rho(X_{21})\\\widetilde\rho(X_{12})&\eta^*(X_{11})\end{smallmatrix}\right)\), where \(\eta^*(X)=\sum_j a_j^*Xa_j\) and \(\widetilde\rho(X)=\sum_j a_j^*Xa_j^*\), gives
\[
 \operatorname{Re}\operatorname{Tr}_{2m}\bigl((H_a-i\varepsilon I_{2m})\mathcal R\bigr)
   =2\operatorname{Re}\operatorname{Tr}(a^*Y)+\varepsilon^2\operatorname{Tr}P+\operatorname{Tr}Q
\]
and
\[
 \frac12\operatorname{Re}\operatorname{Tr}_{2m}\bigl(\Theta(\mathcal R)\mathcal R\bigr)
   =-\operatorname{Tr}\bigl(P\eta(Q)\bigr)+\operatorname{Re}\operatorname{Tr}\bigl(Y^*\rho(Y^*)\bigr).
\]
Combining the \(P\)-terms into \(\operatorname{Tr}(PC_Q)\) and substituting \(P=M-YQ^{-1}Y^*\) transforms \(\widetilde\Psi_\varepsilon(M,Y,Q):=\Psi_\varepsilon(\Phi_\varepsilon(M,Y,Q))\) into the decoupled expression
\[
 \begin{aligned}
 \widetilde\Psi_\varepsilon(M,Y,Q)
 ={}&\bigl(-\log\det M+\operatorname{Tr}(MC_Q)-m\bigr)\\
    &+\bigl(-\log\det Q+\operatorname{Tr}Q-m\bigr)\\
    &+\bigl(2\operatorname{Re}\operatorname{Tr}(a^*Y)-B_Q(Y)\bigr).
 \end{aligned}
 \tag{9}
\]
For fixed \(Q>0\), the variables \(M>0\) and \(Y\in M_m(\mathbb C)\) are completely decoupled.
Setting \(X:=C_Q^{1/2}MC_Q^{1/2}>0\) gives \(-\log\det M+\operatorname{Tr}(MC_Q)-m=\log\det C_Q+(-\log\det X+\operatorname{Tr}X-m)\ge\log\det C_Q\) by the scalar inequality \(\lambda-1-\log\lambda\ge 0\) on the eigenvalues of \(X\), with unique minimizer \(X=I\), i.e., \(M=C_Q^{-1}\).
By (3)--(4), the unique maximizer over \(Y\) is \(Y=Y_Q\) with value \(\operatorname{Re}\operatorname{Tr}(a^*Y_Q)\).
Therefore, for every \(Q>0\),
\[
 F_\varepsilon(Q)
   =\min_{M>0}\max_{Y\in M_m(\mathbb C)}\widetilde\Psi_\varepsilon(M,Y,Q)
   =\widetilde\Psi_\varepsilon(C_Q^{-1},Y_Q,Q).
 \tag{10}
\]
Notice also that \(\widetilde\Psi_\varepsilon(M,Y,Q)\) coincides with the signed-Schur action \(\mathcal A_\varepsilon(P_s,Q,Y)\) of [Yin_C_F0126_v1](Yin_C_F0126_v1.md#the-signed-schur-action-and-its-extremum-order) under the identification \(M=P_s\), so \(\min_{Q>0}F_\varepsilon(Q)=\min_{M,Q>0}\max_{Y}\widetilde\Psi_\varepsilon(M,Y,Q)\).

### Every critical point solves the full Dyson equation

Let \(Q>0\) be any critical point of \(F_\varepsilon\).
Put \(C:=C_Q\), \(Y:=Y_Q\), \(M:=C^{-1}\), \(P:=C^{-1}-YQ^{-1}Y^*\), and \(\mathcal R:=\Phi_\varepsilon(C^{-1},Y_Q,Q)=\mathcal R_\varepsilon(P,Y,Q)\in\mathcal U_\varepsilon\).
At the point \((C^{-1},Y_Q,Q)\):

- \(\partial_M\widetilde\Psi_\varepsilon=0\) because \(M=C^{-1}\) minimizes \(M\mapsto\widetilde\Psi_\varepsilon(M,Y,Q)\) on the open cone \(\{M>0\}\);
- \(\partial_Y\widetilde\Psi_\varepsilon=0\) because \(Y=Y_Q\) maximizes \(Y\mapsto\widetilde\Psi_\varepsilon(M,Y,Q)\) on \(M_m(\mathbb C)\);
- \(\partial_Q\widetilde\Psi_\varepsilon=0\) by differentiating \(F_\varepsilon(Q)=\widetilde\Psi_\varepsilon(C_Q^{-1},Y_Q,Q)\) via the chain rule, since the \(M\)- and \(Y\)-partial derivatives vanish.

Thus \(D\widetilde\Psi_\varepsilon(C^{-1},Y_Q,Q)=0\).
Because \(\Phi_\varepsilon\) is a diffeomorphism onto the open subset \(\mathcal U_\varepsilon\subset\mathcal S\), its differential maps onto \(\mathcal S\), so
\[
 D\Psi_\varepsilon(\mathcal R)[\delta\mathcal R]=0
 \qquad\text{for all }\delta\mathcal R\in\mathcal S.
 \tag{11}
\]

On the other hand, differentiating (8) along \(\mathcal R+t\,\delta\mathcal R\) (\(\delta\mathcal R\in\mathcal S\)) uses
\[
 \left.\frac{d}{dt}\right|_{t=0}\bigl(-\log|\det(\mathcal R+t\,\delta\mathcal R)|\bigr)
   =-\operatorname{Re}\operatorname{Tr}_{2m}(\mathcal R^{-1}\delta\mathcal R)
\]
and the bilinear trace symmetry \(\operatorname{Tr}_{2m}(\Theta(X)Z)=\operatorname{Tr}_{2m}(X\Theta(Z))\) (by trace cyclicity in each \(B_jXB_jZ\)), yielding
\[
 D\Psi_\varepsilon(\mathcal R)[\delta\mathcal R]
   =\operatorname{Re}\operatorname{Tr}_{2m}(\mathcal G\,\delta\mathcal R),
 \qquad
 \mathcal G:=-\mathcal R^{-1}-\Theta(\mathcal R)+H_a-i\varepsilon I_{2m}.
 \tag{12}
\]
We verify that \(\mathcal G\in\mathcal S\).
Since \(\mathcal R\in\mathcal S\) satisfies \(J_{2m}\mathcal R^*J_{2m}=-\mathcal R\), taking inverses gives \(J_{2m}(\mathcal R^{-1})^*J_{2m}=-\mathcal R^{-1}\).
Because \(H_a^*=H_a\), \(B_j^*=B_j\), \(J_{2m}H_aJ_{2m}=-H_a\) and \(J_{2m}B_jJ_{2m}=-B_j\), we have \(J_{2m}H_a^*J_{2m}=-H_a\) and
\[
 J_{2m}\Theta(\mathcal R)^*J_{2m}
   =\sum_{j=1}^n(J_{2m}B_jJ_{2m})(J_{2m}\mathcal R^*J_{2m})(J_{2m}B_jJ_{2m})
   =\sum_{j=1}^n(-B_j)(-\mathcal R)(-B_j)
   =-\Theta(\mathcal R).
\]
Finally \(J_{2m}(-i\varepsilon I_{2m})^*J_{2m}=i\varepsilon I_{2m}=-(-i\varepsilon I_{2m})\).
Summing these four identities gives \(J_{2m}\mathcal G^*J_{2m}=-\mathcal G\), so \(\mathcal G\in\mathcal S\), and hence also \(\mathcal G^*\in\mathcal S\).
Substituting \(\delta\mathcal R=\mathcal G^*\) into (11)--(12) gives
\[
 0=\operatorname{Re}\operatorname{Tr}_{2m}(\mathcal G\mathcal G^*)=\|\mathcal G\|_{\mathrm{HS}}^2,
\]
so \(\mathcal G=0\), that is,
\[
 \mathcal R^{-1}=H_a-\Theta(\mathcal R)-i\varepsilon I_{2m}.
 \tag{13}
\]

### Positive-part trace proof of \(P>0\) and physical uniqueness

It remains to show that \(P>0\), which makes \(\operatorname{Im}\mathcal R=\operatorname{diag}(\varepsilon P,Q/\varepsilon)>0\).
Differentiating (9) in a Hermitian direction \(\delta Q\) while holding \(M=C^{-1}\) and \(Y=Y_Q\) fixed (from \(\partial_Q\widetilde\Psi_\varepsilon=0\)) yields
\[
 -Q^{-1}+I+\eta^*(M-YQ^{-1}Y^*)+Q^{-1}Y^*CYQ^{-1}=0,
\]
that is,
\[
 Q^{-1}=I+\eta^*(P)+Q^{-1}Y^*CYQ^{-1}.
 \tag{14}
\]
Define
\[
 U:=C^{1/2}YQ^{-1/2},\qquad
 \Phi(X):=C^{-1/2}\eta(Q^{1/2}XQ^{1/2})C^{-1/2}.
\]
Then \(P=C^{-1}-YQ^{-1}Y^*=C^{-1/2}(I-UU^*)C^{-1/2}\), \(\Phi\) is a positive linear map on \(M_m(\mathbb C)\) satisfying
\[
 \Phi(I)=C^{-1/2}\eta(Q)C^{-1/2}=I-\varepsilon^2 C^{-1}\le I,
 \tag{15}
\]
and conjugating (14) by \(Q^{1/2}\) gives \(I-U^*U=Q+\Phi^*(I-UU^*)\), equivalently
\[
 U^*U-I=-Q+\Phi^*(UU^*-I).
 \tag{16}
\]

Let \(e:=\mathbf{1}_{[0,\infty)}(U^*U-I)\) be the spectral projection of the Hermitian matrix \(U^*U-I\) for the closed half-line \([0,\infty)\).
Write \(X_+:=\frac12(|X|+X)\) for the positive part of a Hermitian matrix \(X\), so that \(e(U^*U-I)=(U^*U-I)_+\) and \(UU^*-I\le(UU^*-I)_+\).
Because \(0\le e\le I\) and \(\Phi\) is positive, (15) implies \(0\le\Phi(e)\le\Phi(I)\le I\).
Multiplying (16) by \(e\) and taking the trace therefore gives
\[
 \begin{aligned}
 \operatorname{Tr}\bigl((U^*U-I)_+\bigr)
   &=\operatorname{Tr}\bigl(e(U^*U-I)\bigr)\\
   &=-\operatorname{Tr}(eQ)+\operatorname{Tr}\bigl(\Phi(e)(UU^*-I)\bigr)\\
   &\le-\operatorname{Tr}(eQ)+\operatorname{Tr}\bigl(\Phi(e)(UU^*-I)_+\bigr)\\
   &\le-\operatorname{Tr}(eQ)+\operatorname{Tr}\bigl((UU^*-I)_+\bigr).
 \end{aligned}
 \tag{17}
\]
Here the first inequality uses \(\Phi(e)\ge 0\) together with \(UU^*-I\le(UU^*-I)_+\), and the second uses \((UU^*-I)_+\ge 0\) together with \(\Phi(e)\le I\).
Because \(U\) is a square \(m\times m\) matrix, \(U^*U\) and \(UU^*\) have the same eigenvalues with multiplicities, so \(\operatorname{Tr}((U^*U-I)_+)=\operatorname{Tr}((UU^*-I)_+)\).
Cancelling this finite nonnegative quantity from (17) yields \(\operatorname{Tr}(eQ)\le 0\).
Since \(e\ge 0\) and \(Q>0\), we have \(\operatorname{Tr}(eQ)=\operatorname{Tr}(Q^{1/2}eQ^{1/2})\ge 0\), forcing \(Q^{1/2}eQ^{1/2}=0\) and hence \(e=0\).
Therefore every eigenvalue of \(U^*U-I\) is strictly negative, so \(U^*U<I\), hence \(UU^*<I\), and
\[
 P=C^{-1/2}(I-UU^*)C^{-1/2}>0.
 \tag{18}
\]

Consequently \(G:=-\mathcal R\) satisfies \(G^{-1}=i\varepsilon I_{2m}-H_a-\Theta(G)\) by (13) and \(\operatorname{Im}G=-\operatorname{diag}(\varepsilon P,Q/\varepsilon)<0\) by (18).
By the uniqueness theorem in [Yin_C_F0119](Yin_C_F0119_v1.md#resolvent-existence-and-pointwise-uniqueness), \(G=G_\varepsilon=E[(i\varepsilon I_{2m}-H_S)^{-1}]\), so \(\mathcal R=E[(H_S-i\varepsilon I_{2m})^{-1}]\).
Comparing lower-right blocks identifies
\[
 Q=Q_0:=\varepsilon^2 E\bigl[(S^*S+\varepsilon^2 I_m)^{-1}\bigr].
 \tag{19}
\]
Thus \(F_\varepsilon\) has at most one critical point; combined with existence from (6), \(Q_0\) is the unique critical point and unique global minimizer of \(F_\varepsilon\) on \(\{Q>0\}\).

### Value of the regularized minimum

At the unique minimizer \(Q_0\) with \(\mathcal R=-G_\varepsilon\), multiplying (13) on the right by \(\mathcal R\) gives \((H_a-i\varepsilon I_{2m})\mathcal R-I_{2m}=\Theta(\mathcal R)\mathcal R\).
Taking the real part of the trace yields
\[
 \operatorname{Re}\operatorname{Tr}_{2m}\bigl((H_a-i\varepsilon I_{2m})\mathcal R\bigr)-2m
   =\operatorname{Re}\operatorname{Tr}_{2m}\bigl(\Theta(\mathcal R)\mathcal R\bigr).
\]
Substituting this identity into (8) and using (10) together with the logarithmic primitive of [Yin_C_F0119](Yin_C_F0119_v1.md#a-finite-dimensional-primitive-of-the-cauchy-transform) gives
\[
 \begin{aligned}
 \min_{Q>0}F_\varepsilon(Q)
   &=F_\varepsilon(Q_0)
    =\Psi_\varepsilon(\mathcal R)\\
   &=-\log|\det\mathcal R|+\frac12\operatorname{Re}\operatorname{Tr}_{2m}\bigl(\Theta(\mathcal R)\mathcal R\bigr)
    =2m\log\Delta_\varepsilon(S).
 \end{aligned}
 \tag{20}
\]

### Rescaling to remove regularization, MS24 recovery and bounded-inverse attainment

For each \(\varepsilon>0\), apply the positive-cone bijection \(Q=\varepsilon^2 R\).
Then \(C_Q=\varepsilon^2(I+\eta(R))=\varepsilon^2 H_R\) and \(C_QYQ^{-1}=H_RYR^{-1}\), so \(\mathcal L_Q\) becomes \(\mathcal T_R\) independently of \(\varepsilon\).
In particular \(\mathcal T_R\) is the strictly positive definite operator \(\mathcal L_R\) at \(\varepsilon=1\), so \(Z_R=\mathcal T_R^{-1}(a)\) is uniquely defined and smooth in \(R>0\).
Cancelling \(\varepsilon^{2m}\) in the determinant ratio gives
\[
 F_\varepsilon(\varepsilon^2 R)=\mathcal V(R)+\varepsilon^2\operatorname{Tr}R
 \qquad (R>0),
 \tag{21}
\]
and hence
\[
 2m\log\Delta_\varepsilon(S)=\min_{R>0}\bigl(\mathcal V(R)+\varepsilon^2\operatorname{Tr}R\bigr).
 \tag{22}
\]

Let \(c:=\inf_{R>0}\mathcal V(R)\in[-\infty,\infty)\).
Equation (22) implies \(2m\log\Delta_\varepsilon(S)\ge c\) for all \(\varepsilon>0\).
Conversely, for every fixed \(R>0\), \(2m\log\Delta_\varepsilon(S)\le\mathcal V(R)+\varepsilon^2\operatorname{Tr}R\to\mathcal V(R)\) as \(\varepsilon\downarrow 0\).
Taking \(\limsup_{\varepsilon\downarrow 0}\) and then the infimum over \(R>0\) proves
\[
 \lim_{\varepsilon\downarrow 0}\min_{R>0}\bigl(\mathcal V(R)+\varepsilon^2\operatorname{Tr}R\bigr)
   =\inf_{R>0}\mathcal V(R),
\]
including the case \(c=-\infty\).
Since scalar spectral calculus gives \(\log\Delta_\varepsilon(S)\downarrow\log\Delta_\varphi(S)\), this proves (A), and exponentiation proves (B).

When \(a=0\), strict positivity of \(\mathcal T_R\) forces \(Z_R=0\) for every \(R>0\).
By determinant monotonicity, \(\det(I+\eta(R))/\det R\ge\det\eta(R)/\det R\ge\operatorname{cap}(\eta)\) for every \(R>0\).
Conversely, for any fixed \(B>0\), scaling \(R=tB\) with \(t\to\infty\) gives
\[
 \frac{\det(I+\eta(tB))}{\det(tB)}
   =\frac{\det(t^{-1}I+\eta(B))}{\det B}
   \longrightarrow\frac{\det\eta(B)}{\det B}.
\]
Taking the infimum over \(B>0\) proves (C), including singular outputs and zero capacity, so (B) reduces directly to \(\Delta_\varphi(\sum_j a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}\).

Finally, suppose \(S\) has a bounded inverse in \(M_m(M)\).
By (19) and (21), the unique minimizers of \(R\mapsto\mathcal V(R)+\varepsilon^2\operatorname{Tr}R\) satisfy
\[
 R_\varepsilon:=\varepsilon^{-2}Q_0=E\bigl[(S^*S+\varepsilon^2 I_m)^{-1}\bigr]
   \longrightarrow R_*:=E\bigl[(S^*S)^{-1}\bigr]>0
\]
in matrix norm as \(\varepsilon\downarrow 0\), with \(\varepsilon^2\operatorname{Tr}R_\varepsilon\to 0\).
By continuity of \(\mathcal V\) on \(\{R>0\}\) and \(\log\Delta_\varepsilon(S)\to\log\Delta_\varphi(S)\), passing to the limit in (22) yields \(\mathcal V(R_*)=2m\log\Delta_\varphi(S)\), so \(R_*\) attains the infimum in (A)--(B).
The corresponding inner optimizer satisfies \(Z_{R_*}=\lim_{\varepsilon\downarrow 0}E[(SS^*+\varepsilon^2 I_m)^{-1}S]=E[(S^*)^{-1}]\).

## Scope and review boundary

This revision establishes the exact same general determinant formula, centered MS24 reduction and bounded-inverse attainment as [Yin_C_F0126_v1](Yin_C_F0126_v1.md), while removing polar decomposition, the completely positive map norm identity, Neumann series and the auxiliary signed block inversion from the proof.
It does not assert general unregularized attainment or uniqueness (which are addressed separately in [Yin_C_F0127](Yin_C_F0127_v2.md)), Euclidean or geodesic convexity of \(F_\varepsilon\) or \(\mathcal V\), Brown-support/spectrum equality or convergence rates.
The original assessment remains selected from [Yin_C_F0126_v1](Yin_C_F0126_v1.md#decision-finding-owned-review) until this revised proof passes isolated independent review.

## Current assessment
[Selected decision](#decision-isolated-review-v2-20261211)

## Assessment history

### Decision isolated-review-v2-20261211

| Field | Value |
| --- | --- |
| date | 2026-12-11T09:57 |
| status | proved |
| reason | Adopt the independently reviewed simplified chiral real Dyson-action and positive-part trace proof in Yin_C_F0126_v2; the mathematical statement, normalizations, zero-determinant convention, MS24 recovery and bounded-inverse attainment are unchanged, and Yin_C_F0126_v1 remains preserved as historical alternative support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Exact general positive-matrix determinant infimum, extended-real zero-determinant convention, centered MS24 reduction and bounded-inverse attainment for arbitrary complex affine semicircular pencils. |
| argument | [Simplified chiral Dyson-action and trace proof](#argument) | Complete revised proof using strict inner concavity, coercivity, chiral real Dyson action on S, four-line positive-part trace proof of P positive definite, one-line minimum evaluation, rescaling, MS24 recovery and bounded-inverse attainment. |
| dependency | [Yin_C_F0119 resolvent uniqueness](Yin_C_F0119_v1.md#resolvent-existence-and-pointwise-uniqueness) | Existence and pointwise uniqueness of the hermitized Dyson solution with negative imaginary part for every positive regularizer, including empty noise. |
| dependency | [Yin_C_F0119 logarithmic primitive](Yin_C_F0119_v1.md#a-finite-dimensional-primitive-of-the-cauchy-transform) | Exact regularized logarithmic determinant primitive at normalization factor 2m. |
| review | [Isolated v2 whole-proof finding](../audits/reviews/Yin_R_F0392_v1.md#c-f0126-v2-finding) | Complete isolated independent mathematical review of Yin_C_F0126_v2 and its Yin_C_F0119 interfaces performed at 2026-12-11T09:52 UTC. |
