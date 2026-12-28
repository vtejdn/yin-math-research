---
author: Yin
---

# Non-selfadjoint automorphism-chain obstructions, cofactor determinant localization and Cohn block-intertwining collapse

Relaxing the positive Gram recurrence \(I_k-T_j^2=A_{j+1}^*D_j A_{j+1}\) of [C2074](Yin_C_A2074_v1.md#statement) to the non-selfadjoint order-two automorphism-product chain \((I_k-\alpha_j(T_j))(I_k-T_j)=(I_k-T_{j+1})D_j(I_k-\tilde\alpha_j(T_{j+1}))\) breaks kernel doubling on infinite strings even when \(I_k-T_j^+\) is affiliated-invertible and \(\|qT_j\|_{\ell^1}\) is uniformly bounded.
When terminal injectivity \(T_n=0\) is imposed, \(1\)-link and \(2\)-link swaps give only zero-amplification width packing, identity-augmentation escape \(\varepsilon(T_{n-1})=0\) is ruled out on [C2074](Yin_C_A2074_v1.md#statement)'s free-sheared positive seed under \(\alpha_{n-1}\)-equivariant \(\mathbb Z\)-retracts, and every formal seed-template chain obeys an unconditional exponential \(\ell^1\)-norm lower bound.
For scalar dilations \(XY=\lambda^{-1}YX\) (\(\lambda>1\)) in [C1328](Yin_C_A1328_v1.md#statement) represented via Cohn block-linearized matrix fractions \(X=e_1^*A_X^{-1}e_1\), affiliated invertibility and logarithmic integrability localize without circularity onto the \((N-1)\times(N-1)\) integral cofactor \(\widetilde A_X\), whereas the fixed-\(2N\) polynomial block-intertwining system has zero solutions at \(N=1\) across all discrete groups and collapses back to \(1\times 1\) scalar Ore/Bézout equations for \(N\ge 2\).

These results were obtained for Yin on 28 December 2026 UTC for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), and revised in `v2` following [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2171-v1-finding).

## Statement

For a discrete group \(G\), write \(\mathcal N(G)\) for its left regular von Neumann algebra with canonical trace \(\tau_G\), \(\mathrm{Tr}_G=\operatorname{Tr}_k\otimes\tau_G\) for the summed matrix trace, \(\nu(A)\) for kernel von Neumann dimension, \(\mathcal P_G(A)\) for the omitted-zero logarithmic potential, and \(\mathscr L_G=\{Z\in L^0(\mathcal N(G)):\tau_G(\log^+|Z|)<\infty\}\) with multiplicative determinant logarithm \(\ell_G(Z)=\tau_G\log|Z|\) ([C513](Yin_C_A0513_v1.md#statement)).

1. **Infinite torsion-free chain refuting kernel vanishing without \(T_n=0\).**
   Let \(J\) be any torsion-free discrete group, \(m\ge1\), \(B\in M_m(\mathbb Z[J])\) any matrix, and \(D=B\oplus B\in M_{2m}(\mathbb Z[J])\).
   On \(G=J\times\mathbb Z^2\) (\(\mathbb Z^2=\langle x,y\mid xy=yx\rangle\)), let \(\sigma\in\operatorname{Aut}(G)\) fix \(J\) and swap \(x\leftrightarrow y\), put \(\alpha_j=\tilde\alpha_j=\sigma\), \(D_j=D\), \(q=1\), and set for all \(r\ge0\):
   \[
     I_{2m}-T_{2r}=A_0=\begin{pmatrix}(1-x)I_m&(1-x)(y-1)I_m\\ I_m&(y-1)I_m\end{pmatrix},\qquad
     I_{2m}-T_{2r+1}=\sigma(A_0).
   \]
   Then \((I_{2m}-\alpha_j(T_j))(I_{2m}-T_j)=(I_{2m}-T_{j+1})D_j(I_{2m}-\tilde\alpha_j(T_{j+1}))\) holds for every \(j\ge0\) with \(I_{2m}-T_j^+=\frac{1}{2}(A_0+\sigma(A_0))\in M_{2m}(L^0(\mathcal N(G)))^\times\) and \(\|T_j\|_{\ell^1}=9m\), yet \(\nu(I_{2m}-T_j)=m>0\) and \(\mathcal P_G(I_{2m}-T_j)=m\log\frac{3+\sqrt 5}{2}>0\) for all \(j\ge0\).

2. **Finite-endpoint calibration \(T_n=0\), last-link confinement, and retract obstruction to \(\varepsilon(T_{n-1})=0\).**
   Consider an \(n\)-link chain (\(0\le j<n\), \(k=2m\), \(qT_j\in M_k(\mathbb Z[G])\) with integer \(q\ge1\), \(\alpha_j,\tilde\alpha_j\in\operatorname{Aut}(G)\) of order \(\le 2\), and \(T_j^+=\frac{1}{2}(T_j+\alpha_j(T_j))\))
   \[
     \bigl(I_k-\alpha_j(T_j)\bigr)\bigl(I_k-T_j\bigr)=\bigl(I_k-T_{j+1}\bigr)\,D_j\,\bigl(I_k-\tilde\alpha_j(T_{j+1})\bigr),\qquad T_n=0, \tag{1}
   \]
   where each \(D_j=B_j\oplus B_j\) is an embedded copy on \(J_j\le G\) of a boundedly invertible integral seed \(B\in M_m(\mathbb Z[J])\) satisfying \(\varepsilon(B)=I_m\) and \(\mathcal P_J(B)=-b_0<0\) ([C1222](Yin_C_A1222_v1.md#statement)).
   * Terminal injectivity \(T_n=0\) forces \(I_k-T_j\in M_k(L^0(\mathcal N(G)))^\times\) and \(\mathcal P_G(I_k-T_j)=-(n-j)b_0\) for all \(0\le j\le n\) (giving \(\mathcal P_G(q(I_k-T_0))=k\log q-n b_0\)), while in every quotient \(G\to\overline G\) with \(\overline D_j=I_k\) to which \(\alpha_j,\tilde\alpha_j\) descend one has \(I_k-\overline T_j\in GL_k(\mathbb Q[\overline G])\); at \(q=1\), \(n=1\) (for every seed \(B\)) and \(n=2\) (for every positive seed \(B>0\)) admit solutions with \(I_{2m}-T_j^+\in M_{2m}(L^0(\mathcal N(G)))^\times\) achieving only \(\mathcal P_G(I_{2m}-T_0)\ge -2b_0=\mathcal P_G(D_0)\).
   * For every normal subgroup \(N\triangleleft G\) containing \(J_{n-1}\), \(\alpha_{n-1}(D_{n-1}-I_k)\) lies in \(\ker(M_k(\mathbb Q[G])\to M_k(\mathbb Q[G/N]))\).
   * For [C2074](Yin_C_A2074_v1.md#statement)'s free-sheared positive seed \(H'=(B_0 E)^*(B_0 E)\) on \(J'=V_**F(g_2,\ldots,g_m)\) (\(m\ge2\), \(E=I_m+\sum_{r=2}^m(g_r-1)e_1 e_r^*\), \(\varepsilon(H')=I_m\), \(\mathcal P_{J'}(H')<0\)), in any overgroup \(G\ge J_{n-1}\cong J'\) admitting a homomorphism \(\rho\colon G\to\langle g\rangle\cong\mathbb Z\) (\(\rho(V_*)=\{1\}\), \(\rho(g_2)=g\), \(\rho(g_3)=\cdots=\rho(g_m)=1\)) with \(\rho\circ\alpha_{n-1}=\rho\), **no** solution of (1) can satisfy \(\varepsilon(T_{n-1})=0\) (or \(\overline T_{n-1}=0\) in any quotient of \(G\)).

3. **Unconditional exponential-\(\ell^1\) lower bound for formal seed-template chains.**
   Let \(G\) be any discrete group, \(m,n,q\ge1\), and suppose \(T_0,\ldots,T_n=0\) (\(qT_j\in M_{2m}(\mathbb Z[G])\)) satisfies (1) when each \(D_j=B_j\oplus B_j\) is specialized to an embedded infinite-cyclic copy \(B_j=(3-2x_j)I_m\in M_m(\mathbb Z[\langle x_j\rangle])\) (\(\langle x_j\rangle\cong\mathbb Z\le G\), \(\varepsilon(B_j)=I_m\)).
   Then
   \[
     \|qT_0\|_{\ell^1}\ge q\sqrt{2m}\,\bigl(3^{n/2}-1\bigr). \tag{2}
   \]

4. **Cofactor determinant localization for Cohn matrix fractions.**
   Let \(G\) be any discrete group, \(N\ge1\), and \(A=\begin{pmatrix}a_{11}&r^*\\ c&\widetilde A\end{pmatrix}\in M_N(\mathbb Z[G])\cap M_N(L^0(\mathcal N(G)))^\times\) (taking \(\widetilde A=1\in M_0\) with \(\ell_G(1)=\mathcal P_G(1)=0\) at \(N=1\)), and put \(X=e_1^*A^{-1}e_1\in D_{\mathbb Q}(G)\).
   Then \(X\in L^0(\mathcal N(G))^\times\) if and only if \(\widetilde A\in M_{N-1}(L^0(\mathcal N(G)))^\times\), and whenever \(\mathcal P_G(A)>-\infty\) one has \(X\in\mathscr L_G\) with
   \[
     \ell_G(X)=\ell_G(\widetilde A)-\mathcal P_G(A)\in[-\infty,\infty), \tag{3}
   \]
   where \(\ell_G(\widetilde A)=\mathcal P_G(\widetilde A)\) whenever \(X\in L^0(\mathcal N(G))^\times\).
   Consequently, if \(X=e_1^*A_X^{-1}e_1\) and \(Y=e_1^*A_Y^{-1}e_1\) (\(A_X\in M_{N_X}(\mathbb Z[G]),A_Y\in M_{N_Y}(\mathbb Z[G])\) injective) belong to \(L^0(\mathcal N(G))^\times\) and satisfy \(XY=\lambda^{-1}YX\) for some \(\lambda>1\), then \(\widetilde A_X\) and \(\widetilde A_Y\) are injective integral matrices, at least one of \(\{A_X,\widetilde A_X\}\) satisfies \(\mathcal P_G=-\infty\), and at least one of \(\{A_Y,\widetilde A_Y\}\) satisfies \(\mathcal P_G=-\infty\).

5. **Impossibility at \(N=1\) and Ore/Bézout collapse of fixed-\(2N\) Cohn block intertwining.**
   For \(A_X,A_Y\in M_N(\mathbb Z[G])\cap M_N(L^0(\mathcal N(G)))^\times\), \(X=e_1^*A_X^{-1}e_1\), \(Y=e_1^*A_Y^{-1}e_1\), and \(\mu\in\mathbb Q^\times\), put \(U_1=\begin{pmatrix}A_X&-e_1 e_1^*\\ 0&A_Y\end{pmatrix}\) and \(U_2(\mu)=\begin{pmatrix}A_Y&-\mu e_1 e_1^*\\ 0&A_X\end{pmatrix}\).
   * Any pair \(M_L,M_R\in M_{2N}(L^0(\mathcal N(G)))\) solving
     \[
       U_1 M_R=M_L U_2(\mu),\qquad (e_1^*,0)M_R=(e_1^*,0),\qquad M_L\binom{0}{e_1}=\binom{0}{e_1} \tag{4}
     \]
     forces \(XY=\mu YX\) (whereas swapping \(M_L\) and \(M_R\) in the boundary conditions yields \(-1=-\mu\), with zero solutions for \(\mu\ne 1\)).
   * At \(N=1\), for every \(\mu=p/q\in\mathbb Q^\times\) with \(|p|\ne |q|\), \(XY=\mu YX\) with \(X=A_X^{-1},Y=A_Y^{-1}\) (\(A_X,A_Y\in\mathbb Q[G]\cap L^0(\mathcal N(G))^\times\)) has **no solution on any discrete group \(G\)**.
   * For every \(N\ge2\), writing \(M_R=(R_{ij})_{1\le i,j\le 2}\) and \(M_L=(L_{ij})_{1\le i,j\le 2}\) in \(N\times N\) blocks over \(\mathbb Q[G]\) and \(J=(0,\ I_{N-1})\), system (4) forces \((JA_X)R_{11}=(JL_{11})A_Y\) (\(e_1^*R_{11}=e_1^*\)) and \(A_Y(R_{22}J^{\mathsf T})=L_{22}(A_X J^{\mathsf T})\) (\(L_{22}e_1=e_1\)); at \(N=2\) on \(A_X=\binom{0\ -1}{c_X\ d_X}\) and \(A_Y=\binom{0\ -1}{c_Y\ d_Y}\), (4) fails to have a solution in \(M_4(\mathbb Q[G])\) even at \(\mu=1\) for \(c_X=2-x\), \(d_X=c_Y=2-y\), \(d_Y=2-x\) on \(G=\mathbb Z^2\) or \(G=F_2\) (where \(XY=1=YX\)).

## Argument

### Infinite false-positive chain, terminal injectivity and retract/template obstructions

In part 1, write \(U=\binom{(1-x)I_m}{I_m}\) and \(V=\binom{I_m}{(y-1)I_m}\), so \(A_0=UV^{\mathsf T}\) and \(\sigma(A_0)=\sigma(U)\sigma(V)^{\mathsf T}\).
Because \(1-x\) commutes with \(I_m-B\) in \(M_m(\mathbb Z[J\times\mathbb Z^2])\), \(\sigma(V)^{\mathsf T}(I_{2m}-D)U=(I_m-B)(1-x)+(x-1)(I_m-B)=0\), so \(\sigma(V)^{\mathsf T}DU=\sigma(V)^{\mathsf T}U\); multiplying on the left by \(\sigma(U)\) and on the right by \(V^{\mathsf T}\) gives \(\sigma(A_0)A_0=\sigma(A_0)DA_0\), and applying \(\sigma\) gives \(A_0\sigma(A_0)=A_0 D\sigma(A_0)\).
Moreover \(2(I_{2m}-T_j^+)=A_0+\sigma(A_0)=[U\ \ \sigma(U)]\binom{V^{\mathsf T}}{\sigma(V)^{\mathsf T}}\in M_{2m}(\mathbb Z[\mathbb Z^2])\) has determinant \((-1)^m(x-y)^{2m}\ne0\) in \(\mathbb Z[x^{\pm1},y^{\pm1}]\), hence is injective on \(\ell^2(G)^{2m}\) and belongs to \(M_{2m}(L^0(\mathcal N(G)))^\times\), while \(\|T_j\|_{\ell^1}=\|I_{2m}-A_0\|_{\ell^1}=(1+4+1+3)m=9m\).
At each character \((e^{is},e^{it})\in\mathbb T^2\), \(A_0(e^{is},e^{it})=U(e^{is})V(e^{it})^{\mathsf T}\) has rank \(m\) (so \(\nu(I_{2m}-T_j)=m\)) and \(m\) positive singular values equal to \(\sqrt{(3-2\cos s)(3-2\cos t)}\); factoring \(3-2\cos s=|\varphi-\varphi^{-1}e^{is}|^2\) with \(\varphi=\sqrt{\frac{3+\sqrt 5}{2}}>1\) gives \(\mathcal P_G(I_{2m}-T_j)=m\log\frac{3+\sqrt 5}{2}>0\) by Jensen's formula.

In part 2, put \(A_j=I_k-T_j\).
From \(A_n=I_k\), backward induction on \(\alpha_j(A_j)A_j=A_{j+1}D_j\tilde\alpha_j(A_{j+1})\) shows \(\ker(A_j)=\{0\}\) and hence \(A_j\in M_k(L^0(\mathcal N(G)))^\times\cap M_k(\mathscr L_G)^\times\), where multiplicativity and automorphism invariance of \(\ell_G=\mathcal P_G\) ([C513](Yin_C_A0513_v1.md#statement)) give \(2\mathcal P_G(A_j)=-2b_0+2\mathcal P_G(A_{j+1})\) and \(\mathcal P_G(A_j)=-(n-j)b_0\).
In any quotient \(\overline G\) with \(\overline D_j=I_k\), backward induction from \(\overline A_n=I_k\) and stable finiteness of \(M_k(\mathcal N(\overline G))\) turn the left polynomial inverse \((Y_j^{-1}\overline{\alpha_j}(\overline A_j))\overline A_j=I_k\) (\(Y_j=\overline A_{j+1}\overline{\tilde\alpha_j}(\overline A_{j+1})\in GL_k(\mathbb Q[\overline G])\)) into a two-sided inverse in \(GL_k(\mathbb Q[\overline G])\); at \(n=1\) on \(J\times\langle z\rangle\) (\(\alpha_0(z)=z^{-1}\)), \(I_{2m}-T_0=\binom{0\ zI_m}{zB_0\ 0}\) has \(I_{2m}-T_0^+=\frac{z+z^{-1}}{2}\binom{0\ I_m}{B_0\ 0}\in M_{2m}(L^0(\mathcal N(G)))^\times\) and \(\mathcal P_G(I_{2m}-T_0)=-b_0\), while at \(n=2\) for positive \(B>0\) on \(J^{(0)}\times J^{(1)}\times\langle z\rangle\) (\(\alpha_0\) swapping \(J^{(0)}\leftrightarrow J^{(1)}\), \(\alpha_1(z)=\tilde\alpha_0(z)=z^{-1}\)), \(I_{2m}-T_1=\binom{0\ zI_m}{zB_1\ 0}\) and \(I_{2m}-T_0=B_0\oplus B_0\) have \(I_{2m}-T_1^+=\frac{z+z^{-1}}{2}\binom{0\ I_m}{B_1\ 0}\in M_{2m}(L^0(\mathcal N(G)))^\times\), \(I_{2m}-T_0^+=\frac{1}{2}((B_0+B_1)\oplus(B_0+B_1))>0\), and \(\mathcal P_G(I_{2m}-T_0)=-2b_0=\mathcal P_G(D_0)\).
At \(j=n-1\) (\(T_n=0\)), applying \(\alpha_{n-1}\) to \(\alpha_{n-1}(A_{n-1})A_{n-1}=D_{n-1}\) gives \(A_{n-1}\alpha_{n-1}(A_{n-1})=\alpha_{n-1}(D_{n-1})\); modulo any \(N\triangleleft G\) containing \(J_{n-1}\), \(\pi(D_{n-1})=\varepsilon(D_{n-1})=I_k\), so stable finiteness of \(M_k(\mathcal N(G/N))\) forces \(\pi(\alpha_{n-1}(D_{n-1}))=\pi(A_{n-1})\pi(\alpha_{n-1}(A_{n-1}))=I_k\).
For \(H'=(B_0 E)^*(B_0 E)\), if \(\varepsilon(T_{n-1})=0\) held under \(\rho\circ\alpha_{n-1}=\rho\), then \(M(g)=\rho(A_{n-1})\in M_{2m}(\mathbb Q[g^{\pm1}])\) would satisfy \(M(1)=I_{2m}\) and \(M(g)^2=\rho(D_{n-1})=I_{2m-4}\oplus H_2(g)\oplus H_2(g)\) where \(H_2(g)=\begin{pmatrix}1&g-1\\ g^{-1}-1&3-g-g^{-1}\end{pmatrix}\) has characteristic polynomial \(\lambda^2-(4-g-g^{-1})\lambda+1\) of discriminant \(g^{-2}(1-g)^2(g^2-6g+1)\notin\mathbb Q(g)^2\).
Its roots \(\lambda_1,\lambda_2\in\overline{\mathbb Q(g)}\) satisfy \((\sqrt{\lambda_1}+\sqrt{\lambda_2})^2=6-g-g^{-1}\notin\mathbb Q(g)^2\) (odd valuation \(1\) at \(g=3+2\sqrt 2\)) and \((\sqrt{\lambda_1}-\sqrt{\lambda_2})^2=-g^{-1}(1-g)^2\notin\mathbb Q(g)^2\) (negative at \(g=2\)), so \(\operatorname{Tr}M(g)\in\mathbb Q(g)\) forces the four eigenvalues \(\epsilon_1\sqrt{\lambda_1},\epsilon_2\sqrt{\lambda_1},\delta_1\sqrt{\lambda_2},\delta_2\sqrt{\lambda_2}\) on the non-unipotent block to satisfy \(\epsilon_1+\epsilon_2=\delta_1+\delta_2=0\), giving \(\operatorname{Tr}M(1)\le 2m-4<2m\), a contradiction.

In part 3, \(B_j=(3-2x_j)I_m\in M_m(\mathcal N(G))^\times\) has \(\mathcal P_G(B_j)=m\int_0^{2\pi}\log|3-2e^{i\theta}|\frac{d\theta}{2\pi}=m\log 3\), so the backward-induction multiplicativity argument of part 2 gives \(\mathcal P_G(I_{2m}-T_0)=nm\log 3\).
Concavity of \(\log\) on \((I_{2m}-T_0)^*(I_{2m}-T_0)\) under \(\frac{1}{2m}\mathrm{Tr}_G\) and \(\|I_{2m}-T_0\|_2^2\le 2m+2\|T_0\|_{\ell^1}+\|T_0\|_{\ell^1}^2\le 2m(1+\|T_0\|_{\ell^1}/\sqrt{2m})^2\) yield \(3^n\le(1+\|T_0\|_{\ell^1}/\sqrt{2m})^2\), proving (2).

### Cofactor localization and Cohn block-intertwining collapse

In part 4, \(X=e_1^*A^{-1}e_1\in D_{\mathbb Q}(G)\) holds by [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations); writing \(A^{-1}e_1=\binom{X}{v}\), the first column of \(A^{-1}\begin{pmatrix}1&r^*\\ 0&\widetilde A\end{pmatrix}\) is \(\binom{X}{v}\) and the remaining \(N-1\) columns are \(A^{-1}A\binom{0}{I_{N-1}}=\binom{0}{I_{N-1}}\), giving \(A^{-1}\begin{pmatrix}1&r^*\\ 0&\widetilde A\end{pmatrix}=\begin{pmatrix}X&0\\ v&I_{N-1}\end{pmatrix}\) in \(M_N(L^0(\mathcal N(G)))\).
Factoring \(\begin{pmatrix}1&r^*\\ 0&\widetilde A\end{pmatrix}=\begin{pmatrix}1&0\\ 0&\widetilde A\end{pmatrix}\begin{pmatrix}1&r^*\\ 0&I_{N-1}\end{pmatrix}\) and \(\begin{pmatrix}X&0\\ v&I_{N-1}\end{pmatrix}=\begin{pmatrix}X&0\\ 0&I_{N-1}\end{pmatrix}\begin{pmatrix}1&0\\ v&I_{N-1}\end{pmatrix}\) with invertible unitriangular shears shows that \(\widetilde A\in M_{N-1}(L^0(\mathcal N(G)))^\times\) if and only if \(X\in L^0(\mathcal N(G))^\times\).
When \(\mathcal P_G(A)>-\infty\), \(A\in M_N(\mathscr L_G)^\times\) and \(A^{-1}\in M_N(\mathscr L_G)\) give \(X,v\in\mathscr L_G\), and multiplicativity and unitriangular shear invariance of \(\ell_G\) on \(M_N(\mathscr L_G)\) ([C513](Yin_C_A0513_v1.md#statement)) yield \(-\mathcal P_G(A)+\ell_G(\widetilde A)=\ell_G(X)\) in \([-\infty,\infty)\), with \(\ell_G(\widetilde A)=\mathcal P_G(\widetilde A)\) whenever \(X\in L^0(\mathcal N(G))^\times\), proving (3).
If \(X,Y\in L^0(\mathcal N(G))^\times\) satisfy \(XY=\lambda^{-1}YX\) (\(\lambda>1\)), then \(\widetilde A_X,\widetilde A_Y\) are injective, [C1328 (3)](Yin_C_A1328_v1.md#statement) gives \(\tau_G|\log|X||=\tau_G|\log|Y||=+\infty\) so \(X,Y\notin\mathscr L_G^\times\), and (3) forces \(\min\{\mathcal P_G(A_X),\mathcal P_G(\widetilde A_X)\}=-\infty\) and \(\min\{\mathcal P_G(A_Y),\mathcal P_G(\widetilde A_Y)\}=-\infty\).

In part 5, \(U_1^{-1}=\begin{pmatrix}A_X^{-1}&A_X^{-1}e_1 e_1^*A_Y^{-1}\\ 0&A_Y^{-1}\end{pmatrix}\) and \(U_2(\mu)^{-1}=\begin{pmatrix}A_Y^{-1}&\mu A_Y^{-1}e_1 e_1^*A_X^{-1}\\ 0&A_X^{-1}\end{pmatrix}\) satisfy \(\mu YX=(e_1^*,0)U_2(\mu)^{-1}\binom{0}{e_1}=(e_1^*,0)M_R U_2(\mu)^{-1}\binom{0}{e_1}=(e_1^*,0)U_1^{-1}M_L\binom{0}{e_1}=(e_1^*,0)U_1^{-1}\binom{0}{e_1}=XY\) under (4), whereas swapping \(M_L\) and \(M_R\) in the boundary conditions gives \(-1=(e_1^*,0)U_1\binom{0}{e_1}=(e_1^*,0)U_1 M_R\binom{0}{e_1}=(e_1^*,0)M_L U_2(\mu)\binom{0}{e_1}=(e_1^*,0)U_2(\mu)\binom{0}{e_1}=-\mu\).
At \(N=1\), clearing rational denominators writes \(A_X=r_X^{-1}a\) and \(A_Y=r_Y^{-1}b\) with \(a,b\in\mathbb Z[G]\cap L^0(\mathcal N(G))^\times\), so \(XY=(p/q)YX\) (\((ba)^{-1}=(p/q)(ab)^{-1}\)) becomes \(p\,ba=q\,ab\) (\(p,q\in\mathbb Z\setminus\{0\},|p|\ne|q|\)), and \(n^2\) adjacent transpositions give \(p^{n^2}b^n a^n=q^{n^2}a^n b^n\ne0\) in \(\mathbb Z[G]\); since nonzero integral group-ring elements have \(\ell^1\)-norm \(\ge1\), submultiplicativity gives \(\max(|p/q|,|q/p|)^{n^2}\le(\|a\|_{\ell^1}\|b\|_{\ell^1})^n\) for all \(n\ge1\), a contradiction.
For \(N\ge2\), left-multiplying the \((1,1)\) block \(A_X R_{11}-e_1 e_1^*R_{21}=L_{11}A_Y\) of \(U_1 M_R=M_L U_2(\mu)\) by \(J\) and right-multiplying the \((2,2)\) block \(A_Y R_{22}=-\mu L_{21}e_1 e_1^*+L_{22}A_X\) by \(J^{\mathsf T}\) give \((JA_X)R_{11}=(JL_{11})A_Y\) and \(A_Y(R_{22}J^{\mathsf T})=L_{22}(A_X J^{\mathsf T})\); at \(N=2\) with \(A_X=\binom{0\ -1}{c_X\ d_X}\) and \(A_Y=\binom{0\ -1}{c_Y\ d_Y}\), we have \(JA_X=(c_X,\ d_X)\) and \(JL_{11}=(l_{21},\ l_{22})\), so the first column of \((JA_X)R_{11}=(JL_{11})A_Y\) with \(e_1^*R_{11}=(1,0)\) reads \(c_X+d_X r_{21}=l_{22}c_Y\), and for \(c_X=2-x\) and \(d_X=c_Y=2-y\) on \(\mathbb Z^2\) or \(F_2\) applying the homomorphism \(\mathbb Q[G]\to\mathbb Q\) sending \(x\mapsto 1,y\mapsto 2\) gives \(1=0\), a contradiction.

## Current assessment

[Selected decision](#decision-reviewed-automorphism-cofactor)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:40 |
| status | open |
| reason | Initial formulation in v1 before repairing singular-cofactor equation (3), T_j^+ and positive-seed n=2 quantifiers, and Part 5 exposition per R2136. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Earlier v1 statement](Yin_C_A2171_v1.md#statement) | Initial statement of Parts 1--5. |
| argument | [Earlier v1 argument](Yin_C_A2171_v1.md#argument) | Initial proof inspected in R2136. |
| review | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2171-v1-finding) | Independent review verifying all five parts and identifying the singular-cofactor repair in (3) and local Part 2/Part 5 repairs. |

### Decision repaired-v2

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:28 |
| status | open |
| reason | Repaired (3) to use \ell_G(\widetilde A) unconditionally (equalling \mathcal P_G(\widetilde A) when X is invertible), defined T_j^+ and positive-seed n=2 quantifiers explicitly, and cleaned Part 5 algebra and prose per R2136; awaiting independent verification of v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Infinite false-positive chain without \(T_n=0\), finite-endpoint calibration (1) with normal-closure and retract obstructions, exponential template bound (2), cofactor determinant localization (3), and Cohn block-intertwining impossibility and Ore collapse (4). |
| argument | [Argument](#argument) | Complete proof via rank-m Laurent factorizations, Haagerup--Schultz log-determinant multiplicativity, function-field Galois trace bounds, Jensen concavity, unitriangular cofactor factorizations, and quadratic-exponent l1 growth. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity of the determinant logarithm on the Haagerup--Schultz logarithmic ring and zero logarithm of unitriangular shears. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Boundedly invertible integral matrices with negative omitted-zero logarithmic potential and identity augmentation on \(V_*\). |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Free-sheared positive integral seed \(H'=(B_0 E)^*(B_0 E)\) of identity augmentation and negative logarithmic potential. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Inequality (3) forcing divergent absolute logarithmic integrals for affiliated units commuting up to a non-unit positive scalar. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Identification of matrix-inverse entries over \(\mathbb Q[G]\) with the scalar division closure \(D_{\mathbb Q}(G)\). |
| support | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2171-v1-finding) | Initial isolated independent review of v1 motivating the singular-cofactor and quantifier repairs. |

### Decision reviewed-automorphism-cofactor

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:45 |
| status | proved |
| reason | Independent third-party gap-repair recheck R2136 verified the explicit T_j^+ and positive-seed n=2 quantifiers, unconditional unitriangular cofactor identity (3), Part 5 algebra, and all five resolved dependencies, completing whole-argument independent coverage. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Infinite false-positive chain without \(T_n=0\), finite-endpoint calibration (1) with normal-closure and retract obstructions, exponential template bound (2), cofactor determinant localization (3), and Cohn block-intertwining impossibility and Ore collapse (4). |
| argument | [Argument](#argument) | Complete proof via rank-m Laurent factorizations, Haagerup--Schultz log-determinant multiplicativity, function-field Galois trace bounds, Jensen concavity, unitriangular cofactor factorizations, and quadratic-exponent l1 growth. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity of the determinant logarithm on the Haagerup--Schultz logarithmic ring and zero logarithm of unitriangular shears. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Boundedly invertible integral matrices with negative omitted-zero logarithmic potential and identity augmentation on \(V_*\). |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Free-sheared positive integral seed \(H'=(B_0 E)^*(B_0 E)\) of identity augmentation and negative logarithmic potential. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Inequality (3) forcing divergent absolute logarithmic integrals for affiliated units commuting up to a non-unit positive scalar. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Identification of matrix-inverse entries over \(\mathbb Q[G]\) with the scalar division closure \(D_{\mathbb Q}(G)\). |
| review | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2171-v2-finding) | Independent third-party whole-argument verification of v2 and all declared dependencies. |
| support | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2171-v1-finding) | Initial isolated independent verification of unchanged proof steps. |
