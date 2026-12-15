---
author: Yin
---

# Random microstate determinant anti-concentration and CM-field S-unitary complexity lower bounds

This Claim establishes microstate lower-bound criteria for [A0006](../tasks/Yin_T_A0006_v2.md#contract) with direct structural interfaces to [A0007](../tasks/Yin_T_A0007_v3.md#contract), [S34](../strategies/Yin_S_A0034.md#route), [S33](../strategies/Yin_S_A0033.md#route), and [S24](../strategies/Yin_S_A0024.md#route).
It proves that zero-atom upper semicontinuity eliminates the rank-metric hypothesis of [ES05-U001](../audits/literature/ES05/Yin_U001.md#es05-u001) on injective operators, converts positive-probability small-singular-value anti-concentration on random matrix microstates into finite omitted-zero logarithmic determinant lower bounds, and derives an explicit complexity-controlled lower bound matching the logarithmic \(\ell^1\)-norm scaling of [C462](Yin_C_A0462_v1.md#statement) for groups admitting unitary microstates over localized rings of integers of CM or totally real number fields.

## Statement

For any discrete group \(G\), let \(\lambda_G\) be its left regular representation on \(\ell^2(G)\), where the inner product is linear in the first argument.
Let \(\mathcal N(G)=\lambda_G(G)''\) be the group von Neumann algebra equipped with its canonical faithful normal tracial state \(\tau_G(T)=\langle T\delta_e,\delta_e\rangle\).
For integers \(m,k\ge 1\) and any bounded operator matrix \(X\in M_{m,k}(\mathcal N(G))\) acting by column multiplication \(\ell^2(G)^k\rightarrow\ell^2(G)^m\), write \(\operatorname{tr}_G=\operatorname{Tr}_k\otimes\tau_G\) on \(M_k(\mathcal N(G))\) with \(\operatorname{Tr}_k(I_k)=k\), and define the unnormalized von Neumann kernel dimension, regular rank, singular-value spectral measure, and [omitted-zero logarithmic determinant](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) by
\[
 \nu_G(X):=\operatorname{tr}_G\bigl(\mathbf 1_{\{0\}}(|X|)\bigr),\qquad
 \operatorname{rk}_G(X):=k-\nu_G(X),\qquad
 n_X(S):=\operatorname{tr}_G\bigl(\mathbf 1_S(|X|)\bigr)
\]
for Borel \(S\subseteq[0,\infty)\), where \(|X|=(X^*X)^{1/2}\in M_k(\mathcal N(G))\), together with
\[
 L_\pm(X):=\int_{(0,\infty)}\max(0,\pm\log t)\,dn_X(t)\in[0,\infty],\qquad
 \mathcal P_G(X):=L_+(X)-L_-(X)\in[-\infty,\infty).
\]
Set \(\log^+ u:=\max(0,\log u)\) for \(u>0\) and \(\log^+ 0:=0\).
For any integers \(m',k'\ge 1\) and any matrix \(A\in M_{m',k'}(\mathbb C)\), let \(\sigma_1(A)\ge\cdots\ge\sigma_{k'}(A)\ge 0\) be the singular values of \(A\), meaning the nonincreasing square roots of the eigenvalues of \(A^*A\in M_{k'}(\mathbb C)\) repeated with algebraic multiplicity, and define the omitted-zero determinant product
\[
 \det^*(A^*A):=\prod_{s:\,\sigma_s(A)>0}\sigma_s(A)^2\in(0,\infty),
\]
where the empty product equals \(1\) when \(A=0\).
When \(A\in M_{mN,kN}(\mathbb C)\) for an integer \(N\ge 1\), define its column-normalized singular-value Borel measure on \([0,\infty)\) of total mass \(k\) by
\[
 \mu_{|A|}:=\frac{1}{N}\sum_{s=1}^{kN}\delta_{\sigma_s(A)},
\]
so that \(\mu_{|A|}(\{0\})=\frac{1}{N}\dim_{\mathbb C}\ker A\) and \(k-\mu_{|A|}(\{0\})=\frac{1}{N}\operatorname{rank}_{\mathbb C}(A)\).
Write \(\operatorname{tr}_d:=d^{-1}\operatorname{Tr}_d\) for the normalized trace on \(M_d(\mathbb C)\) (\(d\ge 1\)).
For an integer \(r\ge 1\), let \(F_r=\langle x_1,\ldots,x_r\rangle\) be the free group of rank \(r\), and for \(B=\sum_{w\in F_r}B_w w\in M_{m,k}(\mathbb CF_r)\) write \(\|B\|_{\ell^1}:=\sum_{w\in F_r}\sum_{a=1}^m\sum_{b=1}^k |(B_w)_{ab}|\), write \(L(B):=\max\bigl(\{0\}\cup\{|w|:B_w\ne 0\}\bigr)\) for the maximum reduced word length in \(F_r\), and for an \(r\)-tuple \(g_1,\ldots,g_r\in G\) write \(B(G)\in M_{m,k}(\mathbb CG)\) for the image of \(B\) under the marking homomorphism \(x_i\mapsto g_i\).

### Zero-atom upper semicontinuity and omitted-zero microstate bounds

Let \(X\in M_{m,k}(\mathcal N(G))\), let \((N_j)_{j\ge 1}\) be a sequence of positive integers, and let \(X_j\in M_{mN_j,kN_j}(\mathbb C)\) be deterministic matrices satisfying \(M:=\sup_{j\ge 1}\max(1,\|X\|,\|X_j\|)<\infty\) and weak convergence \(\mu_{|X_j|}\Rightarrow n_X\) on \([0,M]\), meaning \(\lim_{j\rightarrow\infty}\int_{[0,M]}f(t)\,d\mu_{|X_j|}(t)=\int_{[0,M]}f(t)\,dn_X(t)\) for every \(f\in C([0,M])\).

1. One has
   \[
    \limsup_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j\le\nu_G(X),\qquad
    \liminf_{j\rightarrow\infty}\frac{1}{N_j}\operatorname{rank}_{\mathbb C}(X_j)\ge\operatorname{rk}_G(X).
    \tag{1}
   \]
   In particular, whenever \(\nu_G(X)=0\), one has \(\lim_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j=0\) and \(\lim_{j\rightarrow\infty}\frac{1}{N_j}\operatorname{rank}_{\mathbb C}(X_j)=k\) without any rank-metric approximation hypothesis.
2. Whenever \(\liminf_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j\ge\nu_G(X)\)—which holds unconditionally whenever \(\nu_G(X)=0\)—one has \(\lim_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j=\nu_G(X)\), \(\lim_{j\rightarrow\infty}\frac{1}{N_j}\operatorname{rank}_{\mathbb C}(X_j)=\operatorname{rk}_G(X)\), every \(\varepsilon\in(0,1]\) satisfies
   \[
    \int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)
     \ge\limsup_{j\rightarrow\infty}\frac{1}{2N_j}\log\det^*(X_j^*X_j),
    \tag{2}
   \]
   and letting \(\varepsilon\downarrow 0^+\) gives
   \[
    \mathcal P_G(X)
     \ge\limsup_{j\rightarrow\infty}\frac{1}{2N_j}\log\det^*(X_j^*X_j)
     \ge\limsup_{j\rightarrow\infty}\frac{1}{2N_j}\log\det(X_j^*X_j),
    \tag{3}
   \]
   with \(\log 0:=-\infty\).

### Positive-probability anti-concentration on random matrix microstates

Let \(X\in M_{m,k}(\mathcal N(G))\) satisfy \(\nu_G(X)=0\), let \((N_j)_{j\ge 1}\) be a sequence of positive integers, and for each \(j\ge 1\) let \(\mathbf X_j:\Omega_j\rightarrow M_{mN_j,kN_j}(\mathbb C)\) be a Borel-measurable random matrix on a probability space \((\Omega_j,\mathcal F_j,\mathbb P_j)\) such that:

- there exists \(M\in[1,\infty)\) with \(\lim_{j\rightarrow\infty}\mathbb P_j(\|\mathbf X_j\|\le M)=1\);
- for every integer \(s\ge 1\), \(\frac{1}{N_j}\operatorname{Tr}_{kN_j}\bigl((\mathbf X_j^*\mathbf X_j)^s\bigr)\rightarrow\operatorname{tr}_G\bigl((X^*X)^s\bigr)\) in \(\mathbb P_j\)-probability as \(j\rightarrow\infty\).

Then the following assertions hold.

1. As \(j\rightarrow\infty\), \(\frac{1}{N_j}\dim_{\mathbb C}\ker\mathbf X_j\rightarrow 0\) in \(\mathbb P_j\)-probability, and for every \(\varepsilon>0\),
   \[
    \frac{1}{2N_j}\log\det\bigl(\mathbf X_j^*\mathbf X_j+\varepsilon^2 I_{kN_j}\bigr)
     \longrightarrow\int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)
    \quad\text{in }\mathbb P_j\text{-probability}.
    \tag{4}
   \]
