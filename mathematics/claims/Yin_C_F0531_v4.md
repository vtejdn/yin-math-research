---
author: Yin
---

# Direct geodesic-convexity proof of the symmetric two-positive-matrix affine semicircular determinant theorem, connected minimizer manifold and chiral/selfadjoint reductions

## Revision overview and proof-version status

Record kind: revised statement and self-contained direct symmetry-first proof version of [Yin_C_F0531](Yin_C_F0531_v3.md#statement), addressing the two closing-sentence repairs in Part (4.2) identified by isolated independent review [Yin_R_F0535_v3](../audits/reviews/Yin_R_F0535_v3.md#finding).
Date: 2026-12-18.
Related completed goal (not reopened): [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This version preserves [Yin_C_F0531_v1](Yin_C_F0531_v1.md), [Yin_C_F0531_v2](Yin_C_F0531_v2.md) and [Yin_C_F0531_v3](Yin_C_F0531_v3.md) untouched.

Compared with [Yin_C_F0531_v2](Yin_C_F0531_v2.md), which derived the symmetric two-positive-matrix determinant formula after proving both the single-matrix chiral formula [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) and the global Hilbert--Schmidt comparison [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement), this revision establishes the symmetric two-positive-matrix theorem directly from the Dyson equation of the block hermitization via geodesic convexity on the strict Hilbert--Schmidt domain $\mathcal D_\eta$, and then deduces both the selfadjoint strict Hilbert--Schmidt formula and the single-matrix chiral formula as short corollaries:

1. Full $GL_m(\mathbb C)_L\times GL_m(\mathbb C)_R$ equivariance of $\mathcal D_\eta$ and $\mathcal W_S$ is established alongside $O(2)$ invariance, reducing local geodesic derivatives at any point of $\mathcal D_\eta$ to $(1_m,1_m)$.
2. The open domain $\mathcal D_\eta$ is proved to be geodesically convex (hence connected) in $M_m(\mathbb C)_{>0}^2$, the logarithmic objective $\mathcal W_S$ is proved to be geodesically convex on $\mathcal D_\eta$, and the trace regularizer $\operatorname{Tr}_m(b_1+b_2)$ (in $(c_1,c_2)$-coordinates via $(b_1,b_2)=\Phi^{-1}(c_1,c_2)$) is proved to be strictly geodesically convex on $\mathcal D_\eta$.
3. For every $\varepsilon>0$, the symmetric regularized objective $\mathcal G_\varepsilon(b_1,b_2):=\mathcal W_S(\Phi(b_1,b_2))+\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_1+b_2)$ attains its unique global minimum (and unique critical point) at $(b_{1,\varepsilon},b_{2,\varepsilon})=(E_m((SS^*+\varepsilon^2 1_m)^{-1}),E_m((S^*S+\varepsilon^2 1_m)^{-1}))$ with exact value $2m\log\Delta_\varepsilon(S)$ and inner solution $Z_{b_{1,\varepsilon},b_{2,\varepsilon}}=E_m((SS^*+\varepsilon^2 1_m)^{-1}S)$; letting $\varepsilon\downarrow 0$ proves the symmetric determinant formulas directly without [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) or [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement), and exhibits the canonical symmetric minimizer $(b_{1,*},b_{2,*})$ as the $\varepsilon\downarrow 0$ zero-viscosity limit when $S$ is invertible.
4. Geodesic convexity of $\mathcal W_S$ on the geodesically convex domain $\mathcal D_\eta$ proves that the $m^2$-dimensional minimizer manifold $\mathcal M_{\min}(S)$ is geodesically convex in $\mathcal D_\eta$, and hence both $\mathcal M_{\min}(S)$ and $\mathcal N_{\min}(S)=\Phi^{-1}(\mathcal M_{\min}(S))$ are connected whenever $S$ is invertible.
5. Diagonal specialization $c_1=c_2=c\in\mathcal B_\eta$ yields the selfadjoint strict Hilbert--Schmidt determinant formula in six lines (eliminating the corner/involution global comparison argument of [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement)), while anchoring $b_1=b_{1,\varepsilon}$ in the $2m\times 2m$ pointwise quadratic comparison [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) yields the regularized and unregularized single-matrix chiral formulas (and capacity duality $\operatorname{cap}(\eta^*)=\operatorname{cap}(\eta)$) in five lines.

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

1. **(Bipartite norm equality and geodesic convexity of $\mathcal D_\eta$.)** For every $c_1,c_2\in M_m(\mathbb C)_{>0}$ with $c:=\operatorname{diag}(c_1,c_2)$,
   \[
    \bigl\|\mathcal C_{c^{-1/2}}\Theta\mathcal C_{c^{-1/2}}\bigr\|_{2\to 2}
      =\lambda_{\max}\bigl(\mathcal C_{c^{-1/2}}\Theta\mathcal C_{c^{-1/2}}\bigr)
      =\bigl\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr\|_{2\to 2},
   \]
   so $\operatorname{diag}(c_1,c_2)\in\mathcal B_\Theta$ if and only if $(c_1,c_2)\in\mathcal D_\eta$.
   Moreover, $\mathcal D_\eta$ is geodesically convex in $M_m(\mathbb C)_{>0}^2$: for any $(c_1^{(0)},c_2^{(0)}),(c_1^{(1)},c_2^{(1)})\in\mathcal D_\eta$ and $k_j:=\log((c_j^{(0)})^{-1/2}c_j^{(1)}(c_j^{(0)})^{-1/2})\in M_m(\mathbb C)_{\mathrm{sa}}$, the product positive-cone geodesic $c_j(t):=(c_j^{(0)})^{1/2}e^{tk_j}(c_j^{(0)})^{1/2}$ ($j=1,2$) satisfies
   \[
    \bigl\|\mathcal C_{c_1(t)}^{-1/2}\eta\mathcal C_{c_2(t)}^{-1/2}\bigr\|_{2\to 2}
      \le\max\Bigl\{\bigl\|\mathcal C_{c_1^{(0)}}^{-1/2}\eta\mathcal C_{c_2^{(0)}}^{-1/2}\bigr\|_{2\to 2},\;\bigl\|\mathcal C_{c_1^{(1)}}^{-1/2}\eta\mathcal C_{c_2^{(1)}}^{-1/2}\bigr\|_{2\to 2}\Bigr\}<1
    \qquad (t\in[0,1]).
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

### 3. Attainment, connected geodesically convex $m^2$-dimensional minimizer manifold and three single-equation characterizations

For every affine semicircular pencil $S$ ($n\ge 0$), the following are equivalent:

- (i) the infimum of $\mathcal W_S$ on $\mathcal D_\eta$ (equivalently, of $\mathcal W_S\circ\Phi$ on $M_m(\mathbb C)_{>0}^2$) is attained;
- (ii) $\mathcal W_S$ has a critical point in $\mathcal D_\eta$ (equivalently, $\mathcal W_S\circ\Phi$ has a critical point in $M_m(\mathbb C)_{>0}^2$);
- (iii) $S$ has a bounded everywhere-defined inverse in $M_m(\mathcal M)$.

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

When (i)--(iii) hold:

1. The matrix $Z_*:=E_m((S^*)^{-1})\in M_m(\mathbb C)$ is invertible (with $a_0=Z_*^{-*}+\rho(Z_*^*)$), and $\mathcal M_{\min}(S)$ admits the three equivalent symmetric single-equation characterizations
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
    (b_{1,*},b_{2,*})=\Bigl(E_m\bigl((SS^*)^{-1}\bigr),\;E_m\bigl((S^*S)^{-1}\bigr)\Bigr)\in\mathcal N_{\min}(S).
   \]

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

- [Yin_C_F0119_v1](Yin_C_F0119_v1.md#yin_c_f0119) (`proved`): for the selfadjoint hermitization $\mathscr H=\left(\begin{smallmatrix}0&S\\S^*&0\end{smallmatrix}\right)=A\otimes 1_{\mathcal M}+\sum_{j=1}^n B_j\otimes s_j$ (with $A=\left(\begin{smallmatrix}0&a_0\\a_0^*&0\end{smallmatrix}\right)$ and $n\ge 0$) and every $\varepsilon>0$, the expected resolvent $G_\varepsilon:=E_{2m}((i\varepsilon 1_{2m}-\mathscr H)^{-1})$ satisfies $G_\varepsilon^{-1}=i\varepsilon 1_{2m}-A-\Theta(G_\varepsilon)$ (Equation (1)) and the exact regularized logarithmic primitive $2m\log\Delta_\varepsilon(S)=-\log|\det G_\varepsilon|+\frac12\operatorname{Re}\operatorname{Tr}_{2m}(\Theta(G_\varepsilon)G_\varepsilon)$ (Equation (11)) with $\log\Delta_\varepsilon(S)\downarrow\log\Delta(S)$ as $\varepsilon\downarrow 0$ (none of which uses the centered MS24 identity).
- [Yin_C_F0127_v4](Yin_C_F0127_v4.md#statement) (`proved`, independently reviewed in [Yin_R_F0392_v3](../audits/reviews/Yin_R_F0392_v3.md#c-f0127-v4-finding)) together with [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004): used solely for the full Fock space realization $\pi:\mathcal N:=W^*(s_1,\ldots,s_n)\xrightarrow{\sim}\mathcal N_{\mathcal F}\subseteq B(\mathcal F(\mathbb C^n))$ and the operator power identities Equation (12) in [#fock-space-realization-and-direct-power-decay-inversion](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion), plus the single-matrix critical-point uniqueness in Part (4.2).
- [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) (`proved`, independently reviewed in [Yin_R_F0392_v3](../audits/reviews/Yin_R_F0392_v3.md#c-f0182-v2-finding)): finite-dimensional pointwise quadratic-energy inequality (Equation (6), applied to the $2m\times 2m$ matrix pencil $\mathscr H$ at block-diagonal $B=\operatorname{diag}(b_1,b_2)>0$), used only in Part (4.2) to deduce the single-matrix chiral formula from Part 2.

Neither [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement), [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement), [Yin_C_F0120_v1](Yin_C_F0120_v1.md#yin_c_f0120), [Yin_C_F0165_v1](Yin_C_F0165_v1.md#statement) nor the centered MS24 determinant identity is used as a premise; both the selfadjoint strict Hilbert--Schmidt formula and the single-matrix chiral formula are recovered in Part 4 as consequences of Part 2.

## Argument

### Proof of Part 1: bipartite norm identity, diffeomorphism $\Phi$, symmetries and geodesic convexity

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

To prove geodesic convexity of $\mathcal D_\eta$, note first that whenever $g\in GL_m(\mathbb C)$ and $c:=gg^*\in M_m(\mathbb C)_{>0}$, the matrix $u:=g^{-1}c^{1/2}$ satisfies $uu^*=g^{-1}c(g^*)^{-1}=1_m$, so $u\in U(m)$, $c^{1/2}=gu$ and $c^{-1/2}=u^*g^{-1}=(g^*)^{-1}u$ (by Hermiticity of $c^{-1/2}$).
Now take $(c_1^{(0)},c_2^{(0)}),(c_1^{(1)},c_2^{(1)})\in\mathcal D_\eta$, put $k_j:=\log((c_j^{(0)})^{-1/2}c_j^{(1)}(c_j^{(0)})^{-1/2})\in M_m(\mathbb C)_{\mathrm{sa}}$ and $g_j(t):=(c_j^{(0)})^{1/2}e^{tk_j/2}\in GL_m(\mathbb C)$ for $t\in\mathbb R$ ($j=1,2$), so that $c_j(t):=g_j(t)g_j(t)^*=(c_j^{(0)})^{1/2}e^{tk_j}(c_j^{(0)})^{1/2}>0$ is the product geodesic joining the two pairs as $t$ runs from $0$ to $1$.
With $u_j(t):=g_j(t)^{-1}c_j(t)^{1/2}\in U(m)$, we have $c_j(t)^{-1/2}=u_j(t)^*e^{-tk_j/2}(c_j^{(0)})^{-1/2}=(c_j^{(0)})^{-1/2}e^{-tk_j/2}u_j(t)$, and therefore
\[
 \mathcal C_{c_1(t)}^{-1/2}\eta\mathcal C_{c_2(t)}^{-1/2}(x)
   =u_1(t)^*\Bigl(M(t)\bigl(u_2(t)xu_2(t)^*\bigr)\Bigr)u_1(t),
\]
where $\widetilde\eta_0:=\mathcal C_{c_1^{(0)}}^{-1/2}\eta\mathcal C_{c_2^{(0)}}^{-1/2}$ and $M(t)(x):=e^{-tk_1/2}\widetilde\eta_0(e^{-tk_2/2}xe^{-tk_2/2})e^{-tk_1/2}$.
On $(M_m(\mathbb C),\langle\cdot,\cdot\rangle)$, the commuting left- and right-multiplication operators $L_{k_j}(x):=k_jx$ and $R_{k_j}(x):=xk_j$ are selfadjoint, so $H_j:=\frac12(L_{k_j}+R_{k_j})$ is selfadjoint with $e^{-zH_j}(x)=e^{-zk_j/2}xe^{-zk_j/2}$ for all $z\in\mathbb C$, and $M(t)=e^{-tH_1}\widetilde\eta_0e^{-tH_2}$.
Since $x\mapsto u_j(t)xu_j(t)^*$ are Hilbert--Schmidt unitaries, $\|\mathcal C_{c_1(t)}^{-1/2}\eta\mathcal C_{c_2(t)}^{-1/2}\|_{2\to 2}=\|M(t)\|_{2\to 2}$.
Put $a:=\max\{\|M(0)\|_{2\to 2},\|M(1)\|_{2\to 2}\}<1$.
If $a=0$, then $\widetilde\eta_0=0$ and $\|M(t)\|_{2\to 2}=0<1$ for all $t$.
If $a>0$, fix unit vectors $\xi,\zeta\in(M_m(\mathbb C),\|\cdot\|_{\mathrm{HS}})$ and consider the entire function $g(z):=\langle\xi,e^{-zH_1}\widetilde\eta_0e^{-zH_2}\zeta\rangle$ ($z=x+iy$).
Because $e^{-iyH_j}$ is unitary for $y\in\mathbb R$, $\|e^{-(x+iy)H_1}\widetilde\eta_0e^{-(x+iy)H_2}\|_{2\to 2}=\|M(x)\|_{2\to 2}$, so $|g(x+iy)|\le K:=\sup_{0\le x\le 1}\|M(x)\|_{2\to 2}<\infty$ on $0\le x\le 1$ and $|g(x+iy)|\le a$ when $x\in\{0,1\}$.
For any $\delta>0$, $g_\delta(z):=e^{\delta(z^2-1)}g(z)$ satisfies $|e^{\delta(z^2-1)}|=e^{\delta(x^2-1-y^2)}\le e^{-\delta y^2}$ on $0\le x\le 1$, so choosing $R>0$ with $Ke^{-\delta R^2}\le a$ and applying the maximum modulus principle on $[0,1]\times[-R,R]$ gives $|g_\delta(t)|\le a$ for all $t\in[0,1]$; letting $\delta\downarrow 0$ and taking the supremum over unit $\xi,\zeta$ proves $\|M(t)\|_{2\to 2}\le a<1$ for all $t\in[0,1]$.
Hence $\mathcal D_\eta$ is geodesically convex (and in particular path-connected); since $(t1_m,t1_m)\in\mathcal D_\eta$ for large $t>0$, $\mathcal D_\eta$ is nonempty.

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
attained uniquely at $Y=h_{c_1,c_2}=\mathcal S_{c_1,c_2}^{-1}(a_0)$ (note $\rho(Y^*)^*=\rho^*(Y)$).

For $g_1,g_2\in GL_m(\mathbb C)$, put $\widetilde S:=g_1Sg_2^*$ (coefficients $\widetilde a_k=g_1a_kg_2^*$) and $\widetilde c_j:=g_jc_jg_j^*=(g_jc_j^{1/2})(g_jc_j^{1/2})^*>0$.
Then $v_j:=(g_jc_j^{1/2})^{-1}\widetilde c_j^{1/2}\in U(m)$ satisfies $\widetilde c_j^{-1/2}g_j=v_j^*c_j^{-1/2}$ and $g_j^*\widetilde c_j^{-1/2}=c_j^{-1/2}v_j$, so $\mathcal C_{\widetilde c_1}^{-1/2}\eta_{\widetilde S}\mathcal C_{\widetilde c_2}^{-1/2}(x)=v_1^*(\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}(v_2xv_2^*))v_1$ has the same Hilbert--Schmidt norm as $\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}$.
Moreover, $\widetilde Y:=g_1^{-*}h_{c_1,c_2}g_2^{-1}$ solves $\widetilde c_1\widetilde Y\widetilde c_2+\rho_{\widetilde S}(\widetilde Y^*)=g_1(c_1h_{c_1,c_2}c_2+\rho(h_{c_1,c_2}^*))g_2^*=g_1a_0g_2^*$ and satisfies $\operatorname{Tr}_m((g_1a_0g_2^*)^*\widetilde Y)=\operatorname{Tr}_m(a_0^*h_{c_1,c_2})$, yielding $\mathcal W_{g_1Sg_2^*}(\widetilde c_1,\widetilde c_2)=\mathcal W_S(c_1,c_2)+\log|\det g_1|^2+\log|\det g_2|^2$ (and in particular $U(m)_L\times U(m)_R$ invariance when $g_1,g_2\in U(m)$).
Phase invariance under $S\mapsto e^{i\theta}S$ ($h_{c_1,c_2}\mapsto e^{i\theta}h_{c_1,c_2}$) and adjoint invariance under $S\mapsto S^*$ ($(c_1,c_2)\mapsto(c_2,c_1)$, $h_{c_2,c_1}(S^*)=h_{c_1,c_2}(S)^*$) follow directly from the definitions, transfer to $\mathcal W_S\circ\Phi$ by uniqueness of positive geometric means, and generate full $O(2)$ invariance on $(S_1,S_2)$.

Finally, let $\gamma(t)=(c_1(t),c_2(t))$ ($c_j(t)=(c_j^{(0)})^{1/2}e^{tk_j}(c_j^{(0)})^{1/2}$) be any product geodesic segment in $\mathcal D_\eta$, and fix any $t_0$.
Putting $g_{j,0}:=(c_j^{(0)})^{1/2}e^{t_0k_j/2}$ and $c_{j,0}:=c_j(t_0)=g_{j,0}g_{j,0}^*$, the unitary $u_{j,0}:=c_{j,0}^{-1/2}g_{j,0}\in U(m)$ and Hermitian matrix $\tilde k_j:=u_{j,0}k_ju_{j,0}^*$ satisfy, for all $s\in\mathbb R$,
\[
 c_j(t_0+s)=g_{j,0}e^{sk_j}g_{j,0}^*=c_{j,0}^{1/2}u_{j,0}e^{sk_j}u_{j,0}^*c_{j,0}^{1/2}=c_{j,0}^{1/2}e^{s\tilde k_j}c_{j,0}^{1/2}.
\]
Applying the $GL_m\times GL_m$ identity with $g_j=c_{j,0}^{-1/2}$ ($\widetilde S:=c_{1,0}^{-1/2}Sc_{2,0}^{-1/2}$, $\theta:=\|\eta_{\widetilde S}\|_{2\to 2}<1$) gives $\mathcal W_S(\gamma(t_0+s))=\mathcal W_{\widetilde S}(e^{s\tilde k_1},e^{s\tilde k_2})+\log\det c_{1,0}+\log\det c_{2,0}$.
Here $\log\det e^{s\tilde k_1}+\log\det e^{s\tilde k_2}=s\operatorname{Tr}_m(\tilde k_1+\tilde k_2)$ is affine in $s$, while $\mathcal S(s)(Z):=e^{s\tilde k_1}Ze^{s\tilde k_2}+\rho_{\widetilde S}(Z^*)$ satisfies $\mathcal S(0)=\mathcal S_{1,1,\widetilde S}$, $\mathcal S'(0)(Z)=\tilde k_1Z+Z\tilde k_2=:\mathcal L(Z)$ and $\mathcal S''(0)(Z)=\tilde k_1^2Z+2\tilde k_1Z\tilde k_2+Z\tilde k_2^2=\mathcal L^2(Z)$, with $\mathcal L$ selfadjoint for $\langle\cdot,\cdot\rangle_{\mathbb R}$.
Differentiating $\mathcal S(s)\widetilde Y(s)=\widetilde a_0$ twice at $s=0$ ($\widetilde Y'(0)=-\mathcal S(0)^{-1}\mathcal L\widetilde Y(0)$ and $\mathcal S(0)\widetilde Y''(0)=(2\mathcal L\mathcal S(0)^{-1}\mathcal L-\mathcal L^2)\widetilde Y(0)$) gives, for $q(s):=\langle\widetilde a_0,\widetilde Y(s)\rangle_{\mathbb R}=\langle\mathcal S(0)\widetilde Y(0),\widetilde Y(s)\rangle_{\mathbb R}$,
\[
 \frac{d^2}{dt^2}\Big|_{t=t_0}\mathcal W_S(\gamma(t))
   =q''(0)
   =\Bigl\langle\mathcal L\bigl(\widetilde Y(0)\bigr),\;\bigl(2\mathcal S_{1,1,\widetilde S}^{-1}-\operatorname{id}\bigr)\mathcal L\bigl(\widetilde Y(0)\bigr)\Bigr\rangle_{\mathbb R}
   \ge\frac{1-\theta}{1+\theta}\bigl\|\tilde k_1\widetilde Y(0)+\widetilde Y(0)\tilde k_2\bigr\|_{\mathrm{HS}}^2\ge 0,
 \tag{4}
\]
because $\mathcal S_{1,1,\widetilde S}\le(1+\theta)\operatorname{id}$ implies $2\mathcal S_{1,1,\widetilde S}^{-1}-\operatorname{id}\ge\frac{1-\theta}{1+\theta}\operatorname{id}>0$.
Similarly, put $c_0:=\operatorname{diag}(c_{1,0},c_{2,0})$, $\tilde k:=\operatorname{diag}(\tilde k_1,\tilde k_2)$, $\widetilde\Theta_0:=\mathcal C_{c_0^{-1/2}}\Theta\mathcal C_{c_0^{-1/2}}$ ($\|\widetilde\Theta_0\|_{2\to 2}=\theta<1$), and $\widetilde b(s):=c_0^{1/2}\operatorname{diag}(b_1(t_0+s),b_2(t_0+s))c_0^{1/2}>0$.
Conjugating $(\mathcal C_{c(t_0+s)}-\Theta)(\operatorname{diag}(b_1(t_0+s),b_2(t_0+s)))=1_{2m}$ by $\mathcal C_{c_0^{-1/2}}$ yields $\mathcal A(s)\widetilde b(s)=c_0^{-1}$, where $\mathcal A(s)(X):=e^{s\tilde k}Xe^{s\tilde k}-\widetilde\Theta_0(X)$ satisfies $\mathcal A(0)=\operatorname{id}-\widetilde\Theta_0\le(1+\theta)\operatorname{id}$, $\mathcal A'(0)(X)=\tilde kX+X\tilde k=:L_{\tilde k}(X)$ and $\mathcal A''(0)=L_{\tilde k}^2$.
Since $\operatorname{Tr}_m(b_1(t_0+s)+b_2(t_0+s))=\langle c_0^{-1},\widetilde b(s)\rangle=\langle\mathcal A(0)\widetilde b(0),\widetilde b(s)\rangle$, differentiating twice at $s=0$ gives
\[
 \frac{d^2}{dt^2}\Big|_{t=t_0}\operatorname{Tr}_m\bigl(b_1(t)+b_2(t)\bigr)
   =\Bigl\langle L_{\tilde k}\bigl(\widetilde b(0)\bigr),\;\bigl(2(\operatorname{id}-\widetilde\Theta_0)^{-1}-\operatorname{id}\bigr)L_{\tilde k}\bigl(\widetilde b(0)\bigr)\Bigr\rangle
   \ge\frac{1-\theta}{1+\theta}\bigl\|\tilde k\widetilde b(0)+\widetilde b(0)\tilde k\bigr\|_{\mathrm{HS}}^2.
 \tag{5}
\]
In an eigenbasis of $\widetilde b(0)>0$ (with positive eigenvalues $\beta_p>0$), $(\tilde k\widetilde b(0)+\widetilde b(0)\tilde k)_{pq}=(\beta_p+\beta_q)\tilde k_{pq}$, so $\tilde k\widetilde b(0)+\widetilde b(0)\tilde k=0\iff\tilde k=0\iff(k_1,k_2)=(0,0)$.
Hence (5) is strictly positive whenever $\gamma$ is nonconstant, completing Part 1.

### Proof of Part 2: exact symmetric regularized minimum and symmetric determinant formulas

Fix $\varepsilon>0$.
By (4) and (5), $\widetilde{\mathcal G}_\varepsilon$ is smooth and strictly geodesically convex on the geodesically convex open set $\mathcal D_\eta$: if $(c_1^*,c_2^*)\in\mathcal D_\eta$ satisfies $D\widetilde{\mathcal G}_\varepsilon(c_1^*,c_2^*)=0$, then along the unique geodesic $\gamma:[0,1]\to\mathcal D_\eta$ from $(c_1^*,c_2^*)$ to any other $(c_1,c_2)\in\mathcal D_\eta$, $\phi(t):=\widetilde{\mathcal G}_\varepsilon(\gamma(t))$ satisfies $\phi'(0)=0$ and $\phi''(t)>0$ on $[0,1]$, whence $\widetilde{\mathcal G}_\varepsilon(c_1,c_2)-\widetilde{\mathcal G}_\varepsilon(c_1^*,c_2^*)=\int_0^1(1-t)\phi''(t)\,dt>0$.
Thus any critical point of $\widetilde{\mathcal G}_\varepsilon$ in $\mathcal D_\eta$ is automatically its unique global minimizer and unique critical point on $\mathcal D_\eta$.

To compute the first variation of $\widetilde{\mathcal G}_\varepsilon$ at $(c_1,c_2)\in\mathcal D_\eta$ in arbitrary Hermitian directions $(\delta c_1,\delta c_2)$, put $Y:=h_{c_1,c_2}$, $c:=\operatorname{diag}(c_1,c_2)$, $\delta c:=\operatorname{diag}(\delta c_1,\delta c_2)$ and $b:=\operatorname{diag}(b_1,b_2)=(\mathcal C_c-\Theta)^{-1}(1_{2m})$.
Because the inner first variation in (3) vanishes at the unique maximizer $Y$, differentiating $\mathcal W_S$ at fixed $Y$ gives
\[
 D\mathcal W_S(c_1,c_2)[\delta c_1,\delta c_2]
   =\operatorname{Tr}_m\bigl((c_1^{-1}-Yc_2Y^*)\delta c_1\bigr)+\operatorname{Tr}_m\bigl((c_2^{-1}-Y^*c_1Y)\delta c_2\bigr).
 \tag{6}
\]
Differentiating $(\mathcal C_c-\Theta)(b)=1_{2m}$ gives $(\mathcal C_c-\Theta)(\delta b)=-((\delta c)bc+cb(\delta c))$, and Hilbert--Schmidt selfadjointness of $\mathcal C_c-\Theta$ with $(\mathcal C_c-\Theta)(b)=1_{2m}$ yields
\[
 D\operatorname{Tr}_m(b_1+b_2)[\delta c_1,\delta c_2]
   =\langle 1_{2m},\delta b\rangle
   =\bigl\langle b,(\mathcal C_c-\Theta)(\delta b)\bigr\rangle
   =-2\operatorname{Tr}_m(b_1c_1b_1\delta c_1)-2\operatorname{Tr}_m(b_2c_2b_2\delta c_2).
\]
Combining this with (6) shows that $(c_1,c_2)\in\mathcal D_\eta$ is a critical point of $\widetilde{\mathcal G}_\varepsilon$ if and only if
\[
 c_1^{-1}=Yc_2Y^*+\varepsilon^2 b_1c_1b_1,\qquad
 c_2^{-1}=Y^*c_1Y+\varepsilon^2 b_2c_2b_2.
 \tag{7}
\]

Now form the expected resolvent $\mathscr R_\varepsilon:=-G_\varepsilon=E_{2m}((\mathscr H-i\varepsilon 1_{2m})^{-1})$ of $\mathscr H=\left(\begin{smallmatrix}0&S\\S^*&0\end{smallmatrix}\right)$.
Because $\mathscr H^2=\operatorname{diag}(SS^*,S^*S)$ and $(\mathscr H-i\varepsilon 1_{2m})^{-1}=\mathscr H(\mathscr H^2+\varepsilon^2 1_{2m})^{-1}+i\varepsilon(\mathscr H^2+\varepsilon^2 1_{2m})^{-1}$, we have
\[
 \mathscr R_\varepsilon=\begin{pmatrix}iQ_1&Y_\varepsilon\\Y_\varepsilon^*&iQ_2\end{pmatrix},
 \qquad
 Q_1:=\varepsilon b_{1,\varepsilon}>0,\quad
 Q_2:=\varepsilon b_{2,\varepsilon}>0,\quad
 Y_\varepsilon:=E_m\bigl((SS^*+\varepsilon^2 1_m)^{-1}S\bigr),
\]
where $b_{1,\varepsilon}=E_m((SS^*+\varepsilon^2 1_m)^{-1})>0$ and $b_{2,\varepsilon}=E_m((S^*S+\varepsilon^2 1_m)^{-1})>0$.
By [Yin_C_F0119_v1](Yin_C_F0119_v1.md#yin_c_f0119) Equation (1) (or direct matrix inversion when $n=0$), $\mathscr R_\varepsilon$ satisfies the Dyson equation
\[
 \mathscr R_\varepsilon^{-1}
   =A-\Theta(\mathscr R_\varepsilon)-i\varepsilon 1_{2m}
   =\begin{pmatrix}-iB_1&D\\D^*&-iB_2\end{pmatrix},
 \tag{8}
\]
where $B_1:=\varepsilon 1_m+\eta(Q_2)=\varepsilon(1_m+\eta(b_{2,\varepsilon}))>0$, $B_2:=\varepsilon 1_m+\eta^*(Q_1)=\varepsilon(1_m+\eta^*(b_{1,\varepsilon}))>0$ and $D:=a_0-\rho(Y_\varepsilon^*)$.
Let $(c_{1,\varepsilon},c_{2,\varepsilon}):=\Phi(b_{1,\varepsilon},b_{2,\varepsilon})\in\mathcal D_\eta$, and put
\[
 P_1:=Q_1^{1/2}c_{1,\varepsilon}Q_1^{1/2}=\bigl(Q_1^{1/2}B_1Q_1^{1/2}\bigr)^{1/2}>0,\quad
 P_2:=Q_2^{1/2}c_{2,\varepsilon}Q_2^{1/2}=\bigl(Q_2^{1/2}B_2Q_2^{1/2}\bigr)^{1/2}>0,\quad
 \widetilde Y:=Q_1^{-1/2}Y_\varepsilon Q_2^{-1/2}.
\]
The $(1,2)$-blocks of $\mathscr R_\varepsilon\mathscr R_\varepsilon^{-1}=1_{2m}$ and $\mathscr R_\varepsilon^{-1}\mathscr R_\varepsilon=1_{2m}$ give $iQ_1D-iY_\varepsilon B_2=0$ and $-iB_1Y_\varepsilon+iDQ_2=0$, so $Q_1^{-1}Y_\varepsilon B_2=D=B_1Y_\varepsilon Q_2^{-1}$.
Multiplying on the left by $Q_1^{1/2}$ and on the right by $Q_2^{1/2}$ gives $\widetilde YP_2^2=P_1^2\widetilde Y$; in orthonormal eigenbases $P_1u_p=\lambda_p u_p$ and $P_2v_q=\mu_q v_q$ ($\lambda_p,\mu_q>0$), $(\lambda_p^2-\mu_q^2)\langle u_p,\widetilde Yv_q\rangle=0$ implies $(\lambda_p-\mu_q)\langle u_p,\widetilde Yv_q\rangle=0$, so
\[
 P_1\widetilde Y=\widetilde YP_2,\qquad
 \widetilde Y^*P_1=P_2\widetilde Y^*.
 \tag{9}
\]
From (9), we read off three exact identities:

1. **Inner solution**:
   \[
    c_{1,\varepsilon}Y_\varepsilon c_{2,\varepsilon}
      =Q_1^{-1/2}P_1\widetilde YP_2Q_2^{-1/2}
      =Q_1^{-1/2}\widetilde YP_2^2Q_2^{-1/2}
      =Q_1^{-1}Y_\varepsilon B_2
      =D
      =a_0-\rho(Y_\varepsilon^*),
   \]
   so $h_{c_{1,\varepsilon},c_{2,\varepsilon}}=Y_\varepsilon$.
2. **Stationarity**: the $(1,1)$-block of $\mathscr R_\varepsilon\mathscr R_\varepsilon^{-1}=1_{2m}$ is $Q_1B_1+Y_\varepsilon D^*=1_m$; multiplying on the left by $Q_1^{-1/2}$ and on the right by $Q_1^{1/2}$ and using $D^*=c_{2,\varepsilon}Y_\varepsilon^*c_{1,\varepsilon}=Q_2^{-1/2}P_2\widetilde Y^*P_1Q_1^{-1/2}$ together with (9) yields
   \[
    P_1^2+P_1\widetilde Y\widetilde Y^*P_1=1_m,
    \qquad\text{and symmetrically}\qquad
    P_2^2+P_2\widetilde Y^*\widetilde YP_2=1_m.
    \tag{10}
   \]
   Multiplying the first equation of (10) on the left by $P_1^{-1}$ gives $P_1^{-1}=\widetilde Y\widetilde Y^*P_1+P_1=\widetilde YP_2\widetilde Y^*+P_1$, and conjugating by $Q_1^{1/2}$ gives $c_{1,\varepsilon}^{-1}=Y_\varepsilon c_{2,\varepsilon}Y_\varepsilon^*+Q_1c_{1,\varepsilon}Q_1=Y_\varepsilon c_{2,\varepsilon}Y_\varepsilon^*+\varepsilon^2 b_{1,\varepsilon}c_{1,\varepsilon}b_{1,\varepsilon}$ (and symmetrically for $c_{2,\varepsilon}^{-1}$).
   Hence $(c_{1,\varepsilon},c_{2,\varepsilon})$ satisfies (7), so $(c_{1,\varepsilon},c_{2,\varepsilon})$ is the unique global minimizer (and unique critical point) of $\widetilde{\mathcal G}_\varepsilon$ on $\mathcal D_\eta$, and $(b_{1,\varepsilon},b_{2,\varepsilon})$ is the unique global minimizer of $\mathcal G_\varepsilon$ on $M_m(\mathbb C)_{>0}^2$.
3. **Minimum value**: factoring $\mathscr R_\varepsilon=\operatorname{diag}(Q_1^{1/2},Q_2^{1/2})\left(\begin{smallmatrix}i1_m&\widetilde Y\\\widetilde Y^*&i1_m\end{smallmatrix}\right)\operatorname{diag}(Q_1^{1/2},Q_2^{1/2})$ and taking the Schur complement of the bottom-right $i1_m$ block gives $|\det\mathscr R_\varepsilon|=(\det Q_1)(\det Q_2)\det(1_m+\widetilde Y\widetilde Y^*)$.
   By (10), $\det(1_m+\widetilde Y\widetilde Y^*)=(\det P_1)^{-2}=(\det P_2)^{-2}=(\det P_1)^{-1}(\det P_2)^{-1}$, and since $\det P_j=(\det Q_j)(\det c_{j,\varepsilon})$, we obtain
   \[
    -\log|\det\mathscr R_\varepsilon|=\log\det c_{1,\varepsilon}+\log\det c_{2,\varepsilon}.
   \]
   Moreover, $\frac12\operatorname{Re}\operatorname{Tr}_{2m}(\Theta(\mathscr R_\varepsilon)\mathscr R_\varepsilon)=-\operatorname{Tr}_m(Q_1\eta(Q_2))+\frac12\operatorname{Tr}_m(Y_\varepsilon^*\rho(Y_\varepsilon^*)+Y_\varepsilon\rho^*(Y_\varepsilon))=-\operatorname{Tr}_m(Q_1\eta(Q_2))-\operatorname{Tr}_m(Y_\varepsilon^*c_{1,\varepsilon}Y_\varepsilon c_{2,\varepsilon})+\frac12\operatorname{Tr}_m(a_0^*Y_\varepsilon+Y_\varepsilon^*a_0)$.
   Taking the trace of $Q_1B_1+Y_\varepsilon D^*=1_m$ and $Q_2B_2+Y_\varepsilon^*D=1_m$ (with $B_1=\varepsilon 1_m+\eta(Q_2)$, $B_2=\varepsilon 1_m+\eta^*(Q_1)$ and $D=c_{1,\varepsilon}Y_\varepsilon c_{2,\varepsilon}$) gives $\operatorname{Tr}_m(Q_1\eta(Q_2))+\operatorname{Tr}_m(Y_\varepsilon^*c_{1,\varepsilon}Y_\varepsilon c_{2,\varepsilon})=m-\frac{\varepsilon}{2}\operatorname{Tr}_m(Q_1+Q_2)=m-\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_{1,\varepsilon}+b_{2,\varepsilon})$.
   Substituting into [Yin_C_F0119_v1](Yin_C_F0119_v1.md#yin_c_f0119) Equation (11) (which also holds trivially at $n=0$ where $\Theta=0$ and $|\det\mathscr R_\varepsilon|=\det(a_0^*a_0+\varepsilon^2 1_m)^{-1}$) gives
   \[
    2m\log\Delta_\varepsilon(S)
      =-\log|\det\mathscr R_\varepsilon|+\frac12\operatorname{Re}\operatorname{Tr}_{2m}\bigl(\Theta(\mathscr R_\varepsilon)\mathscr R_\varepsilon\bigr)
      =\mathcal W_S(c_{1,\varepsilon},c_{2,\varepsilon})+\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_{1,\varepsilon}+b_{2,\varepsilon})
      =\min_{b_1,b_2>0}\mathcal G_\varepsilon(b_1,b_2).
    \tag{11}
   \]

Finally, put $\alpha:=\inf_{b_1,b_2>0}\mathcal W_S(\Phi(b_1,b_2))\in[-\infty,\infty)$.
For every $\varepsilon>0$, $\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_1+b_2)>0$ gives $2m\log\Delta_\varepsilon(S)=\min\mathcal G_\varepsilon\ge\alpha$, while for each fixed $(b_1,b_2)\in M_m(\mathbb C)_{>0}^2$, $2m\log\Delta_\varepsilon(S)\le\mathcal W_S(\Phi(b_1,b_2))+\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_1+b_2)\to\mathcal W_S(\Phi(b_1,b_2))$ as $\varepsilon\downarrow 0$.
Taking the infimum over $(b_1,b_2)$ and using $\log\Delta_\varepsilon(S)\downarrow\log\Delta(S)$ proves $2m\log\Delta(S)=\alpha=\inf_{(c_1,c_2)\in\mathcal D_\eta}\mathcal W_S(c_1,c_2)$, and exponentiating with (2) proves both determinant formulas of Part 2.

### Proof of Part 3: attainment, connected geodesically convex minimizer manifold and zero-viscosity limit

Since $\Phi:M_m(\mathbb C)_{>0}^2\to\mathcal D_\eta$ is a real-analytic diffeomorphism and $\mathcal W_S$ is smooth on the open set $\mathcal D_\eta$, $\text{(i)}\Rightarrow\text{(ii)}$ is immediate, and by (6), $(c_1,c_2)\in\mathcal D_\eta$ is a critical point of $\mathcal W_S$ if and only if $c_1^{-1}=Yc_2Y^*$ and $c_2^{-1}=Y^*c_1Y$ for $Y=h_{c_1,c_2}$.
Putting $U:=c_1^{1/2}Yc_2^{1/2}\in M_m(\mathbb C)$, these two equations read $UU^*=1_m$ and $U^*U=1_m$, which for square matrices are each equivalent to $U\in U(m)$, and also equivalent to $Y$ being invertible with $c_1Yc_2=Y^{-*}$ (equivalently $Y^{-*}+\rho(Y^*)=a_0$ since $c_1Yc_2+\rho(Y^*)=a_0$).
Moreover, because $\mathcal W_S$ is geodesically convex on the geodesically convex open set $\mathcal D_\eta$ by (4), every critical point of $\mathcal W_S$ in $\mathcal D_\eta$ is a global minimizer, and for any two global minimizers $p_0,p_1\in\mathcal M_{\min}(S)$, the product geodesic $\gamma([0,1])\subset\mathcal D_\eta$ joining them satisfies $2m\log\Delta(S)\le\mathcal W_S(\gamma(t))\le(1-t)\mathcal W_S(p_0)+t\mathcal W_S(p_1)=2m\log\Delta(S)$, so $\gamma([0,1])\subseteq\mathcal M_{\min}(S)$.
Thus $\mathcal M_{\min}(S)$ coincides with the global-minimizer set for every $S$ and is geodesically convex in $\mathcal D_\eta$.

For $\text{(ii)}\Rightarrow\text{(iii)}$, let $(c_1,c_2)\in\mathcal M_{\min}(S)$ with $Y=h_{c_1,c_2}$ and $U=c_1^{1/2}Yc_2^{1/2}\in U(m)$, so $Y$ is invertible, $c_2=(Y^*c_1Y)^{-1}$ and $a_0Y^*=1_m+\sum_{j=1}^n x_j^2$ where $x_j:=a_jY^*$.
When $n=0$, $a_0=Y^{-*}$ gives $S=Y^{-*}\otimes 1_{\mathcal M}$ invertible with $E_m((S^*)^{-1})=Y$.
When $n\ge 1$, put $\Psi_Y(x):=\sum_{j=1}^n x_jxx_j^*=\eta(Y^*xY)$ and $\Psi_Y^*(x)=\sum_{j=1}^n x_j^*xx_j$.
Using $Y^*=c_2^{-1/2}U^*c_1^{-1/2}$ gives
\[
 \mathcal C_{c_1}^{-1/2}\Psi_Y\mathcal C_{c_1}^{1/2}(x)
   =\bigl(\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr)(U^*xU),
 \tag{12}
\]
so $\theta:=\|\mathcal C_{c_1}^{-1/2}\Psi_Y\mathcal C_{c_1}^{1/2}\|_{2\to 2}=\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\|_{2\to 2}<1$.
With $\Gamma:=\mathcal C_{c_1}^{-1/2}\Psi_Y\mathcal C_{c_1}^{1/2}$, writing $\Psi_Y^k(1_m)=c_1^{1/2}\Gamma^k(c_1^{-1})c_1^{1/2}$ gives $\|\Psi_Y^k(1_m)\|\le\|c_1\|\|c_1^{-1}\|_{\mathrm{HS}}\theta^k$ and $\|(\Psi_Y^*)^k(1_m)\|\le\operatorname{Tr}_m(\Psi_Y^k(1_m))\le\sqrt m\,\|c_1\|\|c_1^{-1}\|_{\mathrm{HS}}\theta^k$ ($k\ge 0$, $0^0:=1$).
Invoking the full Fock space realization $\pi:\mathcal N\xrightarrow{\sim}\mathcal N_{\mathcal F}\subseteq B(\mathcal F(\mathbb C^n))$ and Equation (12) of [Yin_C_F0127_v4](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) (via [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004)), the operators $F_1:=1_m\otimes 1_{\mathcal F}+\sum_{j=1}^n x_j\otimes\ell_j^*$ and $F_2:=1_m\otimes 1_{\mathcal F}+\sum_{j=1}^n x_j\otimes\ell_j$ satisfy $F_1F_2=(\operatorname{id}_{M_m(\mathbb C)}\otimes\pi)(S)(Y^*\otimes 1_{\mathcal F})$ and have absolutely norm-convergent geometric-series inverses in $B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))$; $C^*$-inverse-closedness of $M_m(\mathcal N_{\mathcal F})$ yields $S^{-1}\in M_m(\mathcal N)\subseteq M_m(\mathcal M)$, and vacuum evaluation gives $E_m(S^{-1})=Y^*$, i.e., $Y=E_m((S^*)^{-1})=:Z_*$.

Conversely, assume (iii) holds, so $S$ has a bounded inverse in $M_m(\mathcal M)$.
As $\varepsilon\downarrow 0$, norm continuity of inversion gives $(b_{1,\varepsilon},b_{2,\varepsilon})\to(b_{1,*},b_{2,*})=(E_m((SS^*)^{-1}),E_m((S^*S)^{-1}))\in M_m(\mathbb C)_{>0}^2$, $(c_{1,\varepsilon},c_{2,\varepsilon})=\Phi(b_{1,\varepsilon},b_{2,\varepsilon})\to(c_{1,*},c_{2,*}):=\Phi(b_{1,*},b_{2,*})\in\mathcal D_\eta$, $Y_\varepsilon=E_m((SS^*+\varepsilon^2 1_m)^{-1}S)\to E_m((S^*)^{-1})=Z_*$, and $\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_{1,\varepsilon}+b_{2,\varepsilon})\to 0$.
Passing to the limit $\varepsilon\downarrow 0$ in $h_{c_{1,\varepsilon},c_{2,\varepsilon}}=Y_\varepsilon$ and (11) yields $h_{c_{1,*},c_{2,*}}=Z_*$ and $\mathcal W_S(c_{1,*},c_{2,*})=2m\log\Delta(S)$.
Hence $(c_{1,*},c_{2,*})\in\mathcal M_{\min}(S)$ and $(b_{1,*},b_{2,*})\in\mathcal N_{\min}(S)$, proving $\text{(iii)}\Rightarrow\text{(i)}$.
Since $(c_{1,*},c_{2,*})\in\mathcal M_{\min}(S)$, the intrinsic characterization gives $c_{1,*}^{1/2}Z_*c_{2,*}^{1/2}\in U(m)$, so $Z_*$ is invertible and $a_0=Z_*^{-*}+\rho(Z_*^*)$.
On $\mathcal D_\eta$, invertibility of $\mathcal S_{c_1,c_2}$ and $a_0=Z_*^{-*}+\rho(Z_*^*)$ make $c_1Z_*c_2=Z_*^{-*}$, $c_1^{1/2}Z_*c_2^{1/2}\in U(m)$, $h_{c_1,c_2}=Z_*$, and $(c_1,c_2)\in\mathcal M_{\min}(S)$ all equivalent (and pulling back by $\Phi$ gives the three characterizations of $\mathcal N_{\min}(S)$).
For any $c_1>0$ and $c_2:=(Z_*^*c_1Z_*)^{-1}$, (12) at $Y=Z_*$ gives $\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\|_{2\to 2}=\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}$, so $\mathcal M_{\min}(S)$ is the graph of the real-analytic map $c_1\mapsto(Z_*^*c_1Z_*)^{-1}$ over the nonempty open set $\mathcal O\subset M_m(\mathbb C)_{\mathrm{sa}}$.
Because $\mathcal M_{\min}(S)$ is nonempty and geodesically convex in $\mathcal D_\eta$, it is path-connected, hence $\mathcal M_{\min}(S)$, its diffeomorphic first-coordinate projection $\mathcal O$, and $\mathcal N_{\min}(S)=\Phi^{-1}(\mathcal M_{\min}(S))$ are all connected, and $\mathcal M_{\min}(S)$ and $\mathcal N_{\min}(S)$ are real-analytic embedded submanifolds of real dimension $m^2$.

