---
author: Yin
---

# Symmetry, strict Hilbert--Schmidt domain characterization, attainment and symmetric minimizer-manifold equations for the two-positive-matrix affine semicircular determinant formula

## Revision overview and provenance

Record kind: revised statement and proof version of [Yin_C_F0531_v1](Yin_C_F0531_v1.md#statement) (preserved untouched), extending Part 3 with the three symmetric single-equation characterizations of the minimizer manifold $\mathcal M_{\min}(S)$ in $\mathcal D_\eta$ and their counterparts in $M_m(\mathbb C)_{>0}^2$, simplifying the proof of $(b_{1,*},b_{2,*})\in\Phi^{-1}(\mathcal M_{\min}(S))$ via elementary matrix geometric-mean identities, and replacing the reliance on the self-reviewed [Yin_C_F0165_v1](Yin_C_F0165_v1.md#statement) in Part (2.3) by a direct block-diagonal sandwich proof using only independently reviewed Claims ([Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement), [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) and [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement)).
Context: mathematical extension and structural comparison of the affine semicircular determinant theorems [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement), [Yin_C_F0127_v4](Yin_C_F0127_v4.md#statement) and [Yin_C_F0165_v1](Yin_C_F0165_v1.md#statement) arising from completed Task [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008), which remains untouched.
The original two-positive-matrix determinant formula over $M_m(\mathbb C)_{>0}^2$ is credited to [Yin_C_F0165_v1](Yin_C_F0165_v1.md#statement).

## Statement

Let $(\mathcal M,\tau)$ be a finite von Neumann algebra equipped with a faithful normal tracial state, let $n\ge 0$, and let $s_1,\ldots,s_n\in\mathcal M$ be freely independent standard semicircular elements (allowing $n=0$ for the deterministic case).
For $m\ge 1$ and arbitrary complex coefficient matrices $a_0,a_1,\ldots,a_n\in M_m(\mathbb C)$, define the affine semicircular pencil
\[
 S:=a_0\otimes 1_{\mathcal M}+\sum_{j=1}^n a_j\otimes s_j\in M_m(\mathcal M),
\]
together with the complex-linear coefficient maps on $M_m(\mathbb C)$ given by
\[
 \eta(x):=\sum_{j=1}^n a_j x a_j^*,\qquad
 \eta^*(x):=\sum_{j=1}^n a_j^* x a_j,\qquad
 \rho(x):=\sum_{j=1}^n a_j x a_j,
\]
taking empty sums to be $0$ when $n=0$.
Write $\operatorname{Tr}_m$ for the unnormalized trace on $M_m(\mathbb C)$, $\operatorname{tr}_m:=\operatorname{Tr}_m/m$, $\varphi_m:=\operatorname{tr}_m\otimes\tau$, $E_m:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau$, $\Delta_m(c):=|\det c|^{1/m}$ for $c\in M_m(\mathbb C)$, and $\Delta(S)$ for the Fuglede--Kadison determinant with respect to $\varphi_m$ (with $\log 0=-\infty$ and $\exp(-\infty)=0$).
Equip $M_m(\mathbb C)$ with the unnormalized Hilbert--Schmidt inner product $\langle x,y\rangle:=\operatorname{Tr}_m(x^*y)$, norm $\|x\|_{\mathrm{HS}}:=\operatorname{Tr}_m(x^*x)^{1/2}$, real inner product $\langle x,y\rangle_{\mathbb R}:=\operatorname{Re}\operatorname{Tr}_m(x^*y)=\frac12\operatorname{Tr}_m(x^*y+y^*x)$, and induced superoperator norm $\|\cdot\|_{2\to 2}$.
Decompose $S=S_1+iS_2$ into its selfadjoint real and imaginary parts
\[
 S_1:=\frac{S+S^*}{2}=\alpha_0\otimes 1_{\mathcal M}+\sum_{j=1}^n \alpha_j\otimes s_j,\qquad
 S_2:=\frac{S-S^*}{2i}=\beta_0\otimes 1_{\mathcal M}+\sum_{j=1}^n \beta_j\otimes s_j,
\]
where $a_k=\alpha_k+i\beta_k$ with $\alpha_k=\alpha_k^*,\beta_k=\beta_k^*\in M_m(\mathbb C)$ ($0\le k\le n$).
For $c>0$ in $M_m(\mathbb C)$, write $\mathcal C_c(x):=cxc$, and for $A,B>0$ in $M_m(\mathbb C)$, write the matrix geometric mean $A\# B:=A^{1/2}(A^{-1/2}BA^{-1/2})^{1/2}A^{1/2}$ (the unique positive definite matrix $C>0$ solving $CA^{-1}C=B$).
Write $U(m)$ for the group of $m\times m$ unitary matrices.

### 1. Phase invariance and chiral left--right duality of the single-matrix variational formula

For every $b>0$ in $M_m(\mathbb C)$, retain $H_b:=1_m+\eta(b)$, $\mathcal T_b(Y):=H_bYb^{-1}+\rho(Y^*)$, $Z_b(S):=\mathcal T_b^{-1}(a_0)$ and the single-matrix objective
\[
 \mathcal V_S(b):=\log\det(1_m+\eta(b))-\log\det b-m+\frac12\operatorname{Tr}_m\bigl(a_0^*Z_b(S)+Z_b(S)^*a_0\bigr)
\]
of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) and [Yin_C_F0127_v4](Yin_C_F0127_v4.md#statement).
Then:

1. **Exact $SO(2)$ phase invariance.**
   For every $\theta\in\mathbb R$ and every $b>0$, replacing $S$ by $e^{i\theta}S$ leaves $\eta(b)$ invariant, multiplies $\rho$ by $e^{2i\theta}$, and sends $Z_b(S)$ to $Z_b(e^{i\theta}S)=e^{i\theta}Z_b(S)$.
   Consequently, $(e^{i\theta}a_0)^*Z_b(e^{i\theta}S)=a_0^*Z_b(S)$ and $\mathcal V_{e^{i\theta}S}(b)=\mathcal V_S(b)$ pointwise on $\{b>0\}$; in particular, $\mathcal V_S$ is invariant under the real--imaginary rotation $(S_1,S_2)\mapsto(-S_2,S_1)$.
2. **Dual left-handed single-matrix formula.**
   For every $p>0$ in $M_m(\mathbb C)$, the real-linear map $\mathcal T_p^{(L)}(Y):=p^{-1}Y(1_m+\eta^*(p))+\rho(Y^*)$ is invertible on $M_m(\mathbb C)$, and $\widetilde Z_p:=(\mathcal T_p^{(L)})^{-1}(a_0)$ equals $(Z_p(S^*))^*$.
   With $\mathcal V_S^{(L)}(p):=\log\det(1_m+\eta^*(p))-\log\det p-m+\frac12\operatorname{Tr}_m(a_0^*\widetilde Z_p+\widetilde Z_p^*a_0)=\mathcal V_{S^*}(p)$, one has
   \[
    \Delta(S)=e^{-1/2}\inf_{p>0}\left[\frac{\det(1_m+\eta^*(p))}{\det p}\right]^{1/(2m)}\exp\!\left[\frac1{4m}\operatorname{Tr}_m\bigl(a_0^*\widetilde Z_p+\widetilde Z_p^*a_0\bigr)\right],
   \]
   and attainment of the infimum (equivalently, existence of a critical point of $\mathcal V_S^{(L)}$ on $\{p>0\}$) holds if and only if $S$ is boundedly invertible in $M_m(\mathcal M)$, in which case the unique minimizer and inner solution are $p_*=E_m((SS^*)^{-1})$ and $\widetilde Z_{p_*}=E_m((S^*)^{-1})$.
3. **Chiral asymmetry under direct real--imaginary swap and unitary-covariance obstruction for $m\ge 2$.**
   In Cartesian coefficients,
   \[
    \eta(b)=\sum_{j=1}^n(\alpha_jb\alpha_j+\beta_jb\beta_j)+i\sum_{j=1}^n(\beta_jb\alpha_j-\alpha_jb\beta_j),
   \]
   so directly swapping $(S_1,S_2)\leftrightarrow(S_2,S_1)$ (that is, $S\mapsto S_2+iS_1=iS^*$) flips the cross term and exchanges $\eta\leftrightarrow\eta^*$ and $\mathcal V_S\leftrightarrow\mathcal V_S^{(L)}$.
   When $m=1$, one has $\eta=\eta^*$ and $\mathcal V_S=\mathcal V_S^{(L)}$ identically, so $\mathcal V_S$ is already invariant under the full orthogonal group $O(2)$ acting on $(S_1,S_2)$.
   When $m\ge 2$, $\mathcal V_S$ and $\mathcal V_S^{(L)}$ differ in general (already for $n=0$ with a non-normal invertible matrix $a_0$, or for $n=1$, $a_0=0$, $a_1=E_{12}$); moreover, any map $S\mapsto b(S)\in M_m(\mathbb C)_{>0}$ defined on boundedly invertible pencils that satisfies right unitary covariance $b(u_1Su_2^*)=u_2b(S)u_2^*$ for all $u_1,u_2\in U(m)$ together with adjoint invariance $b(S^*)=b(S)$ must take values solely in positive scalar multiples of $1_m$.

### 2. Hilbert--Schmidt norm characterization, real-analytic diffeomorphism and full $O(2)$ symmetry of the two-matrix formula

Let $\Theta\left(\begin{smallmatrix}X_{11}&X_{12}\\X_{21}&X_{22}\end{smallmatrix}\right):=\left(\begin{smallmatrix}\eta(X_{22})&\rho(X_{21})\\\widetilde\rho(X_{12})&\eta^*(X_{11})\end{smallmatrix}\right)$ (where $\widetilde\rho(x):=\sum_{j=1}^n a_j^*xa_j^*$) be the hermitized covariance map of [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement), with strict Hilbert--Schmidt domain $\mathcal B_\Theta:=\{c\in M_{2m}(\mathbb C)_{>0}:\mathcal C_c-\Theta\succ 0\text{ on }M_{2m}(\mathbb C)\}$.
Define the open subset of positive definite pairs
\[
 \mathcal D_\eta:=\Bigl\{(c_1,c_2)\in M_m(\mathbb C)_{>0}^2:\bigl\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr\|_{2\to 2}<1\Bigr\}.
\]
Then:

1. **Exact block-diagonal domain characterization.**
   For every $c_1,c_2>0$ in $M_m(\mathbb C)$, setting $c:=\operatorname{diag}(c_1,c_2)$ and $\widetilde\Theta:=\mathcal C_{c^{-1/2}}\Theta\mathcal C_{c^{-1/2}}$ gives the exact norm equality
   \[
    \|\widetilde\Theta\|_{2\to 2}=\bigl\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr\|_{2\to 2},
   \]
   and consequently $\operatorname{diag}(c_1,c_2)\in\mathcal B_\Theta$ if and only if $(c_1,c_2)\in\mathcal D_\eta$.
2. **Real-analytic diffeomorphism.**
   The map $\Phi:M_m(\mathbb C)_{>0}^2\to\mathcal D_\eta$ defined by
   \[
    \Phi(b_1,b_2):=(c_1,c_2),\qquad
    c_1:=b_1^{-1}\#\bigl(1_m+\eta(b_2)\bigr),\qquad
    c_2:=b_2^{-1}\#\bigl(1_m+\eta^*(b_1)\bigr)
   \]
   is a real-analytic diffeomorphism onto $\mathcal D_\eta$, whose inverse $(c_1,c_2)\mapsto(b_1,b_2)$ is the unique solution of the linear system $c_1b_1c_1-\eta(b_2)=1_m$, $c_2b_2c_2-\eta^*(b_1)=1_m$.
3. **Symmetric determinant formula, centered capacity recovery and full $O(2)$ and $U(m)_L\times U(m)_R$ symmetry.**
   For every $(c_1,c_2)\in\mathcal D_\eta$, the real-linear operator $\mathcal S_{c_1,c_2}(Y):=c_1Yc_2+\rho(Y^*)$ is selfadjoint and strictly positive definite with respect to $\langle\cdot,\cdot\rangle_{\mathbb R}$ on $M_m(\mathbb C)$.
   Setting $h_{c_1,c_2}:=\mathcal S_{c_1,c_2}^{-1}(a_0)$, $Z_{b_1,b_2}:=h_{\Phi(b_1,b_2)}$ and
   \[
    \mathcal W_S(c_1,c_2):=\log\det c_1+\log\det c_2-m+\frac12\operatorname{Tr}_m\bigl(a_0^*h_{c_1,c_2}+h_{c_1,c_2}^*a_0\bigr),
   \]
   one has the extended-real identities (including $n=0$ and $\Delta(S)=0$)
   \[
    \log\Delta(S)=\frac1{2m}\inf_{(c_1,c_2)\in\mathcal D_\eta}\mathcal W_S(c_1,c_2)
      =\frac1{2m}\inf_{b_1,b_2>0}\mathcal W_S\bigl(\Phi(b_1,b_2)\bigr),
   \]
   and equivalently
   \[
    \begin{aligned}
    \Delta(S)
      &=e^{-1/2}\inf_{(c_1,c_2)\in\mathcal D_\eta}
        \bigl(\Delta_m(c_1)\Delta_m(c_2)\bigr)^{1/2}
        \exp\!\left[\frac1{4m}\operatorname{Tr}_m\bigl(a_0^*h_{c_1,c_2}+h_{c_1,c_2}^*a_0\bigr)\right]\\
      &=e^{-1/2}\inf_{b_1,b_2>0}
        \left[\frac{\det(1_m+\eta^*(b_1))}{\det b_1}\cdot\frac{\det(1_m+\eta(b_2))}{\det b_2}\right]^{1/(4m)}
        \exp\!\left[\frac1{4m}\operatorname{Tr}_m\bigl(a_0^*Z_{b_1,b_2}+Z_{b_1,b_2}^*a_0\bigr)\right].
    \end{aligned}
   \]
   When $a_0=0$, one has $h_{c_1,c_2}=0$ and $Z_{b_1,b_2}=0$ identically, the infimum over $b_1,b_2>0$ factors into $\operatorname{cap}(\eta^*)^{1/(4m)}\operatorname{cap}(\eta)^{1/(4m)}=\operatorname{cap}(\eta)^{1/(2m)}$ (including singular outputs and zero capacity), and the centered determinant identity $\Delta(\sum_{j=1}^n a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$ is recovered directly.
   For every $\theta\in\mathbb R$, every $u_1,u_2\in U(m)$ and every $(c_1,c_2)\in\mathcal D_\eta$ (respectively $(b_1,b_2)\in M_m(\mathbb C)_{>0}^2$),
   \[
    \mathcal W_{e^{i\theta}S}(c_1,c_2)=\mathcal W_S(c_1,c_2),\qquad
    \mathcal W_{S^*}(c_2,c_1)=\mathcal W_S(c_1,c_2),\qquad
    \mathcal W_{u_1Su_2^*}(u_1c_1u_1^*,u_2c_2u_2^*)=\mathcal W_S(c_1,c_2),
   \]
   and the exact same three identities hold for $\mathcal W_S\circ\Phi$ in $(b_1,b_2)$.
   In particular, both formulations are invariant under the entire orthogonal group $O(2)$ acting on $(S_1,S_2)$, with the direct real--imaginary swap $S_1+iS_2\mapsto S_2+iS_1=iS^*$ implemented by swapping $(c_1,c_2)\leftrightarrow(c_2,c_1)$ and $(b_1,b_2)\leftrightarrow(b_2,b_1)$.

### 3. Attainment, critical points and symmetric single-equation characterizations of the $m^2$-dimensional minimizer manifold

For every affine semicircular pencil $S$ as above (allowing $n=0$), the following three conditions are equivalent:

- (i) the infimum of $\mathcal W_S$ on $\mathcal D_\eta$ (equivalently, of $\mathcal W_S\circ\Phi$ on $M_m(\mathbb C)_{>0}^2$) is attained;
- (ii) the smooth function $\mathcal W_S$ has a critical point in $\mathcal D_\eta$ (equivalently, $\mathcal W_S\circ\Phi$ has a critical point in $M_m(\mathbb C)_{>0}^2$);
- (iii) $S$ has a bounded everywhere-defined inverse in $M_m(\mathcal M)$.

Moreover, for **every** affine semicircular pencil $S$ (whether invertible or not), the set $\mathcal M_{\min}(S)$ of critical points of $\mathcal W_S$ on $\mathcal D_\eta$ coincides with the set of global minimizers of $\mathcal W_S$ on $\mathcal D_\eta$, and admits the intrinsic single-equation descriptions
\[
 \begin{aligned}
 \mathcal M_{\min}(S)
   &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:c_1^{1/2}h_{c_1,c_2}c_2^{1/2}\in U(m)\Bigr\}\\
   &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:h_{c_1,c_2}\text{ is invertible and }c_1h_{c_1,c_2}c_2=(h_{c_1,c_2}^*)^{-1}\Bigr\}\\
   &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:h_{c_1,c_2}\text{ is invertible and }(h_{c_1,c_2}^*)^{-1}+\rho(h_{c_1,c_2}^*)=a_0\Bigr\},
 \end{aligned}
\]
which are empty if and only if $S$ is not boundedly invertible in $M_m(\mathcal M)$.
Correspondingly, the set $\mathcal N_{\min}(S):=\Phi^{-1}(\mathcal M_{\min}(S))$ of critical points (equivalently, global minimizers) of $\mathcal W_S\circ\Phi$ on $M_m(\mathbb C)_{>0}^2$ satisfies
\[
 \mathcal N_{\min}(S)
   =\Bigl\{(b_1,b_2)\in M_m(\mathbb C)_{>0}^2:Z_{b_1,b_2}\text{ is invertible and }(Z_{b_1,b_2}^*)^{-1}+\rho(Z_{b_1,b_2}^*)=a_0\Bigr\}.
\]

When (i)--(iii) hold:

1. The matrix $Z_*:=E_m((S^*)^{-1})\in M_m(\mathbb C)$ is invertible (with $Z_*^*=E_m(S^{-1})$), every $(c_1,c_2)\in\mathcal M_{\min}(S)$ satisfies $h_{c_1,c_2}=Z_*$, and $\mathcal M_{\min}(S)$ admits the three equivalent symmetric single-equation characterizations in $\mathcal D_\eta$:
   \[
    \begin{aligned}
    \mathcal M_{\min}(S)
      &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:c_1\,E_m((S^*)^{-1})\,c_2=E_m(S^{-1})^{-1}\Bigr\}\\
      &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:c_1^{1/2}\,E_m((S^*)^{-1})\,c_2^{1/2}\in U(m)\Bigr\}\\
      &=\Bigl\{(c_1,c_2)\in\mathcal D_\eta:h_{c_1,c_2}=E_m((S^*)^{-1})\Bigr\}.
    \end{aligned}
   \]
   Equivalently, in $M_m(\mathbb C)_{>0}^2$, writing $c_1(b_1,b_2):=b_1^{-1}\#(1_m+\eta(b_2))$ and $c_2(b_1,b_2):=b_2^{-1}\#(1_m+\eta^*(b_1))$,
   \[
    \begin{aligned}
    \mathcal N_{\min}(S)
      &=\Bigl\{(b_1,b_2)\in M_m(\mathbb C)_{>0}^2:c_1(b_1,b_2)\,E_m((S^*)^{-1})\,c_2(b_1,b_2)=E_m(S^{-1})^{-1}\Bigr\}\\
      &=\Bigl\{(b_1,b_2)\in M_m(\mathbb C)_{>0}^2:c_1(b_1,b_2)^{1/2}\,E_m((S^*)^{-1})\,c_2(b_1,b_2)^{1/2}\in U(m)\Bigr\}\\
      &=\Bigl\{(b_1,b_2)\in M_m(\mathbb C)_{>0}^2:Z_{b_1,b_2}=E_m((S^*)^{-1})\Bigr\}.
    \end{aligned}
   \]
