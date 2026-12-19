---
author: Yin
---

# Simplified direct geodesic-convexity proof of the symmetric two-positive-matrix affine semicircular determinant theorem, Fock-space invertibility criterion and chiral/selfadjoint reductions

## Revision overview and proof-version status

Record kind: revised proof version of [Yin_C_F0531](Yin_C_F0531_v4.md#statement), implementing four substantive proof simplifications while preserving [Yin_C_F0531_v1](Yin_C_F0531_v1.md), [Yin_C_F0531_v2](Yin_C_F0531_v2.md), [Yin_C_F0531_v3](Yin_C_F0531_v3.md) and [Yin_C_F0531_v4](Yin_C_F0531_v4.md) untouched.
Date: 2026-12-19.
Related completed goal (not reopened): [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).

Compared with [Yin_C_F0531_v4](Yin_C_F0531_v4.md), this version introduces four substantive mathematical simplifications without abbreviating any step:

1. **(Purely algebraic log-convexity of $\mathcal D_\eta$.)** Replaces the complex-analysis Hadamard three-lines / maximum-modulus-principle argument in Proof of Part 1 with a four-line algebraic midpoint inequality $\|A^{1/2}TB^{1/2}\|_{2\to 2}^2=r(B^{1/2}T^*ATB^{1/2})=r(T^*ATB)\le\|T\|_{2\to 2}\|ATB\|_{2\to 2}$, proving the stronger log-convexity $\|M(t)\|_{2\to 2}\le\|M(0)\|_{2\to 2}^{1-t}\|M(1)\|_{2\to 2}^t$ on $[0,1]$.
2. **(Unified geodesic second-derivative identity.)** Replaces the duplicated second-derivative calculations for $\mathcal W_S$ and $\operatorname{Tr}_m(b_1+b_2)$ in Proof of Part 1 with one three-line identity on a finite-dimensional real Hilbert space for $\mathcal A(s):=e^{sH}+\Lambda$ ($H=H^*$, $\Lambda=\Lambda^*$, $\|\Lambda\|\le\theta<1$), yielding Equations (4) and (5) as two instances.
3. **(Unified Fock-space invertibility and two-sided minimizer-series criterion.)** Formulates the Fock-space factorization in Part 3 under its natural minimal hypothesis—invertible $g\in M_m(\mathbb C)$ with $a_0=g^{-1}+\rho(g)$ and $r(\Psi_g)<1$ (where $\Psi_g(x):=g\eta(x)g^*$)—simultaneously establishing bounded invertibility of $S$, $E_m(S^{-1})=g$, and both series $E_m((S^*S)^{-1})=(\operatorname{id}-\Psi_g)^{-1}(gg^*)$ and $E_m((SS^*)^{-1})=(\operatorname{id}-\widetilde\Psi_{g^*})^{-1}(g^*g)$ (where $\widetilde\Psi_{g^*}(x):=g^*\eta^*(x)g$). Both Part 3 `(ii) => (iii)` and Part (4.2) single-matrix critical-point uniqueness follow in two lines without repeating the Fock-space calculation.
4. **(Term-by-term regularized evaluation in Part (4.2).)** Replaces the Schur-complement determinant calculation and re-evaluation of the regularized primitive in Proof of Part (4.2) with a four-line term-by-term identification $\mathcal V_S(b_{2,\varepsilon})+\varepsilon^2\operatorname{Tr}_m b_{2,\varepsilon}=\mathcal V_{S^*}(b_{1,\varepsilon})+\varepsilon^2\operatorname{Tr}_m b_{1,\varepsilon}=\mathcal G_\varepsilon(b_{1,\varepsilon},b_{2,\varepsilon})=2m\log\Delta_\varepsilon(S)$ directly from $\det P_1^2=\det P_2^2$ in Equation (10).

## Statement

Let $(\mathcal M,\tau)$ be a finite von Neumann algebra with a faithful normal tracial state $\tau$, let $m\ge 1$ and $n\ge 0$ be integers, and for $n\ge 1$ let $s_1,\ldots,s_n\in\mathcal M$ be freely independent standard semicircular elements (with $\tau(s_j)=0$ and $\tau(s_j^2)=1$).
For arbitrary complex matrices $a_0,a_1,\ldots,a_n\in M_m(\mathbb C)$, define the affine semicircular pencil
\[
 S:=a_0\otimes 1_{\mathcal M}+\sum_{j=1}^n a_j\otimes s_j\in M_m(\mathcal M),
\]
where empty sums for $n=0$ denote $0$.
Write $\operatorname{Tr}_m$ for the unnormalized trace on $M_m(\mathbb C)$, $\operatorname{tr}_m:=\operatorname{Tr}_m/m$, $\varphi_m:=\operatorname{tr}_m\otimes\tau$, $E_m:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau$, $\Delta_m(x):=|\det x|^{1/m}$ for $x\in M_m(\mathbb C)$, and $\Delta(Y):=\Delta_{\varphi_m}(Y)\in[0,\infty)$ for the Fuglede--Kadison determinant on $M_m(\mathcal M)$ (with $\log 0:=-\infty$ and $\exp(-\infty):=0$).
For $\varepsilon>0$, put $\log\Delta_\varepsilon(S):=\frac12\varphi_m\log(S^*S+\varepsilon^2 1_m)=\frac12\varphi_m\log(SS^*+\varepsilon^2 1_m)$.
Equip $M_m(\mathbb C)$ with the complex Hilbert--Schmidt inner product $\langle x,y\rangle:=\operatorname{Tr}_m(x^*y)$, norm $\|x\|_{\mathrm{HS}}:=\langle x,x\rangle^{1/2}$ and real inner product $\langle x,y\rangle_{\mathbb R}:=\operatorname{Re}\operatorname{Tr}_m(x^*y)$, and write $\|T\|_{2\to 2}:=\sup_{\|x\|_{\mathrm{HS}}\le 1}\|T(x)\|_{\mathrm{HS}}$ for any complex-linear map $T:M_m(\mathbb C)\to M_m(\mathbb C)$.
Denote by $M_m(\mathbb C)_{\mathrm{sa}}$ the real vector space of Hermitian $m\times m$ matrices, by $M_m(\mathbb C)_{>0}$ its open cone of positive definite matrices, by $U(m)$ the unitary group, and by $GL_m(\mathbb C)$ the group of invertible $m\times m$ complex matrices.
For $c\in M_m(\mathbb C)_{>0}$, define $\mathcal C_c(x):=cxc$ (so $\mathcal C_c^{-1/2}=\mathcal C_{c^{-1/2}}$), and for $A,B\in M_m(\mathbb C)_{>0}$, write
\[
 A\# B:=A^{1/2}\bigl(A^{-1/2}BA^{-1/2}\bigr)^{1/2}A^{1/2}
\]
for their matrix geometric mean (the unique $C\in M_m(\mathbb C)_{>0}$ solving $CA^{-1}C=B$).
Define the coefficient maps on $M_m(\mathbb C)$ by
\[
 \eta(x):=\sum_{j=1}^n a_jxa_j^*,\qquad
 \eta^*(x):=\sum_{j=1}^n a_j^*xa_j,\qquad
 \rho(x):=\sum_{j=1}^n a_jxa_j,\qquad
 \rho^*(x):=\sum_{j=1}^n a_j^*xa_j^*,
\]
and write $\operatorname{cap}(\eta):=\inf_{b>0}\det\eta(b)/\det b$.
Decompose $S=S_1+iS_2$ into selfadjoint pencils $S_1:=\frac12(S+S^*)$ and $S_2:=\frac{1}{2i}(S-S^*)$.

### 1. Strict Hilbert--Schmidt domain, diffeomorphism $\Phi$, full $GL_m\times GL_m$ and $O(2)$ symmetry and geodesic convexity

Define the open strict Hilbert--Schmidt domain
\[
 \mathcal D_\eta:=\Bigl\{(c_1,c_2)\in M_m(\mathbb C)_{>0}^2:\bigl\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr\|_{2\to 2}<1\Bigr\},
\]
and for $(c_1,c_2)\in\mathcal D_\eta$, define the real-linear map $\mathcal S_{c_1,c_2}(Y):=c_1Yc_2+\rho(Y^*)$ on $M_m(\mathbb C)$.
Let $\Theta(X):=\sum_{j=1}^n B_jXB_j$ on $M_{2m}(\mathbb C)$ with $B_j:=\left(\begin{smallmatrix}0&a_j\\a_j^*&0\end{smallmatrix}\right)$, and $\mathcal B_\Theta:=\{c\in M_{2m}(\mathbb C)_{>0}:\mathcal C_c-\Theta\succ 0\text{ on }M_{2m}(\mathbb C)\}$.

1. **(Bipartite norm equality and geodesic log-convexity of $\mathcal D_\eta$.)** For every $c_1,c_2\in M_m(\mathbb C)_{>0}$ with $c:=\operatorname{diag}(c_1,c_2)$,
   \[
    \bigl\|\mathcal C_{c^{-1/2}}\Theta\mathcal C_{c^{-1/2}}\bigr\|_{2\to 2}
      =\lambda_{\max}\bigl(\mathcal C_{c^{-1/2}}\Theta\mathcal C_{c^{-1/2}}\bigr)
      =\bigl\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr\|_{2\to 2},
   \]
   so $\operatorname{diag}(c_1,c_2)\in\mathcal B_\Theta$ if and only if $(c_1,c_2)\in\mathcal D_\eta$.
   Moreover, $\mathcal D_\eta$ is geodesically convex in $M_m(\mathbb C)_{>0}^2$: for any $(c_1^{(0)},c_2^{(0)}),(c_1^{(1)},c_2^{(1)})\in\mathcal D_\eta$ and $k_j:=\log((c_j^{(0)})^{-1/2}c_j^{(1)}(c_j^{(0)})^{-1/2})\in M_m(\mathbb C)_{\mathrm{sa}}$, the product positive-cone geodesic $c_j(t):=(c_j^{(0)})^{1/2}e^{tk_j}(c_j^{(0)})^{1/2}$ ($j=1,2$) satisfies
   \[
    \bigl\|\mathcal C_{c_1(t)}^{-1/2}\eta\mathcal C_{c_2(t)}^{-1/2}\bigr\|_{2\to 2}
      \le\bigl\|\mathcal C_{c_1^{(0)}}^{-1/2}\eta\mathcal C_{c_2^{(0)}}^{-1/2}\bigr\|_{2\to 2}^{1-t}
         \bigl\|\mathcal C_{c_1^{(1)}}^{-1/2}\eta\mathcal C_{c_2^{(1)}}^{-1/2}\bigr\|_{2\to 2}^t
      <1
    \qquad (t\in[0,1],\;0^0:=1).
   \]
   In particular, $\mathcal D_\eta$ is nonempty, open and connected.
2. **(Real-analytic diffeomorphism onto $\mathcal D_\eta$.)** The map $\Phi:M_m(\mathbb C)_{>0}^2\to\mathcal D_\eta$ given by
   \[
    \Phi(b_1,b_2):=\Bigl(b_1^{-1}\#\bigl(1_m+\eta(b_2)\bigr),\;b_2^{-1}\#\bigl(1_m+\eta^*(b_1)\bigr)\Bigr)
   \]
   is a real-analytic diffeomorphism from $M_m(\mathbb C)_{>0}^2$ onto $\mathcal D_\eta$, whose inverse $\Psi_{\mathrm{inv}}:\mathcal D_\eta\to M_m(\mathbb C)_{>0}^2$ assigns to $(c_1,c_2)\in\mathcal D_\eta$ the unique solution $(b_1,b_2)$ of the linear system $c_1b_1c_1-\eta(b_2)=1_m$ and $c_2b_2c_2-\eta^*(b_1)=1_m$.
3. **(Inner invertibility, symmetries and geodesic convexity of the objectives.)** For every $(c_1,c_2)\in\mathcal D_\eta$ with $\theta:=\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\|_{2\to 2}<1$, the map $\mathcal S_{c_1,c_2}$ is selfadjoint for $\langle\cdot,\cdot\rangle_{\mathbb R}$ and satisfies
   \[
    (1-\theta)\bigl\|c_1^{1/2}Yc_2^{1/2}\bigr\|_{\mathrm{HS}}^2
      \le\langle Y,\mathcal S_{c_1,c_2}(Y)\rangle_{\mathbb R}
      \le(1+\theta)\bigl\|c_1^{1/2}Yc_2^{1/2}\bigr\|_{\mathrm{HS}}^2
    \qquad (Y\in M_m(\mathbb C)),
   \]
   hence is invertible on $M_m(\mathbb C)$.
   Put $h_{c_1,c_2}:=\mathcal S_{c_1,c_2}^{-1}(a_0)$, $Z_{b_1,b_2}:=h_{\Phi(b_1,b_2)}$, and
   \[
    \mathcal W_S(c_1,c_2):=\log\det c_1+\log\det c_2-m+\frac12\operatorname{Tr}_m\bigl(a_0^*h_{c_1,c_2}+h_{c_1,c_2}^*a_0\bigr).
   \]
   For every $g_1,g_2\in GL_m(\mathbb C)$, $(c_1,c_2)\in\mathcal D_{\eta_S}$ if and only if $(g_1c_1g_1^*,g_2c_2g_2^*)\in\mathcal D_{\eta_{g_1Sg_2^*}}$, and
   \[
    \mathcal W_{g_1Sg_2^*}(g_1c_1g_1^*,g_2c_2g_2^*)=\mathcal W_S(c_1,c_2)+\log|\det g_1|^2+\log|\det g_2|^2.
   \]
   For every $\theta\in\mathbb R$ and $u_1,u_2\in U(m)$,
   \[
    \mathcal W_{e^{i\theta}S}(c_1,c_2)=\mathcal W_S(c_1,c_2),\qquad
    \mathcal W_{S^*}(c_2,c_1)=\mathcal W_S(c_1,c_2),\qquad
    \mathcal W_{u_1Su_2^*}(u_1c_1u_1^*,u_2c_2u_2^*)=\mathcal W_S(c_1,c_2),
   \]
   with the same three identities holding for $\mathcal W_S\circ\Phi$ in $(b_1,b_2)$ (and hence full $O(2)$ invariance on $(S_1,S_2)$).
   Finally, along every product geodesic $\gamma(t)=(c_1(t),c_2(t))$ in $\mathcal D_\eta$ with $(b_1(t),b_2(t)):=\Psi_{\mathrm{inv}}(\gamma(t))$, one has $\frac{d^2}{dt^2}\mathcal W_S(\gamma(t))\ge 0$, and $\frac{d^2}{dt^2}\operatorname{Tr}_m(b_1(t)+b_2(t))>0$ whenever $\gamma$ is nonconstant.

### 2. Exact symmetric regularized minimum and symmetric determinant formulas

For every $\varepsilon>0$ and every $n\ge 0$, define on $M_m(\mathbb C)_{>0}^2$ (and via $\Psi_{\mathrm{inv}}$ on $\mathcal D_\eta$)
\[
 \mathcal G_\varepsilon(b_1,b_2):=\mathcal W_S\bigl(\Phi(b_1,b_2)\bigr)+\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_1+b_2),\qquad
 \widetilde{\mathcal G}_\varepsilon(c_1,c_2):=\mathcal G_\varepsilon\bigl(\Psi_{\mathrm{inv}}(c_1,c_2)\bigr).
\]
Then $\widetilde{\mathcal G}_\varepsilon$ is strictly geodesically convex on $\mathcal D_\eta$, has a unique critical point in $\mathcal D_\eta$ which is also its unique global minimizer, and satisfies
\[
 2m\log\Delta_\varepsilon(S)
   =\min_{b_1,b_2>0}\mathcal G_\varepsilon(b_1,b_2)
   =\min_{(c_1,c_2)\in\mathcal D_\eta}\widetilde{\mathcal G}_\varepsilon(c_1,c_2).
\]
The unique minimizer of $\mathcal G_\varepsilon$ on $M_m(\mathbb C)_{>0}^2$ is
\[
 (b_{1,\varepsilon},b_{2,\varepsilon})
   =\Bigl(E_m\bigl((SS^*+\varepsilon^2 1_m)^{-1}\bigr),\;E_m\bigl((S^*S+\varepsilon^2 1_m)^{-1}\bigr)\Bigr),
\]
and at $(c_{1,\varepsilon},c_{2,\varepsilon}):=\Phi(b_{1,\varepsilon},b_{2,\varepsilon})$ the inner solution is $Z_{b_{1,\varepsilon},b_{2,\varepsilon}}=h_{c_{1,\varepsilon},c_{2,\varepsilon}}=E_m((SS^*+\varepsilon^2 1_m)^{-1}S)$.

Sending $\varepsilon\downarrow 0$ yields, for all $n\ge 0$ (including $\Delta(S)=0$),
\[
 \log\Delta(S)=\frac1{2m}\inf_{(c_1,c_2)\in\mathcal D_\eta}\mathcal W_S(c_1,c_2)
   =\frac1{2m}\inf_{b_1,b_2>0}\mathcal W_S\bigl(\Phi(b_1,b_2)\bigr),
\]
and equivalently
\[
 \begin{aligned}
 \Delta(S)
   &=e^{-1/2}\inf_{b_1,b_2>0}
     \left[\frac{\det(1_m+\eta^*(b_1))\,\det(1_m+\eta(b_2))}{\det b_1\,\det b_2}\right]^{1/(4m)}
     \exp\!\left[\frac1{4m}\operatorname{Tr}_m\bigl(a_0^*Z_{b_1,b_2}+Z_{b_1,b_2}^*a_0\bigr)\right]\\
   &=e^{-1/2}\inf_{(c_1,c_2)\in\mathcal D_\eta}
     (\det c_1\,\det c_2)^{1/(2m)}
     \exp\!\left[\frac1{4m}\operatorname{Tr}_m\bigl(a_0^*h_{c_1,c_2}+h_{c_1,c_2}^*a_0\bigr)\right].
 \end{aligned}
\]

### 3. Fock-space invertibility criterion, attainment, connected geodesically convex $m^2$-dimensional minimizer manifold and three single-equation characterizations

For invertible $g\in M_m(\mathbb C)$, put $\Psi_g(x):=g\eta(x)g^*$ and $\widetilde\Psi_{g^*}(x):=g^*\eta^*(x)g$, which satisfy $r(\Psi_g)=r(\widetilde\Psi_{g^*})$.

0. **(Fock-space invertibility and two-sided series criterion.)** If an invertible $g\in M_m(\mathbb C)$ satisfies $a_0=g^{-1}+\rho(g)$ and $r(\Psi_g)<1$, then $S$ has a bounded everywhere-defined inverse in $M_m(\mathcal M)$ with $E_m(S^{-1})=g$ and
   \[
    E_m\bigl((SS^*)^{-1}\bigr)=(\operatorname{id}-\widetilde\Psi_{g^*})^{-1}(g^*g)=\sum_{k=0}^\infty\widetilde\Psi_{g^*}^k(g^*g),\qquad
    E_m\bigl((S^*S)^{-1}\bigr)=(\operatorname{id}-\Psi_g)^{-1}(gg^*)=\sum_{k=0}^\infty\Psi_g^k(gg^*).
   \]

For every affine semicircular pencil $S$ ($n\ge 0$), the following are equivalent:

- (i) the infimum of $\mathcal W_S$ on $\mathcal D_\eta$ (equivalently, of $\mathcal W_S\circ\Phi$ on $M_m(\mathbb C)_{>0}^2$) is attained;
- (ii) $\mathcal W_S$ has a critical point in $\mathcal D_\eta$ (equivalently, $\mathcal W_S\circ\Phi$ has a critical point in $M_m(\mathbb C)_{>0}^2$);
- (iii) $S$ has a bounded everywhere-defined inverse in $M_m(\mathcal M)$;
- (iv) there exists an invertible $g\in M_m(\mathbb C)$ satisfying $a_0=g^{-1}+\rho(g)$ and $r(\Psi_g)<1$.

For every pencil $S$ (whether invertible or not), the critical-point set $\mathcal M_{\min}(S)$ of $\mathcal W_S$ on $\mathcal D_\eta$ coincides with its global-minimizer set and admits the intrinsic single-equation descriptions
\[
 \begin{aligned}
 \mathcal M_{\min}(S)
   &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:c_1^{1/2}h_{c_1,c_2}c_2^{1/2}\in U(m)\Bigr\}\\
   &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:h_{c_1,c_2}\text{ is invertible and }c_1h_{c_1,c_2}c_2=(h_{c_1,c_2}^*)^{-1}\Bigr\}\\
   &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:h_{c_1,c_2}\text{ is invertible and }(h_{c_1,c_2}^*)^{-1}+\rho(h_{c_1,c_2}^*)=a_0\Bigr\},
 \end{aligned}