### Proof of Part 4: direct reductions to the selfadjoint strict Hilbert--Schmidt and single-matrix chiral formulas

For (4.1), assume $a_k=a_k^*$ for $0\le k\le n$ (so $\eta=\eta^*=\rho$ and $S=S^*$).
For any $c\in M_m(\mathbb C)_{>0}$, $\mathcal C_c^{-1/2}\eta\mathcal C_c^{-1/2}$ is completely positive and Hilbert--Schmidt selfadjoint, so its largest eigenvalue equals its Hilbert--Schmidt norm, whence $c\in\mathcal B_\eta\iff(c,c)\in\mathcal D_\eta$.
For $c\in\mathcal B_\eta$, $\mathcal C_c+\eta$ is positive definite on $M_m(\mathbb C)_{\mathrm{sa}}$ (and complex-linearly invertible on $M_m(\mathbb C)$), $h_c:=(\mathcal C_c+\eta)^{-1}(a_0)=h_c^*$ solves $ch_cc+\rho(h_c^*)=a_0$, so $h_{c,c}=h_c$ and $\frac1{2m}\mathcal W_S(c,c)=-\frac12+\frac1m\log\det c+\frac1{2m}\operatorname{Tr}_m(a_0h_c)=:\Phi_{\mathrm{HS}}(c)$.
By Part 2, $\log\Delta(S)\le\Phi_{\mathrm{HS}}(c)$ for every $c\in\mathcal B_\eta$.
Conversely, for every $\varepsilon>0$, $SS^*=S^*S=S^2$ gives $b_{1,\varepsilon}=b_{2,\varepsilon}=:b_\varepsilon$, hence $c_{1,\varepsilon}=c_{2,\varepsilon}=b_\varepsilon^{-1}\#(1_m+\eta(b_\varepsilon))=:c_{b_\varepsilon}\in\mathcal B_\eta$, and (11) gives $\inf_{c\in\mathcal B_\eta}\Phi_{\mathrm{HS}}(c)\le\Phi_{\mathrm{HS}}(c_{b_\varepsilon})=\frac1{2m}\mathcal W_S(c_{b_\varepsilon},c_{b_\varepsilon})\le\log\Delta_\varepsilon(S)\downarrow\log\Delta(S)$, proving (4.1).

