---
author: Yin
---

# Symmetric unifications of the affine semicircular variational formula: two-sided positive-cone minimum, operator-scaling capacity, inverse-free min--max, closed-form reductions and Brown-measure consequences

## Revision overview and proof-version status

Record kind: revised proof version of [Yin_C_F0532](Yin_C_F0532_v2.md#statement), simplifying Proof of Part (4.3) by invoking the unified Fock-space invertibility and two-sided minimizer-series criterion of [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement) Part (3.0) (eliminating both the $\varepsilon\downarrow 0$ Dyson-block limit for $(b_{1,z},b_{2,z})$ and the auxiliary $(b_1,b_2)\mapsto\Phi(b_1,b_2)\mapsto U=1_m$ construction), while keeping the complete Parts 1--5 statement unchanged and preserving [Yin_C_F0532_v1](Yin_C_F0532_v1.md) and [Yin_C_F0532_v2](Yin_C_F0532_v2.md) untouched.
Date: 2026-12-19.
Related completed goal (not reopened): [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).

## Statement

Retain the setting and notation of [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement): $(\mathcal M,\tau)$ is a finite von Neumann algebra with faithful normal tracial state $\tau$, $m\ge 1$ and $n\ge 0$ are integers, $s_1,\ldots,s_n\in\mathcal M$ are freely independent standard semicircular elements (for $n\ge 1$, with empty sums denoting $0$ for $n=0$), and for arbitrary complex matrices $a_0,a_1,\ldots,a_n\in M_m(\mathbb C)$,
\[
 S:=a_0\otimes 1_{\mathcal M}+\sum_{j=1}^n a_j\otimes s_j,\qquad
 T_0:=\sum_{j=1}^n a_j\otimes s_j\in M_m(\mathcal M).
\]
Keep $\operatorname{Tr}_m$, $\operatorname{tr}_m:=\operatorname{Tr}_m/m$, $\varphi_m:=\operatorname{tr}_m\otimes\tau$, $E_m:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau$, $\Delta_m$, $\Delta$, $\Delta_\varepsilon$, $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\mathbb R}$, $\|\cdot\|_{\mathrm{HS}}$, $\|\cdot\|_{2\to 2}$, $\mathcal C_c$, $A\# B$, $\eta$, $\eta^*$, $\rho$, $\rho^*$, $\operatorname{cap}(\eta)$, $\mathcal D_\eta$, $\Phi$, $\Psi_{\mathrm{inv}}$, $\mathcal S_{c_1,c_2}$, $h_{c_1,c_2}$, $Z_{b_1,b_2}$, $\mathcal W_S$, $\mathcal G_\varepsilon$, $\widetilde{\mathcal G}_\varepsilon$, $\mathcal M_{\min}(S)$ and $\mathcal N_{\min}(S)$ from [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement), with $\log 0:=-\infty$ and $\exp(-\infty):=0$.

### 1. Two-sided positive-cone minimum for centered pencils, operator-scaling capacity and selfadjoint imaginary-constant specialization

For $D_1,D_2\in M_m(\mathbb C)_{>0}$, define on $M_m(\mathbb C)_{>0}^2$
\[
 \mathcal J_{D_1,D_2}(b_1,b_2)
   :=-\log\det b_1-\log\det b_2+\operatorname{Tr}_m(D_1b_1+D_2b_2)+\operatorname{Tr}_m\bigl(b_1\eta(b_2)\bigr),
\]
and put $\mathcal J_{0,0}(b_1,b_2):=-\log\det b_1-\log\det b_2+\operatorname{Tr}_m(b_1\eta(b_2))$.