2. If there exist \(C\in\mathbb R\) and \(\delta_0>0\) such that for infinitely many \(j\ge 1\),
   \[
    \mathbb P_j\Bigl(\frac{1}{2N_j}\log\det^*(\mathbf X_j^*\mathbf X_j)\ge -C\Bigr)\ge\delta_0,
    \tag{5}
   \]
   then \(\mathcal P_G(X)\ge -C>-\infty\).
   In particular, condition (5) holds whenever \(\mathbb P_j\bigl(\frac{1}{2N_j}\log\det(\mathbf X_j^*\mathbf X_j)\ge -C\bigr)\ge\delta_0\) for infinitely many \(j\ge 1\); and when \(\|\mathbf X_j(\omega)\|\le M\) for all \(\omega\in\Omega_j\) and all \(j\ge 1\), the expectation bound \(\limsup_{j\rightarrow\infty}(\mathbb E_j\circ\operatorname{tr}_{kN_j})\log|\mathbf X_j|\ge -C/k\) (where \(|\mathbf X_j|:=(\mathbf X_j^*\mathbf X_j)^{1/2}\) and \(\operatorname{tr}_{kN_j}\log|\mathbf X_j|:=\frac{1}{2kN_j}\log\det(\mathbf X_j^*\mathbf X_j)\in[-\infty,\log M]\)) also implies \(\mathcal P_G(X)\ge -C>-\infty\).
3. If \(g_1,\ldots,g_r\in G\), \(B\in M_{m,k}(\mathbb CF_r)\) satisfies \(\nu_G(B(G))=0\), and \(\mathbf U_j=(U_{j,1},\ldots,U_{j,r}):\Omega_j\rightarrow U(N_j)^r\) are Borel-measurable random unitary tuples such that the random unital \(*\)-homomorphisms \(\pi_{\mathbf U_j}:\mathbb CF_r\rightarrow M_{N_j}(\mathbb C)\) sending \(x_i\mapsto U_{j,i}\) satisfy \(\operatorname{tr}_{N_j}(\pi_{\mathbf U_j}(w))\rightarrow\tau_G(\lambda_G(w(G)))\) in \(\mathbb P_j\)-probability for every \(w\in F_r\), then \(\mathbf X_j:=\pi_{\mathbf U_j}(B)\) satisfies both hypotheses above with \(M=\max(1,\|B\|_{\ell^1})\) and \(X=\lambda_G(B(G))\), so any lower bound of the form (5) yields \(\mathcal P_G(\lambda_G(B(G)))\ge -C>-\infty\).

### CM-field and cyclotomic S-unitary microstate complexity lower bounds