2. Putting $\Psi(x):=\sum_{j=1}^n(a_jZ_*^*)x(a_jZ_*^*)^*$, one also has the graph representation
   \[
    \mathcal M_{\min}(S)=\Bigl\{\bigl(c_1,(Z_*^*c_1Z_*)^{-1}\bigr):c_1\in M_m(\mathbb C)_{>0},\;\bigl\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\bigr\|_{2\to 2}<1\Bigr\}.
   \]
   The set $\mathcal M_{\min}(S)$ is a nonempty real-analytic embedded submanifold of $\mathcal D_\eta$ of real dimension $m^2$, and $\mathcal N_{\min}(S)=\Phi^{-1}(\mathcal M_{\min}(S))\subset M_m(\mathbb C)_{>0}^2$ is a real-analytic embedded submanifold of dimension $m^2$ containing the canonical $S\leftrightarrow S^*$-symmetric pair
   \[
    (b_{1,*},b_{2,*}):=\bigl(E_m((SS^*)^{-1}),\,E_m((S^*S)^{-1})\bigr).
   \]
3. In particular, whenever $S$ is boundedly invertible, the outer minimizer in the two-positive-matrix formula is never unique (including when $m=1$ or $n=0$).

## Proof dependencies and inputs

The proof uses the following fixed inputs, each of which carries an adopted isolated independent review (or checked source unit):