1. **(Unique global minimum and critical point for arbitrary complex coefficients.)** For every $n\ge 0$ and every $D_1,D_2\in M_m(\mathbb C)_{>0}$, $\mathcal J_{D_1,D_2}$ is strictly geodesically convex along every nonconstant product positive-cone geodesic $(b_{1,0}^{1/2}e^{tx_1}b_{1,0}^{1/2},b_{2,0}^{1/2}e^{tx_2}b_{2,0}^{1/2})$ ($x_1,x_2\in M_m(\mathbb C)_{\mathrm{sa}}$), has a unique critical point on $M_m(\mathbb C)_{>0}^2$ which is also its unique global minimizer, and satisfies
   \[
    \begin{aligned}
    \min_{b_1,b_2>0}\bigl(\mathcal J_{D_1,D_2}(b_1,b_2)-2m\bigr)
      &=\log\det D_1+m\varphi_m\log\bigl(T_0^*D_1^{-1}T_0+D_2\bigr)\\
      &=\log\det D_2+m\varphi_m\log\bigl(T_0D_2^{-1}T_0^*+D_1\bigr).
    \end{aligned}
   \]
   The unique minimizer $(b_1^*,b_2^*)$ is the unique solution in $M_m(\mathbb C)_{>0}^2$ of
   \[
    b_1^{-1}=D_1+\eta(b_2),\qquad b_2^{-1}=D_2+\eta^*(b_1),
   \]
   and is given explicitly by
   \[
    b_1^*=E_m\bigl((T_0D_2^{-1}T_0^*+D_1)^{-1}\bigr),\qquad
    b_2^*=E_m\bigl((T_0^*D_1^{-1}T_0+D_2)^{-1}\bigr).
   \]
2. **(Zero-regularizer limit and two-sided operator-scaling capacity identity.)** For every $n\ge 0$ and arbitrary complex $a_1,\ldots,a_n\in M_m(\mathbb C)$ (including $\Delta(T_0)=0$ and $\operatorname{cap}(\eta)=0$),
   \[
    \Delta(T_0)=\exp\!\left(\frac{\inf_{b_1,b_2>0}\mathcal J_{0,0}(b_1,b_2)-2m}{2m}\right),\qquad
    \operatorname{cap}(\eta)=\exp\!\left(\inf_{b_1,b_2>0}\mathcal J_{0,0}(b_1,b_2)-m\right),
   \]
   and equivalently
   \[
    \operatorname{cap}(\eta)
      =\inf_{b_1,b_2>0}\frac{\bigl(\operatorname{Tr}_m(b_1\eta(b_2))/m\bigr)^m}{\det b_1\,\det b_2},\qquad
    m\operatorname{cap}(\eta)^{1/m}
      =\inf_{\substack{c_1,c_2>0\\\det c_1=\det c_2=1}}\sum_{j=1}^n\bigl\|c_1^{1/2}a_jc_2^{1/2}\bigr\|_{\mathrm{HS}}^2.
   \]
3. **(Selfadjoint diagonal specialization $T_0-iD$.)** Assume $a_j=a_j^*$ for $1\le j\le n$ (so $T_0=T_0^*$ and $\eta=\eta^*$), and put $J_D(b):=\frac12\mathcal J_{D,D}(b,b)=-\log\det b+\operatorname{Tr}_m(Db)+\frac12\operatorname{Tr}_m(b\eta(b))$ for $D>0$ and $J_0(b):=-\log\det b+\frac12\operatorname{Tr}_m(b\eta(b))$.
   Then $J_D$ is strictly geodesically convex on $M_m(\mathbb C)_{>0}$, its unique critical point and unique global minimizer is $b^*=E_m((T_0D^{-1}T_0+D)^{-1})$ (the unique positive definite solution of $b^{-1}=D+\eta(b)$), and
   \[
    \Delta(T_0-iD)=\exp\!\left(\frac{\min_{b>0}J_D(b)-m}{m}\right),
   \]
   while sending $D=\varepsilon 1_m\downarrow 0$ yields $\Delta(T_0)=\exp((\inf_{b>0}J_0(b)-m)/m)$, $\operatorname{cap}(\eta)=\exp(2\inf_{b>0}J_0(b)-m)=\inf_{b>0}(\operatorname{Tr}_m(b\eta(b))/m)^m/(\det b)^2$, and $m\operatorname{cap}(\eta)^{1/m}=\inf_{c>0,\;\det c=1}\sum_{j=1}^n\|c^{1/2}a_jc^{1/2}\|_{\mathrm{HS}}^2$.
   Furthermore, the strict geodesic convexity and uniqueness of the critical point and minimizer of $J_D$ hold for every completely positive map $\Psi$ that is selfadjoint for the Hilbert--Schmidt inner product.

