---
author: Yin
---

# Torsion-free Schur-Hadamard resolvent conductance, bilinear l1 polarization and Hausdorff-Young carry bounds

On the single-parameter gapped integer-Gram pencil \(M(c)=(1+c)T_0 T_0^*+EE^*\in M_m(\mathbb Z[G])\), abstract tracial models with nonunitary generators ([C1894](Yin_C_A1894_v1.md#statement)) and groups with two-torsion ([C1114](Yin_C_A1114_v1.md#statement)) can both exhibit divergent logarithmic tails \(\tau\log D=-\infty\).
In a genuine torsion-free group ring \(\mathbb Z[G]\), the normalized Schur--Hadamard square of the single-step resolvent \(U_c=(I+cD)^{-1}\) defines a symmetric random walk on \(G\) whose isoperimetric conductance is bounded below independently of the group by iterating the symmetric Freiman \(3/2\) product-set inequality, while the resolvent equation polarizes into a suppressed residual in \(\ell^1(G;\mathbb C^{m^2})\).
Independently, at a minimal failure of [C1311](Yin_C_A1311_v1.md#statement)--[C1312](Yin_C_A1312_v1.md#statement), the binomial-product test of [C1323](Yin_C_A1323_v1.md#statement) collapses to a single terminal projected column whose top base-\(M\) digit layer \(2L\) must be erased by integer carries while its cap optimizer obeys noncommutative Hausdorff--Young \(\ell^q(G)\) anti-concentration.

These bounds were established for Yin on 28 December 2026 UTC for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), [S110](../strategies/Yin_S_A0110.md#route), and [S3](../strategies/Yin_S_A0003.md#route), and revised in `v2` following [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2167-v1-finding) to restrict direct `C1323 (2)` carry erasure to the valid single top layer \(2L\).

## Statement

Let \(G\ne\{e\}\) be a torsion-free discrete group with left regular von Neumann algebra \(\mathcal N(G)\), canonical trace \(\tau_G(a)=\langle a\delta_e,\delta_e\rangle\), summed matrix trace \(\mathrm t_G=\operatorname{Tr}\otimes\tau_G\), and group-basis diagonal isometry \(D_0\delta_g=\delta_g\otimes\delta_g\).

1. **Torsion-free Schur--Hadamard resolvent conductance and bilinear \(\ell^1(G)\) polarization.**
   Let \(L=[T_0\ \ E]\in M_{m,m+1}(\mathbb Z[G])\) with \(T_0=\sum_{s\in S_0}A_s\lambda_s\in M_m(\mathbb Z[G])\) (\(S_0\subset G\) finite, \(A_s\in M_m(\mathbb Z)\)) injective on \(\ell^2(G)^m\) and \(0<\lambda I_m\le LL^*\le K I_m\).
   Set \(D=I-E^*(LL^*)^{-1}E\in C_r^*(G)_+\), and for \(c>0\) put
   \[
     M(c)=(1+c)T_0 T_0^*+EE^*\in M_m(\mathbb R[G])_+,\qquad
     U_c=(I+cD)^{-1},\qquad
     \psi(c)=\tau_G(U_c),\qquad
     u_c=U_c\delta_e\in\ell^2(G).
   \]
   Write \(\widetilde\psi(s)=\psi(e^s)\) for \(s\ge0\), and define the scale set \(\mathcal S_{\mathrm{good}}=\{s\ge0:-\widetilde\psi'(s)\le\frac{1}{2}\widetilde\psi(s)\}\).
   * The positive contraction \(D\) is injective on \(\ell^2(G)\), \(U_c=\frac{1}{1+c}(I+cE^*M(c)^{-1}E)\), \(\widetilde\psi\) is smooth and strictly decreasing toward \(0\) with \(\|u_{e^s}\|_2^2=\tau_G(U_{e^s}^2)=\widetilde\psi(s)+\widetilde\psi'(s)\), and in \([0,+\infty]\),
     \[
       -\tau_G\log D\le\int_0^\infty\widetilde\psi(s)\,ds\le-\tau_G\log D+\log 2,\qquad
       \int_{[0,\infty)\setminus\mathcal S_{\mathrm{good}}}\widetilde\psi(s)\,ds\le 2. \tag{1}
     \]
     In particular \(\tau_G\log D=-\infty\) if and only if \(\int_{\mathcal S_{\mathrm{good}}}\widetilde\psi(s)\,ds=+\infty\).
   * For every \(s=\log c\in\mathcal S_{\mathrm{good}}\) with \(\psi(c)\le 1/8\), the symmetric probability measure \(\mu_c(g)=|u_c(g)|^2/\|u_c\|_2^2\) on \(G\) corresponding to \(M_c=\tau_G(U_c^2)^{-1}D_0^*(U_c\otimes U_c)D_0=\sum_{g\in G}\mu_c(g)\lambda_g\) satisfies \(0\le\mu_c(g)\le 2\psi(c)\) for all \(g\in G\), and for every nonempty finite subset \(\Omega\subset G\) of size \(N=|\Omega|\) its conductance satisfies
     \[
       \Phi_{\mu_c}(\Omega)=\frac{1}{N}\sum_{x\in\Omega,\,y\in G\setminus\Omega}\mu_c(x^{-1}y)
       \ge\min\left\{\frac{1}{4},\ \frac{1}{8}\bigl(8 N\psi(c)\bigr)^{-1/\log_2(3/2)}\right\}. \tag{2}
     \]
   * Put \(z_c=M(c)^{-1}E\delta_e\in\ell^2(G)^m\) and \(W_{s_1,s_2}(x)=z_c(s_1 x)\otimes\overline{z_c(s_2 x)}\in\mathbb C^{m^2}\) for \(s_1,s_2\in S_0\) and \(x\in G\), equipped with the Euclidean norm \(\|\cdot\|_2\) on \(\mathbb C^{m^2}\).
     Then \(W_{s_1,s_2}\in\ell^1(G;\mathbb C^{m^2})\) with \(\|W_{s_1,s_1}\|_{\ell^1(G)}=\|z_c\|_{\ell^2(G)^m}^2\ge K^{-1}\bigl(\frac{1+c}{c}\bigr)^2\tau_G\bigl((U_c-(1+c)^{-1}I)^2\bigr)\), while
     \[
       \sum_{x\in G}\left\|\sum_{s_1,s_2\in S_0}(A_{s_1}^*\otimes A_{s_2}^{\mathsf T})W_{s_1,s_2}(x)\right\|_2
       =\|T_0^*z_c\|_{\ell^2(G)^m}^2
       =\tau_G\bigl(D(I-D)(I+cD)^{-2}\bigr)
       \le\frac{-\widetilde\psi'(\log c)}{c}. \tag{3}
     \]

2. **Single-terminal-column top-layer carry erasure and Hausdorff--Young anti-concentration.**
   Let \(b\in(\mathbb Z[G])^k\) and \(B\in M_{k,r}(\mathbb Z[G])\) (\(r\ge0\)), let \(p\) project onto \(\overline{\operatorname{im}B}\subseteq\ell^2(G)^k\), and assume \(y=(I-p)b\) has injective Gram scalar \(T=y^*y\in\mathcal N(G)_+\).
   Write \(F(S)=\tau_G(\mathbf 1_{(0,e^{-S}]}(T))\) for \(S>0\) and \(D(t)=\exp(\tau_G\log(T+t))\) for \(t\ge0\).
   * For every \(2\le q\le\infty\) with conjugate exponent \(p=q/(q-1)\in[1,2]\) and every \(X\in\mathcal N(G)\), the group-basis coefficient vector \(\widehat X=X\delta_e\) satisfies
     \[
       \|\widehat X\|_{\ell^q(G)}\le\|X\|_{L^p(\mathcal N(G))}=\bigl(\tau_G(|X|^p)\bigr)^{1/p}, \tag{4}
     \]
     taking \(\|\widehat X\|_{\ell^\infty(G)}=\sup_{g\in G}|\widehat X(g)|\) at \(q=\infty\).
   * For every \(S>0\), every \(\alpha\in(0,1)\), \(t=e^{-S}\), and \(2<q\le\infty\) (\(p=q/(q-1)\)), the [C1323 (8)](Yin_C_A1323_v1.md#the-penalized-formula) optimizer \(v_t=\sqrt{D(t)}(T+t)^{-1/2}\in\mathcal N(G)_+\) satisfies
     \[
       \frac{\|\widehat v_t\|_{\ell^q(G)}}{\|v_t\|_{L^2(\mathcal N(G))}}
       \le F(\alpha S)^{\frac{1}{2}-\frac{1}{q}}+\frac{e^{\frac{\alpha}{2}S}}{\bigl(\tau_G((T+e^{-S})^{-1})\bigr)^{1/2}}. \tag{5}
     \]
     When \(\tau_G\log T=-\infty\) (which at a [C1311](Yin_C_A1311_v1.md#statement)--[C1312](Yin_C_A1312_v1.md#statement) minimal square failure \(A\in M_k(\mathbb Z[G])\) of zero kernel holds for the single terminal pair \(b=Ae_k\), \(B=[Ae_1\ \cdots\ Ae_{k-1}]\) with \(\int_0^\infty|N_{T^{-1/2}}(s)-N_{A^{-1}}(s)|\,ds\le C\)), we have \(\int_0^\infty e^{-S}\tau_G((T+e^{-S})^{-1})\,dS=+\infty\), so there exists an unbounded sequence of scales \(S_n\to\infty\) along which \(\|\widehat v_{e^{-S_n}}\|_{\ell^q(G)}/\|v_{e^{-S_n}}\|_{L^2(\mathcal N(G))}\to0\) for every \(2<q\le\infty\), while for every prescribed unbounded set \(\mathcal M\subseteq\mathbb Z_{\ge2}\) there exist \(M\in\mathcal M\) with \(M\ge3\), \(L\ge1\), \(\sigma_i\in\{\pm1\}\), \(g_i\in G\setminus\{e\}\), and \(c\in(\mathbb Z[G])^r\) such that \(u=\prod_{i=1}^L(M+\sigma_i g_i)\) and \(x=b\,u^*u+M^{2L-1}Bc\in(\mathbb Z[G])^k\) satisfy \(\|x\|_{\ell^2(G)^k}<\frac{1}{4}M^{2L}\), forcing every balanced base-\(M\) digit (\(|d|\le\lfloor M/2\rfloor\)) of \(x\) in layer \(2L\) and above (\(j\ge 2L\)) to vanish identically across all \(g\in G\) and all \(k\) vector coordinates.

## Argument

### Resolvent scale identity, Freiman conductance and l1 polarization

From \(LL^*=T_0 T_0^*+EE^*\) we have \(M(c)=(1+c)LL^*-cEE^*\ge LL^*\ge\lambda I_m>0\).
Direct multiplication gives
\[
  \bigl((1+c)I-cE^*(LL^*)^{-1}E\bigr)\bigl(I+cE^*M(c)^{-1}E\bigr)
  =(1+c)I+cE^*\bigl((1+c)I-(LL^*)^{-1}M(c)-c(LL^*)^{-1}EE^*\bigr)M(c)^{-1}E
  =(1+c)I,
\]
proving \(U_c=(I+cD)^{-1}=\frac{1}{1+c}(I+cE^*M(c)^{-1}E)\).
Because \(D=I-E^*(LL^*)^{-1}E\) is the \((m+1,m+1)\) block of the orthogonal projection \(P_{\ker L}=I_{m+1}-L^*(LL^*)^{-1}L\), any \(\xi\in\ker D\) satisfies \(\binom{0}{\xi}\in(\ker L)^\perp=\operatorname{im}(L^*)\), so \(T_0^*\eta=0\) and \(E^*\eta=\xi\) for some \(\eta\in\ell^2(G)^m\); since \(T_0\) is square injective on \(\ell^2(G)^m\) and \(\mathrm t_G(\operatorname{lp}(T_0))=\mathrm t_G(\operatorname{rp}(T_0))=m\), \(T_0^*\) is injective, giving \(\eta=0\) and \(\xi=0\).
Thus \(0\le D\le I\) is injective, and dominated convergence gives \(\lim_{c\to\infty}\psi(c)=\tau_G(\mathbf 1_{\{0\}}(D))=0\).

For \(u\in(0,1]\), \(\int_0^\infty(1+e^s u)^{-1}\,ds=\log\frac{1+u}{u}\in[-\log u,-\log u+\log 2]\), and integrating against \(d\mu_D(u)\) by Tonelli's theorem gives the first two inequalities in (1) in \([0,+\infty]\).
Differentiating under the integral sign gives
\[
  \widetilde\psi'(s)=-\int_{(0,1]}\frac{e^s u}{(1+e^s u)^2}\,d\mu_D(u)=-\widetilde\psi(s)+\tau_G(U_{e^s}^2)<0,
\]
so \(\|u_{e^s}\|_2^2=\tau_G(U_{e^s}^2)=\widetilde\psi(s)+\widetilde\psi'(s)\).
On \([0,\infty)\setminus\mathcal S_{\mathrm{good}}\) we have \(\widetilde\psi(s)<-2\widetilde\psi'(s)\), whose integral over \([0,\infty)\) is at most \(2\widetilde\psi(0)\le 2\), completing (1).

Because \(L\in M_{m,m+1}(\mathbb Z[G])\) has real coefficients, \(D\) and \(U_c\) preserve \(\ell^2(G;\mathbb R)\), so \(u_c(g)\in\mathbb R\) and \(D_0^*(U_c\otimes U_c)D_0=\sum_{g\in G}u_c(g)^2\lambda_g=\sum_{g\in G}|u_c(g)|^2\lambda_g\).
Since \(U_c\in\mathcal N(G)_+\) commutes with right translations \(\rho_g\delta_h=\delta_{hg}\), Cauchy--Schwarz gives \(|u_c(g)|=|\langle U_c^{1/2}\delta_e,U_c^{1/2}\rho_g\delta_e\rangle|\le\psi(c)\) for all \(g\in G\), and self-adjointness of \(U_c\) gives \(u_c(g^{-1})=u_c(g)\) and \(\mu_c(g^{-1})=\mu_c(g)\).
For \(s=\log c\in\mathcal S_{\mathrm{good}}\), \(\|u_c\|_2^2\ge\frac{1}{2}\psi(c)\) yields \(\mu_c(g)\le 2\psi(c)\).
Now assume \(\psi(c)\le 1/8\) and fix a finite nonempty \(\Omega\subset G\) of size \(N=|\Omega|\).
For any \(\delta\in(0,1/2]\), define the symmetric set \(S_\delta=\{g\in G:|\Omega g\cap\Omega|>(1-\delta)N\}\), which contains \(e\).
Every \(g\in S_\delta\) satisfies \(|(\Omega g)\triangle\Omega|<2\delta N\), so by the triangle inequality every \(h\in(S_\delta)^r\) (\(r\ge1\)) satisfies \(|\Omega h\cap\Omega|>(1-r\delta)N\).
Let \(m\ge0\) be the largest integer with \(2^m\le(2\delta)^{-1}\); then \(|\Omega h\cap\Omega|>\frac{1}{2}N\) on \((S_\delta)^{2^m}\), and summing over \(h\in(S_\delta)^{2^m}\) gives \(\frac{1}{2}N|(S_\delta)^{2^m}|\le N^2\), so \(|(S_\delta)^{2^m}|\le 2N\).
Because \(G\) is torsion-free and \(S_\delta\) is finite and symmetric, iterating the symmetric Freiman \(3/2\) inequality \(|A^2|\ge\frac{3}{2}|A|\) for \(|A|>1\) proved in [C1646](Yin_C_A1646_v1.md#correlations-of-one-orbit) yields \(|(S_\delta)^{2^m}|\ge(3/2)^m|S_\delta|\) whenever \(|S_\delta|>1\).
Since \(2^{m+1}>(2\delta)^{-1}\), we have \(m>\log_2(1/(4\delta))\) and \((3/2)^m>(4\delta)^{-\log_2(3/2)}\), forcing
\[
  |S_\delta|\le\max\bigl\{1,\ 2N(4\delta)^{\log_2(3/2)}\bigr\}.
\]
If \(8N\psi(c)\le 1\), taking \(\delta=1/2\) gives \(m=0\), \(|S_{1/2}|\le 2N\), \(\mu_c(S_{1/2})\le 4N\psi(c)\le 1/2\), and \(\Phi_{\mu_c}(\Omega)\ge\frac{1}{2}(1-\mu_c(S_{1/2}))\ge 1/4\).
If \(8N\psi(c)>1\), set \(\delta=\frac{1}{4}(8N\psi(c))^{-1/\log_2(3/2)}<1/4\); then \(2N(4\delta)^{\log_2(3/2)}=(4\psi(c))^{-1}\ge 2>1\) (since \(\psi(c)\le 1/8\)), so \(|S_\delta|\le(4\psi(c))^{-1}\), \(\mu_c(S_\delta)\le 2\psi(c)(4\psi(c))^{-1}=1/2\), and every \(g\notin S_\delta\) has \(|\{x\in\Omega:xg\notin\Omega\}|\ge\delta N\), proving \(\Phi_{\mu_c}(\Omega)\ge\delta(1-\mu_c(S_\delta))\ge\delta/2=\frac{1}{8}(8N\psi(c))^{-1/\log_2(3/2)}\) and establishing (2).

For (3), Cauchy--Schwarz on \(z_c\in\ell^2(G)^m\) gives \(\|W_{s_1,s_2}\|_{\ell^1(G)}\le\|z_c\|_2^2\) with equality at \(s_1=s_2\).
Since \(E^*z_c=E^*M(c)^{-1}E\delta_e=\frac{1+c}{c}(U_c-(1+c)^{-1}I)\delta_e\) and \(EE^*\le LL^*\le K I_m\), we have \(\|z_c\|_2^2\ge K^{-1}\|E^*z_c\|_2^2=K^{-1}(\frac{1+c}{c})^2\tau_G((U_c-(1+c)^{-1}I)^2)\).
Using \((1+c)\|T_0^*z_c\|_2^2+\|E^*z_c\|_2^2=\langle M(c)z_c,z_c\rangle=\langle\delta_e,E^*z_c\rangle\) and substituting \(E^*z_c=\frac{1+c}{c}(U_c-(1+c)^{-1}I)\delta_e\) gives
\[
  \|T_0^*z_c\|_2^2=\frac{(c+2)\tau_G(U_c)-(1+c)\tau_G(U_c^2)-1}{c^2}.
\]
Writing \(1-\tau_G(U_c)=\tau_G(cD(I+cD)^{-1})=\tau_G(cD(I+cD)^{-2})+\tau_G(c^2 D^2(I+cD)^{-2})\) and \(\tau_G(U_c)-\tau_G(U_c^2)=\tau_G(cD(I+cD)^{-2})=-\widetilde\psi'(\log c)\) simplifies the numerator to \(c\,\tau_G(cD(I-D)(I+cD)^{-2})\), proving \(\|T_0^*z_c\|_2^2=\tau_G(D(I-D)(I+cD)^{-2})\le -\widetilde\psi'(\log c)/c\).
Finally, because \((\lambda_s^*f)(x)=f(sx)\) and \(A_{s_2}\in M_m(\mathbb Z)\) satisfies \(\overline{A_{s_2}^*}=A_{s_2}^{\mathsf T}\), at every \(x\in G\) we have \((T_0^*z_c)(x)\otimes\overline{(T_0^*z_c)(x)}=\sum_{s_1,s_2\in S_0}(A_{s_1}^*\otimes A_{s_2}^{\mathsf T})W_{s_1,s_2}(x)\), whose Euclidean norm on \(\mathbb C^{m^2}\) equals \(\|(T_0^*z_c)(x)\|_{\mathbb C^m}^2\); summing over \(x\in G\) proves (3).

### Noncommutative Hausdorff-Young interpolation and top-layer base-M carry erasure

We establish (4) directly by complex interpolation via Hadamard's three-lines theorem.
At \(p=2,q=2\), \(\|\widehat X\|_{\ell^2(G)}=\|X\|_{L^2(\mathcal N(G))}\) by Parseval; at \(p=1,q=\infty\), polar decomposition \(X=U|X|\) in \(\mathcal N(G)\) gives \(|\widehat X(g)|=|\tau_G(\lambda_g^*U|X|^{1/2}|X|^{1/2})|\le\|\lambda_g^*U|X|^{1/2}\|_{L^2(\mathcal N(G))}\||X|^{1/2}\|_{L^2(\mathcal N(G))}\le\tau_G(|X|)=\|X\|_{L^1(\mathcal N(G))}\).
Assume \(1<p<2\) and set \(\theta=\frac{2}{p}-1\in(0,1)\).
Fix any finitely supported \(\phi\in\ell^p(G)\) with \(\|\phi\|_{\ell^p(G)}=1\), write \(\phi_g=\omega_g|\phi_g|\) (\(|\omega_g|=1\)), put \(A_\varepsilon=|X|+\varepsilon I\in\mathcal N(G)_+^\times\) for \(\varepsilon>0\), and consider the bounded entire function
\[
  F_\varepsilon(z)=\sum_{g\in\operatorname{supp}\phi}\overline{\omega_g}\,|\phi_g|^{p(\frac{1+z}{2})}\,\bigl\langle U A_\varepsilon^{p(\frac{1+z}{2})}\delta_e,\delta_g\bigr\rangle.
\]
On \(\operatorname{Re}z=0\) (\(z=it\), \(t\in\mathbb R\)), \(V_t=A_\varepsilon^{ipt/2}\in\mathcal N(G)\) is unitary, so Cauchy--Schwarz in \(\ell^2(G)\) gives
\[
  |F_\varepsilon(it)|\le\left(\sum_g|\phi_g|^p\right)^{1/2}\bigl\|U A_\varepsilon^{p/2}V_t\delta_e\bigr\|_{\ell^2(G)}\le\bigl(\tau_G(A_\varepsilon^p)\bigr)^{1/2}.
\]
On \(\operatorname{Re}z=1\) (\(z=1+it\), \(t\in\mathbb R\)), \(W_t=A_\varepsilon^{ipt/4}\in\mathcal N(G)\) is unitary, so for each \(g\in G\), \(|\langle U A_\varepsilon^{p+ipt/2}\delta_e,\delta_g\rangle|=|\tau_G(\lambda_g^*U A_\varepsilon^{p/2}W_t A_\varepsilon^{p/2}W_t)|\le\tau_G(A_\varepsilon^p)\), and summing against \(\sum_g|\phi_g|^p=1\) gives \(|F_\varepsilon(1+it)|\le\tau_G(A_\varepsilon^p)\).
By Hadamard's three-lines theorem at \(z=\theta\) (where \(p\frac{1+\theta}{2}=1\)), \(|F_\varepsilon(\theta)|\le(\tau_G(A_\varepsilon^p))^{\frac{1-\theta}{2}+\theta}=(\tau_G(A_\varepsilon^p))^{1/p}\); letting \(\varepsilon\downarrow0\) and taking the supremum over \(\phi\) proves (4).

For \(v_t=\sqrt{D(t)}(T+t)^{-1/2}\) at \(t=e^{-S}\), canceling \(\sqrt{D(t)}\) between numerator and denominator of \(\|v_t\|_{L^p(\mathcal N(G))}/\|v_t\|_{L^2(\mathcal N(G))}\) leaves \(\bigl(\tau_G((T+e^{-S})^{-p/2})\bigr)^{1/p}/\bigl(\tau_G((T+e^{-S})^{-1})\bigr)^{1/2}\).
Splitting the spectral integral of \((u+e^{-S})^{-p/2}\) at \(e^{-\alpha S}\), Hölder's inequality with exponents \(\frac{2}{2-p}\) and \(\frac{2}{p}\) on \((0,e^{-\alpha S}]\) bounds the lower piece by \(F(\alpha S)^{1-\frac{p}{2}}\bigl(\tau_G((T+e^{-S})^{-1})\bigr)^{p/2}\), while on \((e^{-\alpha S},\infty)\) the integrand is at most \(e^{\frac{p\alpha}{2}S}\).
Using \((a+b)^{1/p}\le a^{1/p}+b^{1/p}\) (\(1\le p<2\)), \(1/p-1/2=1/2-1/q\), and (4) yields (5).

At any [C1311](Yin_C_A1311_v1.md#statement) minimal square failure \(A\in M_k(\mathbb Z[G])\) of zero kernel, the QR factorization of [C1322](Yin_C_A1322_v1.md#statement) identifies \((y_k^*y_k)^{-1}=e_k^*(A^*A)^{-1}e_k=(e_k^*A^{-1})(e_k^*A^{-1})^*\), and [C1312 (1)](Yin_C_A1312_v1.md#statement) bounds \(\int_0^\infty|N_{T^{-1/2}}(s)-N_{A^{-1}}(s)|\,ds\le C\), forcing \(\tau_G\log T=-\infty\) whenever \(\mathcal P_G(A)=-\infty\).
When \(\tau_G\log T=-\infty\), differentiating \(\log D(t)=\tau_G\log(T+t)\) gives \((\log D(t))'=\tau_G((T+t)^{-1})\), so \(\int_0^\infty e^{-S}\tau_G((T+e^{-S})^{-1})\,dS=\int_0^1(\log D(t))'\,dt=\log D(1)-\lim_{t\downarrow0}\log D(t)=+\infty\).
Hence there exist arbitrarily large scales \(S_n\to\infty\) with \(\tau_G((T+e^{-S_n})^{-1})\ge S_n^{-2}e^{S_n}\); taking \(\alpha=1/2\) in (5) gives \(F(S_n/2)^{\frac{1}{2}-\frac{1}{q}}+S_n e^{-S_n/4}\to0\) because \(\ker T=\{0\}\) implies \(\lim_{S\to\infty}F(S/2)=0\).
Finally, because \(D(0)=0\), applying [C1323 (2)--(3)](Yin_C_A1323_v1.md#the-two-determinant-questions) at fixed accuracy \(\varepsilon=1/4\) yields \(M\in\mathcal M\) with \(M\ge 3\) and \(x=b\,u^*u+M^{2L-1}Bc\in(\mathbb Z[G])^k\) satisfying \(M^{-2L}\|x\|_{\ell^2(G)^k}<\frac{1}{4}\), so every integer coordinate \(x_{g,a}\) satisfies \(|x_{g,a}|<\frac{1}{4}M^{2L}\).
Expand each integer \(x_{g,a}\) in balanced base-\(M\) digits \(x_{g,a}=\sum_{j\ge0}d_{g,a}^{(j)}M^j\) with \(d_{g,a}^{(j)}\in\mathbb Z\) and \(|d_{g,a}^{(j)}|\le\lfloor M/2\rfloor\) (choosing \(d_{g,a}^{(j)}\in(-\frac{M}{2},\frac{M}{2}]\cap\mathbb Z\) when \(M\) is even).
If \(j_*\ge 2L\) were the highest index with \(d_{g,a}^{(j_*)}\ne0\), then since \(M\ge 3\) implies \(\frac{M}{2(M-1)}\le\frac{3}{4}\), we would have
\[
  |x_{g,a}|\ge M^{j_*}-\sum_{j=0}^{j_*-1}\frac{M}{2}M^j\ge M^{j_*}-\frac{3}{4}(M^{j_*}-1)>\frac{1}{4}M^{j_*}\ge\frac{1}{4}M^{2L},
\]
a contradiction; thus \(d_{g,a}^{(j)}=0\) for all \(j\ge 2L\) across every \(g\in G\) and every coordinate \(1\le a\le k\).

## Current assessment

[Selected decision](#decision-reviewed-resolvent-conductance)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:38 |
| status | open |
| reason | Initial formulation in v1 before restricting C1323 (2) carry erasure to the quantifier-valid top layer 2L and removing the unverified Kunze attribution per R2134. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Earlier v1 statement](Yin_C_A2167_v1.md#statement) | Initial statement of Parts 1 and 2. |
| argument | [Earlier v1 argument](Yin_C_A2167_v1.md#argument) | Initial proof inspected in R2134. |
| review | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2167-v1-finding) | Independent review verifying Part 1 and (4)--(5) while refuting the \(r_0\ge 2\) carry-erasure clause. |

### Decision repaired-v2

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:36 |
| status | open |
| reason | Repaired Part 2 carry erasure to the M-independent threshold \(\lVert x\rVert_2<\frac{1}{4}M^{2L}\) erasing layer 2L and above and removed the unverified external attribution per R2134; awaiting independent verification of v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Good-scale log-resolvent bounds (1), torsion-free Freiman conductance (2), bilinear l1 residual identity (3), noncommutative Hausdorff-Young interpolation (4), and terminal top-layer carry-erasure anti-concentration (5). |
| argument | [Argument](#argument) | Complete proof via projection block algebra, iterated C1646 symmetric 3/2 product growth, rank-one tensor polarization, Hadamard three-lines interpolation, and C1312/C1322/C1323 terminal binomial trials at fixed accuracy 1/4. |
| dependency | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Torsion-free symmetric Freiman 3/2 product-set inequality for finite symmetric subsets of size greater than one. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Minimal square failure reduction for omitted-zero logarithmic potential divergence on torsion-free groups. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Equation (1) concentrating the divergent singular tail of the inverse of a minimal square failure onto each single inverse row up to O(1) error. |
| dependency | [C1322](Yin_C_A1322_v1.md#decision-reviewed-single-column) | Terminal projected-column identity identifying \((y_k^*y_k)^{-1}\) with the squared inverse-row norm \(e_k^*(A^*A)^{-1}e_k\). |
| dependency | [C1323](Yin_C_A1323_v1.md#decision-reviewed-binomial-products) | Equations (1)--(3) and (8) giving the cap optimizer \(v_t\) and realization of normalized residual below 1/4 with arbitrarily large \(M\) in any unbounded integer set. |
| support | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2167-v1-finding) | Prior isolated independent review of v1 motivating the top-layer quantifier repair. |

### Decision reviewed-resolvent-conductance

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:16 |
| status | proved |
| reason | Isolated independent gap-repair recheck R2135 verified extended-real (1), fixed-accuracy 1/4 top-layer 2L carry erasure, and all five resolved dependencies, completing whole-argument independent mathematical coverage with R2134 (with pending Kun58 historical attribution tracked separately in maintenance.md). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Good-scale log-resolvent bounds (1), torsion-free Freiman conductance (2), bilinear l1 residual identity (3), noncommutative Hausdorff-Young interpolation (4), and terminal top-layer carry-erasure anti-concentration (5). |
| argument | [Argument](#argument) | Complete proof via projection block algebra, iterated C1646 symmetric 3/2 product growth, rank-one tensor polarization, Hadamard three-lines interpolation, and C1312/C1322/C1323 terminal binomial trials at fixed accuracy 1/4. |
| dependency | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Torsion-free symmetric Freiman 3/2 product-set inequality for finite symmetric subsets of size greater than one. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Minimal square failure reduction for omitted-zero logarithmic potential divergence on torsion-free groups. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Equation (1) concentrating the divergent singular tail of the inverse of a minimal square failure onto each single inverse row up to O(1) error. |
| dependency | [C1322](Yin_C_A1322_v1.md#decision-reviewed-single-column) | Terminal projected-column identity identifying \((y_k^*y_k)^{-1}\) with the squared inverse-row norm \(e_k^*(A^*A)^{-1}e_k\). |
| dependency | [C1323](Yin_C_A1323_v1.md#decision-reviewed-binomial-products) | Equations (1)--(3) and (8) giving the cap optimizer \(v_t\) and realization of normalized residual below 1/4 with arbitrarily large \(M\) in any unbounded integer set. |
| review | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2167-v2-finding) | Isolated independent whole-argument verification of v2 and all declared dependencies. |
| support | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2167-v1-finding) | Initial isolated independent verification of unchanged proof steps. |