- [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) for the single-matrix determinant formula $\log\Delta(S)=\frac{1}{2m}\inf_{b>0}\mathcal V_S(b)$, real-linear invertibility of $\mathcal T_b$ and the centered reduction $\inf_{b>0}\det(1_m+\eta(b))/\det b=\operatorname{cap}(\eta)$ for arbitrary complex coefficients including $n=0$.
- [Yin_C_F0127_v4](Yin_C_F0127_v4.md#statement) for the attainment and critical-point characterization of bounded invertibility of $S$, together with [its critical-point trace argument](Yin_C_F0127_v4.md#one-step-trace-proof-at-a-critical-point) for invertibility of $Z_*=E_m((S^*)^{-1})$ and the boundary identities $b_*=Z_*^*(1_m+\eta(b_*))Z_*$ and $a_0=Z_*^{-*}+\rho(Z_*^*)$, and [its Fock-space realization](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) for the exact factorization $F_1F_2=\pi_m(S)(Y^*\otimes 1_{\mathcal F})$ and power identities $A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k=\Psi^k(1_m)\otimes 1_{\mathcal F}$, $(A_{\mathrm{cr}}^*)^kA_{\mathrm{cr}}^k=(\Psi^*)^k(1_m)\otimes 1_{\mathcal F}$ (which rely on [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004) for the semicircular noncrossing-pairing moment formula).
- [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement) (Equation (3)) for the upper bound $\log\Delta(S)\le-\frac12+\log\Delta_{2m}(c)+\frac12\operatorname{tr}_{2m}(A(\mathcal C_c+\Theta)^{-1}(A))$ at every $c\in\mathcal B_\Theta$ (including $n=0$ and $\Delta(S)=0$).
- [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) (Equation (6)) for the pointwise objective inequality $\Phi_{\mathrm{HS}}(b_R)\le\Phi_{\mathrm{gen}}(R)$ applied to the selfadjoint $2m\times 2m$ hermitization $\mathscr H$ at block-diagonal $R=\operatorname{diag}(b_1,b_2)>0$ (including $n=0$).

All symmetry assertions, the norm equality $\|\widetilde\Theta\|_{2\to 2}=\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\|_{2\to 2}$, the real-analytic diffeomorphism $\Phi$, the block-diagonal sandwich proof of the two-matrix determinant formula, the elementary geometric-mean identities, the critical-point analysis and all symmetric single-equation characterizations of $\mathcal M_{\min}(S)$ and $\mathcal N_{\min}(S)$ are proved directly below.

## Argument

### Proof of Part 1: phase invariance, dual left-handed formula and chiral asymmetry

For any $\theta\in\mathbb R$, replacing $S$ by $e^{i\theta}S$ replaces $(a_0,a_1,\ldots,a_n)$ by $(e^{i\theta}a_0,e^{i\theta}a_1,\ldots,e^{i\theta}a_n)$.
Then $\eta_{e^{i\theta}S}(b)=\sum_{j=1}^n(e^{i\theta}a_j)b(e^{i\theta}a_j)^*=\eta(b)$ and $\rho_{e^{i\theta}S}(x)=\sum_{j=1}^n(e^{i\theta}a_j)x(e^{i\theta}a_j)=e^{2i\theta}\rho(x)$.
For any $b>0$ and $Y=Z_b(S)$, setting $\widehat Y:=e^{i\theta}Y$ gives $\widehat Y^*=e^{-i\theta}Y^*$ and therefore
\[
 H_b\widehat Y b^{-1}+e^{2i\theta}\rho(\widehat Y^*)
   =e^{i\theta}\bigl(H_bYb^{-1}+\rho(Y^*)\bigr)
   =e^{i\theta}a_0.
\]
By uniqueness of the solution to the real-linear equation of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement), $Z_b(e^{i\theta}S)=e^{i\theta}Z_b(S)$.
Hence $(e^{i\theta}a_0)^*Z_b(e^{i\theta}S)=e^{-i\theta}a_0^*e^{i\theta}Z_b(S)=a_0^*Z_b(S)$ and $\mathcal V_{e^{i\theta}S}(b)=\mathcal V_S(b)$ for every $b>0$.
Taking $\theta=\pi/2$ sends $S=S_1+iS_2$ to $iS=-S_2+iS_1$, proving (1.1).

