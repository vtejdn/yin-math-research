---
author: Yin
---

# Symmetric unifications of the affine semicircular variational formula: two-sided positive-cone minimum, operator-scaling capacity, inverse-free min--max, closed-form reductions and Brown-measure consequences

## Revision overview and proof-version status

Record kind: revised complete Claim version of [Yin_C_F0532](Yin_C_F0532_v1.md#statement), addressing both defects identified by isolated independent review [Yin_R_F0536_v1](../audits/reviews/Yin_R_F0536_v1.md#finding):

1. In Statement Part 2 and Proof of Part 2, the complex-linear map $\mathcal C_c+\eta$ on $M_m(\mathbb C)$ is distinguished from the real-linear map $\mathcal S_{c,c}(Y)=cYc+\eta(Y^*)$: they coincide on $M_m(\mathbb C)_{\mathrm{sa}}$, $\mathcal S_{c,c}$ is real-linearly invertible on $M_m(\mathbb C)$ by [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part (1.3), and $\mathcal C_c+\eta=\mathcal C_{c^{1/2}}(\operatorname{id}+\Psi)\mathcal C_{c^{1/2}}\succ 0$ is complex-linearly invertible on $M_m(\mathbb C)$ directly from $\|\Psi\|_{2\to 2}<1$ (and preserves $M_m(\mathbb C)_{\mathrm{sa}}$).
2. In Proof of Part 4, the two broken section-anchor links to [Yin_C_F0531_v4](Yin_C_F0531_v4.md#proof-of-part-2-exact-symmetric-regularized-minimum-and-symmetric-determinant-formulas) are repaired to the exact heading anchor, and the Equation (2) citation in Proof of Part 2 points to [Yin_C_F0531_v4#argument](Yin_C_F0531_v4.md#argument).

Date: 2026-12-19.
Related completed goal (not reopened): [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This revision preserves [Yin_C_F0532_v1](Yin_C_F0532_v1.md), [Yin_C_F0120_v1](Yin_C_F0120_v1.md), [Yin_C_F0164_v1](Yin_C_F0164_v1.md), [Yin_C_F0165_v1](Yin_C_F0165_v1.md), [Yin_C_F0166_v1](Yin_C_F0166_v1.md), [Yin_C_F0169_v1](Yin_C_F0169_v1.md), [Yin_C_F0170_v2](Yin_C_F0170_v2.md), [Yin_C_F0171_v2](Yin_C_F0171_v2.md), [Yin_C_F0172_v1](Yin_C_F0172_v1.md) and [Yin_C_F0531_v4](Yin_C_F0531_v4.md) untouched.

## Statement

Retain the setting and notation of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement): $(\mathcal M,\tau)$ is a finite von Neumann algebra with faithful normal tracial state $\tau$, $m\ge 1$ and $n\ge 0$ are integers, $s_1,\ldots,s_n\in\mathcal M$ are freely independent standard semicircular elements (for $n\ge 1$, with empty sums denoting $0$ for $n=0$), and for arbitrary complex matrices $a_0,a_1,\ldots,a_n\in M_m(\mathbb C)$,
\[
 S:=a_0\otimes 1_{\mathcal M}+\sum_{j=1}^n a_j\otimes s_j,\qquad
 T_0:=\sum_{j=1}^n a_j\otimes s_j\in M_m(\mathcal M).
\]
Keep $\operatorname{Tr}_m$, $\operatorname{tr}_m:=\operatorname{Tr}_m/m$, $\varphi_m:=\operatorname{tr}_m\otimes\tau$, $E_m:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau$, $\Delta_m$, $\Delta$, $\Delta_\varepsilon$, $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\mathbb R}$, $\|\cdot\|_{\mathrm{HS}}$, $\|\cdot\|_{2\to 2}$, $\mathcal C_c$, $A\# B$, $\eta$, $\eta^*$, $\rho$, $\rho^*$, $\operatorname{cap}(\eta)$, $\mathcal D_\eta$, $\Phi$, $\Psi_{\mathrm{inv}}$, $\mathcal S_{c_1,c_2}$, $h_{c_1,c_2}$, $Z_{b_1,b_2}$, $\mathcal W_S$, $\mathcal G_\varepsilon$, $\widetilde{\mathcal G}_\varepsilon$, $\mathcal M_{\min}(S)$ and $\mathcal N_{\min}(S)$ from [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement), with $\log 0:=-\infty$ and $\exp(-\infty):=0$.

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
   For every $\varepsilon>0$ and $s=|z|^2>0$, the unique regularized minimizers $(b_{1,\varepsilon}(s),b_{2,\varepsilon}(s))$ and $(c_{1,\varepsilon}(s),c_{2,\varepsilon}(s))=\Phi(b_{1,\varepsilon}(s),b_{2,\varepsilon}(s))$ of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part 2 depend only on $s$, satisfy the matrix identities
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

- [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) (`proved`, independently reviewed in [Yin_R_F0535_v4](../audits/reviews/Yin_R_F0535_v4.md#finding)): Parts 1--3 and Part (4.2) (the symmetric domain $\mathcal D_\eta$, diffeomorphism $\Phi$, inner quadratic maximum Equation (3), geodesic second derivatives Equations (4)--(5), exact symmetric regularized minimum Equations (7)--(11), minimizer characterizations, and capacity duality $\operatorname{cap}(\eta)=\operatorname{cap}(\eta^*)$ with $2m\log\Delta(T_0)=\log\operatorname{cap}(\eta)-m$).
- [Yin_C_F0123_v1](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) (`proved`): the compactly supported Brown logarithmic potential representation $u(z)=\int_{\mathbb C}\log|z-w|\,d\mu_T(w)$ and distributional identity $\mu_T=\frac{1}{2\pi}\nabla_z^2 u$.
- [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) together with [Yin_L_F0036_v1](../ledger/Yin_L_F0036_v1.md): bounded Fuglede--Kadison determinant multiplicativity $\Delta(XY)=\Delta(X)\Delta(Y)$ on $M_m(\mathcal M)$.

None of [Yin_C_F0120_v1](Yin_C_F0120_v1.md), [Yin_C_F0126_v2](Yin_C_F0126_v2.md), [Yin_C_F0127_v4](Yin_C_F0127_v4.md), [Yin_C_F0164_v1](Yin_C_F0164_v1.md), [Yin_C_F0165_v1](Yin_C_F0165_v1.md), [Yin_C_F0166_v1](Yin_C_F0166_v1.md), [Yin_C_F0169_v1](Yin_C_F0169_v1.md), [Yin_C_F0170_v2](Yin_C_F0170_v2.md), [Yin_C_F0171_v2](Yin_C_F0171_v2.md) or [Yin_C_F0172_v1](Yin_C_F0172_v1.md) is used as a proof premise.

## Argument

### Proof of Part 1: two-sided positive-cone minimum, operator-scaling capacity and selfadjoint specialization

For any $D_1,D_2\in M_m(\mathbb C)_{>0}$ and any product positive-cone geodesic $b_r(t):=b_{r,0}^{1/2}e^{tx_r}b_{r,0}^{1/2}$ ($r=1,2$, $x_r\in M_m(\mathbb C)_{\mathrm{sa}}$), choose orthonormal bases diagonalizing $x_1$ and $x_2$ with eigenvalues $x_{1,k}$ and $x_{2,l}$, and set $d_r:=b_{r,0}^{1/2}D_rb_{r,0}^{1/2}>0$ and $\tilde a_j:=b_{1,0}^{1/2}a_jb_{2,0}^{1/2}$.
Then $-\log\det b_1(t)-\log\det b_2(t)$ is affine in $t$,
\[
 \operatorname{Tr}_m\bigl(D_1b_1(t)+D_2b_2(t)\bigr)
   =\sum_{k=1}^m(d_1)_{kk}e^{tx_{1,k}}+\sum_{l=1}^m(d_2)_{ll}e^{tx_{2,l}}
\]
is strictly convex whenever $(x_1,x_2)\ne(0,0)$ (as $(d_1)_{kk},(d_2)_{ll}>0$), and
\[
 \operatorname{Tr}_m\bigl(b_1(t)\eta(b_2(t))\bigr)
   =\sum_{j=1}^n\operatorname{Tr}_m\bigl(b_1(t)a_jb_2(t)a_j^*\bigr)
   =\sum_{j=1}^n\sum_{k,l=1}^m|(\tilde a_j)_{kl}|^2e^{t(x_{1,k}+x_{2,l})}
\]
is convex in $t$ (including $n=0$, where it vanishes).
Thus $\mathcal J_{D_1,D_2}$ is strictly geodesically convex on $M_m(\mathbb C)_{>0}^2$.
Its first variation in directions $(\delta b_1,\delta b_2)\in M_m(\mathbb C)_{\mathrm{sa}}^2$ is
\[
 D\mathcal J_{D_1,D_2}(b_1,b_2)[\delta b_1,\delta b_2]
   =\operatorname{Tr}_m\bigl((-b_1^{-1}+D_1+\eta(b_2))\delta b_1\bigr)
    +\operatorname{Tr}_m\bigl((-b_2^{-1}+D_2+\eta^*(b_1))\delta b_2\bigr),
 \tag{1}
\]
so $(b_1,b_2)$ is a critical point of $\mathcal J_{D_1,D_2}$ if and only if $b_1^{-1}=D_1+\eta(b_2)$ and $b_2^{-1}=D_2+\eta^*(b_1)$.

Consider first $D_1=D_2=1_m$.
Apply [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part 2 to the centered pencil $T_0$ ($a_0=0$, so $Z_{b_1,b_2}=0$ identically) at $\varepsilon=1$:
\[
 2m\log\Delta_1(T_0)
   =\min_{b_1,b_2>0}\mathcal G_1^{T_0}(b_1,b_2),\qquad
 \mathcal G_1^{T_0}(b_1,b_2)
   =\frac12\log\frac{\det(1_m+\eta^*(b_1))\,\det(1_m+\eta(b_2))}{\det b_1\,\det b_2}
    -m+\frac12\operatorname{Tr}_m(b_1+b_2),
 \tag{2}
\]
attained uniquely at $(b_{1,1},b_{2,1})=(E_m((T_0T_0^*+1_m)^{-1}),E_m((T_0^*T_0+1_m)^{-1}))$, which is also the unique critical point of $\mathcal G_1^{T_0}$.
For any $(b_1,b_2)\in M_m(\mathbb C)_{>0}^2$, set $X_1:=b_1^{1/2}(1_m+\eta(b_2))b_1^{1/2}>0$ and $X_2:=b_2^{1/2}(1_m+\eta^*(b_1))b_2^{1/2}>0$.
Using $\operatorname{Tr}_m(b_2\eta^*(b_1))=\operatorname{Tr}_m(b_1\eta(b_2))$, direct addition yields the identity
\[
 \mathcal J_{1_m,1_m}(b_1,b_2)-2m
   =\mathcal G_1^{T_0}(b_1,b_2)
    +\frac12\bigl(\operatorname{Tr}_m X_1-\log\det X_1-m\bigr)
    +\frac12\bigl(\operatorname{Tr}_m X_2-\log\det X_2-m\bigr).
 \tag{3}
\]
Because $t-\log t-1\ge 0$ for all $t>0$ with equality if and only if $t=1$, each parenthesized defect in (3) is nonnegative and vanishes if and only if $X_r=1_m$, that is, $b_1^{-1}=1_m+\eta(b_2)$ and $b_2^{-1}=1_m+\eta^*(b_1)$.
At $(b_{1,1},b_{2,1})$ with $(c_{1,1},c_{2,1}):=\Phi(b_{1,1},b_{2,1})$, the stationarity Equation (7) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#argument) at $Y=0$ and $\varepsilon=1$ reads $c_{r,1}^{-1}=b_{r,1}c_{r,1}b_{r,1}$ ($r=1,2$), so $(b_{r,1}^{1/2}c_{r,1}b_{r,1}^{1/2})^2=1_m$; positivity of $b_{r,1}^{1/2}c_{r,1}b_{r,1}^{1/2}$ forces $c_{r,1}=b_{r,1}^{-1}$, and the defining equations of $\Phi$ become $b_{1,1}^{-1}=1_m+\eta(b_{2,1})$ and $b_{2,1}^{-1}=1_m+\eta^*(b_{1,1})$.
Hence both defects vanish at $(b_{1,1},b_{2,1})$, so (2) and (3) show that $(b_{1,1},b_{2,1})$ is the unique global minimizer of $\mathcal J_{1_m,1_m}$ with minimum value $\mathcal J_{1_m,1_m}(b_{1,1},b_{2,1})-2m=2m\log\Delta_1(T_0)=m\varphi_m\log(T_0^*T_0+1_m)=m\varphi_m\log(T_0T_0^*+1_m)$.
Conversely, any critical point $(b_1,b_2)$ of $\mathcal J_{1_m,1_m}$ satisfies $b_1^{-1}=1_m+\eta(b_2)$ and $b_2^{-1}=1_m+\eta^*(b_1)$ by (1), hence $\Phi(b_1,b_2)=(b_1^{-1}\#b_1^{-1},b_2^{-1}\#b_2^{-1})=(b_1^{-1},b_2^{-1})$ satisfies Equation (7) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#argument) at $Y=0$, $\varepsilon=1$, which by uniqueness of the critical point of $\mathcal G_1^{T_0}$ (or directly by strict geodesic convexity of $\mathcal J_{1_m,1_m}$) forces $(b_1,b_2)=(b_{1,1},b_{2,1})$.

For general $D_1,D_2\in M_m(\mathbb C)_{>0}$, set $\widetilde T_0:=D_1^{-1/2}T_0D_2^{-1/2}$ (with covariance $\widetilde\eta(x)=D_1^{-1/2}\eta(D_2^{-1/2}xD_2^{-1/2})D_1^{-1/2}$), and apply the bijection $\tilde b_r:=D_r^{1/2}b_rD_r^{1/2}$ ($r=1,2$) on $M_m(\mathbb C)_{>0}^2$.
Direct substitution gives
\[
 \mathcal J_{1_m,1_m}^{\widetilde\eta}(\tilde b_1,\tilde b_2)
   =\mathcal J_{D_1,D_2}^\eta(b_1,b_2)-\log\det D_1-\log\det D_2,
\]
and the critical-point equations $\tilde b_1^{-1}=1_m+\widetilde\eta(\tilde b_2)$ and $\tilde b_2^{-1}=1_m+\widetilde\eta^*(\tilde b_1)$ transform into $b_1^{-1}=D_1+\eta(b_2)$ and $b_2^{-1}=D_2+\eta^*(b_1)$, with unique solution
\[
 b_1^*=D_1^{-1/2}E_m\bigl((\widetilde T_0\widetilde T_0^*+1_m)^{-1}\bigr)D_1^{-1/2}
      =E_m\bigl((T_0D_2^{-1}T_0^*+D_1)^{-1}\bigr),
\]
and symmetrically $b_2^*=E_m((T_0^*D_1^{-1}T_0+D_2)^{-1})$.
On the operator side, put $Q_2:=T_0^*D_1^{-1}T_0+D_2\in M_m(\mathcal M)$ ($Q_2\ge\lambda_{\min}(D_2)1_m>0$, hence boundedly invertible).
Since $\widetilde T_0^*\widetilde T_0+1_m=D_2^{-1/2}Q_2D_2^{-1/2}=(Q_2^{1/2}D_2^{-1/2})^*(Q_2^{1/2}D_2^{-1/2})$, bounded determinant multiplicativity ([MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001), [Yin_L_F0036_v1](../ledger/Yin_L_F0036_v1.md)) yields
\[
 2m\log\Delta_1(\widetilde T_0)
   =2m\log\Delta(Q_2^{1/2}D_2^{-1/2})
   =2m\log\Delta(Q_2^{1/2})+2m\log\Delta_m(D_2^{-1/2})
   =m\varphi_m\log Q_2-\log\det D_2.
\]
Adding $\log\det D_1+\log\det D_2$ gives $\min_{b_1,b_2>0}(\mathcal J_{D_1,D_2}(b_1,b_2)-2m)=\log\det D_1+m\varphi_m\log(T_0^*D_1^{-1}T_0+D_2)$, and applying the same factorization to $\widetilde T_0\widetilde T_0^*+1_m=D_1^{-1/2}(T_0D_2^{-1}T_0^*+D_1)D_1^{-1/2}$ gives $\log\det D_2+m\varphi_m\log(T_0D_2^{-1}T_0^*+D_1)$, proving (1.1).

For (1.2), take $D_1=D_2=\varepsilon 1_m$ ($\varepsilon>0$) in (1.1):
\[
 \min_{b_1,b_2>0}\bigl(\mathcal J_{0,0}(b_1,b_2)+\varepsilon\operatorname{Tr}_m(b_1+b_2)-2m\bigr)
   =m\log\varepsilon+m\varphi_m\log\bigl(\varepsilon^{-1}(T_0^*T_0+\varepsilon^2 1_m)\bigr)
   =2m\log\Delta_\varepsilon(T_0).
 \tag{4}
\]
Since $\mathcal J_{0,0}(b_1,b_2)+\varepsilon\operatorname{Tr}_m(b_1+b_2)\ge\mathcal J_{0,0}(b_1,b_2)$ for all $b_1,b_2>0$, while for every fixed $(b_1,b_2)$ the left-hand side of (4) is at most $\mathcal J_{0,0}(b_1,b_2)+\varepsilon\operatorname{Tr}_m(b_1+b_2)-2m\to\mathcal J_{0,0}(b_1,b_2)-2m$ as $\varepsilon\downarrow 0$, monotone convergence $\log\Delta_\varepsilon(T_0)\downarrow\log\Delta(T_0)$ proves $2m\log\Delta(T_0)=\inf_{b_1,b_2>0}\mathcal J_{0,0}(b_1,b_2)-2m$.
By [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part (4.2), $2m\log\Delta(T_0)=\log\operatorname{cap}(\eta)-m$, so $\log\operatorname{cap}(\eta)=\inf_{b_1,b_2>0}\mathcal J_{0,0}(b_1,b_2)-m$, giving the first two identities of (1.2).
Now write an arbitrary $(b_1,b_2)\in M_m(\mathbb C)_{>0}^2$ as $b_1=t_1c_1$, $b_2=t_2c_2$ with $\det c_1=\det c_2=1$ and $t_1,t_2>0$, and put $t:=(t_1t_2)^{1/2}>0$ and $\beta(c_1,c_2):=\operatorname{Tr}_m(c_1\eta(c_2))=\sum_{j=1}^n\|c_1^{1/2}a_jc_2^{1/2}\|_{\mathrm{HS}}^2\ge 0$.
Then
\[
 \mathcal J_{0,0}(b_1,b_2)-m=-2m\log t+t^2\beta(c_1,c_2)-m.
\]
If $\beta(c_1,c_2)=0$, the infimum over $t>0$ is $-\infty$, matching $\log 0=-\infty$.
If $\beta(c_1,c_2)>0$, the unique minimum over $t>0$ occurs at $t^2=m/\beta(c_1,c_2)$ with value $m\log(\beta(c_1,c_2)/m)$.
Taking the infimum over all $(c_1,c_2)$ with $\det c_1=\det c_2=1$ and exponentiating gives $\operatorname{cap}(\eta)=\inf_{\det c_1=\det c_2=1}(\beta(c_1,c_2)/m)^m$, hence $m\operatorname{cap}(\eta)^{1/m}=\inf_{\det c_1=\det c_2=1}\sum_{j=1}^n\|c_1^{1/2}a_jc_2^{1/2}\|_{\mathrm{HS}}^2$; since $(\operatorname{Tr}_m(b_1\eta(b_2))/m)^m/(\det b_1\,\det b_2)=(\beta(c_1,c_2)/m)^m$ is invariant under scaling $b_1,b_2$ independently, this also proves the homogeneous identity in (1.2).

For (1.3), assume $a_j=a_j^*$ ($1\le j\le n$) and $D_1=D_2=D>0$.
Then $\eta^*=\eta$, so $\mathcal J_{D,D}(b_2,b_1)=\mathcal J_{D,D}(b_1,b_2)$ and uniqueness of the minimizer $(b_1^*,b_2^*)$ in (1.1) forces $b_1^*=b_2^*=:b^*=E_m((T_0D^{-1}T_0+D)^{-1})$.
Because $J_D(b)=\frac12\mathcal J_{D,D}(b,b)$ is the diagonal restriction of the strictly geodesically convex function $\mathcal J_{D,D}$, $J_D$ is strictly geodesically convex on $M_m(\mathbb C)_{>0}$, its unique minimizer and unique critical point is $b^*$ (solving $b^{-1}=D+\eta(b)$), and $\min_{b>0}(J_D(b)-m)=\frac12\min_{b_1,b_2>0}(\mathcal J_{D,D}(b_1,b_2)-2m)=\frac12(\log\det D+m\varphi_m\log(T_0D^{-1}T_0+D))$.
Because $T_0=T_0^*$ and $D=D^*$, expanding without assuming commutation gives
\[
 (T_0-iD)D^{-1}(T_0+iD)=T_0D^{-1}T_0+iT_0-iT_0+D=T_0D^{-1}T_0+D.
\]
Since $(T_0+iD)=(T_0-iD)^*$ has the same Fuglede--Kadison determinant as $T_0-iD$, bounded determinant multiplicativity yields
\[
 m\varphi_m\log(T_0D^{-1}T_0+D)
   =m\log\Delta\bigl((T_0-iD)D^{-1}(T_0+iD)\bigr)
   =2m\log\Delta(T_0-iD)-\log\det D,
\]
whence $\min_{b>0}(J_D(b)-m)=m\log\Delta(T_0-iD)$.
Taking $D=\varepsilon 1_m\downarrow 0$ yields $\inf_{b>0}(J_0(b)-m)=m\log\Delta(T_0)=\frac12\log\operatorname{cap}(\eta)-\frac{m}{2}$, and optimizing the scalar scaling $b=tc$ ($\det c=1$) gives the single-matrix capacity and congruence identities.
Finally, if $\Psi(x)=\sum_{j=1}^r k_jxk_j^*$ is any completely positive map selfadjoint for the Hilbert--Schmidt inner product, writing $k_j=u_j+iv_j$ with $u_j,v_j\in M_m(\mathbb C)_{\mathrm{sa}}$ gives $\Psi(x)=\frac12\sum_{j=1}^r(k_jxk_j^*+k_j^*xk_j)=\sum_{j=1}^r(u_jxu_j+v_jxv_j)$, reducing $J_D$ for $\Psi$ to the selfadjoint-coefficient case already proved (using $2r$ free standard semicirculars in a finite tracial von Neumann algebra, as $J_D$ and its critical-point equation are purely finite-dimensional).

### Proof of Part 2: diagonal restriction of $\Phi$ onto $\mathcal B_\eta$

Assume $a_j=a_j^*$ ($1\le j\le n$), so $\eta=\eta^*=\rho$.
Fix $c\in M_m(\mathbb C)_{>0}$ and set $\Psi:=\mathcal C_{c^{-1/2}}\eta\mathcal C_{c^{-1/2}}$.
Then $\Psi$ is completely positive, adjoint-preserving and selfadjoint for $\langle\cdot,\cdot\rangle$.
Every eigenvalue of $\Psi$ has a nonzero selfadjoint eigenmatrix $x=x_+-x_-$ ($x_\pm\ge 0$, $|x|=x_++x_-$), and positivity of $\Psi$ gives $|\langle x,\Psi(x)\rangle|\le\langle|x|,\Psi(|x|)\rangle\le\lambda_{\max}(\Psi)\|x\|_{\mathrm{HS}}^2$; thus $\|\Psi\|_{2\to 2}=\lambda_{\max}(\Psi)$.
Since $\mathcal C_c-\eta\succ 0\iff\operatorname{id}-\Psi\succ 0\iff\lambda_{\max}(\Psi)<1$, we obtain $c\in\mathcal B_\eta\iff(c,c)\in\mathcal D_\eta$.
Because $\eta=\eta^*$, the real-analytic diffeomorphism $\Phi:M_m(\mathbb C)_{>0}^2\xrightarrow{\sim}\mathcal D_\eta$ of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part (1.2) commutes with the swap involution $(x_1,x_2)\mapsto(x_2,x_1)$, so it restricts to a real-analytic diffeomorphism between the fixed-point diagonals $\{(b,b):b>0\}$ and $\{(c,c):c\in\mathcal B_\eta\}$, namely $b\mapsto c_b=b^{-1}\#(1_m+\eta(b))$ with inverse $c\mapsto b_c=(\mathcal C_c-\eta)^{-1}(1_m)>0$.
Equation (2) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#argument) at $(c_b,c_b)$ immediately yields $c_bbc_b=1_m+\eta(b)$ and $2\log\det c_b=\log\det(1_m+\eta(b))-\log\det b$.
Finally, for every $c\in\mathcal B_\eta$, $\|\Psi\|_{2\to 2}<1$ implies $\operatorname{id}+\Psi\succ 0$ on $(M_m(\mathbb C),\langle\cdot,\cdot\rangle)$, so the complex-linear map $\mathcal C_c+\eta=\mathcal C_{c^{1/2}}(\operatorname{id}+\Psi)\mathcal C_{c^{1/2}}$ is positive definite for $\langle\cdot,\cdot\rangle$ and hence complex-linearly invertible on $M_m(\mathbb C)$; on $M_m(\mathbb C)_{\mathrm{sa}}$ it coincides with $\mathcal S_{c,c}(Y)=cYc+\eta(Y^*)$, which is real-linearly invertible on $M_m(\mathbb C)$ by [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part (1.3).

### Proof of Part 3: inverse-free min--max formula and closed-form reductions

For (3.1), substituting Equation (3) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#argument) into $\log\Delta(S)=\frac{1}{2m}\inf_{(c_1,c_2)\in\mathcal D_\eta}\mathcal W_S(c_1,c_2)=\frac{1}{2m}\inf_{b_1,b_2>0}\mathcal W_S(\Phi(b_1,b_2))$ (and using $\frac{1}{2m}\operatorname{Tr}_m=\frac12\operatorname{tr}_m$ together with Equation (2) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#argument)) directly yields both displayed $\inf\max$ identities, with unique inner maximizer $Y=h_{c_1,c_2}$.
When $a_0,a_1,\ldots,a_n$ are selfadjoint ($\eta=\eta^*=\rho=\rho^*$), restricting to $(b,b)$ gives $(c_1,c_2)=(c_b,c_b)$ with $c_b\in\mathcal B_\eta$ by Part 2.
Writing $Y=h+ik$ with $h,k\in M_m(\mathbb C)_{\mathrm{sa}}$ gives $\frac12\operatorname{tr}_m(a_0^*Y+Y^*a_0)=\operatorname{tr}_m(a_0h)$, $\operatorname{tr}_m(Y^*c_bYc_b)=\operatorname{tr}_m(hc_bhc_b+kc_bkc_b)$ and $\frac12\operatorname{tr}_m(Y^*\eta(Y^*)+Y\eta(Y))=\operatorname{tr}_m(h\eta(h)-k\eta(k))$, so the inner objective equals
\[
 \operatorname{tr}_m(a_0h)-\frac12\operatorname{tr}_m\bigl(hc_bhc_b+h\eta(h)\bigr)-\frac12\operatorname{tr}_m\bigl(k(\mathcal C_{c_b}-\eta)(k)\bigr).
\]
Because $\mathcal C_{c_b}-\eta\succ 0$, the last term is nonpositive and vanishes uniquely at $k=0$, so maximizing over $Y\in M_m(\mathbb C)$ reduces to maximizing over $h=h^*$; taking the infimum over $b>0$ gives the selfadjoint formula by Part (4.1) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) and Part 2.

For (3.2), if $\rho=0$, then $\mathcal S_{c_1,c_2}(Y)=c_1Yc_2$ on $\mathcal D_\eta$, so $h_{c_1,c_2}=\mathcal S_{c_1,c_2}^{-1}(a_0)=c_1^{-1}a_0c_2^{-1}$, and
\[
 \frac12\operatorname{Tr}_m\bigl(a_0^*h_{c_1,c_2}+h_{c_1,c_2}^*a_0\bigr)
   =\operatorname{Tr}_m\bigl(a_0^*c_1^{-1}a_0c_2^{-1}\bigr),
\]
since $\operatorname{Tr}_m(a_0^*c_1^{-1}a_0c_2^{-1})=\|c_1^{-1/2}a_0c_2^{-1/2}\|_{\mathrm{HS}}^2\in[0,\infty)$ is real.
Substituting into Part 2 of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) proves (3.2).

For (3.3), when $m=1$, $\eta(x)=vx$ and $\rho(x)=\gamma x$ with $v=\sum_{j=1}^n|a_j|^2\ge|\gamma|$.
Thus $\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\|_{2\to 2}=v/(c_1c_2)<1\iff c_1c_2>v$, so $\mathcal D_\eta=\{(c_1,c_2)\in(0,\infty)^2:c_1c_2>v\}$.
For $(c_1,c_2)\in\mathcal D_\eta$, put $r:=c_1c_2>v\ge|\gamma|$, so $r^2-|\gamma|^2>0$ strictly.
Solving $rY+\gamma\overline Y=a_0$ together with its conjugate $\overline\gamma Y+r\overline Y=\overline{a_0}$ yields $h_{c_1,c_2}=(ra_0-\gamma\overline{a_0})/(r^2-|\gamma|^2)$, hence
\[
 \frac12\mathcal W_S(c_1,c_2)
   =-\frac12+\frac12\log r+\frac{r|a_0|^2-\operatorname{Re}(\overline\gamma\,a_0^2)}{2(r^2-|\gamma|^2)}
   =:f_S(r).
 \tag{5}
\]
Because $r=c_1c_2$ sweeps $(v,\infty)$ as $(c_1,c_2)$ ranges over $\mathcal D_\eta$, Part 2 of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) gives $\log\Delta(S)=\inf_{r>v}f_S(r)$.
By Part 3 of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement), $S$ is boundedly invertible if and only if $\mathcal W_S$ attains its infimum on $\mathcal D_\eta$, which by (5) holds if and only if $f_S$ attains its infimum at some $r_*>v$.
When this holds, $Z_*=E_1((S^*)^{-1})\in\mathbb C\setminus\{0\}$ is fixed and $\mathcal M_{\min}(S)=\{(c_1,c_2)\in\mathcal D_\eta:c_1Z_*c_2=\overline{Z_*}^{-1}\}=\{(c_1,c_2)\in(0,\infty)^2:c_1c_2=|Z_*|^{-2}\}$, forcing uniqueness of $r_*=|Z_*|^{-2}>v$ and $\mathcal M_{\min}(S)=\{(c_1,c_2)\in(0,\infty)^2:c_1c_2=r_*\}$.

### Proof of Part 4: direct symmetric derivations of the Brown-measure and spectral consequences

For (4.1), by Part (1.3) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement), $\mathcal S_{c_1,c_2}$ is positive definite and selfadjoint for $\langle\cdot,\cdot\rangle_{\mathbb R}$ on every $(c_1,c_2)\in\mathcal D_\eta$, so $q_a(c_1,c_2):=\langle a,\mathcal S_{c_1,c_2}^{-1}(a)\rangle_{\mathbb R}\ge 0$ for every $a\in M_m(\mathbb C)$.
Thus $\mathcal W_{a+T_0}(c_1,c_2)=\mathcal W_{T_0}(c_1,c_2)+q_a(c_1,c_2)\ge\mathcal W_{T_0}(c_1,c_2)$ on $\mathcal D_\eta$; taking infima and using Part 2 and Part (4.2) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) yields $\Delta(a+T_0)\ge\Delta(T_0)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$.
Taking $a=a_z$, if $\operatorname{cap}(\eta)>0$, then $u(z)\ge-\frac12+\frac{1}{2m}\log\operatorname{cap}(\eta)>-\infty$ for all $z\in\mathbb C$, whereas an atom of the compactly supported Brown measure $\mu_T$ ([Yin_C_F0123_v1](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary)) at $z$ would force $u(z)=\int_{\mathbb C}\log|z-w|\,d\mu_T(w)=-\infty$; hence $\mu_T$ has no atoms.
Similarly, real-linearity of $\mathcal S_{c_1,c_2}^{-1}$ gives $q_{-re^{i\theta}1_m}(c_1,c_2)=r^2q_{-e^{i\theta}1_m}(c_1,c_2)$ with $q_{-e^{i\theta}1_m}(c_1,c_2)\ge 0$, so $u_0(re^{i\theta}):=\log\Delta(T_0-re^{i\theta}1_m)=\frac{1}{2m}\inf_{(c_1,c_2)\in\mathcal D_\eta}\{\log\det c_1+\log\det c_2-m+r^2q_{-e^{i\theta}1_m}(c_1,c_2)\}$ is nondecreasing in $r\ge 0$.
For any bounded real interval $I$ and any $w\in\mathbb C$, $|re^{i\theta}-w|\ge|r-\operatorname{Re}(e^{-i\theta}w)|$ gives $\int_I\log^-|re^{i\theta}-w|\,dr\le\int_{-1}^1-\log|t|\,dt=2$ (where $\log^-t:=\max\{-\log t,0\}$), while $\log^+|re^{i\theta}-w|$ is uniformly bounded on $I\times\operatorname{supp}\mu_{T_0}$; Tonelli's theorem shows $r\mapsto u_0(re^{i\theta})\in L^1(I)$, so monotonicity excludes $u_0(r_0e^{i\theta})=-\infty$ for any $r_0>0$, giving $\Delta(T_0-z1_m)>0$ for all $z\ne 0$.
If $A:=a_0-z1_m$ is invertible, writing $T-z1_m=A(1_m+C)$ with $C:=\sum_{j=1}^n A^{-1}a_j\otimes s_j$ and using bounded determinant multiplicativity ([MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001), [Yin_L_F0036_v1](../ledger/Yin_L_F0036_v1.md)) yields $\Delta(T-z1_m)=\Delta_m(A)\Delta(1_m+C)>0$, placing every atom of $\mu_T$ in $\operatorname{spec}(a_0)$.

For (4.2), assume $a_0=0$ and $\rho=0$.
Applying (3.2) to $S_z=T_0-z1_m$ ($s:=|z|^2$) gives $u(z)=f(s)$ with the stated infimum over $\mathcal D_\eta$.
Since each trial function is affine in $s$ with positive slope $\frac{1}{2m}\operatorname{Tr}_m(c_1^{-1}c_2^{-1})>0$, $f$ is nondecreasing and concave on $(0,\infty)$.
By [Yin_C_F0123_v1](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary), radiality of $u$ makes $\mu_T$ rotation invariant; letting $\nu:=(w\mapsto|w|^2)_\#\mu_T$ and integrating the angular identity $(2\pi)^{-1}\int_0^{2\pi}\log|r-te^{i\theta}|\,d\theta=\log\max\{r,t\}$ gives finiteness and $f(s)=\frac12\int_{[0,\infty)}\log\max\{s,t\}\,d\nu(t)$ for $s>0$.
Comparing one-sided derivatives $f'_-(s)=\nu([0,s))/(2s)\le\nu([0,s])/(2s)=f'_+(s)$ with concavity $f'_-(s)\ge f'_+(s)$ yields $\nu(\{s\})=0$, $f\in C^1((0,\infty))$ and $F(s)=2sf'(s)$.
For $\varepsilon>0$, the symmetric regularized objective $\widetilde{\mathcal G}_{\varepsilon,z}(c_1,c_2)=\log\det c_1+\log\det c_2-m+|z|^2\operatorname{Tr}_m(c_1^{-1}c_2^{-1})+\frac{\varepsilon^2}{2}\operatorname{Tr}_m(b_1+b_2)$ of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part 2 depends on $z$ only through $s=|z|^2$, so its unique minimizers $(b_{1,\varepsilon}(s),b_{2,\varepsilon}(s))$ and $(c_{1,\varepsilon}(s),c_{2,\varepsilon}(s))=\Phi(b_{1,\varepsilon}(s),b_{2,\varepsilon}(s))$ depend only on $s$, and $f_\varepsilon(s):=u_\varepsilon(z)=\frac{1}{2m}\widetilde{\mathcal G}_{\varepsilon,z}(c_{1,\varepsilon}(s),c_{2,\varepsilon}(s))$ is concave in $s$ and decreases pointwise to $f(s)$ as $\varepsilon\downarrow 0$.
Along $z=\sqrt s>0$, the resolvent formulas $b_{1,\varepsilon}(s)=E_m((S_{\sqrt s}S_{\sqrt s}^*+\varepsilon^2 1_m)^{-1})$ and $b_{2,\varepsilon}(s)=E_m((S_{\sqrt s}^*S_{\sqrt s}+\varepsilon^2 1_m)^{-1})$ are real-analytic in $s>0$, hence so is $(c_{1,\varepsilon}(s),c_{2,\varepsilon}(s))=\Phi(b_{1,\varepsilon}(s),b_{2,\varepsilon}(s))$.
Since $D_{(c_1,c_2)}\widetilde{\mathcal G}_{\varepsilon,z}=0$ at $(c_{1,\varepsilon}(s),c_{2,\varepsilon}(s))$, differentiating in $s>0$ gives $f'_\varepsilon(s)=\frac{1}{2m}\operatorname{Tr}_m(c_{1,\varepsilon}(s)^{-1}c_{2,\varepsilon}(s)^{-1})$.
Moreover, in the Dyson equations of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#proof-of-part-2-exact-symmetric-regularized-minimum-and-symmetric-determinant-formulas) at $z\ne 0$ (where $D=a_z-\rho(Y_\varepsilon^*)=-z1_m$, $Q_r=\varepsilon b_{r,\varepsilon}$, $B_1=\varepsilon(1_m+\eta(b_{2,\varepsilon}))$ and $B_2=\varepsilon(1_m+\eta^*(b_{1,\varepsilon}))$), the identities $c_{1,\varepsilon}Y_\varepsilon c_{2,\varepsilon}=D=B_1Y_\varepsilon Q_2^{-1}=Q_1^{-1}Y_\varepsilon B_2$ read
\[
 c_{1,\varepsilon}Y_\varepsilon c_{2,\varepsilon}
   =\bigl(1_m+\eta(b_{2,\varepsilon})\bigr)Y_\varepsilon b_{2,\varepsilon}^{-1}
   =b_{1,\varepsilon}^{-1}Y_\varepsilon\bigl(1_m+\eta^*(b_{1,\varepsilon})\bigr)
   =-z1_m,
\]
whence dividing by $-z\ne 0$ gives the three-way matrix equality $c_{1,\varepsilon}(s)^{-1}c_{2,\varepsilon}(s)^{-1}=(1_m+\eta(b_{2,\varepsilon}(s)))^{-1}b_{2,\varepsilon}(s)=b_{1,\varepsilon}(s)(1_m+\eta^*(b_{1,\varepsilon}(s)))^{-1}$.
Finally, for fixed $s>0$ and small $h>0$, concavity gives $(f_\varepsilon(s+h)-f_\varepsilon(s))/h\le f'_\varepsilon(s)\le(f_\varepsilon(s)-f_\varepsilon(s-h))/h$; letting $\varepsilon\downarrow 0$ and then $h\downarrow 0$ using $f\in C^1((0,\infty))$ gives $f'_\varepsilon(s)\to f'(s)$, proving $F(s)=\frac{s}{m}\lim_{\varepsilon\downarrow 0}\operatorname{Tr}_m(c_{1,\varepsilon}(s)^{-1}c_{2,\varepsilon}(s)^{-1})$.

For (4.3), fix invertible $g\in M_m(\mathbb C)$, and put $\Psi(x):=\eta(gxg^*)$, $\Psi_g(x):=g\eta(x)g^*$, and $\widetilde\Psi_{g^*}(x):=g^*\eta^*(x)g$.
Letting $\mathcal K_g(x):=gxg^*$, direct computation gives $\mathcal K_g\circ\Psi=\Psi_g\circ\mathcal K_g$ and $\mathcal K_{g^*}\circ\Psi_g^*=\widetilde\Psi_{g^*}\circ\mathcal K_{g^*}$ (since $\Psi_g^*(y)=\eta^*(g^*yg)$), so $\Psi$, $\Psi_g$, $\Psi_g^*$ and $\widetilde\Psi_{g^*}$ all share the same spectral radius: $r(\Psi)=r(\Psi_g)=r(\widetilde\Psi_{g^*})$.
Recall the elementary positive-map criterion: if a positive map $\Lambda$ on $M_m(\mathbb C)$ and $Q>0$ satisfy $Q-\Lambda(Q)>0$, then $\Lambda(Q)\le\theta Q$ for $\theta:=\|Q^{-1/2}\Lambda(Q)Q^{-1/2}\|\in[0,1)$, so $0\le\Lambda^k(Q)\le\theta^k Q$ and $\|\Lambda^k\|=O(\theta^k)$, whence $r(\Lambda)\le\theta<1$ and $(\operatorname{id}-\Lambda)^{-1}=\sum_{k=0}^\infty\Lambda^k$ preserves positivity; conversely, $r(\Lambda)<1$ gives $Q:=\sum_{k=0}^\infty\Lambda^k(1_m)>0$ with $Q-\Lambda(Q)=1_m>0$.

Now suppose $z\notin\operatorname{spec}(T)$.
By [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part 3, $Z_*:=E_m((S_z^*)^{-1})$ is invertible, $g_z:=Z_*^*=E_m(S_z^{-1})$ satisfies $a_z=g_z^{-1}+\rho(g_z)$, and the open set $\mathcal O_z:=\{c_1>0:\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1\}$ is nonempty.
For any $c_1\in\mathcal O_z$, similarity yields $r(\Psi_{g_z})=r(\Psi)=r(\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2})\le\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1$.
Moreover, in the Dyson equations of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#proof-of-part-2-exact-symmetric-regularized-minimum-and-symmetric-determinant-formulas) at $\varepsilon>0$, substituting $D^*=B_2Y_\varepsilon^*Q_1^{-1}$ into the $(1,1)$-block $Q_1B_1+Y_\varepsilon D^*=1_m$ of $\mathscr R_\varepsilon\mathscr R_\varepsilon^{-1}=1_{2m}$ and multiplying on the right by $Q_1=\varepsilon b_{1,\varepsilon}$ (and substituting $D=B_1Y_\varepsilon Q_2^{-1}$ into the $(2,2)$-block $Y_\varepsilon^*D+Q_2B_2=1_m$ and multiplying on the right by $Q_2=\varepsilon b_{2,\varepsilon}$) gives, after dividing by $\varepsilon$,
\[
 \varepsilon^2 b_{1,\varepsilon}\bigl(1_m+\eta(b_{2,\varepsilon})\bigr)b_{1,\varepsilon}
   +Y_\varepsilon\bigl(1_m+\eta^*(b_{1,\varepsilon})\bigr)Y_\varepsilon^*=b_{1,\varepsilon},
\]
and
\[
 Y_\varepsilon^*\bigl(1_m+\eta(b_{2,\varepsilon})\bigr)Y_\varepsilon
   +\varepsilon^2 b_{2,\varepsilon}\bigl(1_m+\eta^*(b_{1,\varepsilon})\bigr)b_{2,\varepsilon}=b_{2,\varepsilon}.
\]
Because $S_z$ is boundedly invertible, letting $\varepsilon\downarrow 0$ yields $b_{1,\varepsilon}\to b_{1,z}$, $b_{2,\varepsilon}\to b_{2,z}$ and $Y_\varepsilon\to Z_*=g_z^*$, whence $b_{1,z}-\widetilde\Psi_{g_z^*}(b_{1,z})=g_z^*g_z$ and $b_{2,z}-\Psi_{g_z}(b_{2,z})=g_zg_z^*$.
Since $r(\widetilde\Psi_{g_z^*})=r(\Psi_{g_z})<1$, inverting $\operatorname{id}-\widetilde\Psi_{g_z^*}$ and $\operatorname{id}-\Psi_{g_z}$ gives both positive series in (4.3).

Conversely, suppose an invertible $g\in M_m(\mathbb C)$ satisfies $a_z=g^{-1}+\rho(g)$ and $r(\Psi_g)<1$ (note that if instead $c_1\in\mathcal O_z(g)$ exists, similarity gives $r(\Psi_g)=r(\Psi)\le\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1$).
Then $r(\widetilde\Psi_{g^*})=r(\Psi_g)<1$, so the positive series
\[
 b_1:=\sum_{k=0}^\infty\widetilde\Psi_{g^*}^k(g^*g)>0,\qquad
 b_2:=\sum_{k=0}^\infty\Psi_g^k(gg^*)>0
\]
converge and satisfy $1_m+\eta^*(b_1)=g^{-*}b_1g^{-1}$ and $1_m+\eta(b_2)=g^{-1}b_2g^{-*}$.
Put $(c_1,c_2):=\Phi(b_1,b_2)\in\mathcal D_\eta$.
Then $c_1b_1c_1=1_m+\eta(b_2)=g^{-1}b_2g^{-*}$ and $c_2b_2c_2=1_m+\eta^*(b_1)=g^{-*}b_1g^{-1}$.
Substituting $b_2=gc_1b_1c_1g^*$ into the second identity gives $(Pc_1)b_1(c_1P)=b_1$ where $P:=g^*c_2g>0$.
Hence $U:=b_1^{-1/2}Pc_1b_1^{1/2}$ satisfies $UU^*=b_1^{-1/2}(Pc_1b_1c_1P)b_1^{-1/2}=1_m$, so $U\in U(m)$, while $U=(b_1^{-1/2}P^{1/2})(P^{1/2}c_1P^{1/2})(b_1^{-1/2}P^{1/2})^{-1}$ is similar to $P^{1/2}c_1P^{1/2}>0$ and therefore has strictly positive eigenvalues.
A unitary matrix with strictly positive eigenvalues equals $1_m$, so $U=1_m$, whence $Pc_1=1_m$, i.e. $g^*c_2gc_1=1_m$; taking adjoints and multiplying on the right by $g^{-1}$ yields $c_1g^*c_2=g^{-1}$.
Putting $Y:=g^*$, we have $c_1Yc_2+\rho(Y^*)=g^{-1}+\rho(g)=a_z$, so $h_{c_1,c_2}=Y=g^*$ and $c_1Yc_2=Y^{-*}$.
By [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) Part 3, $(c_1,c_2)\in\mathcal M_{\min}(S_z)$, which proves $z\notin\operatorname{spec}(T)$ and uniquely identifies $g=Y^*=Z_*^*=E_m(S_z^{-1})=g_z$ (and hence $b_1=b_{1,z}$, $b_2=b_{2,z}$, and $\mathcal O_z(g_z)\ne\emptyset$).

Finally, when $\rho=0$, the equation $a_z=g^{-1}+\rho(g)=g^{-1}$ has no solution if $z\in\operatorname{spec}(a_0)$ and uniquely gives $g=a_z^{-1}$ if $z\notin\operatorname{spec}(a_0)$, yielding the displayed formula for $\operatorname{spec}(T)$ (and $\operatorname{spec}(T)=\{|z|^2\le r(\eta)\}$ when $a_0=0$, where $\operatorname{spec}(a_0)=\{0\}$ and $a_z^{-1}\eta(\cdot)a_z^{-*}=|z|^{-2}\eta$).
For every $z\notin\operatorname{spec}(T)$ with $\rho=0$, picking any $(c_1,c_2)\in\mathcal M_{\min}(S_z)$ gives $Z_*=g_z^*=a_z^{-*}$ and $c_1Z_*c_2=Z_*^{-*}$, so $\det c_1\,\det c_2=|\det Z_*|^{-2}=|\det a_z|^2$ and $\frac12\operatorname{Tr}_m(a_z^*Z_*+Z_*^*a_z)=\operatorname{Tr}_m(1_m)=m$, whence $u(z)=\frac{1}{2m}\mathcal W_{S_z}(c_1,c_2)=\frac{1}{m}\log|\det a_z|$.

### Proof of Part 5: Euclidean Hessian positivity of $\widetilde{\mathcal G}_\varepsilon$ and symmetric Brown-density formula

Fix $\varepsilon>0$ and $z=x+iy\in\mathbb C$.
At the unique interior minimizer $p_\varepsilon(z)=(c_{1,\varepsilon}(z),c_{2,\varepsilon}(z))\in\mathcal D_\eta$ of $\widetilde{\mathcal G}_\varepsilon(z;\cdot)$, the first differential $D_{(c_1,c_2)}\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))$ vanishes.
Take any nonzero direction $(\delta c_1,\delta c_2)\in M_m(\mathbb C)_{\mathrm{sa}}^2$, put $\tilde k_r:=c_{r,\varepsilon}^{-1/2}\delta c_rc_{r,\varepsilon}^{-1/2}\in M_m(\mathbb C)_{\mathrm{sa}}$ (so $(\tilde k_1,\tilde k_2)\ne(0,0)$), and form the smooth product geodesic $\gamma(t):=(c_{1,\varepsilon}^{1/2}e^{t\tilde k_1}c_{1,\varepsilon}^{1/2},c_{2,\varepsilon}^{1/2}e^{t\tilde k_2}c_{2,\varepsilon}^{1/2})$ in $\mathcal D_\eta$ for small $|t|$, which satisfies $\gamma(0)=p_\varepsilon(z)$ and $\gamma'(0)=(\delta c_1,\delta c_2)$.
Because $D_{(c_1,c_2)}\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))=0$, the chain rule cancels the acceleration term $\gamma''(0)$ and yields
\[
 \bigl\langle(\delta c_1,\delta c_2),\,\widetilde{\mathfrak H}_\varepsilon(z)(\delta c_1,\delta c_2)\bigr\rangle
   =\frac{d^2}{dt^2}\Big|_{t=0}\widetilde{\mathcal G}_\varepsilon\bigl(z;\gamma(t)\bigr)
   =\frac{d^2}{dt^2}\Big|_{t=0}\mathcal W_{S_z}(\gamma(t))
    +\frac{\varepsilon^2}{2}\frac{d^2}{dt^2}\Big|_{t=0}\operatorname{Tr}_m\bigl(b_1(t)+b_2(t)\bigr)
   >0
\]
directly from Equations (4) and (5) of [Yin_C_F0531_v4](Yin_C_F0531_v4.md#argument) (as $\gamma$ is nonconstant and $\varepsilon>0$).
This proves (5.1).

For (5.2), for fixed $\varepsilon>0$ the resolvent formulas $b_{1,\varepsilon}(z)=E_m((S_zS_z^*+\varepsilon^2 1_m)^{-1})$ and $b_{2,\varepsilon}(z)=E_m((S_z^*S_z+\varepsilon^2 1_m)^{-1})$ are real-analytic in $(x,y)$, hence so is $p_\varepsilon(z)=\Phi(b_{1,\varepsilon}(z),b_{2,\varepsilon}(z))$.
In $\widetilde{\mathcal G}_\varepsilon(z;c_1,c_2)$, the sole $(x,y)$-dependence is the real quadratic form $\langle a_z,\mathcal S_{c_1,c_2}^{-1}(a_z)\rangle_{\mathbb R}$ in $a_z=a_0-(x+iy)1_m$.
Because $\mathcal S_{c_1,c_2}^{-1}$ is selfadjoint for $\langle\cdot,\cdot\rangle_{\mathbb R}$ and $D_{(c_1,c_2)}\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))=0$, differentiating $2mu_\varepsilon(z)=\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))$ yields
\[
 2m\partial_x u_\varepsilon(z)=2\langle-1_m,Y_\varepsilon(z)\rangle_{\mathbb R}=-2\operatorname{Re}\operatorname{Tr}_m Y_\varepsilon(z),\qquad
 2m\partial_y u_\varepsilon(z)=2\langle-i1_m,Y_\varepsilon(z)\rangle_{\mathbb R}=-2\operatorname{Im}\operatorname{Tr}_m Y_\varepsilon(z),
\]
so $\partial_z u_\varepsilon(z)=\frac12(\partial_x-i\partial_y)u_\varepsilon(z)=-\frac{1}{2m}\operatorname{Tr}_m(Y_\varepsilon(z)^*)$.
Differentiating the stationarity identity $\nabla_{(c_1,c_2)}\widetilde{\mathcal G}_\varepsilon(z;p_\varepsilon(z))=0$ with respect to $x$ and $y$ gives $\partial_x p_\varepsilon(z)=-\widetilde{\mathfrak H}_\varepsilon(z)^{-1}\tilde h_x$ and $\partial_y p_\varepsilon(z)=-\widetilde{\mathfrak H}_\varepsilon(z)^{-1}\tilde h_y$ by (5.1).
Evaluating the second derivatives of $2mu_\varepsilon(z)$ therefore yields the Schur complements
\[
 2m\partial_{xx}u_\varepsilon(z)=2\langle 1_m,\mathcal S_{p_\varepsilon(z)}^{-1}(1_m)\rangle_{\mathbb R}-\langle\tilde h_x,\widetilde{\mathfrak H}_\varepsilon(z)^{-1}\tilde h_x\rangle,\qquad
 2m\partial_{yy}u_\varepsilon(z)=2\langle i1_m,\mathcal S_{p_\varepsilon(z)}^{-1}(i1_m)\rangle_{\mathbb R}-\langle\tilde h_y,\widetilde{\mathfrak H}_\varepsilon(z)^{-1}\tilde h_y\rangle.
\]
Summing and dividing by $4\pi m$ proves (5.2).