\]
with $\mathcal N_{\min}(S):=\Phi^{-1}(\mathcal M_{\min}(S))=\{(b_1,b_2)\in M_m(\mathbb C)_{>0}^2:c_1^{1/2}Z_{b_1,b_2}c_2^{1/2}\in U(m)\}$ (where $(c_1,c_2)=\Phi(b_1,b_2)$).

When (i)--(iv) hold:

1. The matrix $Z_*:=E_m((S^*)^{-1})\in M_m(\mathbb C)$ is invertible, $g_*:=Z_*^*=E_m(S^{-1})$ is the unique invertible solution of (iv), and $\mathcal M_{\min}(S)$ admits the three equivalent symmetric single-equation characterizations
   \[
    \begin{aligned}
    \mathcal M_{\min}(S)
      &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:c_1Z_*c_2=Z_*^{-*}\Bigr\}\\
      &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:c_1^{1/2}Z_*c_2^{1/2}\in U(m)\Bigr\}\\
      &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:h_{c_1,c_2}=Z_*\Bigr\},
    \end{aligned}
   \]
   while $\mathcal N_{\min}(S)$ admits the three corresponding characterizations on $M_m(\mathbb C)_{>0}^2$ (replacing $h_{c_1,c_2}$ by $Z_{b_1,b_2}$ and $(c_1,c_2)$ by $\Phi(b_1,b_2)$).