For (1.2), note that $S^*=a_0^*\otimes 1_{\mathcal M}+\sum_{j=1}^n a_j^*\otimes s_j$ has coefficient maps $\eta_{S^*}(p)=\sum_{j=1}^n a_j^*pa_j=\eta^*(p)$ and $\rho_{S^*}(x)=\sum_{j=1}^n a_j^*xa_j^*=(\rho(x^*))^*$.
For every $p>0$, applying [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) to $S^*$ shows that $W\mapsto(1_m+\eta^*(p))Wp^{-1}+\rho_{S^*}(W^*)$ is invertible as a real-linear map on $M_m(\mathbb C)$.
Taking adjoints of $(1_m+\eta^*(p))Wp^{-1}+\sum_{j=1}^n a_j^*W^*a_j^*=a_0^*$ and putting $Y:=W^*$ yields the equivalent equation
\[
 p^{-1}Y(1_m+\eta^*(p))+\rho(Y^*)=a_0.
\]
Hence $\mathcal T_p^{(L)}$ is invertible as a real-linear map on $M_m(\mathbb C)$ with $\widetilde Z_p=(Z_p(S^*))^*$.
Moreover,
\[
 \frac12\operatorname{Tr}_m\bigl((a_0^*)^*Z_p(S^*)+Z_p(S^*)^*a_0^*\bigr)
   =\frac12\operatorname{Tr}_m\bigl(a_0\widetilde Z_p^*+\widetilde Z_p a_0^*\bigr)
   =\frac12\operatorname{Tr}_m\bigl(a_0^*\widetilde Z_p+\widetilde Z_p^*a_0\bigr),
\]
so $\mathcal V_S^{(L)}(p)=\mathcal V_{S^*}(p)$ identically on $\{p>0\}$.
Since $\Delta(S)=\Delta(S^*)$ in the finite tracial von Neumann algebra $(M_m(\mathcal M),\varphi_m)$ and $S$ is boundedly invertible in $M_m(\mathcal M)$ if and only if $S^*$ is, applying [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) and [Yin_C_F0127_v4](Yin_C_F0127_v4.md#statement) to $S^*$ yields the determinant formula, attainment equivalence, unique minimizer $p_*=E_m(((S^*)^*S^*)^{-1})=E_m((SS^*)^{-1})$ and inner solution $\widetilde Z_{p_*}=(E_m(S^{-1}))^*=E_m((S^*)^{-1})$.

For (1.3), expanding $a_j=\alpha_j+i\beta_j$ ($\alpha_j=\alpha_j^*$, $\beta_j=\beta_j^*$) in $\eta(b)=\sum_{j=1}^n(\alpha_j+i\beta_j)b(\alpha_j-i\beta_j)$ gives
\[
 \eta(b)=\sum_{j=1}^n(\alpha_jb\alpha_j+\beta_jb\beta_j)+i\sum_{j=1}^n(\beta_jb\alpha_j-\alpha_jb\beta_j),
\]
whereas replacing $(\alpha_k,\beta_k)$ by $(\beta_k,\alpha_k)$ ($0\le k\le n$) produces $S_2+iS_1=iS^*$, which flips the sign of $i\sum_{j=1}^n(\beta_jb\alpha_j-\alpha_jb\beta_j)$, replaces $\eta$ by $\eta^*$, and by (1.1)--(1.2) gives $\mathcal V_{iS^*}=\mathcal V_{S^*}=\mathcal V_S^{(L)}$.
When $m=1$, all $1\times 1$ matrices commute, so $\eta=\eta^*$ and $\mathcal T_b=\mathcal T_b^{(L)}$, whence $\mathcal V_S=\mathcal V_S^{(L)}$ is invariant under both $S\mapsto e^{i\theta}S$ and $S\mapsto S^*$, which generate $O(2)$ on $(S_1,S_2)$.
When $m\ge 2$, taking $n=0$ and $a_0=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\oplus 1_{m-2}$ gives distinct minimizers $(a_0^*a_0)^{-1}\ne(a_0a_0^*)^{-1}$ for $\mathcal V_S$ and $\mathcal V_S^{(L)}$, and taking $n=1$, $a_0=0$ and $a_1=E_{12}$ gives $\eta(b)=b_{22}E_{11}\ne b_{11}E_{22}=\eta^*(b)$, so $\mathcal V_S(b)\ne\mathcal V_S^{(L)}(b)$ at $b=\operatorname{diag}(1,2,1,\ldots,1)$.
Finally, if a map $S\mapsto b(S)\in M_m(\mathbb C)_{>0}$ on boundedly invertible pencils satisfies $b(u_1Su_2^*)=u_2b(S)u_2^*$ for all $u_1,u_2\in U(m)$ and $b(S^*)=b(S)$, then for every boundedly invertible $S$ and every $u_1,u_2\in U(m)$,
\[
 u_1b(S)u_1^*
   =u_1b(S^*)u_1^*
   =b(u_2S^*u_1^*)
   =b\bigl((u_1Su_2^*)^*\bigr)
   =b(u_1Su_2^*)
   =u_2b(S)u_2^*.
\]
Taking $u_2=1_m$ shows that $b(S)$ commutes with every $u_1\in U(m)$, so $b(S)$ is a positive scalar multiple of $1_m$.

### Proof of Part 2: norm characterization of $\mathcal D_\eta$, diffeomorphism $\Phi$, block-diagonal sandwich proof and full symmetry

Fix $c_1,c_2>0$ in $M_m(\mathbb C)$, set $c:=\operatorname{diag}(c_1,c_2)$, $\widetilde a_j:=c_1^{-1/2}a_jc_2^{-1/2}$, $\widetilde\eta(x):=\sum_{j=1}^n\widetilde a_jx\widetilde a_j^*=\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}(x)$, $\widetilde\rho_0(x):=\sum_{j=1}^n\widetilde a_jx\widetilde a_j$ and $\widetilde B_j:=\left(\begin{smallmatrix}0&\widetilde a_j\\\widetilde a_j^*&0\end{smallmatrix}\right)$.
Then $\widetilde\Theta(X):=\mathcal C_{c^{-1/2}}\Theta\mathcal C_{c^{-1/2}}(X)=\sum_{j=1}^n\widetilde B_jX\widetilde B_j$ is completely positive, adjoint-preserving and Hilbert--Schmidt selfadjoint on $M_{2m}(\mathbb C)$.
The orthogonal decomposition $M_{2m}(\mathbb C)=\mathcal H_{\mathrm{diag}}\oplus\mathcal H_{\mathrm{off}}$ into block-diagonal matrices $\operatorname{diag}(X_1,X_2)$ and block-off-diagonal matrices $\left(\begin{smallmatrix}0&Y\\Z&0\end{smallmatrix}\right)$ reduces $\widetilde\Theta$.

On $\mathcal H_{\mathrm{diag}}\cong M_m(\mathbb C)\oplus M_m(\mathbb C)$, the restriction $\widetilde\Theta|_{\mathcal H_{\mathrm{diag}}}$ has the selfadjoint block matrix $\left(\begin{smallmatrix}0&\widetilde\eta\\\widetilde\eta^*&0\end{smallmatrix}\right)$, whose spectrum is symmetric around $0$ and whose largest eigenvalue and operator norm both equal $\|\widetilde\eta\|_{2\to 2}$.
In particular, $\|\widetilde\Theta\|_{2\to 2}\ge\|\widetilde\eta\|_{2\to 2}$.

On $\mathcal H_{\mathrm{off}}$, consider first any Hermitian element $X=\left(\begin{smallmatrix}0&W\\W^*&0\end{smallmatrix}\right)\in\mathcal H_{\mathrm{off}}$, and write $X=X_+-X_-$ with $X_\pm\ge 0$ and $|X|=X_++X_-$.
Since $\widetilde\Theta$ is a positive linear map, $\widetilde\Theta(X_\pm)\ge 0$, so all four pairings $\langle X_\pm,\widetilde\Theta(X_\pm)\rangle$ and $\langle X_\pm,\widetilde\Theta(X_\mp)\rangle$ are nonnegative; hence $|\langle X,\widetilde\Theta(X)\rangle|\le\langle |X|,\widetilde\Theta(|X|)\rangle$.
Because $X^2=\operatorname{diag}(WW^*,W^*W)$, we have $|X|=\operatorname{diag}((WW^*)^{1/2},(W^*W)^{1/2})\in\mathcal H_{\mathrm{diag}}$ and
\[
 \begin{aligned}
 \langle |X|,\widetilde\Theta(|X|)\rangle
   &=2\operatorname{Tr}_m\bigl((WW^*)^{1/2}\widetilde\eta((W^*W)^{1/2})\bigr)\\
   &\le 2\|\widetilde\eta\|_{2\to 2}\|(WW^*)^{1/2}\|_{\mathrm{HS}}\|(W^*W)^{1/2}\|_{\mathrm{HS}}\\
   &=2\|\widetilde\eta\|_{2\to 2}\|W\|_{\mathrm{HS}}^2
    =\|\widetilde\eta\|_{2\to 2}\|X\|_{\mathrm{HS}}^2.
 \end{aligned}
\]
For arbitrary $X\in\mathcal H_{\mathrm{off}}$, writing $X=H_1+iH_2$ with Hermitian $H_1=\frac12(X+X^*)\in\mathcal H_{\mathrm{off}}$ and $H_2=\frac{1}{2i}(X-X^*)\in\mathcal H_{\mathrm{off}}$ and using $\langle H_1,\widetilde\Theta(H_2)\rangle=\operatorname{Tr}_{2m}(H_1\widetilde\Theta(H_2))\in\mathbb R$ (since $\widetilde\Theta$ is adjoint-preserving and selfadjoint) yields $\langle H_1,\widetilde\Theta(H_2)\rangle=\langle H_2,\widetilde\Theta(H_1)\rangle$ and
\[
 \bigl|\langle X,\widetilde\Theta(X)\rangle\bigr|
   =\bigl|\langle H_1,\widetilde\Theta(H_1)\rangle+\langle H_2,\widetilde\Theta(H_2)\rangle\bigr|
   \le\|\widetilde\eta\|_{2\to 2}\bigl(\|H_1\|_{\mathrm{HS}}^2+\|H_2\|_{\mathrm{HS}}^2\bigr)
   =\|\widetilde\eta\|_{2\to 2}\|X\|_{\mathrm{HS}}^2.
\]
Selfadjointness of $\widetilde\Theta|_{\mathcal H_{\mathrm{off}}}$ therefore gives $\|\widetilde\Theta|_{\mathcal H_{\mathrm{off}}}\|_{2\to 2}\le\|\widetilde\eta\|_{2\to 2}$, and hence
\[
 \|\widetilde\Theta\|_{2\to 2}=\|\widetilde\eta\|_{2\to 2}=\bigl\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr\|_{2\to 2}.
 \tag{1}
\]
Because the spectrum of $\widetilde\Theta|_{\mathcal H_{\mathrm{diag}}}$ is symmetric around $0$, $\lambda_{\max}(\widetilde\Theta)=\|\widetilde\Theta\|_{2\to 2}=\|\widetilde\eta\|_{2\to 2}$ (including when $n=0$, where both sides vanish).
Thus $\operatorname{diag}(c_1,c_2)\in\mathcal B_\Theta\iff\operatorname{id}_{M_{2m}(\mathbb C)}-\widetilde\Theta\succ 0\iff\lambda_{\max}(\widetilde\Theta)<1\iff(c_1,c_2)\in\mathcal D_\eta$, proving (2.1).