Let \(K\subset\mathbb C\) be an algebraic number field that is either totally real (\(K=K^+\subset\mathbb R\)) or a CM-field, meaning a quadratic extension \(K=K^+(\sqrt{-\alpha})\) of a totally real subfield \(K^+\subset\mathbb R\) for some \(\alpha\in K^+\) satisfying \(\sigma(\alpha)>0\) under every field embedding \(\sigma:K^+\hookrightarrow\mathbb R\).
Set \(d_+:=[K^+:\mathbb Q]\ge 1\), let \(\mathcal O_K\) be the ring of algebraic integers of \(K\), and fix an integer \(q\ge 1\).
Suppose \(g_1,\ldots,g_r\in G\), \((N_j)_{j\ge 1}\) is a sequence of positive integers, and \((U_{j,1},\ldots,U_{j,r})\in\bigl(U(N_j)\cap M_{N_j}(q^{-1}\mathcal O_K)\bigr)^r\) are unitary matrix tuples with common integer denominator \(q\) (so \(qU_{j,i}\in M_{N_j}(\mathcal O_K)\) for all \(j\ge 1\) and \(1\le i\le r\)) such that the unital \(*\)-homomorphisms \(\pi_j:\mathbb CF_r\rightarrow M_{N_j}(\mathbb C)\) sending \(x_i\mapsto U_{j,i}\) satisfy
\[
 \lim_{j\rightarrow\infty}\operatorname{tr}_{N_j}\bigl(\pi_j(w)\bigr)
  =\tau_G\bigl(\lambda_G(w(G))\bigr)
 \qquad(\forall w\in F_r).
 \tag{6}
\]
Then the following assertions hold.

1. Every cyclotomic field \(K=\mathbb Q(\zeta_n)\) (\(n\ge 1\), \(\zeta_n:=\exp(2\pi\mathrm i/n)\)) satisfies the field hypothesis above with \(K^+=\mathbb Q(\zeta_n+\zeta_n^{-1})\) and \(d_+=\max(1,\varphi(n)/2)\).
2. For every \(m,k\ge 1\) and every integral word matrix \(B\in M_{m,k}(\mathbb ZF_r)\) satisfying \(\liminf_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker\pi_j(B)\ge\nu_G(\lambda_G(B(G)))\)—in particular, unconditionally for every \(B\in M_{m,k}(\mathbb ZF_r)\) with \(\nu_G(\lambda_G(B(G)))=0\)—one has
   \[
    \mathcal P_G\bigl(\lambda_G(B(G))\bigr)
     \ge -\operatorname{rk}_G\bigl(\lambda_G(B(G))\bigr)
         \Bigl(d_+\,L(B)\log q+(d_+ - 1)\log^+\|B\|_{\ell^1}\Bigr)
     >-\infty.
    \tag{7}
   \]
3. When \(q=1\) and \(d_+=1\), every matrix in \(U(N_j)\cap M_{N_j}(\mathcal O_K)\) is a monomial matrix whose nonzero entries are roots of unity of order dividing \(4\) or \(6\), and \(\mathcal P_G(\lambda_G(B(G)))\ge 0\) holds for every \(B\in M_{m,k}(\mathbb ZF_r)\) satisfying \(\liminf_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker\pi_j(B)\ge\nu_G(\lambda_G(B(G)))\) (in particular whenever \(\nu_G(\lambda_G(B(G)))=0\)).

## Argument

### Proof of zero-atom upper semicontinuity and omitted-zero microstate bounds

For each integer \(\ell\ge 1\), define \(g_\ell\in C([0,M])\) by \(g_\ell(t):=\max(0,1-\ell t)\).
Because \(\mathbf 1_{\{0\}}(t)\le g_\ell(t)\le 1\) for all \(t\in[0,M]\), every \(j\ge 1\) satisfies
\[
 \frac{1}{N_j}\dim_{\mathbb C}\ker X_j
  =\mu_{|X_j|}(\{0\})
  \le\int_{[0,M]}g_\ell(t)\,d\mu_{|X_j|}(t).
\]
Taking \(\limsup_{j\rightarrow\infty}\) and invoking weak convergence \(\mu_{|X_j|}\Rightarrow n_X\) on \([0,M]\) gives \(\limsup_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j\le\int_{[0,M]}g_\ell(t)\,dn_X(t)\) for every \(\ell\ge 1\).
Since \(0\le g_\ell\le 1\), \(n_X([0,M])=k<\infty\), and \(g_\ell(t)\downarrow\mathbf 1_{\{0\}}(t)\) pointwise on \([0,M]\) as \(\ell\rightarrow\infty\), dominated convergence yields \(\limsup_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j\le n_X(\{0\})=\nu_G(X)\).
Subtracting from \(k=\frac{1}{N_j}(\dim_{\mathbb C}\ker X_j+\operatorname{rank}_{\mathbb C}(X_j))=\nu_G(X)+\operatorname{rk}_G(X)\) gives the second inequality in (1); when \(\nu_G(X)=0\), nonnegativity of \(\dim_{\mathbb C}\ker X_j\) forces \(\lim_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j=0\).

Assume now \(\liminf_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j\ge\nu_G(X)\).
Combining this with (1) gives \(\lim_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker X_j=\nu_G(X)\) and \(\lim_{j\rightarrow\infty}\frac{1}{N_j}\operatorname{rank}_{\mathbb C}(X_j)=\operatorname{rk}_G(X)\).
Fix \(\varepsilon\in(0,1]\) and write \(k_j:=\dim_{\mathbb C}\ker X_j\).
For every \(j\ge 1\), \(\log(\sigma^2+\varepsilon^2)>\log(\sigma^2)\) for each \(\sigma>0\), so
\[
 \begin{aligned}
  \int_{[0,M]}\frac{1}{2}\log(t^2+\varepsilon^2)\,d\mu_{|X_j|}(t)
   &=\frac{k_j}{N_j}\log\varepsilon
     +\frac{1}{2N_j}\sum_{s:\,\sigma_s(X_j)>0}\log\bigl(\sigma_s(X_j)^2+\varepsilon^2\bigr)\\
   &\ge\frac{k_j}{N_j}\log\varepsilon
     +\frac{1}{2N_j}\log\det^*(X_j^*X_j),
 \end{aligned}
 \tag{8}
\]
which holds with equality when \(X_j=0\) since the sum vanishes and \(\log\det^*(0)=\log 1=0\).
Because \(t\mapsto\frac{1}{2}\log(t^2+\varepsilon^2)\) lies in \(C([0,M])\), as \(j\rightarrow\infty\) the left-hand side of (8) converges to
\[
 \int_{[0,M]}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)
  =\nu_G(X)\log\varepsilon
   +\int_{(0,M]}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t),
\]
while \(\lim_{j\rightarrow\infty}\frac{k_j}{N_j}\log\varepsilon=\nu_G(X)\log\varepsilon\).
Subtracting \(\nu_G(X)\log\varepsilon\) from both sides yields (2).

