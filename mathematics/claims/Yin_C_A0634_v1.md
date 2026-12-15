---
author: Yin
---

# Exact block-determinant series, Diophantine convergence locus, and Lebesgue finiteness for the lamplighter pencil

The main agent for Yin developed this evaluation on 15 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S23](../strategies/Yin_S_A0023.md#route) and [S24](../strategies/Yin_S_A0024.md#route).
While [C635](Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) proved qualitatively that the [two-by-two integral lamplighter pencil of C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) diverges on Baire-comeager transcendental subsets of \(\mathbb R\), \(\mathbb T\), and \(\mathbb C\) and is finite Haar-almost everywhere on \(\mathbb T\) by central group extension, the unitary central-extension method does not evaluate the determinant or reach non-unitary parameters on \(\mathbb R\) and \(\mathbb C\).
Here we decompose the fiber operators orthogonally across delimiter intervals, compute every block determinant and singular minor explicitly, characterize the exact Diophantine convergence locus in \(\mathbb C\), and prove finiteness Lebesgue-almost everywhere on \(\mathbb R\) and planar Lebesgue-almost everywhere on \(\mathbb C\) together with an explicit Mahler-root formula on \(H\times\mathbb Z\).

## Statement

For any discrete group \(J\), let \(\lambda_J\) be its left regular representation on \(\ell^2(J)\) (with inner product linear in the first argument), equip \(\mathcal N(J)=\lambda_J(J)''\) with its canonical group trace \(\tau_J(T)=\langle T\delta_e,\delta_e\rangle\), and write \(\operatorname{tr}_J=\operatorname{Tr}_k\otimes\tau_J\) on \(k\)-column matrices with \(\operatorname{Tr}_k(I_k)=k\).
For \(X\in M_{m,k}(\mathcal N(J))\), set \(n_X(S)=\operatorname{tr}_J(\mathbf 1_S(|X|))\) for Borel \(S\subseteq[0,\infty)\), \(L_\pm(X)=\int_{(0,\infty)}\max(0,\pm\log s)\,dn_X(s)\), and \(\mathcal P_J(X)=L_+(X)-L_-(X)\in[-\infty,\infty)\) in the [omitted-zero convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
Write \(\log^+ u=\max(0,\log u)\) and \(\log^- u=\max(0,-\log u)\) for \(u>0\), with \(\log^- 0=\infty\).
For \(p(z)=\sum_{j=0}^d a_j z^j\in\mathbb Z[z]\), put \(\|p\|_1=\sum_{j=0}^d|a_j|\).

Let \(H=(C_2^3)\wr\mathbb Z\), let \(T(z)=A+zB\) with \(A,B\in M_2(\mathbb ZH)\) be the integral pencil of [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals), let \(\mathcal A_0\) be the \(7\)-letter nondelimiter lamp alphabet, and for each \(L\ge 0\) and \(w\in\mathcal A_0^L\) let \(p_w\in\mathbb Z[z]\) and \(T_w(\lambda)\in M_{2L+2}(\mathbb C)\) denote the interval polynomial and the \((2L+2)\)-square delimiter-interval matrix block of [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) at \(\lambda\in\mathbb C\).
Let \(t\) generate the second factor of \(H\times\mathbb Z\) and write \(m\) for normalized Haar probability measure on \(\mathbb T\).

1. **Block determinants, rank-\((2L+1)\) minors, and exact spectral series.**
   For every \(L\ge 0\) and every \(w\in\mathcal A_0^L\), one has \(1\le\deg p_w\le L+1\) and \(1\le\|p_w\|_1\le L+1\).
   For every \(\lambda\in\mathbb C\),
   \[
    \bigl|\det T_w(\lambda)\bigr|=8^{2L+2}\bigl|p_w(\lambda)\bigr|,
    \tag{1}
   \]
   and whenever \(p_w(\lambda)=0\), the matrix \(T_w(\lambda)\) has complex rank \(2L+1\) and its positive singular values \(s_1,\ldots,s_{2L+1}>0\) satisfy \(\prod_{j=1}^{2L+1}s_j\ge 8^{2L+1}\).
   Across all \(\lambda\in\mathbb C\), the omitted-zero logarithm decomposes as
   \[
    \mathcal P_H(A+\lambda B)=\sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\operatorname{Tr}_{2L+2}\Bigl(\bigl(\log|T_w(\lambda)|\bigr)\mathbf 1_{(0,\infty)}(|T_w(\lambda)|)\Bigr),
    \tag{2}
   \]
   where the positive logarithmic contributions converge absolutely.
2. **Closed-form transcendental formula and exact Diophantine convergence locus.**
   At every algebraic \(\alpha\in\overline{\mathbb Q}\), companion-matrix elimination directly gives \(\mathcal P_H(A+\alpha B)>-\infty\).
   At every transcendental \(\lambda\in\mathbb C\setminus\overline{\mathbb Q}\), the series \(\sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\log^+|p_w(\lambda)|\) is finite and
   \[
    \mathcal P_H(A+\lambda B)=6\log 2+\sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\log|p_w(\lambda)|\in[-\infty,\infty).
    \tag{3}
   \]
   Consequently, for \(\lambda\in\mathbb C\setminus\overline{\mathbb Q}\),
   \[
    \mathcal P_H(A+\lambda B)>-\infty
    \quad\Longleftrightarrow\quad
    \sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\log^-|p_w(\lambda)|<\infty.
    \tag{4}
   \]
   In particular, \(\mathcal P_H(A+\lambda B)>-\infty\) holds at every \(\lambda\in\mathbb C\setminus\overline{\mathbb Q}\) for which there exist \(C<\infty\) and \(r<8/7\) such that \(\log^-|p(\lambda)|\le C r^d\) for all \(d\ge 1\) and all \(p\in\mathbb Z[z]\setminus\{0\}\) with \(\deg p\le d\) and \(\|p\|_1\le d\).
3. **Full Lebesgue finiteness on \(\mathbb R\) and \(\mathbb C\) and exact Mahler series on \(H\times\mathbb Z\).**
   With respect to one-dimensional Lebesgue measure \(dx\) on \(\mathbb R\) and two-dimensional Lebesgue measure \(dx\,dy\) on \(\mathbb C\),
   \[
    \int_{\mathbb R}\Biggl(\sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\log^-|p_w(x)|\Biggr)\,dx\le 2,\qquad
    \iint_{\mathbb C}\Biggl(\sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\log^-|p_w(x+\mathrm i y)|\Biggr)\,dx\,dy\le\frac{\pi}{2}.
    \tag{5}
   \]
   Hence \(\mathcal P_H(A+\lambda B)>-\infty\) for Lebesgue-almost every \(\lambda\in\mathbb R\) and for planar Lebesgue-almost every \(\lambda\in\mathbb C\), complementing the Baire-comeager divergence sets of [C635](Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) on both spaces.
   On \(H\times\mathbb Z\), writing \(p_w(z)=a_{w,d(w)}\prod_{j=1}^{d(w)}(z-\beta_{w,j})\) over \(\mathbb C\), one has
   \[
    \mathcal P_{H\times\mathbb Z}(A+tB)=6\log 2+\sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\Biggl(\log a_{w,d(w)}+\sum_{|\beta_{w,j}|>1}\log|\beta_{w,j}|\Biggr)\ge(6+2^{-12})\log 2>6\log 2.
    \tag{6}
   \]

These exact evaluations concern a group with torsion and leave open the integral determinant-class and uniform lower-bound questions of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).

## Argument

### Orthogonal delimiter blocks, determinants, and the singular minor

At \(L=0\), the empty word \(w=\varnothing\) has \(p_\varnothing(z)=z\), which satisfies \(\deg p_\varnothing=1\), \(a_{\varnothing,1}=1\), and \(\|p_\varnothing\|_1=1\).
By [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals), each nondelimiter letter applies one of \(p\mapsto zp\), \(p\mapsto p\pm 1\), \(p\mapsto p+z\), or \(p\mapsto p\), each of which preserves positive degree and positive integer leading coefficient while increasing both \(\deg p\) and \(\|p\|_1\) by at most \(1\).
Induction on \(L\ge 0\) gives \(1\le\deg p_w\le L+1\), \(a_{w,d(w)}\in\mathbb Z_{\ge 1}\), and \(1\le\|p_w\|_1\le L+1\) for every \(w\in\mathcal A_0^L\).

Under the unitary Fourier transform \(\ell^2(H)^2\simeq L^2(\Omega,\mu;\ell^2(\mathbb Z)^2)\) on \(\bigoplus_{i\in\mathbb Z}C_2^3\) from [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) and [C138](Yin_C_A0138_v1.md#argument), \(\Omega=\mathcal A^{\mathbb Z}\) carries the uniform Bernoulli product measure \(\mu\) on the \(8\)-letter alphabet \(\mathcal A=\mathcal A_0\sqcup\{\mathrm{delim}\}\), the two vacuum basis vectors at \(e\in H\) correspond to the constant fields \(e_{0,1},e_{0,2}\) at height \(0\in\mathbb Z\), and \(\lambda_H(T(\lambda))\) acts fiberwise by a bounded operator \(T_\omega(\lambda)\) on \(\ell^2(\mathbb Z)^2\).
The subset \(\Omega_\infty\subseteq\Omega\) of configurations containing infinitely many delimiters in both directions has \(\mu(\Omega_\infty)=1\), because \(\mu(\{\omega_i\ne\mathrm{delim}\text{ for all }i\ge 0\})=\lim_{n\rightarrow\infty}(7/8)^n=0\) and symmetrically for \(i\le 0\).

For \(\omega\in\Omega_\infty\) and any consecutive delimiter pair \(i_0<i_0+L+1\) (\(L\ge 0\)) with \(\omega_{i_0}=\omega_{i_0+L+1}=\mathrm{delim}\) and \(w=(\omega_{i_0+1},\ldots,\omega_{i_0+L})\in\mathcal A_0^L\), inspect the two output rows of [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) multiplied by \(8\):
at \(i=i_0\) the first row is \(8(a_{i_0}-\lambda c_{i_0})\), at \(i_0<i\le i_0+L\) the first row is \(8(a_i-u_{\omega_i}(\lambda)a_{i-1}-v_{\omega_i}(\lambda)c_i)\), at \(i_0\le i<i_0+L\) the second row is \(8(c_{i+1}-c_i)\), and at \(i=i_0+L\) the second row is \(8a_{i_0+L}\).
Every row with height in \([i_0,i_0+L]\) uses only input coordinates in \([i_0,i_0+L]\), and because \(\omega_{i_0}=\omega_{i_0+L+1}=\mathrm{delim}\), no row outside \([i_0,i_0+L]\) uses any input coordinate in \([i_0,i_0+L]\).
Thus both the coordinate subspace \(\ell^2([i_0,i_0+L])^2\subseteq\ell^2(\mathbb Z)^2\) and its orthogonal complement are invariant under \(T_\omega(\lambda)\), so the orthogonal projection \(P_{[i_0,i_0+L]}\) commutes with both \(T_\omega(\lambda)\) and \(T_\omega(\lambda)^*\).
Translating \([i_0,i_0+L]\) to \([0,L]\) identifies \(T_\omega(\lambda)|_{\ell^2([i_0,i_0+L])^2}\) unitarily with \(T_w(\lambda)=8M_w(\lambda)\in M_{2L+2}(\mathbb C)\) on \((a_0,\ldots,a_L,c_0,\ldots,c_L)\).

Order the \(2L+2\) rows of \(M_w(\lambda)\) as the \(L+1\) first-type rows at \(0,\ldots,L\), followed by the \(L\) difference rows \(c_{q+1}-c_q\) (\(0\le q<L\)), and finally the terminal row \(a_L\).
Applying the unitriangular column change \(c'_0=c_0\) and \(c'_q=c_q-c_{q-1}\) (\(1\le q\le L\)) turns the \(L\) difference rows into an identity pivot block \(I_L\) on \((c'_1,\ldots,c'_L)\) and substitutes \(c_q\equiv c'_0\) across the remaining columns.
Sequentially eliminating \(a_0,\ldots,a_L\) along the unitriangular relations \(a_0-\lambda c'_0=0\) and \(a_q-u_{w_q}(\lambda)a_{q-1}-v_{w_q}(\lambda)c'_0=0\) (\(1\le q\le L\)) reduces the terminal entry on \(c'_0\) to \(\pm p_w(\lambda)\), proving \(|\det M_w(\lambda)|=|p_w(\lambda)|\) and hence (1).
Next delete the terminal row \(a_L\) and the column \(c_0\) from \(M_w(\lambda)\).
In the resulting \((2L+1)\)-square submatrix, the last \(L\) rows vanish on \((a_0,\ldots,a_L)\) and form a lower-unitriangular matrix on \((c_1,\ldots,c_L)\) with diagonal \(1\), while the first \(L+1\) rows on \((a_0,\ldots,a_L)\) form a lower-unitriangular matrix with diagonal \(1\).
Hence \(T_w(\lambda)\) contains a \((2L+1)\)-square submatrix \(S_w(\lambda)\) with \(\det S_w(\lambda)=8^{2L+1}\).
Whenever \(p_w(\lambda)=0\), equation (1) gives \(\det T_w(\lambda)=0\) while \(\det S_w(\lambda)=8^{2L+1}\ne 0\), so \(\operatorname{rank}_{\mathbb C}T_w(\lambda)=2L+1\).
Writing the compact singular value decomposition \(T_w(\lambda)=U_1\Sigma_+ V_1^*\) with \(\Sigma_+=\operatorname{diag}(s_1,\ldots,s_{2L+1})\) and isometric columns \(U_1^*U_1=V_1^*V_1=I_{2L+1}\), row and column selection partial isometries \(Q_{\mathrm{row}},Q_{\mathrm{col}}\) give \(S_w(\lambda)=(Q_{\mathrm{row}}U_1)\Sigma_+(V_1^*Q_{\mathrm{col}})\) with \(\|Q_{\mathrm{row}}U_1\|\le 1\) and \(\|V_1^*Q_{\mathrm{col}}\|\le 1\); hence \(|\det(Q_{\mathrm{row}}U_1)|\le 1\), \(|\det(V_1^*Q_{\mathrm{col}})|\le 1\), and \(\prod_{j=1}^{2L+1}s_j\ge|\det S_w(\lambda)|=8^{2L+1}\).

For each \(L\ge 0\), \(w\in\mathcal A_0^L\), and \(j\in\{0,\ldots,L\}\), define the cylinder
\[
 C_{L,j,w}=\bigl\{\omega\in\Omega_\infty:\omega_{-j}=\omega_{-j+L+1}=\mathrm{delim},\ (\omega_{-j+1},\ldots,\omega_{-j+L})=w\bigr\},
\]
which has measure \(\mu(C_{L,j,w})=8^{-(L+2)}\); these pairwise disjoint cylinders partition \(\Omega_\infty\) because \(\sum_{L=0}^\infty(L+1)7^L 8^{-(L+2)}=1\).
Testing \(\lambda_H(T(\lambda))\) on fields supported on \(C_{L,0,w}\times[0,L]\) shows \(\|T_w(\lambda)\|\le\|\lambda_H(T(\lambda))\|\le M(\lambda):=\max(1,\|\lambda_H(T(\lambda))\|)\) for all \(L\) and \(w\).
On \(C_{L,j,w}\), height \(0\) occupies relative index \(j\in\{0,\ldots,L\}\) inside \([-j,-j+L]\), and because \(P_{[-j,-j+L]}\) commutes with \(T_\omega(\lambda)\) and \(T_\omega(\lambda)^*\), every polynomial \(f(u)\) satisfies
\[
 \sum_{c=1}^2\int_{C_{L,j,w}}\bigl\langle\bigl(f(T_\omega(\lambda)^*T_\omega(\lambda))\bigr)e_{0,c},e_{0,c}\bigr\rangle\,d\mu(\omega)=8^{-(L+2)}\sum_{c\in\{a_j,c_j\}}\bigl(f(T_w(\lambda)^*T_w(\lambda))\bigr)_{c,c}.
\]
Summing over \(j=0,\ldots,L\) and then over \(L\ge 0\) and \(w\in\mathcal A_0^L\) yields
\[
 \operatorname{tr}_H\Bigl(f\bigl(\lambda_H(T(\lambda))^*\lambda_H(T(\lambda))\bigr)\Bigr)=\sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\operatorname{Tr}_{2L+2}\Bigl(f\bigl(T_w(\lambda)^*T_w(\lambda)\bigr)\Bigr)
 \tag{7}
\]
for every polynomial \(f\), and Weierstrass uniform approximation on \([0,M(\lambda)^2]\) together with dominated convergence against \(\sum_{L=0}^\infty 8^{-(L+2)}7^L(2L+2)=2<\infty\) extends (7) to every continuous \(f\in C([0,M(\lambda)^2])\).
Applying (7) to \(f_+(u)=\max(0,\frac{1}{2}\log u)\) (with \(f_+(0)=0\)) gives the finite positive series \(L_+(T(\lambda))\le 2\log M(\lambda)<\infty\), while applying (7) to \(h_{N,q}(u)=\min(N,\max(0,-\frac{1}{2}\log u))\min(1,q\sqrt{u})\) (\(h_{N,q}(0)=0\)) and letting \(q\rightarrow\infty\) by bounded convergence and \(N\rightarrow\infty\) by monotone convergence yields the negative series for \(L_-(T(\lambda))\); subtracting proves (2) and assertion 1.

### Companion-matrix algebraic bound and the transcendental Diophantine series

First let \(\alpha\in\overline{\mathbb Q}\), and let \(f(X)=c_d X^d+\cdots+c_0\in\mathbb Z[X]\) (\(d\ge 1\), \(c_d\ge 1\)) be an irreducible polynomial over \(\mathbb Q\) with \(f(\alpha)=0\) and complex roots \(\alpha=\alpha_1,\ldots,\alpha_d\).
Set \(R_\alpha=\max_{1\le q\le d}(1,|\alpha_q|)\); since \(\|p_w\|_1\le L+1\) and \(\deg p_w\le L+1\), every root satisfies \(|p_w(\alpha_q)|\le(L+1)R_\alpha^{L+1}\).
Whenever \(p_w(\alpha)\ne 0\), irreducibility of \(f\) in \(\mathbb Q[X]\) gives \(\gcd(f,p_w)=1\) in \(\mathbb Q[X]\), so evaluating a rational Bézout relation \(u(X)f(X)+v(X)p_w(X)=1\) at \(\alpha_q\) gives \(p_w(\alpha_q)\ne 0\) for \(1\le q\le d\).
Let \(C_f\in M_d(\mathbb Q)\) be the companion matrix of \(c_d^{-1}f(X)\), so \(c_d C_f\in M_d(\mathbb Z)\) and the complex eigenvalues of \(C_f\) with algebraic multiplicity are \(\alpha_1,\ldots,\alpha_d\).
For \(m_w=\deg p_w\le L+1\) and \(p_w(X)=\sum_{j=0}^{m_w}b_j X^j\in\mathbb Z[X]\), the matrix \(c_d^{m_w}p_w(C_f)=\sum_{j=0}^{m_w}b_j c_d^{m_w-j}(c_d C_f)^j\) lies in \(M_d(\mathbb Z)\) and has determinant \(c_d^{m_w d}\prod_{q=1}^d p_w(\alpha_q)\in\mathbb Z\setminus\{0\}\), forcing \(c_d^{(L+1)d}\prod_{q=1}^d|p_w(\alpha_q)|\ge 1\) and
\[
 \log|p_w(\alpha)|\ge -(L+1)d\log c_d-(d-1)\log(L+1)-(L+1)(d-1)\log R_\alpha.
\]
Together with (1) when \(p_w(\alpha)\ne 0\) and \(\sum_{j=1}^{2L+1}\log s_j\ge(2L+1)\log 8\) when \(p_w(\alpha)=0\), every block trace in (2) is bounded below by \(-C_\alpha(L+1)\) for a finite constant \(C_\alpha\) independent of \((L,w)\), which is summable against \(8^{-(L+2)}7^L\) and proves \(\mathcal P_H(A+\alpha B)>-\infty\) directly.

Now take \(\lambda\in\mathbb C\setminus\overline{\mathbb Q}\), so \(p_w(\lambda)\ne 0\) and \(\det T_w(\lambda)\ne 0\) for every \(w\).
Put \(R_\lambda=\max(1,|\lambda|)\); from \(\|p_w\|_1\le L+1\) and \(\deg p_w\le L+1\) one has \(|p_w(\lambda)|\le(L+1)R_\lambda^{L+1}\), so \(0\le\log^+|p_w(\lambda)|\le\log(L+1)+(L+1)\log R_\lambda\) satisfies
\[
 \sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\log^+|p_w(\lambda)|<\infty.
\]
On each block \(T_w(\lambda)\) with singular values \(s_{w,1},\ldots,s_{w,2L+2}>0\), equation (1) reads
\[
 \sum_{j=1}^{2L+2}\log^+ s_{w,j}-\sum_{j=1}^{2L+2}\log^- s_{w,j}=(2L+2)\log 8+\log^+|p_w(\lambda)|-\log^-|p_w(\lambda)|.
 \tag{8}
\]
Because \(\sum_{L=0}^\infty 8^{-(L+2)}7^L(2L+2)\log 8=2\log 8=6\log 2\), while \(0\le\sum_{j=1}^{2L+2}\log^+ s_{w,j}\le(2L+2)\log M(\lambda)\) and \(\log^+|p_w(\lambda)|\) are both absolutely summable against \(8^{-(L+2)}\) over all \((L,w)\), summing (8) over all \((L,w)\) in \([-\infty,\infty)\) proves both (3) and the equivalence (4).
If \(\log^-|p(\lambda)|\le C r^d\) whenever \(p\in\mathbb Z[z]\setminus\{0\}\) satisfies \(\deg p\le d\) and \(\|p\|_1\le d\) for some \(r<8/7\), then every \(w\in\mathcal A_0^L\) has \(\log^-|p_w(\lambda)|\le C r^{L+1}\), and \(\sum_{L=0}^\infty 8^{-(L+2)}7^L C r^{L+1}=(rC/64)\sum_{L=0}^\infty(7r/8)^L<\infty\) gives \(\mathcal P_H(A+\lambda B)>-\infty\) by (4).

### Lebesgue integrability on \(\mathbb R\) and \(\mathbb C\) and the exact Mahler series on \(H\times\mathbb Z\)

For each \(L\ge 0\) and \(w\in\mathcal A_0^L\), factor \(p_w(z)=a_{w,d(w)}\prod_{j=1}^{d(w)}(z-\beta_{w,j})\) over \(\mathbb C\) with \(1\le d(w)\le L+1\) and integer \(a_{w,d(w)}\ge 1\).
For all \(u,v>0\), one has \(-\log(uv)=(-\log u)+(-\log v)\le\log^- u+\log^- v\) and \(0\le\log^- u+\log^- v\), so \(\log^-(uv)\le\log^- u+\log^- v\); since \(\log^- a_{w,d(w)}=0\), every \(z\in\mathbb C\) satisfies
\[
 \log^-|p_w(z)|\le\sum_{j=1}^{d(w)}\log^-|z-\beta_{w,j}|.
 \tag{9}
\]
For any \(\beta=\sigma+\mathrm i\tau\in\mathbb C\) and \(x\in\mathbb R\), one has \(|x-\beta|\ge|x-\sigma|\), so \(\log^-|x-\beta|\le\log^-|x-\sigma|\), which vanishes outside \([\sigma-1,\sigma+1]\) and integrates to \(\int_{\mathbb R}\log^-|x-\sigma|\,dx=2\int_0^1(-\log u)\,du=2\).
Similarly, on \(\mathbb C\) in polar coordinates \(z-\beta=\rho e^{\mathrm i\varphi}\), the function \(\log^-|z-\beta|\) vanishes for \(\rho\ge 1\) and integrates to
\[
 \iint_{\mathbb C}\log^-|z-\beta|\,dx\,dy=\int_0^{2\pi}\int_0^1(-\rho\log\rho)\,d\rho\,d\varphi=2\pi\Bigl[-\frac{\rho^2}{2}\log\rho+\frac{\rho^2}{4}\Bigr]_0^1=\frac{\pi}{2}.
\]
Summing (9) over \(1\le j\le d(w)\le L+1\) and applying Tonelli's theorem across \(L\ge 0\) and \(w\in\mathcal A_0^L\) yields
\[
 \int_{\mathbb R}\Biggl(\sum_{L=0}^\infty 8^{-(L+2)}\sum_{w\in\mathcal A_0^L}\log^-|p_w(x)|\Biggr)\,dx\le\sum_{L=0}^\infty 8^{-(L+2)}7^L\cdot 2(L+1)=2
\]
and the corresponding planar bound \(\pi/2\), proving (5).
Because \(\overline{\mathbb Q}\cap\mathbb R\) has one-dimensional Lebesgue measure zero and \(\overline{\mathbb Q}\) has planar Lebesgue measure zero, (5) and (4) imply \(\mathcal P_H(A+\lambda B)>-\infty\) for Lebesgue-almost every \(\lambda\in\mathbb R\) and for planar Lebesgue-almost every \(\lambda\in\mathbb C\).

Finally, on the unit circle \(\mathbb T\), every \(\beta\in\mathbb C\) satisfies \(\int_{\mathbb T}\log|\zeta-\beta|\,dm(\zeta)=\max(0,\log|\beta|)\).
Indeed, when \(|\beta|<1\), continuity of \(\zeta\mapsto\log|\zeta-\beta|\) on \(\mathbb T\) and Riemann sums at the \(N\)-th roots of unity give
\[
 \int_{\mathbb T}\log|\zeta-\beta|\,dm(\zeta)=\lim_{N\rightarrow\infty}\frac{1}{N}\sum_{q=0}^{N-1}\log\bigl|e^{2\pi\mathrm i q/N}-\beta\bigr|=\lim_{N\rightarrow\infty}\frac{1}{N}\log|1-\beta^N|=0;
\]
when \(|\beta|>1\), factoring \(|\zeta-\beta|=|\beta|\,|1-\beta^{-1}\zeta|\) reduces to \(|\beta^{-1}|<1\) and gives \(\log|\beta|\); and when \(|\beta|=1\), rotation invariance of \(m\) reduces to \(\beta=1\), where \(|e^{\mathrm i s}-1|=2|\sin(s/2)|\ge 2|s|/\pi\) on \([-\pi,\pi]\) puts \(\log|\zeta-1|\in L^1(\mathbb T,m)\) and measure preservation under \(\zeta\mapsto\zeta^2\) and \(\zeta\mapsto-\zeta\) gives \(I:=\int_{\mathbb T}\log|\zeta-1|\,dm(\zeta)=\int_{\mathbb T}\log|\zeta^2-1|\,dm(\zeta)=2I\), hence \(I=0\).
Therefore every \(w\in\mathcal A_0^L\) satisfies
\[
 \int_{\mathbb T}\log|p_w(\zeta)|\,dm(\zeta)=\log a_{w,d(w)}+\sum_{|\beta_{w,j}|>1}\log|\beta_{w,j}|\ge 0.
 \tag{10}
\]
By [C635](Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) display (2), \(\mathcal P_{H\times\mathbb Z}(A+tB)=\int_{\mathbb T}\mathcal P_H(A+\zeta B)\,dm(\zeta)\) with \(m(\overline{\mathbb Q}\cap\mathbb T)=0\).
For every \(\zeta\in\mathbb T\) and \(w\in\mathcal A_0^L\), one has \(|p_w(\zeta)|\le\|p_w\|_1\le L+1\), so \(\log(L+1)-\log|p_w(\zeta)|\ge 0\) on \(\mathbb T\setminus\overline{\mathbb Q}\), while \(\sum_{L=0}^\infty 8^{-(L+2)}7^L\log(L+1)<\infty\).
Substituting (3) on \(\mathbb T\setminus\overline{\mathbb Q}\), applying Tonelli's theorem to \(\log(L+1)-\log|p_w(\zeta)|\ge 0\), and inserting (10) yields the exact Mahler series in (6).
All summands in (6) are nonnegative, and for the length-\(2\) word \(w_2=(s_+,s_+)\in\mathcal A_0^2\) repeating the operation \(p\mapsto p+1\) twice from \(p=z\), one has \(p_{w_2}(z)=z+2\) with root \(-2\), contributing \(8^{-4}\log 2=2^{-12}\log 2\) and proving \(\mathcal P_{H\times\mathbb Z}(A+tB)\ge(6+2^{-12})\log 2>6\log 2\).

## Current assessment

[Selected decision](#decision-reviewed-exact-lamplighter-series)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:42 |
| status | open |
| reason | The delimiter-block determinant series, Diophantine convergence equivalence, Lebesgue integrability bounds on the line and plane, and exact Mahler evaluation on the central extension await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Block determinant and singular-minor bounds (1)–(2), transcendental closed-form series and Diophantine locus (3)–(4), Lebesgue bounds (5), and central-extension Mahler formula (6). |
| argument | [Argument](#argument) | Orthogonal delimiter-interval reduction, unitriangular determinant and minor elimination, companion-matrix Galois bound, negative-part summability comparison, real and planar logarithmic integrals, and circle Mahler integration. |
| dependency | [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) | Definition of the two-by-two integral pencil \(A+zB\in M_2(\mathbb ZH[z])\), its lamp-letter operations, positive leading coefficients, and transcendental nonvanishing of \(p_w\). |
| dependency | [C138](Yin_C_A0138_v1.md#argument) | Unitary Fourier fiber representation and canonical group-trace diagonal integration on lamplighter crossed products. |
| dependency | [C635](Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) | Central Haar disintegration identity (2) on \(H\times\mathbb Z\) and the contrasted Baire-comeager divergence sets on \(\mathbb R\), \(\mathbb T\), and \(\mathbb C\). |
| dependency | [Luc22-U001](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero logarithmic determinant and unnormalized matrix-trace conventions matching [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract). |
| support | [C511](Yin_C_A0511_v1.md#statement) | Noncanonical-trace everywhere-transcendental divergence contrasting with the Diophantine locus (4) and Lebesgue finiteness (5). |
| support | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Abstract regular-closure proof of \(\mathrm{DC}_{\overline{\mathbb Q}}(H)\), recovered quantitatively on \(A+\alpha B\) by the companion-matrix bound. |

### Decision reviewed-exact-lamplighter-series

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:57 |
| status | proved |
| reason | Independent review verified the complete statement, all three proof subsections, displays (1)–(10), and every cited dependency interface without defect. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Block determinant and singular-minor bounds (1)–(2), transcendental closed-form series and Diophantine locus (3)–(4), Lebesgue bounds (5), and central-extension Mahler formula (6). |
| argument | [Argument](#argument) | Orthogonal delimiter-interval reduction, unitriangular determinant and minor elimination, companion-matrix Galois bound, negative-part summability comparison, real and planar logarithmic integrals, and circle Mahler integration. |
| dependency | [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) | Definition of the two-by-two integral pencil \(A+zB\in M_2(\mathbb ZH[z])\), its lamp-letter operations, positive leading coefficients, and transcendental nonvanishing of \(p_w\). |
| dependency | [C138](Yin_C_A0138_v1.md#argument) | Unitary Fourier fiber representation and canonical group-trace diagonal integration on lamplighter crossed products. |
| dependency | [C635](Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) | Central Haar disintegration identity (2) on \(H\times\mathbb Z\) and the contrasted Baire-comeager divergence sets on \(\mathbb R\), \(\mathbb T\), and \(\mathbb C\). |
| dependency | [Luc22-U001](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero logarithmic determinant and unnormalized matrix-trace conventions matching [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract). |
| support | [C511](Yin_C_A0511_v1.md#statement) | Noncanonical-trace everywhere-transcendental divergence contrasting with the Diophantine locus (4) and Lebesgue finiteness (5). |
| support | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Abstract regular-closure proof of \(\mathrm{DC}_{\overline{\mathbb Q}}(H)\), recovered quantitatively on \(A+\alpha B\) by the companion-matrix bound. |
| review | [R585](../audits/reviews/Yin_R_A0585_v1.md#finding) | Independent whole-proof review of the fixed candidate, all displays (1)–(10), and cited interfaces. |