For (2.2), consider the linear operator $\mathcal M(c_1,c_2)(x_1,x_2):=(c_1x_1c_1-\eta(x_2),\,c_2x_2c_2-\eta^*(x_1))$ on $M_m(\mathbb C)\oplus M_m(\mathbb C)$.
On the open set $\mathcal D_\eta$, conjugating $\mathcal M(c_1,c_2)$ by $\operatorname{diag}(\mathcal C_{c_1}^{-1/2},\mathcal C_{c_2}^{-1/2})$ gives $\operatorname{id}-\widetilde\Theta|_{\mathcal H_{\mathrm{diag}}}$, which is invertible by (1) with convergent Neumann series $\sum_{k=0}^\infty(\widetilde\Theta|_{\mathcal H_{\mathrm{diag}}})^k$.
Hence $\Psi_{\mathrm{inv}}(c_1,c_2):=\mathcal M(c_1,c_2)^{-1}(1_m,1_m)$ is real-analytic on $\mathcal D_\eta$; its zeroth Neumann term is $(c_1^{-2},c_2^{-2})$ and every higher term is positive semidefinite because $\widetilde\eta$ and $\widetilde\eta^*$ are positive maps, so $\Psi_{\mathrm{inv}}(c_1,c_2)=(b_1,b_2)\in M_m(\mathbb C)_{>0}^2$.
Conversely, on $M_m(\mathbb C)_{>0}^2$, matrix inversion and the positive definite square root are real-analytic, so $\Phi(b_1,b_2)=(c_1,c_2)$ with $c_1=b_1^{-1}\#(1_m+\eta(b_2))$ and $c_2=b_2^{-1}\#(1_m+\eta^*(b_1))$ is real-analytic and satisfies $c_1b_1c_1-\eta(b_2)=1_m$ and $c_2b_2c_2-\eta^*(b_1)=1_m$.
Setting $W:=\operatorname{diag}(c_1^{1/2}b_1c_1^{1/2},c_2^{1/2}b_2c_2^{1/2})>0$ yields $W-\widetilde\Theta(W)=\operatorname{diag}(c_1^{-1},c_2^{-1})>0$, so the positive map $\Lambda(X):=W^{-1/2}\widetilde\Theta(W^{1/2}XW^{1/2})W^{-1/2}$ satisfies $0\le\Lambda(1_{2m})\le\alpha 1_{2m}$ for some $\alpha\in[0,1)$.
By positivity and induction, $0\le\Lambda^k(1_{2m})\le\alpha^k 1_{2m}\to 0$ as $k\to\infty$, which forces the spectral radius $r(\widetilde\Theta)=r(\Lambda)\le\alpha<1$; since $\widetilde\Theta$ is selfadjoint, $\|\widetilde\Theta\|_{2\to 2}=r(\widetilde\Theta)<1$, so $\Phi(b_1,b_2)\in\mathcal D_\eta$ by (1).
Uniqueness of the linear solution and positive square roots gives $\Psi_{\mathrm{inv}}\circ\Phi=\operatorname{id}$ and $\Phi\circ\Psi_{\mathrm{inv}}=\operatorname{id}$, proving that $\Phi:M_m(\mathbb C)_{>0}^2\to\mathcal D_\eta$ is a real-analytic diffeomorphism with inverse $\Psi_{\mathrm{inv}}$.

For (2.3), fix $(c_1,c_2)\in\mathcal D_\eta$ and let $Y\in M_m(\mathbb C)$.
By trace cyclicity, $\langle X,c_1Yc_2\rangle_{\mathbb R}=\langle c_1Xc_2,Y\rangle_{\mathbb R}$ and $\langle X,\rho(Y^*)\rangle_{\mathbb R}=\langle Y,\rho(X^*)\rangle_{\mathbb R}$, so $\mathcal S_{c_1,c_2}$ is selfadjoint for $\langle\cdot,\cdot\rangle_{\mathbb R}$.
Setting $W:=c_1^{1/2}Yc_2^{1/2}$ and $X:=\left(\begin{smallmatrix}0&W\\W^*&0\end{smallmatrix}\right)\in\mathcal H_{\mathrm{off}}$ gives $\operatorname{Tr}_m(Y^*c_1Yc_2)=\|W\|_{\mathrm{HS}}^2=\frac12\|X\|_{\mathrm{HS}}^2$ and $\operatorname{Re}\operatorname{Tr}_m(Y^*\rho(Y^*))=\operatorname{Re}\operatorname{Tr}_m(W^*\widetilde\rho_0(W^*))=\frac12\langle X,\widetilde\Theta(X)\rangle$.
By (1),
\[
 \langle Y,\mathcal S_{c_1,c_2}(Y)\rangle_{\mathbb R}
   =\frac12\langle X,(\operatorname{id}+\widetilde\Theta)(X)\rangle
   \ge\bigl(1-\|\widetilde\eta\|_{2\to 2}\bigr)\|W\|_{\mathrm{HS}}^2>0
 \qquad (Y\ne 0).
\]
Hence $\mathcal S_{c_1,c_2}$ is strictly positive definite and invertible as a real-linear map on $M_m(\mathbb C)$, and completing the square in $\langle\cdot,\cdot\rangle_{\mathbb R}$ yields the unique inner maximum
\[
 \frac12\operatorname{Tr}_m\bigl(a_0^*h_{c_1,c_2}+h_{c_1,c_2}^*a_0\bigr)
   =\operatorname{Re}\operatorname{Tr}_m(a_0^*h_{c_1,c_2})
   =\max_{Y\in M_m(\mathbb C)}\Bigl\{2\operatorname{Re}\operatorname{Tr}_m(a_0^*Y)-\operatorname{Tr}_m(Y^*c_1Yc_2)-\operatorname{Re}\operatorname{Tr}_m\bigl(Y^*\rho(Y^*)\bigr)\Bigr\},
 \tag{2}
\]
attained uniquely at $Y=h_{c_1,c_2}$.
Taking determinants in $c_1b_1c_1=1_m+\eta(b_2)$ and $c_2b_2c_2=1_m+\eta^*(b_1)$ gives
\[
 (\det c_1)^2(\det c_2)^2=\frac{\det(1_m+\eta^*(b_1))}{\det b_1}\cdot\frac{\det(1_m+\eta(b_2))}{\det b_2},
 \tag{3}
\]
matching the determinant prefactors in $(c_1,c_2)$ and $(b_1,b_2)$.