To pass to the limit \(\varepsilon\downarrow 0^+\) in (2), split \((0,M]=(0,1]\sqcup(1,M]\) (with \((1,M]=\varnothing\) if \(M=1\)).
On \((1,M]\), \(0<\log t\le\frac{1}{2}\log(t^2+\varepsilon^2)\le\frac{1}{2}\log(M^2+1)\) for all \(\varepsilon\in(0,1]\), so dominated convergence against the finite measure \(n_X\) gives \(\lim_{\varepsilon\downarrow 0^+}\int_{(1,M]}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)=L_+(X)\in[0,\infty)\).
On \((0,1]\), write
\[
 \frac{1}{2}\log(t^2+\varepsilon^2)
  =\frac{1}{2}\log(t^2+1)-\frac{1}{2}\log\frac{t^2+1}{t^2+\varepsilon^2}.
\]
Here \(0\le\frac{1}{2}\log(t^2+1)\le\frac{1}{2}\log 2\) is integrable against \(n_X\), while as \(\varepsilon\downarrow 0^+\) the nonnegative integrand \(\frac{1}{2}\log\frac{t^2+1}{t^2+\varepsilon^2}\) increases monotonically on \((0,1]\) to \(\frac{1}{2}\log(t^2+1)-\log t\ge 0\); hence monotone convergence yields
\[
 \lim_{\varepsilon\downarrow 0^+}\int_{(0,1]}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)
  =\int_{(0,1]}\log t\,dn_X(t)
  =-L_-(X)\in[-\infty,0].
\]
Adding the two limits gives \(\lim_{\varepsilon\downarrow 0^+}\int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)=\mathcal P_G(X)\), establishing the first inequality in (3).
For every \(j\ge 1\), either \(k_j=0\) and \(\det(X_j^*X_j)=\det^*(X_j^*X_j)>0\), or \(k_j\ge 1\) and \(\log\det(X_j^*X_j)=-\infty\le\log\det^*(X_j^*X_j)\), which yields the second inequality in (3).

### Proof of random-matrix microstate anti-concentration criteria

Assume the hypotheses of the random-matrix section with \(\nu_G(X)=0\) and \(M\ge\max(1,\|X\|)\) (replacing \(M\) by \(\max(M,\|X\|)\) leaves \(\mathbb P_j(\|\mathbf X_j\|\le M)\rightarrow 1\) unchanged).
Let \(h\in C([0,M^2])\) be arbitrary and fix \(\eta>0\).
By the Weierstrass approximation theorem, there exists a polynomial \(P(u)=\sum_{s=0}^D c_s u^s\) such that \(\sup_{u\in[0,M^2]}|h(u)-P(u)|\le\frac{\eta}{3k}\).
On the event \(\mathcal B_j:=\{\|\mathbf X_j\|\le M\}\), the measure \(\mu_{|\mathbf X_j|}\) is supported on \([0,M]\), so every \(\omega\in\mathcal B_j\) satisfies
\[
 \left|\int_{[0,M]}h(t^2)\,d\mu_{|\mathbf X_j(\omega)|}(t)
       -\int_{[0,M]}P(t^2)\,d\mu_{|\mathbf X_j(\omega)|}(t)\right|
  \le k\cdot\frac{\eta}{3k}=\frac{\eta}{3},
\]
and likewise \(\bigl|\int_{[0,M]}h(t^2)\,dn_X(t)-\int_{[0,M]}P(t^2)\,dn_X(t)\bigr|\le\frac{\eta}{3}\) because \(n_X\) is supported on \([0,\|X\|]\subseteq[0,M]\) with total mass \(k\).
At \(s=0\), \(\int_{[0,M]}1\,d\mu_{|\mathbf X_j|}=k=\int_{[0,M]}1\,dn_X\), while for \(1\le s\le D\) the moment hypothesis gives \(\int_{[0,\infty)}t^{2s}\,d\mu_{|\mathbf X_j|}(t)=\frac{1}{N_j}\operatorname{Tr}_{kN_j}((\mathbf X_j^*\mathbf X_j)^s)\rightarrow\operatorname{tr}_G((X^*X)^s)=\int_{[0,M]}t^{2s}\,dn_X(t)\) in \(\mathbb P_j\)-probability.
Hence \(\mathbb P_j\bigl(\bigl|\int_{[0,\infty)}P(t^2)\,d\mu_{|\mathbf X_j|}(t)-\int_{[0,M]}P(t^2)\,dn_X(t)\bigr|>\frac{\eta}{3}\bigr)\rightarrow 0\) as \(j\rightarrow\infty\).
Intersecting with \(\mathcal B_j\) (where \(\mathbb P_j(\Omega_j\setminus\mathcal B_j)\rightarrow 0\)) shows that \(\int_{[0,\infty)}f(t)\,d\mu_{|\mathbf X_j|}(t)\rightarrow\int_{[0,M]}f(t)\,dn_X(t)\) in \(\mathbb P_j\)-probability for every \(f\in C([0,\infty))\) obtained by extending \(t\mapsto h(t^2)\) constantly beyond \(M\).

Applying this first to \(h_\varepsilon(u):=\frac{1}{2}\log(\min(u,M^2)+\varepsilon^2)\in C([0,M^2])\) for any \(\varepsilon>0\), and noting that on \(\mathcal B_j\) one has \(\int_{[0,\infty)}h_\varepsilon(t^2)\,d\mu_{|\mathbf X_j|}(t)=\frac{1}{2N_j}\log\det(\mathbf X_j^*\mathbf X_j+\varepsilon^2 I_{kN_j})\) while \(\nu_G(X)=0\) makes \(\int_{[0,M]}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)=\int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)\), establishes (4).
Applying the same convergence to \(h_{(\ell)}(u):=\max(0,1-\ell\sqrt{\min(u,M^2)})\in C([0,M^2])\) for each integer \(\ell\ge 1\), on \(\mathcal B_j\) one has \(0\le\frac{1}{N_j}\dim_{\mathbb C}\ker\mathbf X_j\le\int_{[0,M]}h_{(\ell)}(t^2)\,d\mu_{|\mathbf X_j|}(t)\).
Given any \(\eta>0\), dominated convergence with \(\nu_G(X)=0\) furnishes \(\ell\ge 1\) such that \(\int_{[0,M]}\max(0,1-\ell t)\,dn_X(t)\le\frac{\eta}{2}\), whence \(\mathbb P_j\bigl(\frac{1}{N_j}\dim_{\mathbb C}\ker\mathbf X_j>\eta\bigr)\le\mathbb P_j(\Omega_j\setminus\mathcal B_j)+\mathbb P_j\bigl(\int_{[0,\infty)}h_{(\ell)}(t^2)\,d\mu_{|\mathbf X_j|}(t)>\eta\bigr)\rightarrow 0\), proving \(\frac{1}{N_j}\dim_{\mathbb C}\ker\mathbf X_j\rightarrow 0\) in \(\mathbb P_j\)-probability.

