---
author: Yin
---

# Hopf-defect abelian-support criteria, central-extension Sylvester rank reductions and two-pole integral pencil gaplessness

Probing the three structural bridges of [C2166 v2](Yin_C_A2166_v2.md#statement) sharpens each reduction to an exact algebraic dichotomy.
In the Hopf-square three-web \((G_1,G_2,G_\Delta)\subseteq G\times G\), vanishing of the two-projection defect \(\Omega_1(p)=\Delta(p)\iota_1(p)\Delta(1-p)\) on a torsion-free group occurs if and only if the Fourier support of \(p\) generates an abelian subgroup (whereas torsion allows \(\Omega(p)=\Delta(p)\iota_1(p)\iota_2(1-p)\Delta(1-p)=0\ne\Omega_1(p)\) on \(S_3\), non-abelian projections on the torsion-free Klein bottle group satisfy \(\Omega(p)\ne0\), and direct \((\mathrm{id}\otimes\tau_G)\)-projection of [C2166 v2 (1)](Yin_C_A2166_v2.md#statement) recovers the base finite-rank span equation).
In the opposite-center fiber square \(\widehat C_h=\iota_2(C_h)\rtimes_{\mathrm{Ad}}\delta_p(H_p)\), \(\iota_2(C_h)\) normalizes \(\delta_p(D_{H_p})\) only when \(H_p\) is abelian, while on the hyperbolic central extensions of [C756](Yin_C_A0756_v1.md#statement) and [C765](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) exact Sylvester elimination reduces \(r_A(t)\) across \(t\in(0,1)\) to the smaller \(M\times M\) reverse factor \(\widetilde V_0(z)\widetilde U_0(z)-(1-z)I_M\) and admits everywhere-constant-rank-\(N\) mod-\(p\) lifts.
Finally, on the fixed two-generator degree-\(0'\) perfect group \(\widetilde P=V(H_*)\) of [C561](Yin_C_A0561_v1.md#statement), [C2166 v2 Part 3](Yin_C_A2166_v2.md#statement) upgrades unconditionally to an **integral** two-pole pencil \(B_0-\mu E_{j+1,j+1}\in M_{j+1}(\mathbb Z[\widetilde P])\) at poles \(\{0,q\}\) whose pivot bounded invertibility is equivalent to \(C_r^*\)-membership with exponential word-length decay (impossible on every torsion-free amenable group) and whose [C2131](Yin_C_A2131_v1.md#statement) closed-walk holonomy diverges logarithmically at both poles.

These results were obtained for Yin on 28 December 2026 UTC for [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract), and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S99](../strategies/Yin_S_A0099.md#route), [S48](../strategies/Yin_S_A0048.md#route), [S13](../strategies/Yin_S_A0013.md#route), and [S112](../strategies/Yin_S_A0112.md#route), and revised in `v2` following [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2172-v1-finding).

## Statement

Retain the left regular von Neumann algebra \((\mathcal N(G),\tau_G)\), affiliated ring \(L^0(\mathcal N(G))\), closures \(D_G\subseteq R_G\), and inclusions \(\iota_1,\iota_2,\Delta\colon L^0(\mathcal N(G))\hookrightarrow L^0(\mathcal N(G\times G))\) of [C2166 v2](Yin_C_A2166_v2.md#statement).

1. **Hopf-defect abelian-support theorem, Klein-bottle / \(S_3\) separations, and trace-slice collapse.**
   Let \(G\) be a countable group, and let \(p=p^*=p^2=\sum_{g\in G}p_g\lambda_g\in\mathcal N(G)\) satisfy \(0<\tau_G(p)<1\) with Fourier-support subgroup \(H_p=\langle g\in G:p_g\ne0\rangle\le G\).
   Set \(\Omega_1(p)=\Delta(p)\iota_1(p)\Delta(1-p)\), \(\Omega(p)=\Delta(p)\iota_1(p)\iota_2(1-p)\Delta(1-p)\), and \(\Omega_+(p)=\Delta(p)\iota_1(p)\iota_2(p)\Delta(1-p)\), so \(\Omega_1(p)=\Omega_+(p)+\Omega(p)\).
   * One has \(\Omega_1(p)=0\iff[\Delta(p),\iota_1(p)]=0\iff\) every element of \(H_p\) has finite \(H_p\)-conjugacy class and \(p\in Z(\mathcal N(H_p))\); when \(G\) is **torsion-free**,
     \[
       \Omega_1(p)=0\iff[\Delta(p),\iota_1(p)]=0\iff H_p\text{ is abelian.} \tag{1}
     \]
     In particular, if \(G\) is torsion-free and \(p\in R_G\) (\(0<\tau_G(p)<1\)), then \(\Omega_1(p)\ne0\) holds whenever either \(R_G\cap L^0(\mathcal N(A))=D_A\) for every abelian \(A\le G\) (including every torsion-free group in class \(\mathcal A\) of [C417 (3)](Yin_C_A0417_v1.md#conclusions)) or the determinant-tail hypothesis \(\liminf_{j\to\infty}j\,b_B(2^{-j})=0\) of [C694 (8)](Yin_C_A0694_v1.md#statement) holds across finitely generated torsion-free groups.
   * On \(G=S_3\), the projection \(p=e_{\langle(12)\rangle}-e_{S_3}\in\mathbb C[S_3]\) (\(\tau_{S_3}(p)=1/3\), \(H_p=S_3\)) satisfies \(\Omega(p)=0\) while \(\Omega_1(p)\ne0\); conversely, on the torsion-free Klein bottle group \(H=\langle a,t\mid tat^{-1}=a^{-1}\rangle\), there exists a self-adjoint projection \(p\in\mathcal N(H)\) of trace \(1/4\) with \(H_p=H\) and \(\Omega(p)\ne0\).
   * For \(p\in R_G\) in [C2166 v2 (1)](Yin_C_A2166_v2.md#statement) and bounded clearing units \(b,c\in\mathcal N(G)\cap L^0(\mathcal N(G))^\times\) with \(bp\tilde v\in\mathcal N(G)^{1\times N}\) and \(w_0(1-p)c\in\mathcal N(G)^{M-1}\), applying \(\mathrm{id}\otimes\tau_G\) to \(\iota_1(b)\iota_1(p)\Delta(1-p)\Delta(c)\) yields \(bp\cdot\tau_G((1-p)c)=\sum_{s\in S}\bigl((bp\tilde v A_s)\tau_G(\lambda_s w_0(1-p)c)-(bp\tilde v A_s s)\tau_G(w_0(1-p)c)\bigr)\).

2. **Semidirect structure of \(\widehat C_h\) and Sylvester rank reduction on central extensions.**
   Let \(1\to\langle z\rangle\to C_h\to H_p\to 1\) and \(\widehat C_h=(C_h\times C_h)/\langle(z,z)\rangle\) be as in [C2166 v2 Part 2](Yin_C_A2166_v2.md#statement).
   * The group \(\widehat C_h\) decomposes as \(\widehat C_h=\iota_2(C_h)\rtimes_{\mathrm{Ad}}\delta_p(H_p)\) with \(\iota_2(s(h))\delta_p(g)\iota_2(s(h))^{-1}=\delta_p(g)\iota_2(s(g)^{-1}s(h)s(g)s(h)^{-1})\).
     When \(H_p\) is abelian (in particular for \(C_h=H_3(\mathbb Z)\) over \(H_p=\mathbb Z^2\)), \(\iota_2(s(h))^{-1}\) normalizes \(\delta_p(D_{H_p})\) in every fiber \(t\in[0,1)\), and every finite-support matrix \(A\in M_n(\mathbb C[H_3(\mathbb Z)])\) has integer fiber rank \(\operatorname{rk}_t(A_t)\in\mathbb Z\) at every rational parameter \(t\in\mathbb Q\cap[0,1)\); when \(H_p\) is non-abelian, \(\iota_2(C_h)\) does not normalize \(\delta_p(\mathbb C[H_p])\) or \(\delta_p(D_{H_p})\).
   * Suppose \((1-z)I_N\equiv U_0 V_0\pmod p\) over \(\mathbb F_p[C_h]\) (\(1\le M<N\), \(U_0\in M_{N,M}(\mathbb F_p[C_h])\), \(V_0\in M_{M,N}(\mathbb F_p[C_h])\)) as in [C756](Yin_C_A0756_v1.md#statement) or [C765](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression), and let \(\widetilde U_0\in M_{N,M}(\mathbb Z[C_h])\) and \(\widetilde V_0\in M_{M,N}(\mathbb Z[C_h])\) be any integral lifts with \(A(z)=(1-z)I_N-\widetilde U_0(z)\widetilde V_0(z)\in pM_N(\mathbb Z[C_h])\), writing \(\|X\|_{\ell^1}=\sum_{i,j}\|X_{ij}\|_{\ell^1(C_h)}\).
     Then \(\operatorname{rk}_0(A_0)\le M\), and for **every** \(t\in(0,1)\),
     \[
       \operatorname{rk}_t(A_t)=(N-M)+\operatorname{rk}_t\Bigl((\widetilde V_0)_t(\widetilde U_0)_t-(1-e^{2\pi i t})I_M\Bigr)\in[N-M,\,N]. \tag{2}
     \]
     Moreover, with \(J_0=\binom{I_M}{0_{N-M,M}}\in M_{N,M}(\mathbb Z)\), for every integer \(c>p^{-1}(\|\widetilde U_0\|_{\ell^1}+\|\widetilde V_0\|_{\ell^1}+3)\) the integral lifts \(\widetilde U_c=\widetilde U_0+cp J_0\) and \(\widetilde V_c=\widetilde V_0+cp J_0^*\) satisfy \((1-z)I_N\equiv\widetilde U_c\widetilde V_c\pmod p\) while \(A_c(z)=(1-z)I_N-\widetilde U_c\widetilde V_c\) has constant rank \(\operatorname{rk}_t((A_c)_t)=N\) across **all** \(t\in(0,1)\) and \(\operatorname{rk}_0((A_c)_0)=M\).

3. **Unconditional integral two-pole pencil on \(\widetilde P\), \(C_r^*\)-invertibility equivalence, and `C2131` holonomy blow-up.**
   * Let \(H_*\) be the fixed two-generator torsion-free group of word-problem degree \(0'\) from [C414](Yin_C_A0414_v1.md#statement) and \(\widetilde P=V(H_*)\) its fixed two-generator torsion-free perfect overgroup from [C561](Yin_C_A0561_v1.md#statement).
     Then complex strong Atiyah fails on the class of torsion-free groups if and only if there exist a self-adjoint projection \(p_e\in\mathcal N(\widetilde P)\cap D_{\mathbb Q}(\widetilde P)\) of exact trace \(\tau_{\widetilde P}(p_e)=1/2\), integers \(j\ge1\) and \(q\ge1\), and an **integral** block matrix \(B_0=\begin{pmatrix}A_0&\tilde b_0\\ \tilde c_0&\tilde d_0\end{pmatrix}\in M_{j+1}(\mathbb Z[\widetilde P])\) with \(A_0\in M_j(\mathbb Z[\widetilde P])\cap M_j(L^0(\mathcal N(\widetilde P)))^\times\) and \(\tilde d_0-\tilde c_0 A_0^{-1}\tilde b_0=q p_e\), such that \(B(\mu)=B_0-\mu E_{j+1,j+1}\) satisfies \(\dim_{\widetilde P}\ker B(0)=\dim_{\widetilde P}\ker B(q)=1/2\), \(\dim_{\widetilde P}\ker B(\mu)=0\) for all \(\mu\in\mathbb C\setminus\{0,q\}\), and \(e_{j+1}^*B(\mu)^{-1}e_{j+1}=\frac{p_e}{q-\mu}-\frac{1-p_e}{\mu}\).
   * For any countable torsion-free group \(G\), any projection \(h=h^*=h^2\in\mathcal N(G)\cap D_G\) of trace \(\theta=\tau_G(h)\in(0,1)\), and any realization \(B_0=\begin{pmatrix}A_0&\tilde b_0\\ \tilde c_0&\tilde d_0\end{pmatrix}\in M_{j+1}(\mathbb C[G])\) with \(A_0\in M_j(\mathbb C[G])\cap M_j(L^0(\mathcal N(G)))^\times\), \(\tilde d_0-\tilde c_0 A_0^{-1}\tilde b_0=qh\) (\(q>0\)), and \(B(\mu)=B_0-\mu E_{j+1,j+1}\), the following are equivalent:
     `(i)` \(0\notin\sigma(A_0^*A_0)\);
     `(ii)` \(A_0^{-1}\in M_j(C_r^*(G))\);
     `(iii)` \(B(\mu_0)^{-1}\in M_{j+1}(\mathcal N(G))\) for at least one \(\mu_0\in\mathbb C\setminus\{0,q\}\);
     `(iv)` \(B(\mu)^{-1}\in M_{j+1}(C_r^*(G))\) for every \(\mu\in\mathbb C\setminus\{0,q\}\) and \(h\in C_r^*(G)\) with exponential word-length decay \(\sum_{g\in G_0}e^{2\eta|g|_{G_0}}|h_g|^2<\infty\) (\(\eta>0\)) on the finitely generated support subgroup \(G_0\le G\) of \(B_0\).
     Whenever `(i)` holds, for every free group \(F\) of at most countable rank with epimorphism \(\pi\colon F\twoheadrightarrow G\) and every collected-term lift \(\widehat B_0\in M_{j+1}(\mathbb C[F])\) of \(B_0\) lifting any \(1_G\)-term in \((B_0)_{j+1,j+1}\) to \(1_F\) (so \(\widehat B(\mu)=\widehat B_0-\mu E_{j+1,j+1}\in M_{j+1}(\mathbb C[F])\) is a collected-term lift of \(B(\mu)\) for every \(\mu\in\mathbb C\)), the variational errors \(\eta_G,\eta_F\) of [C2131 (2)--(5)](Yin_C_A2131_v1.md#kernel-and-logarithm) satisfy
     \[
       \int_{\mathbb R}\eta_G\bigl(B(\mu);s\bigr)\,ds-\int_{\mathbb R}\eta_F\bigl(\widehat B(\mu);s\bigr)\,ds
       =\mathcal P_F\bigl(\widehat B(\mu)\bigr)-\mathcal P_G(A_0)+(1-\theta)\log\frac{1}{|\mu|}+\theta\log\frac{1}{|q-\mu|}\qquad(\mu\in\mathbb C\setminus\{0,q\}). \tag{3}
     \]
     On every countable torsion-free group \(G\) whose reduced \(C^*\)-algebra \(C_r^*(G)\) has no projections of trace in \((0,1)\) (in particular, every countable torsion-free amenable group), `(i)`--`(iv)` are impossible, so \(0\in\sigma(A_0^*A_0)\) and \(0\in\sigma(B(\mu)^*B(\mu))\) for every \(\mu\in\mathbb C\setminus\{0,q\}\).

## Argument

### Hopf-defect commutators, torsion vs Klein-bottle examples, and trace slicing

For self-adjoint projections \(Q,E\), \(QE(1-Q)=0\iff QE=QEQ\iff EQ=(QE)^*=QE\iff [Q,E]=0\).
Expanding \(\Delta(p)\iota_1(p)=\sum_{u,v\in G}p_v p_{v^{-1}u}\lambda_{(u,v)}\) and \(\iota_1(p)\Delta(p)=\sum_{u,v\in G}p_{uv^{-1}}p_v\lambda_{(u,v)}\) shows \([\Delta(p),\iota_1(p)]=0\) if and only if \(p_{v^{-1}wv}=p_w\) for all \(v\in\operatorname{supp}(\widehat p)\) and \(w\in G\); because \(\operatorname{supp}(\widehat p)\) is symmetric (\(p_{v^{-1}}=\overline{p_v}\)) and generates \(H_p\), this is equivalent to \(p\in Z(\mathcal N(H_p))\), which forces \(|w^{H_p}||p_w|^2\le\|p\|_2^2<\infty\) for every \(w\in\operatorname{supp}(\widehat p)\) and hence finite \(H_p\)-conjugacy classes on all of \(H_p\).
When \(G\) is torsion-free, for any \(x,y\in H_p\) the subgroup \(K=\langle x,y\rangle\le H_p\) has finite central index \(d=[K:Z(K)]\le[K:K\cap C_{H_p}(x)][K:K\cap C_{H_p}(y)]<\infty\).
Choosing coset representatives \(t_1,\ldots,t_d\) of \(Z(K)\) in \(K\), the transfer homomorphism \(\tau_{\mathrm{tr}}\colon K\to Z(K)\) sending \(g\mapsto\prod_{i=1}^d t_i g t_{\pi_g(i)}^{-1}\) (evaluated in the abelian group \(Z(K)\)) decomposes over each cycle of length \(\ell\) of \(\pi_g\) as \(t_i g^\ell t_i^{-1}=g^\ell\) because \(g^\ell\in t_i^{-1}Z(K)t_i=Z(K)\), whence \(\tau_{\mathrm{tr}}(g)=g^d\) for every \(g\in K\).
Commutativity of \(Z(K)\) therefore gives \([x,y]^d=\tau_{\mathrm{tr}}([x,y])=1\), and torsion-freeness of \(K\) forces \([x,y]=1\).
Thus \(H_p\) is abelian, proving (1).
If \(p\in R_G\) (\(0<\tau_G(p)<1\)) had \(\Omega_1(p)=0\), then \(p\in R_G\cap\mathcal N(H_p)\subseteq R_G\cap L^0(\mathcal N(H_p))\) with \(H_p\) torsion-free abelian: under \(R_G\cap L^0(\mathcal N(H_p))=D_{H_p}\) (which holds under [C417 (1),(3)](Yin_C_A0417_v1.md#conclusions)), \(p\in D_{H_p}\) contradicts \(D_{H_p}\) being a field, while under [C694 (8)](Yin_C_A0694_v1.md#statement) picking \(h\in H_p\setminus\{1\}\) with \(p_h\ne0\) triggers [C694 (1)--(2)](Yin_C_A0694_v1.md#statement), a contradiction.

On \(G=S_3\), in \(\mathbb C[S_3]\cong\mathbb C_{\mathrm{triv}}\oplus\mathbb C_{\mathrm{sign}}\oplus M_2(\mathbb C)\) (\((12)\mapsto(1,-1,\operatorname{diag}(1,-1))\), \((123)\mapsto(1,1,R_{2\pi/3})\)), \(p=e_{\langle(12)\rangle}-e_{S_3}=(1-\frac{1+(123)+(132)}{3})\frac{1+(12)}{2}\) maps to \((0,0,E_{11})\) while \(1-p\) maps to \((1,1,E_{22})\); on \(\operatorname{im}(p\otimes(1-p))=(E_{11}V_2\otimes V_{\mathrm{triv}})\oplus(E_{11}V_2\otimes V_{\mathrm{sign}})\oplus(E_{11}V_2\otimes E_{22}V_2)\), \(\Delta((12))\) acts as \(+1\) on the first summand (where \(I+\Delta((123))+\Delta((132))=0\), so \(\Delta(p)\) acts as \(+1\)) and as \(-1\) on the second and third summands (where \(\frac{I+\Delta((12))}{2}=0\), so \(\Delta(p)\) acts as \(0\)), proving \([\Delta(p),p\otimes(1-p)]=0\) (\(\Omega(p)=0\)) whereas \(p_{(23)}=-1/6\ne0\) and \(p_{(23)^{-1}(12)(23)}=p_{(13)}=-1/6\ne 1/3=p_{(12)}\) give \(\Omega_1(p)\ne0\).
On the torsion-free Klein bottle group \(H=\langle a,t\mid tat^{-1}=a^{-1}\rangle\) (\(A=\langle a,t^2\rangle\cong\mathbb Z^2\)), decomposing \(\ell^2(H)=\ell^2(A)\oplus\lambda_t\ell^2(A)\) embeds \(\mathcal N(H)\) faithfully as \(\{M\in L^\infty(\mathbb T^2,M_2(\mathbb C)):M(z^{-1},w)=S(w)M(z,w)S(w)^{-1}\}\) with \(\pi_{z,w}(a)=\operatorname{diag}(z,z^{-1})\) and \(\pi_{z,w}(t)=S(w)=\begin{pmatrix}0&w\\ 1&0\end{pmatrix}\); the projection \(P(z,e^{i\phi})=\mathbf 1_{\{\operatorname{Re}z>0\}}(z)\cdot\frac{1}{2}\begin{pmatrix}1&e^{i\phi/2}\\ e^{-i\phi/2}&1\end{pmatrix}\) (\(\phi\in[0,2\pi)\)) lies in \(\pi(\mathcal N(H))\) with \(\tau_H(p)=1/4\), \(p_a=\frac{1}{2\pi}\ne0\), \(p_t=\frac{1}{2\pi i}\ne0\) (\(H_p=H\)), and under the unitary \(T(w_2)(x_0,x_1,y_0,y_1)^{\mathsf T}=x_0 e_{00}+x_1 e_{11}+y_0 e_{01}+y_1 w_2 e_{10}\) intertwining \((\pi_{z_1,w_1}\otimes\pi_{z_2,w_2})\circ\Delta\) with \(\pi_{z_1 z_2,w_1 w_2}\oplus\pi_{z_1 z_2^{-1},w_1 w_2}\), on a positive-measure open neighbourhood of the interior point \((\theta_1,\phi_1,\theta_2,\phi_2)=(\frac{\pi}{3},\frac{3\pi}{4},\frac{\pi}{3},\frac{7\pi}{4})\) (\(z_j=e^{i\theta_j},w_j=e^{i\phi_j}\)) one has \(\operatorname{Re}z_1>0\), \(\operatorname{Re}z_2>0\), \(\operatorname{Re}(z_1 z_2)<0<\operatorname{Re}(z_1 z_2^{-1})\), and \(\phi_1+\phi_2\in(2\pi,4\pi)\), so \(\phi_{12}=\phi_1+\phi_2-2\pi\in(0,2\pi)\) gives \(e^{i\phi_{12}/2}=-e^{i(\phi_1+\phi_2)/2}\), where the unit vectors \(u_1=\frac{1}{\sqrt 2}(1,e^{-i\phi_1/2})^{\mathsf T}\in\operatorname{im}P(z_1,w_1)\), \(v_2=\frac{1}{\sqrt 2}(1,-e^{-i\phi_2/2})^{\mathsf T}\in\operatorname{im}(I_2-P(z_2,w_2))\), and \(\eta=T(w_2)\bigl(0,0,\frac{1}{\sqrt 2}(1,e^{-i\phi_{12}/2})\bigr)^{\mathsf T}\in\operatorname{im}\Delta(P)\) satisfy \(|\langle u_1\otimes v_2,\eta\rangle|=\frac{1}{2\sqrt 2}|-e^{-i\phi_2/2}-e^{-i\phi_2/2}|=\frac{1}{\sqrt 2}\), proving \(\|\Omega(P)\|_{\mathrm{op}}=\frac{1}{2}>0\) on that open neighbourhood and hence \(\Omega(p)\ne0\).
The trace-slice formula follows by multiplying [C2166 v2 (1)](Yin_C_A2166_v2.md#statement) for \(u=p\) by \(\iota_1(bp)\) on the left and \(\Delta((1-p)c)\) on the right and applying \((\mathrm{id}\otimes\tau_G)((\iota_2(s)-1)\Delta(Z))=\tau_G(\lambda_s Z)\lambda_{s^{-1}}-\tau_G(Z)\cdot 1\).

### Semidirect opposite-center structure and Sylvester rank reduction

In part 2, every \([(z^m s(g),w)]\in\widehat C_h\) factors uniquely as \(\delta_p(g)\iota_2(s(g)^{-1}z^{-m}w)\) since \(\delta_p(H_p)\cap\iota_2(C_h)=\{1\}\), and \([\iota_1(C_h),\iota_2(C_h)]=\{1\}\) gives \(\delta_p(g)\iota_2(y)\delta_p(g)^{-1}=\iota_2(s(g)ys(g)^{-1})\) and the stated commutator formula.
When \(H_p\) is abelian, \(s(g)^{-1}s(h)s(g)s(h)^{-1}=z^{c(h,g)-c(g,h)}\) is central, so \(\iota_2(s(h))^{-1}\) normalizes \(\delta_p(\mathbb C[H_p])\) and \(\delta_p(D_{H_p})\) in fiber \(t\) (where \(\iota_2(z)\mapsto e^{-2\pi i t}I\)) via \(\delta_p(g)\mapsto e^{2\pi i(c(h,g)-c(g,h))t}\delta_p(g)\); on \(H_3(\mathbb Z)\) at any rational \(t=a/q\in\mathbb Q\cap[0,1)\) (\(\gcd(a,q)=1\)), \(R_{a/q}=\mathbb C[\mathbb Z^2,\omega_{a/q}]\) is a domain (by lexicographic leading monomial) and a free module of rank \(q^2\) over its center \(Z_q=\mathbb C[u_x^{\pm q},u_y^{\pm q}]\), so \(R_{a/q}\otimes_{Z_q}\mathbb C(u_x^q,u_y^q)\) is a \(q^2\)-dimensional division algebra over \(\mathbb C(u_x^q,u_y^q)\) whose Gaussian elimination clears central denominators \(0\ne d\in Z_q\subset L^0(\mathcal N(\mathbb Z^2,\omega_{a/q}))^\times\) to prove \(\operatorname{rk}_{a/q}(A_{a/q})\in\mathbb Z\).
When \(H_p\) is non-abelian and \([g^{-1},h]\ne1\), \(s(g)^{-1}s(h)s(g)s(h)^{-1}\) projects to \([g^{-1},h]\ne1\) in \(H_p\), so \(\iota_2(s(h))\) cannot normalize \(\delta_p(D_{H_p})\).

For \(A(z)=(1-z)I_N-\widetilde U_0(z)\widetilde V_0(z)\) and \(t\in(0,1)\), put \(\lambda(t)=1-e^{2\pi i t}\in\mathbb C^\times\) and \(\mathcal H_t=\begin{pmatrix}\lambda(t)I_N&(\widetilde U_0)_t\\ (\widetilde V_0)_t&I_M\end{pmatrix}\in M_{N+M}(\mathcal N(H_p,\omega_t))\).
Invertible unitriangular block eliminations reduce \(\mathcal H_t\) both to \(\operatorname{diag}(A_t,I_M)\) and to \(\operatorname{diag}(\lambda(t)I_N,I_M-\lambda(t)^{-1}(\widetilde V_0)_t(\widetilde U_0)_t)\), proving \(\operatorname{rk}_t(A_t)+M=N+\operatorname{rk}_t((\widetilde V_0)_t(\widetilde U_0)_t-\lambda(t)I_M)\) and hence (2).
Partition \(\widetilde U_0=\binom{A_1}{B_1}\) (\(A_1\in M_M(\mathbb Z[C_h]),B_1\in M_{N-M,M}(\mathbb Z[C_h])\)) and \(\widetilde V_0=(A_2,\ B_2)\) (\(A_2\in M_M(\mathbb Z[C_h]),B_2\in M_{M,N-M}(\mathbb Z[C_h])\)), with \(a_i=\|A_i\|_{\ell^1}\) and \(b_i=\|B_i\|_{\ell^1}\); because \(\|X_t\|_{\mathrm{op}}\le\|X\|_{\ell^1}\) and \(cp>a_1+b_1+a_2+b_2+3\), for every \(t\in[0,1)\) both \(cpI_M+(A_1)_t\) and \(cpI_M+(A_2)_t\) are invertible by Neumann series with \(\|(cpI_M+(A_1)_t)^{-1}\|_{\mathrm{op}}\le(cp-a_1)^{-1}<(b_1+3)^{-1}\) and \(\|(cpI_M+(A_2)_t)^{-1}\|_{\mathrm{op}}\le(cp-a_2)^{-1}<(b_2+3)^{-1}\), and factoring
\[
  (\widetilde V_c)_t(\widetilde U_c)_t-\lambda(t)I_M
  =\bigl(cpI_M+(A_2)_t\bigr)\Bigl(I_M+\bigl(cpI_M+(A_2)_t\bigr)^{-1}\bigl((B_2)_t(B_1)_t-\lambda(t)I_M\bigr)\bigl(cpI_M+(A_1)_t\bigr)^{-1}\Bigr)\bigl(cpI_M+(A_1)_t\bigr)
\]
shows that the inner perturbation has operator norm strictly below \(\frac{b_1 b_2+2}{(b_2+3)(b_1+3)}<1\) across all \(t\in[0,1)\), proving invertibility of \((\widetilde V_c)_t(\widetilde U_c)_t-\lambda(t)I_M\) for all \(t\in[0,1)\), \(\operatorname{rk}_t((A_c)_t)=N\) on \((0,1)\) by (2), and \(\operatorname{rk}_0((A_c)_0)=\operatorname{rk}_0(-(\widetilde U_c)_0(\widetilde V_c)_0)=M\) at \(t=0\).

### Unconditional integral two-pole pencil, C_r^* invertibility and C2131 holonomy

In part 3, by [C414 (4)](Yin_C_A0414_v1.md#statement) (derived via [C248 v2](Yin_C_A0248_v2.md#statement) from any complex-rank failure on torsion-free groups, rational or irrational) and the \(D_{\mathbb Q}\)-preserving subgroup embeddings \(F_e\hookrightarrow H_*\hookrightarrow\widetilde P=V(H_*)\) ([C373 v3](Yin_C_A0373_v3.md#statement), [C561](Yin_C_A0561_v1.md#statement)), failure of complex strong Atiyah on torsion-free groups produces a self-adjoint projection \(p_e=1-a(a^2+b'_0)^{-1}a\in\mathcal N(\widetilde P)\cap D_{\mathbb Q}(\widetilde P)\) of trace \(1/2\).
Applying [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) over the subfield \(\mathbb Q\) writes \(p_e=\tilde d_{\mathbb Q}-\tilde c_{\mathbb Q}A_{\mathbb Q}^{-1}\tilde b_{\mathbb Q}\) with \(A_{\mathbb Q}\in M_j(\mathbb Q[\widetilde P])\cap M_j(L^0(\mathcal N(\widetilde P)))^\times\) (\(j\ge1\) after adjoining a \(1\times 1\) pivot \(1\) if \(j=0\)); clearing rational denominators by an integer \(q\ge1\) and setting \((A_0,\tilde b_0,\tilde c_0,\tilde d_0)=(qA_{\mathbb Q},q\tilde b_{\mathbb Q},q\tilde c_{\mathbb Q},q\tilde d_{\mathbb Q})\in M_{j+1}(\mathbb Z[\widetilde P])\) gives \(\tilde d_0-\tilde c_0 A_0^{-1}\tilde b_0=qp_e\), and the unitriangular factorization \(LB(\mu)R=\operatorname{diag}(A_0,qp_e-\mu)\) proves the kernel dimensions and corner resolvent (while conversely \(\dim_{\widetilde P}\ker B(0)=1/2\notin\mathbb Z\) violates complex strong Atiyah on \(\widetilde P\)).

For the four-way equivalence on general countable torsion-free \(G\), `(i) <=> (ii)` holds by inverse-closedness of the unital \(C^*\)-subalgebra \(M_j(C_r^*(G))\subseteq M_j(\mathcal N(G))\).
Assume `(i)` (hence `(ii)`): then \(h=q^{-1}(\tilde d_0-\tilde c_0 A_0^{-1}\tilde b_0)\in C_r^*(G)\), \(L,R\in M_{j+1}(C_r^*(G))^\times\), and \(B(\mu)^{-1}=R\operatorname{diag}(A_0^{-1},(qh-\mu)^{-1})L\in M_{j+1}(C_r^*(G))\) for every \(\mu\in\mathbb C\setminus\{0,q\}\); moreover, writing \(H=A_0^*A_0\ge\gamma I_j>0\) on \(\ell^2(G_0)^j\) (where \(A_0\in M_j(\mathbb C[G_0])\) is supported on the word-length ball of radius \(R_0\)) and conjugating by \((W_\eta\xi)(g)=e^{\eta|g|_{G_0}}\xi(g)\) gives \(\|W_\eta H W_\eta^{-1}-H\|_{\mathrm{op}}\le\gamma/2\) for sufficiently small \(\eta>0\), so \(W_\eta H^{-1}\delta_e=(W_\eta H W_\eta^{-1})^{-1}\delta_e\in\ell^2(G_0)^j\) and finitely supported multiplication by \(\tilde c_0\) and \(A_0^*\tilde b_0\) proves \(\sum_{g\in G_0}e^{2\eta|g|_{G_0}}|h_g|^2<\infty\), establishing `(iv)` (and hence `(iii)`).
Conversely, assume `(iii)` for some \(\mu_0\in\mathbb C\setminus\{0,q\}\), and partition the bounded inverse \(X=B(\mu_0)^{-1}=\begin{pmatrix}X_{11}&X_{12}\\ X_{21}&X_{22}\end{pmatrix}\in M_{j+1}(\mathcal N(G))\).
Comparing with the affiliated inverse \(R\operatorname{diag}(A_0^{-1},(qh-\mu_0)^{-1})L\) identifies \(X_{12}=-A_0^{-1}\tilde b_0(qh-\mu_0)^{-1}\), \(X_{21}=-(qh-\mu_0)^{-1}\tilde c_0 A_0^{-1}\), and \(X_{11}=A_0^{-1}+A_0^{-1}\tilde b_0(qh-\mu_0)^{-1}\tilde c_0 A_0^{-1}\), whence \(A_0^{-1}=X_{11}-X_{12}(qh-\mu_0)X_{21}\in M_j(\mathcal N(G))\), proving `(i)`.

Whenever `(i)` holds, \(A_0\in M_j(\mathcal N(G))^\times\) and bounded unitriangular \(L,R\in M_{j+1}(\mathcal N(G))^\times\) have \(\mathcal P_G(L)=\mathcal P_G(R)=0\) ([C513](Yin_C_A0513_v1.md#statement)), while \(|qh-\mu|=|q-\mu|h+|\mu|(1-h)\) gives \(\mathcal P_G(B(\mu))=\mathcal P_G(A_0)+\theta\log|q-\mu|+(1-\theta)\log|\mu|>-\infty\) for every \(\mu\in\mathbb C\setminus\{0,q\}\); since \(\ker B(\mu)=\{0\}\) has empty (hence admissible) support and \(\widehat B(\mu)=\widehat B_0-\mu E_{j+1,j+1}\) is a collected-term lift of \(B(\mu)\), [C2131 (5)](Yin_C_A2131_v1.md#kernel-and-logarithm) yields (3).
Finally, if \(C_r^*(G)\) contains no projection of trace \(\theta\in(0,1)\)—which holds for every countable torsion-free amenable group by surjectivity of reduced Baum--Connes assembly [HK97, Corollary 1.3](../audits/literature/HK97/Yin_U001.md#amenable-assembly) combined with integrality of the canonical trace on the assembly image [BCM04, Theorem 6.3](../audits/literature/BCM04/Yin_U001.md#assembly-trace)—then `(iv)` cannot hold, so `(i)` and `(iii)` fail for every \(\mu\in\mathbb C\setminus\{0,q\}\).

## Current assessment

[Selected decision](#decision-reviewed-hopf-twopole-pencils)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:40 |
| status | open |
| reason | Initial formulation in v1 before repairing the C417 affiliated-intersection notation, Klein-bottle interior base point, factored two-block Neumann bound, and HK97/BCM04 assembly-trace dependency per R2136. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Earlier v1 statement](Yin_C_A2172_v1.md#statement) | Initial statement of Parts 1--3. |
| argument | [Earlier v1 argument](Yin_C_A2172_v1.md#argument) | Initial proof inspected in R2136. |
| review | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2172-v1-finding) | Independent review verifying (1)--(3) and identifying the four local repairs. |

### Decision repaired-v2

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:28 |
| status | open |
| reason | Repaired the C417 (3) affiliated intersection R_G \cap L^0(N(A)) = D_A, moved the Klein-bottle neighborhood off the branch cut with exact operator norm 1/2, proved constant-rank lifts via factored two-block Neumann bounds, and declared HK97/BCM04 directly per R2136; awaiting independent verification of v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Hopf-defect abelian-support equivalence (1) with \(S_3\) and Klein-bottle separations, opposite-center semidirect and Sylvester rank reduction (2) with constant-rank lifts, and unconditional integral two-pole pencil on \(\widetilde P\) with \(C_r^*\)-invertibility equivalence and `C2131` holonomy identity (3). |
| argument | [Argument](#argument) | Complete proof via abelian transfer on torsion-free FC-groups, \(S_3\) Wedderburn and Klein-bottle \(M_2(L^\infty(\mathbb T^2))\) decompositions, central division-algebra localization at rational twists, unitriangular Sylvester elimination with factored Neumann bounds, Combes--Thomas exponential decay, and block Schur inverse reconstruction. |
| dependency | [C2166 v2](Yin_C_A2166_v2.md#decision-reviewed-hopf-fiber-bridges) | Hopf-square three-web bridge identity (1) and opposite-center fiber-square group \(\widehat C_h\). |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Parts 1 and 3 giving rank-closure subgroup intersection equality \(R_G\cap L^0(\mathcal N(A))=D_A\) on class \(\mathcal A\). |
| dependency | [C694](Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | Parts 1--2 and equation (8) producing slow singular-tail Gram matrices from nonconstant cyclic traces on projections in \(R_G\). |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Equation (4) producing a rational half-trace projection \(p_e\in\mathcal N(F_e)\cap D_{\mathbb Q}(F_e)\) from any failure of complex strong Atiyah on torsion-free groups. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Reduction of arbitrary real failure nullities on torsion-free groups to the half-trace test used in C414 (4). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Preservation of rational division closures across subgroup embeddings. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Fixed two-generator torsion-free perfect overgroup \(\widetilde P=V(H_*)\) of word-problem degree \(0'\). |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine linear-pencil realization over subfields of \(\mathbb C\). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity of \(\mathcal P_G\) on bounded invertibles and zero logarithm of bounded unitriangular shears. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Equations (2)--(5) giving the closed-walk variational holonomy integral difference between a free lift and a quotient matrix. |
| dependency | [HK97 U001](../audits/literature/HK97/Yin_U001.md#hk97-u001) | Corollary 1.3 establishing surjectivity of reduced Baum--Connes assembly for countable amenable groups. |
| dependency | [BCM04 U001](../audits/literature/BCM04/Yin_U001.md#bcm04-u001) | Theorem 6.3 establishing integrality of the canonical trace on the assembly image of \(K_0(C_r^*(G))\) for countable torsion-free groups. |
| support | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Central extension mod-p rectangular factorization context for (2). |
| support | [C765](Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | Determinant-level compression context for (2). |
| support | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2172-v1-finding) | Initial isolated independent review of v1 motivating the four local repairs. |

### Decision reviewed-hopf-twopole-pencils

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:45 |
| status | proved |
| reason | Independent third-party gap-repair recheck R2136 verified the C417 affiliated subgroup intersection, interior Klein-bottle neighborhood norm 1/2, factored two-block Neumann bound, and all twelve resolved dependencies, completing whole-argument independent coverage. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Hopf-defect abelian-support equivalence (1) with \(S_3\) and Klein-bottle separations, opposite-center semidirect and Sylvester rank reduction (2) with constant-rank lifts, and unconditional integral two-pole pencil on \(\widetilde P\) with \(C_r^*\)-invertibility equivalence and `C2131` holonomy identity (3). |
| argument | [Argument](#argument) | Complete proof via abelian transfer on torsion-free FC-groups, \(S_3\) Wedderburn and Klein-bottle \(M_2(L^\infty(\mathbb T^2))\) decompositions, central division-algebra localization at rational twists, unitriangular Sylvester elimination with factored Neumann bounds, Combes--Thomas exponential decay, and block Schur inverse reconstruction. |
| dependency | [C2166 v2](Yin_C_A2166_v2.md#decision-reviewed-hopf-fiber-bridges) | Hopf-square three-web bridge identity (1) and opposite-center fiber-square group \(\widehat C_h\). |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Parts 1 and 3 giving rank-closure subgroup intersection equality \(R_G\cap L^0(\mathcal N(A))=D_A\) on class \(\mathcal A\). |
| dependency | [C694](Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | Parts 1--2 and equation (8) producing slow singular-tail Gram matrices from nonconstant cyclic traces on projections in \(R_G\). |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Equation (4) producing a rational half-trace projection \(p_e\in\mathcal N(F_e)\cap D_{\mathbb Q}(F_e)\) from any failure of complex strong Atiyah on torsion-free groups. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Reduction of arbitrary real failure nullities on torsion-free groups to the half-trace test used in C414 (4). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Preservation of rational division closures across subgroup embeddings. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Fixed two-generator torsion-free perfect overgroup \(\widetilde P=V(H_*)\) of word-problem degree \(0'\). |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine linear-pencil realization over subfields of \(\mathbb C\). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity of \(\mathcal P_G\) on bounded invertibles and zero logarithm of bounded unitriangular shears. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Equations (2)--(5) giving the closed-walk variational holonomy integral difference between a free lift and a quotient matrix. |
| dependency | [HK97 U001](../audits/literature/HK97/Yin_U001.md#hk97-u001) | Corollary 1.3 establishing surjectivity of reduced Baum--Connes assembly for countable amenable groups. |
| dependency | [BCM04 U001](../audits/literature/BCM04/Yin_U001.md#bcm04-u001) | Theorem 6.3 establishing integrality of the canonical trace on the assembly image of \(K_0(C_r^*(G))\) for countable torsion-free groups. |
| review | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2172-v2-finding) | Independent third-party whole-argument verification of v2 and all twelve declared dependencies. |
| support | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Central extension mod-p rectangular factorization context for (2). |
| support | [C765](Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | Determinant-level compression context for (2). |
| support | [R2136](../audits/reviews/Yin_R_A2136_v1.md#c2172-v1-finding) | Initial isolated independent verification of unchanged proof steps. |