2. Putting $\Psi(x):=\sum_{j=1}^n(a_jZ_*^*)x(a_jZ_*^*)^*=\eta(Z_*^*xZ_*)$, the open set $\mathcal O:=\{c_1\in M_m(\mathbb C)_{>0}:\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1\}$ is nonempty and connected, $\mathcal M_{\min}(S)=\{(c_1,(Z_*^*c_1Z_*)^{-1}):c_1\in\mathcal O\}$ is a geodesically convex, connected, real-analytic embedded submanifold of $\mathcal D_\eta$ of real dimension $m^2$, and $\mathcal N_{\min}(S)$ is a connected real-analytic embedded submanifold of $M_m(\mathbb C)_{>0}^2$ of real dimension $m^2$.
3. As $\varepsilon\downarrow 0$, the unique regularized minimizers $(b_{1,\varepsilon},b_{2,\varepsilon})$ converge to the canonical symmetric minimizer
   \[
    (b_{1,*},b_{2,*})=\Bigl(E_m\bigl((SS^*)^{-1}\bigr),\;E_m\bigl((S^*S)^{-1}\bigr)\Bigr)\in\mathcal N_{\min}(S),
   \]
   given by the two norm-convergent positive series in Part (3.0) at $g=g_*$.

### 4. Direct reductions to the selfadjoint strict Hilbert--Schmidt formula and the single-matrix chiral formula

1. **(Selfadjoint strict Hilbert--Schmidt formula.)** Assume $a_k=a_k^*$ for all $0\le k\le n$, and let $\mathcal B_\eta:=\{c\in M_m(\mathbb C)_{>0}:\mathcal C_c-\eta\succ 0\text{ on }M_m(\mathbb C)\}$.
   Then $c\in\mathcal B_\eta$ if and only if $(c,c)\in\mathcal D_\eta$, $\mathcal C_c+\eta$ is invertible on $M_m(\mathbb C)$ for every $c\in\mathcal B_\eta$, and with $h_c:=(\mathcal C_c+\eta)^{-1}(a_0)$,
   \[
    \Delta(S)=e^{-1/2}\inf_{c\in\mathcal B_\eta}\Delta_m(c)\exp\!\left(\frac1{2m}\operatorname{Tr}_m(a_0h_c)\right).
   \]