Now suppose (5) holds along an infinite index set \(J_0\subseteq\mathbb Z_{\ge 1}\) with constants \(C\in\mathbb R\) and \(\delta_0>0\).
Fix any \(\varepsilon\in(0,1]\) and \(\eta>0\), and write \(I(\varepsilon):=\int_{(0,\infty)}\frac{1}{2}\log(t^2+\varepsilon^2)\,dn_X(t)\).
By (4) and \(\frac{1}{N_j}\dim_{\mathbb C}\ker\mathbf X_j\rightarrow 0\) in \(\mathbb P_j\)-probability, the events
\[
 \mathcal E_j:=\left\{\left|\frac{1}{2N_j}\log\det\bigl(\mathbf X_j^*\mathbf X_j+\varepsilon^2 I_{kN_j}\bigr)-I(\varepsilon)\right|\le\eta\right\}
  \cap\left\{\frac{|\log\varepsilon|}{N_j}\dim_{\mathbb C}\ker\mathbf X_j\le\eta\right\}
\]
satisfy \(\lim_{j\rightarrow\infty}\mathbb P_j(\mathcal E_j)=1\).
Choosing \(j\in J_0\) large enough that \(\mathbb P_j(\Omega_j\setminus\mathcal E_j)\le\frac{\delta_0}{2}\), the event \(\mathcal E_j\cap\bigl\{\frac{1}{2N_j}\log\det^*(\mathbf X_j^*\mathbf X_j)\ge -C\bigr\}\) has \(\mathbb P_j\)-measure at least \(\frac{\delta_0}{2}>0\) and is therefore nonempty.
Selecting any \(\omega\) in this intersection and applying inequality (8) to \(X_j=\mathbf X_j(\omega)\) gives
\[
 -C-\eta
  \le\frac{\dim_{\mathbb C}\ker\mathbf X_j(\omega)}{N_j}\log\varepsilon
     +\frac{1}{2N_j}\log\det^*\bigl(\mathbf X_j(\omega)^*\mathbf X_j(\omega)\bigr)
  \le\frac{1}{2N_j}\log\det\bigl(\mathbf X_j(\omega)^*\mathbf X_j(\omega)+\varepsilon^2 I_{kN_j}\bigr)
  \le I(\varepsilon)+\eta.
\]
Letting \(\eta\downarrow 0^+\) gives \(I(\varepsilon)\ge -C\) for every \(\varepsilon\in(0,1]\), and letting \(\varepsilon\downarrow 0^+\) as in the deterministic section yields \(\mathcal P_G(X)\ge -C>-\infty\).

If \(\|\mathbf X_j(\omega)\|\le M\) holds for all \(\omega\in\Omega_j\) and all \(j\ge 1\), then for every fixed \(\varepsilon\in(0,1]\) the random variable \(Y_{j,\varepsilon}:=\frac{1}{2N_j}\log\det(\mathbf X_j^*\mathbf X_j+\varepsilon^2 I_{kN_j})\) takes values in the fixed compact interval \([k\log\varepsilon,\frac{k}{2}\log(M^2+\varepsilon^2)]\) and satisfies \(k\operatorname{tr}_{kN_j}\log|\mathbf X_j|\le Y_{j,\varepsilon}\) pointwise on \(\Omega_j\).
Convergence in probability \(Y_{j,\varepsilon}\rightarrow I(\varepsilon)\) of uniformly bounded random variables implies \(\lim_{j\rightarrow\infty}\mathbb E_j[Y_{j,\varepsilon}]=I(\varepsilon)\) (splitting \(\Omega_j\) into \(\{|Y_{j,\varepsilon}-I(\varepsilon)|\le\eta\}\) and its complement of vanishing probability), so \(\limsup_{j\rightarrow\infty}(\mathbb E_j\circ\operatorname{tr}_{kN_j})\log|\mathbf X_j|\ge -C/k\) gives \(I(\varepsilon)\ge -C\) for all \(\varepsilon\in(0,1]\) and hence \(\mathcal P_G(X)\ge -C\).

For assertion 3 of the random-matrix section, unitarity of \(U_{j,1},\ldots,U_{j,r}\in U(N_j)\) makes \(\pi_{\mathbf U_j}(w)\in U(N_j)\) for every \(w\in F_r\), so \(\|\pi_{\mathbf U_j}(B)(\omega)\|\le\sum_{w\in F_r}\|B_w\|\le\|B\|_{\ell^1}\le\max(1,\|B\|_{\ell^1})=:M\) for all \(\omega\in\Omega_j\).
Moreover, for each integer \(s\ge 1\), \((B^*B)^s=\sum_{w\in F_r}C^{(s)}_w w\in M_k(\mathbb CF_r)\) is a finite sum over \(F_r\), so
\[
 \frac{1}{N_j}\operatorname{Tr}_{kN_j}\Bigl(\bigl(\pi_{\mathbf U_j}(B)^*\pi_{\mathbf U_j}(B)\bigr)^s\Bigr)
  =\sum_{w\in F_r}\operatorname{Tr}_k\bigl(C^{(s)}_w\bigr)\,\operatorname{tr}_{N_j}\bigl(\pi_{\mathbf U_j}(w)\bigr)
  \longrightarrow\sum_{w\in F_r}\operatorname{Tr}_k\bigl(C^{(s)}_w\bigr)\,\tau_G\bigl(\lambda_G(w(G))\bigr)
  =\operatorname{tr}_G\Bigl(\bigl(\lambda_G(B(G))^*\lambda_G(B(G))\bigr)^s\Bigr)
\]
in \(\mathbb P_j\)-probability, verifying both hypotheses.