To prove the determinant identity for all $n\ge 0$ directly from independently reviewed results, apply the selfadjoint hermitization $\mathscr H:=\left(\begin{smallmatrix}0&S\\S^*&0\end{smallmatrix}\right)=A+\sum_{j=1}^n B_j\otimes s_j$ (with $A:=\left(\begin{smallmatrix}0&a_0\\a_0^*&0\end{smallmatrix}\right)$ and $B_j:=\left(\begin{smallmatrix}0&a_j\\a_j^*&0\end{smallmatrix}\right)$) at any block-diagonal trial $B:=\operatorname{diag}(b_1,b_2)\in M_{2m}(\mathbb C)_{>0}$.
Its covariance map is $\Theta$, so $H_B^{\mathscr H}:=1_{2m}+\Theta(B)=\operatorname{diag}(1_m+\eta(b_2),1_m+\eta^*(b_1))$ and its balanced coordinate in [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) Equation (1) is precisely
\[
 c_B:=B^{-1}\# H_B^{\mathscr H}=\operatorname{diag}(c_1,c_2)\in\mathcal B_\Theta,
 \qquad (c_1,c_2)=\Phi(b_1,b_2)\in\mathcal D_\eta.
\]
Because $\mathcal C_{c_B}+\Theta$ preserves $\mathcal H_{\mathrm{off}}$ and maps $H:=\left(\begin{smallmatrix}0&h_{c_1,c_2}\\h_{c_1,c_2}^*&0\end{smallmatrix}\right)$ to $A$, we have $\operatorname{Tr}_{2m}(AH)=2\operatorname{Re}\operatorname{Tr}_m(a_0^*h_{c_1,c_2})$, and hence the strict Hilbert--Schmidt objective of [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement) Equation (3) and [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) Equation (5) at $c_B$ equals
\[
 \Phi_{\mathrm{HS}}^{\mathscr H}(c_B)
   =-\frac12+\frac1{2m}\log\det c_B+\frac1{4m}\operatorname{Tr}_{2m}(AH)
   =\frac1{2m}\mathcal W_S\bigl(\Phi(b_1,b_2)\bigr).
\]
On the other hand, in the unrestricted single-matrix objective $\Phi_{\mathrm{gen}}^{\mathscr H}(B)$ of [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) Equation (5) (of matrix size $d=2m$), the inner equation $H_B^{\mathscr H}XB^{-1}+\Theta(X^*)=A$ decouples on $\mathcal H_{\mathrm{off}}$ into $(1_m+\eta(b_2))X_{12}b_2^{-1}+\rho(X_{12}^*)=a_0$ and $(1_m+\eta^*(b_1))X_{21}b_1^{-1}+\widetilde\rho(X_{21}^*)=a_0^*$, giving the unique solution $Z_B^{\mathscr H}=\left(\begin{smallmatrix}0&Z_{b_2}(S)\\Z_{b_1}(S^*)&0\end{smallmatrix}\right)$ and $\operatorname{Re}\operatorname{Tr}_{2m}(AZ_B^{\mathscr H})=\operatorname{Re}\operatorname{Tr}_m(a_0Z_{b_1}(S^*))+\operatorname{Re}\operatorname{Tr}_m(a_0^*Z_{b_2}(S))$.
Combining this with $\log\det H_B^{\mathscr H}-\log\det B-2m=(\log\det(1_m+\eta^*(b_1))-\log\det b_1-m)+(\log\det(1_m+\eta(b_2))-\log\det b_2-m)$ yields
\[
 \Phi_{\mathrm{gen}}^{\mathscr H}\bigl(\operatorname{diag}(b_1,b_2)\bigr)
   =\frac1{4m}\bigl(\mathcal V_{S^*}(b_1)+\mathcal V_S(b_2)\bigr).
\]
Applying the lower bound of [Yin_C_F0124_v2](Yin_C_F0124_v2.md#statement) Equation (3) on the left and [Yin_C_F0182_v2](Yin_C_F0182_v2.md#statement) Equation (6) on the right gives, for every $b_1,b_2>0$,
\[
 \log\Delta(S)
   \le\frac1{2m}\mathcal W_S\bigl(\Phi(b_1,b_2)\bigr)
   =\Phi_{\mathrm{HS}}^{\mathscr H}(c_B)
   \le\Phi_{\mathrm{gen}}^{\mathscr H}\bigl(\operatorname{diag}(b_1,b_2)\bigr)
   =\frac1{4m}\bigl(\mathcal V_{S^*}(b_1)+\mathcal V_S(b_2)\bigr).
 \tag{4}
\]
Taking the infimum over $b_1,b_2>0$ and using [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) together with Part (1.2) ($\inf_{b_1>0}\mathcal V_{S^*}(b_1)=\inf_{b_2>0}\mathcal V_S(b_2)=2m\log\Delta(S)$, including $-\infty$) squeezes the middle infimum to $\log\Delta(S)$.
Since $\Phi$ is a bijection onto $\mathcal D_\eta$, this proves both logarithmic identities and, upon exponentiating with (3), both determinant identities for all $n\ge 0$.

When $a_0=0$, uniqueness of the zero solution of $\mathcal S_{c_1,c_2}(Y)=0$ gives $h_{c_1,c_2}=0$ and $Z_{b_1,b_2}=0$ identically.
In the $(b_1,b_2)$ formula, the two positive ratios $\det(1_m+\eta^*(b_1))/\det b_1$ and $\det(1_m+\eta(b_2))/\det b_2$ depend on independent variables $b_1,b_2>0$, so the infimum of their product equals the product of their infima, namely $\operatorname{cap}(\eta^*)\operatorname{cap}(\eta)$ by [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) Equation (C) (including singular outputs and zero capacity).
Moreover, applying [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) and Part (1.2) at $a_0=0$ gives $e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}=\Delta(S)=\Delta(S^*)=e^{-1/2}\operatorname{cap}(\eta^*)^{1/(2m)}$, so $\operatorname{cap}(\eta^*)=\operatorname{cap}(\eta)$ and the formula reduces directly to $\Delta(\sum_{j=1}^n a_j\otimes s_j)=e^{-1/2}\operatorname{cap}(\eta)^{1/(2m)}$.

To verify the three symmetries, let $\theta\in\mathbb R$ and $u_1,u_2\in U(m)$.
First, replacing $S$ by $e^{i\theta}S$ preserves $\eta$ and $\mathcal D_\eta$, multiplies $\rho$ by $e^{2i\theta}$, and sends $h_{c_1,c_2}$ to $e^{i\theta}h_{c_1,c_2}$, so $(e^{i\theta}a_0)^*(e^{i\theta}h_{c_1,c_2})=a_0^*h_{c_1,c_2}$ and $\mathcal W_{e^{i\theta}S}(c_1,c_2)=\mathcal W_S(c_1,c_2)$.
Second, replacing $S$ by $S^*$ replaces $\eta$ by $\eta^*$; since $(\mathcal C_{c_2}^{-1/2}\eta^*\mathcal C_{c_1}^{-1/2})^*=\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}$, we have $(c_2,c_1)\in\mathcal D_{\eta^*}\iff(c_1,c_2)\in\mathcal D_\eta$, and taking adjoints of $c_2Wc_1+\sum_{j=1}^n a_j^*W^*a_j^*=a_0^*$ yields $h_{c_2,c_1}(S^*)=(h_{c_1,c_2}(S))^*$, whence $\mathcal W_{S^*}(c_2,c_1)=\mathcal W_S(c_1,c_2)$.
Third, replacing $S$ by $\widetilde S:=u_1Su_2^*$ replaces $a_k$ by $u_1a_ku_2^*$ ($0\le k\le n$), so $\eta_{\widetilde S}(x)=u_1\eta(u_2^*xu_2)u_1^*$, $\rho_{\widetilde S}(x)=u_1\rho(u_2^*xu_1)u_2^*$ and
\[
 \mathcal C_{u_1c_1u_1^*}^{-1/2}\eta_{\widetilde S}\mathcal C_{u_2c_2u_2^*}^{-1/2}(x)
   =u_1\bigl(\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}(u_2^*xu_2)\bigr)u_1^*,
\]
preserving the Hilbert--Schmidt norm and giving $h_{u_1c_1u_1^*,u_2c_2u_2^*}(\widetilde S)=u_1h_{c_1,c_2}(S)u_2^*$, whence $\mathcal W_{u_1Su_2^*}(u_1c_1u_1^*,u_2c_2u_2^*)=\mathcal W_S(c_1,c_2)$.
The same identities hold for $\mathcal W_S\circ\Phi$ in $(b_1,b_2)$ because uniqueness of positive geometric means gives $\Phi_{e^{i\theta}S}(b_1,b_2)=\Phi_S(b_1,b_2)$, $\Phi_{S^*}(b_2,b_1)=(c_2,c_1)$ where $(c_1,c_2)=\Phi_S(b_1,b_2)$, and $\Phi_{u_1Su_2^*}(u_1b_1u_1^*,u_2b_2u_2^*)=(u_1c_1u_1^*,u_2c_2u_2^*)$.
Finally, $S\mapsto e^{i\theta}S$ and $S\mapsto S^*$ generate the full orthogonal group $O(2)$ on $(S_1,S_2)$, with $S_2+iS_1=iS^*$ corresponding to $(c_1,c_2)\leftrightarrow(c_2,c_1)$ and $(b_1,b_2)\leftrightarrow(b_2,b_1)$.

### Proof of Part 3: attainment, critical points and symmetric single-equation characterizations

Because $\Phi:M_m(\mathbb C)_{>0}^2\to\mathcal D_\eta$ is a real-analytic diffeomorphism, attainment and critical points of $\mathcal W_S\circ\Phi$ on $M_m(\mathbb C)_{>0}^2$ correspond bijectively via $\Phi$ to those of $\mathcal W_S$ on $\mathcal D_\eta$.
Since $\mathcal D_\eta$ is open in $M_m(\mathbb C)_{\mathrm{sa}}^2$ and $\mathcal W_S$ is smooth on $\mathcal D_\eta$, the implication $\text{(i)}\Rightarrow\text{(ii)}$ is immediate.

#### Critical-point equations, intrinsic descriptions and $\text{(ii)}\Rightarrow\text{(iii)}$