### 2. Diagonal restriction of $\Phi$ onto $\mathcal B_\eta$

Assume $a_j=a_j^*$ for $1\le j\le n$ ($n\ge 0$), and put $\mathcal B_\eta:=\{c\in M_m(\mathbb C)_{>0}:\mathcal C_c-\eta\succ 0\text{ on }M_m(\mathbb C)\}$.
Then $c\in\mathcal B_\eta$ if and only if $(c,c)\in\mathcal D_\eta$, and restricting $\Phi$ to the diagonal $b_1=b_2=b$ yields a real-analytic diffeomorphism $b\mapsto c_b:=b^{-1}\#(1_m+\eta(b))$ from $M_m(\mathbb C)_{>0}$ onto $\mathcal B_\eta$ with inverse $c\mapsto b_c=(\mathcal C_c-\eta)^{-1}(1_m)>0$, satisfying $c_bbc_b=1_m+\eta(b)$ and $2\log\det c_b=\log\det(1_m+\eta(b))-\log\det b$.
Moreover, for every $c\in\mathcal B_\eta$, the complex-linear map $\mathcal C_c+\eta$ is positive definite for $\langle\cdot,\cdot\rangle$ and hence complex-linearly invertible on $M_m(\mathbb C)$, while agreeing on $M_m(\mathbb C)_{\mathrm{sa}}$ with the real-linearly invertible map $\mathcal S_{c,c}(Y)=cYc+\eta(Y^*)$.

### 3. Inverse-free symmetric min--max formula and closed-form reductions ($\rho=0$ and $m=1$)

For every $n\ge 0$ and arbitrary complex $a_0,a_1,\ldots,a_n\in M_m(\mathbb C)$:

1. **(Inverse-free symmetric min--max formula.)** One has
   \[
    \begin{aligned}
    \log\Delta(S)
      &=-\frac12+\inf_{(c_1,c_2)\in\mathcal D_\eta}\max_{Y\in M_m(\mathbb C)}\Bigl\{
          \frac1{2m}\log(\det c_1\,\det c_2)
          +\frac12\operatorname{tr}_m(a_0^*Y+Y^*a_0)\\
      &\qquad\qquad\qquad\qquad\qquad\qquad
          -\frac12\operatorname{tr}_m(Y^*c_1Yc_2)
          -\frac14\operatorname{tr}_m\bigl(Y^*\rho(Y^*)+Y\rho^*(Y)\bigr)
        \Bigr\}\\
      &=-\frac12+\inf_{b_1,b_2>0}\max_{Y\in M_m(\mathbb C)}\Bigl\{
          \frac1{4m}\log\frac{\det(1_m+\eta^*(b_1))\,\det(1_m+\eta(b_2))}{\det b_1\,\det b_2}
          +\frac12\operatorname{tr}_m(a_0^*Y+Y^*a_0)\\
      &\qquad\qquad\qquad\qquad\qquad\qquad
          -\frac12\operatorname{tr}_m(Y^*c_1Yc_2)
          -\frac14\operatorname{tr}_m\bigl(Y^*\rho(Y^*)+Y\rho^*(Y)\bigr)
        \Bigr\},
    \end{aligned}
   \]
   where $(c_1,c_2)=\Phi(b_1,b_2)$ in the second line.
   For each trial pair, the inner maximum is finite and uniquely attained at $Y=h_{c_1,c_2}$ (no interchange of extrema or outer attainment is asserted).
   When $a_0,a_1,\ldots,a_n$ are selfadjoint, setting $b_1=b_2=b$ restricts the inner maximizer to $Y=Y^*=h$ and recovers
   \[
    \log\Delta(S)=-\frac12+\inf_{b>0}\max_{h=h^*}\Bigl\{
      \frac1{2m}\log\frac{\det(1_m+\eta(b))}{\det b}
      +\operatorname{tr}_m(a_0h)-\frac12\operatorname{tr}_m\bigl(hc_bhc_b+h\eta(h)\bigr)
    \Bigr\}.
   \]
