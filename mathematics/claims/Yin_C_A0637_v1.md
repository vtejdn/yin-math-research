---
author: Yin
---

# Degree-one integral linearization and exact partial-trace free-Itô resolvent drift along left-multiplicative free unitary Brownian liberation

This Claim advances the microstate-free and order-free liberation route [S35](../strategies/Yin_S_A0035.md#route) for [A0006](../tasks/Yin_T_A0006_v2.md#contract), with direct interfaces to [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
First, it reduces every square integral word matrix over \(F_r\) to a positive-generator degree-one affine integral pencil preserving exact von Neumann nullity on every marked discrete group and shifting the omitted-zero logarithmic determinant by at most an explicit group-independent constant.
Second, replacing the linear-phase arc path of [C635](Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit) by freely independent unitary multiplicative free Brownian motions ([Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion)), it proves continuous differentiability on \([0,\infty)\) of the regularized logarithmic determinant and derives its exact five-term drift formula factoring all quadratic resolvent contractions through the finite-dimensional matrix algebra \(M_k(\mathbb C)\), yielding an \(M_k(\mathbb C)\)-partial-trace sufficient condition for \(\mathcal P_G(B(G))>-\infty\) on arbitrary discrete groups.

## Statement

Retain the left regular representation \(\lambda_J\), group von Neumann algebra \(\mathcal N(J)\) with canonical faithful normal tracial state \(\tau_J\), matrix trace \(\operatorname{tr}_J=\operatorname{Tr}_k\otimes\tau_J\) (\(\operatorname{Tr}_k(I_k)=k\)), von Neumann kernel dimension \(\nu_J(X)\), regular rank \(\operatorname{rk}_J(X)=k-\nu_J(X)\), singular-value spectral measure \(n_X\), and [omitted-zero logarithmic determinant](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) \(\mathcal P_J(X)\in[-\infty,\infty)\) of [C635](Yin_C_A0635_v1.md#statement) for every discrete group \(J\).
For an integer \(r\ge 1\), let \(F_r=\langle x_1,\ldots,x_r\rangle\) be the free group of rank \(r\).
For \(B_0=\sum_{w\in F_r}C_w w\in M_{k_0}(\mathbb CF_r)\) (\(k_0\ge 1\)), write \(\|B_0\|_{\ell^1}:=\sum_{w\in F_r}\sum_{a,b=1}^{k_0}|(C_w)_{ab}|\), write \(L(B_0):=\max\bigl(\{0\}\cup\{|w|:C_w\ne 0\}\bigr)\) for the maximum reduced word length in \(F_r\), and for any discrete group \(J\) and any \(r\)-tuple \(\mathbf g=(g_1,\ldots,g_r)\in J^r\) write \(B_0(J)\in M_{k_0}(\mathbb CJ)\) for the image of \(B_0\) under the marking homomorphism \(x_i\mapsto g_i\).

### Positive-generator degree-one integral companion linearization

Let \(k_0,r\ge 1\) and let \(B_0\in M_{k_0}(\mathbb ZF_r)\) be any square integral word matrix.
There exist an integer \(k\) satisfying
\[
 k_0\le k\le k_0+2L(B_0)\|B_0\|_{\ell^1}
 \tag{1}
\]
and integer matrices \(A_0,A_1,\ldots,A_r\in M_k(\mathbb Z)\) such that the positive-generator degree-one affine integral pencil
\[
 \widehat B:=A_0+\sum_{i=1}^r A_i x_i\in M_k(\mathbb ZF_r)
 \tag{2}
\]
satisfies \(\|\widehat B\|_{\ell^1}\le\bigl(4L(B_0)+1\bigr)\|B_0\|_{\ell^1}\) and, for **every** discrete group \(J\) and **every** \(r\)-tuple \((g_1,\ldots,g_r)\in J^r\),
\[
 \nu_J\bigl(\lambda_J(\widehat B(J))\bigr)=\nu_J\bigl(\lambda_J(B_0(J))\bigr),\qquad
 \operatorname{rk}_J\bigl(\lambda_J(\widehat B(J))\bigr)=\operatorname{rk}_J\bigl(\lambda_J(B_0(J))\bigr)+(k-k_0),
 \tag{3}
\]
together with the two-sided omitted-zero logarithmic determinant bound
\[
 \bigl|\mathcal P_J\bigl(\lambda_J(\widehat B(J))\bigr)-\mathcal P_J\bigl(\lambda_J(B_0(J))\bigr)\bigr|
  \le 2\bigl(k_0+2L(B_0)\|B_0\|_{\ell^1}\bigr)L(B_0)\|B_0\|_{\ell^1}\log 3,
 \tag{4}
\]
meaning that \(\mathcal P_J(\lambda_J(\widehat B(J)))=-\infty\) if and only if \(\mathcal P_J(\lambda_J(B_0(J)))=-\infty\), and when both are finite their difference satisfies (4).

### Exact partial-trace free-Itô resolvent drift along free unitary Brownian liberation

Let \(G\) be any discrete group, let \(r,k\ge 1\), let \(g_1,\ldots,g_r\in G\) be an arbitrary \(r\)-tuple of elements (allowing torsion, repetitions, or the identity element), and let \(B=A_0+\sum_{i=1}^r A_i x_i\in M_k(\mathbb CF_r)\) with \(A_0,A_1,\ldots,A_r\in M_k(\mathbb C)\).
Let \((\mathcal M,\tau)=(\mathcal N(G),\tau_G)*(\mathcal N_1,\tau_1)*\cdots*(\mathcal N_r,\tau_r)\) be the tracial von Neumann free product of \((\mathcal N(G),\tau_G)\) with \(r\) tracial \(W^*\)-probability spaces \((\mathcal N_i,\tau_i)\) carrying unitary multiplicative free Brownian motions \((U_i(t))_{t\ge 0}\) ([Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion)) satisfying \(U_i(0)=1\), stationary free left increments \(U_i(t_2)U_i(t_1)^*\) of law \(\nu_{t_2-t_1}\) free from \(W^*(\{U_i(s):0\le s\le t_1\})\) for \(0\le t_1<t_2\), \(\tau_i(U_i(t))=e^{-t/2}\), and \(\|U_i(t)-1\|=O(\sqrt t)\) as \(t\downarrow 0^+\).
For every \(t\ge 0\), set
\[
 \widetilde g_i(t):=U_i(t)\lambda_G(g_i)\in\mathcal U(\mathcal M)\quad(1\le i\le r),\qquad
 B(t):=A_0\otimes 1+\sum_{i=1}^r A_i\otimes\widetilde g_i(t)\in M_k(\mathcal M),
 \tag{5}
\]
write \(E_k:=\operatorname{id}_{M_k}\otimes\tau:M_k(\mathcal M)\rightarrow M_k(\mathbb C)\) for the \(M_k(\mathbb C)\)-valued partial trace, and for every \(\varepsilon>0\) set
\[
 \begin{aligned}
  D_\varepsilon(t)&:=\bigl(B(t)^*B(t)+\varepsilon^2 I_k\bigr)^{-1}\in M_k(\mathcal M),\qquad
  D_{*,\varepsilon}(t):=\bigl(B(t)B(t)^*+\varepsilon^2 I_k\bigr)^{-1}\in M_k(\mathcal M),\\
  \Psi_\varepsilon(t)&:=\frac{1}{2}(\operatorname{Tr}_k\otimes\tau)\log\bigl(B(t)^*B(t)+\varepsilon^2 I_k\bigr).
 \end{aligned}
 \tag{6}
\]
Then the following assertions hold.

1. For every \(\varepsilon>0\), the function \(t\mapsto\Psi_\varepsilon(t)\) belongs to \(C^1([0,\infty))\), and its derivative at every \(t\in[0,\infty)\) is given in terms of finite-dimensional \(M_k(\mathbb C)\) expectations by
   \[
    \begin{aligned}
     \Psi_\varepsilon'(t)
      &=-\frac{k}{2}+\frac{\varepsilon^2}{2}\operatorname{Tr}_k\Bigl(E_k\bigl(D_\varepsilon(t)\bigr)\Bigr)
        +\frac{1}{2}\operatorname{Re}\operatorname{Tr}_k\Bigl(E_k\bigl(D_\varepsilon(t)B(t)^*\bigr)A_0\Bigr)\\
      &\quad+\frac{\varepsilon^2}{2}\sum_{i=1}^r\operatorname{Tr}_k\Bigl(A_i^* E_k\bigl(D_{*,\varepsilon}(t)\bigr)A_i\,E_k\bigl(D_\varepsilon(t)\bigr)\Bigr)\\
      &\quad+\frac{1}{2}\sum_{i=1}^r\operatorname{Re}\operatorname{Tr}_k\!\left(\Bigl[E_k\bigl((I_k\otimes\widetilde g_i(t))B(t)^*D_{*,\varepsilon}(t)\bigr)A_i\Bigr]^2\right).
    \end{aligned}
    \tag{7}
   \]
2. At \(t=0\) one has \(\Psi_\varepsilon(0)=\frac{1}{2}\operatorname{tr}_G\log\bigl(\lambda_G(B(G))^*\lambda_G(B(G))+\varepsilon^2 I_k\bigr)\), while as \(t\rightarrow\infty\) one has
   \[
    \lim_{t\rightarrow\infty}\Psi_\varepsilon(t)
     =\Psi_{\varepsilon,\infty}
     :=\frac{1}{2}\operatorname{tr}_{F_r}\log\bigl(\lambda_{F_r}(B)^*\lambda_{F_r}(B)+\varepsilon^2 I_k\bigr),
    \tag{8}
   \]
   so \(\Psi_{\varepsilon,\infty}-\Psi_\varepsilon(0)=\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt\).
3. Suppose \(A_0,A_1,\ldots,A_r\in M_k(\mathbb Z)\).
   Whenever \(\nu_G(\lambda_G(B(G)))\ge\nu_{F_r}(\lambda_{F_r}(B))\)—in particular whenever \(\lambda_{F_r}(B)\) is injective on \(\ell^2(F_r)^k\)—every \(\varepsilon\in(0,1]\) satisfies
   \[
    \int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_{\lambda_G(B(G))}(t)
     \ge\mathcal P_{F_r}\bigl(\lambda_{F_r}(B)\bigr)-\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt
     \ge -\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt,
    \tag{9}
   \]
   and letting \(\varepsilon\downarrow 0^+\) gives
   \[
    \mathcal P_G\bigl(\lambda_G(B(G))\bigr)
     \ge\mathcal P_{F_r}\bigl(\lambda_{F_r}(B)\bigr)
        -\liminf_{\varepsilon\downarrow 0^+}\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt
     \ge -\liminf_{\varepsilon\downarrow 0^+}\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt.
    \tag{10}
   \]
   Whenever \(\nu_G(\lambda_G(B(G)))=\nu_{F_r}(\lambda_{F_r}(B))\), one has \(\mathcal P_G(\lambda_G(B(G)))>-\infty\) if and only if
   \[
    \sup_{\varepsilon\in(0,1]}\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt<\infty.
    \tag{11}
   \]

## Argument

### Two-sided omitted-zero determinant stability under boundedly invertible multipliers

We first establish a general two-sided perturbation bound in \(M_n(\mathcal N(J))\) (\(n\ge 1\)) for any discrete group \(J\).
Let \(Y\in M_n(\mathcal N(J))\) and let \(L,R\in\mathrm{GL}_n(\mathcal N(J))\) be boundedly invertible operator matrices.
Put \(\alpha:=\|L^{-1}\|^{-1}>0\) and \(\beta:=\|L\|>0\).
Because \(\alpha^2 I_n\le L^*L\le\beta^2 I_n\) as selfadjoint elements of \(M_n(\mathcal N(J))\), conjugating by \(Y\) yields the positive-operator inequality
\[
 \alpha^2 Y^*Y\le Y^*L^*LY=(LY)^*(LY)\le\beta^2 Y^*Y.
 \tag{12}
\]
Clearly \(\ker(LY)=\ker Y\), so \(\nu_J(LY)=\nu_J(Y)\) and \(\operatorname{rk}_J(LY)=\operatorname{rk}_J(Y)\).
For every \(u>0\), by the spectral-projection dimension comparison recorded in [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), on the closed range of \(\mathbf 1_{[0,u]}(|Y|)\) (of \(\operatorname{tr}_J\)-dimension \(n_Y([0,u])\)) every vector \(\xi\) satisfies \(\|LY\xi\|\le\beta\|Y\xi\|\le\beta u\|\xi\|\), so \(n_{LY}([0,\beta u])\ge n_Y([0,u])\).
Subtracting \(\nu_J(LY)=\nu_J(Y)\) gives \(n_{LY}((0,\beta u])\ge n_Y((0,u])\), and applying the symmetric argument to \(Y=L^{-1}(LY)\) gives \(n_Y((0,\alpha^{-1}v])\ge n_{LY}((0,v])\), equivalently
\[
 n_Y\bigl((0,\beta^{-1}t]\bigr)\le n_{LY}\bigl((0,t]\bigr)\le n_Y\bigl((0,\alpha^{-1}t]\bigr)
 \qquad(\forall t>0).
 \tag{13}
\]
For any square operator matrix \(Z\in M_n(\mathcal N(J))\) with \(\|Z\|\le M_Z\) (\(M_Z\ge 1\)), Tonelli's theorem gives
\[
 \int_{(0,M_Z]}n_Z\bigl((0,t]\bigr)\,\frac{dt}{t}
  =\int_{(0,M_Z]}\left(\int_s^{M_Z}\frac{dt}{t}\right)dn_Z(s)
  =\operatorname{rk}_J(Z)\log M_Z-\mathcal P_J(Z),
\]
so \(\mathcal P_J(Z)=\operatorname{rk}_J(Z)\log M_Z-\int_0^{M_Z}n_Z((0,t])\frac{dt}{t}\) in \([-\infty,\infty)\).
With \(M_1:=\max(1,\beta,\alpha^{-1})\max(1,\|Y\|,\|LY\|)\), one has \(\min(M_1,\alpha^{-1}M_1,\beta^{-1}M_1)\ge\max(\|Y\|,\|LY\|)\), so \(n_Y((0,s])=\operatorname{rk}_J(Y)\) for all \(s\ge\min(M_1,\alpha^{-1}M_1,\beta^{-1}M_1)\), and for each \(\gamma\in\{\alpha^{-1},\beta^{-1}\}\) the substitution \(s=\gamma t\) gives
\[
 \int_0^{M_1}n_Y\bigl((0,\gamma t]\bigr)\,\frac{dt}{t}
  =\int_0^{\gamma M_1}n_Y\bigl((0,s]\bigr)\,\frac{ds}{s}
  =\int_0^{M_1}n_Y\bigl((0,s]\bigr)\,\frac{ds}{s}+\operatorname{rk}_J(Y)\log\gamma.
\]
Combining this identity with (13) and \(\operatorname{rk}_J(LY)=\operatorname{rk}_J(Y)\) yields
\[
 -\operatorname{rk}_J(Y)\log\|L^{-1}\|
  \le\mathcal P_J(LY)-\mathcal P_J(Y)
  \le\operatorname{rk}_J(Y)\log\|L\|
 \tag{14}
\]
in \([-\infty,\infty)\) (in particular \(\mathcal P_J(LY)=-\infty\) if and only if \(\mathcal P_J(Y)=-\infty\)).

Next, for any \(Z\in M_n(\mathcal N(J))\), polar decomposition \(Z=V|Z|\) in the finite von Neumann algebra \((M_n(\mathcal N(J)),n^{-1}\operatorname{tr}_J)\) extends the partial isometry \(V\) to a unitary \(U\in\mathcal U(M_n(\mathcal N(J)))\) (since \(\nu_J(\ker Z)=n-\operatorname{rk}_J(Z)=\nu_J((\operatorname{ran}Z)^\perp)\)), giving \(|Z^*|=(ZZ^*)^{1/2}=U|Z|U^*\).
Unitary conjugation preserves \(\operatorname{tr}_J\circ\mathbf 1_S\), so \(n_{Z^*}=n_Z\), \(\nu_J(Z^*)=\nu_J(Z)\), and \(\mathcal P_J(Z^*)=\mathcal P_J(Z)\).
Applying (14) first to \(LY\) and then to \((LYR)^*=R^*(LY)^*\) yields, for all \(Y\in M_n(\mathcal N(J))\) and \(L,R\in\mathrm{GL}_n(\mathcal N(J))\),
\[
 \nu_J(LYR)=\nu_J(Y),\qquad
 -\operatorname{rk}_J(Y)\log\bigl(\|L^{-1}\|\|R^{-1}\|\bigr)
  \le\mathcal P_J(LYR)-\mathcal P_J(Y)
  \le\operatorname{rk}_J(Y)\log\bigl(\|L\|\|R\|\bigr).
 \tag{15}
\]

### Proof of positive-generator degree-one integral companion linearization

Expand \(B_0\in M_{k_0}(\mathbb ZF_r)\) as \(B_0=C_e+\sum_{\alpha=1}^S\epsilon_\alpha E_{p_\alpha,q_\alpha}w_\alpha\), where \(C_e\in M_{k_0}(\mathbb Z)\), \(0\le S\le\|B_0\|_{\ell^1}\) is an integer, each \(\epsilon_\alpha\in\{+1,-1\}\), \(E_{p_\alpha,q_\alpha}\in M_{k_0}(\mathbb Z)\) is a standard matrix unit with \(1\le p_\alpha,q_\alpha\le k_0\), and each \(w_\alpha=y_{\alpha,1}\cdots y_{\alpha,\ell_\alpha}\in F_r\setminus\{e\}\) is a reduced word of length \(1\le\ell_\alpha\le L(B_0)\) in the letters \(y_{\alpha,s}\in\{x_1^{\pm 1},\ldots,x_r^{\pm 1}\}\).
We transform \(B_0\) into \(\widehat B\) by a sequence of \(N_{\mathrm{steps}}\) single-row-and-column border extensions of two elementary types:

- **Type I (Word-length splitting):** For an existing matrix \(M\in M_n(\mathbb ZF_r)\), a letter \(y\in\{x_1^{\pm 1},\ldots,x_r^{\pm 1}\}\), a reduced word \(v\in F_r\setminus\{e\}\) of length \(|v|\ge 1\), a sign \(\epsilon\in\{\pm 1\}\), and standard basis columns \(e_p,e_q\in\mathbb Z^n\), replace \(M+\epsilon E_{p,q}yv\in M_n(\mathbb ZF_r)\) by
  \[
   M':=\begin{pmatrix}M&\epsilon e_p y\\ -v e_q^{\mathsf T}&1\end{pmatrix}\in M_{n+1}(\mathbb ZF_r).
  \]
  Setting \(L_{\mathrm{I}}:=\begin{pmatrix}I_n&-\epsilon e_p y\\ 0&1\end{pmatrix}\) and \(R_{\mathrm{I}}:=\begin{pmatrix}I_n&0\\ v e_q^{\mathsf T}&1\end{pmatrix}\) in \(M_{n+1}(\mathbb ZF_r)\) (with inverses \(L_{\mathrm{I}}^{-1}=\begin{pmatrix}I_n&\epsilon e_p y\\ 0&1\end{pmatrix}\) and \(R_{\mathrm{I}}^{-1}=\begin{pmatrix}I_n&0\\ -v e_q^{\mathsf T}&1\end{pmatrix}\)), block multiplication gives top-left \(M+\epsilon e_p y v e_q^{\mathsf T}=M+\epsilon E_{p,q}yv\), top-right \(\epsilon e_p y-\epsilon e_p y=0\), bottom-left \(-ve_q^{\mathsf T}+ve_q^{\mathsf T}=0\), and bottom-right \(1\), so
  \[
   L_{\mathrm{I}} M' R_{\mathrm{I}}=\operatorname{diag}\bigl(M+\epsilon E_{p,q}yv,\,1\bigr).
   \tag{16}
  \]
  Under \(\lambda_J\), both \(\lambda_J(y(J))\) and \(\lambda_J(v(J))\) are unitary on \(\ell^2(J)\), so \(u:=\epsilon e_p\lambda_J(y(J)):\ell^2(J)\rightarrow\ell^2(J)^n\) satisfies \(\|u\|=1\); hence for any \((\xi,\zeta)\in\ell^2(J)^n\oplus\ell^2(J)\), \(\|L_{\mathrm{I}}^{\pm 1}(\xi,\zeta)\|^2=\|\xi\mp u\zeta\|^2+\|\zeta\|^2\le(\|\xi\|+\|\zeta\|)^2+\|\zeta\|^2\le 3(\|\xi\|^2+\|\zeta\|^2)\) (since \(2ab+b^2\le a^2+2b^2\implies(a+b)^2+b^2=a^2+2ab+2b^2\le 2a^2+3b^2\le 3(a^2+b^2)\)), giving \(\|L_{\mathrm{I}}(J)\|\le\sqrt 3\), \(\|L_{\mathrm{I}}(J)^{-1}\|\le\sqrt 3\), and symmetrically \(\|R_{\mathrm{I}}(J)\|\le\sqrt 3\) and \(\|R_{\mathrm{I}}(J)^{-1}\|\le\sqrt 3\).
- **Type II (Inversion elimination):** For an existing matrix \(M\in M_n(\mathbb ZF_r)\), an index \(i\in\{1,\ldots,r\}\), a sign \(\epsilon\in\{\pm 1\}\), and standard basis columns \(e_p,e_q\in\mathbb Z^n\), replace \(M+\epsilon E_{p,q}x_i^{-1}\in M_n(\mathbb ZF_r)\) by
  \[
   M'':=\begin{pmatrix}M&-\epsilon e_p\\ e_q^{\mathsf T}&x_i\end{pmatrix}\in M_{n+1}(\mathbb ZF_r),
  \]
  which uses only the positive generator \(x_i\).
  Setting \(L_{\mathrm{II}}:=\begin{pmatrix}I_n&\epsilon e_p x_i^{-1}\\ 0&1\end{pmatrix}\) and \(R_{\mathrm{II}}:=\begin{pmatrix}I_n&0\\ -x_i^{-1}e_q^{\mathsf T}&x_i^{-1}\end{pmatrix}=\begin{pmatrix}I_n&0\\ 0&x_i^{-1}\end{pmatrix}\begin{pmatrix}I_n&0\\ -e_q^{\mathsf T}&1\end{pmatrix}\) in \(M_{n+1}(\mathbb ZF_r)\) (with inverses \(L_{\mathrm{II}}^{-1}=\begin{pmatrix}I_n&-\epsilon e_p x_i^{-1}\\ 0&1\end{pmatrix}\) and \(R_{\mathrm{II}}^{-1}=\begin{pmatrix}I_n&0\\ e_q^{\mathsf T}&1\end{pmatrix}\begin{pmatrix}I_n&0\\ 0&x_i\end{pmatrix}\)), block multiplication gives
  \[
   L_{\mathrm{II}} M'' R_{\mathrm{II}}=\operatorname{diag}\bigl(M+\epsilon E_{p,q}x_i^{-1},\,1\bigr),
   \tag{17}
  \]
  and unitarity of \(\lambda_J(g_i)\) again yields \(\|L_{\mathrm{II}}(J)\|\le\sqrt 3\), \(\|L_{\mathrm{II}}(J)^{-1}\|\le\sqrt 3\), \(\|R_{\mathrm{II}}(J)\|\le\sqrt 3\), and \(\|R_{\mathrm{II}}(J)^{-1}\|\le\sqrt 3\).

Applying Type I repeatedly \(\sum_{\alpha=1}^S(\ell_\alpha-1)\) times splits every nonidentity word \(w_\alpha\) of length \(\ell_\alpha\ge 2\) into \(\ell_\alpha\) entries of word length \(1\) in \(\{x_1^{\pm 1},\ldots,x_r^{\pm 1}\}\), producing a matrix \(B_1\in M_{k_1}(\mathbb ZF_r)\) of the form \(C_0+\sum_{i=1}^r(C_i^+ x_i+C_i^- x_i^{-1})\) in which the total \(\ell^1\)-weight of \(\sum_{i=1}^r C_i^- x_i^{-1}\) equals the total number \(N_-\le\sum_{\alpha=1}^S\ell_\alpha\) of negative-exponent letters across \(w_1,\ldots,w_S\).
Applying Type II \(N_-\) times removes every negative-exponent term and yields \(\widehat B=A_0+\sum_{i=1}^r A_i x_i\in M_k(\mathbb ZF_r)\) with \(A_0,A_1,\ldots,A_r\in M_k(\mathbb Z)\).
The total number of steps satisfies \(N_{\mathrm{steps}}=\sum_{\alpha=1}^S(\ell_\alpha-1)+N_-\le 2\sum_{\alpha=1}^S\ell_\alpha\le 2L(B_0)S\le 2L(B_0)\|B_0\|_{\ell^1}\), proving (1), and each step replaces one monomial of \(\ell^1\)-weight \(1\) by three monomials of \(\ell^1\)-weight \(1\), so \(\|\widehat B\|_{\ell^1}=\|B_0\|_{\ell^1}+2N_{\mathrm{steps}}\le(4L(B_0)+1)\|B_0\|_{\ell^1}\) (for \(B_0=0\) or \(L(B_0)=0\), \(N_{\mathrm{steps}}=0\) and \(\widehat B=B_0\)).
At each step \(M\mapsto\widetilde M\in\{M',M''\}\) of size \(n+1\le k\), note that \(\operatorname{diag}(\lambda_J(M(J)),1)\) has the same kernel dimension as \(\lambda_J(M(J))\), regular rank \(\operatorname{rk}_J(\lambda_J(M(J)))+1\), and the same omitted-zero logarithmic determinant \(\mathcal P_J(\lambda_J(M(J)))\) because the added eigenvalue \(1\) contributes \(\log 1=0\).
Applying (15) to (16) and (17) therefore preserves \(\nu_J\) at every step, increases \(\operatorname{rk}_J\) by \(1\) at every step, and changes \(\mathcal P_J\) by at most \(\operatorname{rk}_J(\lambda_J(\widetilde M(J)))\log(\sqrt 3\cdot\sqrt 3)\le k\log 3\) per step; summing over the \(N_{\mathrm{steps}}\le 2L(B_0)\|B_0\|_{\ell^1}\) steps establishes (3) and (4).

### Free-product associativity and second-order selfadjoint resolvent Taylor expansion

Turning to the free unitary Brownian liberation setting, let \((\mathcal M,\tau)=(\mathcal N(G),\tau_G)*(\mathcal N_1,\tau_1)*\cdots*(\mathcal N_r,\tau_r)\) as in the statement.
Because \(\tau_G\) and \(\tau_1,\ldots,\tau_r\) are faithful normal tracial states, their free-product trace \(\tau\) on \(\mathcal M\) is a faithful normal tracial state.
Fix \(t\ge 0\) and \(\delta>0\), put \(V_i(\delta):=U_i(t+\delta)U_i(t)^*\in\mathcal U(\mathcal N_i)\), and set \(\mathcal N_{i,\le t}:=W^*(\{U_i(s):0\le s\le t\})\subseteq\mathcal N_i\) and \(\mathcal M_{\le t}:=W^*\bigl(\mathcal N(G)\cup\bigcup_{i=1}^r\mathcal N_{i,\le t}\bigr)\subseteq\mathcal M\).
Within each factor \((\mathcal N_i,\tau_i)\), stationary free left increments give free independence of \(\mathcal N_{i,\le t}\) and \(W^*(V_i(\delta))\), so every alternating centered product in \(\mathcal N_{i,\le t}\) and \(W^*(V_i(\delta))\) has \(\tau_i\)-trace zero and belongs to \(\mathcal N_i\cap\ker\tau_i\).
In the joint free product \((\mathcal M,\tau)\), grouping adjacent factors belonging to the same free factor among \(\mathcal N(G),\mathcal N_1,\ldots,\mathcal N_r\) shows that \(\mathcal M_{\le t},W^*(V_1(\delta)),\ldots,W^*(V_r(\delta))\) are mutually freely independent in \((\mathcal M,\tau)\).
Consequently, for any centered elements \(z_i\in W^*(V_i(\delta))\cap\ker\tau\) and \(w_j\in W^*(V_j(\delta))\cap\ker\tau\) (\(1\le i,j\le r\)) and any \(x,y\in\mathcal M_{\le t}\), writing \(x=\tau(x)1+x^\circ\) and \(y=\tau(y)1+y^\circ\) with \(x^\circ,y^\circ\in\mathcal M_{\le t}\cap\ker\tau\) gives \(\tau(x^\circ z_i y^\circ w_j)=0\); when \(i\ne j\), mutual freeness also gives \(\tau(z_i w_j)=\tau(z_i y^\circ w_j)=\tau(x^\circ z_i w_j)=0\), while when \(i=j\), writing \(w_i z_i=\tau(w_i z_i)1+(w_i z_i)^\circ\) gives \(\tau(z_i y^\circ w_i)=\tau((w_i z_i)^\circ y^\circ)+\tau(w_i z_i)\tau(y^\circ)=0\) and similarly \(\tau(x^\circ z_i w_i)=0\).
Thus \(\tau(x z_i y w_j)=\delta_{ij}\tau(x)\tau(y)\tau(z_i w_i)\), and summing over matrix entries in \(M_{2k}(\mathbb C)\) yields, for all \(X,Y\in M_{2k}(\mathcal M_{\le t})\) (with \(E_{2k}:=\operatorname{id}_{M_{2k}}\otimes\tau\)),
\[
 (\operatorname{Tr}_{2k}\otimes\tau)\Bigl(X(I_{2k}\otimes z_i)Y(I_{2k}\otimes w_j)\Bigr)
  =\delta_{ij}\,\tau(z_i w_i)\,\operatorname{Tr}_{2k}\bigl(E_{2k}(X)\,E_{2k}(Y)\bigr).
 \tag{18}
\]

Next, by faithfulness of \(\tau_i\), the distribution-preserving isomorphism between \(W^*(V_i(\delta))\) and \(W^*(U_i(\delta))\) is isometric in operator norm, so \(\|V_i(\delta)-1\|=\|U_i(\delta)-1\|\) is independent of \(t\ge 0\).
By [Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion), there exist \(\delta_*>0\) and \(C_*<\infty\) depending only on the law family \((\nu_\delta)\) such that \(\|V_i(\delta)-1\|=\|U_i(\delta)-1\|\le C_*\sqrt\delta\) for all \(0<\delta\le\delta_*\) and all \(t\ge 0\), while \(\tau(V_i(\delta))=e^{-\delta/2}=1-\frac{\delta}{2}+O(\delta^2)\).
Moreover, applying Proposition 1.4 of [Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) to the word \(U_i(\delta)^2\) compares \(\tau(V_i(\delta)^2)=\tau(U_i(\delta)^2)\) up to \(O(\delta^2)\) with \(\tau\bigl((1-\frac{\delta}{2}+\mathrm i\sqrt\delta\,S)^2\bigr)=(1-\frac{\delta}{2})^2-\delta\tau(S^2)=1-2\delta+\frac{\delta^2}{4}\) for a variance-one semicircular element \(S\), giving \(\tau(V_i(\delta)^2)=1-2\delta+O(\delta^2)\).
Setting \(z_i(\delta):=V_i(\delta)-e^{-\delta/2}1\in W^*(V_i(\delta))\cap\ker\tau\) therefore gives, uniformly in \(t\ge 0\) as \(\delta\downarrow 0^+\),
\[
 \begin{aligned}
  V_i(\delta)-1&=-\frac{\delta}{2}1+z_i(\delta)+O(\delta^2),\qquad
  \|z_i(\delta)\|=O(\sqrt\delta),\\
  \tau\bigl(z_i(\delta)^2\bigr)&=\tau\bigl(V_i(\delta)^2\bigr)-e^{-\delta}=-\delta+O(\delta^2),\qquad
  \tau\bigl(z_i(\delta)z_i(\delta)^*\bigr)=1-e^{-\delta}=\delta+O(\delta^2).
 \end{aligned}
 \tag{19}
\]

To expand \(\Psi_\varepsilon\) via selfadjoint resolvents, form the Hermitian doubling
\[
 \mathcal H(t):=\begin{pmatrix}0&B(t)\\ B(t)^*&0\end{pmatrix}
  =\mathcal A_0\otimes 1+\sum_{i=1}^r\Bigl(\mathcal A_i\widetilde U_i(t)+\widetilde U_i(t)^*\mathcal A_i^*\Bigr)
  \in M_{2k}(\mathcal M),
 \tag{20}
\]
where \(\mathcal A_0:=\begin{pmatrix}0&A_0\\ A_0^*&0\end{pmatrix}\), \(\mathcal A_i:=\begin{pmatrix}0&A_i\\ 0&0\end{pmatrix}\), and \(\widetilde U_i(t):=I_{2k}\otimes\widetilde g_i(t)\).
Because \(\mathcal H(t)^2=\operatorname{diag}\bigl(B(t)B(t)^*,B(t)^*B(t)\bigr)\) and \(B(t)B(t)^*\) has the same \(\operatorname{tr}\)-moments (and hence the same trace of \(\log(\,\cdot\,+\varepsilon^2 I_k)\)) as \(B(t)^*B(t)\), one has \(\Psi_\varepsilon(t)=\frac{1}{4}(\operatorname{Tr}_{2k}\otimes\tau)\log\bigl(\mathcal H(t)^2+\varepsilon^2 I_{2k}\bigr)\).
For any two selfadjoint operators \(H_0,H_1\in M_{2k}(\mathcal M)\) with \(\Delta:=H_1-H_0\) and any \(\varepsilon>0\), set \(R_j(u):=(H_j-\mathrm i u I_{2k})^{-1}\) for \(u>0\), so \(\|R_j(u)\|\le u^{-1}\) and \(\operatorname{Im}R_j(u)=\operatorname{Re}(-\mathrm i R_j(u))=u(H_j^2+u^2 I_{2k})^{-1}\).
For all real \(x_0,x_1\) in \([-\max(\|H_0\|,\|H_1\|),\max(\|H_0\|,\|H_1\|)]\), elementary integration gives
\[
 \frac{1}{2}\log(x_1^2+\varepsilon^2)-\frac{1}{2}\log(x_0^2+\varepsilon^2)
  =\lim_{\Lambda\rightarrow\infty}\int_\varepsilon^\Lambda\left(\frac{u}{x_0^2+u^2}-\frac{u}{x_1^2+u^2}\right)du
\]
uniformly on compact intervals, so functional calculus and trace linearity give
\[
 \frac{1}{4}(\operatorname{Tr}_{2k}\otimes\tau)\Bigl(\log(H_1^2+\varepsilon^2 I_{2k})-\log(H_0^2+\varepsilon^2 I_{2k})\Bigr)
  =\frac{1}{2}\int_\varepsilon^\infty\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)\Bigl(\mathrm i\bigl(R_1(u)-R_0(u)\bigr)\Bigr)\,du.
\]
Substituting the algebraic resolvent identity \(R_1(u)-R_0(u)=-R_0(u)\Delta R_0(u)+R_0(u)\Delta R_0(u)\Delta R_0(u)-R_1(u)\bigl(\Delta R_0(u)\bigr)^3\) into the integral, note that \(\frac{d}{du}R_0(u)=\mathrm i R_0(u)^2\), so trace cyclicity identifies \((\operatorname{Tr}_{2k}\otimes\tau)(-\mathrm i R_0(u)\Delta R_0(u))=-\frac{d}{du}(\operatorname{Tr}_{2k}\otimes\tau)(R_0(u)\Delta)\) and \((\operatorname{Tr}_{2k}\otimes\tau)(\mathrm i R_0(u)\Delta R_0(u)\Delta R_0(u))=\frac{1}{2}\frac{d}{du}(\operatorname{Tr}_{2k}\otimes\tau)(R_0(u)\Delta R_0(u)\Delta)\), both vanishing at \(u=\infty\) since \(\|R_0(u)\|\le u^{-1}\), while the cubic remainder has operator norm at most \(u^{-4}\|\Delta\|^3\) and integrates on \([\varepsilon,\infty)\) to at most \(\frac{1}{3\varepsilon^3}\|\Delta\|^3\).
Since \((\operatorname{Tr}_{2k}\otimes\tau)(I_{2k})=2k\), multiplying by \(\frac{1}{2}\) yields the unconditional estimate
\[
 \left|\frac{1}{4}(\operatorname{Tr}_{2k}\otimes\tau)\Bigl(\log(H_1^2+\varepsilon^2 I_{2k})-\log(H_0^2+\varepsilon^2 I_{2k})\Bigr)
       -\frac{1}{2}\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)\bigl(R_0(\varepsilon)\Delta\bigr)
       +\frac{1}{4}\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)\bigl(R_0(\varepsilon)\Delta R_0(\varepsilon)\Delta\bigr)\right|
  \le\frac{k}{3\varepsilon^3}\|\Delta\|^3.
 \tag{21}
\]

### Proof of the five-term drift formula and asymptotic free-group reduction

Fix \(\varepsilon>0\), \(t\ge 0\), and \(0<\delta\le\delta_*\), and apply (21) with \(H_0=\mathcal H(t)\), \(H_1=\mathcal H(t+\delta)\), and \(\mathcal R_+(t):=R_0(\varepsilon)=(\mathcal H(t)-\mathrm i\varepsilon I_{2k})^{-1}\).
Direct block multiplication verifies
\[
 \mathcal R_+(t)
  =\begin{pmatrix}
     \mathrm i\varepsilon D_{*,\varepsilon}(t) & B(t)D_\varepsilon(t)\\
     B(t)^*D_{*,\varepsilon}(t) & \mathrm i\varepsilon D_\varepsilon(t)
    \end{pmatrix},
 \tag{22}
\]
since \(B(t)D_\varepsilon(t)=D_{*,\varepsilon}(t)B(t)\) and \(B(t)^*B(t)D_\varepsilon(t)=I_k-\varepsilon^2 D_\varepsilon(t)\).
Using \(\widetilde g_i(t+\delta)=V_i(\delta)\widetilde g_i(t)\) and (19), we decompose \(\Delta(\delta):=\mathcal H(t+\delta)-\mathcal H(t)\) as
\[
 \Delta(\delta)=-\frac{\delta}{2}\bigl(\mathcal H(t)-\mathcal A_0\otimes 1\bigr)+\Delta_0(\delta)+O(\delta^2),
 \qquad
 \Delta_0(\delta):=\sum_{i=1}^r\bigl(M_i(\delta)+M_i(\delta)^*\bigr),
\]
where \(M_i(\delta):=\mathcal A_i\bigl(I_{2k}\otimes z_i(\delta)\bigr)\widetilde U_i(t)\) and \(\|\Delta(\delta)\|=O(\sqrt\delta)\) uniformly in \(t\ge 0\).
Hence \(\frac{k}{3\varepsilon^3}\|\Delta(\delta)\|^3=O_\varepsilon(\delta^{3/2})\).

For the linear term \(\frac{1}{2}\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)(\mathcal R_+(t)\Delta(\delta))\), note that \(\tau(z_i(\delta))=0\) and free independence of \(W^*(V_i(\delta))\) from \(\mathcal M_{\le t}\) make \((\operatorname{Tr}_{2k}\otimes\tau)(\mathcal R_+(t)\Delta_0(\delta))=0\), leaving
\[
 -\frac{\delta}{4}\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)\Bigl(\mathcal R_+(t)\bigl(\mathcal H(t)-\mathcal A_0\otimes 1\bigr)\Bigr)+O_\varepsilon(\delta^2).