For (4.2), let $a_0,\ldots,a_n\in M_m(\mathbb C)$ be arbitrary and $b\in M_m(\mathbb C)_{>0}$.
Putting $D_j:=b^{-1/2}Y^*a_jb^{1/2}$, Cauchy--Schwarz $|\operatorname{Tr}_m(D_j^2)|\le\operatorname{Tr}_m(D_j^*D_j)$ gives $\langle Y,\mathcal T_b(Y)\rangle_{\mathbb R}=\operatorname{Tr}_m(Y^*(1_m+\eta(b))Yb^{-1})+\operatorname{Re}\operatorname{Tr}_m(Y^*\rho(Y^*))\ge\operatorname{Tr}_m(Y^*Yb^{-1})>0$ for $Y\ne 0$, proving selfadjointness and real-linear invertibility of $\mathcal T_b$.
Fix $\varepsilon>0$ and retain $\mathscr R_\varepsilon=\left(\begin{smallmatrix}iQ_1&Y_\varepsilon\\Y_\varepsilon^*&iQ_2\end{smallmatrix}\right)$ and (8), with $Q_1=\varepsilon b_{1,\varepsilon}$, $Q_2=\varepsilon b_{2,\varepsilon}$ and $B_1=\varepsilon H_{b_{2,\varepsilon}}$.
From $D=B_1Y_\varepsilon Q_2^{-1}=H_{b_{2,\varepsilon}}Y_\varepsilon b_{2,\varepsilon}^{-1}$ and $D=a_0-\rho(Y_\varepsilon^*)$ we obtain $Y_\varepsilon=Z_{b_{2,\varepsilon}}(S)$.
The $(1,1)$-block $Q_1B_1+Y_\varepsilon D^*=1_m$ then reads $(\varepsilon^2 b_{1,\varepsilon}+Y_\varepsilon b_{2,\varepsilon}^{-1}Y_\varepsilon^*)H_{b_{2,\varepsilon}}=1_m$, so the Schur complement of $i\varepsilon b_{2,\varepsilon}$ in $\mathscr R_\varepsilon$ is $i\varepsilon^{-1}(\varepsilon^2 b_{1,\varepsilon}+Y_\varepsilon b_{2,\varepsilon}^{-1}Y_\varepsilon^*)=i\varepsilon^{-1}H_{b_{2,\varepsilon}}^{-1}$, giving $-\log|\det\mathscr R_\varepsilon|=\log\det H_{b_{2,\varepsilon}}-\log\det b_{2,\varepsilon}$.
Tracing $Q_1B_1+Y_\varepsilon D^*=1_m$ gives $\varepsilon^2\operatorname{Tr}_m b_{1,\varepsilon}+\operatorname{Tr}_m(Q_1\eta(Q_2))+\operatorname{Tr}_m(Y_\varepsilon^*H_{b_{2,\varepsilon}}Y_\varepsilon b_{2,\varepsilon}^{-1})=m$; combining this with $\operatorname{Re}\operatorname{Tr}_m(a_0^*Y_\varepsilon)=\operatorname{Tr}_m(Y_\varepsilon^*H_{b_{2,\varepsilon}}Y_\varepsilon b_{2,\varepsilon}^{-1})+\operatorname{Re}\operatorname{Tr}_m(Y_\varepsilon^*\rho(Y_\varepsilon^*))$ and $\operatorname{Tr}_m b_{1,\varepsilon}=m\varphi_m((SS^*+\varepsilon^2 1_m)^{-1})=m\varphi_m((S^*S+\varepsilon^2 1_m)^{-1})=\operatorname{Tr}_m b_{2,\varepsilon}$ in [Yin_C_F0119_v1](Yin_C_F0119_v1.md#yin_c_f0119) Equation (11) yields
\[
 2m\log\Delta_\varepsilon(S)=\mathcal V_S(b_{2,\varepsilon})+\varepsilon^2\operatorname{Tr}_m b_{2,\varepsilon},
 \qquad\text{and symmetrically}\qquad
 2m\log\Delta_\varepsilon(S)=\mathcal V_{S^*}(b_{1,\varepsilon})+\varepsilon^2\operatorname{Tr}_m b_{1,\varepsilon}.
 \tag{13}
\]
Now apply [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) Equation (6) to the $2m\times 2m$ selfadjoint pencil $\mathscr H$ at any block-diagonal matrix $B=\operatorname{diag}(b_1,b_2)>0$: since $c_B=B^{-1}\#(1_{2m}+\Theta(B))=\operatorname{diag}(\Phi(b_1,b_2))$, $\Phi_{\mathrm{HS}}^{\mathscr H}(c_B)=\frac{1}{2m}\mathcal W_S(\Phi(b_1,b_2))$ and $\Phi_{\mathrm{gen}}^{\mathscr H}(B)=\frac{1}{4m}(\mathcal V_{S^*}(b_1)+\mathcal V_S(b_2))$, this gives $\mathcal W_S(\Phi(b_1,b_2))\le\frac12(\mathcal V_{S^*}(b_1)+\mathcal V_S(b_2))$.
Combining this inequality with (11) at $b_1:=b_{1,\varepsilon}$ and any $b_2:=b>0$, and using (13), yields
\[
 2m\log\Delta_\varepsilon(S)
   \le\mathcal G_\varepsilon(b_{1,\varepsilon},b)
   \le\frac12\bigl(\mathcal V_{S^*}(b_{1,\varepsilon})+\varepsilon^2\operatorname{Tr}_m b_{1,\varepsilon}\bigr)+\frac12\bigl(\mathcal V_S(b)+\varepsilon^2\operatorname{Tr}_m b\bigr)
   =m\log\Delta_\varepsilon(S)+\frac12\bigl(\mathcal V_S(b)+\varepsilon^2\operatorname{Tr}_m b\bigr).
\]
Subtracting the finite real number $m\log\Delta_\varepsilon(S)$ gives $2m\log\Delta_\varepsilon(S)\le\mathcal V_S(b)+\varepsilon^2\operatorname{Tr}_m b$ for every $b>0$; moreover, equality forces $\mathcal G_\varepsilon(b_{1,\varepsilon},b)=2m\log\Delta_\varepsilon(S)$, which by uniqueness of the minimizer $(b_{1,\varepsilon},b_{2,\varepsilon})$ of $\mathcal G_\varepsilon$ forces $b=b_{2,\varepsilon}$.
Sending $\varepsilon\downarrow 0$ proves $2m\log\Delta(S)=\inf_{b>0}\mathcal V_S(b)$ and the single-matrix determinant formula.

At $a_0=0$, $Z_b=0$ identically, $1_m+\eta(b)\ge\eta(b)$ gives $\inf_{b>0}\det(1_m+\eta(b))/\det b\ge\operatorname{cap}(\eta)$, and testing $b=tc$ as $t\to\infty$ gives the reverse inequality, proving $\Delta(\sum_{j=1}^n a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$.
Applying this to $S$ and $S^*$ with $\Delta(S)=\Delta(S^*)$ yields $\operatorname{cap}(\eta)=\operatorname{cap}(\eta^*)$, so the independent $(b_1,b_2)$-infimum in Part 2 at $a_0=0$ likewise reduces directly to $e^{-1/2}(\operatorname{cap}(\eta^*)\operatorname{cap}(\eta))^{1/(4m)}=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$.

Finally, replacing $S$ by $e^{i\theta}S$ preserves $\eta(b)$ and multiplies $\rho$ by $e^{2i\theta}$, so uniqueness of $\mathcal T_b^{-1}$ gives $Z_b(e^{i\theta}S)=e^{i\theta}Z_b(S)$ and $\mathcal V_{e^{i\theta}S}(b)=\mathcal V_S(b)$.
For the left-handed dual at $p\in M_m(\mathbb C)_{>0}$, taking adjoints gives $(\mathcal T_p^{(L)}(W))^*=\widetilde H_pW^*p^{-1}+\rho^*(W)=\mathcal T_{p,S^*}(W^*)$, so $\mathcal T_p^{(L)}$ is invertible as a real-linear map on $M_m(\mathbb C)$ with $\widetilde Z_p=(\mathcal T_{p,S^*}^{-1}(a_0^*))^*=(Z_p(S^*))^*$, whence $\operatorname{Re}\operatorname{Tr}_m(a_0^*\widetilde Z_p)=\operatorname{Re}\operatorname{Tr}_m(a_0Z_p(S^*))$ and $\mathcal V_S^{(L)}(p)=\mathcal V_{S^*}(p)$ identically.
The single-matrix critical-point/attainment equivalence and uniqueness of $b_{2,*}=E_m((S^*S)^{-1})$ with $Z_{b_{2,*}}=E_m((S^*)^{-1})$ hold by [Yin_C_F0127_v4](Yin_C_F0127_v4.md#statement) (with $\varepsilon\downarrow 0$ in (13) directly supplying attainment at $b_{2,*}$ when $S$ is invertible, and applying this to $S^*$ yields unique minimizer $b_{1,*}=E_m((SS^*)^{-1})$ and $\widetilde Z_{b_{1,*}}=(E_m(S^{-1}))^*=E_m((S^*)^{-1})$ for $\mathcal V_S^{(L)}$).
If a map $S\mapsto b(S)\in M_m(\mathbb C)_{>0}$ on invertible pencils satisfies $b(S^*)=b(S)$ and $b(u_1Su_2^*)=u_2b(S)u_2^*$ for all $u_1,u_2\in U(m)$, then $u_1b(S)u_1^*=b(u_2S^*u_1^*)=b((u_1Su_2^*)^*)=b(u_1Su_2^*)=u_2b(S)u_2^*$; setting $u_2=1_m$ shows that $b(S)$ commutes with every $u_1\in U(m)$, so $b(S)\in\mathbb R_{>0}1_m$ for every invertible $S$, which for $m\ge 2$ excludes any non-scalar value (such as $E_m(S^{-2})=\operatorname{diag}(1,1/4)$ at $n=0$, $S=\operatorname{diag}(1,2)$).

## Scope and review boundary

This revision establishes a self-contained, symmetry-first geodesic-convexity proof of the symmetric two-positive-matrix affine semicircular determinant formula, its exact regularized variational principle, connectedness and geodesic convexity of the $m^2$-dimensional minimizer manifold $\mathcal M_{\min}(S)$ alongside all three symmetric single-equation characterizations, and direct short reductions to both the selfadjoint strict Hilbert--Schmidt formula and the single-matrix chiral formula across all $m\ge 1$, $n\ge 0$ and arbitrary complex coefficient matrices.
It preserves [Yin_C_F0531_v1](Yin_C_F0531_v1.md), [Yin_C_F0531_v2](Yin_C_F0531_v2.md) and [Yin_C_F0531_v3](Yin_C_F0531_v3.md) untouched and does not reopen completed Task [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).

## Current assessment
[Selected decision](#decision-isolated-review-v4-20261218)

## Assessment history

### Decision isolated-review-v4-20261218

| Field | Value |
| --- | --- |
| date | 2026-12-18T15:20 |
| status | proved |
| reason | Adopt the complete direct symmetry-first geodesic-convexity proof of the symmetric two-positive-matrix affine semicircular determinant theorem, exact symmetric regularized variational principle, connectedness and geodesic convexity of the m^2-dimensional minimizer manifold M_min(S) alongside all three symmetric single-equation characterizations, and direct reductions to both the selfadjoint strict Hilbert--Schmidt formula and the single-matrix chiral formula (including capacity duality, explicit left-handed dual and exact m>=2 unitary-covariance obstruction) after isolated independent review in Yin_R_F0535_v4. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Complete Parts 1--4 statement across all m>=1, n>=0 and arbitrary complex coefficients, including geodesic convexity and connectedness of D_eta and M_min(S), exact symmetric regularized minimum, three symmetric single-equation characterizations and direct chiral/selfadjoint reductions. |
| argument | [Complete proof](#argument) | Complete direct symmetry-first geodesic-convexity proof of Parts 1--4 (Equations (1)--(13) and revised Part (4.2) closing passage) without relying on Yin_C_F0126_v2, Yin_C_F0124_v2, Yin_C_F0120_v1, Yin_C_F0165_v1 or centered MS24. |
| dependency | [Yin_C_F0119_v1 Dyson equation and regularized primitive](Yin_C_F0119_v1.md#yin_c_f0119) | Upper-half-plane resolvent Dyson Equation (1), regularized logarithmic primitive Equation (11) and monotone limit log Delta_epsilon(S) downarrow log Delta(S) for the 2m x 2m hermitization across all n>=0. |
| dependency | [Yin_C_F0127_v4 Fock realization and single-matrix critical-point uniqueness](Yin_C_F0127_v4.md#statement) | Full Fock space GNS isomorphism and Equation (12) power identities in #fock-space-realization-and-direct-power-decay-inversion, plus single-matrix critical-point uniqueness and bounded-invertibility equivalence in Part (4.2). |
| dependency | [Yin_C_F0182_v2 pointwise quadratic-energy comparison](Yin_C_F0182_v2.md#statement) | Finite-dimensional pointwise objective inequality Equation (6) applied in matrix size 2m to the selfadjoint hermitization at block-diagonal B = diag(b_1, b_2) > 0 in Part (4.2). |
| dependency | [NS06-U004 semicircular moments](../audits/literature/NS06/Yin_U004.md#ns06-u004) | Color-preserving noncrossing-pairing mixed-moment formula Equation (14.5) underlying the full Fock space GNS realization. |
| review | [Isolated independent whole-proof finding](../audits/reviews/Yin_R_F0535_v4.md#finding) | Isolated independent whole-proof review of Yin_C_F0531_v4 (#statement, #argument and direct interfaces) performed at 2026-12-18T15:18 UTC. |