### Proof of CM-field and cyclotomic S-unitary complexity lower bounds

We first verify assertion 1 for \(K=\mathbb Q(\zeta_n)\) (\(n\ge 1\)).
When \(n\in\{1,2\}\), \(\zeta_n\in\{1,-1\}\), so \(K=K^+=\mathbb Q\subset\mathbb R\) is totally real with \(d_+=1=\max(1,\varphi(n)/2)\).
When \(n\ge 3\), \(\varphi(n)=[K:\mathbb Q]\) is even and every field embedding \(\tau:K\hookrightarrow\mathbb C\) maps \(\zeta_n\) to \(\zeta_n^a\) for some \(a\in\mathbb Z\) with \(\gcd(a,n)=1\).
Setting \(\gamma:=\zeta_n+\zeta_n^{-1}=2\cos(2\pi/n)\in K\cap\mathbb R\) and \(K^+:=\mathbb Q(\gamma)\subset\mathbb R\), every embedding \(\sigma:K^+\hookrightarrow\mathbb C\) extends to an embedding \(\tau:K\hookrightarrow\mathbb C\) and therefore maps \(\gamma\) to \(\zeta_n^a+\zeta_n^{-a}=2\cos(2\pi a/n)\in(-2,2)\subset\mathbb R\), so \(K^+\) is totally real.
Because \(\zeta_n\) satisfies \(T^2-\gamma T+1=0\) over \(K^+\) and \(\zeta_n\notin\mathbb R\), one has \([K:K^+]=2\), \(d_+=[K^+:\mathbb Q]=[K:\mathbb Q]/2=\varphi(n)/2=\max(1,\varphi(n)/2)\), and \(K=K^+(\sqrt{-\alpha})\) with \(\alpha:=4-\gamma^2\in K^+\) satisfying \(\sigma(\alpha)=4-4\cos^2(2\pi a/n)=4\sin^2(2\pi a/n)>0\) for every \(\sigma:K^+\hookrightarrow\mathbb R\) (since \(n\ge 3\) and \(\gcd(a,n)=1\) preclude \(2a\equiv 0\pmod n\)).

Next let \(K\) be any totally real or CM number field as in the statement, and let \(\sigma_1=\mathrm{id}_{K^+},\sigma_2,\ldots,\sigma_{d_+}:K^+\hookrightarrow\mathbb R\) be the \(d_+\) distinct field embeddings of \(K^+\) into \(\mathbb R\).
For each \(1\le\ell\le d_+\), choose an extension \(\tau_\ell:K\hookrightarrow\mathbb C\) of \(\sigma_\ell\) (taking \(\tau_1=\mathrm{id}_K\)).
We verify that every \(\tau_\ell\) commutes with complex conjugation on \(K\), namely
\[
 \tau_\ell(\bar z)=\overline{\tau_\ell(z)}
 \qquad(\forall z\in K,\ 1\le\ell\le d_+).
 \tag{9}
\]
If \(K=K^+\subset\mathbb R\), then \(\bar z=z\) and \(\tau_\ell(z)=\sigma_\ell(z)\in\mathbb R\), so (9) is immediate.
If \(K=K^+(\beta)\) with \(\beta:=\sqrt{-\alpha}\) and \(\alpha\in K^+\) totally positive, then \(-\alpha<0\) in \(\mathbb R\) forces \(\beta\in\mathrm i\mathbb R\) and \(\bar\beta=-\beta\), while \(\tau_\ell(\beta)^2=\tau_\ell(-\alpha)=-\sigma_\ell(\alpha)<0\) forces \(\tau_\ell(\beta)\in\mathrm i\mathbb R\) and \(\overline{\tau_\ell(\beta)}=-\tau_\ell(\beta)=\tau_\ell(\bar\beta)\).
Writing any \(z\in K\) as \(z=x+y\beta\) with \(x,y\in K^+\subset\mathbb R\), one has \(\bar z=x-y\beta\) and \(\tau_\ell(\bar z)=\sigma_\ell(x)-\sigma_\ell(y)\tau_\ell(\beta)=\overline{\sigma_\ell(x)+\sigma_\ell(y)\tau_\ell(\beta)}=\overline{\tau_\ell(z)}\), proving (9).

Now let \(B\in M_{m,k}(\mathbb ZF_r)\) satisfy \(\liminf_{j\rightarrow\infty}\frac{1}{N_j}\dim_{\mathbb C}\ker\pi_j(B)\ge\nu_G(\lambda_G(B(G)))\).
Put \(X:=\lambda_G(B(G))\in M_{m,k}(\mathcal N(G))\) and \(X_j:=\pi_j(B)\in M_{mN_j,kN_j}(\mathbb C)\).
As shown in the proof of assertion 3 of the random-matrix section (applied to deterministic point masses), \(\|X_j\|\le\|B\|_{\ell^1}\), \(\|X\|\le\|B\|_{\ell^1}\), and (6) implies \(\lim_{j\rightarrow\infty}\int_{[0,M]}t^{2s}\,d\mu_{|X_j|}(t)=\int_{[0,M]}t^{2s}\,dn_X(t)\) for every integer \(s\ge 0\) with \(M:=\max(1,\|B\|_{\ell^1})\).
By Weierstrass approximation of \(h(t^2)\) on \([0,M^2]\) and the fact that every \(f\in C([0,M])\) is uniformly approximable on \([0,M]\) by polynomials in \(t^2\) (applying Weierstrass to \(u\mapsto f(\sqrt{u})\) on \([0,M^2]\)), it follows that \(\mu_{|X_j|}\Rightarrow n_X\) on \([0,M]\).
Hence assertion 2 of the deterministic section gives \(\lim_{j\rightarrow\infty}\frac{1}{N_j}\operatorname{rank}_{\mathbb C}(X_j)=\operatorname{rk}_G(X)\) and \(\mathcal P_G(X)\ge\limsup_{j\rightarrow\infty}\frac{1}{2N_j}\log\det^*(X_j^*X_j)\).