2. **(Single-matrix chiral reduction, capacity duality and chiral asymmetry.)** For arbitrary complex coefficients ($n\ge 0$) and every $b\in M_m(\mathbb C)_{>0}$, put $H_b:=1_m+\eta(b)$ and $\mathcal T_b(Y):=H_bYb^{-1}+\rho(Y^*)$.
   Then $\mathcal T_b$ is invertible as a real-linear map on $M_m(\mathbb C)$; putting $Z_b:=\mathcal T_b^{-1}(a_0)$ and $\mathcal V_S(b):=\log\det H_b-\log\det b-m+\operatorname{Re}\operatorname{Tr}_m(a_0^*Z_b)$, one has for every $\varepsilon>0$
   \[
    2m\log\Delta_\varepsilon(S)=\min_{b>0}\bigl\{\mathcal V_S(b)+\varepsilon^2\operatorname{Tr}_m b\bigr\},
   \]
   attained uniquely at $b_{2,\varepsilon}=E_m((S^*S+\varepsilon^2 1_m)^{-1})$ (with $Z_{b_{2,\varepsilon}}=E_m((SS^*+\varepsilon^2 1_m)^{-1}S)$), and sending $\varepsilon\downarrow 0$ yields
   \[
    \log\Delta(S)=\frac1{2m}\inf_{b>0}\mathcal V_S(b),\qquad
    \Delta(S)=e^{-1/2}\inf_{b>0}\left[\frac{\det(1_m+\eta(b))}{\det b}\right]^{1/(2m)}\exp\!\left[\frac1{2m}\operatorname{Re}\operatorname{Tr}_m(a_0^*Z_b)\right].
   \]
   At $a_0=0$, $\inf_{b>0}\det(1_m+\eta(b))/\det b=\operatorname{cap}(\eta)$, $\Delta(\sum_{j=1}^n a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$, $\operatorname{cap}(\eta^*)=\operatorname{cap}(\eta)$, and Part 2 likewise reduces directly to $e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$.
   The objective $\mathcal V_S(b)$ is $SO(2)$-invariant ($\mathcal V_{e^{i\theta}S}(b)=\mathcal V_S(b)$), and its infimum is attained if and only if $\mathcal V_S$ has a critical point on $M_m(\mathbb C)_{>0}$ if and only if $S$ is invertible in $M_m(\mathcal M)$, with unique minimizer and unique critical point $b_{2,*}=E_m((S^*S)^{-1})$ and $Z_{b_{2,*}}=E_m((S^*)^{-1})$.
   For $p\in M_m(\mathbb C)_{>0}$, define the left-handed dual inner map $\mathcal T_p^{(L)}(W):=p^{-1}W\widetilde H_p+\rho(W^*)$ on $M_m(\mathbb C)$ with $\widetilde H_p:=1_m+\eta^*(p)$; then $\mathcal T_p^{(L)}$ is invertible as a real-linear map on $M_m(\mathbb C)$, and with $\widetilde Z_p:=(\mathcal T_p^{(L)})^{-1}(a_0)$ the left-handed dual objective $\mathcal V_S^{(L)}(p):=\log\det\widetilde H_p-\log\det p-m+\operatorname{Re}\operatorname{Tr}_m(a_0^*\widetilde Z_p)$ satisfies $\widetilde Z_p=(Z_p(S^*))^*$ and $\mathcal V_S^{(L)}(p)=\mathcal V_{S^*}(p)$ (hence has unique minimizer $b_{1,*}=E_m((SS^*)^{-1})$ and $\widetilde Z_{b_{1,*}}=E_m((S^*)^{-1})$ when $S$ is invertible).
   Moreover, any map $S\mapsto b(S)\in M_m(\mathbb C)_{>0}$ defined on invertible affine semicircular pencils that satisfies both $b(S^*)=b(S)$ and $b(u_1Su_2^*)=u_2b(S)u_2^*$ for all $u_1,u_2\in U(m)$ must satisfy $b(S)\in\mathbb R_{>0}1_m$ for every invertible $S$, and therefore for $m\ge 2$ cannot take any non-scalar value (in particular, cannot agree with $E_m(S^{-2})$ on invertible selfadjoint pencils).

## Proof dependencies and inputs

The proof uses only the following resolved inputs:

- [Yin_C_F0119_v1](Yin_C_F0119_v1.md#yin_c_f0119) (`proved`): for the selfadjoint hermitization $\mathscr H=\left(\begin{smallmatrix}0&S\\S^*&0\end{smallmatrix}\right)=A\otimes 1_{\mathcal M}+\sum_{j=1}^n B_j\otimes s_j$ (with $A=\left(\begin{smallmatrix}0&a_0\\a_0^*&0\end{smallmatrix}\right)$ and $n\ge 0$) and every $\varepsilon>0$, the expected resolvent $G_\varepsilon:=E_{2m}((i\varepsilon 1_{2m}-\mathscr H)^{-1})$ satisfies $G_\varepsilon^{-1}=i\varepsilon 1_{2m}-A-\Theta(G_\varepsilon)$ (Equation (1)) and the exact regularized logarithmic primitive $2m\log\Delta_\varepsilon(S)=-\log|\det G_\varepsilon|+\frac12\operatorname{Re}\operatorname{Tr}_{2m}(\Theta(G_\varepsilon)G_\varepsilon)$ (Equation (11)) with $\log\Delta_\varepsilon(S)\downarrow\log\Delta(S)$ as $\varepsilon\downarrow 0$.
- [Yin_C_F0127_v4](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) (`proved`, independently reviewed in [Yin_R_F0392_v3](../audits/reviews/Yin_R_F0392_v3.md#c-f0127-v4-finding)) together with [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004): used solely for the full Fock space realization $\pi:\mathcal N:=W^*(s_1,\ldots,s_n)\xrightarrow{\sim}\mathcal N_{\mathcal F}\subseteq B(\mathcal F(\mathbb C^n))$ and the operator power identities Equation (12).
- [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) (`proved`, independently reviewed in [Yin_R_F0392_v3](../audits/reviews/Yin_R_F0392_v3.md#c-f0182-v2-finding)): finite-dimensional pointwise quadratic-energy inequality (Equation (6), applied to the $2m\times 2m$ matrix pencil $\mathscr H$ at block-diagonal $B=\operatorname{diag}(b_1,b_2)>0$), used only in Part (4.2) to deduce the single-matrix chiral formula from Part 2.

Neither [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement), [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement), [Yin_C_F0120_v1](Yin_C_F0120_v1.md#yin_c_f0120), [Yin_C_F0165_v1](Yin_C_F0165_v1.md#statement) nor the centered MS24 determinant identity is used as a premise; single-matrix critical-point uniqueness in Part (4.2) is also proved directly here from Part (3.0).

## Argument

### Proof of Part 1: bipartite norm identity, algebraic log-convexity of $\mathcal D_\eta$, diffeomorphism $\Phi$, symmetries and unified geodesic convexity

Fix $c_1,c_2\in M_m(\mathbb C)_{>0}$, and put $c:=\operatorname{diag}(c_1,c_2)$, $\widetilde a_j:=c_1^{-1/2}a_jc_2^{-1/2}$, $\widetilde\eta:=\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}$ and $\widetilde B_j:=\left(\begin{smallmatrix}0&\widetilde a_j\\\widetilde a_j^*&0\end{smallmatrix}\right)$.
Then $\widetilde\Theta(X):=\mathcal C_{c^{-1/2}}\Theta\mathcal C_{c^{-1/2}}(X)=\sum_{j=1}^n\widetilde B_jX\widetilde B_j$ is completely positive, adjoint-preserving and Hilbert--Schmidt selfadjoint on $M_{2m}(\mathbb C)$, and is reduced by the orthogonal decomposition $M_{2m}(\mathbb C)=\mathcal H_{\mathrm{diag}}\oplus\mathcal H_{\mathrm{off}}$ into block-diagonal matrices $\operatorname{diag}(X_1,X_2)$ and block-off-diagonal matrices $\left(\begin{smallmatrix}0&Y\\Z&0\end{smallmatrix}\right)$.
On $\mathcal H_{\mathrm{diag}}\cong M_m(\mathbb C)\oplus M_m(\mathbb C)$, $\widetilde\Theta|_{\mathcal H_{\mathrm{diag}}}$ has the selfadjoint block form $\left(\begin{smallmatrix}0&\widetilde\eta\\\widetilde\eta^*&0\end{smallmatrix}\right)$, whose spectrum is symmetric around $0$ and whose largest eigenvalue and Hilbert--Schmidt norm both equal $\|\widetilde\eta\|_{2\to 2}$.
On $\mathcal H_{\mathrm{off}}$, for any Hermitian $X=\left(\begin{smallmatrix}0&W\\W^*&0\end{smallmatrix}\right)=X_+-X_-$ ($X_\pm\ge 0$, $|X|=X_++X_-=\operatorname{diag}((WW^*)^{1/2},(W^*W)^{1/2})\in\mathcal H_{\mathrm{diag}}$), positivity of $\widetilde\Theta$ and Cauchy--Schwarz give
\[
 \bigl|\langle X,\widetilde\Theta(X)\rangle\bigr|
   \le\langle|X|,\widetilde\Theta(|X|)\rangle
   =2\operatorname{Tr}_m\bigl((WW^*)^{1/2}\widetilde\eta((W^*W)^{1/2})\bigr)
   \le 2\|\widetilde\eta\|_{2\to 2}\|W\|_{\mathrm{HS}}^2
   =\|\widetilde\eta\|_{2\to 2}\|X\|_{\mathrm{HS}}^2.
\]
For arbitrary $X=H_1+iH_2\in\mathcal H_{\mathrm{off}}$ with $H_1,H_2\in\mathcal H_{\mathrm{off}}$ Hermitian, $\langle H_1,\widetilde\Theta(H_2)\rangle=\operatorname{Tr}_{2m}(H_1\widetilde\Theta(H_2))\in\mathbb R$ is symmetric in $H_1,H_2$, so $|\langle X,\widetilde\Theta(X)\rangle|=|\langle H_1,\widetilde\Theta(H_1)\rangle+\langle H_2,\widetilde\Theta(H_2)\rangle|\le\|\widetilde\eta\|_{2\to 2}\|X\|_{\mathrm{HS}}^2$.
Selfadjointness of $\widetilde\Theta|_{\mathcal H_{\mathrm{off}}}$ yields $\|\widetilde\Theta|_{\mathcal H_{\mathrm{off}}}\|_{2\to 2}\le\|\widetilde\eta\|_{2\to 2}$, and hence
\[
 \|\widetilde\Theta\|_{2\to 2}=\lambda_{\max}(\widetilde\Theta)=\|\widetilde\eta\|_{2\to 2}=\bigl\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr\|_{2\to 2},
 \tag{1}
\]
including $n=0$ (where all expressions vanish), so $\operatorname{diag}(c_1,c_2)\in\mathcal B_\Theta\iff(c_1,c_2)\in\mathcal D_\eta$.

To prove geodesic log-convexity of $\mathcal D_\eta$, note first that whenever $g\in GL_m(\mathbb C)$ and $c:=gg^*\in M_m(\mathbb C)_{>0}$, the matrix $u:=g^{-1}c^{1/2}$ satisfies $uu^*=g^{-1}c(g^*)^{-1}=1_m$, so $u\in U(m)$, $c^{1/2}=gu$ and $c^{-1/2}=u^*g^{-1}=(g^*)^{-1}u$.
Take $(c_1^{(0)},c_2^{(0)}),(c_1^{(1)},c_2^{(1)})\in\mathcal D_\eta$, put $k_j:=\log((c_j^{(0)})^{-1/2}c_j^{(1)}(c_j^{(0)})^{-1/2})\in M_m(\mathbb C)_{\mathrm{sa}}$ and $g_j(t):=(c_j^{(0)})^{1/2}e^{tk_j/2}\in GL_m(\mathbb C)$ for $t\in\mathbb R$ ($j=1,2$), so that $c_j(t):=g_j(t)g_j(t)^*=(c_j^{(0)})^{1/2}e^{tk_j}(c_j^{(0)})^{1/2}>0$ is the product geodesic joining the two pairs as $t$ runs from $0$ to $1$.
With $u_j(t):=g_j(t)^{-1}c_j(t)^{1/2}\in U(m)$, we have $c_j(t)^{-1/2}=u_j(t)^*e^{-tk_j/2}(c_j^{(0)})^{-1/2}=(c_j^{(0)})^{-1/2}e^{-tk_j/2}u_j(t)$, and therefore
\[
 \mathcal C_{c_1(t)}^{-1/2}\eta\mathcal C_{c_2(t)}^{-1/2}(x)
   =u_1(t)^*\Bigl(M(t)\bigl(u_2(t)xu_2(t)^*\bigr)\Bigr)u_1(t),
\]
where $\widetilde\eta_0:=\mathcal C_{c_1^{(0)}}^{-1/2}\eta\mathcal C_{c_2^{(0)}}^{-1/2}$ and $M(t)(x):=e^{-tk_1/2}\widetilde\eta_0(e^{-tk_2/2}xe^{-tk_2/2})e^{-tk_1/2}$.
On $(M_m(\mathbb C),\langle\cdot,\cdot\rangle)$, the commuting left- and right-multiplication operators $L_{k_j}(x):=k_jx$ and $R_{k_j}(x):=xk_j$ are selfadjoint, so $H_j:=\frac12(L_{k_j}+R_{k_j})$ is selfadjoint with $e^{-tH_j}(x)=e^{-tk_j/2}xe^{-tk_j/2}$ positive definite for all $t\in\mathbb R$, $M(t)=e^{-tH_1}\widetilde\eta_0e^{-tH_2}$, and $\|\mathcal C_{c_1(t)}^{-1/2}\eta\mathcal C_{c_2(t)}^{-1/2}\|_{2\to 2}=\|M(t)\|_{2\to 2}$.
If $\widetilde\eta_0=0$, then $\|M(t)\|_{2\to 2}=0$ identically.
Otherwise $\|M(t)\|_{2\to 2}>0$ for all $t\in\mathbb R$.
For any $t_1,t_2\in[0,1]$, set $t_0:=\frac12(t_1+t_2)$, $h:=\frac12(t_2-t_1)$, $T:=M(t_1)$, $A:=e^{-2hH_1}>0$ and $B:=e^{-2hH_2}>0$, so that $M(t_2)=ATB$ and $X:=M(t_0)=A^{1/2}TB^{1/2}$.
Because $X^*X=B^{1/2}T^*ATB^{1/2}$ is positive semidefinite and $r(PQ)=r(QP)$ on finite-dimensional spaces,
\[
 \|M(t_0)\|_{2\to 2}^2
   =\|X^*X\|_{2\to 2}
   =r\bigl(B^{1/2}T^*ATB^{1/2}\bigr)
   =r(T^*ATB)
   \le\|T^*ATB\|_{2\to 2}
   \le\|T\|_{2\to 2}\|ATB\|_{2\to 2}
   =\|M(t_1)\|_{2\to 2}\|M(t_2)\|_{2\to 2}.
\]
Thus $t\mapsto\log\|M(t)\|_{2\to 2}$ is continuous and midpoint-convex on $[0,1]$, hence convex on $[0,1]$ (by dyadic induction and continuity), yielding $\|M(t)\|_{2\to 2}\le\|M(0)\|_{2\to 2}^{1-t}\|M(1)\|_{2\to 2}^t<1$ for all $t\in[0,1]$.
Hence $\mathcal D_\eta$ is geodesically convex (and path-connected); since $(t1_m,t1_m)\in\mathcal D_\eta$ for large $t>0$, $\mathcal D_\eta$ is nonempty.

For (1.2), on $\mathcal D_\eta$, conjugating the linear map $\mathcal M(c_1,c_2)(x_1,x_2):=(c_1x_1c_1-\eta(x_2),c_2x_2c_2-\eta^*(x_1))$ by $\operatorname{diag}(\mathcal C_{c_1}^{-1/2},\mathcal C_{c_2}^{-1/2})$ yields $\operatorname{id}-\widetilde\Theta|_{\mathcal H_{\mathrm{diag}}}$, which is invertible by (1) with convergent Neumann series $\sum_{k=0}^\infty(\widetilde\Theta|_{\mathcal H_{\mathrm{diag}}})^k$.
Thus $\Psi_{\mathrm{inv}}(c_1,c_2):=\mathcal M(c_1,c_2)^{-1}(1_m,1_m)$ is real-analytic on $\mathcal D_\eta$, with strictly positive zeroth term $(c_1^{-2},c_2^{-2})$ and positive semidefinite higher terms, so $\Psi_{\mathrm{inv}}(\mathcal D_\eta)\subseteq M_m(\mathbb C)_{>0}^2$.
Conversely, on $M_m(\mathbb C)_{>0}^2$, $\Phi(b_1,b_2)=(c_1,c_2)$ is real-analytic and solves $c_1b_1c_1-\eta(b_2)=1_m$ and $c_2b_2c_2-\eta^*(b_1)=1_m$.
With $W:=\operatorname{diag}(c_1^{1/2}b_1c_1^{1/2},c_2^{1/2}b_2c_2^{1/2})>0$, we have $W-\widetilde\Theta(W)=\operatorname{diag}(c_1^{-1},c_2^{-1})>0$, so the positive map $\Lambda(X):=W^{-1/2}\widetilde\Theta(W^{1/2}XW^{1/2})W^{-1/2}$ satisfies $0\le\Lambda(1_{2m})\le\alpha 1_{2m}$ for some $\alpha\in[0,1)$, hence $0\le\Lambda^k(1_{2m})\le\alpha^k 1_{2m}$ and $\|\widetilde\Theta\|_{2\to 2}=r(\widetilde\Theta)=r(\Lambda)\le\alpha<1$, putting $\Phi(b_1,b_2)\in\mathcal D_\eta$.
Uniqueness of the linear inverse and positive geometric means gives $\Psi_{\mathrm{inv}}\circ\Phi=\operatorname{id}$ and $\Phi\circ\Psi_{\mathrm{inv}}=\operatorname{id}$, proving (1.2), and taking determinants in $c_1b_1c_1=1_m+\eta(b_2)$ and $c_2b_2c_2=1_m+\eta^*(b_1)$ gives
\[
 (\det c_1)^2(\det c_2)^2=\frac{\det(1_m+\eta^*(b_1))\,\det(1_m+\eta(b_2))}{\det b_1\,\det b_2}.
 \tag{2}
\]

For (1.3), fix $(c_1,c_2)\in\mathcal D_\eta$ with $\theta:=\|\widetilde\eta\|_{2\to 2}<1$.
Trace cyclicity shows that $\mathcal S_{c_1,c_2}$ is selfadjoint for $\langle\cdot,\cdot\rangle_{\mathbb R}$, and for $Y\in M_m(\mathbb C)$, putting $W:=c_1^{1/2}Yc_2^{1/2}$ and $X:=\left(\begin{smallmatrix}0&W\\W^*&0\end{smallmatrix}\right)\in\mathcal H_{\mathrm{off}}$ gives $\|X\|_{\mathrm{HS}}^2=2\|W\|_{\mathrm{HS}}^2$ and $\langle Y,\mathcal S_{c_1,c_2}(Y)\rangle_{\mathbb R}=\frac12\langle X,(\operatorname{id}+\widetilde\Theta)(X)\rangle$.
Since $\widetilde\Theta$ is selfadjoint with $\|\widetilde\Theta\|_{2\to 2}=\theta<1$, $(1-\theta)\|X\|_{\mathrm{HS}}^2\le\langle X,(\operatorname{id}+\widetilde\Theta)(X)\rangle\le(1+\theta)\|X\|_{\mathrm{HS}}^2$, which divides by $2$ to give the stated two-sided bound on $\mathcal S_{c_1,c_2}$, real-linear invertibility, and the unique inner quadratic maximum
\[
 \frac12\operatorname{Tr}_m\bigl(a_0^*h_{c_1,c_2}+h_{c_1,c_2}^*a_0\bigr)
   =\max_{Y\in M_m(\mathbb C)}\Bigl\{\operatorname{Tr}_m(a_0^*Y+Y^*a_0)-\operatorname{Tr}_m(Y^*c_1Yc_2)-\frac12\operatorname{Tr}_m\bigl(Y^*\rho(Y^*)+Y\rho^*(Y)\bigr)\Bigr\},
 \tag{3}
\]
attained uniquely at $Y=h_{c_1,c_2}=\mathcal S_{c_1,c_2}^{-1}(a_0)$.

For $g_1,g_2\in GL_m(\mathbb C)$, put $\widetilde S:=g_1Sg_2^*$ (coefficients $\widetilde a_k=g_1a_kg_2^*$) and $\widetilde c_j:=g_jc_jg_j^*=(g_jc_j^{1/2})(g_jc_j^{1/2})^*>0$.
Then $v_j:=(g_jc_j^{1/2})^{-1}\widetilde c_j^{1/2}\in U(m)$ satisfies $\widetilde c_j^{-1/2}g_j=v_j^*c_j^{-1/2}$ and $g_j^*\widetilde c_j^{-1/2}=c_j^{-1/2}v_j$, so $\mathcal C_{\widetilde c_1}^{-1/2}\eta_{\widetilde S}\mathcal C_{\widetilde c_2}^{-1/2}(x)=v_1^*(\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}(v_2xv_2^*))v_1$ has the same Hilbert--Schmidt norm as $\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}$.
Moreover, $\widetilde Y:=g_1^{-*}h_{c_1,c_2}g_2^{-1}$ solves $\widetilde c_1\widetilde Y\widetilde c_2+\rho_{\widetilde S}(\widetilde Y^*)=g_1(c_1h_{c_1,c_2}c_2+\rho(h_{c_1,c_2}^*))g_2^*=g_1a_0g_2^*$ and satisfies $\operatorname{Tr}_m((g_1a_0g_2^*)^*\widetilde Y)=\operatorname{Tr}_m(a_0^*h_{c_1,c_2})$, yielding $\mathcal W_{g_1Sg_2^*}(\widetilde c_1,\widetilde c_2)=\mathcal W_S(c_1,c_2)+\log|\det g_1|^2+\log|\det g_2|^2$ (and in particular $U(m)_L\times U(m)_R$ invariance when $g_1,g_2\in U(m)$).
Phase invariance under $S\mapsto e^{i\theta}S$ ($h_{c_1,c_2}\mapsto e^{i\theta}h_{c_1,c_2}$) and adjoint invariance under $S\mapsto S^*$ ($(c_1,c_2)\mapsto(c_2,c_1)$, $h_{c_2,c_1}(S^*)=h_{c_1,c_2}(S)^*$) follow directly from the definitions, transfer to $\mathcal W_S\circ\Phi$ by uniqueness of positive geometric means, and generate full $O(2)$ invariance on $(S_1,S_2)$.

To prove both geodesic convexity assertions simultaneously, let $(\mathcal K,\langle\cdot,\cdot\rangle_{\mathcal K})$ be any finite-dimensional real Hilbert space, let $H$ and $\Lambda$ be selfadjoint operators on $\mathcal K$ with $\|\Lambda\|\le\theta<1$, and set $\mathcal A(s):=e^{sH}+\Lambda$ for $s\in\mathbb R$.
Since $\mathcal A(0)=\operatorname{id}+\Lambda\ge(1-\theta)\operatorname{id}>0$, $\mathcal A(s)$ is invertible for small $|s|$ with $\mathcal A'(0)=H$ and $\mathcal A''(0)=H^2$.
For any fixed $u\in\mathcal K$, differentiating $\mathcal A(s)v(s)=u$ twice at $s=0$ gives $v'(0)=-\mathcal A(0)^{-1}Hv(0)$ and $\mathcal A(0)v''(0)=(2H\mathcal A(0)^{-1}H-H^2)v(0)$, whence
\[
 \frac{d^2}{ds^2}\Big|_{s=0}\langle u,v(s)\rangle_{\mathcal K}
   =\langle\mathcal A(0)v(0),v''(0)\rangle_{\mathcal K}
   =\bigl\langle Hv(0),\,(2\mathcal A(0)^{-1}-\operatorname{id})Hv(0)\bigr\rangle_{\mathcal K}
   \ge\frac{1-\theta}{1+\theta}\|Hv(0)\|_{\mathcal K}^2
   \ge 0,
 \tag{4a}
\]
because $\mathcal A(0)=\operatorname{id}+\Lambda\le(1+\theta)\operatorname{id}$ implies $2\mathcal A(0)^{-1}-\operatorname{id}\ge\frac{1-\theta}{1+\theta}\operatorname{id}>0$.

Now let $\gamma(t)=(c_1(t),c_2(t))$ be any product geodesic segment in $\mathcal D_\eta$ with $(b_1(t),b_2(t)):=\Psi_{\mathrm{inv}}(\gamma(t))$, and fix any $t_0$.
Putting $g_{j,0}:=(c_j^{(0)})^{1/2}e^{t_0k_j/2}$, $c_{j,0}:=c_j(t_0)=g_{j,0}g_{j,0}^*$, $u_{j,0}:=c_{j,0}^{-1/2}g_{j,0}\in U(m)$ and $\tilde k_j:=u_{j,0}k_ju_{j,0}^*\in M_m(\mathbb C)_{\mathrm{sa}}$ reparametrizes the geodesic around $t_0$ as $c_j(t_0+s)=c_{j,0}^{1/2}e^{s\tilde k_j}c_{j,0}^{1/2}$ ($s\in\mathbb R$).
By the $GL_m\times GL_m$ identity with $g_j=c_{j,0}^{-1/2}$ ($\widetilde S:=c_{1,0}^{-1/2}Sc_{2,0}^{-1/2}$, $\theta:=\|\eta_{\widetilde S}\|_{2\to 2}<1$), $\mathcal W_S(\gamma(t_0+s))=\mathcal W_{\widetilde S}(e^{s\tilde k_1},e^{s\tilde k_2})+\log\det c_{1,0}+\log\det c_{2,0}$, where $\log\det e^{s\tilde k_1}+\log\det e^{s\tilde k_2}$ is affine in $s$.
Applying (4a) on $\mathcal K=(M_m(\mathbb C),\langle\cdot,\cdot\rangle_{\mathbb R})$ with $H(Z):=\tilde k_1Z+Z\tilde k_2$ (so $e^{sH}(Z)=e^{s\tilde k_1}Ze^{s\tilde k_2}$), $\Lambda(Z):=\rho_{\widetilde S}(Z^*)$ (selfadjoint with $\|\Lambda\|\le\theta<1$ by the two-sided bound on $\mathcal S_{1,1,\widetilde S}=\operatorname{id}+\Lambda$) and $u=\widetilde a_0$ yields
\[
 \frac{d^2}{dt^2}\Big|_{t=t_0}\mathcal W_S(\gamma(t))
   \ge\frac{1-\theta}{1+\theta}\bigl\|\tilde k_1\widetilde Y(0)+\widetilde Y(0)\tilde k_2\bigr\|_{\mathrm{HS}}^2\ge 0.
 \tag{4}
\]
Similarly, put $c_0:=\operatorname{diag}(c_{1,0},c_{2,0})$, $\tilde k:=\operatorname{diag}(\tilde k_1,\tilde k_2)$, $\widetilde\Theta_0:=\mathcal C_{c_0^{-1/2}}\Theta\mathcal C_{c_0^{-1/2}}$ ($\|\widetilde\Theta_0\|_{2\to 2}=\theta<1$), and $\widetilde b(s):=c_0^{1/2}\operatorname{diag}(b_1(t_0+s),b_2(t_0+s))c_0^{1/2}>0$, which solves $(e^{s\tilde k}(\cdot)e^{s\tilde k}-\widetilde\Theta_0)(\widetilde b(s))=c_0^{-1}$ with $\operatorname{Tr}_m(b_1(t_0+s)+b_2(t_0+s))=\langle c_0^{-1},\widetilde b(s)\rangle$.
Applying (4a) on the real Hilbert space of block-diagonal Hermitian matrices $\mathcal H_{\mathrm{diag}}^{\mathrm{sa}}$ with $H(X):=\tilde kX+X\tilde k$, $\Lambda:=-\widetilde\Theta_0|_{\mathcal H_{\mathrm{diag}}^{\mathrm{sa}}}$ ($\|\Lambda\|=\theta<1$) and $u=c_0^{-1}$ yields
\[
 \frac{d^2}{dt^2}\Big|_{t=t_0}\operatorname{Tr}_m\bigl(b_1(t)+b_2(t)\bigr)
   \ge\frac{1-\theta}{1+\theta}\bigl\|\tilde k\widetilde b(0)+\widetilde b(0)\tilde k\bigr\|_{\mathrm{HS}}^2.
 \tag{5}
\]
In an eigenbasis of $\widetilde b(0)>0$ (eigenvalues $\beta_p>0$), $(\tilde k\widetilde b(0)+\widetilde b(0)\tilde k)_{pq}=(\beta_p+\beta_q)\tilde k_{pq}$, so $\tilde k\widetilde b(0)+\widetilde b(0)\tilde k=0\iff\tilde k=0\iff(k_1,k_2)=(0,0)$.
Hence (5) is strictly positive whenever $\gamma$ is nonconstant, completing Part 1.

### Proof of Part 2: exact symmetric regularized minimum and symmetric determinant formulas

Fix $\varepsilon>0$.
By (4) and (5), $\widetilde{\mathcal G}_\varepsilon$ is smooth and strictly geodesically convex on the geodesically convex open set $\mathcal D_\eta$, so any critical point of $\widetilde{\mathcal G}_\varepsilon$ in $\mathcal D_\eta$ is automatically its unique global minimizer and unique critical point on $\mathcal D_\eta$.
At $(c_1,c_2)\in\mathcal D_\eta$ with $Y:=h_{c_1,c_2}$, $c:=\operatorname{diag}(c_1,c_2)$ and $b:=\operatorname{diag}(b_1,b_2)=(\mathcal C_c-\Theta)^{-1}(1_{2m})$, vanishing of the inner first variation in (3) at $Y$ gives
\[
 D\mathcal W_S(c_1,c_2)[\delta c_1,\delta c_2]
   =\operatorname{Tr}_m\bigl((c_1^{-1}-Yc_2Y^*)\delta c_1\bigr)+\operatorname{Tr}_m\bigl((c_2^{-1}-Y^*c_1Y)\delta c_2\bigr),
 \tag{6}
\]
while differentiating $(\mathcal C_c-\Theta)(b)=1_{2m}$ gives $D\operatorname{Tr}_m(b_1+b_2)[\delta c_1,\delta c_2]=\langle 1_{2m},\delta b\rangle=\langle b,(\mathcal C_c-\Theta)(\delta b)\rangle=-2\operatorname{Tr}_m(b_1c_1b_1\delta c_1)-2\operatorname{Tr}_m(b_2c_2b_2\delta c_2)$.
Thus $(c_1,c_2)\in\mathcal D_\eta$ is a critical point of $\widetilde{\mathcal G}_\varepsilon$ if and only if
\[
 c_1^{-1}=Yc_2Y^*+\varepsilon^2 b_1c_1b_1,\qquad
 c_2^{-1}=Y^*c_1Y+\varepsilon^2 b_2c_2b_2.
 \tag{7}
\]

Form $\mathscr R_\varepsilon:=-G_\varepsilon=E_{2m}((\mathscr H-i\varepsilon 1_{2m})^{-1})=\left(\begin{smallmatrix}iQ_1&Y_\varepsilon\\Y_\varepsilon^*&iQ_2\end{smallmatrix}\right)$ with $Q_1:=\varepsilon b_{1,\varepsilon}>0$, $Q_2:=\varepsilon b_{2,\varepsilon}>0$ and $Y_\varepsilon:=E_m((SS^*+\varepsilon^2 1_m)^{-1}S)$.
By [Yin_C_F0119_v1](Yin_C_F0119_v1.md#yin_c_f0119) Equation (1) (or direct matrix inversion when $n=0$),
\[
 \mathscr R_\varepsilon^{-1}
   =A-\Theta(\mathscr R_\varepsilon)-i\varepsilon 1_{2m}
   =\begin{pmatrix}-iB_1&D\\D^*&-iB_2\end{pmatrix},
 \tag{8}
\]
with $B_1:=\varepsilon(1_m+\eta(b_{2,\varepsilon}))>0$, $B_2:=\varepsilon(1_m+\eta^*(b_{1,\varepsilon}))>0$ and $D:=a_0-\rho(Y_\varepsilon^*)$.
Let $(c_{1,\varepsilon},c_{2,\varepsilon}):=\Phi(b_{1,\varepsilon},b_{2,\varepsilon})\in\mathcal D_\eta$, $P_j:=Q_j^{1/2}c_{j,\varepsilon}Q_j^{1/2}=(Q_j^{1/2}B_jQ_j^{1/2})^{1/2}>0$ ($j=1,2$) and $\widetilde Y:=Q_1^{-1/2}Y_\varepsilon Q_2^{-1/2}$.
The $(1,2)$-blocks of $\mathscr R_\varepsilon\mathscr R_\varepsilon^{-1}=1_{2m}$ and $\mathscr R_\varepsilon^{-1}\mathscr R_\varepsilon=1_{2m}$ give $Q_1^{-1}Y_\varepsilon B_2=D=B_1Y_\varepsilon Q_2^{-1}$, hence $\widetilde YP_2^2=P_1^2\widetilde Y$; in orthonormal eigenbases of $P_1,P_2>0$, $(\lambda_p^2-\mu_q^2)\langle u_p,\widetilde Yv_q\rangle=0$ implies $(\lambda_p-\mu_q)\langle u_p,\widetilde Yv_q\rangle=0$, so
\[
 P_1\widetilde Y=\widetilde YP_2,\qquad
 \widetilde Y^*P_1=P_2\widetilde Y^*.
 \tag{9}
\]
Consequently: (a) $c_{1,\varepsilon}Y_\varepsilon c_{2,\varepsilon}=Q_1^{-1/2}P_1\widetilde YP_2Q_2^{-1/2}=Q_1^{-1}Y_\varepsilon B_2=D=a_0-\rho(Y_\varepsilon^*)$, so $h_{c_{1,\varepsilon},c_{2,\varepsilon}}=Y_\varepsilon$; (b) multiplying $Q_1B_1+Y_\varepsilon D^*=1_m$ on the left by $Q_1^{-1/2}$ and on the right by $Q_1^{1/2}$ (and symmetrically for $Q_2B_2+Y_\varepsilon^*D=1_m$) gives
\[
 P_1^2+P_1\widetilde Y\widetilde Y^*P_1=1_m,
 \qquad\text{and}\qquad
 P_2^2+P_2\widetilde Y^*\widetilde YP_2=1_m,
 \tag{10}
\]
whence $P_1^{-1}=\widetilde YP_2\widetilde Y^*+P_1$ and conjugating by $Q_1^{1/2}$ verifies (7) at $(c_{1,\varepsilon},c_{2,\varepsilon})$, proving that $(c_{1,\varepsilon},c_{2,\varepsilon})$ is the unique global minimizer of $\widetilde{\mathcal G}_\varepsilon$; and (c) factoring $\mathscr R_\varepsilon=\operatorname{diag}(Q_1^{1/2},Q_2^{1/2})\left(\begin{smallmatrix}i1_m&\widetilde Y\\\widetilde Y^*&i1_m\end{smallmatrix}\right)\operatorname{diag}(Q_1^{1/2},Q_2^{1/2})$ with (10) gives $\det(1_m+\widetilde Y\widetilde Y^*)=(\det P_1)^{-2}=(\det P_2)^{-2}=(\det P_1)^{-1}(\det P_2)^{-1}$, so $-\log|\det\mathscr R_\varepsilon|=\log\det c_{1,\varepsilon}+\log\det c_{2,\varepsilon}$, while tracing $Q_1B_1+Y_\varepsilon D^*=1_m$ and $Q_2B_2+Y_\varepsilon^*D=1_m$ inside [Yin_C_F0119_v1](Yin_C_F0119_v1.md#yin_c_f0119) Equation (11) proves
\[
 2m\log\Delta_\varepsilon(S)
   =\mathcal W_S(c_{1,\varepsilon},c_{2,\varepsilon})+\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_{1,\varepsilon}+b_{2,\varepsilon})
   =\min_{b_1,b_2>0}\mathcal G_\varepsilon(b_1,b_2).
 \tag{11}
\]
Putting $\alpha:=\inf_{b_1,b_2>0}\mathcal W_S(\Phi(b_1,b_2))$ and sandwiching $2m\log\Delta_\varepsilon(S)$ between $\alpha$ and $\mathcal W_S(\Phi(b_1,b_2))+\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_1+b_2)$ as $\varepsilon\downarrow 0$ yields $2m\log\Delta(S)=\alpha=\inf_{(c_1,c_2)\in\mathcal D_\eta}\mathcal W_S(c_1,c_2)$ and both determinant formulas of Part 2 via (2).

### Proof of Part 3: Fock-space invertibility criterion, attainment and connected geodesically convex minimizer manifold

First, for any invertible $g\in M_m(\mathbb C)$, put $\Psi(x):=\eta(gxg^*)$ and $\mathcal K_g(x):=gxg^*$.
Direct computation gives $\mathcal K_g\circ\Psi=\Psi_g\circ\mathcal K_g$ and $\mathcal K_{g^*}\circ\Psi_g^*=\widetilde\Psi_{g^*}\circ\mathcal K_{g^*}$ (since $\Psi_g^*(y)=\eta^*(g^*yg)$), so $r(\Psi)=r(\Psi_g)=r(\Psi_g^*)=r(\widetilde\Psi_{g^*})$.

For (3.0), suppose an invertible $g\in M_m(\mathbb C)$ satisfies $a_0=g^{-1}+\rho(g)$ and $r(\Psi_g)<1$.
When $n=0$, $\eta=\eta^*=\rho=0$, $\Psi_g=\widetilde\Psi_{g^*}=0$ and $a_0=g^{-1}$, so $S=g^{-1}\otimes 1_{\mathcal M}$ is invertible with $E_m(S^{-1})=g$, $E_m((S^*S)^{-1})=gg^*$ and $E_m((SS^*)^{-1})=g^*g$, as claimed.
Assume now $n\ge 1$.
Put $x_j:=a_jg$, so $a_0g=1_m+\sum_{j=1}^n x_j^2$ and $\Psi(x)=\sum_{j=1}^n x_jxx_j^*$ has $r(\Psi)=r(\Psi_g)<1$.
Hence $Q:=\sum_{k=0}^\infty\Psi^k(1_m)\ge 1_m>0$ converges in norm and satisfies $Q-\Psi(Q)=1_m\ge\|Q\|^{-1}Q$, i.e., $\Psi(Q)\le qQ$ with $q:=1-\|Q\|^{-1}\in[0,1)$.
By positivity of $\Psi$ and trace duality, for every $k\ge 0$ (with $0^0:=1$),
\[
 0\le\Psi^k(1_m)\le\Psi^k(Q)\le q^kQ,\qquad
 \|(\Psi^*)^k(1_m)\|\le\operatorname{Tr}_m\bigl((\Psi^*)^k(1_m)\bigr)=\operatorname{Tr}_m\bigl(\Psi^k(1_m)\bigr)\le q^k\operatorname{Tr}_m Q.
\]
Using the full Fock space realization $\pi:\mathcal N:=W^*(s_1,\ldots,s_n)\xrightarrow{\sim}\mathcal N_{\mathcal F}\subseteq B(\mathcal F(\mathbb C^n))$ and Equation (12) of [Yin_C_F0127_v4](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) (via [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004)), the operators $A_{\mathrm{ann}}:=\sum_{j=1}^n x_j\otimes\ell_j^*$, $A_{\mathrm{cr}}:=\sum_{j=1}^n x_j\otimes\ell_j$, $F_1:=1_m\otimes 1_{\mathcal F}+A_{\mathrm{ann}}$ and $F_2:=1_m\otimes 1_{\mathcal F}+A_{\mathrm{cr}}$ satisfy $F_1F_2=(\operatorname{id}_{M_m(\mathbb C)}\otimes\pi)(S)(g\otimes 1_{\mathcal F})$, $A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k=\Psi^k(1_m)\otimes 1_{\mathcal F}$ and $(A_{\mathrm{cr}}^*)^kA_{\mathrm{cr}}^k=(\Psi^*)^k(1_m)\otimes 1_{\mathcal F}$, giving $\|A_{\mathrm{ann}}^k\|=O(q^{k/2})$ and $\|A_{\mathrm{cr}}^k\|=O(q^{k/2})$.
Thus $F_1^{-1}=\sum_{k=0}^\infty(-1)^kA_{\mathrm{ann}}^k$ and $F_2^{-1}=\sum_{k=0}^\infty(-1)^kA_{\mathrm{cr}}^k$ converge absolutely in norm, so $\pi_m(S)^{-1}=(g\otimes 1_{\mathcal F})F_2^{-1}F_1^{-1}$ in $B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))$ (where $\pi_m:=\operatorname{id}_{M_m(\mathbb C)}\otimes\pi$), and $C^*$-inverse-closedness of $M_m(\mathcal N_{\mathcal F})$ yields $S^{-1}\in M_m(\mathcal N)\subseteq M_m(\mathcal M)$.
Because $F_1^{-1}(v\otimes\Omega)=v\otimes\Omega$ and $(F_2^{-1}-1_m\otimes 1_{\mathcal F})(v\otimes\Omega)\perp\mathbb C^m\otimes\Omega$, evaluating $\pi_m(S)^{-1}$ on $\mathbb C^m\otimes\Omega$ yields $E_m(S^{-1})=g$.
Taking adjoints gives $\pi_m((S^*)^{-1})=(F_1^*)^{-1}(F_2^*)^{-1}(g^*\otimes 1_{\mathcal F})$; since $A_{\mathrm{cr}}^*$ annihilates $\mathbb C^m\otimes\Omega$, $(F_2^*)^{-1}(g^*v\otimes\Omega)=g^*v\otimes\Omega$, so $\pi_m((S^*)^{-1})(v\otimes\Omega)=\sum_{k=0}^\infty(-1)^k(A_{\mathrm{ann}}^*)^k(g^*v\otimes\Omega)$, whose $k$th summand lies in $\mathbb C^m\otimes(\mathbb C^n)^{\otimes k}$.
Pairwise orthogonality of the tensor levels and $\mathcal K_g\circ\Psi^k=\Psi_g^k\circ\mathcal K_g$ therefore yield, for all $u,v\in\mathbb C^m$,
\[
 \bigl\langle u,E_m\bigl((S^*S)^{-1}\bigr)v\bigr\rangle
   =\sum_{k=0}^\infty\bigl\langle g^*u\otimes\Omega,A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k(g^*v\otimes\Omega)\bigr\rangle
   =\Bigl\langle u,g\Bigl(\sum_{k=0}^\infty\Psi^k(1_m)\Bigr)g^*v\Bigr\rangle
   =\Bigl\langle u,\Bigl(\sum_{k=0}^\infty\Psi_g^k(gg^*)\Bigr)v\Bigr\rangle,
\]
proving $E_m((S^*S)^{-1})=\sum_{k=0}^\infty\Psi_g^k(gg^*)=(\operatorname{id}-\Psi_g)^{-1}(gg^*)$.
Applying the exact same result to $(S^*,g^*)$—which satisfies $a_0^*=(g^*)^{-1}+\rho^*(g^*)$ and $r(\Psi_{g^*,S^*})=r(\widetilde\Psi_{g^*})=r(\Psi_g)<1$—yields $E_m((SS^*)^{-1})=E_m(((S^*)^*S^*)^{-1})=\sum_{k=0}^\infty\widetilde\Psi_{g^*}^k(g^*g)=(\operatorname{id}-\widetilde\Psi_{g^*})^{-1}(g^*g)$, completing (3.0).

Now turn to the equivalences (i)--(iv) and the structure of $\mathcal M_{\min}(S)$.
Since $\Phi:M_m(\mathbb C)_{>0}^2\to\mathcal D_\eta$ is a real-analytic diffeomorphism and $\mathcal W_S$ is smooth on the open set $\mathcal D_\eta$, $\text{(i)}\Rightarrow\text{(ii)}$ is immediate, and by (6), $(c_1,c_2)\in\mathcal D_\eta$ is a critical point of $\mathcal W_S$ if and only if $U:=c_1^{1/2}Yc_2^{1/2}\in U(m)$ for $Y=h_{c_1,c_2}$, equivalently $Y$ is invertible with $c_1Yc_2=Y^{-*}$ (equivalently $Y^{-*}+\rho(Y^*)=a_0$).
By geodesic convexity of $\mathcal W_S$ on the geodesically convex open set $\mathcal D_\eta$ (Equation (4)), every critical point is a global minimizer, and $\mathcal M_{\min}(S)$ coincides with the global-minimizer set and is geodesically convex in $\mathcal D_\eta$.

For $\text{(ii)}\Rightarrow\text{(iv)}$, take $(c_1,c_2)\in\mathcal M_{\min}(S)$ with $Y=h_{c_1,c_2}$, $U=c_1^{1/2}Yc_2^{1/2}\in U(m)$ and $g:=Y^*=c_2^{-1/2}U^*c_1^{-1/2}\in GL_m(\mathbb C)$, so $a_0=g^{-1}+\rho(g)$ and $c_2=(g c_1 g^*)^{-1}$.
For $\Psi(x):=\eta(gxg^*)$, direct substitution gives
\[
 \mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}(x)
   =\bigl(\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr)(U^*xU),
 \tag{12}
\]
so $r(\Psi_g)=r(\Psi)=r(\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2})\le\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\|_{2\to 2}<1$, proving (iv).
Part (3.0) immediately gives $\text{(iv)}\Rightarrow\text{(iii)}$ and uniquely identifies $g=E_m(S^{-1})$ (hence $Y=g^*=E_m((S^*)^{-1})=:Z_*$).