\]
From (22), \(\operatorname{Re}\mathcal R_+(t)=\begin{pmatrix}0&B(t)D_\varepsilon(t)\\ B(t)^*D_{*,\varepsilon}(t)&0\end{pmatrix}\), so \(\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)(\mathcal R_+(t)\mathcal H(t))=2(\operatorname{Tr}_k\otimes\tau)(B(t)^*B(t)D_\varepsilon(t))=2k-2\varepsilon^2\operatorname{Tr}_k(E_k(D_\varepsilon(t)))\), while \(\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)(\mathcal R_+(t)(\mathcal A_0\otimes 1))=2\operatorname{Re}\operatorname{Tr}_k(E_k(D_\varepsilon(t)B(t)^*)A_0)\).
Multiplying by \(-\frac{\delta}{4}\) produces the first three terms of (7) multiplied by \(\delta\).

For the quadratic term \(-\frac{1}{4}\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)(\mathcal R_+(t)\Delta(\delta)\mathcal R_+(t)\Delta(\delta))\), since \(\|\Delta(\delta)-\Delta_0(\delta)\|=O(\delta)\) and \(\|\Delta_0(\delta)\|=O(\sqrt\delta)\), replacing both factors \(\Delta(\delta)\) by \(\Delta_0(\delta)\) introduces an error \(O_\varepsilon(\delta^{3/2})\).
Expanding \(\Delta_0(\delta)=\sum_{i=1}^r(M_i(\delta)+M_i(\delta)^*)\) and applying trace cyclicity together with (18) and the covariances \(\tau(z_i(\delta)^2)=-\delta+O(\delta^2)\), \(\tau((z_i(\delta)^*)^2)=-\delta+O(\delta^2)\), and \(\tau(z_i(\delta)z_i(\delta)^*)=\delta+O(\delta^2)\) from (19) kills all \(i\ne j\) cross terms and evaluates \(-\frac{1}{4}\operatorname{Re}(\operatorname{Tr}_{2k}\otimes\tau)(\mathcal R_+(t)\Delta_0(\delta)\mathcal R_+(t)\Delta_0(\delta))\) up to \(O_\varepsilon(\delta^2)\) as \(\delta\) times
\[
 \begin{aligned}
  &\sum_{i=1}^r\Biggl[
    -\frac{1}{2}\operatorname{Re}\operatorname{Tr}_{2k}\Bigl(E_{2k}\bigl(\mathcal A_i^*\mathcal R_+(t)\mathcal A_i\bigr)\,E_{2k}\bigl(\widetilde U_i(t)\mathcal R_+(t)\widetilde U_i(t)^*\bigr)\Bigr)\\
  &\qquad\quad+\frac{1}{4}\operatorname{Re}\operatorname{Tr}_{2k}\Bigl(\bigl[E_{2k}\bigl(\widetilde U_i(t)\mathcal R_+(t)\mathcal A_i\bigr)\bigr]^2\Bigr)
    +\frac{1}{4}\operatorname{Re}\operatorname{Tr}_{2k}\Bigl(\bigl[E_{2k}\bigl(\mathcal A_i^*\mathcal R_+(t)\widetilde U_i(t)^*\bigr)\bigr]^2\Bigr)
   \Biggr].
 \end{aligned}
 \tag{23}
\]
Using (22) and \(\mathcal A_i=\begin{pmatrix}0&A_i\\ 0&0\end{pmatrix}\):
- \(\mathcal A_i^*\mathcal R_+(t)\mathcal A_i=\operatorname{diag}\bigl(0,\mathrm i\varepsilon A_i^* D_{*,\varepsilon}(t)A_i\bigr)\), while traciality \(\tau(\widetilde g_i(t)(D_\varepsilon(t))_{ab}\widetilde g_i(t)^*)=\tau((D_\varepsilon(t))_{ab})\) gives the \((2,2)\) block of \(E_{2k}(\widetilde U_i(t)\mathcal R_+(t)\widetilde U_i(t)^*)\) as \(\mathrm i\varepsilon E_k(D_\varepsilon(t))\); multiplying \(-\frac{1}{2}(\mathrm i\varepsilon)(\mathrm i\varepsilon)=+\frac{\varepsilon^2}{2}\) gives the fourth term of (7).
- \(\widetilde U_i(t)\mathcal R_+(t)\mathcal A_i=\begin{pmatrix}0&\mathrm i\varepsilon(I_k\otimes\widetilde g_i(t))D_{*,\varepsilon}(t)A_i\\ 0&(I_k\otimes\widetilde g_i(t))B(t)^*D_{*,\varepsilon}(t)A_i\end{pmatrix}\) is block upper-triangular with \((2,2)\) block expectations \(Q_i(t):=E_k\bigl((I_k\otimes\widetilde g_i(t))B(t)^*D_{*,\varepsilon}(t)\bigr)A_i\in M_k(\mathbb C)\), while \(\mathcal A_i^*\mathcal R_+(t)\widetilde U_i(t)^*=\begin{pmatrix}0&0\\ \mathrm i\varepsilon A_i^* D_{*,\varepsilon}(t)(I_k\otimes\widetilde g_i(t)^*)&A_i^* B(t)D_\varepsilon(t)(I_k\otimes\widetilde g_i(t)^*)\end{pmatrix}\) is block lower-triangular whose \((2,2)\) block expectation equals \(Q_i(t)^*\) because \((B(t)D_\varepsilon(t))^*=(D_{*,\varepsilon}(t)B(t))^*=B(t)^*D_{*,\varepsilon}(t)\).
  Since \(\operatorname{Re}\operatorname{Tr}_k((Q_i(t)^*)^2)=\operatorname{Re}\overline{\operatorname{Tr}_k(Q_i(t)^2)}=\operatorname{Re}\operatorname{Tr}_k(Q_i(t)^2)\), the last two terms of (23) combine into \(\frac{1}{2}\sum_{i=1}^r\operatorname{Re}\operatorname{Tr}_k(Q_i(t)^2)\), matching the fifth term of (7).