2. **(Closed-form two-positive-matrix formula when $\rho=0$.)** If $\rho=0$ as a map on $M_m(\mathbb C)$, then for every $(c_1,c_2)\in\mathcal D_\eta$ one has $h_{c_1,c_2}=c_1^{-1}a_0c_2^{-1}$,
   \[
    \mathcal W_S(c_1,c_2)=\log\det c_1+\log\det c_2-m+\operatorname{Tr}_m\bigl(a_0^*c_1^{-1}a_0c_2^{-1}\bigr),
   \]
   and
   \[
    \Delta(S)
      =e^{-1/2}\inf_{(c_1,c_2)\in\mathcal D_\eta}(\det c_1\,\det c_2)^{1/(2m)}\exp\!\left[\frac1{2m}\operatorname{Tr}_m\bigl(a_0^*c_1^{-1}a_0c_2^{-1}\bigr)\right]
   \]
   (and equivalently over $b_1,b_2>0$ via $(c_1,c_2)=\Phi(b_1,b_2)$).
3. **(Scalar elliptic reduction $m=1$.)** When $m=1$, put $v:=\sum_{j=1}^n|a_j|^2\ge 0$ and $\gamma:=\sum_{j=1}^n a_j^2\in\mathbb C$ (so $|\gamma|\le v$).
   Then $\mathcal D_\eta=\{(c_1,c_2)\in(0,\infty)^2:c_1c_2>v\}$, for every $(c_1,c_2)\in\mathcal D_\eta$ with $r:=c_1c_2>v$ one has $h_{c_1,c_2}=(ra_0-\gamma\overline{a_0})/(r^2-|\gamma|^2)$, and
   \[
    \log\Delta(S)=\inf_{r>v}\left\{-\frac12+\frac12\log r+\frac{r|a_0|^2-\operatorname{Re}(\overline\gamma\,a_0^2)}{2(r^2-|\gamma|^2)}\right\}
   \]
   (including $v=0$, yielding $\log|a_0|$, and $|\gamma|=v$, since $r^2-|\gamma|^2>0$ on the open domain $r>v$).
   Moreover, $S$ is boundedly invertible in $\mathcal M$ if and only if this one-dimensional infimum is attained at some $r_*>v$, in which case $r_*$ is unique and $\mathcal M_{\min}(S)=\{(c_1,c_2)\in(0,\infty)^2:c_1c_2=r_*\}$.

### 4. Direct symmetric derivations of the Brown-measure and spectral consequences

Set $T:=a_0\otimes 1_{\mathcal M}+\sum_{j=1}^n a_j\otimes s_j\in M_m(\mathcal M)$ ($n\ge 0$, arbitrary complex coefficients), $S_z:=T-z1_m$, $a_z:=a_0-z1_m$, $u(z):=\log\Delta(S_z)$, $u_\varepsilon(z):=\log\Delta_\varepsilon(S_z)$ ($\varepsilon>0$), and let $\mu_T:=\frac{1}{2\pi}\nabla_z^2 u$ be the Brown measure of $T$ under $\varphi_m$.

1. **(Capacity lower bound, ray monotonicity and atom locations on $\mathcal D_\eta$.)** For every $a\in M_m(\mathbb C)$, $\Delta(a+T_0)\ge\Delta(T_0)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$ follows directly from $\mathcal W_{a+T_0}\ge\mathcal W_{T_0}$ on $\mathcal D_\eta$, so $\mu_T$ has no atoms whenever $\operatorname{cap}(\eta)>0$.
   For every $\theta\in\mathbb R$, $r\mapsto\log\Delta(T_0-re^{i\theta}1_m)$ is nondecreasing on $[0,\infty)$ directly from $\mathcal W_{T_0-re^{i\theta}1_m}$ on $\mathcal D_\eta$, and consequently $\det(a_0-z1_m)\ne 0\implies\Delta(T-z1_m)>0$, so every atom of $\mu_T$ belongs to $\operatorname{spec}(a_0)$.