If \(\operatorname{rk}_G(X)=0\), then \(X=0\) and \(\mathcal P_G(0)=0\), so (7) holds with both sides equal to \(0\).
Assume \(\operatorname{rk}_G(X)>0\), which forces \(B\ne 0\), \(\|B\|_{\ell^1}\in\mathbb Z_{\ge 1}\), \(\log^+\|B\|_{\ell^1}=\log\|B\|_{\ell^1}\ge 0\), and \(r_j:=\operatorname{rank}_{\mathbb C}(X_j)\ge 1\) for all sufficiently large \(j\) (since \(\lim_{j\rightarrow\infty}\frac{r_j}{N_j}=\operatorname{rk}_G(X)>0\)).
For every \(z\in\mathcal O_K\), complex conjugation maps its monic integral polynomial \(\sum_{s=0}^e b_s z^s=0\) (\(b_s\in\mathbb Z\), \(b_e=1\)) to \(\sum_{s=0}^e b_s\bar z^s=0\), so \(\bar z\in K\) is integral over \(\mathbb Z\) and belongs to \(\mathcal O_K\).
Consequently \(qU_{j,i}\in M_{N_j}(\mathcal O_K)\) implies \(qU_{j,i}^{-1}=qU_{j,i}^*\in M_{N_j}(\mathcal O_K)\) for all \(1\le i\le r\), and therefore \(q^{L(B)}\pi_j(w)\in M_{N_j}(\mathcal O_K)\) for every reduced word \(w\in F_r\) of length \(|w|\le L(B)\).
Since \(B\in M_{m,k}(\mathbb ZF_r)\) has integer matrix coefficients, \(M_j:=q^{L(B)}X_j=q^{L(B)}\pi_j(B)\) belongs to \(M_{mN_j,kN_j}(\mathcal O_K)\), and \(H_j:=M_j^*M_j=q^{2L(B)}X_j^*X_j\in M_{kN_j}(\mathcal O_K)\) is Hermitian positive semidefinite of rank \(r_j\ge 1\).

Let \(P_j(t):=\det(tI_{kN_j}-H_j)=t^{kN_j-r_j}\bigl(t^{r_j}+a_{j,r_j-1}t^{r_j-1}+\cdots+(-1)^{r_j}c_j\bigr)\) be the characteristic polynomial of \(H_j\).
Because \(H_j\in M_{kN_j}(\mathcal O_K)\) and all eigenvalues of \(H_j\) are real with exactly \(r_j\) strictly positive eigenvalues \(q^{2L(B)}\sigma_1(X_j)^2,\ldots,q^{2L(B)}\sigma_{r_j}(X_j)^2\), every coefficient of \(P_j(t)\) lies in \(\mathcal O_K\cap\mathbb R=\mathcal O_K\cap K^+=\mathcal O_{K^+}\), and \(c_j=q^{2L(B)r_j}\det^*(X_j^*X_j)\in\mathcal O_{K^+}\) is strictly positive.
Let \(f_j(T)=T^{e_j}+b_{e_j-1}T^{e_j-1}+\cdots+b_0\in\mathbb Q[T]\) be the monic minimal polynomial of \(c_j\in\mathcal O_{K^+}\setminus\{0\}\) over \(\mathbb Q\) (\(1\le e_j\le d_+\)).
Every complex root of the \(\mathbb Q\)-irreducible polynomial \(f_j\) is \(\mathbb Q\)-conjugate to \(c_j\) and hence integral over \(\mathbb Z\), so every elementary symmetric coefficient \(b_s\in\mathbb Q\) is integral over \(\mathbb Z\) and therefore lies in \(\mathbb Z\) (if \(u/v\in\mathbb Q\) with \(\gcd(u,v)=1\) and \(v\ge 1\) satisfies \((u/v)^M+\sum_{a=0}^{M-1}n_a(u/v)^a=0\) with \(n_a\in\mathbb Z\), multiplying by \(v^M\) gives \(v\mid u^M\) and forces \(v=1\)), with \(b_0\ne 0\) by irreducibility and \(c_j\ne 0\).
Because the \(d_+\) embeddings \(\sigma_1,\ldots,\sigma_{d_+}:K^+\hookrightarrow\mathbb R\) restrict on \(\mathbb Q(c_j)\) with equal multiplicity \(d_+/e_j\) to the \(e_j\) roots of \(f_j\), one has \(\prod_{\ell=1}^{d_+}\sigma_\ell(c_j)=((-1)^{e_j}b_0)^{d_+/e_j}\in\mathbb Z\setminus\{0\}\), whence
\[
 \prod_{\ell=1}^{d_+}\bigl|\sigma_\ell(c_j)\bigr|\ge 1.
 \tag{10}
\]

