---
author: Yin
---

# Canonical-trace complex determinant divergence on an amenable group and left-multiplicative free unitary liberation

The main agent for Yin developed these deductions on 15 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), with direct interfaces to [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The first part contrasts the algebraic-coefficient determinant-class transfer of [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) and the noncanonical-trace divergence of [C511](Yin_C_A0511_v1.md#statement) with the canonical group trace on the finitely generated residually finite elementary amenable group \(H=(C_2^3)\wr\mathbb Z\) using the integral pencil of [C162](Yin_C_A0162_v1.md#statement).
The second part constructs an operator-norm smooth left-multiplicative unitary liberation path inside \(\mathcal N(G*F_r)\) connecting any marked discrete group \(G\) to free Haar unitaries, compares inner rank with endpoint regular ranks, and expresses the omitted-zero logarithmic determinant on \(G\) through the bi-ordered free-group bound of [C551](Yin_C_A0551_v1.md#statement) minus an explicit resolvent Duhamel integral.

## Statement

For any discrete group \(J\), let \(\lambda_J\) be its left regular representation on \(\ell^2(J)\), where the inner product is linear in the first argument.
Let \(\mathcal N(J)=\lambda_J(J)''\) be the group von Neumann algebra equipped with its canonical faithful normal tracial state \(\tau_J(T)=\langle T\delta_e,\delta_e\rangle\), and let \(U_J=L^0(\mathcal N(J))\) be its \(*\)-regular ring of closed densely defined affiliated operators.
For integers \(m,k\ge 1\) and any bounded matrix \(X\in M_{m,k}(\mathcal N(J))\) acting by column multiplication \(\ell^2(J)^k\to\ell^2(J)^m\), write \(\operatorname{tr}_J=\operatorname{Tr}_k\otimes\tau_J\) on \(M_k(\mathcal N(J))\) with \(\operatorname{Tr}_k(I_k)=k\).
Define the unnormalized von Neumann kernel dimension, regular rank, singular-value spectral measure, and [omitted-zero logarithmic determinant](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) by
\[
 \nu_J(X):=\operatorname{tr}_J\bigl(\mathbf 1_{\{0\}}(|X|)\bigr),\qquad
 \operatorname{rk}_J(X):=k-\nu_J(X),\qquad
 n_X(S):=\operatorname{tr}_J\bigl(\mathbf 1_S(|X|)\bigr)
\]
for Borel \(S\subseteq[0,\infty)\), where \(|X|=(X^*X)^{1/2}\in M_k(\mathcal N(J))\), together with
\[
 L_\pm(X):=\int_{(0,\infty)}\max(0,\pm\log t)\,dn_X(t)\in[0,\infty],\qquad
 \mathcal P_J(X):=L_+(X)-L_-(X)\in[-\infty,\infty).
\]
In particular \(\mathcal P_J(0)=0\) and \(L_+(X)\le k\log^+\|X\|<\infty\).
For a subring \(S\subseteq\mathbb C\), write \(\mathrm{DC}_S(J)\) when \(\mathcal P_J(\lambda_J(X))>-\infty\) for every \(m,k\ge 1\) and every \(X\in M_{m,k}(SJ)\).
For \(X=\sum_{g\in J}X_g g\in M_{m,k}(\mathbb CJ)\), write \(\|X\|_{\ell^1}:=\sum_{g\in J}\sum_{a=1}^m\sum_{b=1}^k |(X_g)_{ab}|\) and identify \(X\) with \(\lambda_J(X)\) inside \(M_{m,k}(\mathcal N(J))\) when the group \(J\) is fixed.

### Canonical-trace transcendental divergence versus Haar finiteness

Let \(H=(C_2^3)\wr\mathbb Z=\bigl(\bigoplus_{i\in\mathbb Z}C_2^3\bigr)\rtimes\mathbb Z\), let \(A,B\in M_2(\mathbb ZH)\) be the two-by-two integral matrices of [C162](Yin_C_A0162_v1.md#statement), and put \(T(\lambda):=A+\lambda B\in M_2(\mathbb CH)\) for \(\lambda\in\mathbb C\).
Let \(t\) generate the second factor of \(H\times\mathbb Z\), put \(T(t):=A+tB\in M_2(\mathbb Z[H\times\mathbb Z])\), and write \(m\) for normalized Haar probability measure on the unit circle \(\mathbb T=\{z\in\mathbb C:|z|=1\}\).
Then the following assertions hold for the canonical group traces on \(H\) and \(H\times\mathbb Z\).

1. Both \(H\) and \(H\times\mathbb Z\) are residually finite and satisfy \(\mathcal P_H(X)\ge 0\) and \(\mathcal P_{H\times\mathbb Z}(Y)\ge 0\) for all finite rectangular integral group-ring matrices \(X\) over \(\mathbb ZH\) and \(Y\) over \(\mathbb Z[H\times\mathbb Z]\).
   Consequently \(\mathrm{DC}_{\overline{\mathbb Q}}(H)\) holds: every finite rectangular matrix over \(\overline{\mathbb Q}H\) has finite omitted-zero logarithm, and at every \(\alpha\in\overline{\mathbb Q}\) one has \(\nu_H(T(\alpha))>0\) and \(\mathcal P_H(T(\alpha))>-\infty\).
2. In each of the complete metric spaces \(E\in\{\mathbb R,\mathbb T,\mathbb C\}\), there exists a comeager dense \(G_\delta\) subset \(\mathcal G_E\subseteq E\setminus\overline{\mathbb Q}\) such that for every \(\lambda\in\mathcal G_E\), the operator \(\lambda_H(T(\lambda))\) is injective on \(\ell^2(H)^2\) and invertible in \(M_2(U_H)\), yet
   \[
    \mathcal P_H\bigl(T(\lambda)\bigr)=-\infty.
    \tag{1}
   \]
   In particular, \(\mathrm{DC}_{\mathbb R}(H)\) and \(\mathrm{DC}_{\mathbb C}(H)\) fail already at matrix size two on the finitely generated elementary amenable residually finite group \(H\).
3. The integral central-extension matrix \(T(t)\in M_2(\mathbb Z[H\times\mathbb Z])\) is injective on \(\ell^2(H\times\mathbb Z)^2\), the map \(\zeta\mapsto\mathcal P_H(T(\zeta))\) is Borel measurable on \(\mathbb T\), and
   \[
    0\le\mathcal P_{H\times\mathbb Z}\bigl(A+tB\bigr)
     =\int_{\mathbb T}\mathcal P_H\bigl(A+\zeta B\bigr)\,dm(\zeta)<\infty.
    \tag{2}
   \]
   Consequently, for Haar-almost every \(\zeta\in\mathbb T\), one has \(\zeta\in\mathbb T\setminus\overline{\mathbb Q}\), \(\ker\lambda_H(T(\zeta))=\{0\}\), and \(\mathcal P_H(T(\zeta))>-\infty\).

### Left-multiplicative free unitary liberation and the regularized determinant deficit

Let \(G\) be any discrete group, let \(r\ge 1\), let \(g_1,\ldots,g_r\in G\) be an arbitrary \(r\)-tuple of elements, and let \(F_r=\langle x_1,\ldots,x_r\rangle\) be the free group of rank \(r\).
Write \(B(G)\in M_{m,k}(\mathbb CG)\) for the image of \(B\in M_{m,k}(\mathbb CF_r)\) under the marking homomorphism \(x_i\mapsto g_i\).
Form the group free product \(\widetilde G:=G*F_r\) with canonical trace \(\tau:=\tau_{\widetilde G}\) on \(\mathcal M:=\mathcal N(\widetilde G)\), and put \(u_i:=\lambda_{\widetilde G}(x_i)\in\mathcal U(\mathcal M)\) for \(1\le i\le r\).
Using the Borel principal argument \(\arg:\mathbb T\to(-\pi,\pi]\) satisfying \(\exp(\mathrm i\arg\zeta)=\zeta\) for all \(\zeta\in\mathbb T\), define the bounded selfadjoint operators \(H_i:=\arg(u_i)\in W^*(u_i)\subseteq\mathcal M\) with \(\|H_i\|\le\pi\) and \(\exp(\mathrm i H_i)=u_i\).
For every \(\theta\in\mathbb R\), set
\[
 U_i(\theta):=\exp(\mathrm i\theta H_i)\in\mathcal U(\mathcal M),\qquad
 \widetilde g_i(\theta):=U_i(\theta)\lambda_{\widetilde G}(g_i)\in\mathcal U(\mathcal M)\qquad(1\le i\le r),
 \tag{3}
\]
and write \(B(\theta):=\pi_\theta(B)\in M_{m,k}(\mathcal M)\) for entrywise application of the unique unital \(*\)-homomorphism \(\pi_\theta:\mathbb CF_r\to\mathcal M\) sending \(x_i\) to \(\widetilde g_i(\theta)\).

1. At \(\theta=0\) one has \(n_{B(0)}=n_{\lambda_G(B(G))}\), \(\nu_{\widetilde G}(B(0))=\nu_G(B(G))\), and \(\mathcal P_{\widetilde G}(B(0))=\mathcal P_G(B(G))\).
   At \(\theta=1\), unconditionally on torsion, repetitions, or triviality among \(g_1,\ldots,g_r\), the unitaries \(\widetilde g_1(1),\ldots,\widetilde g_r(1)\) are free Haar unitaries in \((\mathcal M,\tau)\) mapped onto \(u_1,\ldots,u_r\) by a trace-preserving \(*\)-automorphism of \((\mathcal M,\tau)\), so \(n_{B(1)}=n_{\lambda_{F_r}(B)}\), \(\nu_{\widetilde G}(B(1))=\nu_{F_r}(B)\), and \(\mathcal P_{\widetilde G}(B(1))=\mathcal P_{F_r}(B)\).
   By contrast, the conjugated tuple \(\bigl(u_1\lambda_{\widetilde G}(g_1)u_1^*,\ldots,u_r\lambda_{\widetilde G}(g_r)u_r^*\bigr)\) generates a tracial copy of \(\mathcal N(*_{i=1}^r\langle g_i\rangle)\) and consists of free Haar unitaries if and only if every \(g_i\) has infinite order in \(G\).
2. Let \(\rho_{\mathbb CF_r}(B)\) be the inner rank of \(B\in M_{m,k}(\mathbb CF_r)\), the least integer \(s\ge 0\) such that \(B=PQ\) for some \(P\in M_{m,s}(\mathbb CF_r)\) and \(Q\in M_{s,k}(\mathbb CF_r)\), with \(s=0\) meaning \(B=0\).
   For every \(\theta\in\mathbb R\) one has \(\operatorname{rk}_{\widetilde G}(B(\theta))\le\rho_{\mathbb CF_r}(B)\); in particular \(\operatorname{rk}_G(B(G))\le\rho_{\mathbb CF_r}(B)\) and \(\operatorname{rk}_{F_r}(B)\le\rho_{\mathbb CF_r}(B)\), so every \(B\in M_k(\mathbb CF_r)\) with \(\lambda_G(B(G))\) injective on \(\ell^2(G)^k\) has \(\rho_{\mathbb CF_r}(B)=k\).
3. For \(B=\sum_{w\in F_r}B_w w\in M_{m,k}(\mathbb CF_r)\), let \(L(B):=\max\bigl(\{0\}\cup\{|w|:B_w\ne 0\}\bigr)\), where \(|w|\) is reduced word length in \(F_r\).
   Then \(\theta\mapsto B(\theta)\) is smooth in operator norm on \(\mathbb R\) with \(\|B'(\theta)\|\le\pi L(B)\|B\|_{\ell^1}\).
   For every \(\varepsilon>0\), the regularized functional
   \[
    \Phi_\varepsilon(\theta):=\frac{1}{2}(\operatorname{Tr}_k\otimes\tau)\log\bigl(B(\theta)^*B(\theta)+\varepsilon I_k\bigr)
   \]
   is continuously differentiable on \(\mathbb R\) and satisfies
   \[
    \Phi_\varepsilon'(\theta)
     =\operatorname{Re}(\operatorname{Tr}_k\otimes\tau)\Bigl(\bigl(B(\theta)^*B(\theta)+\varepsilon I_k\bigr)^{-1}B(\theta)^*B'(\theta)\Bigr),\qquad
    |\Phi_\varepsilon'(\theta)|\le\frac{\pi k}{2\sqrt{\varepsilon}}L(B)\|B\|_{\ell^1},
    \tag{4}
   \]
   so \(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)=\int_0^1\Phi_\varepsilon'(\theta)\,d\theta\).
4. Suppose \(B\in M_{m,k}(\mathbb ZF_r)\) has integer coefficients.
   Whenever \(\nu_G(B(G))\ge\nu_{F_r}(B)\)—in particular whenever \(m=k\) and \(\lambda_{F_r}(B)\) is injective on \(\ell^2(F_r)^k\)—every \(\varepsilon\in(0,1]\) satisfies
   \[
    \int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon)\,dn_{\lambda_G(B(G))}(t)
     \ge\mathcal P_{F_r}(B)-\bigl(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\bigr)
     \ge-\bigl(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\bigr),
    \tag{5}
   \]
   and letting \(\varepsilon\downarrow 0^+\) gives
   \[
    \mathcal P_G\bigl(B(G)\bigr)
     \ge\mathcal P_{F_r}(B)-\liminf_{\varepsilon\downarrow 0^+}\bigl(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\bigr)
     \ge-\liminf_{\varepsilon\downarrow 0^+}\bigl(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\bigr).
    \tag{6}
   \]
   Whenever \(\nu_G(B(G))=\nu_{F_r}(B)\)—in particular whenever \(m=k\) and both \(\lambda_G(B(G))\) and \(\lambda_{F_r}(B)\) are injective—the limit \(\lim_{\varepsilon\downarrow 0^+}(\Phi_\varepsilon(1)-\Phi_\varepsilon(0))=\mathcal P_{F_r}(B)-\mathcal P_G(B(G))\) exists in \((-\infty,\infty]\), and \(\mathcal P_G(B(G))>-\infty\) holds if and only if \(\sup_{\varepsilon\in(0,1]}(\Phi_\varepsilon(1)-\Phi_\varepsilon(0))<\infty\).

Under the universal-field identification of \(D_{\mathbb C}(F_r)\) recorded in [Lin93-U001](../audits/literature/Lin93/Yin_U001.md#hughes-lewin-and-universality) through Hughes uniqueness and Lewin's skew-Laurent specialization of Cohn's full-matrix theorem, \(\rho_{\mathbb CF_r}(B)\) coincides with \(\operatorname{rk}_{F_r}(B)\), so injectivity of \(\lambda_G(B(G))\) in the [injective Gram reduction of C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) implies \(\nu_{F_r}(B)=0\).
The unconditional statements (1)–(6) above are proved below without invoking that external full-matrix localization input.

## Argument

### Determinant nonnegativity on residually finite groups

Let \(\Gamma\) be any residually finite discrete group and let \(X\in M_{m,k}(\mathbb Z\Gamma)\).
Let \(\Gamma_0\le\Gamma\) be the finitely generated subgroup generated by the finite union of supports of the entries of \(X\).
Decomposing \(\ell^2(\Gamma)\) orthogonally over right cosets \(\Gamma_0\gamma\) identifies \(\lambda_\Gamma(X)\) unitarily with \(\lambda_{\Gamma_0}(X)\otimes I\), which preserves the spectral measure \(n_X\), the nullity \(\nu_\Gamma(X)=\nu_{\Gamma_0}(X)\), and \(\mathcal P_\Gamma(X)=\mathcal P_{\Gamma_0}(X)\).
Fix a finite symmetric generating set of \(\Gamma_0\) containing the identity, and write \(B_n\subseteq\Gamma_0\) for the word ball of radius \(n\ge 1\).
Because \(B_n\setminus\{e\}\) is finite and \(\Gamma_0\le\Gamma\) is residually finite, intersecting the kernels of finitely many homomorphisms from \(\Gamma_0\) to finite groups separating each element of \(B_n\setminus\{e\}\) from \(e\) yields a finite-index normal subgroup \(N_n\lhd\Gamma_0\) with \(N_n\cap B_n=\{e\}\).
Write \(\pi_n:\Gamma_0\to Q_n:=\Gamma_0/N_n\) for the quotient homomorphism onto the finite group \(Q_n\), and put \(X_n:=\pi_n(X)\in M_{m,k}(\mathbb ZQ_n)\).

Set \(M:=\max(1,\|X\|_{\ell^1})\), so \(\|\lambda_{\Gamma_0}(X)\|\le\|X\|_{\ell^1}\le M\) and \(\|\lambda_{Q_n}(X_n)\|\le\|X_n\|_{\ell^1}\le\|X\|_{\ell^1}\le M\) for every \(n\ge 1\).
Let \(w_0\ge 1\) bound the word length in \(\Gamma_0\) of every group element in the support of \(X\).
For each integer \(d\ge 0\), whenever \(n\ge 2dw_0\), every product of \(2d\) elements from \(\operatorname{supp}(X)\cup\operatorname{supp}(X^*)\) lies in \(B_n\), so such a product equals \(e\) in \(\Gamma_0\) if and only if its image under \(\pi_n\) equals \(e\) in \(Q_n\).
Expanding the matrix diagonal traces therefore gives \(\operatorname{tr}_{\Gamma_0}((X^*X)^d)=\operatorname{tr}_{Q_n}((X_n^*X_n)^d)\) for all \(n\ge 2dw_0\).
By Weierstrass polynomial approximation on \([0,M^2]\), every continuous function \(f:[0,M^2]\to\mathbb R\) satisfies
\[
 \lim_{n\rightarrow\infty}\operatorname{tr}_{Q_n}\bigl(f(X_n^*X_n)\bigr)
  =\operatorname{tr}_{\Gamma_0}\bigl(f(X^*X)\bigr).
\]

In the standard group-element basis of \(\ell^2(Q_n)^k\) and \(\ell^2(Q_n)^m\), the operator \(\lambda_{Q_n}(X_n)\) is an integer matrix \(M_n\in M_{m|Q_n|,k|Q_n|}(\mathbb Z)\).
Let \(R_n:=\operatorname{rank}_{\mathbb C}(M_n)\).
If \(R_n\ge 1\), write the compact singular value decomposition of \(M_n\) as \(M_n=U_R\Sigma_R V_R^*\) with positive singular values \(\Sigma_R=\operatorname{diag}(s_{n,1},\ldots,s_{n,R_n})\) and isometric columns \(U_R^*U_R=V_R^*V_R=I_{R_n}\).
Choose an \(R_n\times R_n\) nonsingular submatrix \(M_{n,0}=S_{\mathrm{row}}M_n S_{\mathrm{col}}\) of \(M_n\), where \(S_{\mathrm{row}}S_{\mathrm{row}}^*=I_{R_n}\) and \(S_{\mathrm{col}}^*S_{\mathrm{col}}=I_{R_n}\).
Because \(M_{n,0}\) has integer entries and nonzero determinant, \(|\det M_{n,0}|\ge 1\).
Since \(\|S_{\mathrm{row}}U_R\|\le 1\), every eigenvalue of \((S_{\mathrm{row}}U_R)^*(S_{\mathrm{row}}U_R)\) lies in \([0,1]\), so \(|\det(S_{\mathrm{row}}U_R)|^2\le 1\); similarly \(|\det(V_R^*S_{\mathrm{col}})|\le 1\).
Taking determinants in \(M_{n,0}=(S_{\mathrm{row}}U_R)\Sigma_R(V_R^*S_{\mathrm{col}})\) gives \(\prod_{j=1}^{R_n}s_{n,j}\ge|\det M_{n,0}|\ge 1\).
Thus \(\sum_{j=1}^{R_n}\log(s_{n,j}^2+\varepsilon)\ge\sum_{j=1}^{R_n}\log(s_{n,j}^2)\ge 0\) for every \(\varepsilon>0\), which holds trivially when \(R_n=0\) as well.
Because \(\tau_{Q_n}=|Q_n|^{-1}\operatorname{Tr}_{\ell^2(Q_n)}\) and \(k|Q_n|-R_n=|Q_n|\nu_{Q_n}(X_n)\), every \(\varepsilon\in(0,1)\) and \(n\ge 1\) satisfy
\[
 \frac{1}{2}\operatorname{tr}_{Q_n}\log(X_n^*X_n+\varepsilon I_k)
  =\frac{1}{2|Q_n|}\sum_{j=1}^{R_n}\log(s_{n,j}^2+\varepsilon)+\frac{1}{2}\nu_{Q_n}(X_n)\log\varepsilon
  \ge\frac{1}{2}\nu_{Q_n}(X_n)\log\varepsilon.
\]
For any \(\eta>0\), taking a continuous function \(g_\eta:[0,M^2]\to[0,1]\) with \(\mathbf 1_{\{0\}}\le g_\eta\le\mathbf 1_{[0,\eta]}\) yields \(\limsup_{n\rightarrow\infty}\nu_{Q_n}(X_n)\le\operatorname{tr}_{\Gamma_0}(g_\eta(X^*X))\); letting \(\eta\downarrow 0^+\) by dominated convergence gives \(\limsup_{n\rightarrow\infty}\nu_{Q_n}(X_n)\le\nu_{\Gamma_0}(X)\).
Since \(\log\varepsilon<0\) for \(\varepsilon\in(0,1)\), passing to \(n\rightarrow\infty\) in the preceding display yields
\[
 \int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon)\,dn_X(t)+\frac{1}{2}\nu_{\Gamma_0}(X)\log\varepsilon
  =\frac{1}{2}\operatorname{tr}_{\Gamma_0}\log(X^*X+\varepsilon I_k)
  \ge\frac{1}{2}\nu_{\Gamma_0}(X)\log\varepsilon.
\]
Cancelling \(\frac{1}{2}\nu_{\Gamma_0}(X)\log\varepsilon\) shows that \(\Psi_{\varepsilon,\Gamma}(X):=\int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon)\,dn_X(t)\ge 0\) for every \(\varepsilon\in(0,1)\).
On \((0,\infty)\) with total mass \(n_X((0,\infty))\le k<\infty\), as \(\varepsilon\downarrow 0^+\) through \((0,1]\), the nonnegative functions \(\frac{1}{2}\log(M^2+1)-\frac{1}{2}\log(t^2+\varepsilon)\) increase monotonically to \(\frac{1}{2}\log(M^2+1)-\log t\).
Monotone convergence gives \(\lim_{\varepsilon\downarrow 0^+}\Psi_{\varepsilon,\Gamma}(X)=\mathcal P_\Gamma(X)\), proving \(\mathcal P_\Gamma(X)\ge 0\).

To verify that \(H=(C_2^3)\wr\mathbb Z\) and \(H\times\mathbb Z\) are residually finite, write elements of \(H\) as \(fs^a\) with \(f=(f_i)_{i\in\mathbb Z}\in\bigoplus_{i\in\mathbb Z}C_2^3\) and \(a\in\mathbb Z\), where \(s\) shifts indices by one.
For each integer \(n\ge 1\), the map \(\vartheta_n:H\to(C_2^3)\wr(\mathbb Z/n\mathbb Z)\) sending \(fs^a\) to \(\bigl((\prod_{i\equiv r\pmod n}f_i)_{r\in\mathbb Z/n\mathbb Z},\,a+n\mathbb Z\bigr)\) is a group homomorphism onto a finite group.
If \(fs^a\ne e\), choosing \(n>|a|\) when \(a\ne 0\), or \(n>2\max\{|i|:f_i\ne e\}+1\) when \(a=0\), ensures \(\vartheta_n(fs^a)\ne e\); taking \(\vartheta_n\times(\mathrm{mod}\ n)\) likewise separates every nonidentity element of \(H\times\mathbb Z\).
Hence \(\mathcal P_H(X)\ge 0\) and \(\mathcal P_{H\times\mathbb Z}(Y)\ge 0\) for all finite rectangular integral matrices, establishing \(\mathrm{DC}_{\mathbb Z}(H)\) and hence \(\mathrm{DC}_{\mathbb Q}(H)\).
Since \(\mathbb Q\subseteq F_{\mathbb Q}(H):=R_{\mathbb Q}(H)\cap\mathbb C\), equivalence 4 of [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) implies \(\mathrm{DC}_{\overline{\mathbb Q}}(H)\).

### Baire-comeager divergence and Haar disintegration on the lamplighter group

For the integral pencil \(T(\lambda)=A+\lambda B\) on \(H\) from [C162](Yin_C_A0162_v1.md#statement), \(T(\lambda)\) is invertible in \(M_2(U_H)\) if and only if \(\lambda\in\mathbb C\setminus\overline{\mathbb Q}\).
In particular \(T(0)=A\) is not invertible in \(M_2(U_H)\), whereas \(T(\lambda)\) is invertible for transcendental \(\lambda\), so \(\lambda_H(B)\ne 0\) and \(\|B\|:=\|\lambda_H(B)\|>0\).
Whenever \(\lambda\in\mathbb C\setminus\overline{\mathbb Q}\), let \(S\in M_2(U_H)\) be the two-sided inverse of \(\lambda_H(T(\lambda))\), and let \(P_0:=\mathbf 1_{\{0\}}(|\lambda_H(T(\lambda))|)\in M_2(\mathcal N(H))\) be the orthogonal projection onto \(\ker\lambda_H(T(\lambda))\).
Then \(\lambda_H(T(\lambda))P_0=0\) in \(M_2(U_H)\), so \(P_0=S\lambda_H(T(\lambda))P_0=0\), proving \(\ker\lambda_H(T(\lambda))=\{0\}\).
Conversely, for every \(\alpha\in\overline{\mathbb Q}\), the cylinder construction in [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) proves \(\delta(\alpha):=\nu_H(T(\alpha))>0\), while \(\mathrm{DC}_{\overline{\mathbb Q}}(H)\) gives \(\mathcal P_H(T(\alpha))>-\infty\).

Fix \(\alpha\in\overline{\mathbb Q}\), let \(P_\alpha:=\mathbf 1_{\{0\}}(|\lambda_H(T(\alpha))|)\in M_2(\mathcal N(H))\) be the kernel projection of \(\lambda_H(T(\alpha))\), and take any \(\lambda\in\mathbb C\).
Put \(r:=|\lambda-\alpha|\|B\|\ge 0\), \(E_r:=\mathbf 1_{[0,r]}(|\lambda_H(T(\lambda))|)\in M_2(\mathcal N(H))\), and \(E_r^\perp:=I_2-E_r=\mathbf 1_{(r,\infty)}(|\lambda_H(T(\lambda))|)\).
For every \(\xi\in\operatorname{im}P_\alpha=\ker\lambda_H(T(\alpha))\), one has \(\lambda_H(T(\lambda))\xi=(\lambda-\alpha)\lambda_H(B)\xi\), hence \(\|\lambda_H(T(\lambda))\xi\|\le r\|\xi\|\).
On the other hand, any nonzero \(\xi\in\operatorname{im}E_r^\perp\) satisfies
\[
 \|\lambda_H(T(\lambda))\xi\|^2
  =\int_{(r,\infty)}t^2\,d\bigl\langle\mathbf 1_{[0,t]}(|\lambda_H(T(\lambda))|)\xi,\xi\bigr\rangle
  >r^2\|\xi\|^2.
\]
Therefore \(\operatorname{im}P_\alpha\cap\operatorname{im}E_r^\perp=\{0\}\).
Consider \(Z:=E_r P_\alpha\in M_2(\mathcal N(H))\); if \(\xi\in\operatorname{im}P_\alpha\) satisfies \(Z\xi=0\), then \(\xi\in\operatorname{im}P_\alpha\cap\operatorname{im}E_r^\perp=\{0\}\), so \(\ker Z=\ker P_\alpha\).
In the polar decomposition \(Z=W|Z|\) inside the finite von Neumann algebra \(M_2(\mathcal N(H))\), the initial projection \(W^*W\) equals \(P_\alpha\), while the final projection \(WW^*\) projects onto \(\overline{\operatorname{im}Z}\subseteq\operatorname{im}E_r\) and hence satisfies \(WW^*\le E_r\).
Traciality and positivity of \(\operatorname{tr}_H\) yield
\[
 \operatorname{tr}_H(E_r)\ge\operatorname{tr}_H(WW^*)=\operatorname{tr}_H(W^*W)=\operatorname{tr}_H(P_\alpha)=\delta(\alpha).
\]
If in addition \(\lambda\in\mathbb C\setminus\overline{\mathbb Q}\) and \(0<r<1\), injectivity \(\mathbf 1_{\{0\}}(|\lambda_H(T(\lambda))|)=0\) gives \(\mathbf 1_{(0,r]}(|\lambda_H(T(\lambda))|)=E_r\), whence
\[
 L_-\bigl(T(\lambda)\bigr)
  \ge\int_{(0,r]}(-\log t)\,dn_{T(\lambda)}(t)
  \ge(-\log r)\operatorname{tr}_H(E_r)
  \ge\delta(\alpha)\log\frac{1}{|\lambda-\alpha|\|B\|}.
\]

For each \(E\in\{\mathbb R,\mathbb T,\mathbb C\}\), put \(D_E:=E\cap\overline{\mathbb Q}\).
Then \(D_E\) is countable because \(\overline{\mathbb Q}\) is countable, and \(D_E\) is dense in \(E\) because \(\mathbb Q\subseteq D_{\mathbb R}\), \(\{\exp(2\pi\mathrm i p/q):p,q\in\mathbb Z,\,q\ge 1\}\subseteq D_{\mathbb T}\), and \(\mathbb Q(\mathrm i)\subseteq D_{\mathbb C}\).
For every integer \(m\ge 1\), define the open subset of \(E\)
\[
 U_{E,m}:=\bigcup_{\alpha\in D_E}\left\{\lambda\in E:|\lambda-\alpha|<\frac{1}{\|B\|}\min\!\left(\frac{1}{2},\,\exp\bigl(-m/\delta(\alpha)\bigr)\right)\right\}.
\]
Since \(D_E\subseteq U_{E,m}\), each \(U_{E,m}\) is open and dense in \(E\).
Because \(E\) has no isolated points, \(E\setminus\{\beta\}\) is open and dense in \(E\) for each \(\beta\in D_E\).
By the Baire category theorem on the complete metric space \(E\), the countable intersection
\[
 \mathcal G_E:=\left(\bigcap_{m=1}^\infty U_{E,m}\right)\cap\left(\bigcap_{\beta\in D_E}\bigl(E\setminus\{\beta\}\bigr)\right)\subseteq E\setminus\overline{\mathbb Q}
\]
is a comeager dense \(G_\delta\) subset of \(E\).
For any \(\lambda\in\mathcal G_E\) and any \(m\ge 1\), choosing \(\alpha\in D_E\) from \(\lambda\in U_{E,m}\) gives \(0<|\lambda-\alpha|\|B\|<\min(1/2,\exp(-m/\delta(\alpha)))<1\) because \(\lambda\notin D_E\), so \(L_-(T(\lambda))\ge m\).
Thus \(L_-(T(\lambda))=+\infty\), while \(L_+(T(\lambda))\le 2\log^+\|T(\lambda)\|<\infty\), proving (1).

Now pass to \(T(t)=A+tB\in M_2(\mathbb Z[H\times\mathbb Z])\) on \(H\times\mathbb Z\) and put \(M_0:=\max(1,\|A\|+\|B\|)\), so \(\|T(t)\|\le M_0\) and \(\|T(\zeta)\|\le M_0\) for all \(\zeta\in\mathbb T\).
Because \(t\) is central of infinite order in \(H\times\mathbb Z\), for every integer \(d\ge 0\), expanding \((A+tB)^*(A+tB)=(A^*A+B^*B)+tA^*B+t^{-1}B^*A\) and comparing the coefficient of \(t^0\) against \(\int_{\mathbb T}\zeta^q\,dm(\zeta)=\delta_{q,0}\) yields
\[
 \operatorname{tr}_{H\times\mathbb Z}\Bigl(\bigl(T(t)^*T(t)\bigr)^d\Bigr)
  =\int_{\mathbb T}\operatorname{tr}_H\Bigl(\bigl(T(\zeta)^*T(\zeta)\bigr)^d\Bigr)\,dm(\zeta).
\]
By Weierstrass polynomial approximation on \([0,M_0^2]\), every continuous function \(f:[0,M_0^2]\to\mathbb R\) has \(\zeta\mapsto\operatorname{tr}_H(f(T(\zeta)^*T(\zeta)))\) continuous on \(\mathbb T\) and satisfies
\[
 \operatorname{tr}_{H\times\mathbb Z}\bigl(f(T(t)^*T(t))\bigr)
  =\int_{\mathbb T}\operatorname{tr}_H\bigl(f(T(\zeta)^*T(\zeta))\bigr)\,dm(\zeta).
\]
Applying this to \(f_j(u):=\max(0,1-ju)\) and letting \(j\rightarrow\infty\) by bounded convergence gives \(\nu_{H\times\mathbb Z}(T(t))=\int_{\mathbb T}\nu_H(T(\zeta))\,dm(\zeta)=0\), because \(\nu_H(T(\zeta))=0\) outside the countable Haar-null set \(\overline{\mathbb Q}\cap\mathbb T\); hence \(\ker\lambda_{H\times\mathbb Z}(T(t))=\{0\}\).
Applying the continuous identity to \(f_+(u):=\max(0,\frac{1}{2}\log u)\) (with \(f_+(0):=0\)) gives \(L_+(T(t))=\int_{\mathbb T}L_+(T(\zeta))\,dm(\zeta)\le 2\log M_0<\infty\).
For integers \(N,j\ge 1\), define the continuous function \(h_{N,j}:[0,M_0^2]\to[0,N]\) by \(h_{N,j}(0):=0\) and
\[
 h_{N,j}(u):=\min\!\left(N,\,\max\!\left(0,-\frac{1}{2}\log u\right)\right)\min(1,j\sqrt{u})\qquad(0<u\le M_0^2).
\]
As \(j\rightarrow\infty\), \(h_{N,j}(u)\) converges boundedly and pointwise on \([0,M_0^2]\) to \(h_N(u):=\mathbf 1_{(0,M_0^2]}(u)\min(N,\max(0,-\frac{1}{2}\log u))\).
Bounded convergence in functional calculus and over \((\mathbb T,m)\) implies that \(\zeta\mapsto\operatorname{tr}_H(h_N(T(\zeta)^*T(\zeta)))\) is Borel measurable on \(\mathbb T\) with integral \(\operatorname{tr}_{H\times\mathbb Z}(h_N(T(t)^*T(t)))\).
As \(N\rightarrow\infty\), \(h_N(u)\) increases monotonically on \([0,M_0^2]\) to \(\mathbf 1_{(0,M_0^2]}(u)\max(0,-\frac{1}{2}\log u)\), so monotone convergence shows that \(\zeta\mapsto L_-(T(\zeta))\) is Borel measurable on \(\mathbb T\) and satisfies \(L_-(T(t))=\int_{\mathbb T}L_-(T(\zeta))\,dm(\zeta)\).
Since \(H\times\mathbb Z\) is residually finite, \(\mathcal P_{H\times\mathbb Z}(T(t))=L_+(T(t))-L_-(T(t))\ge 0\), which forces \(\int_{\mathbb T}L_-(T(\zeta))\,dm(\zeta)=L_-(T(t))\le L_+(T(t))<\infty\).
Subtracting the finite integrals of \(L_+\) and \(L_-\) establishes Borel measurability of \(\zeta\mapsto\mathcal P_H(T(\zeta))\), proves (2), and ensures \(L_-(T(\zeta))<\infty\) for Haar-almost every \(\zeta\in\mathbb T\).

### The group-automorphism liberation path and inner-rank bound

In \(\widetilde G=G*F_r\) with \(\mathcal M=\mathcal N(\widetilde G)\) and \(\tau=\tau_{\widetilde G}\), each \(U_i(\theta)=\exp(\mathrm i\theta H_i)\) and \(\widetilde g_i(\theta)=U_i(\theta)\lambda_{\widetilde G}(g_i)\) in (3) is unitary for every \(\theta\in\mathbb R\).
Hence the universal property of \(F_r\) supplies a unique group homomorphism \(F_r\to\mathcal U(\mathcal M)\) sending \(x_i\) to \(\widetilde g_i(\theta)\), whose \(\mathbb C\)-linear extension \(\pi_\theta:\mathbb CF_r\to\mathcal M\) is a unital \(*\)-homomorphism; entrywise application satisfies \(\pi_\theta(B)^*=\pi_\theta(B^*)\) and \(\pi_\theta(PQ)=\pi_\theta(P)\pi_\theta(Q)\) for composable rectangular matrices.

At \(\theta=0\), \(U_i(0)=I\) and \(\widetilde g_i(0)=\lambda_{\widetilde G}(g_i)\), so \(\pi_0(B)=\lambda_{\widetilde G}(B(G))\).
Right-coset decomposition of \(\ell^2(\widetilde G)\) over \(G\le\widetilde G\) identifies \(\lambda_{\widetilde G}(B(G))\) unitarily with \(\lambda_G(B(G))\otimes I\), giving \(n_{B(0)}=n_{\lambda_G(B(G))}\), \(\nu_{\widetilde G}(B(0))=\nu_G(B(G))\), and \(\mathcal P_{\widetilde G}(B(0))=\mathcal P_G(B(G))\).

At \(\theta=1\), functional calculus gives \(U_i(1)=\exp(\mathrm i\arg u_i)=u_i=\lambda_{\widetilde G}(x_i)\), so \(\widetilde g_i(1)=\lambda_{\widetilde G}(x_i g_i)\) for \(1\le i\le r\).
By the universal property of the free product \(\widetilde G=G*F_r\), there exist unique group endomorphisms \(\Psi,\Phi:\widetilde G\to\widetilde G\) restricting to the identity on \(G\) and satisfying \(\Psi(x_i)=x_i g_i\) and \(\Phi(x_i)=x_i g_i^{-1}\) for \(1\le i\le r\).
Because \(\Phi(\Psi(x_i))=\Phi(x_i)g_i=x_i g_i^{-1}g_i=x_i\) and \(\Psi(\Phi(x_i))=\Psi(x_i)g_i^{-1}=x_i g_i g_i^{-1}=x_i\), \(\Psi\) is a group automorphism of \(\widetilde G\) with inverse \(\Phi\).
Define the unitary permutation operator \(V_\Psi:\ell^2(\widetilde G)\to\ell^2(\widetilde G)\) by \(V_\Psi\delta_\gamma:=\delta_{\Psi(\gamma)}\) for \(\gamma\in\widetilde G\).
Then \(V_\Psi\delta_e=\delta_e\) and \(V_\Psi\lambda_{\widetilde G}(\gamma)V_\Psi^*=\lambda_{\widetilde G}(\Psi(\gamma))\) for all \(\gamma\in\widetilde G\), so \(\operatorname{Ad}_{V_\Psi}\) restricts to a trace-preserving \(*\)-automorphism of \((\mathcal M,\tau)\) carrying \(u_i=\lambda_{\widetilde G}(x_i)\) to \(\widetilde g_i(1)=\lambda_{\widetilde G}(x_i g_i)\).
Because \(u_1,\ldots,u_r\) are free Haar unitaries generating the canonical copy of \((\mathcal N(F_r),\tau_{F_r})\) in \((\mathcal M,\tau)\), the same holds for \(\widetilde g_1(1),\ldots,\widetilde g_r(1)\).
Moreover \(B(1)=(I_m\otimes V_\Psi)\lambda_{\widetilde G}(B)(I_k\otimes V_\Psi^*)\), while right-coset decomposition of \(\ell^2(\widetilde G)\) over \(F_r\le\widetilde G\) identifies \(\lambda_{\widetilde G}(B)\) unitarily with \(\lambda_{F_r}(B)\otimes I\); therefore \(n_{B(1)}=n_{\lambda_{F_r}(B)}\), \(\nu_{\widetilde G}(B(1))=\nu_{F_r}(B)\), and \(\mathcal P_{\widetilde G}(B(1))=\mathcal P_{F_r}(B)\).

For the conjugated tuple \(c_i:=u_i\lambda_{\widetilde G}(g_i)u_i^*=\lambda_{\widetilde G}(x_i g_i x_i^{-1})\) (\(1\le i\le r\)), let \(C_i:=\langle x_i g_i x_i^{-1}\rangle\le\widetilde G\), isomorphic to \(\langle g_i\rangle\le G\).
In any alternating product \((x_{i_1}h_1 x_{i_1}^{-1})\cdots(x_{i_\ell}h_\ell x_{i_\ell}^{-1})\) with \(\ell\ge 1\), \(i_1\ne i_2\ne\cdots\ne i_\ell\), and \(h_q\in\langle g_{i_q}\rangle\setminus\{e\}\), every adjacent transition \(x_{i_q}^{-1}x_{i_{q+1}}\) is a nonidentity reduced word in \(F_r\), so the product is already in nontrivial reduced normal form in \(G*F_r\).
Hence \(\langle x_1 g_1 x_1^{-1},\ldots,x_r g_r x_r^{-1}\rangle\) is canonically isomorphic to \(*_{i=1}^r\langle g_i\rangle\), and right-coset decomposition identifies \(W^*(c_1,\ldots,c_r)\) trace-preservingly with \(\mathcal N(*_{i=1}^r\langle g_i\rangle)\).
If some \(g_i\) has finite order \(d\ge 1\), then \(c_i^d=I\) and \(\tau(c_i^d)=1\ne 0\), so \(c_i\) is not a Haar unitary; if every \(g_i\) has infinite order, then \(*_{i=1}^r\langle g_i\rangle\cong F_r\) sends the generators to free Haar unitaries.

To verify the inner-rank inequality, observe first that for any \(Y\in M_{m,k}(\mathcal M)\), placing \(Y\) in the top-right \(m\times k\) corner of \(\widehat Y=\left(\begin{smallmatrix}0&Y\\0&0\end{smallmatrix}\right)\in M_{m+k}(\mathcal M)\) and taking the polar decomposition \(\widehat Y=\widehat W|\widehat Y|\) in the finite von Neumann algebra \(M_{m+k}(\mathcal M)\) gives \(\widehat W^*\widehat W=0_m\oplus(I_k-\pi_{\ker Y})\) and \(\widehat W\widehat W^*=\pi_{\overline{\operatorname{im}Y}}\oplus 0_k\).
Traciality of \(\operatorname{Tr}_{m+k}\otimes\tau\) therefore yields
\[
 \operatorname{rk}_{\widetilde G}(Y)
  =k-(\operatorname{Tr}_k\otimes\tau)(\pi_{\ker Y})
  =(\operatorname{Tr}_m\otimes\tau)(\pi_{\overline{\operatorname{im}Y}}).
\]
If \(B=0\), then \(\rho_{\mathbb CF_r}(B)=0\) and \(\operatorname{rk}_{\widetilde G}(B(\theta))=0\).
Otherwise let \(s=\rho_{\mathbb CF_r}(B)\ge 1\) and write \(B=PQ\) with \(P\in M_{m,s}(\mathbb CF_r)\) and \(Q\in M_{s,k}(\mathbb CF_r)\).
For every \(\theta\in\mathbb R\), \(B(\theta)=\pi_\theta(P)\pi_\theta(Q)\) satisfies \(\overline{\operatorname{im}B(\theta)}\subseteq\overline{\operatorname{im}\pi_\theta(P)}\) in \(\ell^2(\widetilde G)^m\), so \(\pi_{\overline{\operatorname{im}B(\theta)}}\le\pi_{\overline{\operatorname{im}\pi_\theta(P)}}\) in \(M_m(\mathcal M)\) and
\[
 \operatorname{rk}_{\widetilde G}\bigl(B(\theta)\bigr)
  \le(\operatorname{Tr}_m\otimes\tau)\bigl(\pi_{\overline{\operatorname{im}\pi_\theta(P)}}\bigr)
  =\operatorname{rk}_{\widetilde G}\bigl(\pi_\theta(P)\bigr)\le s=\rho_{\mathbb CF_r}(B).
\]
Evaluating at \(\theta=0\) and \(\theta=1\) gives \(\operatorname{rk}_G(B(G))\le\rho_{\mathbb CF_r}(B)\) and \(\operatorname{rk}_{F_r}(B)\le\rho_{\mathbb CF_r}(B)\); if \(m=k\) and \(\lambda_G(B(G))\) is injective on \(\ell^2(G)^k\), then \(k=\operatorname{rk}_G(B(G))\le\rho_{\mathbb CF_r}(B)\le k\).

### The resolvent Duhamel formula and omitted-zero limit

Because \(H_i\in\mathcal M\) is bounded selfadjoint with \(\|H_i\|\le\pi\), the power series \(U_i(\theta)=\sum_{n=0}^\infty\frac{(\mathrm i\theta H_i)^n}{n!}\) is smooth in operator norm on \(\mathbb R\) with \(U_i'(\theta)=\mathrm i H_i U_i(\theta)\), \(\widetilde g_i'(\theta)=\mathrm i H_i\widetilde g_i(\theta)\), and \((\widetilde g_i(\theta)^{-1})'=(\widetilde g_i(\theta)^*)'=-\mathrm i\widetilde g_i(\theta)^* H_i\).
For each reduced word \(w=x_{i_1}^{\varepsilon_1}\cdots x_{i_\ell}^{\varepsilon_\ell}\in F_r\) of length \(\ell=|w|\) (\(\varepsilon_q\in\{\pm 1\}\)), differentiating \(\pi_\theta(w)=\widetilde g_{i_1}(\theta)^{\varepsilon_1}\cdots\widetilde g_{i_\ell}(\theta)^{\varepsilon_\ell}\) by the product rule in the Banach algebra \(\mathcal M\) yields \(\|(\pi_\theta(w))'\|\le\ell\pi=\pi|w|\), since each unitary factor has norm one.
For \(B=\sum_{w\in F_r}B_w w\in M_{m,k}(\mathbb CF_r)\), every scalar matrix \(B_w\in M_{m,k}(\mathbb C)\) has operator norm \(\|B_w\|\le\sum_{a=1}^m\sum_{b=1}^k |(B_w)_{ab}|\), so \(\theta\mapsto B(\theta)=\sum_{w\in F_r}B_w\otimes\pi_\theta(w)\) is smooth in operator norm on \(\mathbb R\) with
\[
 \|B'(\theta)\|
  \le\sum_{w\in F_r}\|B_w\|\,\bigl\|(\pi_\theta(w))'\bigr\|
  \le\pi L(B)\|B\|_{\ell^1},\qquad
 \|B(\theta)\|\le\|B\|_{\ell^1}.
\]

Put \(A(\theta):=B(\theta)^*B(\theta)\in M_k(\mathcal M)\) and \(\operatorname{tr}:=\operatorname{Tr}_k\otimes\tau\), so \(A(\theta)\ge 0\), \(\|A(\theta)\|\le\|B\|_{\ell^1}^2\), and \(\theta\mapsto A(\theta)\) is smooth in operator norm with \(A'(\theta)=B'(\theta)^*B(\theta)+B(\theta)^*B'(\theta)\).
Fix \(\varepsilon>0\).
For every scalar \(a\in[0,\|B\|_{\ell^1}^2]\), the elementary integral \(\int_0^\infty\bigl(\frac{1}{1+s}-\frac{1}{a+\varepsilon+s}\bigr)\,ds=\log(a+\varepsilon)\) converges uniformly on \([0,\|B\|_{\ell^1}^2]\), because
\[
 \left|\frac{1}{1+s}-\frac{1}{a+\varepsilon+s}\right|
  =\frac{|a+\varepsilon-1|}{(1+s)(a+\varepsilon+s)}
  \le\frac{\|B\|_{\ell^1}^2+|\varepsilon-1|}{(1+s)(\varepsilon+s)}\in L^1\bigl([0,\infty),ds\bigr).
\]
By continuous functional calculus on the positive operator \(A(\theta)\), the operator-norm Bochner integral
\[
 \log\bigl(A(\theta)+\varepsilon I_k\bigr)
  =\int_0^\infty\Bigl(\frac{1}{1+s}I_k-R_s(\theta)\Bigr)\,ds,\qquad
 R_s(\theta):=\bigl(A(\theta)+(\varepsilon+s)I_k\bigr)^{-1},
\]
converges uniformly for \(\theta\in\mathbb R\).
For every \(s\ge 0\), the resolvent identity gives \(-\frac{d}{d\theta}R_s(\theta)=R_s(\theta)A'(\theta)R_s(\theta)\) in operator norm, with \(\|R_s(\theta)\|\le(\varepsilon+s)^{-1}\) and \(\|R_s(\theta)A'(\theta)R_s(\theta)\|\le 2\pi L(B)\|B\|_{\ell^1}^2(\varepsilon+s)^{-2}\in L^1([0,\infty),ds)\) uniformly on \(\theta\in\mathbb R\).
Differentiating under the Bochner integral in operator norm, applying the bounded trace \(\operatorname{tr}\), and using traciality \(\operatorname{tr}(R_s(\theta)A'(\theta)R_s(\theta))=\operatorname{tr}(R_s(\theta)^2 A'(\theta))\) together with \(\int_0^\infty(a+\varepsilon+s)^{-2}\,ds=(a+\varepsilon)^{-1}\) in continuous functional calculus yield
\[
 \frac{d}{d\theta}\operatorname{tr}\log\bigl(A(\theta)+\varepsilon I_k\bigr)
  =\int_0^\infty\operatorname{tr}\bigl(R_s(\theta)^2 A'(\theta)\bigr)\,ds
  =\operatorname{tr}\Bigl(\bigl(A(\theta)+\varepsilon I_k\bigr)^{-1}A'(\theta)\Bigr).
\]
Because \((A(\theta)+\varepsilon I_k)^{-1}\) is selfadjoint and \(\operatorname{tr}(Y^*)=\overline{\operatorname{tr}(Y)}\), traciality gives
\[
 \operatorname{tr}\Bigl(\bigl(A(\theta)+\varepsilon I_k\bigr)^{-1}B'(\theta)^*B(\theta)\Bigr)
  =\operatorname{tr}\Bigl(\Bigl(\bigl(A(\theta)+\varepsilon I_k\bigr)^{-1}B(\theta)^*B'(\theta)\Bigr)^*\Bigr)
  =\overline{\operatorname{tr}\Bigl(\bigl(A(\theta)+\varepsilon I_k\bigr)^{-1}B(\theta)^*B'(\theta)\Bigr)},
\]
so dividing by \(2\) proves the derivative formula in (4), which is continuous in \(\theta\); the fundamental theorem of calculus gives \(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)=\int_0^1\Phi_\varepsilon'(\theta)\,d\theta\).
Moreover, writing \(B(\theta)=W_\theta|B(\theta)|\) in polar form inside \(M_{m+k}(\mathcal M)\) shows \(\|(B(\theta)^*B(\theta)+\varepsilon I_k)^{-1}B(\theta)^*\|=\|(|B(\theta)|^2+\varepsilon I_k)^{-1}|B(\theta)|\|\le\sup_{t\ge 0}\frac{t}{t^2+\varepsilon}=\frac{1}{2\sqrt{\varepsilon}}\).
Since \(|\operatorname{tr}(Z)|\le k\|Z\|\) on \(M_k(\mathcal M)\), the norm bound in (4) follows.

Finally assume \(B\in M_{m,k}(\mathbb ZF_r)\), and for \(J\in\{G,F_r\}\) put \(\Psi_{\varepsilon,J}(Y):=\int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon)\,dn_{\lambda_J(Y)}(t)\).
From the endpoint spectral identifications at \(\theta=0\) and \(\theta=1\), every \(\varepsilon>0\) satisfies
\[
 \Phi_\varepsilon(0)=\Psi_{\varepsilon,G}\bigl(B(G)\bigr)+\frac{1}{2}\nu_G\bigl(B(G)\bigr)\log\varepsilon,\qquad
 \Phi_\varepsilon(1)=\Psi_{\varepsilon,F_r}(B)+\frac{1}{2}\nu_{F_r}(B)\log\varepsilon.
\]
Subtracting gives the exact identity
\[
 \Psi_{\varepsilon,G}\bigl(B(G)\bigr)
  =\Psi_{\varepsilon,F_r}(B)-\bigl(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\bigr)
   +\frac{1}{2}\bigl(\nu_{F_r}(B)-\nu_G(B(G))\bigr)\log\varepsilon.
 \tag{7}
\]
Because the free group \(F_r\) is bi-orderable, [C551](Yin_C_A0551_v1.md#statement) gives \(\mathcal P_{F_r}(B)\ge 0\) for every rectangular integral matrix \(B\in M_{m,k}(\mathbb ZF_r)\), including rank zero.
For every \(\varepsilon>0\), \(\frac{1}{2}\log(t^2+\varepsilon)>\log t\) on \((0,\infty)\) implies \(\Psi_{\varepsilon,F_r}(B)\ge\mathcal P_{F_r}(B)\ge 0\).
If \(\nu_G(B(G))\ge\nu_{F_r}(B)\) and \(\varepsilon\in(0,1]\), then \(\log\varepsilon\le 0\) makes \(\frac{1}{2}(\nu_{F_r}(B)-\nu_G(B(G)))\log\varepsilon\ge 0\), so (7) yields (5); since \(\Psi_{\varepsilon,G}(B(G))\downarrow\mathcal P_G(B(G))\) as \(\varepsilon\downarrow 0^+\) by the monotone convergence argument already verified above, taking \(\limsup_{\varepsilon\downarrow 0^+}\) on (5) yields (6).
If \(\nu_G(B(G))=\nu_{F_r}(B)\), the logarithmic kernel term in (7) vanishes identically, so \(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)=\Psi_{\varepsilon,F_r}(B)-\Psi_{\varepsilon,G}(B(G))\) for all \(\varepsilon>0\).
Because \(\mathcal P_{F_r}(B)\in[0,\infty)\) is finite while \(\Psi_{\varepsilon,F_r}(B)\downarrow\mathcal P_{F_r}(B)\) and \(\Psi_{\varepsilon,G}(B(G))\downarrow\mathcal P_G(B(G))\in[-\infty,\infty)\) as \(\varepsilon\downarrow 0^+\), the limit \(\lim_{\varepsilon\downarrow 0^+}(\Phi_\varepsilon(1)-\Phi_\varepsilon(0))=\mathcal P_{F_r}(B)-\mathcal P_G(B(G))\) exists in \((-\infty,\infty]\).
Moreover, for all \(\varepsilon\in(0,1]\), \(\Psi_{\varepsilon,F_r}(B)\ge 0\) and \(\Psi_{\varepsilon,G}(B(G))\le\frac{k}{2}\log(\|B\|_{\ell^1}^2+1)\) give the uniform lower bound \(\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\ge-\frac{k}{2}\log(\|B\|_{\ell^1}^2+1)>-\infty\), while \(\varepsilon\mapsto\Phi_\varepsilon(1)-\Phi_\varepsilon(0)\) is continuous on \((0,1]\); therefore \(\mathcal P_G(B(G))>-\infty\) holds if and only if \(\sup_{\varepsilon\in(0,1]}(\Phi_\varepsilon(1)-\Phi_\varepsilon(0))<\infty\).

## Current assessment

[Selected decision](#decision-reviewed-canonical-dichotomy-and-liberation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T06:54 |
| status | open |
| reason | The canonical-trace Baire-versus-Haar complex determinant dichotomy on the lamplighter group and the left-multiplicative free unitary liberation formula await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Canonical-trace transcendental divergence (1) versus Haar finiteness (2) on \((C_2^3)\wr\mathbb Z\), and the left-multiplicative free unitary liberation path (3) with inner-rank bound and Duhamel determinant formulas (4)–(6). |
| argument | [Argument](#argument) | Residually finite determinant nonnegativity, spectral projection comparison, Baire construction, central Haar disintegration, group-automorphism liberation endpoint, and Bochner-resolvent Duhamel differentiation. |
| dependency | [C162](Yin_C_A0162_v1.md#statement) | Existence of \(A,B\in M_2(\mathbb ZH)\) on \(H=(C_2^3)\wr\mathbb Z\) with \(A+\lambda B\) invertible in \(M_2(U_H)\) exactly at transcendental \(\lambda\) and [strictly positive kernel trace at algebraic parameters](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals). |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Equivalence 4 extending integral determinant class to algebraic scalar coefficients \(\overline{\mathbb Q}\). |
| dependency | [C551](Yin_C_A0551_v1.md#statement) | Nonnegativity \(\mathcal P_{F_r}(B)\ge 0\) for all rectangular integral group-ring matrices over bi-orderable free groups \(F_r\). |
| support | [C511](Yin_C_A0511_v1.md#statement) | Contrast with everywhere-transcendental divergence under a noncanonical tracial representation. |
| support | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Reduction of classwide integral determinant class to injective positive integral Gram matrices. |
| support | [Lin93-U001](../audits/literature/Lin93/Yin_U001.md#hughes-lewin-and-universality) | Contextual universal-field identification \(\rho_{\mathbb CF_r}(B)=\operatorname{rk}_{F_r}(B)\), noted outside the unconditional proof of (1)–(6). |
| support | [Luc22-U001](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero logarithmic determinant and determinant-class conventions. |

### Decision reviewed-canonical-dichotomy-and-liberation

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:18 |
| status | proved |
| reason | Independent review verified the complete statement, all four proof subsections, and every cited dependency interface without mathematical defect. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Canonical-trace transcendental divergence (1) versus Haar finiteness (2) on \((C_2^3)\wr\mathbb Z\), and the left-multiplicative free unitary liberation path (3) with inner-rank bound and Duhamel determinant formulas (4)–(6). |
| argument | [Argument](#argument) | Residually finite determinant nonnegativity, spectral projection comparison, Baire construction, central Haar disintegration, group-automorphism liberation endpoint, and Bochner-resolvent Duhamel differentiation. |
| dependency | [C162](Yin_C_A0162_v1.md#statement) | Existence of \(A,B\in M_2(\mathbb ZH)\) on \(H=(C_2^3)\wr\mathbb Z\) with \(A+\lambda B\) invertible in \(M_2(U_H)\) exactly at transcendental \(\lambda\) and [strictly positive kernel trace at algebraic parameters](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals). |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Equivalence 4 extending integral determinant class to algebraic scalar coefficients \(\overline{\mathbb Q}\). |
| dependency | [C551](Yin_C_A0551_v1.md#statement) | Nonnegativity \(\mathcal P_{F_r}(B)\ge 0\) for all rectangular integral group-ring matrices over bi-orderable free groups \(F_r\). |
| support | [C511](Yin_C_A0511_v1.md#statement) | Contrast with everywhere-transcendental divergence under a noncanonical tracial representation. |
| support | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Reduction of classwide integral determinant class to injective positive integral Gram matrices. |
| support | [Lin93-U001](../audits/literature/Lin93/Yin_U001.md#hughes-lewin-and-universality) | Contextual universal-field identification \(\rho_{\mathbb CF_r}(B)=\operatorname{rk}_{F_r}(B)\), noted outside the unconditional proof of (1)–(6). |
| support | [Luc22-U001](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero logarithmic determinant and determinant-class conventions. |
| review | [R584](../audits/reviews/Yin_R_A0584_v1.md#finding) | Independent whole-proof review of the fixed candidate, all displays (1)–(6), and cited interfaces. |