For any $(c_1,c_2)\in\mathcal D_\eta$, put $Y:=h_{c_1,c_2}=\mathcal S_{c_1,c_2}^{-1}(a_0)$.
Because the inner first variation in (2) vanishes at the unique maximizer $Y$, differentiating $\mathcal W_S$ in arbitrary Hermitian directions $(\delta c_1,\delta c_2)$ at fixed $Y$ yields
\[
 D\mathcal W_S(c_1,c_2)[\delta c_1,\delta c_2]
   =\operatorname{Tr}_m\bigl((c_1^{-1}-Yc_2Y^*)\delta c_1\bigr)
     +\operatorname{Tr}_m\bigl((c_2^{-1}-Y^*c_1Y)\delta c_2\bigr).
\]
Thus $(c_1,c_2)$ is a critical point of $\mathcal W_S$ if and only if
\[
 c_1^{-1}=Yc_2Y^*,\qquad c_2^{-1}=Y^*c_1Y.
 \tag{5}
\]
Set $U:=c_1^{1/2}Yc_2^{1/2}$.
Then $c_1^{-1}=Yc_2Y^*\iff UU^*=1_m$, and $c_2^{-1}=Y^*c_1Y\iff U^*U=1_m$; because $U\in M_m(\mathbb C)$ is square, these two conditions are equivalent to each other and to $U\in U(m)$.
Moreover, $U\in U(m)\iff U$ is invertible with $U^*=U^{-1}\iff Y$ is invertible with $c_2^{1/2}Y^*c_1^{1/2}=c_2^{-1/2}Y^{-1}c_1^{-1/2}\iff Y$ is invertible with $c_1Yc_2=Y^{-*}$ (equivalently $c_2=(Y^*c_1Y)^{-1}$).
Since $Y=h_{c_1,c_2}$ always satisfies $c_1Yc_2+\rho(Y^*)=a_0$, the condition that $Y$ is invertible with $c_1Yc_2=Y^{-*}$ is also equivalent to $Y$ being invertible with $Y^{-*}+\rho(Y^*)=a_0$.
This establishes all three intrinsic characterizations of the critical-point set $\mathcal M_{\min}(S)$ on $\mathcal D_\eta$, as well as the corresponding intrinsic characterization of $\mathcal N_{\min}(S)=\Phi^{-1}(\mathcal M_{\min}(S))$ on $M_m(\mathbb C)_{>0}^2$ via $Z_{b_1,b_2}=h_{\Phi(b_1,b_2)}$.

Now suppose $(c_1,c_2)\in\mathcal M_{\min}(S)$, so $U=c_1^{1/2}Yc_2^{1/2}\in U(m)$, $Y$ is invertible, $c_2=(Y^*c_1Y)^{-1}$, and
\[
 a_0=Y^{-*}+\rho(Y^*),\qquad\text{equivalently}\qquad a_0Y^*=1_m+\sum_{j=1}^n x_j^2,
 \tag{6}
\]
where $x_j:=a_jY^*$ ($1\le j\le n$).
When $n=0$, equation (6) gives $a_0=Y^{-*}$, so $S=Y^{-*}\otimes 1_{\mathcal M}$ is immediately invertible in $M_m(\mathcal M)$ with $Z_*=E_m((S^*)^{-1})=Y$, $c_2=(Z_*^*c_1Z_*)^{-1}$ and $\Psi=0$.
Assume now $n\ge 1$, and put $\Psi_Y(x):=\sum_{j=1}^n x_jxx_j^*$ with adjoint $\Psi_Y^*(x)=\sum_{j=1}^n x_j^*xx_j$.
Using $Y^*=c_2^{-1/2}U^*c_1^{-1/2}$, direct computation gives for every $x\in M_m(\mathbb C)$:
\[
 \mathcal C_{c_1}^{-1/2}\Psi_Y\mathcal C_{c_1}^{1/2}(x)
   =c_1^{-1/2}\left(\sum_{j=1}^n a_jc_2^{-1/2}U^*xUc_2^{-1/2}a_j^*\right)c_1^{-1/2}
   =\bigl(\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr)(U^*xU).
 \tag{7}
\]
Since $x\mapsto U^*xU$ is unitary on $(M_m(\mathbb C),\|\cdot\|_{\mathrm{HS}})$, setting $\Gamma:=\mathcal C_{c_1}^{-1/2}\Psi_Y\mathcal C_{c_1}^{1/2}$ and $\theta:=\|\Gamma\|_{2\to 2}$ yields
\[
 \theta=\bigl\|\mathcal C_{c_1}^{-1/2}\Psi_Y\mathcal C_{c_1}^{1/2}\bigr\|_{2\to 2}
   =\bigl\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\bigr\|_{2\to 2}<1.
 \tag{8}
\]
For every $k\ge 0$ (with $0^0:=1$ when $\theta=0$), writing $\Psi_Y^k(1_m)=c_1^{1/2}\Gamma^k(c_1^{-1})c_1^{1/2}$ and using $\|AB\|_{\mathrm{HS}}\le\|A\|\|B\|_{\mathrm{HS}}$ gives
\[
 \|\Psi_Y^k(1_m)\|\le\|\Psi_Y^k(1_m)\|_{\mathrm{HS}}\le\|c_1\|\,\|c_1^{-1}\|_{\mathrm{HS}}\,\theta^k,
\]
and positivity of $\Psi_Y^*$ with trace duality gives
\[
 \|(\Psi_Y^*)^k(1_m)\|\le\operatorname{Tr}_m\bigl((\Psi_Y^*)^k(1_m)\bigr)=\operatorname{Tr}_m\bigl(\Psi_Y^k(1_m)\bigr)\le\sqrt m\,\|c_1\|\,\|c_1^{-1}\|_{\mathrm{HS}}\,\theta^k.
\]
Invoking the faithful normal $*$-isomorphism $\pi:\mathcal N:=W^*(s_1,\ldots,s_n)\xrightarrow{\sim}\mathcal N_{\mathcal F}\subseteq B(\mathcal F(\mathbb C^n))$ onto the full Fock space realization $s_j^{\mathcal F}=\ell_j+\ell_j^*$ with $\tau(x)=\langle\Omega,\pi(x)\Omega\rangle$ from [Yin_C_F0127_v4](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) (via [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004)), and putting $\pi_m:=\operatorname{id}_{M_m(\mathbb C)}\otimes\pi$, $A_{\mathrm{ann}}:=\sum_{j=1}^n x_j\otimes\ell_j^*$, $A_{\mathrm{cr}}:=\sum_{j=1}^n x_j\otimes\ell_j$, $F_1:=1_m\otimes 1_{\mathcal F}+A_{\mathrm{ann}}$ and $F_2:=1_m\otimes 1_{\mathcal F}+A_{\mathrm{cr}}$, equation (6) yields $F_1F_2=\pi_m(S)(Y^*\otimes 1_{\mathcal F})$, and [Yin_C_F0127_v4](Yin_C_F0127_v4.md#fock-space-realization-and-direct-power-decay-inversion) Equation (12) gives $A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k=\Psi_Y^k(1_m)\otimes 1_{\mathcal F}$ and $(A_{\mathrm{cr}}^*)^kA_{\mathrm{cr}}^k=(\Psi_Y^*)^k(1_m)\otimes 1_{\mathcal F}$.
The $C^*$-norm identity and the bounds above yield $\|A_{\mathrm{ann}}^k\|\le C_0\theta^{k/2}$ and $\|A_{\mathrm{cr}}^k\|\le C_1\theta^{k/2}$ with $C_0:=\|c_1\|^{1/2}\|c_1^{-1}\|_{\mathrm{HS}}^{1/2}$, $C_1:=m^{1/4}C_0$ and $\theta^{1/2}<1$, so $F_1^{-1}=\sum_{k=0}^\infty(-1)^kA_{\mathrm{ann}}^k$ and $F_2^{-1}=\sum_{k=0}^\infty(-1)^kA_{\mathrm{cr}}^k$ converge absolutely in operator norm.
Hence $\pi_m(S)$ is invertible in $B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))$ with $\pi_m(S)^{-1}=(Y^*\otimes 1_{\mathcal F})F_2^{-1}F_1^{-1}$, inverse-closedness of $M_m(\mathcal N_{\mathcal F})$ yields $S^{-1}\in M_m(\mathcal N)\subseteq M_m(\mathcal M)$ (proving $\text{(ii)}\Rightarrow\text{(iii)}$), and vacuum evaluation $\langle u,E_m(S^{-1})v\rangle=\langle u\otimes\Omega,(Y^*\otimes 1_{\mathcal F})F_2^{-1}(v\otimes\Omega)\rangle=\langle u,Y^*v\rangle$ identifies $Y=E_m((S^*)^{-1})=Z_*$.

#### Converse $\text{(iii)}\Rightarrow\text{(i)}$, symmetric single-equation equivalences and manifold structure

Assume now that $S$ has a bounded inverse in $M_m(\mathcal M)$.
Applying [Yin_C_F0127_v4](Yin_C_F0127_v4.md#one-step-trace-proof-at-a-critical-point) (Equation (6)) to $S$ and $S^*$ shows that $Z_*:=E_m((S^*)^{-1})$ is invertible, $b_{2,*}:=E_m((S^*S)^{-1})>0$ and $b_{1,*}:=E_m((SS^*)^{-1})>0$ satisfy
\[
 b_{2,*}=Z_*^*\bigl(1_m+\eta(b_{2,*})\bigr)Z_*,\qquad
 b_{1,*}=Z_*\bigl(1_m+\eta^*(b_{1,*})\bigr)Z_*^*,\qquad
 a_0=Z_*^{-*}+\rho(Z_*^*),
 \tag{9}
\]
and $\mathcal V_S(b_{2,*})=2m\log\Delta(S)$.

For any $(c_1,c_2)\in\mathcal D_\eta$, we verify the equivalence of the four characterizations in (3.1)--(3.2):

- $c_1Z_*c_2=Z_*^{-*}\iff c_2=(Z_*^*c_1Z_*)^{-1}\iff c_1^{1/2}Z_*c_2^{1/2}\in U(m)$, by the equivalence proved above for $U=c_1^{1/2}Z_*c_2^{1/2}$.
- Because $\mathcal S_{c_1,c_2}(Y)=c_1Yc_2+\rho(Y^*)$ is bijective on $M_m(\mathbb C)$ and $a_0=Z_*^{-*}+\rho(Z_*^*)$ by (9), one has
  \[
   h_{c_1,c_2}=Z_*
   \quad\Longleftrightarrow\quad
   c_1Z_*c_2+\rho(Z_*^*)=Z_*^{-*}+\rho(Z_*^*)
   \quad\Longleftrightarrow\quad
   c_1Z_*c_2=Z_*^{-*}.
  \]
- If $(c_1,c_2)\in\mathcal D_\eta$ satisfies $c_1Z_*c_2=Z_*^{-*}$, then $h_{c_1,c_2}=Z_*$, so $c_1^{1/2}h_{c_1,c_2}c_2^{1/2}\in U(m)$ and $(c_1,c_2)\in\mathcal M_{\min}(S)$; conversely, if $(c_1,c_2)\in\mathcal M_{\min}(S)$, we already proved $h_{c_1,c_2}=Z_*$ and $c_1Z_*c_2=Z_*^{-*}$.
- Finally, for any $c_1>0$ with $c_2:=(Z_*^*c_1Z_*)^{-1}$, equation (7) with $Y=Z_*$ gives $\|\mathcal C_{c_1}^{-1/2}\eta\mathcal C_{c_2}^{-1/2}\|_{2\to 2}=\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}$, so $(c_1,c_2)\in\mathcal D_\eta\iff\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1$.