Denote the right-hand side of (7) by \(G_\varepsilon(t)\).
We have shown \(\Psi_\varepsilon(t+\delta)-\Psi_\varepsilon(t)=\delta G_\varepsilon(t)+O_\varepsilon(\delta^{3/2})\) uniformly in \(t\ge 0\) for \(0<\delta\le\delta_*\).
Because \(\|U_i(t')-U_i(t)\|=\|U_i(\max(t,t'))U_i(\min(t,t'))^*-1\|=O(\sqrt{|t'-t|})\), the maps \(t\mapsto B(t)\), \(t\mapsto D_\varepsilon(t)\), and \(t\mapsto D_{*,\varepsilon}(t)\) are operator-norm continuous on \([0,\infty)\), and \(E_k\) is norm-contractive, so \(t\mapsto G_\varepsilon(t)\) is continuous on \([0,\infty)\).
At every \(t\ge 0\), the right derivative of \(\Psi_\varepsilon\) equals \(G_\varepsilon(t)\); at every \(t>0\), for \(0<\delta<\min(t,\delta_*)\) the uniform estimate applied at \(t-\delta\) gives \(\frac{\Psi_\varepsilon(t)-\Psi_\varepsilon(t-\delta)}{\delta}=G_\varepsilon(t-\delta)+O_\varepsilon(\delta^{1/2})\rightarrow G_\varepsilon(t)\) as \(\delta\downarrow 0^+\).
Thus \(\Psi_\varepsilon\in C^1([0,\infty))\) with \(\Psi_\varepsilon'(t)=G_\varepsilon(t)\), proving assertion 1.

For assertion 2, at \(t=0\) one has \(U_i(0)=1\) and \(\widetilde g_i(0)=\lambda_G(g_i)\in\mathcal N(G)\), while \(\tau|_{\mathcal N(G)}=\tau_G\), giving \(\Psi_\varepsilon(0)=\frac{1}{2}\operatorname{tr}_G\log(\lambda_G(B(G))^*\lambda_G(B(G))+\varepsilon^2 I_k)\).
As \(t\rightarrow\infty\), Proposition 1.6 of [Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) gives a density \(p_t\) of \(\nu_t\) with \(\|p_t-1\|_\infty\le 2e^{-\alpha t}\rightarrow 0\) (for fixed \(0<\alpha<1/2\)), so \(\lim_{t\rightarrow\infty}\tau(U_i(t)^n)=\int_{\mathbb T}\zeta^n\,dm(\zeta)=\delta_{n,0}\) for every \(n\in\mathbb Z\) and \(1\le i\le r\).
Let \(\pi_t:\mathbb CF_r\rightarrow\mathcal M\) be the unital \(*\)-homomorphism sending \(x_i\mapsto\widetilde g_i(t)\).
Because \(\mathcal N(G),W^*(U_1(t)),\ldots,W^*(U_r(t))\) are mutually freely independent in \((\mathcal M,\tau)\) for every \(t\ge 0\), for each word \(w\in F_r\) the value \(\tau(\pi_t(w))\) is a fixed universal polynomial in the scalar moments \(\{\tau(U_i(t)^n):1\le i\le r,\ |n|\le|w|\}\) and the fixed group traces \(\{\tau_G(\lambda_G(h)):h\in G\}\).
Sending \(t\rightarrow\infty\) in that finite polynomial identifies \(\lim_{t\rightarrow\infty}\tau(\pi_t(w))\) with \(\tau_{G*F_r}(\pi_{\mathrm{Haar}}(w))\), where \(u_i:=\lambda_{G*F_r}(x_i)\) are free Haar unitaries free from \(\mathcal N(G)\) in \(\mathcal N(G*F_r)\) and \(\pi_{\mathrm{Haar}}(x_i):=u_i\lambda_{G*F_r}(g_i)\).
By assertion 1 of [C635](Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit), \((u_1\lambda_{G*F_r}(g_1),\ldots,u_r\lambda_{G*F_r}(g_r))\) is mapped onto \((u_1,\ldots,u_r)\) by a trace-preserving \(*\)-automorphism of \(\mathcal N(G*F_r)\), whence \(\lim_{t\rightarrow\infty}\tau(\pi_t(w))=\tau_{F_r}(\lambda_{F_r}(w))\) for every \(w\in F_r\).
Consequently \(\lim_{t\rightarrow\infty}(\operatorname{Tr}_k\otimes\tau)((B(t)^*B(t))^s)=\operatorname{tr}_{F_r}((\lambda_{F_r}(B)^*\lambda_{F_r}(B))^s)\) for every integer \(s\ge 0\); since \(\|B(t)\|\le\|A_0\|+\sum_{i=1}^r\|A_i\|=:M_B\) for all \(t\ge 0\) and \(\|\lambda_{F_r}(B)\|\le M_B\), uniform Weierstrass polynomial approximation of \(u\mapsto\frac{1}{2}\log(u+\varepsilon^2)\) on \([0,M_B^2]\) yields (8), and \(\Psi_\varepsilon(T)-\Psi_\varepsilon(0)=\int_0^T\Psi_\varepsilon'(t)\,dt\) from assertion 1 gives \(\Psi_{\varepsilon,\infty}-\Psi_\varepsilon(0)=\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt\).

Finally, assume \(A_0,A_1,\ldots,A_r\in M_k(\mathbb Z)\).
For every \(\varepsilon>0\) and \(J\in\{G,F_r\}\), write \(\widetilde\Psi_{\varepsilon,J}(Y):=\int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_{\lambda_J(Y)}(t)\), so that \(\Psi_\varepsilon(0)=\nu_G(\lambda_G(B(G)))\log\varepsilon+\widetilde\Psi_{\varepsilon,G}(B(G))\) and \(\Psi_{\varepsilon,\infty}=\nu_{F_r}(\lambda_{F_r}(B))\log\varepsilon+\widetilde\Psi_{\varepsilon,F_r}(B)\).
Subtracting these decompositions gives
\[
 \widetilde\Psi_{\varepsilon,G}\bigl(B(G)\bigr)
  =\widetilde\Psi_{\varepsilon,F_r}(B)-\bigl(\Psi_{\varepsilon,\infty}-\Psi_\varepsilon(0)\bigr)
   +\bigl(\nu_{F_r}(\lambda_{F_r}(B))-\nu_G(\lambda_G(B(G)))\bigr)\log\varepsilon.
 \tag{24}
\]
Because the free group \(F_r\) is bi-orderable, [C551](Yin_C_A0551_v1.md#statement) gives \(\mathcal P_{F_r}(\lambda_{F_r}(B))\ge 0\) for every integral matrix \(B\in M_k(\mathbb ZF_r)\), and \(\frac{1}{2}\log(t^2+\varepsilon^2)>\log t\) on \((0,\infty)\) implies \(\widetilde\Psi_{\varepsilon,F_r}(B)\ge\mathcal P_{F_r}(\lambda_{F_r}(B))\ge 0\).
If \(\nu_G(\lambda_G(B(G)))\ge\nu_{F_r}(\lambda_{F_r}(B))\) and \(\varepsilon\in(0,1]\), then \(\log\varepsilon\le 0\) makes \(\bigl(\nu_{F_r}(\lambda_{F_r}(B))-\nu_G(\lambda_G(B(G)))\bigr)\log\varepsilon\ge 0\), so (24) and \(\Psi_{\varepsilon,\infty}-\Psi_\varepsilon(0)=\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt\) yield (9).
Splitting \((0,M_B]=(0,1]\sqcup(1,M_B]\) (with \(\frac{1}{2}\log(t^2+\varepsilon^2)=\frac{1}{2}\log(t^2+1)-\frac{1}{2}\log\frac{t^2+1}{t^2+\varepsilon^2}\) on \((0,1]\)), dominated convergence on \((1,M_B]\) and monotone convergence on \((0,1]\) give \(\lim_{\varepsilon\downarrow 0^+}\widetilde\Psi_{\varepsilon,J}(Y)=\mathcal P_J(\lambda_J(Y))\) in \([-\infty,\infty)\), so taking \(\limsup_{\varepsilon\downarrow 0^+}\) in (9) establishes (10).
When \(\nu_G(\lambda_G(B(G)))=\nu_{F_r}(\lambda_{F_r}(B))\), the \(\log\varepsilon\) term in (24) vanishes identically, giving \(\lim_{T\rightarrow\infty}\int_0^T\Psi_\varepsilon'(t)\,dt=\widetilde\Psi_{\varepsilon,F_r}(B)-\widetilde\Psi_{\varepsilon,G}(B(G))\) for all \(\varepsilon>0\).
Because \(\widetilde\Psi_{\varepsilon,F_r}(B)\downarrow\mathcal P_{F_r}(\lambda_{F_r}(B))\in[0,\infty)\) and \(\widetilde\Psi_{\varepsilon,G}(B(G))\downarrow\mathcal P_G(\lambda_G(B(G)))\in[-\infty,\infty)\) monotonically on \((0,1]\) (up to the bounded \((1,M_B]\) contribution bounded by \(\frac{k}{2}\log(M_B^2+1)\)), \(\mathcal P_G(\lambda_G(B(G)))>-\infty\) holds if and only if (11) holds.

## Current assessment

[Selected decision](#decision-reviewed-linearization-and-free-ito-drift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:35 |
| status | open |
| reason | The positive-generator degree-one integral companion linearization and the exact five-term partial-trace free-Itô resolvent drift formula along free unitary Brownian liberation are complete and await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive-generator degree-one integral companion linearization (1)–(4) and exact partial-trace free-Itô resolvent drift formula, asymptotic free-group limit, and determinant-class criteria (5)–(11). |
| argument | [Argument](#argument) | Two-sided omitted-zero determinant multiplier bounds (12)–(15), Type I/II single-coordinate integral linearizations (16)–(17), free-product increment covariance contraction (18)–(19), selfadjoint resolvent Taylor integral (20)–(21), five-term block-partial-trace evaluation (22)–(23), and free-group endpoint limit (24). |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral-projection dimension inequality (4) for bounded operators in finite tracial von Neumann algebras. |
| dependency | [Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) | Existence, stationary free left increments, \(O(\sqrt t)\) operator-norm increment bound, Proposition 1.4 small-time moment expansion, and Proposition 1.6 exponential density convergence to Haar measure for unitary multiplicative free Brownian motion. |
| dependency | [C635](Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit) | Trace-preserving \(*\)-automorphism identifying \((u_1\lambda_{G*F_r}(g_1),\ldots,u_r\lambda_{G*F_r}(g_r))\) with free Haar unitaries \((u_1,\ldots,u_r)\) in \(\mathcal N(G*F_r)\). |
| dependency | [C551](Yin_C_A0551_v1.md#statement) | Nonnegativity \(\mathcal P_{F_r}(\lambda_{F_r}(B))\ge 0\) for all square integral group-ring matrices over bi-orderable free groups \(F_r\). |
| support | [Luc22-U001](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero logarithmic determinant and unnormalized matrix-trace conventions matching [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract). |

### Decision reviewed-linearization-and-free-ito-drift

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:58 |
| status | proved |
| reason | Independent whole-proof review verified the positive-generator degree-one integral companion linearization, the five-term partial-trace free-Itô resolvent drift formula, all displays (1)–(24), and every cited dependency interface without mathematical defect. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive-generator degree-one integral companion linearization (1)–(4) and exact partial-trace free-Itô resolvent drift formula, asymptotic free-group limit, and determinant-class criteria (5)–(11). |
| argument | [Argument](#argument) | Two-sided omitted-zero determinant multiplier bounds (12)–(15), Type I/II single-coordinate integral linearizations (16)–(17), free-product increment covariance contraction (18)–(19), selfadjoint resolvent Taylor integral (20)–(21), five-term block-partial-trace evaluation (22)–(23), and free-group endpoint limit (24). |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral-projection dimension inequality (4) for bounded operators in finite tracial von Neumann algebras. |
| dependency | [Voi99-U002](../audits/literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) | Existence, stationary free left increments, \(O(\sqrt t)\) operator-norm increment bound, Proposition 1.4 small-time moment expansion, and Proposition 1.6 exponential density convergence to Haar measure for unitary multiplicative free Brownian motion. |
| dependency | [C635](Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit) | Trace-preserving \(*\)-automorphism identifying \((u_1\lambda_{G*F_r}(g_1),\ldots,u_r\lambda_{G*F_r}(g_r))\) with free Haar unitaries \((u_1,\ldots,u_r)\) in \(\mathcal N(G*F_r)\). |
| dependency | [C551](Yin_C_A0551_v1.md#statement) | Nonnegativity \(\mathcal P_{F_r}(\lambda_{F_r}(B))\ge 0\) for all square integral group-ring matrices over bi-orderable free groups \(F_r\). |
| support | [Luc22-U001](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero logarithmic determinant and unnormalized matrix-trace conventions matching [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract). |
| review | [R587](../audits/reviews/Yin_R_A0587_v1.md#finding) | Independent whole-proof review of the fixed candidate, displays (1)–(24), and cited interfaces. |
