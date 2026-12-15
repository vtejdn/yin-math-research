---
author: Yin
---

<a id="bch24-u001"></a>
# BCH24: Lindeberg's condition is necessary and sufficient for the almost sure circular law (full arXiv v2 proof audit)

<a id="main-theorem-and-audit-scope"></a>
## Main theorem and audit scope

The inspected edition is [arXiv:2408.13490v2](https://arxiv.org/abs/2408.13490v2), revised 13 December 2026, 25 pages, saved locally as [BCH24--arxiv-v2.pdf](../../../literature/pdf/BCH24--arxiv-v2.pdf) with [section and result map](../../../literature/contents/BCH24--arxiv-v2.md); printed and one-based PDF page numbers agree throughout.
All 25 pages (Sections 1--5, Theorem 1.1, Lemmas 1.2, 3.1, 3.2, and 4.1--4.6) were read and checked line by line on 2026-12-15.

**Theorem 1.1 (p. 1).**
Let \(\{x_{ij}:i,j\ge1\}\) be an infinite double array of independent complex random variables with \(\mathbb E x_{ij}=0\) and \(\mathbb E|x_{ij}|^2=1\), let \(\mathbb X_n:=(x_{ij})_{1\le i,j\le n}\), and let \(\mu_n\) be the empirical spectral distribution of \(n^{-1/2}\mathbb X_n\).
Then \(\mu_n\) converges weakly to the circular law \(\mu\) (uniform probability measure on the unit disk \(\{|z|\le1\}\)) almost surely as \(n\to\infty\) if and only if Lindeberg's condition holds: for every fixed \(\eta>0\),
\[
 \Lambda_n(\eta):=\frac{1}{n^2}\sum_{i,j=1}^n \mathbb E|x_{ij}|^2\mathbf 1(|x_{ij}|>\eta\sqrt n)\longrightarrow 0
 \qquad(n\to\infty).
 \tag{1.1}
\]

**Overall full-paper audit verdict: PASS (no substantive mathematical gap found).**
Every internal deduction in Sections 1--5 is mathematically sound, with all constants, inequalities, conditioning orders, and measurability/probability-space reductions verified below, subject only to the explicitly cited external literature inputs recorded in [External dependencies and boundaries](#external-dependencies-and-boundaries).

<a id="section-by-section-verification"></a>
## Section-by-section verification

### Section 1 (pp. 1--4): Girko's characteristic-function identity and outline
- For \(F=\delta_0\) and \(uv\neq0\), direct integration of \(g_{\delta_0}(s,t)=2s/(s^2+t^2)\) in \(t\) first gives \(2\pi\operatorname{sgn}(s)e^{-|v||s|}\), and integrating in \(s\) gives \(4iu\pi/(u^2+v^2)\), confirming the sign and normalization in Lemma 1.2 (1.2).
- The uniform \(L^1_t\) bound \(2\pi\) and Fourier-transform modulus bound \(2\pi e^{-|v||s-x|}\) justify both Fubini interchanges for any probability measure \(F\) on \(\mathbb C\) when \(uv\neq0\), and (1.5) matches the circular-law logarithmic potential \(\max(|z|^2-1,\ln|z|^2)\).

### Section 2 (p. 4): Step I, uniform convergence of \(\nu_n(x,z)\)
- Invoking Zhou--Hu--Bai--Silverstein (2024) with \(N=n\), \(T_n=I\), and \(R_n=-\sqrt n z I\) gives a.s. weak convergence of \(\nu_n(\cdot,z)\) (the ESD of \(H_n=(A-zI)(A-zI)^*\), \(A:=n^{-1/2}\mathbb X_n\)) to \(\nu(\cdot,z)\) for each fixed \(z\in\mathbb C\), whose Stieltjes transform \(\Delta(\alpha)\) satisfies (2.1) and the rearranged cubic (2.2) (algebra confirmed verbatim).
- On the negative real axis \(\alpha=-x<0\), \(x\Delta(1+\Delta)+|z|^2\Delta/(1+\Delta)\) is strictly increasing from \(0\) to \(+\infty\) on \(\Delta>0\), uniquely fixing \(\Delta\) on \((-\infty,0)\) and hence on \(\mathbb C\setminus[0,\infty)\) by analytic continuation.
- By Weyl's singular-value perturbation inequality, the bounded Lipschitz distance between the singular-value ESDs at \(z\) and \(w\) is at most \(|z-w|\); taking \(n\to\infty\) gives the same Lipschitz bound for the limiting singular-value distributions for all \(z,w\in\mathbb C\).
- Intersecting the full-measure events over a countable dense subset of \(\mathbb C\) and using continuity of \(x\mapsto\nu(x,z)\) (Bai--Silverstein 2010, Lemma 11.9) yields uniform convergence \(\nu_n(x,z)\to\nu(x,z)\) for \(x\in\mathbb R\) and \(z\) in any bounded subset of \(\mathbb C\) by compactness.

### Section 3 (pp. 5--7): Step II, Lemmas 3.1--3.2 and reduction to (1.7)
- **Lemma 3.1 (p. 5):** For \(\hat x_{ij}=x_{ij}\mathbf 1(|x_{ij}|\le\eta\sqrt n)\) and \(y_{ij}=|\hat x_{ij}|^2-\mathbb E|\hat x_{ij}|^2\), \(|y_{ij}|\le\eta^2 n\) and \(\sum_{i,j}\mathbb E y_{ij}^2\le\eta^2 n^3\), so Bernstein's inequality yields a summable tail; independence of rows gives \(\mathbb E\prod_{i=1}^n(1+2r_i^2)\le\exp(2n\Lambda_n(\eta))\), so Markov and Borel--Cantelli give both a.s. limits in (3.1).
- **Bounds (3.2)--(3.4):** Since \(q_i=\hat q_i+r_i^2\) and \(1+h\hat q_i+hr_i^2\le(1+h\hat q_i)(1+2r_i^2)\) for \(0<h\le2\), (3.2) holds uniformly on \((0,2]\); Schur triangularization plus Cauchy--Binet and Hadamard's inequality give \(\prod_k(1+h|\lambda_k|^2)\le\det(I+hAA^*)\le\prod_i(1+hq_i)\), yielding tightness (3.3) with \(\limsup_n p_{\mu_n}(A)\le A^{-2}\), and Hadamard with \(\|a_i-ze_i\|^2\le 2q_i+2R^2\) gives (3.4) uniformly for \(0<h\le1\) and \(z\in D_R\).
- **Lemma 3.2 (p. 6):** Using \(|\ln x|=2\ln_+x-\ln x\), (1.3), (3.4) at \(h=1\), and \(\int_{\mathbb C}(\ln_-|z|)^2\,d^2z=\pi/2\), Minkowski's inequality gives the uniform \(L^2(D_R)\) bound (3.5) for \(\nu_n\), and Step I plus Fatou gives the same bound for \(\nu\).
- **Integration by parts and tails (pp. 6--7):** Removing the region \(Q_A\setminus T\) of area \(O(\varepsilon)\) costs \(O_A(\sqrt\varepsilon)\) by Lemma 3.2; the Fubini identity for \(\varphi_n(b)-\varphi_n(a)\) gives the \(4\pi\)-Lipschitz bound; Stone--Weierstrass applies to the complex linear span of \(\{e^{ius}:u\neq0\}\) on \([-A,A]\) (which separates \(-A\) and \(A\) via e.g. \(u=1/A\) and contains \(1\) in its uniform closure), giving \(\varphi_n(\pm A)\to0\) and (3.6); both exterior tail bounds for \(|s|>A\) and \(|t|>A^3\) are verified algebraically and vanish upon letting \(n\to\infty\) and then \(A\to\infty\).

### Section 4 (pp. 7--22): Step III, small singular values via two fixed compressions
- **Section 4.1 (pp. 8--9):** The sequence \(\eta_n=1/l\ge n^{-1/4}\) (from \(n\ge n_l\ge l^4\)) yields bad-position proportion \(\beta_n\le1/l\) and at most \(n\sqrt{\beta_n}=o(n)\) bad rows/columns.
  For good positions, symmetrization gives (4.7); complex Esseen (4.8) follows from \(\min(|d_j|^2/u^2,1)\le\min((\Re d_j)^2/u^2,1)+\min((\Im d_j)^2/u^2,1)\); (4.9) uses \(\min\{1,|c_jd_{ij}|^2/(ua)^2\}\ge|d_{ij}|^2/(u^2+4\eta_n^2)\) on \(\{|d_{ij}|\le2\eta_n\}\); Gaussian randomization with \(g\sim\mathcal{CN}(0,I_n)\) proves the projection anti-concentration bound (4.10) cleanly.
- **Section 4.2, Lemma 4.1 (pp. 10--12):**
  1. The \(K=480\) sparse-large-coordinate bound uses symmetrization, Rademacher contraction for the \(1\)-Lipschitz function \(\psi(u)=\min(1,|u|)\), \(\mathbb E\|B^*\epsilon\|^2=n\), and McDiarmid's inequality (exponent \(-9n/3200\)).
  2. The small-coordinate bound \(\#\{i:|(Bx)_i|\le c_1\sqrt\vartheta\}\le n/2\) on sparse supports \(|F|\le5m\) uses (4.9), symmetrization over a countable rational family, row-interchange Hoeffding (\(e^{-n/32}\)), and an exact hyperplane-arrangement count after shrinking \(x\mapsto(1-t)x\) (which preserves all \(2n\) indicators while avoiding every hyperplane because all right-hand sides are strictly positive); for \(\vartheta\le\vartheta_0=10^{-6}\), the entropy sum \(5\vartheta\ln(e/(5\vartheta))+10\vartheta\ln(8e/(10\vartheta))<2.2\times10^{-4}<1/64\).
  3. Combining both bounds yields \(\|P_{F^c}y\|^2+\|P_{F^c}By\|^2\ge c_2m\); the greedy construction of \(S\) stops with \(|S|<m\) because if \(|F|\in[m,5m]\), taking \(y=\sum_l Z_lg_l\) gives \(2(1-e^{-1/4})\approx0.4424<1/2\) for the Markov failure probability of having \(\ge m/8>m/10\) coordinates of modulus \(\ge1/2\), while the expectation bound \(5c_0m<c_2m/4\) gives probability \(>3/4\) for the reverse inequality, a contradiction.
- **Section 4.2, Lemma 4.2 (pp. 12--13):** Setting \(U_0=\operatorname{span}(S(A),S(A^*),\text{singular vectors of }A\text{ above }K_\vartheta)\) gives \(\dim U_0\le4\vartheta n\) and \(\|B|_{U_0^\perp}\|\le K_\vartheta\).
  The recursion \(f(q-1)\le(1+K_R/q)f(q)\) holds (using \(1+2R^2\ge9\ge2\)); if the second clause of (4.12) fails, the harmonic-sum bound \(\sum_{q=q_0+1}^m q^{-1}\le 1+\ln(m/(q_0+1))\) and the choices \(\alpha_0=1/[200(1+K_R)]\) (crucially independent of \(\vartheta\)), \(C_0=40(1+K_R)\), and \(\ell_\vartheta=\alpha_0^{-1}\ln(10(1+K_\vartheta+R))\) force \(\|P_{U_0^\perp}Z\|_{\rm HS}^2\le de^{-4\alpha_0\ell}\), whence Courant--Fischer minimax on a subspace of dimension \(\ge d/2\) gives \(N_{M_{U_0}}(\alpha_0\ell)\ge d/2\).
- **Section 4.3, Lemma 4.3 (pp. 13--14):** For \(k(\ell,z)\ge20\ln n\) and \(d_0=\lfloor10\ln n\rfloor\le k/2\), successive selection of \(d_0\) distinct good rows yields at least \((m/2)^{d_0}\) sequences satisfying both the diagonal lower bound on \(Q^{(j)}\) and \(\|m_{i_j}Q^{(j)}\|\le2e^{-2\ell/5}\).
  Revealing rows outside the sequence first and then \(i_{d_0},\dots,i_1\) in reverse order ensures \(Q^{(j)}\) is measurable prior to revealing \(m_{i_j}\), so conditional application of (4.10) gives \(2np_0/m\le e^{-12}<e^{-10}\) and \(\sum_n\mathbb E|E_n|<\infty\).
- **Section 4.4, Lemma 4.4 (pp. 14--17):**
  1. For each good position, separating an open half-line outside a \(4n^{-4}\)-interval around a median from the opposite closed half-line and truncating at radius \(n^3\) yields disjoint \(E_0,E_1\) with \(\sigma(E_1)\ge p/8\), \(\sigma(E_0)\ge(1-p)/8\), and separation in \([n^{-4},n^4]\), validating the mixture representation with identical joint law of entry and mark and the Chernoff rectangle bound (4.14).
  2. The Schur-complement variational identity shows \(f_G(F)=\ln\det(I+G_{F,F})\) is submodular in \(F\) and has Loewner-monotone increments in \(G\), making \(g_G(F)=a|F|-f_G(F)\) supermodular with unique largest maximizer \(S_G\), monotone complement \(D_G=S_G^c\) (\(G_0\preceq G_1\implies D_{G_0}\subseteq D_{G_1}\)), and (4.15).
  3. In Lemma 4.4, \(n^{-8}V_FV_F^*\preceq W_FW_F^*\preceq n^8V_FV_F^*\) gives (4.17); iterative peeling via \(T_l=(e^{a/8}I+W_{F_l}W_{F_l}^*)^{-1/2}\) and \(K_l=(T_lW_{F_l})^*(T_lW_{F_l})\) gives \(|J_l|\ge\tau|F_l|\) (\(\tau=n^{-\gamma}/100\), \(\gamma=1/50\)), \(O(n^\gamma\ln n)\) rounds, and graph maximum degree \(\Delta_0=O_h(n^{3\gamma}\ln n)\) with \(h=20\).
  4. Absence of an independent set of size \(h\) among \(\ge 200\) marked vertices has probability \(\le n^{-100}\) (since \(9h(1-3\gamma)=169.2>100\)); erasing an independent marked set \(J\) of size \(h\) yields the recursive bound \(M_v\le(C_hn^{3\gamma}\ln n)^v\) (verified via \(\|T_ly\|\le h+e^{-a/16}\) and \(|(T_lw_j)^*T_ly|\ge\tau/2\) for \(j\in J\cap J_l\)) and erasure probability \(\le M_h(p/(1-p))^h\le n^{-15}\) (since \(h(1-3\gamma)=18.8>15\)), totaling \(\le n^{-12}\).
- **Section 4.5, Lemma 4.5 (pp. 17--20):** The Schur-complement identities (4.18) and the Gaussian-projection oscillation bound (4.19) are verified, giving the bad-area bound (4.20) with \(\sum_\ell|B_{n,\ell}|=O_{R,\vartheta}((\ln n)^{-7})\).
  On normal disks, Lemma 4.4 applies to all \(O_R(n(\ln n)^{21})\) triples \((i,\ell,C)\) without conditioning on normality, so Borel--Cantelli bounds marks in \(D_{G_i}\) by \(<200\) for all \(i\in I_C\).
  The Cramer-cofactor identity \(e^{2p_x(w)}=\lambda^2\|x\|^2\det\{E^*(M(w)^*M(w)+\lambda^2I)E\}\) makes \(p_x(w)=h(w)+\ln\|Q(w)^{1/2}x\|\) subharmonic; the submean and Jensen inequalities on \(B(z,r/2)\subset C\) yield \(Q(z)\preceq 4e^{-(1/2-10\kappa)\ell}G_i\), and the harmonic-mean Gram matrix \(G_C=(\sum_{i\in I_C}G_i^{-1})^{-1}\) satisfies (4.23), whence \(D=D_{G_C}\) has \(|D|<m/2\) (by (4.14)), \(H_C\subseteq D^c\) has \(\dim H_C\le20n^{1-\gamma}\) (by (4.15)), and (4.21) follows.
- **Section 4.6, Lemma 4.6 (pp. 20--21):** Iterating \(E_x(q-1)\le C_1(E_x(2q)+E_{Ax}(2q))\) along \(q_{r+1}=2q_r+1\) (starting at \(q_0=1\), stopping at the first \(2q_r\ge m/2\), which keeps \(q_r\le m\) and \(2q_r\le2m\le|S^c|\)) gives \(\|P_{S^c}x\|^2\le(2C_1)^L\max_{0\le j\le L}\|P_{D^c}A^jx\|^2\) in at most \(L=\lceil\log_2n\rceil+1\) steps; constructing \(B(Fx)=P_{S^c}x\) on \(F(T_0)\) and \(Y=\operatorname{ran}(P_{S^c}-BF)\) proves (4.24) with \(\dim Y\le(L+1)\dim H\).
  Summing \(U_0\) and all \(Y_{\ell,C}\) gives a \(z\)-independent subspace \(U_1\) with \(\dim U_1\le5\vartheta n\) and (4.25).
- **Section 4.7 (pp. 21--22):** Minimax interlacing plus factoring \(\det(A_V-zI_V)\) gives the uniform fixed-subspace integral bound (4.26).
  Combining the negligible exceptional set \(\mathcal E_n\), the \(k<20\ln n\) sum \(O(n/(\ln n)^2)\), (4.13) for \(\ell<n/(\ln n)^3\), (4.25) for \(\ell\ge n/(\ln n)^3\), and \(\sum_{j\ge0}2^jN_B(b2^j)\le(2/b)L_B\) gives \(\limsup_n\) bounded by a decaying tail in \(L_0\) plus \((8/\alpha_0+120)B_R(5\vartheta)\); letting \(L_0\to\infty\) and then \(\vartheta\downarrow0\) proves (4.6) and hence a.s. weak convergence \(\mu_n\to\mu\) on the original probability space.

### Section 5 (pp. 23--24): Necessity of Lindeberg's condition
- Jensen's formula on \(|z|=r\in(0,1)\) plus two applications of Jensen's inequality and bounded convergence of \(f_r(w)=\ln\min\{1,\max\{r,|w|\}\}\) give \(\liminf_{n\to\infty}n^{-1}\ln F_n(r)\ge(r^2-1)/2\) (5.1).
- If \(\Lambda_n(\eta)\ge\delta\in(0,1]\) along a subsequence, at least \(n\delta/2\) rows satisfy \(b_i\ge\delta/2\); on \(G_i=\{\max_j|a_{ij}|\le\eta\}\), \(\mathbb P(G_i)\ge e^{-2/\eta^2}\) (using \(1-x\ge e^{-2x}\) on \([0,1/2]\)) and \(\mathbb E(\|a_i\|^2\mid G_i)\le1-\delta/4\), whence the exact identity \(1-\mathbb E\|a_i\|=\frac12\mathbb E(1-\|a_i\|)^2\) yields (5.2) with \(\varepsilon_0=\frac12e^{-2/\eta^2}(1-\sqrt{1-\delta/4})^2>0\).
- Ordering \(m=\lfloor\alpha n\rfloor\) such rows first (\(0<\alpha<\min\{\delta/2,\varepsilon_0\}\)), Hadamard bounds \(\mathbb E v_m\le(1-\varepsilon_0+r)^m\) and conditional Gram--Schmidt plus conditional Cauchy--Schwarz bounds \(\mathbb E(v_{d+1}\mid B_d)\le v_d((n-d)/n+r^2)^{1/2}\), yielding (5.3).
- Averaging over \(|z|=r\), letting \(n\to\infty\) along the subsequence, and letting \(r\downarrow0\) by dominated convergence gives \(-1/2\le\alpha\ln(1-\varepsilon_0)+\frac12\int_0^{1-\alpha}\ln t\,dt<\frac12\int_0^1\ln t\,dt=-1/2\) (since \(1-\varepsilon_0<1-\alpha\le\sqrt t\) on \([1-\alpha,1]\)), a contradiction.

<a id="external-dependencies-and-boundaries"></a>
## External dependencies, minor observations, and audit boundaries

- **External inputs not re-audited:** The internal proofs of Zhou, Hu, Bai, and Silverstein (2024, *J. Theoret. Probab.* 37: 1199--1229, used in Section 2 for fixed-\(z\) a.s. weak convergence \(\nu_n(\cdot,z)\to\nu(\cdot,z)\) under Lindeberg's condition) and Bai (1997, Lemma 4.4) / Bai and Silverstein (2010, Lemmas 11.2, 11.5, 11.9, 11.11) were treated as cited external published results and were not re-audited here.
  Standard probability inequalities cited in Sections 3--4 (Bernstein, Esseen 1968 eq. (3.2), McDiarmid 1989, Hoeffding, Chernoff, and Rademacher contraction in Mohri--Muñoz Medina 2016 Lemma 14) were verified at their application interfaces.
- **Harmless conjugation notation slip in Lemma 4.4 (p. 16):** The vector \(a\) is defined as the conjugate transpose of a row of \(A\) (entries \(\bar a_{ij}\)), while the displayed formula writes \(w_j=(y_j^{(1)}-y_j^{(0)})Ve_j\) without conjugation bars; conjugating \(y_j^{(k)}\) leaves \(|y_j^{(1)}-y_j^{(0)}|\in[n^{-4},n^4]\) and \(n^{-8}V_FV_F^*\preceq W_FW_F^*\preceq n^8V_FV_F^*\) unchanged.
- **Stronger immediate scope of Section 5 (necessity):** Because \(f_r\) is bounded and continuous, \(\mathbb E\int f_r\,d\mu_n\to\int f_r\,d\mu\) holds already under weak convergence of \(\mu_n\to\mu\) in probability (or in expectation); thus Section 5 proves necessity of Lindeberg's condition (1.1) even for weak convergence in probability, not only almost surely.
- **Cross-\(n\) coupling:** Although Theorem 1.1 is stated for a single infinite double array \(\{x_{ij}:i,j\ge1\}\), every almost-sure argument in Sections 3--4 uses Borel--Cantelli summability over \(n\) (beyond the fixed-\(z\) Step I input), and Section 5 uses only \(\mu_n\to\mu\) a.s. (or in probability).