For $\text{(iii)}\Rightarrow\text{(i)}$, when $S$ is boundedly invertible, norm continuity of inversion as $\varepsilon\downarrow 0$ gives $(b_{1,\varepsilon},b_{2,\varepsilon})\to(b_{1,*},b_{2,*})=(E_m((SS^*)^{-1}),E_m((S^*S)^{-1}))\in M_m(\mathbb C)_{>0}^2$, $(c_{1,\varepsilon},c_{2,\varepsilon})=\Phi(b_{1,\varepsilon},b_{2,\varepsilon})\to(c_{1,*},c_{2,*}):=\Phi(b_{1,*},b_{2,*})\in\mathcal D_\eta$, $Y_\varepsilon\to E_m((S^*)^{-1})=Z_*$ and $\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_{1,\varepsilon}+b_{2,\varepsilon})\to 0$.
Passing to $\varepsilon\downarrow 0$ in $h_{c_{1,\varepsilon},c_{2,\varepsilon}}=Y_\varepsilon$ and (11) yields $h_{c_{1,*},c_{2,*}}=Z_*$ and $\mathcal W_S(c_{1,*},c_{2,*})=2m\log\Delta(S)$, so $(c_{1,*},c_{2,*})\in\mathcal M_{\min}(S)$ and $(b_{1,*},b_{2,*})\in\mathcal N_{\min}(S)$, proving $\text{(iii)}\Rightarrow\text{(i)}$ and (3.3) (together with the two series from (3.0)).
From $(c_{1,*},c_{2,*})\in\mathcal M_{\min}(S)$ we obtain $c_{1,*}^{1/2}Z_*c_{2,*}^{1/2}\in U(m)$, so $Z_*$ is invertible and $a_0=Z_*^{-*}+\rho(Z_*^*)$, making $c_1Z_*c_2=Z_*^{-*}$, $c_1^{1/2}Z_*c_2^{1/2}\in U(m)$, $h_{c_1,c_2}=Z_*$ and $(c_1,c_2)\in\mathcal M_{\min}(S)$ pairwise equivalent on $\mathcal D_\eta$ (proving (3.1)).
For $c_1>0$ and $c_2=(Z_*^*c_1Z_*)^{-1}$, (12) gives $\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\|_{2\to 2}=\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}$, identifying $\mathcal M_{\min}(S)$ as the real-analytic graph of $c_1\mapsto(Z_*^*c_1Z_*)^{-1}$ over the nonempty open set $\mathcal O\subset M_m(\mathbb C)_{\mathrm{sa}}$; geodesic convexity makes $\mathcal M_{\min}(S)$, $\mathcal O$ and $\mathcal N_{\min}(S)=\Phi^{-1}(\mathcal M_{\min}(S))$ connected, and makes $\mathcal M_{\min}(S)$ and $\mathcal N_{\min}(S)$ real-analytic embedded submanifolds of real dimension $m^2$, proving (3.2).