2. **(Symmetric radial potential and regularized-minimizer identity when $a_0=0$ and $\rho=0$.)** Assume $a_0=0$ and $\rho=0$.
   Then $u(z)=f(|z|^2)$ with
   \[
    f(s)=\frac1{2m}\inf_{(c_1,c_2)\in\mathcal D_\eta}\bigl\{\log\det c_1+\log\det c_2-m+s\operatorname{Tr}_m(c_1^{-1}c_2^{-1})\bigr\}
    \qquad (s>0),
   \]
   which is finite, continuously differentiable, nondecreasing and concave on $(0,\infty)$.
   For every $\varepsilon>0$ and $s=|z|^2>0$, the unique regularized minimizers $(b_{1,\varepsilon}(s),b_{2,\varepsilon}(s))$ and $(c_{1,\varepsilon}(s),c_{2,\varepsilon}(s))=\Phi(b_{1,\varepsilon}(s),b_{2,\varepsilon}(s))$ of [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement) Part 2 depend only on $s$, satisfy the matrix identities
   \[
    c_{1,\varepsilon}(s)^{-1}c_{2,\varepsilon}(s)^{-1}
      =\bigl(1_m+\eta(b_{2,\varepsilon}(s))\bigr)^{-1}b_{2,\varepsilon}(s)
      =b_{1,\varepsilon}(s)\bigl(1_m+\eta^*(b_{1,\varepsilon}(s))\bigr)^{-1},
   \]
   and yield $f'_\varepsilon(s)=\frac{1}{2m}\operatorname{Tr}_m(c_{1,\varepsilon}(s)^{-1}c_{2,\varepsilon}(s)^{-1})$ and
   \[
    F(s):=\mu_T(\{w\in\mathbb C:|w|^2\le s\})=2sf'(s)
      =\frac{s}{m}\lim_{\varepsilon\downarrow 0}\operatorname{Tr}_m\bigl(c_{1,\varepsilon}(s)^{-1}c_{2,\varepsilon}(s)^{-1}\bigr)
    \qquad (s>0).
   \]
3. **(Symmetric stable-resolvent criterion, simultaneous two-sided minimizer series and $\rho=0$ exterior potential.)** For invertible $g\in M_m(\mathbb C)$, put $\Psi_g(x):=g\eta(x)g^*$ and $\widetilde\Psi_{g^*}(x):=g^*\eta^*(x)g$.
   Then $r(\Psi_g)=r(\widetilde\Psi_{g^*})$, and for every $z\in\mathbb C$, $z\notin\operatorname{spec}(T)$ if and only if there exists invertible $g\in M_m(\mathbb C)$ satisfying
   \[
    a_z=g^{-1}+\rho(g),\qquad r(\Psi_g)<1
   \]
   (equivalently, $r(\widetilde\Psi_{g^*})<1$, or there exists $b>0$ with $b-\Psi_g(b)>0$, or the open set $\{c_1>0:\|\mathcal C_{c_1}^{-1/2}\eta(g(\cdot)g^*)\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1\}$ is nonempty).
   When this holds, $g$ is unique and equals $g_z:=E_m(S_z^{-1})$, and both components of the canonical symmetric minimizer $(b_{1,z},b_{2,z})=(E_m((S_zS_z^*)^{-1}),E_m((S_z^*S_z)^{-1}))\in\mathcal N_{\min}(S_z)$ are given by the norm-convergent positive series
   \[
    b_{1,z}=(\operatorname{id}-\widetilde\Psi_{g_z^*})^{-1}(g_z^*g_z)=\sum_{k=0}^\infty\widetilde\Psi_{g_z^*}^k(g_z^*g_z)>0,\qquad
    b_{2,z}=(\operatorname{id}-\Psi_{g_z})^{-1}(g_zg_z^*)=\sum_{k=0}^\infty\Psi_{g_z}^k(g_zg_z^*)>0.
   \]
   When $\rho=0$, this directly gives $\operatorname{spec}(T)=\operatorname{spec}(a_0)\cup\{z\notin\operatorname{spec}(a_0):r(x\mapsto a_z^{-1}\eta(x)a_z^{-*})\ge 1\}$ and $u(z)=\frac1m\log|\det a_z|$ for every $z\notin\operatorname{spec}(T)$ (and hence $\operatorname{spec}(T)=\{|z|^2\le r(\eta)\}$ when $a_0=0$).