## Scope and review boundary

This revision establishes five direct symmetric unifications and extensions built on [Yin_C_F0531_v4](Yin_C_F0531_v4.md#statement) across all $m\ge 1$, $n\ge 0$ and arbitrary complex coefficient matrices, without relying on [Yin_C_F0120_v1](Yin_C_F0120_v1.md), [Yin_C_F0126_v2](Yin_C_F0126_v2.md), [Yin_C_F0127_v4](Yin_C_F0127_v4.md), [Yin_C_F0164_v1](Yin_C_F0164_v1.md), [Yin_C_F0165_v1](Yin_C_F0165_v1.md), [Yin_C_F0166_v1](Yin_C_F0166_v1.md), [Yin_C_F0169_v1](Yin_C_F0169_v1.md), [Yin_C_F0170_v2](Yin_C_F0170_v2.md), [Yin_C_F0171_v2](Yin_C_F0171_v2.md) or [Yin_C_F0172_v1](Yin_C_F0172_v1.md).
It does not assert nondegeneracy of $D^2\mathcal W_{S_z}$ at $\varepsilon=0$, does not assert Brown-support/spectrum equality, and preserves [Yin_C_F0532_v1](Yin_C_F0532_v1.md), all earlier Claim versions and completed Task [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008) untouched.

## Current assessment
[Selected decision](#decision-isolated-review-v2-20261219)

## Assessment history

Prior decisions are retained in [Yin_C_F0532_v1](Yin_C_F0532_v1.md#assessment-history).

### Decision registration-v2-20261219

| Field | Value |
| --- | --- |
| date | 2026-12-19T02:23 |
| status | open |
| reason | Register Yin_C_F0532_v2 repairing the Part 2 complex-linear/real-linear distinction and the broken Yin_C_F0531_v4 anchors identified in Yin_R_F0536_v1, pending isolated independent review in Yin_R_F0536_v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Complete revised Parts 1--5 statement distinguishing complex-linear C_c + eta from real-linear S_{c,c} in Part 2. |
| argument | [Complete proof](#argument) | Complete revised Parts 1--5 proof repairing Defect 1 and Defect 2 of Yin_R_F0536_v1. |
| dependency | [Yin_C_F0531_v4 symmetric main theorem](Yin_C_F0531_v4.md#statement) | Symmetric domain D_eta, diffeomorphism Phi, inner maximum Equation (3), geodesic convexity Equations (4)--(5), regularized minimum Equations (7)--(11), minimizer characterizations and capacity duality. |
| dependency | [Yin_C_F0123_v1 Brown measure interface](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) | Compactly supported Brown logarithmic potential representation and distributional Laplacian normalization. |
| dependency | [MS24-U001 determinant multiplicativity](../audits/literature/MS24/Yin_U001.md#ms24-u001) | Bounded Fuglede--Kadison determinant multiplicativity on M_m(M) together with Yin_L_F0036_v1. |

### Decision isolated-review-v2-20261219

| Field | Value |
| --- | --- |
| date | 2026-12-19T02:31 |
| status | proved |
| reason | Adopt the complete revised statement and proof of Yin_C_F0532_v2 across all five symmetric unifications built on Yin_C_F0531_v4 (two-sided positive-cone minimum and operator-scaling capacity with selfadjoint specialization, diagonal restriction of Phi onto B_eta, inverse-free symmetric min--max and closed-form rho=0 and m=1 reductions, direct symmetric Brown-measure and spectral derivations, and Euclidean Hessian positivity of G_tilde_epsilon with symmetric regularized Brown-density formula) after isolated independent whole-proof review PASS in Yin_R_F0536_v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Complete revised Parts 1--5 statement across all m>=1, n>=0 and arbitrary complex coefficients, distinguishing complex-linear C_c + eta from real-linear S_{c,c} in Part 2. |
| argument | [Complete proof](#argument) | Complete direct proof of Parts 1--5 built on Yin_C_F0531_v4, Yin_C_F0123_v1 and MS24-U001/Yin_L_F0036_v1 with all anchors and interfaces verified. |
| dependency | [Yin_C_F0531_v4 symmetric main theorem](Yin_C_F0531_v4.md#statement) | Symmetric domain D_eta, diffeomorphism Phi, inner maximum Equation (3), geodesic convexity Equations (4)--(5), regularized minimum Equations (7)--(11), minimizer characterizations and capacity duality. |
| dependency | [Yin_C_F0123_v1 Brown measure interface](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) | Compactly supported Brown logarithmic potential representation and distributional Laplacian normalization. |
| dependency | [MS24-U001 determinant multiplicativity](../audits/literature/MS24/Yin_U001.md#ms24-u001) | Bounded Fuglede--Kadison determinant multiplicativity on M_m(M) together with Yin_L_F0036_v1. |
| review | [Isolated independent whole-proof finding](../audits/reviews/Yin_R_F0536_v2.md#finding) | Isolated independent whole-proof review PASS of Yin_C_F0532_v2 (#statement, #argument and direct interfaces) performed at 2026-12-19T02:29 UTC. |