For each \(1\le\ell\le d_+\), apply the field embedding \(\tau_\ell:K\hookrightarrow\mathbb C\) entrywise to \(U_{j,i}\) and \(M_j\).
By (9), \(\tau_\ell(U_{j,i})^*=\tau_\ell(U_{j,i}^*\bigr)\), so \(\tau_\ell(U_{j,i})^*\tau_\ell(U_{j,i})=\tau_\ell(U_{j,i}^*U_{j,i})=\tau_\ell(I_{N_j})=I_{N_j}\), meaning that \(\tau_\ell(U_{j,i})\in U(N_j)\) is **unitary** for every \(1\le\ell\le d_+\) and \(1\le i\le r\).
Since \(B\in M_{m,k}(\mathbb ZF_r)\) has rational integer coefficients fixed by \(\tau_\ell\), \(\tau_\ell(X_j)=\sum_{w\in F_r}B_w\otimes\tau_\ell(\pi_j(w))\) satisfies \(\|\tau_\ell(X_j)\|\le\|B\|_{\ell^1}\) and \(\|\tau_\ell(M_j)\|=q^{L(B)}\|\tau_\ell(X_j)\|\le q^{L(B)}\|B\|_{\ell^1}\).
Moreover, \(\tau_\ell(H_j)=\tau_\ell(M_j)^*\tau_\ell(M_j)\) is Hermitian positive semidefinite with characteristic polynomial \((\sigma_\ell P_j)(t)=t^{kN_j-r_j}\bigl(t^{r_j}+\sigma_\ell(a_{j,r_j-1})t^{r_j-1}+\cdots+(-1)^{r_j}\sigma_\ell(c_j)\bigr)\), where \(\sigma_\ell(c_j)\ne 0\) by (10); thus \(\tau_\ell(H_j)\) has exactly \(r_j\) nonzero (hence strictly positive) eigenvalues, each bounded above by \(\|\tau_\ell(M_j)\|^2\le q^{2L(B)}\|B\|_{\ell^1}^2\), so their product satisfies
\[
 0<\sigma_\ell(c_j)\le\bigl(q^{2L(B)}\|B\|_{\ell^1}^2\bigr)^{r_j}
 \qquad(1\le\ell\le d_+).
\]
Combining this upper bound for \(2\le\ell\le d_+\) with (10) and \(\sigma_1(c_j)=c_j=q^{2L(B)r_j}\det^*(X_j^*X_j)\) yields
\[
 \det^*(X_j^*X_j)
  =q^{-2L(B)r_j}c_j
  \ge q^{-2L(B)r_j}\bigl(q^{2L(B)}\|B\|_{\ell^1}^2\bigr)^{-(d_+ - 1)r_j}
  =q^{-2d_+ L(B)r_j}\|B\|_{\ell^1}^{-2(d_+ - 1)r_j}.
\]
Taking \(\frac{1}{2N_j}\log\), passing to \(\limsup_{j\rightarrow\infty}\) using \(\lim_{j\rightarrow\infty}\frac{r_j}{N_j}=\operatorname{rk}_G(X)\), and applying (3) establishes (7).

Finally, assume \(q=1\) and \(d_+=1\), so \(K^+=\mathbb Q\) and \(\mathcal O_K\cap\mathbb R=\mathbb Z\).
For any matrix \(U=(u_{ab})\in U(N_j)\cap M_{N_j}(\mathcal O_K)\), every entry \(u_{ab}\in\mathcal O_K\) satisfies \(|u_{ab}|^2=u_{ab}\bar u_{ab}\in\mathcal O_K\cap\mathbb R=\mathbb Z\) with \(|u_{ab}|^2\ge 0\), while each column and each row of \(U\) has squared Euclidean norm \(\sum_a|u_{ab}|^2=1=\sum_b|u_{ab}|^2\).
Hence each row and column of \(U\) has exactly one nonzero entry \(u\), which satisfies \(u\bar u=1\) and \(u+\bar u\in\mathcal O_K\cap\mathbb R=\mathbb Z\) with \(|u+\bar u|\le 2|u|=2\).
The quadratic equation \(u^2-(u+\bar u)u+1=0\) with \(u+\bar u\in\{-2,-1,0,1,2\}\) restricts \(u\) to \(\{\pm 1,\pm\mathrm i,\pm\exp(\pm 2\pi\mathrm i/3)\}\), all roots of unity of order dividing \(4\) or \(6\), and specializing (7) to \(q=1\) and \(d_+=1\) gives \(\mathcal P_G(\lambda_G(B(G)))\ge 0\).

## Current assessment

[Selected decision](#decision-reviewed-microstate-anticoncentration-and-cm-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:35 |
| status | open |
| reason | The zero-atom microstate semicontinuity inequality, positive-probability random-matrix anti-concentration criteria, and CM-field S-unitary complexity lower bound are complete and await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Zero-atom upper semicontinuity and omitted-zero microstate bounds (1)–(3), positive-probability random-matrix microstate anti-concentration criteria (4)–(5), and CM-field / cyclotomic S-unitary complexity lower bounds (6)–(7). |
| argument | [Argument](#argument) | Continuous-tent zero-atom upper semicontinuity, regularized logarithm limit, Weierstrass probability approximation and positive-measure intersection, CM-field conjugation-commutation, algebraic-integer field-norm lower bound, and monomial classification at \(q=1,d_+=1\). |
| support | [Luc22-U001](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero logarithmic determinant and unnormalized matrix-trace conventions matching [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract). |
| support | [ES05-U001](../audits/literature/ES05/Yin_U001.md#es05-u001) | Comparison with Elek–Szabó's sofic permutation determinant bound, recovered at \(q=1,d_+=1\) without rank-metric hypotheses on injective matrices. |
| support | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Reduction of classwide integral determinant-class finiteness to injective positive integral Gram matrices (\(\nu_G=0\)). |
| support | [C462](Yin_C_A0462_v1.md#statement) | Logarithmic \(\ell^1\)-norm negative-determinant scaling matched by (7) when \(q>1\) or \(d_+>1\). |

### Decision reviewed-microstate-anticoncentration-and-cm-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:55 |
| status | proved |
| reason | Independent whole-proof review verified all three statement subsections, displays (1)–(10), edge cases, and cited supporting interfaces without mathematical defect. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Zero-atom upper semicontinuity and omitted-zero microstate bounds (1)–(3), positive-probability random-matrix microstate anti-concentration criteria (4)–(5), and CM-field / cyclotomic S-unitary complexity lower bounds (6)–(7). |
| argument | [Argument](#argument) | Continuous-tent zero-atom upper semicontinuity, regularized logarithm limit, Weierstrass probability approximation and positive-measure intersection, CM-field conjugation-commutation, algebraic-integer field-norm lower bound, and monomial classification at \(q=1,d_+=1\). |
| support | [Luc22-U001](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero logarithmic determinant and unnormalized matrix-trace conventions matching [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract). |
| support | [ES05-U001](../audits/literature/ES05/Yin_U001.md#es05-u001) | Comparison with Elek–Szabó's sofic permutation determinant bound, recovered at \(q=1,d_+=1\) without rank-metric hypotheses on injective matrices. |
| support | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Reduction of classwide integral determinant-class finiteness to injective positive integral Gram matrices (\(\nu_G=0\)). |
| support | [C462](Yin_C_A0462_v1.md#statement) | Logarithmic \(\ell^1\)-norm negative-determinant scaling matched by (7) when \(q>1\) or \(d_+>1\). |
| review | [R586](../audits/reviews/Yin_R_A0586_v1.md#finding) | Independent whole-proof review of the fixed candidate, displays (1)–(10), and cited interfaces. |