### 5. Positive definite Euclidean Hessian of $\widetilde{\mathcal G}_\varepsilon$ and symmetric regularized Brown-density formula

For every $\varepsilon>0$ and $z=x+iy\in\mathbb C$, put $\widetilde{\mathcal G}_\varepsilon(z;c_1,c_2):=\mathcal W_{S_z}(c_1,c_2)+\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_1+b_2)$ on $\mathcal D_\eta$ (with $(b_1,b_2)=\Psi_{\mathrm{inv}}(c_1,c_2)$), and let $p_\varepsilon(z):=(c_{1,\varepsilon}(z),c_{2,\varepsilon}(z))=\Phi(b_{1,\varepsilon}(z),b_{2,\varepsilon}(z))$ be its unique global minimizer in $\mathcal D_\eta$, with $Y_\varepsilon(z):=h_{p_\varepsilon(z)}(S_z)=E_m((S_zS_z^*+\varepsilon^2 1_m)^{-1}S_z)$.
Equip the $2m^2$-dimensional real Hilbert space $M_m(\mathbb C)_{\mathrm{sa}}^2$ with $\langle(\delta c_1,\delta c_2),(\delta'c_1,\delta'c_2)\rangle:=\operatorname{Tr}_m(\delta c_1\,\delta'c_1+\delta c_2\,\delta'c_2)$.
Then:

1. The Euclidean Hessian $\widetilde{\mathfrak H}_\varepsilon(z):=D_{(c_1,c_2)}^2\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))$ on $M_m(\mathbb C)_{\mathrm{sa}}^2$ is strictly positive definite.
2. The regularized potential $u_\varepsilon(z)=\frac{1}{2m}\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))$ satisfies $\partial_z u_\varepsilon(z)=-\frac{1}{2m}\operatorname{Tr}_m(Y_\varepsilon(z)^*)$, and with $\tilde h_x:=\partial_x\nabla_{(c_1,c_2)}\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))$ and $\tilde h_y:=\partial_y\nabla_{(c_1,c_2)}\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))$, its regularized Brown density $\beta_\varepsilon(z):=\frac{1}{2\pi}\nabla_z^2 u_\varepsilon(z)$ admits the symmetric Schur-complement formula
   \[
    \beta_\varepsilon(z)=\frac1{4\pi m}\Bigl(
      2\langle 1_m,\mathcal S_{p_\varepsilon(z)}^{-1}(1_m)\rangle_{\mathbb R}
      +2\langle i1_m,\mathcal S_{p_\varepsilon(z)}^{-1}(i1_m)\rangle_{\mathbb R}
      -\langle\tilde h_x,\widetilde{\mathfrak H}_\varepsilon(z)^{-1}\tilde h_x\rangle
      -\langle\tilde h_y,\widetilde{\mathfrak H}_\varepsilon(z)^{-1}\tilde h_y\rangle
    \Bigr).
   \]

No nondegeneracy of $D_{(c_1,c_2)}^2\mathcal W_{S_z}$ at $\varepsilon=0$ is asserted: when $S_z$ is boundedly invertible, $\mathcal W_{S_z}$ is constant on the $m^2$-dimensional submanifold $\mathcal M_{\min}(S_z)$, so $D_{(c_1,c_2)}^2\mathcal W_{S_z}$ has an $m^2$-dimensional kernel along $T_p\mathcal M_{\min}(S_z)$.

## Proof dependencies and inputs

The proof uses only the following resolved inputs:

- [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement) (Parts 1--3 and Part (4.2): symmetric domain $\mathcal D_\eta$, diffeomorphism $\Phi$, inner maximum Equation (3), geodesic convexity Equations (4)--(5), regularized minimum Equations (7)--(11), Part (3.0) Fock-space invertibility and two-sided minimizer-series criterion, minimizer characterizations and capacity duality).
- [Yin_C_F0123_v1](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) (`proved`): the compactly supported Brown logarithmic potential representation $u(z)=\int_{\mathbb C}\log|z-w|\,d\mu_T(w)$ and distributional identity $\mu_T=\frac{1}{2\pi}\nabla_z^2 u$.
- [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) together with [Yin_L_F0036_v1](../ledger/Yin_L_F0036_v1.md): bounded Fuglede--Kadison determinant multiplicativity $\Delta(XY)=\Delta(X)\Delta(Y)$ on $M_m(\mathcal M)$.

