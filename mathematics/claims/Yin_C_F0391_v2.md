---
author: Yin
---
# Support-equals-spectrum for matrix-valued affine elliptic and semicircular pencils under the CKMYZ26 linear-pencil rigidity criterion

Context: background related to [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#contract) (whose completed contract does not include Brown-support/spectrum equality) and the [CKMYZ26 v2 support-spectrum interfaces](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces).
This Claim isolates a self-contained conditional theorem showing that the Section 5 linear-pencil finiteness and rigidity criteria of CKMYZ26 v2 immediately yield \(\operatorname{supp}\mu_T=\operatorname{spec}(T)\) for arbitrary matrix-valued affine elliptic and semicircular pencils, without the scalar-polynomial restriction of CKMYZ26 v2 Theorem 1.3.

## Statement

Let \((\mathcal M,\tau)\) be a finite von Neumann algebra equipped with a faithful normal tracial state \(\tau\), let \(m\ge 1\) and \(n\ge 0\) be integers, and equip \(M_m(\mathcal M)\) with the faithful normal tracial state \(\varphi_m:=\operatorname{tr}_m\otimes\tau\), where \(\operatorname{tr}_m:=m^{-1}\operatorname{Tr}_m\) is the normalized trace on \(M_m(\mathbb C)\).
For any \(B\in M_m(\mathcal M)\), let \(1_m:=I_m\otimes 1\), write \(\Delta_m(B):=\Delta_{\varphi_m}(B)\) for the Fuglede--Kadison determinant, \(U_B(z):=\log\Delta_m(B-z1_m)\) for the logarithmic potential, \(\mu_B\) for the Brown measure of \(B\) with respect to \(\varphi_m\), and \(\operatorname{spec}(B):=\operatorname{spec}_{M_m(\mathcal M)}(B)\) for the spectrum of \(B\) in \(M_m(\mathcal M)\).
A standard semicircular element in a tracial von Neumann algebra is normalized to have mean \(0\) and variance \(1\) (hence spectrum \([-2,2]\) and operator norm \(2\)).
Let \(a_0,a_1,\dots,a_n\in M_m(\mathbb C)\) be arbitrary complex coefficient matrices.

Assume the following two linear-pencil statements (corresponding to Lemma 5.9 and Theorem 5.2 of [CKMYZ26 v2](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces)):

- **(H1) Potential finiteness for normalized semicircular pencils.** For every finite von Neumann algebra \((\mathcal N,\sigma)\) with a faithful normal tracial state, every \(d\ge 1\) and \(k\ge 1\), every free standard semicircular family \(\tilde s_1,\dots,\tilde s_k\in\mathcal N\), and every coefficient tuple \(B_1,\dots,B_k\in M_d(\mathbb C)\), the normalized pencil \(L:=I_d\otimes 1+\sum_{j=1}^k B_j\otimes \tilde s_j\in M_d(\mathcal N)\) satisfies \(\log\Delta_{\operatorname{tr}_d\otimes\sigma}(L)>-\infty\).
- **(H2) Harmonicity-to-invertibility rigidity.** For every finite von Neumann algebra \((\mathcal N,\sigma)\) with a faithful normal tracial state, every \(d\ge 1\) and \(k\ge 1\), every free standard semicircular family \(\tilde s_1,\dots,\tilde s_k\in\mathcal N\), every connected open domain \(\Omega\subset\mathbb C\), and every holomorphic matrix tuple \(B_1,\dots,B_k:\Omega\to M_d(\mathbb C)\) that is nonzero and irreducible at every \(z\in\Omega\), let \(L(z):=I_d\otimes 1+\sum_{j=1}^k B_j(z)\otimes \tilde s_j\); if \(D\subset\Omega\) is a connected open set on which \(z\mapsto\log\Delta_{\operatorname{tr}_d\otimes\sigma}(L(z))\) is harmonic and the no-intertwiner condition
  \[
   \{H\in M_d(\mathbb C):B_j(z)H=HB_j(z)^*\text{ for all }j=1,\dots,k\}=\{0\}
  \]
  holds at every \(z\in D\), and if \(L(z_*)\) is invertible in \(M_d(\mathcal N)\) for some \(z_*\in\Omega\), then \(L(z)\) is invertible in \(M_d(\mathcal N)\) for every \(z\in D\).

Then:

1. For every \(\rho\in[0,1)\) and every free standard elliptic family \((e_1,\dots,e_n)\) of parameter \(\rho\) in \((\mathcal M,\tau)\)---realized as \(e_j=a_\rho s_j+ib_\rho t_j\) with \(a_\rho:=\sqrt{(1+\rho)/2}\), \(b_\rho:=\sqrt{(1-\rho)/2}\), and \((s_1,\dots,s_n,t_1,\dots,t_n)\) a jointly free standard semicircular family in \((\mathcal M,\tau)\)---the matrix-valued affine elliptic pencil
   \[
    T_\rho:=a_0\otimes 1+\sum_{j=1}^n a_j\otimes e_j\in M_m(\mathcal M)
   \]
   satisfies
   \[
    \operatorname{supp}\mu_{T_\rho}=\operatorname{spec}(T_\rho).
   \]
2. For every free standard semicircular family \((s_1,\dots,s_n)\) in \((\mathcal M,\tau)\), the matrix-valued affine semicircular pencil
   \[
    T:=a_0\otimes 1+\sum_{j=1}^n a_j\otimes s_j\in M_m(\mathcal M)
   \]
   satisfies
   \[
    \operatorname{supp}\mu_T=\operatorname{spec}(T),
   \]
   and for every \(z_0\in\mathbb C\setminus\operatorname{spec}(T)\),
   \[
    \operatorname{dist}(z_0,\operatorname{spec}(T))=\operatorname{dist}(z_0,\operatorname{supp}\mu_T).
   \]

## Proof

The argument adapts the block-decomposition, elliptic-doubling, complex-rotation, and intertwiner-avoidance mechanism of CKMYZ26 v2 (Sections 2.2, 5.1, 5.6, and 6) directly to the rational factorization of a matrix-valued affine pencil, with all auxiliary steps supplied below so that only (H1), (H2), and standard established theorems are used.

### Step 1: Degenerate case and tracial preliminaries

By Brown's theorem (Haagerup--Schultz [HS07], Theorem 2.16), every bounded operator \(B\) in a finite von Neumann algebra \((\mathcal N,\sigma)\) with a faithful normal tracial state satisfies \(\operatorname{supp}\mu_B\subseteq\operatorname{spec}(B)\) and \((2\pi)^{-1}\nabla^2 U_B=\mu_B\) in the sense of distributions on \(\mathbb C\), so it suffices in both parts to prove the reverse inclusion \(\operatorname{spec}\subseteq\operatorname{supp}\mu\) (and the distance identity in Part 2).
If \(n=0\) or \(a_1=\dots=a_n=0\), then \(T_\rho=T=a_0\otimes 1\in M_m(\mathbb C)\otimes 1\), so \(\operatorname{spec}(a_0\otimes 1)=\operatorname{spec}(a_0)\) and \(\Delta_m(a_0\otimes 1-z1_m)=|\det(a_0-zI_m)|^{1/m}\); consequently \(\mu_{a_0\otimes 1}=m^{-1}\sum_{r=1}^m\delta_{\lambda_r(a_0)}\) (counting eigenvalues with algebraic multiplicity), which has support \(\operatorname{spec}(a_0)=\operatorname{spec}(a_0\otimes 1)\) and immediately gives both parts.
Assume henceforth that \(n\ge 1\) and not all \(a_1,\dots,a_n\) vanish.

We record four elementary tracial facts valid in every finite von Neumann algebra \((\mathcal N,\sigma)\) with a faithful normal tracial state (corresponding to CKMYZ26 v2, Propositions 2.8 and 2.11 and Lemmas 2.10, 6.3, and 6.6):

1. *Determinant block formula and rational push-forward.* The Fuglede--Kadison determinant \(\Delta_\sigma\) is multiplicative and invariant under similarity ([HS07]).
   For an upper block-triangular operator \(U=\begin{pmatrix}D_1&C\\0&D_2\end{pmatrix}\in M_{d_1+d_2}(\mathcal N)\), the factorization \(U=\begin{pmatrix}I&0\\0&D_2\end{pmatrix}\begin{pmatrix}I&C\\0&I\end{pmatrix}\begin{pmatrix}D_1&0\\0&I\end{pmatrix}\) and the identity \(\begin{pmatrix}I&-C\\0&I\end{pmatrix}=\operatorname{diag}(I,-I)\begin{pmatrix}I&C\\0&I\end{pmatrix}\operatorname{diag}(I,-I)\) give \(\Delta_{\operatorname{tr}_{d_1+d_2}\otimes\sigma}(\begin{pmatrix}I&C\\0&I\end{pmatrix})=1\), so induction yields
   \[
    \log\Delta_{\operatorname{tr}_m\otimes\sigma}(U)=\sum_{\ell=1}^q\frac{m_\ell}{m}\log\Delta_{\operatorname{tr}_{m_\ell}\otimes\sigma}(D_\ell)
   \]
   for any upper block-triangular \(U\in M_m(\mathcal N)\) with diagonal blocks \(D_\ell\in M_{m_\ell}(\mathcal N)\) (including the extended value \(-\infty\)).
   Moreover, \(U\) is invertible in \(M_m(\mathcal N)\) if and only if every \(D_\ell\) is invertible in \(M_{m_\ell}(\mathcal N)\): in the two-block case, invertibility of \(U\) makes the lower-right block of \(U^{-1}\) a right inverse of \(D_2\), hence a two-sided inverse by finiteness of \(M_{d_2}(\mathcal N)\), and block elimination \(U=\begin{pmatrix}I&CD_2^{-1}\\0&I\end{pmatrix}\begin{pmatrix}D_1&0\\0&D_2\end{pmatrix}\) (with inverse elimination factor \(\begin{pmatrix}I&-CD_2^{-1}\\0&I\end{pmatrix}\)) gives invertibility of \(D_1\) (and conversely), with induction giving the general case.
   Finally, for any \(B\in\mathcal N\) and any nonconstant rational function \(f=p/q\) with coprime polynomials \(p,q\) and no poles on \(\operatorname{spec}(B)\), \(q(B)\) is invertible and factoring \(p(\lambda)-zq(\lambda)\) over \(\mathbb C\) gives by multiplicativity
   \[
    \log\Delta_\sigma(f(B)-z1)=\log\Delta_\sigma(p(B)-zq(B))-\log\Delta_\sigma(q(B))=\int_{\mathbb C}\log|f(\lambda)-z|\,d\mu_B(\lambda),
   \]
   so \(\mu_{f(B)}=f_*\mu_B\) by uniqueness of the Riesz measure and hence \(\operatorname{supp}\mu_{f(B)}=f(\operatorname{supp}\mu_B)\) since \(\operatorname{supp}\mu_B\) is compact and \(f\) is continuous on it.

2. *Isolated spectral points belong to the Brown support.* Let \(B\in\mathcal N\) and suppose \(z_0\) is an isolated point of \(\operatorname{spec}(B)\) with \(z_0\notin\operatorname{supp}\mu_B\).
   Choose an open disk \(D\) centered at \(z_0\) whose closure \(\overline D\) is disjoint from \(\operatorname{supp}\mu_B\) and satisfies \(\overline D\cap\operatorname{spec}(B)=\{z_0\}\).
   Then \(U_B\) is harmonic on a neighborhood of \(\overline D\), so \(\partial_z U_B\) is holomorphic there.
   On \(\mathbb C\setminus\operatorname{spec}(B)\), differentiation of the Fuglede--Kadison determinant ([HS07], Lemma 2.7) gives \(2\partial_z U_B(z)=\sigma((z1-B)^{-1})\).
   Hence the Riesz spectral idempotent \(q:=(2\pi i)^{-1}\oint_{\partial D}(z1-B)^{-1}\,dz\in\mathcal N\) satisfies \(\sigma(q)=(\pi i)^{-1}\oint_{\partial D}\partial_z U_B(z)\,dz=0\) by Cauchy's theorem.
   Because \(z_0\) is an isolated spectral point, \(q\neq 0\); letting \(p\in\mathcal N\) be the orthogonal range projection of \(q\) (so \(p\neq 0\), \(pq=q\), and \(qp=p\) because \(q^2=q\)), traciality and faithfulness give \(0=\sigma(q)=\sigma(pq)=\sigma(qp)=\sigma(p)>0\), a contradiction.
   In particular, since \(\operatorname{supp}\mu_B\) is closed, if \(\operatorname{spec}(B)\setminus\operatorname{supp}\mu_B\) is finite, every point of it is isolated in \(\operatorname{spec}(B)\), so \(\operatorname{spec}(B)\setminus\operatorname{supp}\mu_B=\emptyset\).

3. *Subharmonicity of regularized and limiting potentials.* If \(D:W\to\mathcal N\) is norm-holomorphic on an open set \(W\subset\mathbb C\) and \(\epsilon>0\), put \(A:=D^*D+\epsilon 1\) and \(J_\epsilon:=(DD^*+\epsilon 1)^{-1}\).
   Differentiating \(\frac12\sigma(\log A)\) via \(\partial\sigma(\log A)=\sigma(A^{-1}\partial A)\) and using \(1-DA^{-1}D^*=\epsilon J_\epsilon\) yields
   \[
    \partial_{\bar w}\partial_w\Bigl(\frac12\sigma(\log A)\Bigr)=\frac12\sigma\bigl(A^{-1}D'^*(1-DA^{-1}D^*)D'\bigr)=\frac{\epsilon}{2}\sigma\bigl(A^{-1}D'^*J_\epsilon D'\bigr)\ge 0.
   \]
   Since \(\frac12\sigma(\log(D(w)^*D(w)+\epsilon 1))\) decreases monotonically to \(\log\Delta_\sigma(D(w))\) as \(\epsilon\downarrow 0\), the decreasing-limit theorem implies that \(w\mapsto\log\Delta_\sigma(D(w))\) is subharmonic or identically \(-\infty\) on each connected component of \(W\).

4. *Subharmonicity of \(L^{2\ell}\) Brown radii.* Let \(B:W\to\mathcal N\) be norm-holomorphic on an open set \(W\subset\mathbb C\), and define \(b(C):=\int_{\mathbb C}|z|^2\,d\mu_C(z)\) for \(C\in\mathcal N\).
   On any open subset \(W_0\subset W\) where \(\sup_{w\in W_0}\|B(w)\|<R\), polar integration of the mean-value identity \((2\pi)^{-1}\int_0^{2\pi}\log|re^{i\theta}-\lambda|\,d\theta=\log\max\{r,|\lambda|\}\) gives \(\int_{|z|<R}\log|z-\lambda|\,d^2z=\pi R^2\log R-\frac12\pi R^2+\frac12\pi|\lambda|^2\) for \(|\lambda|\le R\); integrating against \(\mu_{B(w)}\) (which is supported in \(\{|\lambda|<R\}\)) and applying Fubini's theorem yields
   \[
    b(B(w))=\frac{2}{\pi}\int_{|z|<R}\log\Delta_\sigma(B(w)-z1)\,d^2z-2R^2\log R+R^2.
   \]
   Replacing \(\log\Delta_\sigma(B(w)-z1)\) by \(\frac12\sigma(\log((B(w)-z1)^*(B(w)-z1)+\epsilon 1))\) produces subharmonic functions \(b_\epsilon(w)\) (by item 3 and mean-value integration over \(|z|<R\)) that decrease monotonically to the finite limit \(b(B(w))\) as \(\epsilon\downarrow 0\) (the integrand is bounded above uniformly on \(\{|z|<R\}\) for \(0<\epsilon\le R^2\) by \(\frac12\log(5R^2)\), since \(\|(B(w)-z1)^*(B(w)-z1)+\epsilon 1\|\le (2R)^2+R^2=5R^2\)); hence \(w\mapsto b(B(w))\) is subharmonic on \(W\).
   For every integer \(\ell\ge 1\), item 1 gives \(u_\ell(w):=\int_{\mathbb C}|z|^{2\ell}\,d\mu_{B(w)}(z)=b(B(w)^\ell)\), and for every holomorphic scalar function \(f\), \(e^{\operatorname{Re}f(w)}u_\ell(w)=b(e^{f(w)/2}B(w)^\ell)\) is subharmonic.
   Hence whenever \(h\) is harmonic near a closed disk and \(\log u_\ell\le h\) on its boundary (writing \(h=\operatorname{Re}f\) locally), the maximum principle for the subharmonic function \(e^{-h}u_\ell\) gives \(\log u_\ell\le h\) inside the disk, so \(\log u_\ell\) is subharmonic (or identically \(-\infty\)) on each connected component of \(W\).
   Consequently \(M_\ell(w):=\bigl(\int_{\mathbb C}|z|^{2\ell}\,d\mu_{B(w)}(z)\bigr)^{1/(2\ell)}=\exp((2\ell)^{-1}\log u_\ell(w))\) is finite and subharmonic on \(W\) (taking \(M_\ell\equiv 0\) on any component where \(u_\ell\equiv 0\)), and \(M_\ell(w)\uparrow r_B(B(w)):=\max\{|z|:z\in\operatorname{supp}\mu_{B(w)}\}\) as \(\ell\to\infty\) because \(\mu_{B(w)}\) is a compactly supported probability measure.

### Step 2: Rational factorization and holomorphic irreducible block decomposition

Fix \(\rho\in[0,1]\) and write \(e_j(1):=s_j\) for \(\rho=1\) and \(e_j(\rho):=a_\rho s_j+ib_\rho t_j\) for \(\rho\in[0,1)\), so that \(T_\rho=a_0\otimes 1+\sum_{j=1}^n a_j\otimes e_j(\rho)\) uniformly for \(\rho\in[0,1]\) (with \(T_1=T\)).
For every \(z\in\mathbb C\setminus\operatorname{spec}(a_0)\), the matrix \(a_0-zI_m\in\operatorname{GL}_m(\mathbb C)\) is invertible; define the rational matrix tuple
\[
 A_j(z):=(a_0-zI_m)^{-1}a_j\in M_m(\mathbb C(z))\qquad(j=1,\dots,n)
\]
and the normalized pencil
\[
 L_\rho(z):=I_m\otimes 1+\sum_{j=1}^n A_j(z)\otimes e_j(\rho)\in M_m(\mathcal M).
\]
Then \(T_\rho-z1_m=((a_0-zI_m)\otimes 1)L_\rho(z)\), so \(T_\rho-z1_m\) is invertible in \(M_m(\mathcal M)\) if and only if \(L_\rho(z)\) is invertible in \(M_m(\mathcal M)\), and multiplicativity of \(\Delta_m\) gives
\[
 U_{T_\rho}(z)=\frac{1}{m}\log|\det(a_0-zI_m)|+\log\Delta_m(L_\rho(z))\qquad(z\in\mathbb C\setminus\operatorname{spec}(a_0)).
\]

Let \(F:=\overline{\mathbb C(z)}\) be an algebraic closure of the rational function field \(\mathbb C(z)\).
Choose a maximal flag \(0=F_0\subsetneq F_1\subsetneq\dots\subsetneq F_q=F^m\) of subspaces invariant under all \(A_1(z),\dots,A_n(z)\in M_m(F)\).
Set \(m_\ell:=\dim_F(F_\ell/F_{\ell-1})\ge 1\) (\(\sum_{\ell=1}^q m_\ell=m\)), and choose a basis of \(F^m\) adapted to this flag to form \(S\in\operatorname{GL}_m(F)\) such that each \(S^{-1}A_j(z)S\) is upper block-triangular with diagonal blocks \(A_j^{(\ell)}\in M_{m_\ell}(F)\).
Maximality of the flag makes each quotient action \(A^{(\ell)}=(A_1^{(\ell)},\dots,A_n^{(\ell)})\) irreducible over the algebraically closed field \(F\).
By Burnside's theorem, for each \(\ell\in\{1,\dots,q\}\) there exist \(m_\ell^2\) words in \(A_1^{(\ell)},\dots,A_n^{(\ell)}\) (including the empty word \(I_{m_\ell}\)) that form an \(F\)-basis of \(M_{m_\ell}(F)\); let \(d_\ell\in F\setminus\{0\}\) be the determinant of their \(m_\ell^2\) vectorized columns.

The finitely many entries of \(S\), \(S^{-1}\), and all \(A_j^{(\ell)}\) generate a finite extension \(K/\mathbb C(z)\) inside \(F\).
Since \(\operatorname{char}\mathbb C(z)=0\), the primitive element theorem yields \(\theta\in K\) with \(K=\mathbb C(z)(\theta)\).
Let \(p(z,t)\in\mathbb C[z,t]\) be the minimal polynomial of \(\theta\) over \(\mathbb C(z)\) cleared of \(z\)-denominators and chosen primitive in \(\mathbb C[z][t]\) (so \(p\) is irreducible in \(\mathbb C[z,t]\) with \(\deg_t p\ge 1\)).
Every entry of \(S\), \(S^{-1}\), and \(A_j^{(\ell)}\), as well as each \(d_\ell\), can be written as \(f=U_f(z,\theta)/Q_f(z,\theta)\) with \(U_f,Q_f\in\mathbb C[z,t]\) and \(Q_f(z,\theta)\neq 0\) in \(K\).
For each nonzero element \(g\in K\) drawn from the finite list consisting of all denominators \(Q_f(z,\theta)\), all determinants \(d_\ell\), and one chosen nonzero matrix entry from each block \(A^{(\ell)}\) that is not identically zero over \(K\), take the minimal polynomial of \(g\) over \(\mathbb C(z)\) and clear denominators; its constant term (in the indeterminate of the minimal polynomial) is a nonzero polynomial in \(\mathbb C[z]\).
Define the finite exceptional set \(\Lambda\subset\mathbb C\) to be the union of:
- \(\operatorname{spec}(a_0)\) (which contains all poles of \(A_1(z),\dots,A_n(z)\));
- the zeros of the leading \(t\)-coefficient and the \(t\)-discriminant of \(p(z,t)\); and
- the zeros of the constant terms in \(\mathbb C[z]\) of the cleared minimal polynomials of every \(g\) in the finite list above.

Let \(\Omega\subset\mathbb C\setminus\Lambda\) be any simply connected domain.
Because the leading \(t\)-coefficient and \(t\)-discriminant of \(p(z,t)\) do not vanish on \(\Omega\), the equation \(p(z,t)=0\) defines \(\deg_t p\) distinct simple holomorphic roots on \(\Omega\); choose one holomorphic branch \(\theta:\Omega\to\mathbb C\).
Every polynomial relation in \(\mathbb C[z,t]\) satisfied by the algebraic element \(\theta\in K\) is divisible by \(p(z,t)\) in \(\mathbb C[z,t]\) (by Gauss's lemma) and therefore vanishes after substituting \(t=\theta(z)\) on \(\Omega\).
In particular, each element \(g\) in the finite list above satisfies its cleared minimal polynomial after substitution, whose nonvanishing constant term on \(\Omega\) prevents \(g(z)\) from vanishing anywhere on \(\Omega\).
Hence all denominators \(Q_f(z,\theta(z))\) are nonvanishing on \(\Omega\), making \(S:\Omega\to\operatorname{GL}_m(\mathbb C)\), \(S^{-1}\), and \(A_j^{(\ell)}:\Omega\to M_{m_\ell}(\mathbb C)\) holomorphic on \(\Omega\) with \(S(z)^{-1}A_j(z)S(z)\) upper block-triangular and diagonal tuples \(A^{(\ell)}(z)=(A_1^{(\ell)}(z),\dots,A_n^{(\ell)}(z))\).
Moreover, \(d_\ell(z)\neq 0\) on \(\Omega\), so the \(m_\ell^2\) chosen word matrices span \(M_{m_\ell}(\mathbb C)\) at every \(z\in\Omega\), which forces \(A^{(\ell)}(z)\) to be irreducible at every \(z\in\Omega\).
For each \(\ell\), either \(A^{(\ell)}\) is identically zero over \(K\) (in which case irreducibility forces \(m_\ell=1\)), or the chosen nonzero entry remains nonvanishing throughout \(\Omega\), so \(A^{(\ell)}(z)\) is nonzero at every \(z\in\Omega\).

Define on \(\Omega\) the block pencils and block potentials
\[
 T_{\rho,\ell}(z):=I_{m_\ell}\otimes 1+\sum_{j=1}^n A_j^{(\ell)}(z)\otimes e_j(\rho)\in M_{m_\ell}(\mathcal M),
 \qquad
 V_{\rho,\ell}(z):=\log\Delta_{m_\ell}(T_{\rho,\ell}(z)).
\]
Conjugating \(L_\rho(z)\) by \(S(z)\otimes 1\) and applying Step 1, item 1 yields, for every \(z\in\Omega\),
\[
 U_{T_\rho}(z)=\frac{1}{m}\log|\det(a_0-zI_m)|+\sum_{\ell=1}^q\frac{m_\ell}{m}V_{\rho,\ell}(z),
\]
and \(T_\rho-z1_m\) is invertible in \(M_m(\mathcal M)\) if and only if \(T_{\rho,\ell}(z)\) is invertible in \(M_{m_\ell}(\mathcal M)\) for every \(\ell=1,\dots,q\).

Each \(T_{\rho,\ell}(z)\) is a normalized semicircular pencil of the form in **(H1)**: directly with \(n\) variables \(s_1,\dots,s_n\) when \(\rho=1\), and with the \(2n\) jointly free standard semicircular variables \((s_1,\dots,s_n,t_1,\dots,t_n)\) and doubled holomorphic coefficient tuple
\[
 \widetilde A^{(\ell)}(z):=\bigl(a_\rho A_1^{(\ell)}(z),\dots,a_\rho A_n^{(\ell)}(z),\,ib_\rho A_1^{(\ell)}(z),\dots,ib_\rho A_n^{(\ell)}(z)\bigr)
\]
when \(0\le\rho<1\).
By **(H1)**, \(V_{\rho,\ell}(z)>-\infty\) for every \(z\in\Omega\), while \(V_{\rho,\ell}(z)\le\log\|T_{\rho,\ell}(z)\|<\infty\).
By Step 1, item 3, each \(V_{\rho,\ell}\) is finite and subharmonic on \(\Omega\).
Now let \(U\subseteq\Omega\setminus\operatorname{supp}\mu_{T_\rho}\) be open.
On \(U\), both \(U_{T_\rho}\) (since \(\mu_{T_\rho}(U)=0\)) and \(z\mapsto m^{-1}\log|\det(a_0-zI_m)|\) (since \(\Omega\cap\operatorname{spec}(a_0)=\emptyset\)) are harmonic.
Taking the distributional Laplacian on \(U\) gives \(\sum_{\ell=1}^q (m_\ell/m)\nabla^2 V_{\rho,\ell}=0\).
Because each \(\nabla^2 V_{\rho,\ell}\) is a nonnegative Radon measure and \(m_\ell/m>0\), every \(\nabla^2 V_{\rho,\ell}\) vanishes on \(U\), so Weyl's lemma implies that every \(V_{\rho,\ell}\) is harmonic on \(U\).

### Step 3: Proof of Part 1 (elliptic affine pencils, \(0\le\rho<1\))

Fix \(\rho\in[0,1)\) and let \(\Lambda\) be the finite exceptional set from Step 2.
Let \(D\) be any open disk with \(\overline D\subset\mathbb C\setminus(\operatorname{supp}\mu_{T_\rho}\cup\Lambda)\).
Pick \(z_*\in\mathbb C\setminus(\Lambda\cup\operatorname{spec}(T_\rho)\cup\overline D)\) (for instance, any \(z_*\) with \(|z_*|\) larger than \(\|T_\rho\|\) and \(\max\{|w|:w\in\Lambda\cup\overline D\}\)).
Because \(\Lambda\) is finite, \(\mathbb C\setminus(\Lambda\cup\overline D)\) is path-connected, so \(\overline D\) and \(z_*\) can be joined by a simple polygonal arc \(\gamma\subset\mathbb C\setminus\Lambda\) meeting \(\overline D\) at a single boundary point; taking a sufficiently small tubular neighborhood of \(\overline D\cup\gamma\) gives a simply connected domain \(\Omega\subset\mathbb C\setminus\Lambda\) containing \(D\) and \(z_*\).

Apply Step 2 on \(\Omega\).
Since \(z_*\notin\operatorname{spec}(T_\rho)\), every block pencil \(T_{\rho,\ell}(z_*)\) is invertible in \(M_{m_\ell}(\mathcal M)\).
Since \(D\subset\Omega\setminus\operatorname{supp}\mu_{T_\rho}\), every block potential \(V_{\rho,\ell}\) is harmonic on \(D\).
Fix \(\ell\in\{1,\dots,q\}\):
- If \(A^{(\ell)}\equiv 0\), then \(m_\ell=1\) and \(T_{\rho,\ell}(z)=1\) is invertible on \(D\).
- If \(A^{(\ell)}\) is nonzero and irreducible at every \(z\in\Omega\), consider the doubled holomorphic tuple \(\widetilde A^{(\ell)}(z)\) of \(2n\) matrices from Step 2.
  Because \(a_\rho=\sqrt{(1+\rho)/2}>0\), \(\widetilde A^{(\ell)}(z)\) has the same common invariant subspaces as \(A^{(\ell)}(z)\), hence is nonzero and irreducible at every \(z\in\Omega\).
  Moreover, \(\widetilde A^{(\ell)}(z)\) satisfies the no-intertwiner condition at every \(z\in\Omega\): if \(H\in M_{m_\ell}(\mathbb C)\) satisfies both \(a_\rho A_j^{(\ell)}(z)H=H(a_\rho A_j^{(\ell)}(z))^*\) and \(ib_\rho A_j^{(\ell)}(z)H=H(ib_\rho A_j^{(\ell)}(z))^*=-ib_\rho HA_j^{(\ell)}(z)^*\) for all \(j=1,\dots,n\), then dividing by \(a_\rho>0\) and \(ib_\rho\neq 0\) gives \(A_j^{(\ell)}(z)H=HA_j^{(\ell)}(z)^*\) and \(A_j^{(\ell)}(z)H=-HA_j^{(\ell)}(z)^*\), hence \(A_j^{(\ell)}(z)H=0\) for all \(j=1,\dots,n\).
  Thus \(\operatorname{Ran}(H)\subseteq\bigcap_{j=1}^n\ker A_j^{(\ell)}(z)\), which is a common invariant subspace of the nonzero irreducible tuple \(A^{(\ell)}(z)\) and must therefore be \(\{0\}\), forcing \(H=0\).
  Applying **(H2)** to \(\widetilde A^{(\ell)}\) on \((\Omega,D)\) with invertible \(T_{\rho,\ell}(z_*)\) shows that \(T_{\rho,\ell}(z)\) is invertible for every \(z\in D\).

Consequently \(T_\rho-z1_m\) is invertible for every \(z\in D\).
Since every point of \(\mathbb C\setminus(\operatorname{supp}\mu_{T_\rho}\cup\Lambda)\) belongs to such a disk \(D\), we obtain \(\operatorname{spec}(T_\rho)\setminus\operatorname{supp}\mu_{T_\rho}\subseteq\Lambda\), which is finite.
By Step 1, item 2 (applied to \((\mathcal N,\sigma)=(M_m(\mathcal M),\varphi_m)\)), it follows that \(\operatorname{spec}(T_\rho)\setminus\operatorname{supp}\mu_{T_\rho}=\emptyset\), hence \(\operatorname{supp}\mu_{T_\rho}=\operatorname{spec}(T_\rho)\).

### Step 4: Holomorphic rotation and boundary inclusion for \(\rho=1\)

Now consider \(T=a_0\otimes 1+\sum_{j=1}^n a_j\otimes s_j\in M_m(\mathcal M)\).
Form the tracial von Neumann free product \((\widetilde{\mathcal M},\widetilde\tau):=(\mathcal M,\tau)*(L(\mathbb F_n),\tau_{\mathrm{free}})\), which is a finite von Neumann algebra with a faithful normal tracial state \(\widetilde\tau\) extending \(\tau\) and contains a free standard semicircular family \(t_1,\dots,t_n\in\widetilde{\mathcal M}\) freely independent from \(\mathcal M\).
Equip \(M_m(\widetilde{\mathcal M})\) with \(\widetilde\varphi_m:=\operatorname{tr}_m\otimes\widetilde\tau\).
Because \(M_m(\mathcal M)\hookrightarrow M_m(\widetilde{\mathcal M})\) is an injective unital \(C^*\)-homomorphism preserving the tracial state, spectral permanence gives \(\operatorname{spec}_{M_m(\widetilde{\mathcal M})}(T)=\operatorname{spec}_{M_m(\mathcal M)}(T)\) and restriction invariance of the spectral distribution of \((T-z1_m)^*(T-z1_m)\) gives \(\Delta_{\widetilde\varphi_m}(T-z1_m)=\Delta_{\varphi_m}(T-z1_m)\) for all \(z\in\mathbb C\), hence the same Brown measure \(\mu_T\).

Define the entire norm-holomorphic family \(X:\mathbb C\to M_m(\widetilde{\mathcal M})\) by
\[
 X(w):=a_0\otimes 1+\sum_{j=1}^n a_j\otimes\bigl(\cos(w)s_j+\sin(w)t_j\bigr).
\]
For every \(x\in\mathbb R\), set \(s_j^{(x)}:=\cos(x)s_j+\sin(x)t_j\) and \(t_j^{(x)}:=-\sin(x)s_j+\cos(x)t_j\).
Because real orthogonal rotations preserve the covariance matrix of a jointly free standard semicircular family, \((s^{(x)},t^{(x)})\) has the same joint \(*\)-distribution as \((s,t)\).
By faithfulness of \(\widetilde\tau\), the correspondence \(s_j\mapsto s_j^{(x)}\), \(t_j\mapsto t_j^{(x)}\) extends to a \(\widetilde\tau\)-preserving \(*\)-automorphism \(\alpha_x\) of \(W^*(s,t)\subseteq\widetilde{\mathcal M}\).
Since \(\cos(x+iy)s_j+\sin(x+iy)t_j=\cosh(y)s_j^{(x)}+i\sinh(y)t_j^{(x)}\), we have \((\operatorname{id}_{M_m}\otimes\alpha_x)(X(iy))=X(x+iy)\) for all \(x,y\in\mathbb R\).
Hence the \(*\)-distribution under \(\widetilde\varphi_m\), the spectrum, the Brown measure, and the resolvent norms of \(X(x+iy)\) depend only on \(y=\operatorname{Im}w\).

Fix \(z_0\in\mathbb C\setminus\operatorname{spec}(T)\).
Then for all \(x\in\mathbb R\), \(X(x)-z_01_m\) is invertible with \(\|(X(x)-z_01_m)^{-1}\|=\|(T-z_01_m)^{-1}\|=:M<\infty\).
Moreover, since \(\|s_j^{(x)}\|=\|t_j^{(x)}\|=2\),
\[
 \sup_{x\in\mathbb R}\|X(x+iy)-X(x)\|
 \le 2\bigl(|\cosh(y)-1|+|\sinh(y)|\bigr)\sum_{j=1}^n\|a_j\|
 \longrightarrow 0\qquad(y\to 0).
\]
Choose \(a>0\) so that \(\sup_{x\in\mathbb R}\|X(x+iy)-X(x)\|\le(2M)^{-1}\) for all \(y\in(-a,a)\).
By the Neumann series, \(R(w):=(X(w)-z_01_m)^{-1}\) is norm-holomorphic on the strip \(S_a:=\{w\in\mathbb C:|\operatorname{Im}w|<a\}\) and satisfies \(\|R(w)\|\le 2M\) throughout \(S_a\).

Recall that any finite subharmonic function \(u(x+iy)=\psi(y)\) on \(S_a\) depending only on \(y\) is convex on \((-a,a)\): testing \(\nabla^2 u\ge 0\) against \(\chi(x)\eta(y)\) with nonnegative \(\chi\in C_c^\infty(\mathbb R)\) and \(\eta\in C_c^\infty(-a,a)\) gives \(\psi''\ge 0\) in distributions, and the area-mean characterization of subharmonic functions makes the agreement with a convex function pointwise (CKMYZ26 v2, Lemma 2.12).
Apply Step 1, item 4 to \(R(w)\) in \((M_m(\widetilde{\mathcal M}),\widetilde\varphi_m)\): for each integer \(\ell\ge 1\), \(M_\ell(w)=\bigl(\int|z|^{2\ell}\,d\mu_{R(w)}(z)\bigr)^{1/(2\ell)}\) is finite, subharmonic on \(S_a\), and depends only on \(y=\operatorname{Im}w\), so \(y\mapsto M_\ell(iy)\) is convex on \((-a,a)\).
Hence
\[
 F(y):=r_B(R(iy))=\sup_{\ell\ge 1}M_\ell(iy)\le 2M
\]
is finite and convex on \((-a,a)\), and therefore continuous at \(y=0\).

Similarly, faithfully representing \(M_m(\widetilde{\mathcal M})\subset B(\mathcal H)\) on a Hilbert space \(\mathcal H\), for every integer \(j\ge 0\) the function \(w\mapsto\log\|R(w)^{2^j}\|=\sup_{\|\xi\|=\|\eta\|=1}\log|\langle R(w)^{2^j}\xi,\eta\rangle|\) is continuous (since \(R(w)^{2^j}\) is invertible and norm-continuous) and subharmonic on \(S_a\).
By submultiplicativity \(\|R(w)^{2^{j+1}}\|\le\|R(w)^{2^j}\|^2\) and Gelfand's spectral radius formula, the sequence \(2^{-j}\log\|R(w)^{2^j}\|\) decreases pointwise on \(S_a\) to \(\log r_{\mathrm{op}}(R(w))\), which is finite everywhere because \(r_{\mathrm{op}}(R(w))\ge\|R(w)^{-1}\|^{-1}=\|X(w)-z_01_m\|^{-1}>0\).
By the decreasing-limit theorem and convexity of \(\exp\), \(w\mapsto r_{\mathrm{op}}(R(w))\) is finite, subharmonic, and \(x\)-independent on \(S_a\), so \(G(y):=r_{\mathrm{op}}(R(iy))\le 2M\) is finite and convex on \((-a,a)\), hence also continuous at \(y=0\).

For every \(y\in(0,a)\), put \(\rho_y:=1/\cosh(2y)\in(0,1)\) and observe that \(a_{\rho_y}=\cosh(y)/\sqrt{\cosh(2y)}\) and \(b_{\rho_y}=\sinh(y)/\sqrt{\cosh(2y)}\), so \(\cosh(y)s_j+i\sinh(y)t_j=\sqrt{\cosh(2y)}\,e_j(\rho_y)\).
Thus
\[
 X(iy)=a_0\otimes 1+\sum_{j=1}^n\bigl(\sqrt{\cosh(2y)}\,a_j\bigr)\otimes e_j(\rho_y)
\]
is a matrix-valued affine elliptic pencil of parameter \(\rho_y\in(0,1)\) in \((\widetilde{\mathcal M},\widetilde\tau)\).
Applying Step 3 to \(X(iy)\) gives \(\operatorname{spec}(X(iy))=\operatorname{supp}\mu_{X(iy)}\).
Because \(z_0\notin\operatorname{spec}(X(iy))\), applying the spectral mapping theorem and Step 1, item 1 to the rational function \(f(\lambda)=(\lambda-z_0)^{-1}\) yields \(\operatorname{spec}(R(iy))=f(\operatorname{spec}(X(iy)))=f(\operatorname{supp}\mu_{X(iy)})=\operatorname{supp}\mu_{R(iy)}\), and therefore \(F(y)=G(y)\) for all \(y\in(0,a)\).
Letting \(y\downarrow 0\) and using continuity of \(F\) and \(G\) at \(0\) gives \(F(0)=G(0)\).
Because \(R(0)=(T-z_01_m)^{-1}\), the same rational-mapping identities give
\[
 F(0)=\frac{1}{\operatorname{dist}(z_0,\operatorname{supp}\mu_T)},
 \qquad
 G(0)=\frac{1}{\operatorname{dist}(z_0,\operatorname{spec}(T))},
\]
which proves \(\operatorname{dist}(z_0,\operatorname{spec}(T))=\operatorname{dist}(z_0,\operatorname{supp}\mu_T)\) for every \(z_0\in\mathbb C\setminus\operatorname{spec}(T)\).
Finally, if \(z\in\partial\operatorname{spec}(T)\), choose \(z_k\in\mathbb C\setminus\operatorname{spec}(T)\) with \(z_k\to z\); then \(\operatorname{dist}(z_k,\operatorname{supp}\mu_T)=\operatorname{dist}(z_k,\operatorname{spec}(T))\le|z_k-z|\to 0\), so \(z\in\operatorname{supp}\mu_T\) by closedness of \(\operatorname{supp}\mu_T\).
Thus \(\partial\operatorname{spec}(T)\subseteq\operatorname{supp}\mu_T\).

### Step 5: Eliminating the open gap \(\operatorname{spec}(T)\setminus\operatorname{supp}\mu_T\) for \(\rho=1\)

Suppose for contradiction that \(U:=\operatorname{spec}(T)\setminus\operatorname{supp}\mu_T\neq\emptyset\).
Because \(\partial\operatorname{spec}(T)\subseteq\operatorname{supp}\mu_T\) by Step 4 and \(\operatorname{supp}\mu_T\) is closed, every point of \(U\) lies in the interior of \(\operatorname{spec}(T)\) and away from \(\operatorname{supp}\mu_T\), so \(U\) is a nonempty open subset of \(\mathbb C\).
Let \(\Lambda\) be the finite exceptional set from Step 2 (at \(\rho=1\)).
Choose an open disk \(D\) with \(\overline D\subset U\setminus\Lambda\), choose \(z_*\in\mathbb C\setminus(\Lambda\cup\operatorname{spec}(T))\), and construct (as in Step 3) a simply connected domain \(\Omega\subset\mathbb C\setminus\Lambda\) containing \(D\) and \(z_*\).
By Step 2 applied on \(\Omega\) at \(\rho=1\), every block pencil \(T_{1,\ell}(z_*)\) is invertible in \(M_{m_\ell}(\mathcal M)\) and every block potential \(V_{1,\ell}\) is harmonic on \(D\).

Partition the block indices \(\ell\in\{1,\dots,q\}\) into three classes:
1. Zero blocks (\(A^{(\ell)}\equiv 0\), \(m_\ell=1\)): here \(T_{1,\ell}(z)=1\) is invertible throughout \(\Omega\).
2. Nonzero irreducible blocks whose tuple \(A^{(\ell)}(z)\) is pointwise simultaneously similar to \(A^{(\ell)}(z_*)\) throughout \(\Omega\) (that is, for every \(z\in\Omega\) there exists \(S_z\in\operatorname{GL}_{m_\ell}(\mathbb C)\) with \(A_j^{(\ell)}(z)=S_z A_j^{(\ell)}(z_*)S_z^{-1}\) for all \(j=1,\dots,n\)): here \(T_{1,\ell}(z)=(S_z\otimes 1)T_{1,\ell}(z_*)(S_z^{-1}\otimes 1)\) is invertible throughout \(\Omega\) because \(T_{1,\ell}(z_*)\) is invertible.
3. The remaining nonzero irreducible blocks \(\ell\in\mathcal I\): for each \(\ell\in\mathcal I\), define the intertwiner locus
   \[
    E_\ell:=\bigl\{z\in\Omega:\exists H\in M_{m_\ell}(\mathbb C)\setminus\{0\}\text{ such that }A_j^{(\ell)}(z)H=HA_j^{(\ell)}(z)^*\text{ for all }j=1,\dots,n\bigr\}.
   \]

We claim that for every \(\ell\in\mathcal I\), the set \(E_\ell\) is closed in \(\Omega\) and has empty interior (CKMYZ26 v2, Lemmas 5.6 and 5.24).
Closedness in \(\Omega\) holds because \(z\in E_\ell\) if and only if the continuous family of linear maps \(H\mapsto(A_j^{(\ell)}(z)H-HA_j^{(\ell)}(z)^*)_{j=1}^n\) on \(M_{m_\ell}(\mathbb C)\) has rank strictly less than \(m_\ell^2\).
For any \(z\in E_\ell\) and any nonzero intertwiner \(H\in M_{m_\ell}(\mathbb C)\), the identity \(A_j^{(\ell)}(z)(Hv)=H(A_j^{(\ell)}(z)^*v)\) shows that \(\operatorname{Ran}(H)\subseteq\mathbb C^{m_\ell}\) is a nonzero common invariant subspace of the irreducible tuple \(A^{(\ell)}(z)\), so \(\operatorname{Ran}(H)=\mathbb C^{m_\ell}\) and \(H\in\operatorname{GL}_{m_\ell}(\mathbb C)\).
Hence \(A_j^{(\ell)}(z)=HA_j^{(\ell)}(z)^*H^{-1}\) for every \(j\).
For any word \(w=(j_1,\dots,j_r)\) with reversed word \(w^{\mathrm{rev}}:=(j_r,\dots,j_1)\), writing \(A_w^{(\ell)}:=A_{j_1}^{(\ell)}\cdots A_{j_r}^{(\ell)}\), we obtain
\[
 A_w^{(\ell)}(z)=H\bigl(A_{w^{\mathrm{rev}}}^{(\ell)}(z)\bigr)^*H^{-1},
 \qquad
 \operatorname{Tr}\bigl(A_w^{(\ell)}(z)\bigr)=\overline{\operatorname{Tr}\bigl(A_{w^{\mathrm{rev}}}^{(\ell)}(z)\bigr)}.
\]
If \(E_\ell\) contained a nonempty open disk \(W\subset\Omega\), then on \(W\) every holomorphic word trace \(z\mapsto\operatorname{Tr}(A_w^{(\ell)}(z))\) would coincide with an antiholomorphic function, hence would be constant on \(W\), and therefore constant on all of the connected domain \(\Omega\) by the identity theorem.
By Procesi's invariant theorem (Procesi 1976, Theorem 1.3), traces of words generate the ring of polynomial invariants of \(\operatorname{GL}_{m_\ell}(\mathbb C)\) acting by simultaneous conjugation on \(M_{m_\ell}(\mathbb C)^n\).
Because irreducibility makes the representation of \(\mathbb C\langle x_1,\dots,x_n\rangle\) determined by \(A^{(\ell)}(z)\) simple, its \(\operatorname{GL}_{m_\ell}(\mathbb C)\)-orbit is Zariski closed, and polynomial invariants separate disjoint Zariski-closed orbits of a reductive group.
Therefore \(A^{(\ell)}(z)\) would be simultaneously similar to \(A^{(\ell)}(z_*)\) for every \(z\in\Omega\), contradicting \(\ell\in\mathcal I\).
Thus \(E_\ell\) is closed in \(\Omega\) with empty interior.

Because \(\mathcal I\) is finite, \(\bigcup_{\ell\in\mathcal I}E_\ell\) is closed in \(\Omega\) with empty interior.
Hence there exists a nonempty open disk \(D'\subset D\) disjoint from \(\bigcup_{\ell\in\mathcal I}E_\ell\).
On \(D'\), every block \(\ell\in\mathcal I\) is nonzero irreducible on \(\Omega\), has harmonic potential \(V_{1,\ell}\) on \(D'\), satisfies the no-intertwiner condition at every \(z\in D'\), and has invertible \(T_{1,\ell}(z_*)\) at \(z_*\in\Omega\).
Applying **(H2)** yields invertibility of \(T_{1,\ell}(z)\) on \(D'\) for every \(\ell\in\mathcal I\).
Combining all three block classes, every \(T_{1,\ell}(z)\) is invertible for every \(z\in D'\), so \(T-z1_m\) is invertible throughout \(D'\) by Step 2.
This contradicts \(D'\subset D\subset U\subseteq\operatorname{spec}(T)\).
Hence \(\operatorname{spec}(T)\setminus\operatorname{supp}\mu_T=\emptyset\), and \(\operatorname{supp}\mu_T=\operatorname{spec}(T)\).

## Dependencies and scope

This version repairs the two localized Step 1 formulas identified in the independent review [Yin_R_F0394_v1.md](../audits/reviews/Yin_R_F0394_v1.md#finding) of [Yin_C_F0391_v1.md](Yin_C_F0391_v1.md) (the sign of \(CD_2^{-1}\) in upper block-triangular elimination and the factor \(1/2\) in the uniform upper bound \(\frac12\log(5R^2)\)) and makes explicit the primitive-polynomial choice in Step 2 and the exterior choice of \(z_*\) and polygonal arc in Step 3; the Statement and the remainder of the argument are unchanged.
The theorem above is stated explicitly as a conditional implication from **(H1)** and **(H2)** so that its proof status does not overclaim an independent audit of the internal Section 5 proofs of CKMYZ26 v2.
The external correspondence is documented in [CKMYZ26/Yin_U001.md](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces): **(H1)** is Lemma 5.9 (p. 49) and **(H2)** is Theorem 5.2 (p. 43) of `arXiv:2611.12785v2` (25 November 2026), whose internal proofs in Sections 5.2--5.6 were not independently audited here.
Aside from **(H1)** and **(H2)**, the proof uses only established standard results: Brown's theorem and Fuglede--Kadison determinant multiplicativity and differentiation ([HS07]), Burnside's theorem on irreducible matrix algebras over algebraically closed fields, the primitive element theorem, Procesi's invariant theorem and reductive GIT separation of closed simple-representation orbits, Weyl's lemma and standard subharmonicity theorems, Gelfand's spectral radius formula, and the tracial free product of finite von Neumann algebras.
Removing the conditional hypotheses to obtain an unconditional local theorem reduces strictly to verifying **(H1)** and **(H2)** (that is, auditing CKMYZ26 v2 Lemma 5.9 and Sections 5.2--5.6).
Remark (outside the proved Statement): by standard matrix Schur linearization of \(P(s)-zI_m\) into a larger affine pencil, the same reduction extends directly to matrix-valued noncommutative polynomials \(P(s)\in M_m(\mathcal M)\).

## Current assessment

[Selected decision](#decision-proved)

## Assessment history

### Decision proved

| Field | Value |
| --- | --- |
| date | 2026-12-14T12:16 |
| status | proved |
| reason | The complete conditional proof from (H1) and (H2) to Parts 1 and 2 passes independent review in Yin_R_F0394_v2 after repairing both localized Step 1 formulas from Yin_R_F0394_v1; removing (H1) and (H2) remains separate and requires auditing CKMYZ26 v2 Lemma 5.9 and Sections 5.2--5.6. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact conditional statement for arbitrary matrix-valued affine elliptic and semicircular pencils under (H1) and (H2). |
| argument | [Complete proof](#proof) | Self-contained five-step conditional proof (tracial preliminaries, algebraic-closure Burnside decomposition, elliptic doubling, free-product holomorphic rotation, and intertwiner-avoidance rigidity). |
| review | [Independent gap-repair recheck](../audits/reviews/Yin_R_F0394_v2.md#finding) | Independent verification of all repaired passages in v2 combined with verified unchanged independent coverage from Yin_R_F0394_v1. |