### Proof of Part 4: direct reductions to the selfadjoint strict Hilbert--Schmidt and single-matrix chiral formulas

For (4.1), assume $a_k=a_k^*$ for $0\le k\le n$ (so $\eta=\eta^*=\rho$ and $S=S^*$).
For any $c\in M_m(\mathbb C)_{>0}$, $\mathcal C_c^{-1/2}\eta\mathcal C_c^{-1/2}$ is completely positive and Hilbert--Schmidt selfadjoint, so its largest eigenvalue equals its Hilbert--Schmidt norm, whence $c\in\mathcal B_\eta\iff(c,c)\in\mathcal D_\eta$.
For $c\in\mathcal B_\eta$, $\mathcal C_c+\eta$ is positive definite and complex-linearly invertible on $M_m(\mathbb C)$, $h_c:=(\mathcal C_c+\eta)^{-1}(a_0)=h_c^*$ solves $ch_cc+\rho(h_c^*)=a_0$, so $h_{c,c}=h_c$ and $\frac1{2m}\mathcal W_S(c,c)=-\frac12+\frac1m\log\det c+\frac1{2m}\operatorname{Tr}_m(a_0h_c)=:\Phi_{\mathrm{HS}}(c)$.
By Part 2, $\log\Delta(S)\le\Phi_{\mathrm{HS}}(c)$ for every $c\in\mathcal B_\eta$.
Conversely, for every $\varepsilon>0$, $SS^*=S^*S=S^2$ gives $b_{1,\varepsilon}=b_{2,\varepsilon}=:b_\varepsilon$, hence $c_{1,\varepsilon}=c_{2,\varepsilon}=b_\varepsilon^{-1}\#(1_m+\eta(b_\varepsilon))=:c_{b_\varepsilon}\in\mathcal B_\eta$, and (11) gives $\inf_{c\in\mathcal B_\eta}\Phi_{\mathrm{HS}}(c)\le\Phi_{\mathrm{HS}}(c_{b_\varepsilon})=\frac1{2m}\mathcal W_S(c_{b_\varepsilon},c_{b_\varepsilon})\le\log\Delta_\varepsilon(S)\downarrow\log\Delta(S)$, proving (4.1).