## Argument

### Proof of Parts 1, 2, 3, (4.1), (4.2) and 5

The proofs of Part 1, Part 2, Part 3, Part (4.1), Part (4.2) and Part 5 are identical verbatim to those in [Yin_C_F0532_v2](Yin_C_F0532_v2.md#argument) (independently reviewed PASS in [Yin_R_F0536_v2](../audits/reviews/Yin_R_F0536_v2.md#finding)), substituting [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement) (whose Equations (2)--(5) and (7)--(11) and Part 1--2 statements are unchanged).

### Proof of Part (4.3): direct deduction from the Fock-space criterion of `Yin_C_F0531_v5`

Apply [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement) Part 3 directly to $S_z=T-z1_m$.
For any invertible $g\in M_m(\mathbb C)$, Part 3 establishes $r(\Psi_g)=r(\widetilde\Psi_{g^*})=r(\Psi)$ (where $\Psi(x):=\eta(gxg^*)$), and the equivalence $\text{(iii)}\Leftrightarrow\text{(iv)}$ together with Part (3.0) and Part (3.1) yields that $z\notin\operatorname{spec}(T)$ if and only if there exists invertible $g\in M_m(\mathbb C)$ with $a_z=g^{-1}+\rho(g)$ and $r(\Psi_g)<1$, in which case $g$ is unique, equals $g_z=E_m(S_z^{-1})$, and gives both norm-convergent positive series for $b_{1,z}=E_m((S_zS_z^*)^{-1})$ and $b_{2,z}=E_m((S_z^*S_z)^{-1})$ in one step.
For the remaining spectral-radius equivalences at an invertible $g$ solving $a_z=g^{-1}+\rho(g)$: if $b-\Psi_g(b)>0$ for some $b>0$, then $\Psi_g(b)\le\theta b$ with $\theta:=\|b^{-1/2}\Psi_g(b)b^{-1/2}\|\in[0,1)$, so $\|\Psi_g^k\|=O(\theta^k)$ and $r(\Psi_g)<1$, while conversely $r(\Psi_g)<1$ makes $b:=\sum_{k=0}^\infty\Psi_g^k(1_m)>0$ satisfy $b-\Psi_g(b)=1_m>0$; similarly, if $c_1>0$ satisfies $\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1$, similarity gives $r(\Psi_g)=r(\Psi)\le\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1$, whereas conversely $a_z=g^{-1}+\rho(g)$ and $r(\Psi_g)<1$ imply $z\notin\operatorname{spec}(T)$ and $g=Z_*^*$ by Part 3, whence $\mathcal O_z\ne\emptyset$ by Part (3.2) of [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement).

Finally, when $\rho=0$, $a_z=g^{-1}+\rho(g)=g^{-1}$ has no solution if $z\in\operatorname{spec}(a_0)$ and uniquely gives $g=a_z^{-1}$ if $z\notin\operatorname{spec}(a_0)$, yielding $\operatorname{spec}(T)=\operatorname{spec}(a_0)\cup\{z\notin\operatorname{spec}(a_0):r(x\mapsto a_z^{-1}\eta(x)a_z^{-*})\ge 1\}$ (and $\operatorname{spec}(T)=\{|z|^2\le r(\eta)\}$ when $a_0=0$).
At any $z\notin\operatorname{spec}(T)$ with $\rho=0$, picking any $(c_1,c_2)\in\mathcal M_{\min}(S_z)$ gives $Z_*=g_z^*=a_z^{-*}$ and $c_1Z_*c_2=Z_*^{-*}$, so $\det c_1\,\det c_2=|\det a_z|^2$ and $\frac12\operatorname{Tr}_m(a_z^*Z_*+Z_*^*a_z)=m$, whence $u(z)=\frac{1}{2m}\mathcal W_{S_z}(c_1,c_2)=\frac1m\log|\det a_z|$.

## Scope and review boundary

This revision keeps the exact Parts 1--5 statement of [Yin_C_F0532_v2](Yin_C_F0532_v2.md#statement) and simplifies Proof of Part (4.3) directly via the Fock-space invertibility and two-sided minimizer-series criterion of [Yin_C_F0531_v5](Yin_C_F0531_v5.md#statement) Part 3, preserving [Yin_C_F0532_v1](Yin_C_F0532_v1.md) and [Yin_C_F0532_v2](Yin_C_F0532_v2.md) untouched.

## Current assessment
[Selected decision](#decision-proved-v3-20261219)

## Assessment history

Prior decisions are retained in [Yin_C_F0532_v2](Yin_C_F0532_v2.md#assessment-history).

### Decision proved-v3-20261219

| Field | Value |
| --- | --- |
| date | 2026-12-19T03:15 |
| status | proved |
| reason | Isolated independent proof review Yin_R_F0536_v3 passed with zero mathematical defects for the simplified Proof of Part (4.3) and full compatibility with Yin_C_F0531_v5, and Yin_C_F0531_v5 has now passed its isolated independent review Yin_R_F0535_v5 and been adopted as proved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Unchanged Parts 1--5 statement across all m>=1, n>=0 and arbitrary complex coefficients. |
| argument | [Complete proof](#argument) | Simplified Proof of Part (4.3) via Yin_C_F0531_v5 Part 3, retaining the independently reviewed proofs of Parts 1, 2, 3, (4.1), (4.2) and 5 from Yin_C_F0532_v2. |
| review | [Isolated independent proof review Yin_R_F0536_v3](../audits/reviews/Yin_R_F0536_v3.md#finding) | Isolated independent review checking Proof of Part (4.3), Yin_C_F0531_v5 interface compatibility across Parts 1--5, and all edge cases; verdict PASS (with Yin_C_F0531_v5 now proved via Yin_R_F0535_v5). |
| review | [Prior isolated proof review Yin_R_F0536_v2](../audits/reviews/Yin_R_F0536_v2.md#finding) | Prior isolated independent review covering the carried-over proofs of Parts 1, 2, 3, (4.1), (4.2) and 5 in Yin_C_F0532_v2. |
| dependency | [Yin_C_F0531_v5 symmetric main theorem and Fock criterion](Yin_C_F0531_v5.md#statement) | Parts 1--4 (now proved via Yin_R_F0535_v5), including Part (3.0) Fock-space invertibility and two-sided minimizer-series criterion. |
| dependency | [Yin_C_F0123_v1 Brown measure interface](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) | Compactly supported Brown logarithmic potential representation and distributional Laplacian normalization. |
| dependency | [MS24-U001 determinant multiplicativity](../audits/literature/MS24/Yin_U001.md#ms24-u001) | Bounded Fuglede--Kadison determinant multiplicativity on M_m(M) together with Yin_L_F0036_v1. |

### Decision registration-v3-20261219

| Field | Value |
| --- | --- |
| date | 2026-12-19T03:06 |
| status | open |
| reason | Register Yin_C_F0532_v3 simplifying Proof of Part (4.3) directly via Yin_C_F0531_v5 Part 3, pending isolated independent review in Yin_R_F0536_v3 (after Yin_R_F0535_v5). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Unchanged Parts 1--5 statement across all m>=1, n>=0 and arbitrary complex coefficients. |
| argument | [Complete proof](#argument) | Simplified Proof of Part (4.3) via Yin_C_F0531_v5 Part 3, retaining the independently reviewed proofs of Parts 1, 2, 3, (4.1), (4.2) and 5 from Yin_C_F0532_v2. |
| dependency | [Yin_C_F0531_v5 symmetric main theorem and Fock criterion](Yin_C_F0531_v5.md#statement) | Parts 1--3 and Part (4.2), including Part (3.0) Fock-space invertibility and two-sided minimizer-series criterion. |
| dependency | [Yin_C_F0123_v1 Brown measure interface](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) | Compactly supported Brown logarithmic potential representation and distributional Laplacian normalization. |
| dependency | [MS24-U001 determinant multiplicativity](../audits/literature/MS24/Yin_U001.md#ms24-u001) | Bounded Fuglede--Kadison determinant multiplicativity on M_m(M) together with Yin_L_F0036_v1. |
