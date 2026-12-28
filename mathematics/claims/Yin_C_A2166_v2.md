---
author: Yin
---

# Hopf-square three-web bridge identities, opposite-center hyperbolic fibers and two-pole fixed-factor pencils

Propagating affiliated relative inverses through spatial Schur--Hadamard compression on \(\ell^2(G)\) normally requires clearing denominators outside the group ring.
Lifting the \(*\)-regular closure \(R_G\) into \(R_{G\times G}\) through the three isomorphic subgroup inclusions \((g,e),(e,g),(g,g)\) replaces spatial compression by three exact \(*\)-regular ring homomorphisms that preserve relative inverses without clearing factors.
For central extensions over a countable torsion-free word-hyperbolic base, passing to the opposite-center fiber square \((C_h\times C_h)/\langle(z,z)\rangle\) similarly injects an untwisted copy of the hyperbolic base and its skew-field division closure into every central character fiber while cancelling opposite cocycle phases on the spatial diagonal.
On the universal fixed degree-\(0'\) regular factor \(P\) of [C2101](Yin_C_A2101_v1.md#statement), unconditional equality \(D_P=R_P\) collapses any failure of complex strong Atiyah on torsion-free groups—including failures restricted to irrational ranks—to a bounded self-adjoint projection in \(D_P\), giving an exact rank-one bounded free difference quotient on \(P*\mathbb Z\) and a two-pole scalar perturbation pencil over \(\mathbb C[P]\).

These reductions were established for Yin on 28 December 2026 UTC for [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract), and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S99](../strategies/Yin_S_A0099.md#route), [S48](../strategies/Yin_S_A0048.md#route), [S13](../strategies/Yin_S_A0013.md#route), and [S112](../strategies/Yin_S_A0112.md#route), and revised in `v2` following [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2166-v1-finding).

## Statement

For a countable group \(G\), write \(\mathcal N(G)\) for its left regular von Neumann algebra with canonical trace \(\tau_G(a)=\langle a\delta_e,\delta_e\rangle\), \(L^0(\mathcal N(G))\) for its \(*\)-algebra of affiliated operators, and \(D_G\subseteq R_G\subseteq L^0(\mathcal N(G))\) for the division closure and \(*\)-regular closure of \(\mathbb C[G]\).
Write \(X^{[-1]}\) for the Moore--Penrose relative inverse of \(X\in M_{m,n}(L^0(\mathcal N(G)))\), which inverts \(X\) between its right and left support projections and vanishes on the orthogonal complement of its closed range.
For \(X,Y\in\mathcal N(G)\) write \(X\odot Y=D_0^*(X\otimes Y)D_0\in\mathcal N(G)\), where \(D_0\delta_g=\delta_g\otimes\delta_g\) is the group-basis diagonal isometry.

1. **The Hopf-square three-web in \(R_{G\times G}\).**
   Let \(\iota_1,\iota_2,\Delta\colon G\hookrightarrow G\times G\) be the injective group homomorphisms \(\iota_1(g)=(g,e)\), \(\iota_2(g)=(e,g)\), and \(\Delta(g)=(g,g)\), with images \(G_1,G_2,G_\Delta\le G\times G\).
   * All three maps extend uniquely to unital, trace-preserving, measure-continuous injective \(*\)-homomorphisms \(L^0(\mathcal N(G))\hookrightarrow L^0(\mathcal N(G\times G))\) satisfying \(\iota_1(R_G),\iota_2(R_G),\Delta(R_G)\subseteq R_{G\times G}\), commuting entrywise with matrix relative inverses (\(\phi(X^{[-1]})=\phi(X)^{[-1]}\) for \(\phi\in\{\iota_1,\iota_2,\Delta\}\)), and obeying \([\iota_1(x),\iota_2(y)]=0\) for all \(x,y\in L^0(\mathcal N(G))\) and \(\Delta(s)=\iota_1(s)\iota_2(s)\) for all \(s\in G\).
   * For every \(u\in R_G\), there exist integers \(N\ge1\), \(M\ge2\), a row \(\tilde v=(1,\tilde v_2,\ldots,\tilde v_N)\in R_G^{1\times N}\), a constant column \(\gamma\in\mathbb C^N\), a relation matrix \(K=[e_1\ \ K_0]\in M_{N,M}(\mathbb C[G])\) with \(K_0=A_e+\sum_{s\in S}A_s s\) (\(S\subset G\setminus\{e\}\) finite, \(A_e,A_s\in M_{N,M-1}(\mathbb C)\)), and \(w=\binom{w_1}{w_0}=K^{[-1]}\gamma\in R_G^M\) such that \(\tilde v\gamma=u\), \(\tilde v K_0=0\), \(Kw=\gamma\), and inside \(R_{G\times G}\):
     \[
       \Delta(u)-\iota_1(u)=-\sum_{s\in S}\iota_1(\tilde v A_s s)\bigl(\iota_2(s)-1\bigr)\Delta(w_0),
       \qquad
       \Delta(u)-\iota_2(u)=-\sum_{s\in S}\iota_2(\tilde v A_s s)\bigl(\iota_1(s)-1\bigr)\Delta(w_0). \tag{1}
     \]
   * Let \(\mathbb E_{G_\Delta}\colon\mathcal N(G\times G)\to\mathcal N(G_\Delta)\) be the trace-preserving conditional expectation.
     Then \(\mathbb E_{G_\Delta}[\iota_1(X)\iota_2(Y)]=\Delta(X\odot Y)\) for all \(X,Y\in\mathcal N(G)\).
     If \(G\) is torsion-free and \(p=p^*=p^2\in R_G\) satisfies \(0<\tau_G(p)<1\), then \(E_{12}=\iota_1(p)\iota_2(1-p)\in R_{G\times G}\) is a self-adjoint projection satisfying \(\mathbb E_{G_\Delta}[E_{12}]=\Delta(p\odot(1-p))\in L^0(\mathcal N(G_\Delta))^\times\); consequently \(z\mapsto E_{12}\Delta(z)\) is injective on \(L^0(\mathcal N(G))\), and both \(E_{12}\Delta(p)\) and \(E_{12}\Delta(1-p)\) are nonzero in \(R_{G\times G}\).

2. **The opposite-center fiber square over a countable torsion-free word-hyperbolic base.**
   Let \(1\to\langle z\rangle\to C_h\to H_p\to 1\) be a central extension with infinite cyclic kernel \(\langle z\rangle\) over a countable torsion-free group \(H_p\), with normalized two-cocycle \(c\colon H_p\times H_p\to\mathbb Z\) (\(c(e,g)=c(g,e)=0\)) and section \(s\colon H_p\to C_h\) (\(s(e)=1\)) satisfying \(s(g)s(h)=z^{c(g,h)}s(gh)\).
   Define the opposite-center fiber-square group
   \[
     \widehat C_h=(C_h\times C_h)/\langle(z,z)\rangle.
   \]
   * The group \(\widehat C_h\) is countable and torsion-free, and if \(H_p\) is finitely presented then \(\widehat C_h\) is finitely presented.
     The maps \(\iota_1(x)=[(x,1)]\) and \(\iota_2(y)=[(1,y)]\) embed two elementwise-commuting copies of \(C_h\) into \(\widehat C_h\) with opposite central generator \(\zeta=[(z,1)]=[(1,z^{-1})]\in Z(\widehat C_h)\), while
     \[
       \delta_p\colon H_p\hookrightarrow\widehat C_h,\qquad \delta_p(g)=\bigl[(s(g),s(g))\bigr]=\iota_1(s(g))\,\iota_2(s(g))
     \]
     is an injective group homomorphism of the untwisted group \(H_p\) satisfying \(\delta_p(H_p)\cap\langle\zeta\rangle=\{1\}\).
   * At every \(t\in[0,1)\), let \((\mathcal N(H_p,\omega_t),\tau_t)\) be the twisted left regular von Neumann algebra on \(\ell^2(H_p)\) generated by \(u_g^{(t)}\delta_h=\omega_t(g,h)\delta_{gh}\), where \(\omega_t(g,h)=\exp(2\pi i\,t c(g,h))\) and \(\tau_t(T)=\langle T\delta_e,\delta_e\rangle\).
     The assignment \(\iota_1(z)\mapsto e^{2\pi i t}I\), \(\iota_1(s(g))\mapsto u_g^{(t)}\otimes I\), \(\iota_2(s(h))\mapsto I\otimes u_h^{(-t)}\) defines a unital \(*\)-representation of \(\mathbb C[\widehat C_h]\) into \(\mathcal N(H_p,\omega_t)\bar\otimes\mathcal N(H_p,\omega_{-t})\) whose restriction to \(\delta_p(\mathbb C[H_p])\) extends to a trace-preserving embedding of \(L^0(\mathcal N(H_p))\) into \(L^0(\mathcal N(H_p,\omega_t)\bar\otimes\mathcal N(H_p,\omega_{-t}))\); when \(H_p\) is word-hyperbolic, the embedded image \(\delta_p(D_{H_p})=\delta_p(R_{H_p})\) is a skew field in every fiber \(t\in[0,1)\).
   * For any nonzero projections \(P_t\in\mathcal N(H_p,\omega_t)\) and \(Q_{-t}\in\mathcal N(H_p,\omega_{-t})\) with closed ranges \(A_t,B_{-t}\subseteq\ell^2(H_p)\), their pointwise-product closed span \(A_t\cdot B_{-t}=\overline{\operatorname{span}}\{\xi\eta:\xi\in A_t,\ \eta\in B_{-t}\}\subseteq\ell^2(H_p)\) is invariant under untwisted right translations of \(H_p\) and satisfies
     \[
       \dim_{\mathcal N(H_p)}(A_t\cdot B_{-t})\ge\min\bigl\{1,\ \tau_t(P_t)+\tau_{-t}(Q_{-t})\bigr\}. \tag{2}
     \]

3. **Irrational-inclusive bounded rank-one free derivative and two-pole fixed-factor pencil.**
   Let \(P\) be the fixed two-generator torsion-free perfect group of word-problem degree \(0'\) from [C2101](Yin_C_A2101_v1.md#statement), which satisfies \(D_P=R_P\) unconditionally.
   Then complex strong Atiyah fails on the class of torsion-free groups if and only if there exists a self-adjoint projection \(h=h^*=h^2\in\mathcal N(P)\cap D_P\) with \(\theta=\tau_P(h)\in[1/2,65/128]\).
   For every such projection \(h\in\mathcal N(P)\cap D_P\):
   * On \(P*\langle u\rangle\cong P*\mathbb Z\), the bounded scalar element \(g_{12}=hu(1-h)\in\mathcal N(P*\mathbb Z)\cap D_{P*\mathbb Z}\) satisfies \(g_{12}^2=0\), \(\tau_{P*\mathbb Z}(g_{12}g_{12}^*)=\theta(1-\theta)>0\), and its affiliated relative free difference quotient \(\tilde\partial_u\colon R_{P*\mathbb Z}\to L^0\bigl(\mathcal N(P*\mathbb Z)\bar\otimes\mathcal N(P*\mathbb Z)^{\mathrm{op}}\bigr)\) of [C923](Yin_C_A0923_v1.md#statement) (extending \(\partial_u(g)=0\) for \(g\in P\) and \(\partial_u(u)=u\otimes1\)) is the bounded rank-one elementary tensor
     \[
       \tilde\partial_u(g_{12})=(hu)\otimes(1-h)^{\mathrm{op}}. \tag{3}
     \]
   * There exist an integer \(j\ge1\) and a block matrix
     \[
       B_0=\begin{pmatrix}A_0&\tilde b_0\\ \tilde c_0&\tilde d_0\end{pmatrix}\in M_{j+1}(\mathbb C[P])
     \]
     with \(A_0\in M_j(\mathbb C[P])\cap M_j(L^0(\mathcal N(P)))^\times\) strictly injective on \(\ell^2(P)^j\) and \(\tilde d_0-\tilde c_0 A_0^{-1}\tilde b_0=h\), such that the one-parameter identity-supported scalar perturbation \(B(\mu)=B_0-\mu E_{j+1,j+1}\in M_{j+1}(\mathbb C[P])\) (\(\mu\in\mathbb C\)) has kernel von Neumann dimensions \(\dim_P\ker B(0)=1-\theta\), \(\dim_P\ker B(1)=\theta\), and \(\dim_P\ker B(\mu)=0\) for all \(\mu\in\mathbb C\setminus\{0,1\}\), with bounded corner resolvent
     \[
       e_{j+1}^*\bigl(B_0-\mu E_{j+1,j+1}\bigr)^{-1}e_{j+1}=\frac{h}{1-\mu}-\frac{1-h}{\mu}\qquad(\mu\in\mathbb C\setminus\{0,1\}). \tag{4}
     \]

## Argument

### The Hopf-square three-web

Because \(\iota_1,\iota_2,\Delta\colon G\hookrightarrow G\times G\) are injective group homomorphisms, each induces a unital trace-preserving \(*\)-inclusion \(\mathbb C[G]\hookrightarrow\mathbb C[G\times G]\).
By [C836 (1)](Yin_C_A0836_v1.md#inclusions), every unital trace-preserving inclusion of bounded tracial \(*\)-algebras induces a normal trace-preserving inclusion of their generated von Neumann algebras and extends by measure continuity to an injective \(*\)-homomorphism of affiliated rings preserving Borel spectral projections, polar decompositions, and matrix relative inverses.
Since \(R_G\) is generated from \(\mathbb C[G]\) by matrix additions, products, adjoints, and relative inverses, each \(\phi\in\{\iota_1,\iota_2,\Delta\}\) maps \(R_G\) into \(R_{G\times G}\) and commutes entrywise with \(X\mapsto X^{[-1]}\).
Because \(G_1\) and \(G_2\) commute elementwise in \(G\times G\), \(\iota_1(\mathbb C[G])\) and \(\iota_2(\mathbb C[G])\) commute; measure continuity of multiplication on \(L^0(\mathcal N(G\times G))\) extends \([\iota_1(x),\iota_2(y)]=0\) to all \(x,y\in L^0(\mathcal N(G))\), while \((s,s)=(s,e)(e,s)\) gives \(\Delta(s)=\iota_1(s)\iota_2(s)\).

Given \(u\in R_G\), fix a finite relative-inverse expression building \(u\) from \(\mathbb C[G]\) and let \(G_0\le G\) be the finitely generated subgroup generated by the union of the finite supports of all \(\mathbb C[G]\)-entries occurring in that expression.
By [C836 (1)](Yin_C_A0836_v1.md#inclusions) applied to \(\mathbb C[G_0]\hookrightarrow\mathbb C[G]\), \(u\) belongs to \(R_{G_0}\subseteq R_G\).
Equipping \(G_0\) with a finite generating list, [C137 (2)](Yin_C_A0137_v1.md#single-vector-vanishing-and-equation-1) supplies integers \(N,M'\ge1\), a row \(v=(1,v_2,\ldots,v_N)\in L^0(\mathcal N(G_0))^{1\times N}\), a constant column \(\gamma\in\mathbb C^N\), and a relation matrix \(K'=[e_1\ \ K'_0]\in M_{N,M'}(\mathbb C[G_0])\subseteq M_{N,M'}(\mathbb C[G])\) such that \(vK'=\epsilon'_1=(1,0,\ldots,0)\), \(u=v\gamma\), and \((I_N-K'(K')^{[-1]})\gamma=0\); if \(M'=1\), adjoining a single zero column sets \(M=2\) and \(K_0=0\in M_{N,1}(\mathbb C[G])\), while if \(M'\ge2\) we set \(M=M'\) and \(K=K'\).
Put \(\tilde v=\epsilon_1 K^{[-1]}=vKK^{[-1]}\in R_G^{1\times N}\) and \(w=\binom{w_1}{w_0}=K^{[-1]}\gamma\in R_G^M\).
Then \(\tilde v K=vKK^{[-1]}K=vK=\epsilon_1\), so \(\tilde v_1=1\) and \(\tilde v K_0=0\); also \(Kw=KK^{[-1]}\gamma=\gamma\) and \(\tilde v\gamma=vKK^{[-1]}\gamma=v\gamma=u\).
Applying \(\Delta\) to \(\gamma=e_1 w_1+K_0 w_0\) yields \(\gamma=e_1\Delta(w_1)+\Delta(K_0)\Delta(w_0)\) because \(\gamma\) and \(e_1\) have constant complex entries.
Left-multiplying by \(\Delta(\tilde v)-\iota_1(\tilde v)\) kills \(e_1\Delta(w_1)\) since \(\tilde v_1=1\), while \(\Delta(\tilde v)\Delta(K_0)=\Delta(\tilde v K_0)=0\) and \(\iota_1(\tilde v)\iota_1(K_0)=\iota_1(\tilde v K_0)=0\), leaving
\[
  \Delta(u)-\iota_1(u)=-\iota_1(\tilde v)\bigl(\Delta(K_0)-\iota_1(K_0)\bigr)\Delta(w_0).
\]
Expanding \(K_0=A_e+\sum_{s\in S}A_s s\) and substituting \(\Delta(s)-\iota_1(s)=\iota_1(s)(\iota_2(s)-1)\) proves the first identity in (1), and interchanging \(\iota_1\) with \(\iota_2\) proves the second.

For \(X,Y\in\mathcal N(G)\) and \(h\in G\), orthogonality of the group basis in \(L^2(\mathcal N(G\times G))\) gives
\[
  \tau_{G\times G}\bigl(\Delta(\lambda_h)^*\iota_1(X)\iota_2(Y)\bigr)
  =\tau_G(\lambda_h^*X)\tau_G(\lambda_h^*Y)
  =\langle X\delta_e,\delta_h\rangle\langle Y\delta_e,\delta_h\rangle
  =\langle D_0^*(X\otimes Y)D_0\delta_e,\delta_h\rangle
  =\tau_{G\times G}\bigl(\Delta(\lambda_h)^*\Delta(X\odot Y)\bigr),
\]
proving \(\mathbb E_{G_\Delta}[\iota_1(X)\iota_2(Y)]=\Delta(X\odot Y)\).
When \(G\) is torsion-free and \(p=p^*=p^2\in R_G\) satisfies \(0<\tau_G(p)<1\) (noting that every self-adjoint projection in \(L^0(\mathcal N(G))\) has spectrum in \(\{0,1\}\) and therefore lies in \(\mathcal N(G)\)), [C935 (3)](Yin_C_A0935_v1.md#a-torsion-free-group) gives \(\dim_G(\operatorname{im}(p)\cdot\operatorname{im}(1-p))\ge\min\{1,\tau_G(p)+\tau_G(1-p)\}=1\), so the positive operator \(p\odot(1-p)\in\mathcal N(G)_+\) has range support \(I\) and is an affiliated unit in \(L^0(\mathcal N(G))^\times\).
Therefore \(\mathbb E_{G_\Delta}[E_{12}]=\Delta(p\odot(1-p))\in L^0(\mathcal N(G_\Delta))^\times\).
If \(E_{12}\Delta(z)=0\) for some \(z\in L^0(\mathcal N(G))\), cutting \(z\) on the right by \(q_n=\mathbf 1_{[0,n]}(|z|)\in\mathcal N(G)\) gives \(E_{12}\Delta(zq_n)=0\), and applying the \(\mathcal N(G_\Delta)\)-bimodular expectation \(\mathbb E_{G_\Delta}\) gives \(\Delta(p\odot(1-p))\Delta(zq_n)=0\); affiliated invertibility forces \(zq_n=0\) for every \(n\) and hence \(z=0\).
In particular \(E_{12}\Delta(p)\ne0\) and \(E_{12}\Delta(1-p)\ne0\).

### The opposite-center fiber square and twisted-to-untwisted Kneser inequality

In \(C_h\times C_h\), put \(Z_+=\langle(z,z)\rangle\le Z(C_h\times C_h)\).
If \((x,y)^n=(z^k,z^k)\in Z_+\) for some \((x,y)\in C_h\times C_h\) and \(n\ge1\), projection to the torsion-free quotient \(H_p\times H_p\) forces \(x=z^a\) and \(y=z^b\) with \(a,b\in\mathbb Z\), whence \(na=k=nb\) gives \(a=b\) and \((x,y)=(z,z)^a\in Z_+\); thus \(\widehat C_h=(C_h\times C_h)/Z_+\) is countable and torsion-free.
When \(H_p\) is finitely presented, \(C_h\) is finitely presented as a central extension of a finitely presented group by \(\mathbb Z\), so \(C_h\times C_h\) and its single-relator quotient \(\widehat C_h\) are finitely presented.
Moreover \((x,1)\in Z_+\implies x=1\) and \((1,y)\in Z_+\implies y=1\), so \(\iota_1,\iota_2\colon C_h\hookrightarrow\widehat C_h\) are injective and elementwise commuting with \(\iota_1(z)=[(z,1)]=[(1,z^{-1})]=\iota_2(z)^{-1}=\zeta\).
For \(g,h\in H_p\),
\[
  \delta_p(g)\delta_p(h)=\bigl[(z^{c(g,h)}s(gh),z^{c(g,h)}s(gh))\bigr]=\bigl[(z,z)^{c(g,h)}(s(gh),s(gh))\bigr]=\delta_p(gh),
\]
and \(\delta_p(g)=\zeta^k=[(z^k,1)]\) projects in the second coordinate to \(g=1\) and hence \(k=0\), proving that \(\delta_p\colon H_p\hookrightarrow\widehat C_h\) is injective with \(\delta_p(H_p)\cap\langle\zeta\rangle=\{1\}\).

At \(t\in[0,1)\), every element \([(z^m s(g),z^n s(h))]=\iota_1(z)^{m-n}\iota_1(s(g))\iota_2(s(h))\) of \(\widehat C_h\) has a well-defined unitary image \(e^{2\pi i(m-n)t}(u_g^{(t)}\otimes u_h^{(-t)})\), while \((u_g^{(t)}\otimes u_g^{(-t)})(u_h^{(t)}\otimes u_h^{(-t)})=\omega_t(g,h)\omega_{-t}(g,h)(u_{gh}^{(t)}\otimes u_{gh}^{(-t)})=u_{gh}^{(t)}\otimes u_{gh}^{(-t)}\) and \((\tau_t\otimes\tau_{-t})(u_g^{(t)}\otimes u_g^{(-t)})=\delta_{g,e}=\tau_{H_p}(\lambda_g)\).
By [C836 (1)](Yin_C_A0836_v1.md#inclusions), \(\lambda_g\mapsto u_g^{(t)}\otimes u_g^{(-t)}\) extends to a trace-preserving embedding \(L^0(\mathcal N(H_p))\hookrightarrow L^0(\mathcal N(H_p,\omega_t)\bar\otimes\mathcal N(H_p,\omega_{-t}))\).
When \(H_p\) is torsion-free word-hyperbolic (hence finitely generated), every finite matrix \(B\in M_n(\mathbb C[H_p])\) has its von Neumann rank realized by the trace of a matrix projection in \(M_m(C_r^*(H_p))\) by [BMM26, Theorem B](../audits/literature/BMM26/Yin_U001.md#bmm26-u001), that trace is an integer by [C1162](Yin_C_A1162_v1.md#statement) and [C1163 (3)](Yin_C_A1163_v1.md#statement), and integer matrix ranks over \(\mathbb C[H_p]\) imply that \(D_{H_p}\) is a division ring satisfying \(D_{H_p}=R_{H_p}\) by [MSY23, Theorem 5.25](../audits/literature/MSY23/Yin_U005.md#theorem-525-the-complete-equivalence) and [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected).

To establish (2), take nonzero projections \(P_t\in\mathcal N(H_p,\omega_t)\) and \(Q_{-t}\in\mathcal N(H_p,\omega_{-t})\).
On \(\ell^2(H_p)\), define \(\tilde R_g^{(t)}\delta_h=\omega_t(h,g)\delta_{hg}\) for \(g,h\in H_p\).
By the two-cocycle identity \(\omega_t(x,h)\omega_t(xh,g)=\omega_t(x,hg)\omega_t(h,g)\), every \(u_x^{(t)}\) commutes with every \(\tilde R_g^{(t)}\), and \(\mathcal N(H_p,\omega_t)=\{\tilde R_g^{(t)}:g\in H_p\}'\).
On the spatial diagonal \(D_0\delta_h=\delta_h\otimes\delta_h\), opposite phases cancel:
\[
  \bigl(\tilde R_g^{(t)}\otimes\tilde R_g^{(-t)}\bigr)D_0\delta_h=\omega_t(h,g)\omega_{-t}(h,g)(\delta_{hg}\otimes\delta_{hg})=D_0\rho_g\delta_h,
\]
where \(\rho_g\delta_h=\delta_{hg}\) is untwisted right translation on \(\ell^2(H_p)\).
Hence \(D_0^*(P_t\otimes Q_{-t})D_0\in\mathcal N(H_p)_+\) commutes with all \(\rho_g\), its closed range is \(R=A_t\cdot B_{-t}\), and its range projection \(L\in\mathcal N(H_p)\) is nonzero because \((D_0^*(P_t\otimes Q_{-t})D_0)(e,e)=\tau_t(P_t)\tau_{-t}(Q_{-t})>0\).

Lift the right shifts to genuine untwisted contravariant unitary representations of \(C_h\) on \(\ell^2(H_p)\) by setting
\[
  W_{z^m s(g)}^{(t)}=e^{2\pi i t m}\tilde R_g^{(t)},\qquad W_{z^m s(g)}^{(-t)}=e^{-2\pi i t m}\tilde R_g^{(-t)},\qquad W_{z^m s(g)}^{(0)}=\rho_g,
\]
which satisfy \(W_{\tilde g_2}^{(\bullet)}W_{\tilde g_1}^{(\bullet)}=W_{\tilde g_1\tilde g_2}^{(\bullet)}\) because \(\tilde R_{g_2}^{(t)}\tilde R_{g_1}^{(t)}\delta_h=\omega_t(g_1,g_2)\tilde R_{g_1 g_2}^{(t)}\delta_h=W_{s(g_1)s(g_2)}^{(t)}\delta_h\).
Because \(H_p\) is countable, let \((\xi_k,\eta_k)_{k\in H_p}\) be independent standard circular complex Gaussian variables of variance \(1\), and let \(\tilde g=z^m s(g)\in C_h\) act contravariantly on the sample space by \((\tilde g\cdot\xi)_k=e^{-2\pi i t m}\overline{\omega_t(k,g)}\xi_{kg}\) and \((\tilde g\cdot\eta)_k=e^{2\pi i t m}\overline{\omega_{-t}(k,g)}\eta_{kg}\), which preserves product Gaussian measure.
Put \(x_h(\omega)=\sum_k P_t(h,k)\xi_k(\omega)\) and \(y_h(\omega)=\sum_k Q_{-t}(h,k)\eta_k(\omega)\).
Comparing \(\langle P_t\tilde R_g^{(t)}\delta_k,\delta_{hg}\rangle=\langle\tilde R_g^{(t)}P_t\delta_k,\delta_{hg}\rangle\) gives \(\omega_t(k,g)P_t(hg,kg)=\omega_t(h,g)P_t(h,k)\), whence \(x_h(\tilde g\cdot\omega)=e^{-2\pi i t m}\overline{\omega_t(h,g)}x_{hg}(\omega)\) and \(y_h(\tilde g\cdot\omega)=e^{2\pi i t m}\omega_t(h,g)y_{hg}(\omega)\).
Consequently, for diagonal multiplication \(M_{y(\omega)}\) and \(M_{x(\omega)}\), opposite phases cancel on each product:
\[
  M_{y(\tilde g\cdot\omega)}P_t=W_{\tilde g}^{(0)*}\,M_{y(\omega)}P_t\,W_{\tilde g}^{(t)},\qquad
  M_{x(\tilde g\cdot\omega)}Q_{-t}=W_{\tilde g}^{(0)*}\,M_{x(\omega)}Q_{-t}\,W_{\tilde g}^{(-t)}\qquad(\tilde g\in C_h).
\]
Equipping bounded measurable operator fields on \(\ell^2(H_p)\oplus\ell^2(H_p)\) (under \(W_{\tilde g}^{(t)}\oplus W_{\tilde g}^{(-t)}\)) and \(\ell^2(H_p)\) (under \(W_{\tilde g}^{(0)}=\rho_g\)) with the faithful normal trace \(\operatorname{tr}(Z)=\mathbb E[Z_\omega(e,e)]\) summed over direct summands, the covariant row \(F_\omega=(M_{y(\omega)}P_t,\ M_{x(\omega)}Q_{-t})\) and an independent copy \(F'_\omega\) rotated by \(F_{\theta,\omega}=(\cos\theta)F_\omega+(\sin\theta)F'_\omega\) satisfy equations (5)--(8) of [C935](Yin_C_A0935_v1.md#rotating-an-independent-copy) verbatim.
On \(J_\epsilon=\{h\in H_p:|x_h|^2+|y_h|^2\ge\epsilon^2\}\), every column \((a,b)\) of \(K_\epsilon=(P_t\oplus Q_{-t})\wedge\pi_{\ker F}\wedge(J_\epsilon\oplus J_\epsilon)\) has the form \((xh,-yh)\) for a Hilbert--Schmidt diagonal multiplier \(h\) preserving \(\operatorname{im}T_\omega\), so every nonzero finite level set \(S\) of \(h\) satisfies \(1_S R\subseteq R\) and is a union of right cosets of \(H_0=\langle g\in H_p:L(g,e)\ne0\rangle\le H_p\).
Because \(H_p\) is torsion-free, either \(|H_0|=\infty\) (forcing \(h=0\) and \(K_\epsilon=0\) for all \(\epsilon>0\), so \(\dim_{\mathcal N(H_p)}R\ge\operatorname{tr}(T)=\tau_t(P_t)+\tau_{-t}(Q_{-t})\)) or \(H_0=\{e\}\) (forcing \(L(g,e)=0\) for all \(g\ne e\), whence the nonzero projection \(L\in\mathcal N(H_p)\) equals \(I\) and \(\dim_{\mathcal N(H_p)}R=1\)).
In both cases (2) holds.

### Fixed-factor bounded projection and two-pole pencil

By [C2101 (1)](Yin_C_A2101_v1.md#the-factors) and its construction from [C414 (3)](Yin_C_A0414_v1.md#the-spectral-tests), complex strong Atiyah fails on the class of torsion-free groups if and only if some index \(e\) in C414 is successful, in which case \(G_e*\mathbb Z\hookrightarrow P\) supplies a bounded positive contraction \(x_e\in\mathcal N(P)_+\cap D_P\) whose kernel projection \(h=\pi_{\ker x_e}\in\mathcal N(P)\) has trace \(\theta=\tau_P(h)=\alpha_e\in[1/2,65/128]\) and belongs to \(R_P\).
Since \(D_P=R_P\) holds unconditionally on \(P\) by [C2101 (1)](Yin_C_A2101_v1.md#the-factors), we have \(h\in\mathcal N(P)\cap D_P\).
Conversely, if \(h\in\mathcal N(P)\cap D_P\) is a self-adjoint projection with \(\theta=\tau_P(h)\in[1/2,65/128]\), the affine Schur realization \(B(0)\in M_{j+1}(\mathbb C[P])\) constructed below has \(\dim_P\ker B(0)=1-\theta\notin\mathbb Z\), violating complex strong Atiyah on the torsion-free group \(P\).

On \(P*\langle u\rangle\cong P*\mathbb Z\), \(g_{12}=hu(1-h)\) lies in \(\mathcal N(P*\mathbb Z)\cap D_{P*\mathbb Z}\) and satisfies \(g_{12}^2=hu(1-h)hu(1-h)=0\).
By freeness of \(\langle u\rangle\) from \(\mathcal N(P)\) under \(\tau_{P*\mathbb Z}\), \(\tau_{P*\mathbb Z}(g_{12}g_{12}^*)=\tau_{P*\mathbb Z}(hu(1-h)u^{-1}h)=\tau_P(h)\tau_P(1-h)=\theta(1-\theta)>0\).
As established in [C923 (1)](Yin_C_A0923_v1.md#statement) applied to the closable relative free difference quotient \(\partial_u\colon\mathbb C[P*\mathbb Z]\to L^2\bigl(\mathcal N(P*\mathbb Z)\bar\otimes\mathcal N(P*\mathbb Z)^{\mathrm{op}}\bigr)\) (\(\partial_u(g)=0\) for \(g\in P\), \(\partial_u(u)=u\otimes1\), whose adjoint domain contains \(\mathbb C[P*\mathbb Z]\otimes\mathbb C[P*\mathbb Z]\) because \((\tau_{P*\mathbb Z}\otimes\tau_{P*\mathbb Z})(\partial_u(W))=0\) on every reduced word \(W\in P*\mathbb Z\)), the unique affiliated derivation extension \(\tilde\partial_u\) vanishes on \(\mathbb C[P]\) and hence on \(R_P\supseteq D_P\).
Applying the Leibniz rule to \(g_{12}=hu(1-h)\) with \(\tilde\partial_u(h)=\tilde\partial_u(1-h)=0\) and \(\tilde\partial_u(u)=u\otimes1\) gives (3).

Finally, because \(h\in D_P\) and \(P\) is two-generator, the affine Schur realization of [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) writes \(h=\tilde d_0-\tilde c_0 A_0^{-1}\tilde b_0\) for some integer \(j\ge0\), \(A_0\in M_j(\mathbb C[P])\cap M_j(L^0(\mathcal N(P)))^\times\), \(\tilde b_0\in(\mathbb C[P])^j\), \(\tilde c_0\in(\mathbb C[P])^{1\times j}\), and \(\tilde d_0\in\mathbb C[P]\); if \(j=0\), adjoining a \(1\times 1\) identity pivot \(\operatorname{diag}(1,\tilde d_0)\) achieves \(j=1\ge1\) with \(\tilde b_0=0,\tilde c_0=0\).
For \(B(\mu)=B_0-\mu E_{j+1,j+1}=\begin{pmatrix}A_0&\tilde b_0\\ \tilde c_0&\tilde d_0-\mu\end{pmatrix}\), block triangular factorization in \(M_{j+1}(L^0(\mathcal N(P)))\),
\[
  \begin{pmatrix}I_j&0\\ -\tilde c_0 A_0^{-1}&1\end{pmatrix}B(\mu)\begin{pmatrix}I_j&-A_0^{-1}\tilde b_0\\ 0&1\end{pmatrix}
  =\begin{pmatrix}A_0&0\\ 0&h-\mu\end{pmatrix}, \tag{5}
\]
uses invertible unitriangular factors over \(L^0(\mathcal N(P))\).
Since \(A_0\in M_j(L^0(\mathcal N(P)))^\times\) has zero kernel on \(\ell^2(P)^j\) and dense range, \(\dim_P\ker B(\mu)=\dim_P\ker(h-\mu)\), which equals \(1-\theta\) at \(\mu=0\), \(\theta\) at \(\mu=1\), and \(0\) for all \(\mu\in\mathbb C\setminus\{0,1\}\).
For every \(\mu\in\mathbb C\setminus\{0,1\}\), \((h-\mu)^{-1}=\frac{h}{1-\mu}-\frac{1-h}{\mu}\in\mathcal N(P)\), and inverting (5) gives \(e_{j+1}^*B(\mu)^{-1}e_{j+1}=(h-\mu)^{-1}\), proving (4).

## Current assessment

[Selected decision](#decision-reviewed-hopf-fiber-bridges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:38 |
| status | open |
| reason | Initial formulation in v1 before repairing the C137 support-subgroup step, countability of H_p, MSY23/C131 v1 skew-field citation, and bounded von Neumann membership of x_e identified in R2134. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Earlier v1 statement](Yin_C_A2166_v1.md#statement) | Initial statement of (1)--(4). |
| argument | [Earlier v1 argument](Yin_C_A2166_v1.md#argument) | Initial proof inspected in R2134. |
| review | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2166-v1-finding) | Independent review of (1)--(4) identifying the four interface and quantifier repairs. |

### Decision repaired-v2

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:36 |
| status | open |
| reason | Applied all four interface and quantifier repairs identified in R2134; awaiting independent verification of v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Hopf-square three-web embeddings and bridge identity (1), opposite-center fiber-square untwisted hyperbolic embedding and Kneser inequality (2), and fixed-factor rank-one free derivative (3) and two-pole pencil (4). |
| argument | [Argument](#argument) | Complete proof via C836 affiliated inclusions, finitely generated C137 relation matrices, C935 Gaussian rotation lifted to the central extension, BMM26/C1163/MSY23 hyperbolic skew-field realization, and C2101/C131 v2 Schur complements. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Part 1 extending trace-preserving inclusions of bounded tracial star-algebras to affiliated rings preserving spectral projections and relative inverses. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Part 2 giving the single-vector vanishing relation matrix characterization of membership in the star-regular closure of a finitely generated group. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Torsion-free regular Kneser inequality (3) and covariant circular Gaussian rotation equations (5)--(8) on countable groups. |
| dependency | [BMM26 U001](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) | Theorem B realizing von Neumann ranks over word-hyperbolic groups by matrix projections over the reduced group C*-algebra. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Rapid-decay and projection tests on word-hyperbolic Cayley graphs. |
| dependency | [C1163](Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) | Equation (3) giving projection trace integrality on reduced group C*-algebras of torsion-free word-hyperbolic groups. |
| dependency | [MSY23 U005](../audits/literature/MSY23/Yin_U005.md#theorem-525-the-complete-equivalence) | Theorem 5.25 proving that integer polynomial-matrix von Neumann ranks imply that the division and rational closures form a division ring. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equality \(D_G=R_G\) whenever every element of \(D_G\) has its kernel projection in \(D_G\), in particular when \(D_G\) is a division ring. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine Schur-complement realization of scalar elements in the division closure over a finitely generated group. |
| dependency | [C2101](Yin_C_A2101_v1.md#decision-reviewed-pair-at-one-degree) | Fixed degree-0' torsion-free group P with unconditional equality \(D_P=R_P\) and equivalence (1) via C414 spectral tests. |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Spectral tests (3) and bounded positive-contraction formula in \(\mathcal N(G_e*\mathbb Z)_+\cap D_{G_e*\mathbb Z}\) realizing a failure nullity in \([1/2,65/128]\). |
| dependency | [C923](Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Part 1 extending closable derivations from a group algebra to its star-regular closure into the affiliated bimodule algebra. |
| support | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2166-v1-finding) | Prior isolated independent review of v1 motivating the four interface and quantifier repairs. |

### Decision reviewed-hopf-fiber-bridges

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:16 |
| status | proved |
| reason | Isolated independent gap-repair recheck R2135 verified all four interface and quantifier repairs and all twelve resolved dependencies, completing whole-argument independent coverage with R2134. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Hopf-square three-web embeddings and bridge identity (1), opposite-center fiber-square untwisted hyperbolic embedding and Kneser inequality (2), and fixed-factor rank-one free derivative (3) and two-pole pencil (4). |
| argument | [Argument](#argument) | Complete proof via C836 affiliated inclusions, finitely generated C137 relation matrices, C935 Gaussian rotation lifted to the central extension, BMM26/C1163/MSY23 hyperbolic skew-field realization, and C2101/C131 v2 Schur complements. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Part 1 extending trace-preserving inclusions of bounded tracial star-algebras to affiliated rings preserving spectral projections and relative inverses. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Part 2 giving the single-vector vanishing relation matrix characterization of membership in the star-regular closure of a finitely generated group. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Torsion-free regular Kneser inequality (3) and covariant circular Gaussian rotation equations (5)--(8) on countable groups. |
| dependency | [BMM26 U001](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) | Theorem B realizing von Neumann ranks over word-hyperbolic groups by matrix projections over the reduced group C*-algebra. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Rapid-decay and projection tests on word-hyperbolic Cayley graphs. |
| dependency | [C1163](Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) | Equation (3) giving projection trace integrality on reduced group C*-algebras of torsion-free word-hyperbolic groups. |
| dependency | [MSY23 U005](../audits/literature/MSY23/Yin_U005.md#theorem-525-the-complete-equivalence) | Theorem 5.25 proving that integer polynomial-matrix von Neumann ranks imply that the division and rational closures form a division ring. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equality \(D_G=R_G\) whenever every element of \(D_G\) has its kernel projection in \(D_G\), in particular when \(D_G\) is a division ring. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine Schur-complement realization of scalar elements in the division closure over a finitely generated group. |
| dependency | [C2101](Yin_C_A2101_v1.md#decision-reviewed-pair-at-one-degree) | Fixed degree-0' torsion-free group P with unconditional equality \(D_P=R_P\) and equivalence (1) via C414 spectral tests. |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Spectral tests (3) and bounded positive-contraction formula in \(\mathcal N(G_e*\mathbb Z)_+\cap D_{G_e*\mathbb Z}\) realizing a failure nullity in \([1/2,65/128]\). |
| dependency | [C923](Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Part 1 extending closable derivations from a group algebra to its star-regular closure into the affiliated bimodule algebra. |
| review | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2166-v2-finding) | Isolated independent whole-argument verification of v2 and all twelve declared dependencies. |
| support | [R2134](../audits/reviews/Yin_R_A2134_v1.md#c2166-v1-finding) | Initial isolated independent verification of unchanged proof steps. |
