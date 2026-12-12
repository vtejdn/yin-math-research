---
author: Yin
---

# Right-commutator output-rank spectrum and Schatten-compact ideal relaxations

This bounded exploration and obstruction record was developed for Yin on 12 December 2026 during user-directed discussion of the finite-rank right-commutator Atiyah and regularity criteria under [Yin_S_A0013](../strategies/Yin_S_A0013.md#current-allocation) for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0002](../tasks/Yin_T_A0002_v1.md#contract), and [A0003](../tasks/Yin_T_A0003_v3.md#contract), in comparison with the maximal-\(\Delta\) rationality criterion of [T_F0001](../tasks/Yin_T_F0001_v1.md#yin_t_f0001) ([C_F0068](../claims/Yin_C_F0068_v1.md#statement)).
All local task execution boundaries remain stopped and unchanged.
The propositions and counterexample constructions below are self-checked exploratory arguments fixing the output-rank dichotomy on \(\mathcal F(H)^d\) and the exact ideal-relaxation boundaries across Schatten classes \(\mathcal S_p(H)\) and compact operators \(\mathcal K(H)\); they have not received independent review.

<a id="standing-setup-and-output-rank-spectrum"></a>
## Output-rank spectrum of the finite-rank right-commutator map

Let \((\mathcal M,\tau)\) be a finite von Neumann algebra equipped with a faithful normal tracial state \(\tau\), and let \(H:=L^2(\mathcal M,\tau)\) be its GNS Hilbert space with cyclic separating trace vector \(\Omega:=1\), inner product \(\langle\xi,\eta\rangle:=\tau(\xi^*\eta)\) linear in the second argument, Tomita antiunitary conjugation \(J(x\Omega):=x^*\Omega\) (\(x\in\mathcal M\)), and orthogonal projection \(P_\Omega\) onto \(\mathbb C\Omega\).
Elements \(x\in\mathcal M\) act on \(H\) by left multiplication unless right multiplication \(\rho(x)(y\Omega):=(yx)\Omega\) (\(=\!(Jx^*J)(y\Omega)\)) is written.
Write \(U:=L^0(\mathcal M)\) for the \(*\)-algebra of closed densely defined operators affiliated with \(\mathcal M\), \(\mathcal F(H)\) for the bounded finite-rank operators on \(H\), \(\mathcal R_1(H):=\{F\in\mathcal F(H):\operatorname{rank}_{\mathbb C}F=1\}\), \(\mathcal K(H)\) for the compact operators on \(H\), and \(\mathcal S_p(H)\) (\(0<p<\infty\)) for the Schatten--von Neumann classes defined from singular values (so that for \(1\le p<\infty\), \(\|T\|_{\mathcal S_p}:=\bigl(\operatorname{Tr}(|T|^p)\bigr)^{1/p}\), where \(\operatorname{Tr}\) denotes the usual trace on \(\mathcal B(H)\) as in [AP18-U001](../audits/literature/AP18/Yin_U001.md#ap18-u001) Section 8.4).
For a fixed tuple \(X=(X_1,\ldots,X_d)\in\mathcal M^d\) (\(d\ge 1\)), put \(A:=\mathbb C\langle X_1,\ldots,X_d\rangle\) (or \(A:=\mathbb CG\) when \(X_j=\lambda(g_j)\) for a finite generating marking \(S=\{g_1,\ldots,g_d\}\) of a discrete group \(G\), in which case \(H\cong\ell^2(G)\), \(\Omega=\delta_e\), and \(P_e:=P_\Omega\)), \(D:=\operatorname{Div}_U(A)\) for its division closure in \(U\), and (when \(A=A^*\)) \(R:=\operatorname{Reg}_U(A)\) for its \(*\)-regular closure in \(U\).
For any subspace \(\mathcal E\subseteq\mathcal B(H)\), define the degree-one right-commutator boundary map \(\partial_S:\mathcal E^d\to\mathcal B(H)\) by
\[
 \partial_S(T_1,\ldots,T_d):=\sum_{j=1}^d[\rho(X_j),T_j].
 \tag{1}
\]
Recall from [CS05-U002](../audits/literature/CS05/Yin_U002.md#tracial-tensor-identification) and [C131](../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) the linear bijection \(\Theta:H\otimes_{\mathbb C}H\xrightarrow{\sim}\mathcal F(H)\), \(\Theta(u\otimes v)\zeta:=u\,\tau(v\zeta)=u\langle Jv,\zeta\rangle\), which satisfies \(\Theta(x\otimes y)=xP_\Omega y\) for \(x,y\in\mathcal M\) and \(\Theta(\Psi_j(u\otimes v))=[\rho(X_j),\Theta(u\otimes v)]\) for \(\Psi_j(u\otimes v):=uX_j\otimes v-u\otimes X_j v\).

### Proposition 1 (Exact output-rank spectrum on finite-rank tuples and the rank-one division gap)

With the setup above, the following assertions hold.

1. Suppose at least one coordinate \(X_k\) satisfies no nonzero scalar polynomial identity \(p(X_k)=0\) in \(\mathcal M\) (which holds automatically whenever \(\Delta(X)=d\), and whenever \(X_k=\lambda(g_k)\) for an infinite-order element \(g_k\in G\)).
   Then for every integer \(r\ge 2\), the single-coordinate finite-rank tuple \(T^{(r)}\in\mathcal F(H)^d\) with \(k\)-th component
   \[
    T_k^{(r)}:=-\Theta\!\left(\sum_{m=1}^{r-1}X_k^{2(m-1)}\otimes X_k^{m-1}\right)\in\mathcal F(H)
    \tag{2}
   \]
   and all other components zero satisfies \(\operatorname{rank}_{\mathbb C}\partial_S(T^{(r)})=r\).
2. If \(D=\operatorname{Div}_U(A)\) is a division ring, then \(\partial_S(\mathcal F(H)^d)\cap\mathcal R_1(H)=\varnothing\); if in addition some \(X_k\) is algebraically free over \(\mathbb C\), then
   \[
    \bigl\{\operatorname{rank}_{\mathbb C}\partial_S(T):T\in\mathcal F(H)^d\bigr\}
    =\{0\}\cup\mathbb Z_{\ge 2}
    =\{0,2,3,4,\ldots\}.
    \tag{3}
   \]
   In the group-algebra setting \(A=\mathbb CG\) on a finitely generated discrete group \(G=\langle S\rangle\) whose marking \(S\) contains at least one infinite-order element (in particular every nontrivial finitely generated torsion-free group), \(D_G\) fails to be a division ring if and only if rank one enters the output spectrum:
   \[
    \bigl\{\operatorname{rank}_{\mathbb C}\partial_S(T):T\in\mathcal F(\ell^2(G))^d\bigr\}
    =\mathbb Z_{\ge 0}
    =\{0,1,2,3,4,\ldots\}.
    \tag{4}
   \]
3. For every affiliated element \(u\in U\) and every bounded fraction representation \(u=s^{-1}a=bt^{-1}\) with \(s,a,b,t\in\mathcal M\) and \(s,t\in U^\times\), the rationality test operator \(\Gamma[Q,P_\Omega]:=sP_\Omega b-aP_\Omega t\) has complex rank \(0\) when \(u\in\mathbb C\cdot 1\) and complex rank \(2\) when \(u\in U\setminus\mathbb C\cdot 1\), never \(1\) or \(\ge 3\).

*Proof.*
For part 1, when \(\Delta(X)=d\), evaluation embeds the free field (and in particular the free polynomial algebra \(\mathbb C\langle x_1,\ldots,x_d\rangle\)) injectively into \(U\) by [MSY23-U004](../audits/literature/MSY23/Yin_U004.md#msy23-u004), while for an infinite-order group element \(g_k\in G\) the powers \(\{\lambda(g_k)^n:n\ge 0\}\) are linearly independent in \(\mathbb CG\subseteq\mathcal N(G)\).
Because \(\tau\) is faithful, \(\Omega\) is separating for \(\mathcal M\), so absence of a nonzero scalar polynomial relation on \(X_k\) makes \(\{X_k^n\Omega:n\ge 0\}\) complex-linearly independent in \(H\).
Fix \(r\ge 2\) and put \(\ell_k^{(r)}:=\sum_{m=1}^{r-1}X_k^{2(m-1)}\otimes X_k^{m-1}\).
Direct re-indexing gives
\[
 \partial_S(T^{(r)})
 =-\Theta\bigl(\Psi_k(\ell_k^{(r)})\bigr)
 =-\Theta\!\left(X_k\otimes 1+\sum_{m=1}^{r-2}\bigl(X_k^{2m+1}-X_k^{2m-2}\bigr)\otimes X_k^m-X_k^{2r-4}\otimes X_k^{r-1}\right).
\]
In this \(r\)-term sum, the \(r\) left factors are \(P_0(X_k)\Omega,\ldots,P_{r-1}(X_k)\Omega\), where \(P_0(t)=t\) has odd degree \(1\), \(P_m(t)=t^{2m+1}-t^{2m-2}\) (\(1\le m\le r-2\)) have pairwise distinct odd degrees \(3,5,\ldots,2r-3\), and \(P_{r-1}(t)=-t^{2r-4}\) has even degree \(2r-4\ge 0\).
Because all \(r\) degrees in \(\{1,3,\ldots,2r-3\}\sqcup\{2r-4\}\) are pairwise distinct, \(\{P_0(X_k)\Omega,\ldots,P_{r-1}(X_k)\Omega\}\) is complex-linearly independent in \(H\).
The \(r\) right factors \(\{\Omega,X_k\Omega,\ldots,X_k^{r-1}\Omega\}\) are likewise complex-linearly independent in \(H\), and so are \(\{J\Omega,J(X_k\Omega),\ldots,J(X_k^{r-1}\Omega)\}\) by antiunitarity of \(J\).
Hence \(\operatorname{Ran}\partial_S(T^{(r)})=\operatorname{span}_{\mathbb C}\{P_0(X_k)\Omega,\ldots,P_{r-1}(X_k)\Omega\}\) has complex dimension \(r\).

For part 2, define the balanced quotient map \(\pi_D:\mathcal F(H)\to U\otimes_D U\) via \(\pi_D(\Theta(u\otimes v)):=u\otimes_D v\) (\(u,v\in H\subseteq U\)), as in [C_F0068](../claims/Yin_C_F0068_v1.md#argument) and [C157 v1](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one).
Since \(X_j\in A\subseteq D\), \(\pi_D([\rho(X_j),\Theta(u\otimes v)])=(uX_j)\otimes_D v-u\otimes_D(X_j v)=0\), so \(\pi_D\) vanishes on \(\partial_S(\mathcal F(H)^d)\) without requiring \(A=A^*\) or \(\Delta(X)=d\).
If \(D\) is a division ring and \(F=\Theta(\xi\otimes\eta)\in\partial_S(\mathcal F(H)^d)\) has rank at most one with \(\xi,\eta\in H\setminus\{0\}\subseteq U\setminus\{0\}\), extending \(\xi\) to a right \(D\)-basis of \(U_D\) and \(\eta\) to a left \(D\)-basis of \({}_D U\) yields \(D\)-linear coordinate functionals \(\varphi_R:U_D\to D\) and \(\varphi_L:{}_D U\to D\) with \(\varphi_R(\xi)=1=\varphi_L(\eta)\); the \(D\)-balanced bilinear pairing \((u,v)\mapsto\varphi_R(u)\varphi_L(v)\in D\) sends \(0=\pi_D(F)=\xi\otimes_D\eta\) to \(1\ne 0\), a contradiction.
Combining \(\partial_S(\mathcal F(H)^d)\cap\mathcal R_1(H)=\varnothing\) with \(\partial_S(0)=0\) and part 1 yields (3).
When \(A=\mathbb CG\), [C157 v1](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) proves that \(D_G\) is not a division ring if and only if \(\partial_S(\mathcal F(\ell^2(G))^d)\cap\mathcal R_1(\ell^2(G))\ne\varnothing\) (via cross-corner compression \((cq)P_e(pc)\) of a nontrivial kernel projection \(0<p_{\ker x}<1\) in \(R_G\), detailed in [C157 v2](../claims/Yin_C_A0157_v2.md#statement)), which together with part 1 gives (4).

For part 3, \(\Gamma[Q,P_\Omega]=\Theta(s\Omega\otimes b\Omega-a\Omega\otimes t\Omega)\).
Because \(\Omega\) is separating for \(\mathcal M\) and \(s,t\in U^\times\) are nonzero units in \(U\), \(\{s\Omega,a\Omega\}\) is complex-linearly dependent in \(H\) if and only if \(a=\lambda s\) for some \(\lambda\in\mathbb C\), which is equivalent to \(u=s^{-1}a=\lambda\cdot 1\in\mathbb C\cdot 1\) and simultaneously to \(b=ut=\lambda t\), that is, complex-linear dependence of \(\{b\Omega,t\Omega\}\).
When \(u=\lambda\cdot 1\), \(\Gamma[Q,P_\Omega]=0\) has rank \(0\); when \(u\notin\mathbb C\cdot 1\), both pairs \(\{s\Omega,a\Omega\}\) and \(\{J(b\Omega),J(t\Omega)\}\) are complex-linearly independent, so \(\operatorname{rank}_{\mathbb C}\Gamma[Q,P_\Omega]=2\).
\(\square\)

Proposition 1 clarifies why rank three never serves as a structural threshold for either rationality or strong Atiyah: output rank \(3\) (and every rank \(r\ge 3\)) already occurs unconditionally in \(\partial_S(\mathcal F(H)^d)\) even for a single Haar unitary or free group, whereas single-element rationality is fixed at rank \(2\) by invertible denominator clearing and division-ring failure pushes the minimal nonzero output rank downward from \(2\) to \(1\) by zero-divisor splitting.
By contrast, the number \(3\) in [C243 v2](../claims/Yin_C_A0243_v2.md#statement) and [C250](../claims/Yin_C_A0250_v1.md#statement) ([Yin_S_A0004](../strategies/Yin_S_A0004.md#current-allocation)) is the vector-space dimension \(2^2-1=3\) of \(\mathfrak{sl}_2(\mathbb C)=\operatorname{span}_{\mathbb C}\{E_{12},E_{21},E_{11}-E_{22}\}\subseteq\operatorname{im}\partial_S\) (whose individual operators act on a two-dimensional space and have complex rank \(1\) or \(2\)), while the parameter \(3\) in [C189](../claims/Yin_C_A0189_v1.md#statement) and [C193 v8](../claims/Yin_C_A0193_v8.md#statement) bounds the input witness rank \(\sum_g\operatorname{rank}_{\mathbb C}T_g\) rather than \(\operatorname{rank}_{\mathbb C}\partial_S(T)\).

<a id="schatten-and-compact-relaxations"></a>
## Phase transitions under Schatten-class and compact-operator relaxations

Replacing finite-rank witnesses \(T\in\mathcal F(H)^d\) by Schatten-class tuples \(T\in\mathcal S_p(H)^d\) or compact tuples \(T\in\mathcal K(H)^d\) separates properties controlled by algebraic rank invariance under outer multiplication \(A\mapsto cAc\) (\(c\in\mathcal M\cap U^\times\)) from analytical singular-value decay, group volume growth, and \(L^2\)-cohomology.

### Proposition 2 (Immediate collapse at trace class under zero-gap outer denominators)

Let \(G=\langle S\rangle\) be a finitely generated discrete group whose marking \(S=\{g_1,\ldots,g_d\}\) contains at least one infinite-order element \(g_1\in S\).

1. There exist a projection \(p\in\mathcal N(\langle g_1\rangle)\subseteq\mathcal N(G)\) with \(\tau(p)=\tfrac{1}{2}\) (\(q:=1-p\)), a positive injective contraction \(c\in\mathcal N(\langle g_1\rangle)_+\cap U_G^\times\) commuting with \(p\), and operators \(K_1,T_1\in\bigcap_{0<r<\infty}\mathcal S_r(\ell^2(G))\subset\mathcal S_1(\ell^2(G))\) such that, setting \(K:=(K_1,0,\ldots,0)\) and \(T:=(T_1,0,\ldots,0)\),
   \[
    \partial_S(K)=(cq)P_e(pc)\in\mathcal R_1(\ell^2(G)),
    \qquad
    \partial_S(T)=cP_e(pc)-(cp)P_e c.
    \tag{5}
   \]
2. Whenever \(D_G\) is a division ring (including \(G=\mathbb Z\), free groups \(F_d\), and every torsion-free group satisfying complex strong Atiyah) or \(G\) is amenable, the projection \(p\) in (5) satisfies \(p\notin R_G\).
   Consequently, both the rank-one Atiyah exclusion \(\operatorname{im}\partial_S\cap\mathcal R_1(\ell^2(G))=\varnothing\) and unrestricted-denominator rank-two detection of \(R_G\) fail as soon as \(\mathcal F(\ell^2(G))\) is enlarged even to \(\bigcap_{0<r<\infty}\mathcal S_r(\ell^2(G))\subset\mathcal S_1(\ell^2(G))\).
3. On any tracial \((\mathcal M,\tau)\) and \(X\in\mathcal M^d\), trace-class witnesses \(T\in\mathcal S_1(H)^d\) still satisfy \(\operatorname{Tr}(x\,\partial_S(T))=0\) for every \(x\in\mathcal M\); hence every rank-one operator \(\Theta(\xi\otimes\eta^*)\in\partial_S(\mathcal S_1(H)^d)\) has mutually orthogonal right \(\mathcal M\)-supports on \(\overline{\mathcal M\xi}\) and \(\overline{\mathcal M\eta}\), and in particular \(P_\Omega\notin\partial_S(\mathcal S_1(H)^d)\).

*Proof.*
For part 1, let \(H_1:=\langle g_1\rangle\cong\mathbb Z\le G\).
In \(H=\ell^2(G)\) with basis \(\{\delta_g=\lambda(g)\delta_e:g\in G\}\), \(\rho(g_1)\delta_g=\delta_{g g_1}\) and \(\rho(g_1)^*\delta_g=\delta_{g g_1^{-1}}\), so the closed subspace \(\ell^2(H_1)\) contains \(\delta_e\) and reduces \(\rho(g_1)\).
Identify \(\ell^2(H_1)\) unitarily with \(L^2(\mathbb T,\tfrac{d\theta}{2\pi})\) via \(\mathcal U(\delta_{g_1^n}):=e_n\), where \(e_n(\theta):=e^{\mathrm i n\theta}\) (\(n\in\mathbb Z\)); under \(\mathcal U\), both \(\lambda(g_1)|_{\ell^2(H_1)}\) and \(\rho(g_1)|_{\ell^2(H_1)}\) act as multiplication \(M_{e^{\mathrm i\theta}}\), and \(\mathcal N(H_1)\cong L^\infty(\mathbb T)\).
Define \(\phi_0(\theta):=\exp(-1/\sin^2\theta)\) for \(\theta\in\mathbb T\setminus\{0,\pi\}\) and \(\phi_0(0)=\phi_0(\pi):=0\).
Then \(\phi_0\in C^\infty(\mathbb T)\) vanishes to infinite order at \(0\) and \(\pi\), and \(\phi_0(\theta)>0\) almost everywhere on \(\mathbb T\), so \(c:=M_{\phi_0}\in\mathcal N(H_1)_+\subseteq\mathcal N(G)_+\) is a positive injective contraction (\(c\in U_{H_1}^\times\subseteq U_G^\times\)) commuting with \(p:=M_{\mathbf 1_{(0,\pi)}}\in\mathcal N(H_1)\) (\(\tau(p)=\tfrac{1}{2}\)) and \(q:=1-p=M_{\mathbf 1_{(\pi,2\pi)}}\).
The functions \(a(\theta):=\phi_0(\theta)\mathbf 1_{(0,\pi)}(\theta)\) and \(b(\theta):=\phi_0(\theta)\mathbf 1_{(\pi,2\pi)}(\theta)\) belong to \(C^\infty(\mathbb T)\) and represent \(cp\) and \(cq\).

Consider the kernel on \(\mathbb T\times\mathbb T\) given by
\[
 K_0(\theta,\varphi):=\frac{b(\theta)a(\varphi)}{e^{\mathrm i\theta}-e^{\mathrm i\varphi}}
 \quad(\theta\not\equiv\varphi\pmod{2\pi}),
 \qquad
 K_0(\theta,\theta):=0.
\]
The support of \(b\otimes a\) lies in \([\pi,2\pi]\times[0,\pi]\), which meets the diagonal \(\{\theta\equiv\varphi\pmod{2\pi}\}\) only at \((\pi,\pi)\) and \((2\pi,0)\).
For \(\theta=\pi+u\) and \(\varphi=\pi+v\) with \(|u|,|v|<\tfrac{\pi}{2}\), \(b(\pi+u)a(\pi+v)\) is nonzero only when \(u>0\) and \(v<0\), where \(|e^{\mathrm i(\pi+u)}-e^{\mathrm i(\pi+v)}|\ge\tfrac{2}{\pi}(u-v)=\tfrac{2}{\pi}(|u|+|v|)\ge\tfrac{2}{\pi}|u|\); differentiating \((e^{\mathrm i\theta}-e^{\mathrm i\varphi})^{-1}\) \(m\) times produces denominators bounded below by \(c_m|u|^{m+1}\), whereas \(|b^{(\alpha)}(\pi+u)|=O(|u|^N)\) for every \(N\ge 1\) as \(u\downarrow 0\).
The same estimate holds near \((2\pi,0)\), so all partial derivatives of \(K_0\) extend continuously by zero across the two touching points and \(K_0\in C^\infty(\mathbb T\times\mathbb T)\).
Integration by parts \(2k\) times gives Fourier coefficients \(|\widehat K_0(m,n)|\le C_k(1+m^2+n^2)^{-k}\) for every \(k\ge 1\).
Hence the integral operator \(K_{\mathbb Z}=\sum_{m,n\in\mathbb Z}\widehat K_0(m,n)(e_m\otimes e_n^*)\) on \(L^2(\mathbb T)\) satisfies \(\|K_{\mathbb Z}\|_{\mathcal S_r}^r\le\sum_{m,n\in\mathbb Z}|\widehat K_0(m,n)|^r<\infty\) for every \(0<r\le 1\) by the \(r\)-triangle inequality on \(\mathcal S_r\) (since \(\|e_m\otimes e_n^*\|_{\mathcal S_r}=1\)), placing \(K_{\mathbb Z}\in\bigcap_{0<r<\infty}\mathcal S_r(L^2(\mathbb T))\).
For \(\zeta\in L^2(\mathbb T)\), \(([M_{e^{\mathrm i\theta}},K_{\mathbb Z}]\zeta)(\theta)=\int_0^{2\pi}(e^{\mathrm i\theta}-e^{\mathrm i\varphi})K_0(\theta,\varphi)\zeta(\varphi)\tfrac{d\varphi}{2\pi}=b(\theta)\int_0^{2\pi}a(\varphi)\zeta(\varphi)\tfrac{d\varphi}{2\pi}=(M_b P_{e_0}M_a\zeta)(\theta)\).
Let \(\iota_1:\ell^2(H_1)\hookrightarrow\ell^2(G)\) be the isometric inclusion and set \(K_1:=\iota_1\mathcal U^*K_{\mathbb Z}\mathcal U\iota_1^*\in\bigcap_{0<r<\infty}\mathcal S_r(\ell^2(G))\).
Because \(\ell^2(H_1)\) reduces \(\rho(g_1)\) and \(a,b\in\mathcal N(H_1)\) map \(\delta_e\) into \(\ell^2(H_1)\), \([\rho(g_1),K_1]=(cq)P_e(pc)\).
Taking adjoints gives \((cp)P_e(qc)=[K_1^*,\rho(g_1)^{-1}]=[\rho(g_1),\rho(g_1)^{-1}K_1^*\rho(g_1)^{-1}]\), so setting \(T_1:=K_1-\rho(g_1)^{-1}K_1^*\rho(g_1)^{-1}\in\bigcap_{0<r<\infty}\mathcal S_r(\ell^2(G))\) yields \([\rho(g_1),T_1]=(cq)P_e(pc)-(cp)P_e(qc)=cP_e(pc)-(cp)P_e c\), proving (5).

For part 2, if \(D_G\) is a division ring then \(R_G=D_G\) contains no projections other than \(0\) and \(1\), whereas \(\tau(p)=\tfrac{1}{2}\); if \(G\) is amenable, [C158](../claims/Yin_C_A0158_v1.md#statement) gives \(R_G\cap U_{H_1}=D_{H_1}=\mathbb C(\lambda(g_1))\), which again is a field with no nontrivial projections.
Thus \(p\notin R_G\) in both cases.

For part 3, when \(T_j\in\mathcal S_1(H)\) and \(x\in\mathcal M\), left multiplication by \(x\) commutes with \(\rho(X_j)\) and \(xT_j\in\mathcal S_1(H)\), so cyclicity of \(\operatorname{Tr}\) on \([\rho(X_j),xT_j]\) gives \(\operatorname{Tr}(x\,\partial_S(T))=\sum_{j=1}^d\operatorname{Tr}([\rho(X_j),xT_j])=0\).
If \(\partial_S(T)=\Theta(\xi\otimes\eta^*)\) (\(\zeta\mapsto\langle\eta,\zeta\rangle\xi\)), then \(\langle\eta,x\xi\rangle=\operatorname{Tr}(x\,\Theta(\xi\otimes\eta^*))=0\) for all \(x\in\mathcal M\), which is the asserted orthogonality (compare [C157 v1](../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking)); at \(x=1\), \(\operatorname{Tr}(P_\Omega)=1\ne 0\) excludes \(P_\Omega\).
\(\square\)

### Proposition 3 (Bounded-dual trace-class uniqueness and fixed-denominator Besov-Hankel transition)

1. Let \((\mathcal M,\tau)\) be a finite tracial von Neumann algebra and let \(X=(X_1,\ldots,X_d)\in\mathcal M^d\) admit bounded operators \(B_1,\ldots,B_d\in\mathcal B(H)\) satisfying the dual-system relations \([X_j,B_i]=\delta_{ij}P_\Omega\) (\(1\le i,j\le d\)).
   For every \(s,a,b,t\in\mathcal M\) and every trace-class solution \(T=(T_1,\ldots,T_d)\in\mathcal S_1(H)^d\) of \(\partial_S(T)=sP_\Omega b-aP_\Omega t\), one has
   \[
    T_i=sB_i b-aB_i t
    \qquad(1\le i\le d).
    \tag{6}
   \]
   In particular, \(\ker\partial_S\cap\mathcal S_1(H)^d=\{0\}\), so \(\Delta_1(X)=d\) in the meromorphic evaluation sense of [AMTS26-U001](../audits/literature/AMTS26/Yin_U001.md#meromorphic-evaluation) (whereas without bounded duals, \(\Delta(X)=d\) can coexist with a nonzero trace-class homogeneous cycle \(\Delta_1(X)<d\) as in [AMTS26-U001](../audits/literature/AMTS26/Yin_U001.md#strict-separation)).
2. On \(G=\mathbb Z=\langle g_1\rangle\) (\(\mathcal M=\mathcal N(\mathbb Z)\cong L^\infty(\mathbb T)\), \(s=t=1\)), let \(P_+\) denote the orthogonal projection from \(L^2(\mathbb T)\) onto the Hardy space \(H^2(\mathbb T)\).
   For every \(\varphi\in L^\infty(\mathbb T)\) and every two-sided ideal \(\mathcal J\subseteq\mathcal K(\ell^2(\mathbb Z))\) containing \(\mathcal F(\ell^2(\mathbb Z))\), there exists \(T\in\mathcal J\) satisfying \([\rho(g_1),T]=P_e\varphi-\varphi P_e\) if and only if the Hankel-type commutator \([M_\varphi,P_+]\) belongs to \(\mathcal U\mathcal J\mathcal U^*\) on \(L^2(\mathbb T)\) (in which case \(T\) is unique).
   In particular, for every \(1\le p<\infty\) (and any \(0<p<1\) when \(\mathcal J=\mathcal S_p\)),
   \[
    \exists\,T\in\mathcal S_p(\ell^2(\mathbb Z))\text{ with }[\rho(g_1),T]=P_e\varphi-\varphi P_e
    \quad\Longleftrightarrow\quad
    \varphi\in B^{1/p}_{p,p}(\mathbb T)\cap L^\infty(\mathbb T).
    \tag{7}
   \]

*Proof.*
For part 1, put \(\widetilde B_i:=JB_i^*J\in\mathcal B(H)\).
Using \(JX_j^*J=\rho(X_j)\) and \(JP_\Omega J=P_\Omega\) gives \([\widetilde B_i,\rho(X_j)]=J(B_i^*X_j^*-X_j^*B_i^*)J=J([X_j,B_i])^*J=\delta_{ij}P_\Omega\).
Fix \(1\le i\le d\) and arbitrary \(L,R\in\mathcal M\), and set \(W:=R\widetilde B_i L\in\mathcal B(H)\).
Since \(L,R\) commute with \(\rho(X_j)\) and \(T_j W\in\mathcal S_1(H)\), trace cyclicity \(\operatorname{Tr}([\rho(X_j),T_j W])=0\) gives
\[
 \operatorname{Tr}\bigl(\partial_S(T)W\bigr)
 =\sum_{j=1}^d\operatorname{Tr}\bigl(T_j[W,\rho(X_j)]\bigr)
 =\sum_{j=1}^d\operatorname{Tr}\bigl(T_j R[\widetilde B_i,\rho(X_j)]L\bigr)
 =\operatorname{Tr}(T_i RP_\Omega L)
 =\bigl\langle L^*\Omega,\,T_i(R\Omega)\bigr\rangle,
\]
where the last step uses \((A xP_\Omega y)\zeta=\langle y^*\Omega,\zeta\rangle A(x\Omega)\) and \(\operatorname{Tr}(A xP_\Omega y)=\langle y^*\Omega,A(x\Omega)\rangle\) for any \(A\in\mathcal B(H)\) and \(x,y\in\mathcal M\).
On the other hand, applying the same rank-one trace formula and \(\langle\xi,J\eta\rangle=\langle\eta,J\xi\rangle\) to \(\operatorname{Tr}(W\,xP_\Omega y)\) yields
\[
 \operatorname{Tr}\bigl(R\widetilde B_i L\,xP_\Omega y\bigr)
 =\bigl\langle R^*y^*\Omega,\,JB_i^*J(Lx\Omega)\bigr\rangle
 =\bigl\langle B_i^*J(Lx\Omega),\,J(R^*y^*\Omega)\bigr\rangle
 =\bigl\langle x^*L^*\Omega,\,B_i(yR\Omega)\bigr\rangle
 =\bigl\langle L^*\Omega,\,(xB_i y)(R\Omega)\bigr\rangle.
\]
Subtracting \((x,y)=(a,t)\) from \((x,y)=(s,b)\) gives \(\langle L^*\Omega,T_i(R\Omega)\rangle=\langle L^*\Omega,(sB_i b-aB_i t)(R\Omega)\rangle\) for all \(L,R\in\mathcal M\), and density of \(\mathcal M\Omega\) in \(H\) proves (6); setting \(s=a=b=t=0\) gives \(\ker\partial_S\cap\mathcal S_1(H)^d=\{0\}\).

For part 2, transport to \(L^2(\mathbb T)\) via \(\mathcal U\) from Proposition 2, so \(\rho(g_1)\) becomes \(M_z\) (\(z(\theta)=e^{\mathrm i\theta}\)), \(P_e\) becomes \(P_{e_0}\), and \(B_1:=-P_+M_{\bar z}\in\mathcal B(L^2(\mathbb T))\) satisfies \([M_z,B_1]=P_{e_0}\) (indeed \((M_z P_+M_{\bar z}-P_+)e_n\) vanishes for \(n\ne 0\) and equals \(-e_0\) at \(n=0\)).
Because \(M_z\) commutes with \(M_\varphi\), the Jacobi identity gives
\[
 \bigl[M_z,[B_1,M_\varphi]\bigr]
 =\bigl[[M_z,B_1],M_\varphi\bigr]+\bigl[B_1,[M_z,M_\varphi]\bigr]
 =[P_{e_0},M_\varphi]
 =P_{e_0}M_\varphi-M_\varphi P_{e_0}.
\]
Note that \([B_1,M_\varphi]=-[P_+,M_\varphi]M_{\bar z}=[M_\varphi,P_+]M_{\bar z}\), so \([B_1,M_\varphi]\in\mathcal U\mathcal J\mathcal U^*\) if and only if \([M_\varphi,P_+]\in\mathcal U\mathcal J\mathcal U^*\); this proves sufficiency.
Conversely, suppose \(T_0\in\mathcal U\mathcal J\mathcal U^*\subseteq\mathcal K(L^2(\mathbb T))\) satisfies \([M_z,T_0]=P_{e_0}M_\varphi-M_\varphi P_{e_0}=[M_z,[B_1,M_\varphi]]\).
Then \(T_0-[B_1,M_\varphi]\in\{M_z\}'=L^\infty(\mathbb T)\), so \(T_0-[B_1,M_\varphi]=M_\psi\) for some \(\psi\in L^\infty(\mathbb T)\).
Since \(P_+M_{\bar z}-M_{\bar z}P_+=-e_{-1}\otimes e_0^*\) has rank one, multiplying by \(M_z\) places \(M_{z\psi}-[M_\varphi,P_+]\) inside \(\mathcal K(L^2(\mathbb T))\).
With \(P_-:=I-P_+\), we have \(P_+[M_\varphi,P_+]P_+=0=P_-[M_\varphi,P_+]P_-\), whence \(P_+M_{z\psi}P_+\in\mathcal K(H^2(\mathbb T))\) and \(P_-M_{z\psi}P_-\in\mathcal K(P_-L^2(\mathbb T))\).
For every \(k\ge 0\) and \(N\ge 1\), \(M_z^N e_0=e_N\rightharpoonup 0\) and \(M_z^N e_k=e_{k+N}\rightharpoonup 0\) weakly in \(H^2(\mathbb T)\), so compactness of \(P_+M_{z\psi}P_+\) forces \(\widehat{z\psi}(k)=\langle e_k,M_{z\psi}e_0\rangle=\langle e_{k+N},P_+M_{z\psi}P_+e_N\rangle\to 0\); symmetrically, \(e_{-1-N}\rightharpoonup 0\) in \(P_-L^2(\mathbb T)\) forces \(\widehat{z\psi}(-m)=0\) for all \(m\ge 1\).
Thus \(z\psi=0\), \(\psi=0\), and \(T_0=[B_1,M_\varphi]=[M_\varphi,P_+]M_{\bar z}\in\mathcal U\mathcal J\mathcal U^*\).
Finally, Theorem 5.3 of [Pel24-U001](../audits/literature/Pel24/Yin_U001.md#pel24-u001) identifies \([M_\varphi,P_+]\in\mathcal S_p(L^2(\mathbb T))\) (\(0<p<\infty\)) with \(\varphi\in B^{1/p}_{p,p}(\mathbb T)\), proving (7).
\(\square\)

### Proposition 4 (Vacuum-projection phase transitions and harmonic \(L^2\)-cycle defects on discrete groups)

Let \(G=\langle S\rangle\) (\(S=\{g_1,\ldots,g_d\}\), \(d\ge 1\)) be a finitely generated discrete group and \(H=\ell^2(G)\).

1. For every two-sided ideal \(\mathcal J\triangleleft\mathcal B(H)\), \(P_e\in\partial_S(\mathcal J^d)\) if and only if \(\Theta(\mathcal N(G)\otimes_{\mathbb C}\mathcal N(G))\subseteq\partial_S(\mathcal J^d)\); whenever this holds, every \(u=s^{-1}a=bt^{-1}\in U_G\) (\(s,a,b,t\in\mathcal N(G)\)) trivially satisfies \(sP_e b-aP_e t\in\partial_S(\mathcal J^d)\).
2. Membership of \(P_e\) in \(\partial_S(\mathcal J^d)\) obeys the following sharp classification:
   - At \(p=1\): \(P_e\notin\partial_S(\mathcal S_1(H)^d)\) for every group \(G\).
   - On \(G=\mathbb Z\): \(P_e\notin\partial_S(\mathcal K(\ell^2(\mathbb Z)))\), and hence \(P_e\notin\partial_S(\mathcal S_p(\ell^2(\mathbb Z)))\) for all \(1\le p<\infty\).
   - On \(G=\mathbb Z^D\) (\(D\ge 2\)) with standard basis \(S=\{e_1,\ldots,e_D\}\): \(P_e\in\partial_S(\mathcal K(\ell^2(\mathbb Z^D))^D)\) for every \(D\ge 2\), whereas for \(1\le p<\infty\),
     \[
      P_e\in\partial_S\bigl(\mathcal S_p(\ell^2(\mathbb Z^D))^D\bigr)
      \quad\Longleftrightarrow\quad
      p>\frac{D}{D-1}.
      \tag{8}
     \]
   - On every finitely generated non-amenable group \(G=\langle S\rangle\): \(P_e\in\partial_S(\mathcal S_p(\ell^2(G))^d)\) for every \(1<p<\infty\), and \(P_e\in\partial_S(\mathcal K(\ell^2(G))^d)\).
3. For homogeneous cycles \(\partial_S(T)=0\) on an infinite finitely generated group \(G=\langle S\rangle\):
   - The Hilbert--Schmidt kernel \(\ker(\partial_S|_{\mathcal S_2(H)^d})\) is a closed \(\mathcal N(G)\bar\otimes\mathcal N(G)^{\mathrm{op}}\)-submodule of \(\mathcal S_2(H)^d\cong L^2(\mathcal N(G)\bar\otimes\mathcal N(G)^{\mathrm{op}})^d\) whose Murray--von Neumann dimension ([CS05-U001](../audits/literature/CS05/Yin_U001.md#cs05-u001), `CS05` Definition 2.10) satisfies
     \[
      \dim_{\mathcal N(G)\bar\otimes\mathcal N(G)^{\mathrm{op}}}\ker\bigl(\partial_S|_{\mathcal S_2(H)^d}\bigr)=d-1,
      \qquad
      \dim_{\mathcal N(G)\bar\otimes\mathcal N(G)^{\mathrm{op}}}\!\Bigl(\ker\bigl(\partial_S|_{\mathcal S_2(H)^d}\bigr)\ominus\overline{\ker\bigl(\partial_S|_{\mathcal F(H)^d}\bigr)}^{\mathcal S_2}\Bigr)
      =\Delta\bigl(\lambda(g_1),\ldots,\lambda(g_d)\bigr)-1.
      \tag{9}
     \]
   - On the free group \(F_d\) (\(d\ge 2\)) with free basis \(S\): \(\ker\partial_S\cap\mathcal S_1(\ell^2(F_d))^d=\{0\}\), whereas \(\ker\partial_S\cap\mathcal S_p(\ell^2(F_d))^d\ne\{0\}\) for every \(1<p<\infty\) (including \(p=2\)) and \(\ker\partial_S\cap\mathcal K(\ell^2(F_d))^d\ne\{0\}\).
   - For \(d=1\) and any bounded normal operator \(X_1\in\mathcal M\) whose scalar spectral measure \(\tau\circ E_{X_1}\) is atomless (in particular \(G=\mathbb Z\)), \(\ker\partial_S\cap\mathcal K(H)=\{0\}\).

*Proof.*
For part 1, if \(P_e=\sum_{j=1}^d[\rho(g_j),T_j^{(0)}]\) with \(T_j^{(0)}\in\mathcal J\), then for any \(v,w\in\mathcal N(G)\) (acting on \(H\) by left multiplication, hence commuting with \(\rho(g_j)\)), \(vT_j^{(0)}w\in\mathcal J\) and \(\sum_{j=1}^d[\rho(g_j),vT_j^{(0)}w]=vP_e w=\Theta(v\otimes w)\); linearity spans \(\Theta(\mathcal N(G)\otimes_{\mathbb C}\mathcal N(G))\), and the converse takes \(v=w=1\).

For part 2, the \(p=1\) exclusion is Proposition 2(3).
For any \(T_j\in\mathcal B(H)\), put \(S_j:=T_j\rho(g_j)\), which preserves membership and norms in \(\mathcal K(H)\) and every \(\mathcal S_p(H)\) and satisfies \([\rho(g_j),T_j]=\rho(g_j)S_j\rho(g_j)^{-1}-S_j\).
On the one hand, if \(S_j\) is chosen diagonal in the group basis, \(S_j\delta_y:=f_j(y)\delta_y\) (\(\|S_j\|_{\mathcal S_p}=\|f_j\|_{\ell^p(G)}\), \(S_j\in\mathcal K(H)\iff f_j\in c_0(G)\)), then
\[
 \partial_S(T)\delta_y=\sum_{j=1}^d\bigl(f_j(y g_j^{-1})-f_j(y)\bigr)\delta_y
 \qquad(y\in G).
 \tag{10}
\]
On the other hand, for any finitely supported \(\psi:G\to\mathbb C\), the diagonal finite-rank operator \(M_\psi\delta_y:=\psi(y)\delta_y\) satisfies \(\rho(g_j)^{-1}M_\psi\rho(g_j)-M_\psi=M_{\nabla_j\psi}\) with \((\nabla_j\psi)(y):=\psi(y g_j)-\psi(y)\), so trace cyclicity against \(M_\psi\in\mathcal F(H)\) forces every solution \(T\) of \(\partial_S(T)=P_e\) to obey
\[
 \psi(e)=\operatorname{Tr}(P_e M_\psi)=\sum_{j=1}^d\operatorname{Tr}(S_j M_{\nabla_j\psi}).
 \tag{11}
\]
On \(G=\mathbb Z\) (\(g_1=1\)), suppose \(P_e=[\rho(1),T_1]\) with \(T_1\in\mathcal K(\ell^2(\mathbb Z))\).
For integers \(R,N\ge 2\), set \(\psi_{R,N}(n):=1\) for \(|n|\le R\), \(1-(|n|-R)/N\) for \(R<|n|<R+N\), and \(0\) for \(|n|\ge R+N\).
Letting \(Q_R\) project onto \(\ell^2(\{n:|n|<R\})\), \(\nabla_1\psi_{R,N}\) vanishes on \(\{|n|<R\}\) and satisfies \(\|\nabla_1\psi_{R,N}\|_{\ell^1(\mathbb Z)}=2\), so (11) gives \(1=\operatorname{Tr}((I-Q_R)S_1(I-Q_R)M_{\nabla_1\psi_{R,N}})\le 2\|(I-Q_R)S_1(I-Q_R)\|\to 0\) as \(R\to\infty\), a contradiction.

On \(G=\mathbb Z^D\) (\(D\ge 2\)), suppose first that \(1<p\le\tfrac{D}{D-1}\), so the dual exponent \(q=\tfrac{p}{p-1}\) satisfies \(q\ge D\).
When \(q>D\), \(\psi_N(y):=\max(0,1-\|y\|_1/N)\in c_{00}(\mathbb Z^D)\) satisfies \(\psi_N(0)=1\) and \(\|\nabla_j\psi_N\|_{\ell^q(\mathbb Z^D)}\le(2N+1)^{D/q}N^{-1}\to 0\) as \(N\to\infty\), contradicting \(1\le\sum_{j=1}^D\|S_j\|_{\mathcal S_p}\|\nabla_j\psi_N\|_{\ell^q}\) from (11).
When \(q=D\) (\(p=\tfrac{D}{D-1}\)), take \(\psi_N(y):=\min\bigl(1,\max\bigl(0,\tfrac{\log(N^2/\max(1,\|y\|_\infty))}{\log N}\bigr)\bigr)\) (\(N\ge 3\)); \(\nabla_j\psi_N(y)\) vanishes outside \(N-1\le\|y\|_\infty\le N^2\), where \(|\nabla_j\psi_N(y)|\le 2/(\|y\|_\infty\log N)\), so summing over \(\ell^\infty\)-spheres of cardinality \(O(R^{D-1})\) gives \(\|\nabla_j\psi_N\|_{\ell^D(\mathbb Z^D)}^D\le C_D(\log N)^{-D}\sum_{R=N-1}^{N^2}R^{-1}=O((\log N)^{-(D-1)})\to 0\) since \(D\ge 2\), again contradicting (11).
Conversely, for \(D\ge 2\) and \(p>\tfrac{D}{D-1}\) (or \(\mathcal K(H)\)), put \(\lambda(\theta):=\sum_{k=1}^D 4\sin^2(\theta_k/2)\) on \([-\pi,\pi]^D\), \(p_t(n):=\int_{-\pi}^\pi e^{\mathrm i n\phi-4t\sin^2(\phi/2)}\tfrac{d\phi}{2\pi}\), and \(q_t(n):=p_t(n+1)-p_t(n)\) (\(t>0\), \(n\in\mathbb Z\)).
Shifting the periodic holomorphic contour to \(\phi=\theta+\mathrm i\sigma\operatorname{sgn}(n)\) with \(\sigma=\min(\tfrac{|n|}{4t},\tfrac{1}{2})\) for \(t\ge\tfrac{1}{2}\) and \(\sigma=\log(1+\tfrac{1}{2t})\) for \(0<t<\tfrac{1}{2}\) yields \(|p_t(n)|\le C_0(1+t)^{-1/2}e^{-\min(n^2/(8t),|n|/4)}\) and \(|q_t(n)|\le C_0 t^{-1}e^{-n^2/(16t)}\) (\(t\ge\tfrac{1}{2}\)), together with \(|q_t(n)|\le C_0(1+(2t)^{-1})^{-|n|}\) (\(0<t<\tfrac{1}{2}\), \(|n|\ge 1\)).
Integrating \(f_j(y):=\int_0^\infty q_t(y_j)\prod_{m\ne j}p_t(y_m)\,dt\) therefore converges absolutely and gives \(|f_j(y)|\le C_D(1+\|y\|_\infty)^{-(D-1)}\) for all \(y\in\mathbb Z^D\); hence \(f_j\in c_0(\mathbb Z^D)\) for all \(D\ge 2\) and \(\|f_j\|_{\ell^p(\mathbb Z^D)}^p\le C_D'\bigl(1+\sum_{R=1}^\infty R^{D-1}R^{-p(D-1)}\bigr)<\infty\) whenever \((p-1)(D-1)>1\), i.e., \(p>\tfrac{D}{D-1}\).
Moreover, \(\sum_{j=1}^D(f_j(y-e_j)-f_j(y))=\lim_{T\to\infty}\int_{[-\pi,\pi]^D}(1-e^{-T\lambda(\theta)})e^{\mathrm i y\cdot\theta}\tfrac{d\theta}{(2\pi)^D}=\delta_{y,0}\), so (10) gives \(\partial_S(T)=P_e\), proving (8).

For a finitely generated non-amenable group \(G=\langle S\rangle\), Følner's characterization gives \(\iota:=\inf_{\varnothing\ne F\Subset G}|F|^{-1}\sum_{j=1}^d|Fg_j^{-1}\triangle F|>0\).
For every \(\phi\in c_{00}(G)_+\) with \(\|\phi\|_2=1\), the layer-cake identity \(\phi(y)^2=\int_0^\infty\mathbf 1_{\{\phi^2>t\}}(y)\,dt\) and Cauchy--Schwarz give
\[
 \iota
 \le\sum_{j=1}^d\sum_{y\in G}\bigl|\phi(y g_j)^2-\phi(y)^2\bigr|
 \le 2\sqrt{d}\left(\sum_{j=1}^d\|\nabla_j\phi\|_2^2\right)^{1/2}.
\]
Let \(P_{\mathrm{RW}}:=\tfrac{1}{2d}\sum_{j=1}^d(\rho(g_j)+\rho(g_j^{-1}))\) and \(P_{\mathrm{lazy}}:=\tfrac{1}{2}(I+P_{\mathrm{RW}})\).
Since \(\|P_{\mathrm{RW}}\|_{\mathcal B(\ell^2(G))}\le 1\), \(P_{\mathrm{lazy}}\ge 0\) on \(\ell^2(G)\), and \(\langle\xi,P_{\mathrm{lazy}}\xi\rangle\le\langle|\xi|,P_{\mathrm{lazy}}|\xi|\rangle=1-\tfrac{1}{4d}\sum_{j=1}^d\|\nabla_j|\xi|\|_2^2\le 1-\tfrac{\iota^2}{16d^2}=:\rho_2<1\) for all \(\|\xi\|_2=1\), whence \(\|P_{\mathrm{lazy}}\|_{\mathcal B(\ell^2(G))}\le\rho_2<1\).
Because \(\|P_{\mathrm{lazy}}\|_{\ell^1\to\ell^1}\le 1\) and \(\|P_{\mathrm{lazy}}\|_{\ell^\infty\to\ell^\infty}\le 1\), Riesz--Thorin interpolation yields \(\|P_{\mathrm{lazy}}\|_{\ell^p(G)\to\ell^p(G)}\le\rho_2^{1-|1-2/p|}<1\) for every \(1<p<\infty\).
Thus \(u:=\tfrac{1}{2}\sum_{n=0}^\infty P_{\mathrm{lazy}}^n\delta_e\in\ell^p(G)\subseteq c_0(G)\) satisfies \((I-P_{\mathrm{RW}})u=2(I-P_{\mathrm{lazy}})u=\delta_e\), and setting \(f_j(y):=\tfrac{1}{2d}(u(y g_j)-u(y))\in\ell^p(G)\subseteq c_0(G)\) gives \(\sum_{j=1}^d(f_j(y g_j^{-1})-f_j(y))=((I-P_{\mathrm{RW}})u)(y)=\delta_{y,e}\), so (10) yields \(P_e\in\partial_S(\mathcal S_p(\ell^2(G))^d)\subseteq\partial_S(\mathcal K(\ell^2(G))^d)\).

For part 3, the Hilbert-space adjoint of \(\partial_S:\mathcal S_2(H)^d\to\mathcal S_2(H)\) is \(\delta_R(A):=([\rho(g_1)^{-1},A],\ldots,[\rho(g_d)^{-1},A])\), which is an \(\mathcal N(G)\bar\otimes\mathcal N(G)^{\mathrm{op}}\)-bimodule map.
If \(A\in\ker\delta_R\), bounded Fuglede's theorem for the unitary operators \(\rho(g_j)^{-1}\) gives \([\rho(g_j),A]=0\) for all \(j\), so \(A\in\rho(G)'=\lambda(\mathcal N(G))\); since \(G\) is infinite, any \(\lambda(x)\in\mathcal S_2(\ell^2(G))\) has \(\sum_{g\in G}\|x\delta_e\|_2^2<\infty\), forcing \(x=0\) and \(\ker\delta_R=\{0\}\).
Hence \(\dim_{\mathcal N(G)\bar\otimes\mathcal N(G)^{\mathrm{op}}}\overline{\operatorname{im}\delta_R}=1\) and \(\dim_{\mathcal N(G)\bar\otimes\mathcal N(G)^{\mathrm{op}}}\ker(\partial_S|_{\mathcal S_2^d})=d-1\); subtracting \(\dim_{\mathcal N(G)\bar\otimes\mathcal N(G)^{\mathrm{op}}}\overline{\ker(\partial_S|_{\mathcal F^d})}^{\mathcal S_2}=d-\Delta(\lambda(g_1),\ldots,\lambda(g_d))\) gives (9) (on amenable groups, \(\beta_1^{(2)}(G)=0\) and \(\Delta=1\), so the defect vanishes; compare [PT11-U001](../audits/literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology)).
On \(F_d\) (\(d\ge 2\)) with free basis \(g_1,\ldots,g_d\), Proposition 3(1) and the bounded tree duals of [MSY23-U005](../audits/literature/MSY23/Yin_U005.md#msy23-u005) Proposition 6.3 give \(\ker\partial_S\cap\mathcal S_1(\ell^2(F_d))^d=\{0\}\).
For \(1<p<\infty\), embed \(F_2=\langle g_1,g_2\rangle\le F_d\) (setting \(f_j:=0\) for \(j\ge 3\)), put \(f_1(e):=1\) and \(f_1(g_1^{-1}):=1\), and on the reduced-word subtrees \(T_+\) (words starting with \(g_1\)) and \(T_-\) (words starting with \(g_1^{-1}\)) assign magnitude \(3^{-|w|}\) across each of the three forward edges \((w,ws)\) (\(|ws|=|w|+1\)), oriented outward on \(T_+\) (\(f_j(w):=+3^{-|w|}\) for \(s=g_j\), \(f_j(wg_j^{-1}):=-3^{-|w|}\) for \(s=g_j^{-1}\)) and inward on \(T_-\) (signs reversed).
Then \(\sum_{j=1}^2(f_j(y g_j^{-1})-f_j(y))=0\) at every \(y\in F_d\), while \(\|f_1\|_p^p+\|f_2\|_p^p=2+2\sum_{n=1}^\infty 3^{(1-p)n}<\infty\), giving a nonzero cycle in \(\mathcal S_p(\ell^2(F_d))^d\subset\mathcal K(\ell^2(F_d))^d\).
Finally, for \(d=1\) and a bounded normal operator \(X_1\in\mathcal M\) with atomless scalar spectral measure, \(\rho(X_1)=JX_1^*J\) is also a bounded normal operator without eigenvalues; if \(C\in\mathcal K(H)\) satisfies \([\rho(X_1),C]=0\), bounded Fuglede's theorem makes \(C^*C\in\mathcal K(H)_+\) commute with \(\rho(X_1)\) and \(\rho(X_1)^*\), so any positive eigenvalue of \(C^*C\) would yield a finite-dimensional reducing subspace and an eigenvector for \(\rho(X_1)\) (compare [C_F0025](../claims/Yin_C_F0025_v1.md#yin_c_f0025)), forcing \(C=0\).
\(\square\)

<a id="strategic-consequences-for-s-a0013"></a>
## Consequence for the commutator strategy

Propositions 1--4 fix two methodological boundaries for [Yin_S_A0013](../strategies/Yin_S_A0013.md#current-allocation):

- **Finite complex rank in \(\partial_S(T)\) cannot be replaced by any Schatten or compact completion:** Proposition 2 shows that even passing from \(\mathcal F(\ell^2(G))\) to \(\bigcap_{0<r<\infty}\mathcal S_r(\ell^2(G))\subset\mathcal S_1(\ell^2(G))\) allows the zero-gap outer regularizer \(c\) to smooth measurable jump projections into rank-one outputs \((cq)P_e(pc)\), while Proposition 4 shows that for \(p>1\) on non-amenable groups (and \(p>\tfrac{D}{D-1}\) on \(\mathbb Z^D\), \(D\ge 2\)) even the unregularized vacuum projection \(P_e\) enters \(\partial_S(\mathcal S_p^d)\).
  Any analytic regularization of \(c\) in Entry Points 1 and 2 of [Yin_S_A0013](../strategies/Yin_S_A0013.md#current-allocation) must therefore track exact finite algebraic tensor rank (or quotient in \(U_G\otimes_{D_G}U_G\)) rather than merely bounding a Schatten norm of \(T_g\).
- **Homogeneous cycle quotienting must distinguish \(\overline{\ker(\partial_S|_{\mathcal F^d})}^{\mathcal S_2}\) from \(\ker(\partial_S|_{\mathcal S_2^d})\) when \(\beta_1^{(2)}(G)>0\):** By Proposition 4(3), on non-amenable groups such as \(G_{\mathrm{sc}}\) (where \(\beta_1^{(2)}(G_{\mathrm{sc}})>0\) by the HNN Mayer--Vietoris bound of [PT11-U001](../audits/literature/PT11/Yin_U001.md#presentations-and-weak-atiyah-splitting)), Hilbert--Schmidt cycles strictly exceed the closure of finite-rank relator cycles by Murray--von Neumann dimension \(\Delta-1=\beta_1^{(2)}(G)\), reinforcing the use of algebraic/affiliated Bass--Serre bimodule derivations rather than pure \(\mathcal S_2\)-orthogonal projections.