For (4.2), let $a_0,\ldots,a_n\in M_m(\mathbb C)$ be arbitrary and $b\in M_m(\mathbb C)_{>0}$.
Putting $D_j:=b^{-1/2}Y^*a_jb^{1/2}$, Cauchy--Schwarz $|\operatorname{Tr}_m(D_j^2)|\le\operatorname{Tr}_m(D_j^*D_j)$ gives $\langle Y,\mathcal T_b(Y)\rangle_{\mathbb R}=\operatorname{Tr}_m(Y^*(1_m+\eta(b))Yb^{-1})+\operatorname{Re}\operatorname{Tr}_m(Y^*\rho(Y^*))\ge\operatorname{Tr}_m(Y^*Yb^{-1})>0$ for $Y\ne 0$, proving selfadjointness and real-linear invertibility of $\mathcal T_b$ and the inner maximum $\operatorname{Re}\operatorname{Tr}_m(a_0^*Z_b)=\max_{Y\in M_m(\mathbb C)}\{2\operatorname{Re}\operatorname{Tr}_m(a_0^*Y)-\langle Y,\mathcal T_b(Y)\rangle_{\mathbb R}\}$.
Fix $\varepsilon>0$ and retain $Q_j=\varepsilon b_{j,\varepsilon}$, $B_1=\varepsilon H_{b_{2,\varepsilon}}$, $B_2=\varepsilon\widetilde H_{b_{1,\varepsilon}}$, $P_1,P_2,\widetilde Y,Y_\varepsilon$ from Proof of Part 2.
Taking determinants in (10) (where $P_1(1_m+\widetilde Y\widetilde Y^*)P_1=1_m$ and $P_2(1_m+\widetilde Y^*\widetilde Y)P_2=1_m$) yields $\det P_1^2=\det P_2^2$, i.e., $\det b_{1,\varepsilon}\,\det H_{b_{2,\varepsilon}}=\det b_{2,\varepsilon}\,\det\widetilde H_{b_{1,\varepsilon}}$, so (2) gives
\[
 \log\det c_{1,\varepsilon}+\log\det c_{2,\varepsilon}
   =\log\det H_{b_{2,\varepsilon}}-\log\det b_{2,\varepsilon}
   =\log\det\widetilde H_{b_{1,\varepsilon}}-\log\det b_{1,\varepsilon}.
\]
Meanwhile $B_1Y_\varepsilon Q_2^{-1}=D=Q_1^{-1}Y_\varepsilon B_2$ with $D=a_0-\rho(Y_\varepsilon^*)$ gives $Z_{b_{2,\varepsilon}}(S)=Y_\varepsilon=h_{c_{1,\varepsilon},c_{2,\varepsilon}}=(Z_{b_{1,\varepsilon}}(S^*))^*$, and $\operatorname{Tr}_m b_{1,\varepsilon}=m\varphi_m((SS^*+\varepsilon^2 1_m)^{-1})=m\varphi_m((S^*S+\varepsilon^2 1_m)^{-1})=\operatorname{Tr}_m b_{2,\varepsilon}$.
Term-by-term comparison with (11) therefore yields directly
\[
 2m\log\Delta_\varepsilon(S)
   =\mathcal G_\varepsilon(b_{1,\varepsilon},b_{2,\varepsilon})
   =\mathcal V_S(b_{2,\varepsilon})+\varepsilon^2\operatorname{Tr}_m b_{2,\varepsilon}
   =\mathcal V_{S^*}(b_{1,\varepsilon})+\varepsilon^2\operatorname{Tr}_m b_{1,\varepsilon}.
 \tag{13}
\]
Now apply [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) Equation (6) to the $2m\times 2m$ selfadjoint pencil $\mathscr H$ at $B=\operatorname{diag}(b_1,b_2)>0$: since $c_B=B^{-1}\#(1_{2m}+\Theta(B))=\operatorname{diag}(\Phi(b_1,b_2))$, $\Phi_{\mathrm{HS}}^{\mathscr H}(c_B)=\frac{1}{2m}\mathcal W_S(\Phi(b_1,b_2))$ and $\Phi_{\mathrm{gen}}^{\mathscr H}(B)=\frac{1}{4m}(\mathcal V_{S^*}(b_1)+\mathcal V_S(b_2))$, this gives $\mathcal W_S(\Phi(b_1,b_2))\le\frac12(\mathcal V_{S^*}(b_1)+\mathcal V_S(b_2))$.
Evaluating (11) at $b_1:=b_{1,\varepsilon}$ and any $b_2:=b>0$ and using (13) yields
\[
 2m\log\Delta_\varepsilon(S)
   \le\mathcal G_\varepsilon(b_{1,\varepsilon},b)
   \le\frac12\bigl(\mathcal V_{S^*}(b_{1,\varepsilon})+\varepsilon^2\operatorname{Tr}_m b_{1,\varepsilon}\bigr)+\frac12\bigl(\mathcal V_S(b)+\varepsilon^2\operatorname{Tr}_m b\bigr)
   =m\log\Delta_\varepsilon(S)+\frac12\bigl(\mathcal V_S(b)+\varepsilon^2\operatorname{Tr}_m b\bigr).
\]
Subtracting $m\log\Delta_\varepsilon(S)$ proves $2m\log\Delta_\varepsilon(S)=\min_{b>0}\{\mathcal V_S(b)+\varepsilon^2\operatorname{Tr}_m b\}$, attained uniquely at $b_{2,\varepsilon}$ by uniqueness of $(b_{1,\varepsilon},b_{2,\varepsilon})$ in (11).
Sending $\varepsilon\downarrow 0$ proves $2m\log\Delta(S)=\inf_{b>0}\mathcal V_S(b)$ and the single-matrix determinant formula, and at $a_0=0$ gives $\inf_{b>0}\det(1_m+\eta(b))/\det b=\operatorname{cap}(\eta)$, $\Delta(\sum_{j=1}^n a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$, $\operatorname{cap}(\eta^*)=\operatorname{cap}(\eta)$ (from $\Delta(S)=\Delta(S^*)$) and the zero-mean reduction of Part 2.

Next suppose $b>0$ is a critical point of $\mathcal V_S$, and put $H:=1_m+\eta(b)$, $Y:=Z_b(S)$ and $P:=H^{-1}-Yb^{-1}Y^*$.
Differentiating $\mathcal V_S$ at fixed $Y$ gives $b^{-1}=\eta^*(P)+b^{-1}Y^*HYb^{-1}$.
With $U:=H^{1/2}Yb^{-1/2}$, $K:=1_m-U^*U$, $W:=1_m-UU^*$ and $\Lambda(x):=H^{-1/2}\eta(b^{1/2}xb^{1/2})H^{-1/2}$, we have $K=\Lambda^*(W)$ and $\Lambda(1_m)=1_m-H^{-1}\le(1-\delta)1_m$ ($\delta:=\|H\|^{-1}\in(0,1]$).
Testing $K=\Lambda^*(W)$ against $e_+-e_-$ ($e_\pm:=\mathbf{1}_{(0,\infty)}(\pm K)$) gives $\operatorname{Tr}_m|K|=\operatorname{Tr}_m(\Lambda(e_+-e_-)W)\le(1-\delta)\operatorname{Tr}_m|W|=(1-\delta)\operatorname{Tr}_m|K|$, forcing $K=0$.
Hence $U\in U(m)$, $P=0$, $g:=Y^*\in GL_m(\mathbb C)$ satisfies $a_0=g^{-1}+\rho(g)$, and $b=g(1_m+\eta(b))g^*$ reads $b-\Psi_g(b)=gg^*>0$.
Therefore $\Psi_g(b)=b-gg^*\le(1-\gamma)b$ for $\gamma:=\lambda_{\min}(b^{-1/2}gg^*b^{-1/2})\in(0,1]$, so $r(\Psi_g)\le 1-\gamma<1$ and $b=(\operatorname{id}-\Psi_g)^{-1}(gg^*)$.
By Part (3.0), $S$ is immediately boundedly invertible in $M_m(\mathcal M)$ with $Y=g^*=E_m((S^*)^{-1})$ and $b=(\operatorname{id}-\Psi_g)^{-1}(gg^*)=E_m((S^*S)^{-1})$.
Conversely, when $S$ is boundedly invertible, letting $\varepsilon\downarrow 0$ in (13) shows that $b_{2,*}=E_m((S^*S)^{-1})$ attains $\inf_{b>0}\mathcal V_S(b)$ with $Z_{b_{2,*}}=E_m((S^*)^{-1})$.

Finally, replacing $S$ by $e^{i\theta}S$ preserves $\eta(b)$, multiplies $\rho$ by $e^{2i\theta}$ and sends $Z_b(S)$ to $e^{i\theta}Z_b(S)$, giving $\mathcal V_{e^{i\theta}S}(b)=\mathcal V_S(b)$.
For the left-handed dual at $p\in M_m(\mathbb C)_{>0}$, $(\mathcal T_p^{(L)}(W))^*=\mathcal T_{p,S^*}(W^*)$ gives $\widetilde Z_p=(Z_p(S^*))^*$ and $\mathcal V_S^{(L)}(p)=\mathcal V_{S^*}(p)$, with unique minimizer $b_{1,*}=E_m((SS^*)^{-1})$ and $\widetilde Z_{b_{1,*}}=E_m((S^*)^{-1})$ when $S$ is invertible.
If a map $S\mapsto b(S)\in M_m(\mathbb C)_{>0}$ on invertible pencils satisfies $b(S^*)=b(S)$ and $b(u_1Su_2^*)=u_2b(S)u_2^*$ for all $u_1,u_2\in U(m)$, then $u_1b(S)u_1^*=b(u_2S^*u_1^*)=b((u_1Su_2^*)^*)=b(u_1Su_2^*)=u_2b(S)u_2^*$; setting $u_2=1_m$ forces $b(S)$ to commute with $U(m)$ and hence lie in $\mathbb R_{>0}1_m$ (excluding non-scalar values such as $E_m(S^{-2})=\operatorname{diag}(1,1/4)$ at $n=0$, $S=\operatorname{diag}(1,2)$ when $m\ge 2$).

## Scope and review boundary

This revision gives a streamlined, completely self-contained proof of Parts 1--4 across all $m\ge 1$, $n\ge 0$ and arbitrary complex coefficient matrices, incorporating the four substantive proof simplifications above (algebraic midpoint log-convexity of $\mathcal D_\eta$, unified geodesic second-derivative identity, unified Fock-space invertibility and two-sided minimizer-series criterion, and term-by-term evaluation of the regularized single-matrix minimum).
It preserves [Yin_C_F0531_v1](Yin_C_F0531_v1.md), [Yin_C_F0531_v2](Yin_C_F0531_v2.md), [Yin_C_F0531_v3](Yin_C_F0531_v3.md) and [Yin_C_F0531_v4](Yin_C_F0531_v4.md) untouched and does not reopen completed Task [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).

## Current assessment
[Selected decision](#decision-proved-v5-20261219)

## Assessment history

Prior decisions are retained in [Yin_C_F0531_v4](Yin_C_F0531_v4.md#assessment-history).

### Decision proved-v5-20261219

| Field | Value |
| --- | --- |
| date | 2026-12-19T03:15 |
| status | proved |
| reason | Isolated independent proof review Yin_R_F0535_v5 passed with zero mathematical defects across all Parts 1--4 and all four proof simplifications (algebraic midpoint log-convexity of D_eta, unified geodesic second-derivative identity, Part (3.0) Fock-space invertibility and two-sided minimizer-series criterion, and term-by-term regularized evaluation plus single-matrix critical-point uniqueness in Part (4.2)). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Complete Parts 1--4 statement across all m>=1, n>=0 and arbitrary complex coefficients, including Part (3.0) Fock-space invertibility and two-sided minimizer-series criterion. |
| argument | [Complete proof](#argument) | Complete streamlined proof of Parts 1--4 with all four substantive simplifications. |
| review | [Isolated independent proof review Yin_R_F0535_v5](../audits/reviews/Yin_R_F0535_v5.md#finding) | Isolated independent review checking every step of Parts 1--4, edge cases, and compatibility with Yin_C_F0119_v1, Yin_C_F0127_v4, Yin_C_F0182_v2 and NS06-U004; verdict PASS. |
| dependency | [Yin_C_F0119_v1 Dyson equation and regularized primitive](Yin_C_F0119_v1.md#yin_c_f0119) | Upper-half-plane resolvent Dyson Equation (1), regularized logarithmic primitive Equation (11) and monotone limit log Delta_epsilon(S) downarrow log Delta(S) for the 2m x 2m hermitization across all n>=0. |
| dependency | [Yin_C_F0127_v4 Fock realization](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) | Full Fock space GNS isomorphism and Equation (12) power identities in #fock-space-realization-and-direct-power-decay-inversion. |
| dependency | [Yin_C_F0182_v2 pointwise quadratic-energy comparison](Yin_C_F0182_v2.md#statement) | Finite-dimensional pointwise objective inequality Equation (6) applied in matrix size 2m to the selfadjoint hermitization at block-diagonal B = diag(b_1, b_2) > 0 in Part (4.2). |
| dependency | [NS06-U004 semicircular moments](../audits/literature/NS06/Yin_U004.md#ns06-u004) | Color-preserving noncrossing-pairing mixed-moment formula Equation (14.5) underlying the full Fock space GNS realization. |

### Decision registration-v5-20261219

| Field | Value |
| --- | --- |
| date | 2026-12-19T03:06 |
| status | open |
| reason | Register Yin_C_F0531_v5 with the four substantive proof simplifications (algebraic log-convexity of D_eta, unified geodesic second-derivative identity, unified Fock-space invertibility and two-sided series criterion, and term-by-term regularized evaluation in Part (4.2)), pending isolated independent review in Yin_R_F0535_v5. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Complete Parts 1--4 statement across all m>=1, n>=0 and arbitrary complex coefficients, including Part (3.0) Fock-space invertibility and two-sided minimizer-series criterion. |
| argument | [Complete proof](#argument) | Complete streamlined proof of Parts 1--4 with all four substantive simplifications. |
| dependency | [Yin_C_F0119_v1 Dyson equation and regularized primitive](Yin_C_F0119_v1.md#yin_c_f0119) | Upper-half-plane resolvent Dyson Equation (1), regularized logarithmic primitive Equation (11) and monotone limit log Delta_epsilon(S) downarrow log Delta(S) for the 2m x 2m hermitization across all n>=0. |
| dependency | [Yin_C_F0127_v4 Fock realization](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) | Full Fock space GNS isomorphism and Equation (12) power identities in #fock-space-realization-and-direct-power-decay-inversion. |
| dependency | [Yin_C_F0182_v2 pointwise quadratic-energy comparison](Yin_C_F0182_v2.md#statement) | Finite-dimensional pointwise objective inequality Equation (6) applied in matrix size 2m to the selfadjoint hermitization at block-diagonal B = diag(b_1, b_2) > 0 in Part (4.2). |
| dependency | [NS06-U004 semicircular moments](../audits/literature/NS06/Yin_U004.md#ns06-u004) | Color-preserving noncrossing-pairing mixed-moment formula Equation (14.5) underlying the full Fock space GNS realization. |