At every $(c_1,c_2)\in\mathcal M_{\min}(S)$, we have $h_{c_1,c_2}=Z_*$ and $\det c_1\det c_2=\det c_1\det((Z_*^*c_1Z_*)^{-1})=|\det Z_*|^{-2}=\det(1_m+\eta(b_{2,*}))/\det b_{2,*}$ by (9), whence
\[
 \mathcal W_S(c_1,c_2)
   =-\log|\det Z_*|^2-m+\frac12\operatorname{Tr}_m(a_0^*Z_*+Z_*^*a_0)
   =\mathcal V_S(b_{2,*})
   =2m\log\Delta(S).
\]
Thus every critical point of $\mathcal W_S$ on $\mathcal D_\eta$ is a global minimizer, and pulling back along the real-analytic diffeomorphism $\Phi$ gives all three corresponding characterizations of $\mathcal N_{\min}(S)=\Phi^{-1}(\mathcal M_{\min}(S))$.

To show $(b_{1,*},b_{2,*})\in\mathcal N_{\min}(S)$ (which simultaneously establishes $\text{(iii)}\Rightarrow\text{(i)}$ and nonemptiness of $\mathcal M_{\min}(S)$), recall three elementary properties of the matrix geometric mean $A\# B$ (the unique $C>0$ solving $CA^{-1}C=B$): for all $A,B>0$ and invertible $G\in M_m(\mathbb C)$, uniqueness gives $(GAG^*)\#(GBG^*)=G(A\# B)G^*$ (test $GCG^*$), $(A\# B)^{-1}=A^{-1}\# B^{-1}$ (invert $CA^{-1}C=B$), and $A\# B=B\# A$ (multiply $C^{-1}AC^{-1}=B^{-1}$ on both sides by $C$ to get $CB^{-1}C=A$).
Applying these three identities together with (9) to $(c_{1,*},c_{2,*}):=\Phi(b_{1,*},b_{2,*})\in\mathcal D_\eta$ gives directly
\[
 \begin{aligned}
 (Z_*^*c_{1,*}Z_*)^{-1}
   &=\Bigl(Z_*^*\bigl(b_{1,*}^{-1}\#(1_m+\eta(b_{2,*}))\bigr)Z_*\Bigr)^{-1}
    =\Bigl(\bigl(Z_*^*b_{1,*}^{-1}Z_*\bigr)\#\bigl(Z_*^*(1_m+\eta(b_{2,*}))Z_*\bigr)\Bigr)^{-1}\\
   &=\bigl(Z_*^{-1}b_{1,*}Z_*^{-*}\bigr)\# b_{2,*}^{-1}
    =\bigl(1_m+\eta^*(b_{1,*})\bigr)\# b_{2,*}^{-1}
    =b_{2,*}^{-1}\#\bigl(1_m+\eta^*(b_{1,*})\bigr)
    =c_{2,*}.
 \end{aligned}
\]
Hence $c_{1,*}Z_*c_{2,*}=Z_*^{-*}$, so $(c_{1,*},c_{2,*})\in\mathcal M_{\min}(S)$ and $(b_{1,*},b_{2,*})\in\mathcal N_{\min}(S)$.

Finally, $\mathcal O:=\{c_1\in M_m(\mathbb C)_{>0}:\|\mathcal C_{c_1}^{-1/2}\Psi\mathcal C_{c_1}^{1/2}\|_{2\to 2}<1\}$ is a nonempty open subset of the $m^2$-dimensional real vector space $M_m(\mathbb C)_{\mathrm{sa}}$ (as $c_{1,*}\in\mathcal O$).
Because $\mathcal M_{\min}(S)$ is the graph of the real-analytic map $c_1\mapsto(Z_*^*c_1Z_*)^{-1}$ over $\mathcal O$, it is a real-analytic embedded submanifold of $\mathcal D_\eta$ of real dimension $m^2$, and $\mathcal N_{\min}(S)=\Phi^{-1}(\mathcal M_{\min}(S))$ is a real-analytic embedded submanifold of $M_m(\mathbb C)_{>0}^2$ of real dimension $m^2\ge 1$ containing $(b_{1,*},b_{2,*})$.
In particular, $\mathcal N_{\min}(S)$ is never a singleton whenever $S$ is boundedly invertible.

## Scope and review boundary

This revision establishes the symmetry comparison between the single-matrix and two-positive-matrix affine semicircular determinant formulas, the exact Hilbert--Schmidt norm characterization and real-analytic parametrization of $\mathcal D_\eta$, the direct block-diagonal sandwich proof of the two-matrix determinant formula from independently reviewed inputs, and the complete attainment, critical-point and symmetric single-equation $m^2$-dimensional minimizer-manifold theorem across all $m\ge 1$, $n\ge 0$ and arbitrary complex coefficient matrices.
It preserves [Yin_C_F0531_v1](Yin_C_F0531_v1.md) untouched, does not reopen completed Task [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008), and does not assert connectedness of $\mathcal M_{\min}(S)$.

## Current assessment
[Selected decision](#decision-isolated-review-v2-20261218)

## Assessment history

### Decision isolated-review-v2-20261218

| Field | Value |
| --- | --- |
| date | 2026-12-18T14:04 |
| status | proved |
| reason | Adopt the complete proof of Yin_C_F0531_v2—adding all three symmetric single-equation characterizations of M_min(S) and N_min(S), the one-line geometric-mean proof that (b_{1,*}, b_{2,*}) belongs to N_min(S), and the direct block-diagonal sandwich proof of the two-positive-matrix determinant formula from independently reviewed Claims only—after isolated independent review in Yin_R_F0535_v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Complete Parts 1--3 symmetry, domain characterization, centered capacity recovery, attainment equivalence, all three symmetric single-equation characterizations of M_min(S) and N_min(S), and exact m^2-dimensional minimizer manifold across all m>=1, n>=0 and arbitrary complex coefficients. |
| argument | [Complete proof](#argument) | Complete direct proof of Parts 1--3, including the Hilbert--Schmidt norm identity, real-analytic diffeomorphism, block-diagonal sandwich proof from independently reviewed Claims, Fock power-decay attainment, three single-equation equivalences and geometric-mean proof for (b_{1,*}, b_{2,*}). |
| dependency | [Yin_C_F0126_v2 general formula](Yin_C_F0126_v2.md#statement) | Unrestricted single-matrix determinant formula, real-linear invertibility of T_b and centered capacity identity (C) across arbitrary complex coefficients including n=0 and Delta(S)=0. |
| dependency | [Yin_C_F0127_v4 attainment and Fock realization](Yin_C_F0127_v4.md#statement) | Attainment characterization of bounded invertibility, invertibility of E_m((S^*)^{-1}), boundary identities in #one-step-trace-proof-at-a-critical-point and Fock GNS factorization/power identities in #fock-space-realization-and-direct-power-decay-inversion. |
| dependency | [Yin_C_F0124_v2 strict Hilbert--Schmidt bound](Yin_C_F0124_v2.md#statement) | Strict Hilbert--Schmidt domain bound Equation (3) for arbitrary complex coefficients including n=0 and Delta(S)=0. |
| dependency | [Yin_C_F0182_v2 pointwise HS comparison](Yin_C_F0182_v2.md#statement) | Balanced coordinate and pointwise energy comparison Equations (1), (5) and (6) applied to the 2m x 2m selfadjoint hermitization at block-diagonal B>0 including n=0. |
| dependency | [NS06-U004 semicircular moments](../audits/literature/NS06/Yin_U004.md#ns06-u004) | Color-preserving noncrossing-pairing joint moment formula underlying the full Fock space realization of free standard semicircular elements. |
| review | [Isolated independent whole-proof finding](../audits/reviews/Yin_R_F0535_v2.md#finding) | Isolated independent mathematical review of Yin_C_F0531_v2 (#statement, #argument and direct interfaces) performed at 2026-12-18T14:02 UTC. |
