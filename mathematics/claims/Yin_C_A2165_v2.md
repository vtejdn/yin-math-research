---
author: Yin
---

# All-rank binary-entropy determinant bounds and the adelic orthogonal-pencil law on amenable group rings

The determinant lower bound of [C1391](Yin_C_A1391_v1.md#statement) uses a sign character \(\chi\) and exact half rank to pair even inputs against odd completions.
At scalar matrix size \(n=1\), unimodular Gram--Jacobi duality on the primitive kernel and image lattices of a left Følner restriction removes both the sign-character hypothesis and the half-rank restriction.
Zero-atom blowup cancels against amenable rank convergence, and translation invariance of the kernel and range projections pins the truncated projection diagonals in \(L^1\) so that binary-entropy concavity causes no loss.
Pairing two orthogonal positive rank-\(1/2\) summands \(B,Z\) through \(w_L=B+LZ\) over squarefree products of primes likewise cancels first-order mod-\(l\) nullities without inverting any group-ring element modulo \(l^n\).

These results were obtained for Yin on 28 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S10](../strategies/Yin_S_A0010.md#route), and revised in `v2` following [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2165-v1-finding).

## Statement

Let \(H\) be a countable amenable group with left regular representation on \(\ell^2(H)\), group trace \(\tau_H(a)=\langle a\delta_1,\delta_1\rangle\), regular rank \(r(a)=\tau_H(\operatorname{lp}(a))\), and omitted-zero logarithmic potential
\[
  \mathcal P_H(a)=\int_{(0,\infty)}\log u\,d\mu_{|a|}(u),
\]
where \(|a|=(a^*a)^{1/2}\).
Put \(h(t)=-t\log t-(1-t)\log(1-t)\) for \(t\in(0,1)\), with \(h(0)=h(1)=0\).
For a finite-rank lattice \(\Lambda\subseteq\mathbb Z^N\) of rank \(d\ge0\) with \(\mathbb Z\)-basis matrix \(B\in M_{N,d}(\mathbb Z)\), write \(\operatorname{covol}_2(\Lambda)=\sqrt{\det(B^{\mathsf T}B)}\) (taking \(1\) for \(d=0\)).
For a number field \(K\subset\mathbb C\) of degree \(D=[K:\mathbb Q]\) with ring of integers \(\mathcal O\) and a finitely generated \(\mathcal O\)-submodule \(L\subseteq\mathcal O^M\) of \(K\)-rank \(m\ge0\), choose a Steinitz decomposition \(L=\mathcal O v_1\oplus\cdots\oplus\mathcal O v_{m-1}\oplus\mathfrak a v_m\) with \(v_1,\ldots,v_m\in K^M\) and nonzero fractional ideal \(\mathfrak a\) of \(\mathcal O\) (taking \(m_{\mathcal O}(L)=1\) when \(m=0\)), and define the intrinsic minor norm
\[
  m_{\mathcal O}(L)=\min_{|I|=m,\,\delta_I\ne0}\operatorname{N}_{K/\mathbb Q}(\mathfrak a\,\delta_I)\in\mathbb Z_{\ge1},
  \qquad
  \delta_I=\det\bigl([v_1\ \cdots\ v_m]_I\bigr).
\]
This positive integer depends only on \(L\subseteq\mathcal O^M\) because \(\Lambda^m_{\mathcal O}L\subseteq\Lambda^m_{\mathcal O}(\mathcal O^M)=\mathcal O^{\binom{M}{m}}\) is generated as a projective rank-one \(\mathcal O\)-submodule by the integral ideals \(\mathfrak a\,\delta_I\subseteq\mathcal O\).

1. **Unimodular Gram--Jacobi covolume duality.**
   Let \(x\in\mathbb Z[H]\) have finite support \(S=\operatorname{supp}(x)\), and let \(F\subset H\) be a nonempty finite subset.
   Let \(T_F\colon\mathbb Z[F]\to\mathbb Z[SF]\) be left multiplication by \(x\), with primitive kernel lattice \(K_{\mathbb Z}[F]=\ker(T_F)\subseteq\mathbb Z[F]\), image lattice \(\Lambda_F=T_F(\mathbb Z[F])\subseteq\mathbb Z[SF]\), and primitive saturation \(\Lambda_F^{\mathrm{sat}}=(\mathbb Q\Lambda_F)\cap\mathbb Z[SF]\).
   Write \(\det_+(P_F x^*x P_F)\) for the product of the strictly positive eigenvalues of \(P_F x^*x P_F\) on \(\ell^2(F)\) counted with multiplicity, taking \(1\) when \(T_F=0\).
   Then
   \[
     \operatorname{covol}_2(\Lambda_F^{\mathrm{sat}})^2\cdot\bigl[\Lambda_F^{\mathrm{sat}}:\Lambda_F\bigr]^2\cdot\operatorname{covol}_2\bigl(K_{\mathbb Z}[F]\bigr)^2
     =\operatorname{covol}_2(\Lambda_F)^2\cdot\operatorname{covol}_2\bigl(K_{\mathbb Z}[F]\bigr)^2
     =\det\nolimits_+\bigl(P_F x^*x P_F\bigr). \tag{1}
   \]

2. **All-rank binary-entropy and torsion-index lower bound.**
   Let \(K\subset\mathbb C\) be a number field of degree \(D\) with ring of integers \(\mathcal O\), and let \(x\in\mathcal O[H]\) have finite support \(S\) and common regular rank \(r(x^\sigma)=r\in(0,1)\) across all field embeddings \(\sigma\colon K\hookrightarrow\mathbb C\).
   For any left Følner sequence \(F\) of nonempty finite subsets of \(H\), let \(T_F\colon\mathcal O[F]\to\mathcal O[SF]\) be left multiplication by \(x\), with kernel \(K_{\mathcal O}[F]=\ker(T_F)\), image \(\Lambda_F=T_F(\mathcal O[F])\), and saturation \(\Lambda_F^{\mathrm{sat}}=(K\Lambda_F)\cap\mathcal O[SF]\).
   Then all \(\mathcal P_H(x^\sigma)\) are finite and
   \[
     \frac{1}{D}\sum_{\sigma:K\hookrightarrow\mathbb C}\mathcal P_H(x^\sigma)
     \ge \frac{1}{2}h(r)+\limsup_F\frac{\log[\Lambda_F^{\mathrm{sat}}:\Lambda_F]+\log m_{\mathcal O}(\Lambda_F^{\mathrm{sat}})+\log m_{\mathcal O}(K_{\mathcal O}[F])}{D|F|}. \tag{2}
   \]
   Equality \(\mathcal P_H(x)=\frac{1}{2}h(r)\) holds for \(x=1-s\in\mathbb Z[\mathbb Z/2\mathbb Z]\) at \(r=1/2\), where both sides equal \(\frac{1}{2}\log 2\).
   Inequality (2) fails in the prime-image countermodel of [C771](Yin_C_A0771_v1.md#a-finite-sum-and-its-image) when the nonvanishing factor \(1+2\sum_{i=1}^7 x_i\) is omitted from [C771 (7)](Yin_C_A0771_v1.md#the-finite-sum-and-primeness) to form \(D_0=f_0\sum_{h\ne0}g_h\in\mathbb Z[G]\) and \(d_0=\rho(D_0)\) (which retains \(d_0\ne0\), \(d_0^2=0\), rank \(1/8\) under \(\tau\), and \(\mathcal P_\tau(d_0)=\frac{1}{16}\log 7<\frac{1}{2}h(1/8)\)), and fails on the absolutely summable series \(D_\infty\in\ell^1(G)\) of [C771](Yin_C_A0771_v1.md#an-absolutely-summable-series) for \(r\ge3\) (where \(\mathcal P_G(D_\infty)<0<\frac{1}{2}h(4^{-7})\)).

3. **Adelic orthogonal-pencil convergence law.**
   Let \(B,Z\in\mathbb Z[H]\) be positive self-adjoint elements in \(\mathcal N(H)\) satisfying \(BZ=ZB=0\) and \(r(B)=r(Z)=1/2\).
   For every prime \(l\) and left Følner sequence \(F\) of \(H\), put
   \[
     \nu_{\mathbb F_l}(B\bmod l)=\liminf_F\frac{1}{|F|}\dim_{\mathbb F_l}\ker_{\mathbb F_l[F]}(B\bmod l)
   \]
   and
   \[
     \beta_{l,2}(B,Z)=\liminf_F\frac{1}{|F|}\dim_{\mathbb F_l}\Bigl(Z\bigl(K_{\mathbb Z}[F]\bmod l\bigr)\cap\operatorname{im}_{\mathbb F_l}\bigl(B|_F\bmod l\bigr)\Bigr),
   \]
   where \(K_{\mathbb Z}[F]=\ker_{\mathbb Z[F]}(B)\) and \(B|_F\colon\mathbb Z[F]\to\mathbb Z[(S_B\cup S_Z)F]\).
   Then \(\nu_{\mathbb F_l}(B\bmod l)\ge 1/2\) for every prime \(l\), every positive squarefree integer \(L=\prod_{j=1}^k l_j\) defines an injective positive operator \(w_L=B+LZ\in\mathbb Z[H]\) satisfying
   \[
     \mathcal P_H(w_L)=\mathcal P_H(B)+\mathcal P_H(Z)+\frac{1}{2}\sum_{j=1}^k\log l_j, \tag{3}
   \]
   and summing over all primes \(l\) yields
   \[
     \sum_{l\text{ prime}}(\log l)\left[\Bigl(\nu_{\mathbb F_l}(B\bmod l)-\frac{1}{2}\Bigr)+\beta_{l,2}(B,Z)\right]
     \le \mathcal P_H(B)+\mathcal P_H(Z)<\infty. \tag{4}
   \]
   If \(H\) is in addition torsion-free, then \(0\in\sigma_{C_r^*(H)}(B+Z)\).

## Argument

### Unimodular covolume duality

Set \(N=|F|\), \(M=|SF|\), \(k=\operatorname{rk}_{\mathbb Z}K_{\mathbb Z}[F]\), and \(d=N-k\).
When \(d=0\), \(T_F=0\) gives \(\Lambda_F=\Lambda_F^{\mathrm{sat}}=\{0\}\) and \(K_{\mathbb Z}[F]=\mathbb Z[F]\), so every factor in (1) equals \(1\).
Suppose \(d\ge1\).
Because \(\mathbb Z[F]/K_{\mathbb Z}[F]\cong\Lambda_F\subseteq\mathbb Z[SF]\) is torsion-free, \(K_{\mathbb Z}[F]\) is a primitive sublattice of \(\mathbb Z[F]\).
Choose a \(\mathbb Z\)-basis matrix \(U\in M_{N,k}(\mathbb Z)\) of \(K_{\mathbb Z}[F]\) and complete it to a unimodular matrix \(E=[U\ \ W]\in GL_N(\mathbb Z)\) with \(W\in M_{N,d}(\mathbb Z)\).
Let \(P_U=U(U^{\mathsf T}U)^{-1}U^{\mathsf T}\) be the orthogonal projection onto \(\operatorname{im}_{\mathbb R}(U)=\ker_{\mathbb R}(T_F)\) in \(\mathbb R^N\), taking \(P_U=0\) when \(k=0\).
Taking the Schur complement of \(U^{\mathsf T}U\) in \(E^{\mathsf T}E\) gives
\[
  1=\det(E)^2=\det(E^{\mathsf T}E)=\det(U^{\mathsf T}U)\cdot\det\bigl(W^{\mathsf T}(I_N-P_U)W\bigr).
\]
Since \(T_F U=0\), the \(d\) columns of \(T_F W=T_F(I_N-P_U)W\) form a \(\mathbb Z\)-basis of \(\Lambda_F\).
For every \(u,v\in\ell^2(F)\), \(xu\) and \(xv\) are supported inside \(SF\), so \(\langle T_F u,T_F v\rangle_{\ell^2(SF)}=\langle xu,xv\rangle_{\ell^2(H)}=\langle u,P_F x^*x P_F v\rangle_{\ell^2(F)}\) and \(T_F^*T_F=P_F x^*x P_F\) on \(\ell^2(F)\).
On \(\operatorname{im}(I_N-P_U)=\ker_{\mathbb R}(T_F)^\perp\), \(T_F^*T_F\) restricts to a positive-definite endomorphism of determinant \(\det_+(P_F x^*x P_F)\).
Expressing \((I_N-P_U)W\) in an orthonormal basis of \(\ker_{\mathbb R}(T_F)^\perp\) yields a \(d\times d\) matrix \(W_0\) with \(W_0^{\mathsf T}W_0=W^{\mathsf T}(I_N-P_U)W\), whence
\[
  \operatorname{covol}_2(\Lambda_F)^2=\det\bigl(W_0^{\mathsf T}(T_F^*T_F|_{\ker(T_F)^\perp})W_0\bigr)=\det\nolimits_+(P_F x^*x P_F)\cdot\det\bigl(W^{\mathsf T}(I_N-P_U)W\bigr).
\]
Multiplying by \(\operatorname{covol}_2(K_{\mathbb Z}[F])^2=\det(U^{\mathsf T}U)\) and using \(\operatorname{covol}_2(\Lambda_F)=[\Lambda_F^{\mathrm{sat}}:\Lambda_F]\operatorname{covol}_2(\Lambda_F^{\mathrm{sat}})\) proves (1).

### Minkowski covolumes, zero-atom cancellation and L1 diagonal convergence

For part 2, fix an integral basis \(\omega_1,\ldots,\omega_D\) of \(\mathcal O\), enumerate the embeddings \(\sigma_1,\ldots,\sigma_D\colon K\hookrightarrow\mathbb C\), and put \(\Omega=(\sigma_a(\omega_b))_{1\le a,b\le D}\in GL_D(\mathbb C)\), so \(|\det\Omega|^2=|\Delta_K|\) where \(\Delta_K\) is the discriminant of \(K\).
Embed \(K[E_0]\) for any finite \(E_0\subset H\) into \(\bigoplus_{\sigma}\ell^2(E_0)\) by \(\Psi_{E_0}(u)=(\sigma_1(u),\ldots,\sigma_D(u))\), and write \(\operatorname{covol}_{\mathrm{Mink}}(L)\) for the Euclidean covolume of \(\Psi_{E_0}(L)\) in \(\bigoplus_\sigma\ell^2(E_0)\).
Under the \(\mathbb Z\)-basis identification \(\mathcal O[F]\cong\mathbb Z^{D|F|}\), \(K_{\mathcal O}[F]\) is a primitive \(\mathbb Z\)-sublattice of rank \(Dk_F\) where \(k_F=\dim_K\ker_K(T_F)\) and \(d_F=|F|-k_F=\dim_K(K\Lambda_F)\).
Choose a unimodular matrix \(E=[U\ \ W]\in GL_{D|F|}(\mathbb Z)\) whose first \(Dk_F\) columns \(U\) form a \(\mathbb Z\)-basis of \(K_{\mathcal O}[F]\).
In \(\bigoplus_\sigma\ell^2(F)\), the matrix \(\Omega_F=\Omega\otimes I_{|F|}\) maps \(E\) to \([\widetilde U\ \ \widetilde W]=[\Omega_F U\ \ \Omega_F W]\), where \(\widetilde U\) is a \(\mathbb Z\)-basis of \(\Psi_F(K_{\mathcal O}[F])\) spanning \(\ker(A_F)\) over \(\mathbb C\) for \(A_F=\bigoplus_\sigma(x^\sigma|_F)\colon\bigoplus_\sigma\ell^2(F)\to\bigoplus_\sigma\ell^2(SF)\).
Since \(\det(\Omega_F^*\Omega_F)=|\det\Omega|^{2|F|}=|\Delta_K|^{|F|}\), Schur complementation in \((\Omega_F E)^*(\Omega_F E)\) gives
\[
  |\Delta_K|^{|F|}=\det(\widetilde U^*\widetilde U)\cdot\det\bigl(\widetilde W^*(I-P_{\widetilde U})\widetilde W\bigr),
\]
where \(P_{\widetilde U}\) is the orthogonal projection onto \(\ker(A_F)\) in \(\bigoplus_\sigma\ell^2(F)\).
Because \(A_F\widetilde U=0\) and \(A_F\widetilde W\) is a \(\mathbb Z\)-basis of \(\Psi_{SF}(\Lambda_F)\), the same orthogonal restriction to \(\ker(A_F)^\perp\) yields
\[
  \operatorname{covol}_{\mathrm{Mink}}(\Lambda_F^{\mathrm{sat}})^2\cdot\bigl[\Lambda_F^{\mathrm{sat}}:\Lambda_F\bigr]^2\cdot\operatorname{covol}_{\mathrm{Mink}}(K_{\mathcal O}[F])^2
  =|\Delta_K|^{|F|}\prod_{\sigma}\det\nolimits_+\bigl(P_F(x^\sigma)^*x^\sigma P_F\bigr). \tag{5}
\]

Now let \(L\subseteq\mathcal O[E_0]\) be any saturated \(\mathcal O\)-submodule of \(K\)-rank \(m\ge1\), with Steinitz decomposition \(L=\mathcal O v_1\oplus\cdots\oplus\mathcal O v_{m-1}\oplus\mathfrak a v_m\) as in the statement (when \(m=0\), \(\operatorname{covol}_{\mathrm{Mink}}(L)^2=1=|\Delta_K|^0 m_{\mathcal O}(L)^2\)).
Fix a \(\mathbb Z\)-basis \(\alpha_1,\ldots,\alpha_D\) of \(\mathfrak a\); then \(\det(\sigma_a(\alpha_b))^2=\Delta_K\operatorname{N}_{K/\mathbb Q}(\mathfrak a)^2\).
In \(\bigoplus_\sigma\ell^2(E_0)\), changing basis from the \(\mathbb Z\)-basis \(\{\omega_b v_j\}_{1\le j<m,\,1\le b\le D}\cup\{\alpha_b v_m\}_{1\le b\le D}\) of \(\Psi_{E_0}(L)\) to the block-diagonal complex basis \(\bigoplus_\sigma\{\sigma(v_1),\ldots,\sigma(v_m)\}\) multiplies the Gram determinant by \(|\Delta_K|^{-(m-1)}(|\Delta_K|\operatorname{N}_{K/\mathbb Q}(\mathfrak a)^2)^{-1}\), giving
\[
  \operatorname{covol}_{\mathrm{Mink}}(L)^2
  =|\Delta_K|^m\operatorname{N}_{K/\mathbb Q}(\mathfrak a)^2\prod_{\sigma}\det\bigl(V_\sigma^*V_\sigma\bigr)
  =|\Delta_K|^m\operatorname{N}_{K/\mathbb Q}(\mathfrak a)^2\prod_{\sigma}\left(\sum_{I\in\mathcal B(L)}|\sigma(\delta_I)|^2\right),
\]
where \(V_\sigma=[\sigma(v_1)\ \cdots\ \sigma(v_m)]\) and \(\mathcal B(L)=\{I\subseteq E_0:|I|=m,\ \delta_I\ne0\}\).
Note that \(|\mathcal B(L)|=N_{\operatorname{im}V_\sigma}\) is independent of \(\sigma\) because field embeddings preserve nonvanishing of \(K\)-minors.
Applying the generalized Hölder inequality with exponents \(1/D\) across the \(D\) embeddings gives
\[
  \prod_{\sigma}\left(\sum_{I\in\mathcal B(L)}|\sigma(\delta_I)|^2\right)^{1/D}
  \ge\sum_{I\in\mathcal B(L)}\left(\prod_{\sigma}|\sigma(\delta_I)|^2\right)^{1/D}
  =\sum_{I\in\mathcal B(L)}\bigl|\operatorname{N}_{K/\mathbb Q}(\delta_I)\bigr|^{2/D}.
\]
Since \(\operatorname{N}_{K/\mathbb Q}(\mathfrak a)\,|\operatorname{N}_{K/\mathbb Q}(\delta_I)|=\operatorname{N}_{K/\mathbb Q}(\mathfrak a\,\delta_I)\ge m_{\mathcal O}(L)\) for every \(I\in\mathcal B(L)\), raising to the \(D\)-th power yields
\[
  \operatorname{covol}_{\mathrm{Mink}}(L)^2\ge |\Delta_K|^m\,|\mathcal B(L)|^D\,m_{\mathcal O}(L)^2. \tag{6}
\]
Applying (6) to \(L=K_{\mathcal O}[F]\) (\(m=k_F\)) and \(L=\Lambda_F^{\mathrm{sat}}\) (\(m=d_F\)) in (5), the discriminant factor \(|\Delta_K|^{k_F+d_F}=|\Delta_K|^{|F|}\) cancels \(|\Delta_K|^{|F|}\) identically.

Next fix any \(\sigma\colon K\hookrightarrow\mathbb C\) and \(\varepsilon\in(0,1)\).
On \(\ell^2(F)\), \(P_F(x^\sigma)^*x^\sigma P_F\) has \(d_F\) positive eigenvalues and \(k_F=|F|-d_F\) zero eigenvalues, so
\[
  \log\det\nolimits_+\bigl(P_F(x^\sigma)^*x^\sigma P_F\bigr)
  \le\operatorname{Tr}_F\log\bigl(P_F((x^\sigma)^*x^\sigma+\varepsilon I)P_F\bigr)-k_F\log\varepsilon,
\]
where \(\operatorname{Tr}_F\) is the usual trace on \(\ell^2(F)\).
Because \(t\mapsto\log(t+\varepsilon)\) is continuous on \([0,\|x^\sigma\|^2]\), uniform polynomial approximation on \([0,\|x^\sigma\|^2]\) and left Følner invariance \(|S_0 F\triangle F|/|F|\to0\) for every finite \(S_0\subset H\) imply
\[
  \lim_F\frac{1}{|F|}\operatorname{Tr}_F\log\bigl(P_F((x^\sigma)^*x^\sigma+\varepsilon I)P_F\bigr)
  =\tau_H\log\bigl((x^\sigma)^*x^\sigma+\varepsilon I\bigr)
  =(1-r)\log\varepsilon+\int_{(0,\infty)}\log(t+\varepsilon)\,d\mu_{(x^\sigma)^*x^\sigma}(t).
\]
By amenable rank convergence [C1092 (7)](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs), \(\lim_F d_F/|F|=r(x^\sigma)=r\) and hence \(\lim_F k_F/|F|=1-r\).
Subtracting \((k_F/|F|)\log\varepsilon\) cancels \((1-r)\log\varepsilon\) at each fixed \(\varepsilon\in(0,1)\), and letting \(\varepsilon\downarrow0\) by monotone convergence gives
\[
  \limsup_F\frac{1}{|F|}\log\det\nolimits_+\bigl(P_F(x^\sigma)^*x^\sigma P_F\bigr)
  \le\int_{(0,\infty)}\log t\,d\mu_{(x^\sigma)^*x^\sigma}(t)=2\mathcal P_H(x^\sigma). \tag{7}
\]

To bound \(|\mathcal B(K_{\mathcal O}[F])|\) and \(|\mathcal B(\Lambda_F^{\mathrm{sat}})|\) from below, fix one embedding \(\sigma\), write \(\pi_\sigma=\operatorname{lp}(x^\sigma)\) and \(\pi'_\sigma=\operatorname{lp}((x^\sigma)^*)\), let \(Q_F\) be the orthogonal projection onto \(\ker_{\mathbb C}(x^\sigma|_F)\subseteq\ell^2(F)\), and let \(Q'_F\) be the orthogonal projection onto \(\operatorname{im}_{\mathbb C}(x^\sigma|_F)\subseteq\ell^2(SF)\).
By [C1391 (5)](Yin_C_A1391_v1.md#coordinate-bases-of-a-subspace),
\[
  \log|\mathcal B(K_{\mathcal O}[F])|\ge\frac{1}{2}\sum_{g\in F}h\bigl((Q_F)_{g,g}\bigr),
  \qquad
  \log|\mathcal B(\Lambda_F^{\mathrm{sat}})|\ge\frac{1}{2}\sum_{g\in SF}h\bigl((Q'_F)_{g,g}\bigr).
\]
Because \(\ker_{\mathbb C}(x^\sigma|_F)=\ell^2(F)\cap(1-\pi'_\sigma)\ell^2(H)\) and \(\operatorname{im}_{\mathbb C}(x^\sigma|_F)\subseteq\ell^2(SF)\cap\pi_\sigma\ell^2(H)\), we have the positive-operator bounds \(Q_F\le P_F(1-\pi'_\sigma)P_F\) on \(\ell^2(F)\) and \(Q'_F\le P_{SF}\pi_\sigma P_{SF}\) on \(\ell^2(SF)\).
By right-translation invariance of \(1-\pi'_\sigma\) and \(\pi_\sigma\) in \(\mathcal N(H)\), every diagonal entry of \(P_F(1-\pi'_\sigma)P_F\) equals \(\tau_H(1-\pi'_\sigma)=1-r\) and every diagonal entry of \(P_{SF}\pi_\sigma P_{SF}\) equals \(\tau_H(\pi_\sigma)=r\).
Consequently \(0\le(1-r)-(Q_F)_{g,g}\) for all \(g\in F\) with average \(|F|^{-1}\sum_{g\in F}((1-r)-(Q_F)_{g,g})=(1-r)-k_F/|F|\to0\), and \(0\le r-(Q'_F)_{g,g}\) for all \(g\in SF\) with average \(|SF|^{-1}\sum_{g\in SF}(r-(Q'_F)_{g,g})=r-d_F/|SF|\to0\) since \(S\ne\varnothing\) and left Følner invariance give \(|SF|/|F|\to1\).
Uniform continuity of \(h\) on \([0,1]\) turns this \(L^1\) convergence of diagonals into
\[
  \lim_F\frac{1}{|F|}\sum_{g\in F}h\bigl((Q_F)_{g,g}\bigr)=h(1-r)=h(r),
  \qquad
  \lim_F\frac{1}{|F|}\sum_{g\in SF}h\bigl((Q'_F)_{g,g}\bigr)=h(r). \tag{8}
\]
Combining (5), (6), (7), and (8) and dividing by \(2D|F|\) establishes both finiteness of every \(\mathcal P_H(x^\sigma)\) (since \(\tau_H\log^+|x^\sigma|<\infty\)) and inequality (2).

On \(H=\mathbb Z/2\mathbb Z\), \(x=1-s\) satisfies \(|x|=2\cdot\frac{1-s}{2}\), so \(r(x)=1/2\) and \(\mathcal P_H(x)=\frac{1}{2}\log 2=\frac{1}{2}h(1/2)\).
In [C771](Yin_C_A0771_v1.md#the-finite-sum-and-primeness), setting \(f_0=\prod_{i=1}^7(x_i^{-1}-1)^M\prod_{h\ne0}(m_h-1)\) and \(D_0=f_0\sum_{h\ne0}g_h\in\mathbb Z[G]\) omits only the strictly positive factor \(1+2\sum_{i=1}^7 x_i\) from [C771 (7)](Yin_C_A0771_v1.md#the-finite-sum-and-primeness), so \(d_0=\rho(D_0)\) still satisfies \(d_0^2=0\) and \(d_0 d_0^*=7\rho(f_0 f_0^*)\) by [C771 (8)](Yin_C_A0771_v1.md#the-finite-sum-and-primeness); across the eight subtori \(X_k\) (\(k\in H\), each of measure \(1/8\) under \(\tau=\int_X\frac{1}{8}\operatorname{Tr}_8\,d\mu\)), tracial equality of the positive spectral laws of \(d_0^*d_0\) and \(d_0 d_0^*\) gives rank \(1/8\) and \(\mathcal P_\tau(d_0)=\frac{1}{8}\int_{X_0}\log(\sqrt 7|f_0|)\,d\mu_0=\frac{1}{16}\log 7<\frac{1}{16}(\log 8+7\log(8/7))=\frac{1}{2}h(1/8)\) because each nontrivial character \(x_i^{-1}\) and \(m_h\) pushes normalized Haar measure \(\mu_0\) on \(X_0\cong\mathbb T^6\) onto Haar measure on \(\mathbb T\) where \(\int_{\mathbb T}\log|z-1|\,dm(z)=0\).
For \(D_\infty\in\ell^1(G)\) with \(r\ge3\), [C771 (4)](Yin_C_A0771_v1.md#spectral-conclusions-in-both-cases) and the sentence following it give regular rank \(4^{-7}\) and \(\mathcal P_G(D_\infty)<0<\frac{1}{2}h(4^{-7})\), while in [C1135](Yin_C_A1135_v1.md#a-sign-pair-in-a-group-with-no-algebraic-zero-divisors) neither \(\pi\ell^2(H)\) nor \((1-\pi)\ell^2(H)\) contains a nonzero finitely supported vector.

### Orthogonal pencil scaling across all primes

In part 3, let \(\pi_B=\operatorname{lp}(B)\) and \(\pi_Z=\operatorname{lp}(Z)\).
From \(BZ=ZB=0\) and positivity of \(B,Z\), spectral calculus gives \(\pi_B\pi_Z=0\); since \(\tau_H(\pi_B)+\tau_H(\pi_Z)=1/2+1/2=1\) and \(\tau_H\) is faithful on \(\mathcal N(H)\), \(\pi_B+\pi_Z=I\).
Hence for every integer \(L\ge1\), \(w_L=B+LZ\) is the orthogonal direct sum \(B|_{\operatorname{im}\pi_B}\oplus LZ|_{\operatorname{im}\pi_Z}\), which is injective and positive on \(\ell^2(H)\).
Its spectral measure \(\mu_{w_L}\) on \((0,\infty)\) is the sum of \(\mu_B|_{(0,\infty)}\) and the pushforward of \(\mu_Z|_{(0,\infty)}\) under \(u\mapsto Lu\) (of total mass \(\tau_H(\pi_Z)=1/2\)), proving \(\mathcal P_H(w_L)=\mathcal P_H(B)+\mathcal P_H(Z)+\frac{1}{2}\log L\) and hence (3) for \(L=\prod_{j=1}^k l_j\).

Put \(S_0=\operatorname{supp}(B)\cup\operatorname{supp}(Z)\cup\{1\}\), and for each \(F\) let \((w_L)_F\colon\mathbb Z[F]\to\mathbb Z[S_0 F]\) be left multiplication by \(w_L\).
Injectivity of \(w_L\) on \(\ell^2(H)\) forces \((w_L)_F\) to have full column rank \(|F|\), so \(K_{\mathbb Z}[F](w_L)=\{0\}\).
Applying (1) and (7) with \(k_F=0\) together with the prime-power invariant-factor bound [C1391 (3)](Yin_C_A1391_v1.md#integral-denominators) on \(Y=(w_L)_F\) gives
\[
  \mathcal P_H(w_L)\ge\limsup_F\frac{\log m\bigl((w_L)_F\bigr)}{|F|}
  \ge\sum_{l\text{ prime}}(\log l)\,\liminf_F\frac{1}{|F|}\sum_{n\ge1}b_{l,n}\bigl((w_L)_F\bigr), \tag{9}
\]
where \(b_{l,n}(Y)\) is the \(\mathbb F_l\)-dimension of the image modulo \(l\) of \(\ker_{(\mathbb Z/l^n\mathbb Z)[F]}(Y\bmod l^n)\).

Fix one prime divisor \(l=l_j\) of the squarefree integer \(L\), and write \(L=l M_j\) with \(l\nmid M_j\).
At \(n=1\), \((w_L)_F\equiv B|_F\pmod l\), so \(b_{l,1}((w_L)_F)=\dim_{\mathbb F_l}\ker_{\mathbb F_l[F]}(B|_F\bmod l)\).
Because \(\dim_{\mathbb F_l}\ker_{\mathbb F_l[F]}(B|_F\bmod l)\ge\operatorname{rk}_{\mathbb Z}\ker_{\mathbb Z[F]}(B|_F)\) for every \(F\) and \(\lim_F |F|^{-1}\operatorname{rk}_{\mathbb Z}\ker_{\mathbb Z[F]}(B|_F)=1-r(B)=1/2\) by [C1092 (7)](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs), we have \(\nu_{\mathbb F_l}(B\bmod l)\ge 1/2\) for every prime \(l\).
At \(n=2\), write \(K_{\mathbb Z}[F]=\ker_{\mathbb Z[F]}(B)\) and let \(\bar K_l(F)=(K_{\mathbb Z}[F]\bmod l)\subseteq\mathbb F_l[F]\).
Because \(K_{\mathbb Z}[F]\) is a primitive sublattice of \(\mathbb Z[F]\), reduction modulo \(l\) restricts on \(K_{\mathbb Z}[F]\) to a surjection onto \(\bar K_l(F)\) of \(\mathbb F_l\)-dimension \(\operatorname{rk}_{\mathbb Z}K_{\mathbb Z}[F]\), and multiplication by \(M_j\not\equiv0\pmod l\) is an automorphism of \(\mathbb F_l[S_0 F]\).
For any \(\bar v_0\in\bar K_l(F)\) satisfying \(Z\bar v_0\in\operatorname{im}_{\mathbb F_l}(B|_F\bmod l)\), choose a lift \(v_0\in K_{\mathbb Z}[F]\) (so \(Bv_0=0\) in \(\mathbb Z[S_0 F]\)) and choose \(v_1\in\mathbb Z[F]\) such that \(Bv_1+M_j Zv_0\equiv0\pmod l\).
Then
\[
  (B+lM_j Z)(v_0+lv_1)=Bv_0+l(Bv_1+M_j Zv_0)+l^2 M_j Zv_1\equiv0\pmod{l^2},
\]
so \(\bar v_0=(v_0+lv_1)\bmod l\) lies in the image modulo \(l\) of \(\ker_{(\mathbb Z/l^2\mathbb Z)[F]}((w_L)_F\bmod l^2)\).
By rank--nullity on the linear map \(\bar Z_F\colon\bar K_l(F)\to\mathbb F_l[S_0 F]/\operatorname{im}_{\mathbb F_l}(B|_F\bmod l)\), the preimage \(\bar Z_F^{-1}(0)\) has dimension
\[
  \dim_{\mathbb F_l}\bar K_l(F)-\dim_{\mathbb F_l}(Z\bar K_l(F))+\dim_{\mathbb F_l}\bigl(Z\bar K_l(F)\cap\operatorname{im}_{\mathbb F_l}(B|_F\bmod l)\bigr)
  \ge\dim_{\mathbb F_l}\bigl(Z\bar K_l(F)\cap\operatorname{im}_{\mathbb F_l}(B|_F\bmod l)\bigr),
\]
proving \(\liminf_F |F|^{-1}b_{l,2}((w_L)_F)\ge\beta_{l,2}(B,Z)\).
Retaining only the primes \(l\in\{l_1,\ldots,l_k\}\) and orders \(n\in\{1,2\}\) in (9), substituting (3), subtracting \(\frac{1}{2}\sum_{j=1}^k\log l_j\) from both sides, and letting \(\{l_1,\ldots,l_k\}\) exhaust all primes yields (4).

Finally, when \(H\) is torsion-free amenable, if \(B+Z\) were invertible in \(C_r^*(H)\), then \(BZ=ZB=0\) and \(\pi_B+\pi_Z=I\) would make \((B+Z)^{-1}B=\pi_B\) a projection in \(C_r^*(H)\) of trace \(1/2\), contradicting Baum--Connes scalar projection trace integrality on countable torsion-free amenable groups as recorded in [C1098 (1)](Yin_C_A1098_v1.md#projections-and-finite-sets-of-cosets).
Thus \(0\in\sigma_{C_r^*(H)}(B+Z)\).

## Current assessment

[Selected decision](#decision-reviewed-covolume-entropy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:38 |
| status | open |
| reason | Initial formulation in v1 before repairing the C771 subtorus comparison and prose anchors identified in R2134. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Earlier v1 statement](Yin_C_A2165_v1.md#statement) | Initial statement of (1)--(4). |
| argument | [Earlier v1 argument](Yin_C_A2165_v1.md#argument) | Initial proof inspected in R2134. |
| review | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2165-v1-finding) | Independent verification of (1)--(9) and identification of the C771 subtorus wording and C1092 prose-anchor repairs. |

### Decision repaired-v2

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:36 |
| status | open |
| reason | Repaired the C771 (8) eight-subtorus comparison and prose anchors per R2134; awaiting independent verification of the v2 repair. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unimodular covolume duality (1), all-rank binary-entropy and torsion-index lower bound (2) with countermodel separations, and adelic orthogonal-pencil convergence law (3)--(4). |
| argument | [Argument](#argument) | Complete proof via unimodular Schur complements, Steinitz--Hölder Minkowski covolume bound, Følner zero-atom cancellation, L1 projection-diagonal convergence, and squarefree prime-pencil invariant factors. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Equation (7) giving amenable Følner convergence of finite-window ranks to regular von Neumann rank. |
| dependency | [C1391](Yin_C_A1391_v1.md#decision-reviewed-sign-determinants) | Equation (5) bounding the number of coordinate bases of a complex subspace via marginal binary entropies, and equation (3) bounding minor norms via prime-power kernel reductions. |
| dependency | [C771](Yin_C_A0771_v1.md#decision-reviewed-two-models) | Prime-quotient identity (8) across the eight subtori and absolutely summable square-zero series (4) compared against (2). |
| dependency | [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) | Infinite-support half-rank sign example with no nonzero finitely supported vectors in either range or complement. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Equation (1) and Baum--Connes scalar projection trace integrality on \(C_r^*(H)\) of a countable torsion-free amenable group, forcing \(0\in\sigma_{C_r^*(H)}(B+Z)\). |
| support | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2165-v1-finding) | Prior isolated independent review of v1 motivating the line 177 and anchor repairs. |

### Decision reviewed-covolume-entropy

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:16 |
| status | proved |
| reason | Isolated independent gap-repair recheck R2135 verified the repaired C771 (8) eight-subtorus calculation, prose anchors, and all five resolved dependencies, completing whole-argument independent coverage with R2134. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unimodular covolume duality (1), all-rank binary-entropy and torsion-index lower bound (2) with countermodel separations, and adelic orthogonal-pencil convergence law (3)--(4). |
| argument | [Argument](#argument) | Complete proof via unimodular Schur complements, Steinitz--Hölder Minkowski covolume bound, Følner zero-atom cancellation, L1 projection-diagonal convergence, and squarefree prime-pencil invariant factors. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Equation (7) giving amenable Følner convergence of finite-window ranks to regular von Neumann rank. |
| dependency | [C1391](Yin_C_A1391_v1.md#decision-reviewed-sign-determinants) | Equation (5) bounding the number of coordinate bases of a complex subspace via marginal binary entropies, and equation (3) bounding minor norms via prime-power kernel reductions. |
| dependency | [C771](Yin_C_A0771_v1.md#decision-reviewed-two-models) | Prime-quotient identity (8) across the eight subtori and absolutely summable square-zero series (4) compared against (2). |
| dependency | [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) | Infinite-support half-rank sign example with no nonzero finitely supported vectors in either range or complement. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Equation (1) and Baum--Connes scalar projection trace integrality on \(C_r^*(H)\) of a countable torsion-free amenable group, forcing \(0\in\sigma_{C_r^*(H)}(B+Z)\). |
| review | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2165-v2-finding) | Isolated independent whole-argument verification of v2 and all declared dependencies. |
| support | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2165-v1-finding) | Initial isolated independent verification of unchanged proof steps (1)--(9). |
