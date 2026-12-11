---
author: Yin
---

# Finite stable resolvent certificates and Brown contour and atom formulas

## Revision overview and proof-version status

Record kind: revised complete proof version of [Yin_C_F0171_v1](Yin_C_F0171_v1.md#statement) with unchanged mathematical statement and hypotheses.
Date: 2026-12-11.
Goal: [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This version preserves [Yin_C_F0171_v1](Yin_C_F0171_v1.md) untouched as historical alternative support, and retains the reviewed `v1` decision in `Current assessment` until this candidate proof passes isolated independent review.
The proof-version transition is recorded in the [affine proof-simplification ledger](../ledger/Yin_L_F0079_v3.md).

Compared with [Yin_C_F0171_v1](Yin_C_F0171_v1.md), this version makes two proof simplifications:

- In Section 6 Step 3 (atom localization for invertible \(A=a_0-zI_m\)), the smallest-singular-value lower bound \((AB)^*(AB)\ge c^2B^*B\), \(\varepsilon^2 I_m\) shift and operator-monotonicity limit for \(\log\Delta_\varphi(T-zI_m)\) are replaced by direct bounded determinant multiplicativity from [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) and [Yin_L_F0036](../ledger/Yin_L_F0036_v1.md), giving \(\Delta_\varphi(T-zI_m)=\Delta_{\operatorname{tr}_m}(A)\Delta_\varphi(I_m+C)>0\) in one line.
- In Section 1 (stable-branch certificate), the implication from a strict positive defect \(Q-\Psi_g(Q)>0\) to \(r(\Psi_g)<1\) is proved directly by elementary positive-map power decay without invoking the completely positive map norm identity.

## Statement

Let \((M,\tau)\) be a finite von Neumann algebra with faithful normal tracial state, and let \(s_1,\ldots,s_n\in M\) be freely independent standard semicircular elements, allowing \(n=0\).
For arbitrary complex coefficient matrices \(a_0,a_1,\ldots,a_n\in M_m(\mathbb C)\), set
\[
 T:=a_0\otimes 1+\sum_{j=1}^n a_j\otimes s_j\in M_m(M),\qquad
 a_z:=a_0-zI_m,\qquad
 \eta(X):=\sum_{j=1}^n a_jXa_j^*,\qquad
 \rho(X):=\sum_{j=1}^n a_jXa_j,
\]
with \(\varphi:=\operatorname{tr}_m\otimes\tau\), \(\operatorname{tr}_m:=\operatorname{Tr}/m\), \(E:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau\), \(u(z):=\log\Delta_\varphi(T-zI_m)\), and Brown measure \(\mu_T\).
Then:

1. For an invertible \(g\in M_m(\mathbb C)\) with \(\Psi_g(X):=g\eta(X)g^*\), one has \(z\notin\sigma(T)\) if and only if there exists invertible \(g\in M_m(\mathbb C)\) satisfying \(a_z=g^{-1}+\rho(g)\) and \(r(\Psi_g)<1\) (equivalently, there exists \(Q>0\) with \(Q-\Psi_g(Q)>0\)); when this holds, \(g\) is unique, equals \(g_z:=E((T-zI_m)^{-1})\), and the unique minimizer of [Yin_C_F0126](Yin_C_F0126_v2.md#statement) is \(b_z=(\operatorname{id}-\Psi_{g_z})^{-1}(g_zg_z^*)=\sum_{k=0}^\infty\Psi_{g_z}^k(g_zg_z^*)>0\).
2. When \(\rho=0\), the exact affine operator spectrum is \(\sigma(T)=\sigma(a_0)\cup\{z\notin\sigma(a_0):r(X\mapsto a_z^{-1}\eta(X)a_z^{-*})\ge 1\}\) (in particular, \(\sigma(T)=\{|z|\le\sqrt{r(\eta)}\}\) when \(a_0=0\)), and in every resolvent component \(u(z)=\frac1m\log|\det(a_0-zI_m)|\).
3. For every positively oriented piecewise smooth simple closed curve \(\Gamma\subset\mathbb C\setminus\sigma(T)\) with bounded interior \(\Omega\), one has \(\mu_T(\Omega)=-\frac{1}{2\pi i}\int_\Gamma\operatorname{tr}_m(g_z)\,dz\); when \(\rho=0\), this equals \(\frac1m\#\{\text{eigenvalues of }a_0\text{ in }\Omega,\text{ counted algebraically}\}\).
4. For every \(z_0\in\mathbb C\) and \(r>0\), the circle mean \(M_{z_0}(r):=\frac{1}{2\pi}\int_0^{2\pi}u(z_0+re^{i\theta})\,d\theta\) is finite and equals \(\int\log\max\{r,|w-z_0|\}\,d\mu_T(w)\), so \(N(t):=M_{z_0}(e^t)\) is convex with \(N'_-(t)=\mu_T(\{|w-z_0|<e^t\})\), \(N'_+(t)=\mu_T(\{|w-z_0|\le e^t\})\), and \(\mu_T(\{z_0\})=\lim_{r\downarrow 0}M_{z_0}(r)/\log r=\lim_{r\downarrow 0}(M_{z_0}(r)-M_{z_0}(r/e))\).
5. At any \(z_0\in\mathbb C\) with \(S:=T-z_0I_m\) and regularized minimizer \(b_\varepsilon:=E((S^*S+\varepsilon^2 I_m)^{-1})\), both \(\lim_{\varepsilon\downarrow 0}\varepsilon^2\operatorname{tr}_m(b_\varepsilon)\) and \(\lim_{\varepsilon\downarrow 0}\log\Delta_\varepsilon(S)/\log\varepsilon\) equal the kernel-projection trace \(\varphi(\mathbf{1}_{\{0\}}(S^*S))\), which need not equal \(\mu_T(\{z_0\})\) (as shown by \(T=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)\)).
6. For arbitrary complex coefficients (without pseudo-covariance or capacity assumptions), \(\det(a_0-zI_m)\ne 0\) implies \(\log\Delta_\varphi(T-zI_m)>-\infty\), so every possible atom of \(\mu_T\) belongs to the finite set \(\sigma(a_0)\).

Kernel mass, \(u(z_0)=-\infty\), Brown atoms, contour mass and Brown-support/spectrum containment remain distinct at their stated hypotheses.

## Proof dependencies and inputs

The proof uses four direct inputs:

- [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) for the unrestricted variational formula, positive real-linear inner quadratic energy and unique regularized minimizer.
- [Yin_C_F0127_v4](Yin_C_F0127_v4.md#argument) for the stationary identities, critical-point equivalence with bounded invertibility and unique optimizer formulas.
- [Yin_C_F0123](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) for the compactly supported Brown logarithmic potential representation, normalization and inclusion \(\operatorname{supp}\mu_T\subseteq\sigma(T)\).
- [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) together with [Yin_L_F0036](../ledger/Yin_L_F0036_v1.md) for bounded Fuglede--Kadison determinant multiplicativity \(\Delta_\varphi(XY)=\Delta_\varphi(X)\Delta_\varphi(Y)\).

## Argument

### 1. A finite stable-branch certificate for the resolvent set

We first record the elementary positive-map spectral-radius criterion: if a positive linear map \(\Psi:M_m(\mathbb C)\to M_m(\mathbb C)\) and a matrix \(Q>0\) satisfy \(Q-\Psi(Q)>0\), then \(\theta:=\|Q^{-1/2}\Psi(Q)Q^{-1/2}\|\in[0,1)\) obeys \(\Psi(Q)\le\theta Q\).
By positivity of \(\Psi\), induction gives \(0\le\Psi^k(Q)\le\theta^k Q\) for all \(k\ge 0\).
Every Hermitian \(X\in M_m(\mathbb C)\) satisfies \(-\alpha Q\le X\le\alpha Q\) with \(\alpha:=\|Q^{-1/2}XQ^{-1/2}\|\), hence \(-\alpha\theta^k Q\le\Psi^k(X)\le\alpha\theta^k Q\); splitting arbitrary \(X\in M_m(\mathbb C)\) into Hermitian parts yields \(\|\Psi^k\|=O(\theta^k)\), so \(r(\Psi)\le\theta<1\) and \((\operatorname{id}-\Psi)^{-1}=\sum_{k=0}^\infty\Psi^k\) converges in norm and preserves positivity.
Conversely, if \(r(\Psi)<1\), then \(Q:=\sum_{k=0}^\infty\Psi^k(I_m)>0\) satisfies \(Q-\Psi(Q)=I_m>0\).

Now suppose \(z\notin\sigma(T)\).
By [Yin_C_F0127_v4](Yin_C_F0127_v4.md#argument) (equation (6) and uniqueness), the unique minimizer \(b_z=E((S_z^*S_z)^{-1})>0\) and \(Y=E((S_z^*)^{-1})\) (with \(S_z:=T-zI_m\)) are invertible and satisfy \(a_z=Y^{-*}+\rho(Y^*)\) and \(b_z=Y^*(I_m+\eta(b_z))Y\).
Putting \(g:=Y^*=E(S_z^{-1})\) gives \(a_z=g^{-1}+\rho(g)\) and \(b_z-\Psi_g(b_z)=gg^*>0\).
By the positive-map criterion above with \(Q=b_z\), we obtain \(r(\Psi_g)<1\) and \(b_z=(\operatorname{id}-\Psi_g)^{-1}(gg^*)=\sum_{k=0}^\infty\Psi_g^k(gg^*)>0\), establishing
\[
 a_z=g^{-1}+\rho(g),\qquad r(\Psi_g)<1,
 \tag{1}
\]
and
\[
 b_z=(\operatorname{id}-\Psi_g)^{-1}(gg^*)=\sum_{k=0}^\infty\Psi_g^k(gg^*)>0.
 \tag{2}
\]

Conversely, suppose an invertible \(g\in M_m(\mathbb C)\) satisfies (1), and define \(b_z>0\) by the convergent positive series (2).
Then \(b_z-\Psi_g(b_z)=gg^*\), i.e., \(b_z=g(I_m+\eta(b_z))g^*\).
Set \(H:=I_m+\eta(b_z)\) and \(Y:=g^*\).
Then \(HYb_z^{-1}=g^{-1}\), so \(HYb_z^{-1}+\rho(Y^*)=a_z\), identifying \(Y\) as the unique inner optimizer of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement).
Moreover, \(H^{-1}-Yb_z^{-1}Y^*=0\) and \(b_z^{-1}Y^*HYb_z^{-1}=b_z^{-1}\), so the critical-point equation (3) of [Yin_C_F0127_v4](Yin_C_F0127_v4.md#argument) holds exactly.
Hence \(b_z\) is a critical point of \(\mathcal V_{a_z}\); [Yin_C_F0127_v4](Yin_C_F0127_v4.md#statement) yields \(z\notin\sigma(T)\), \(g=Y^*=E(S_z^{-1})\), and uniqueness of both \(g\) and \(b_z\).
The equivalence of \(r(\Psi_g)<1\) with \(\exists Q>0\) satisfying \(Q-\Psi_g(Q)>0\) is already proved above.

### 2. Explicit spectral regions and exterior potential when \(\rho=0\)

Assume \(\rho=0\).
Then (1) forces \(a_z=g^{-1}\), which has no solution when \(a_z\) is singular, and uniquely gives \(g=a_z^{-1}\) when \(a_z\) is invertible.
Hence (1) holds if and only if \(z\notin\sigma(a_0)\) and \(r(X\mapsto a_z^{-1}\eta(X)a_z^{-*})<1\), proving
\[
 \sigma(T)=\sigma(a_0)\cup\bigl\{z\notin\sigma(a_0):r\bigl(X\mapsto(a_0-zI_m)^{-1}\eta(X)(a_0-zI_m)^{-*}\bigr)\ge 1\bigr\}.
 \tag{3}
\]
No irreducibility or positive-capacity assumption is used.
Specializing (3) to \(a_0=0\) (where \(\sigma(a_0)=\{0\}\) and for \(z\ne 0\) the map is \(|z|^{-2}\eta\)) immediately yields
\[
 \sigma(T)=\{z\in\mathbb C:|z|^2\le r(\eta)\},
 \tag{4}
\]
including \(r(\eta)=0\), where \(\sigma(T)=\{0\}\).

At any \(z\notin\sigma(T)\) with \(\rho=0\), the unique minimizer \(b_z\) satisfies \(I_m+\eta(b_z)=a_zb_za_z^*\) and \(Y=a_z^{-*}\).
Hence \(\det(I_m+\eta(b_z))/\det b_z=|\det a_z|^2\), while \(\operatorname{Re}\operatorname{Tr}(a_z^*Y)=\operatorname{Re}\operatorname{Tr}(a_z^*a_z^{-*})=m\), cancelling the \(-m\) term in \(\mathcal V_{a_z}(b_z)\).
Evaluating [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) at \(b_z\) yields
\[
 u(z)=\frac1m\log|\det(a_0-zI_m)|
 \qquad (z\notin\sigma(T),\ \rho=0),
 \tag{4a}
\]
in every connected component of the resolvent set, including any bounded holes.

### 3. Brown masses enclosed by a resolvent contour

Let \(\Gamma\) be a positively oriented piecewise smooth simple closed curve in \(\mathbb C\setminus\sigma(T)\), with bounded interior \(\Omega\).
By [Yin_C_F0123](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary), \(u(z)=\int\log|z-w|\,d\mu_T(w)\) with \(\operatorname{supp}\mu_T\subseteq\sigma(T)\).
Off \(\sigma(T)\), \(S_z=T-zI_m\) is boundedly invertible and both \(S_z^{-1}\) and \(u(z)=\frac12\varphi\log(S_z^*S_z)\) are real analytic in \((x,y)\) (\(z=x+iy\)).
Using \(\partial_z\varphi(\log A)=\varphi(A^{-1}\partial_z A)\) for positive invertible \(A\) (by differentiating the resolvent integral for \(\log A\) and using traciality) gives
\[
 \partial_z u(z)=\tfrac12\varphi\bigl((S_z^*S_z)^{-1}(-S_z^*)\bigr)=-\tfrac12\varphi(S_z^{-1})=-\tfrac12\operatorname{tr}_m(g_z),
\]
where \(g_z=E(S_z^{-1})\) is the unique solution of (1).
Differentiating the logarithmic potential off \(\operatorname{supp}\mu_T\) instead gives \(2\partial_z u(z)=\int(z-w)^{-1}\,d\mu_T(w)\), so \(-\operatorname{tr}_m(g_z)=\int(z-w)^{-1}\,d\mu_T(w)\) on \(\Gamma\).
Because \(\Gamma\) has positive distance from \(\operatorname{supp}\mu_T\), Fubini's theorem and the scalar Cauchy integral formula yield
\[
 \mu_T(\Omega)=-\frac{1}{2\pi i}\int_\Gamma\operatorname{tr}_m(g_z)\,dz.
 \tag{5}
\]
When \(\rho=0\), we have \(-g_z=(zI_m-a_0)^{-1}\), so the finite-dimensional argument principle (equivalently (4a)) turns (5) into
\[
 \mu_T(\Omega)=\frac1m\#\{\text{eigenvalues of }a_0\text{ in }\Omega,\text{ counted algebraically}\}.
 \tag{5a}
\]

### 4. Circle means recover disk masses and Brown atoms

For a fixed center \(z_0\in\mathbb C\) and \(r>0\), define
\[
 M_{z_0}(r):=\frac{1}{2\pi}\int_0^{2\pi}u(z_0+re^{i\theta})\,d\theta
           =\frac{1}{4\pi m}\int_0^{2\pi}\inf_{b>0}\mathcal V_{a_{z_0+re^{i\theta}}}(b)\,d\theta.
 \tag{6}
\]
By the scalar angular mean identity \((2\pi)^{-1}\int_0^{2\pi}\log|z_0+re^{i\theta}-w|\,d\theta=\log\max\{r,|w-z_0|\}\), compactness of \(\operatorname{supp}\mu_T\) bounds the positive logarithmic part uniformly while this identity uniformly bounds the integrated negative part for fixed \(r>0\).
Fubini's theorem therefore gives finiteness of \(M_{z_0}(r)\) and
\[
 M_{z_0}(r)=\int\log\max\{r,|w-z_0|\}\,d\mu_T(w).
 \tag{7}
\]
Putting \(N(t):=M_{z_0}(e^t)=\int\max\{t,\log|w-z_0|\}\,d\mu_T(w)\) (with \(\log 0:=-\infty\)), convexity follows from convexity of \(t\mapsto\max\{t,s\}\), and bounded convergence for difference quotients gives the one-sided derivatives
\[
 N'_-(t)=\mu_T(\{|w-z_0|<e^t\}),\qquad
 N'_+(t)=\mu_T(\{|w-z_0|\le e^t\}).
 \tag{8}
\]
As \(t\to-\infty\), \(\max\{t,s\}/t\to\mathbf{1}_{\{-\infty\}}(s)\) with uniform boundedness on compact support for sufficiently negative \(t\), and \(\max\{t,s\}-\max\{t-1,s\}\in[0,1]\) tends pointwise to \(\mathbf{1}_{\{-\infty\}}(s)\).
Bounded convergence yields
\[
 \mu_T(\{z_0\})
   =\lim_{r\downarrow 0}\frac{M_{z_0}(r)}{\log r}
   =\lim_{r\downarrow 0}\bigl(M_{z_0}(r)-M_{z_0}(r/e)\bigr).
 \tag{9}
\]

### 5. Regularization measures kernel mass, not Brown atom mass

For \(S:=T-z_0I_m\) and the unique regularized minimizer \(b_\varepsilon:=E((S^*S+\varepsilon^2 I_m)^{-1})\) of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement), spectral calculus for the bounded positive operator \(S^*S\) gives \(\varepsilon^2\operatorname{tr}_m(b_\varepsilon)=\int_{[0,\|S\|^2]}\frac{\varepsilon^2}{x+\varepsilon^2}\,d\mu_{S^*S}(x)\) and \(\frac{\log\Delta_\varepsilon(S)}{\log\varepsilon}=\int_{[0,\|S\|^2]}\frac{\log(x+\varepsilon^2)}{2\log\varepsilon}\,d\mu_{S^*S}(x)\).
By bounded convergence as \(\varepsilon\downarrow 0\),
\[
 \lim_{\varepsilon\downarrow 0}\varepsilon^2\operatorname{tr}_m(b_\varepsilon)
   =\varphi(\mathbf{1}_{\{0\}}(S^*S)),\qquad
 \lim_{\varepsilon\downarrow 0}\frac{\log\Delta_\varepsilon(S)}{\log\varepsilon}
   =\varphi(\mathbf{1}_{\{0\}}(S^*S)).
 \tag{10}
\]
For the deterministic nilpotent matrix \(T=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)\) at \(z_0=0\), one has \(T^*T=\operatorname{diag}(0,1)\), so (10) equals \(\frac12\), whereas \(u(z)=\log|z|\) gives \(\mu_T=\delta_0\) and \(\mu_T(\{0\})=1\).
Hence kernel-projection trace need not equal Brown atom mass, and \(u(z_0)=-\infty\) alone does not identify an atom for a general compactly supported probability measure.

### 6. All possible Brown atoms lie among the deterministic mean eigenvalues

We prove that for arbitrary complex coefficients \(a_0,a_1,\ldots,a_n\in M_m(\mathbb C)\),
\[
 \det(a_0-zI_m)\ne 0
 \quad\Longrightarrow\quad
 \log\Delta_\varphi(T-zI_m)>-\infty.
 \tag{11}
\]

**Step 1: centered potentials are nondecreasing along rays.**
Put \(T_0:=\sum_{j=1}^n a_j\otimes s_j\) and \(u_0(z):=\log\Delta_\varphi(T_0-zI_m)\).
For \(z=re^{i\theta}\) (\(r\ge 0\)), real-linearity of \(\mathcal T_b^{-1}\) from [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) gives
\[
 \operatorname{Re}\operatorname{Tr}\bigl((-re^{i\theta}I_m)^*\mathcal T_b^{-1}(-re^{i\theta}I_m)\bigr)
   =r^2q_\theta(b),
 \qquad q_\theta(b)\ge 0,
\]
with all other terms in \(\mathcal V_{-re^{i\theta}I_m}(b)\) independent of \(r\).
Therefore \(u_0(re^{i\theta})=\frac{1}{2m}\inf_{b>0}\{\log\det(I_m+\eta(b))-\log\det b-m+r^2q_\theta(b)\}\) is nondecreasing in \(r\ge 0\) for every fixed \(\theta\) (including \(-\infty\)).

**Step 2: a compactly supported logarithmic potential is integrable on every finite line segment.**
For any bounded interval \(I=[\alpha,\beta]\) (\(\alpha<\beta\)) and any \(w\in\mathbb C\), \(|re^{i\theta}-w|\ge|r-\operatorname{Re}(e^{-i\theta}w)|\), so with \(\log^-t:=\max\{-\log t,0\}\) nonincreasing on \((0,\infty)\),
\[
 \int_I\log^-|re^{i\theta}-w|\,dr\le\int_{-1}^1-\log|t|\,dt=2
 \qquad (w\in\mathbb C).
\]
On the compact support of \(\mu_{T_0}\), the positive part \(\log^+|re^{i\theta}-w|\) is uniformly bounded for \(r\in I\).
Tonelli's theorem for the negative part and boundedness of the positive part show \(r\mapsto u_0(re^{i\theta})\in L^1(I)\).
If \(u_0(r_0e^{i\theta})=-\infty\) for some \(r_0>0\), Step 1 would force \(u_0(re^{i\theta})=-\infty\) for all \(r\in[r_0/2,r_0]\), contradicting integrability.
Hence \(\Delta_\varphi(T_0-zI_m)>0\) for every \(z\ne 0\).

**Step 3: direct reduction of an invertible deterministic shift via determinant multiplicativity.**
Suppose \(A:=a_0-zI_m\) is invertible, and write
\[
 T-zI_m=A(I_m+C),\qquad
 C:=\sum_{j=1}^n A^{-1}a_j\otimes s_j.
\]
The centered pencil \(C\) belongs to the same class, so Step 2 at shift \(-1\) gives \(\Delta_\varphi(I_m+C)>0\).
By bounded Fuglede--Kadison determinant multiplicativity from [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) and [Yin_L_F0036](../ledger/Yin_L_F0036_v1.md),
\[
 \Delta_\varphi(T-zI_m)
   =\Delta_{\operatorname{tr}_m}(A)\,\Delta_\varphi(I_m+C)
   =|\det A|^{1/m}\,\Delta_\varphi(I_m+C)>0,
\]
proving (11).

Finally, if \(\mu_T(\{z\})>0\), the atom contributes \(\mu_T(\{z\})\log 0=-\infty\) to \(u(z)=\int\log|z-w|\,d\mu_T(w)\) while compactness bounds the positive part above, forcing \(u(z)=-\infty\).
By (11), every possible Brown atom therefore lies in \(\sigma(a_0)\).
This locates possible atoms only; it does not assert that every eigenvalue of \(a_0\) carries an atom or that individual atom weights lie in \(m^{-1}\mathbb Z\).

## Scope and review boundary

This revision proves the exact same stable-branch resolvent certificate, \(\rho=0\) spectral region and exterior determinant, contour Brown mass, circle-mean formulas, kernel-mass comparison and atom localization as [Yin_C_F0171_v1](Yin_C_F0171_v1.md), while simplifying Section 1 via elementary positive-map power decay and Section 6 Step 3 via direct bounded determinant multiplicativity.
No Brown-support/spectrum equality or unstated atom quantization is claimed.
The reviewed `v1` assessment remains selected from [Yin_C_F0171_v1](Yin_C_F0171_v1.md#decision-adopted-retained-proof) until this revised proof passes isolated independent review.

## Current assessment
[Selected decision](#decision-isolated-review-v2-20261211)

## Assessment history

Prior decisions are retained in [Yin_C_F0171_v1](Yin_C_F0171_v1.md#assessment-history).

### Decision isolated-review-v2-20261211

| Field | Value |
| --- | --- |
| date | 2026-12-11T18:08 |
| status | proved |
| reason | Adopt the independently reviewed simplified proof in Yin_C_F0171_v2 using elementary positive-map power decay in Section 1 and direct bounded determinant multiplicativity in Section 6 Step 3; all six parts of the statement and all hypothesis boundaries are unchanged, and Yin_C_F0171_v1 remains preserved as historical alternative support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Exact six-part statement covering stable resolvent certificates, rho=0 spectral region and exterior potential, contour Brown masses, circle means and atom limits, regularized kernel-mass limits and deterministic-eigenvalue atom localization. |
| argument | [Elementary positive-map power-decay and determinant-multiplicativity proof](#argument) | Complete revised proof across Sections 1-6, including elementary positive-map power decay for r(Psi_g)<1 in Section 1 and direct bounded determinant multiplicativity in Section 6 Step 3. |
| dependency | [Yin_C_F0126_v2 general formula](Yin_C_F0126_v2.md#statement) | Unrestricted finite variational objective, positive real-linear inner energy and unique regularized minimizer. |
| dependency | [Yin_C_F0127_v4 attainment and critical-point identities](Yin_C_F0127_v4.md#argument) | Critical-point equations, stationary identities and bounded-invertibility equivalence with uniqueness. |
| dependency | [Yin_C_F0123 Brown measure boundary](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) | Accepted compactly supported Brown logarithmic potential representation, normalization and inclusion of Brown support in the operator spectrum. |
| dependency | [MS24-U001 determinant conventions](../audits/literature/MS24/Yin_U001.md#ms24-u001) | Bounded Fuglede--Kadison determinant multiplicativity and matrix-factor normalization. |
| dependency | [Yin_L_F0036 analytic dependency review](../ledger/Yin_L_F0036_v1.md) | Audited bounded Fuglede--Kadison determinant multiplicativity for invertible matrix factors on bounded operators. |
| review | [Isolated v2 whole-proof finding](../audits/reviews/Yin_R_F0392_v3.md#c-f0171-v2-finding) | Complete isolated independent mathematical review of Yin_C_F0171_v2 and its direct interfaces performed at 2026-12-11T18:03 UTC. |

