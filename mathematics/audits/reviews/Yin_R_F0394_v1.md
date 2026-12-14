---
author: Yin
---
# Independent whole-proof review of Yin_C_F0391_v1 (support-equals-spectrum for matrix-valued affine elliptic and semicircular pencils under (H1)–(H2))

## Finding

Review timestamp: 2026-12-14T12:15 UTC.
Human record author: Yin.
Review arrangement: independently reviewed in a fresh isolated subagent context with no participation in proof development and no access to proposer dialogue, development summaries, author defenses, or prior conclusions, including verification of the minor local slip fixes in Step 1 and the clarifying precisions in Steps 2–3.
Input sequence: the reviewer read the governing audit, format, and layout rules (`framework/rules/proof-audits.md`, `framework/material-format.md`, `framework/rules/organization.md`), the complete fixed Claim [Yin_C_F0391_v1.md](../../claims/Yin_C_F0391_v1.md) (Statement, Proof, and Dependencies and scope), and [Yin_U001.md](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces), together with a targeted bibliography check in `mathematics/literature/references.bib`.

**Overall mathematical verdict: PASS (conditional on (H1) and (H2)).**
Every substantive obligation in the Statement and Steps 1–5 is supported by the complete supplied proof, with no substantive mathematical gap or unresolved conditional interface found.

### Decisive checked evidence by obligation

**Statement, quantifiers, normalizations, and edge cases ([Statement](../../claims/Yin_C_F0391_v1.md#statement)).**
Verified.
For any finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state \(\tau\), \(M_m(\mathcal M)\) with \(\varphi_m=\operatorname{tr}_m\otimes\tau\) is a finite von Neumann algebra with faithful normal tracial state.
The standard semicircular normalization (mean \(0\), variance \(1\), spectrum \([-2,2]\), operator norm \(2\)) matches the elliptic parameterization \(e_j=a_\rho s_j+ib_\rho t_j\) with \(a_\rho=\sqrt{(1+\rho)/2}\) and \(b_\rho=\sqrt{(1-\rho)/2}\).
Both conditional hypotheses **(H1)** and **(H2)** are universally quantified over all finite tracial von Neumann algebras \((\mathcal N,\sigma)\) and all \(d\ge 1\), \(k\ge 1\), ensuring that Step 2 can invoke **(H1)** with \(k=n\) and \(k=2n\), Step 3 can invoke **(H2)** with \(k=2n\), and Step 4 can apply Part 1 inside the enlarged free product algebra \((\widetilde{\mathcal M},\widetilde\tau)\).
The degenerate cases \(n=0\) and \(a_1=\dots=a_n=0\) are resolved directly in Step 1 via spectral permanence for \(M_m(\mathbb C)\otimes 1\hookrightarrow M_m(\mathcal M)\) and \(\Delta_m((a_0-zI_m)\otimes 1)=|\det(a_0-zI_m)|^{1/m}\), giving \(\mu_{a_0\otimes 1}=m^{-1}\sum_{r=1}^m\delta_{\lambda_r(a_0)}\) with support \(\operatorname{spec}(a_0)=\operatorname{spec}(a_0\otimes 1)\).
The cases \(m=1\), singular \(a_0\) (including \(0\in\operatorname{spec}(a_0)\)), and spectra with isolated points or empty interior are all accommodated, and \(\operatorname{dist}(z_0,\operatorname{supp}\mu_T)\) and \(\operatorname{dist}(z_0,\operatorname{spec}(T))\) are strictly positive and finite for every \(z_0\in\mathbb C\setminus\operatorname{spec}(T)\).

**Step 1: Tracial preliminaries ([Proof](../../claims/Yin_C_F0391_v1.md#proof), items 1–4).**
Verified.

- *Upper block-triangular determinant and invertibility (item 1):* Direct multiplication confirms \(\begin{pmatrix}I&0\\0&D_2\end{pmatrix}\begin{pmatrix}I&C\\0&I\end{pmatrix}\begin{pmatrix}D_1&0\\0&I\end{pmatrix}=\begin{pmatrix}D_1&C\\0&D_2\end{pmatrix}\) and \(\begin{pmatrix}I&CD_2^{-1}\\0&I\end{pmatrix}\begin{pmatrix}D_1&0\\0&D_2\end{pmatrix}=U\) with inverse elimination factor \(\begin{pmatrix}I&-CD_2^{-1}\\0&I\end{pmatrix}\).
  Conjugation by \(\operatorname{diag}(I,-I)\) gives \(\Delta(\begin{pmatrix}I&C\\0&I\end{pmatrix})=1\), and finiteness of \(M_{d_2}(\mathcal N)\) upgrades right-invertibility of \(D_2\) to two-sided invertibility; induction yields both the log-determinant sum and the invertibility equivalence.
- *Rational push-forward (item 1):* For nonconstant \(f=p/q\) with coprime \(p,q\) and no poles on \(\operatorname{spec}(B)\), \(q(B)\) is invertible and factoring \(p(\lambda)-zq(\lambda)\) over \(\mathbb C\) gives \(\log\Delta_\sigma(f(B)-z1)=\int_{\mathbb C}\log|f(\lambda)-z|\,d\mu_B(\lambda)\), whence \(\mu_{f(B)}=f_*\mu_B\) and \(\operatorname{supp}\mu_{f(B)}=f(\operatorname{supp}\mu_B)\).
- *Isolated spectral points (item 2):* On \(\mathbb C\setminus\operatorname{spec}(B)\), \(2\partial_z U_B(z)=\sigma((z1-B)^{-1})\) (sign and constant confirmed), so harmonicity of \(U_B\) near \(\overline D\) forces \(\sigma(q)=0\) for the nonzero Riesz spectral idempotent \(q\); its orthogonal range projection \(p\neq 0\) satisfies \(pq=q\) and \(qp=p\), giving the contradiction \(0=\sigma(q)=\sigma(p)>0\).
- *Regularized subharmonicity and \(L^{2\ell}\) Brown radii (items 3–4):* With \(A=D^*D+\epsilon 1\) and \(J_\epsilon=(DD^*+\epsilon 1)^{-1}\), \(1-DA^{-1}D^*=\epsilon J_\epsilon\) yields \(\partial_{\bar w}\partial_w(\frac12\sigma(\log A))=\frac\epsilon2\sigma(A^{-1}D'^*J_\epsilon D')\ge 0\).
  On \(W_0\) with \(\sup_{W_0}\|B\|<R\), polar integration yields the displayed \(b(B(w))\) identity, and the norm bound \(\|(B(w)-z1)^*(B(w)-z1)+\epsilon 1\|\le 5R^2\) gives the uniform integrand upper bound \(\frac12\log(5R^2)\) for all \(R>0\) and \(0<\epsilon\le R^2\), justifying monotone convergence \(b_\epsilon\downarrow b\) and subharmonicity of \(b(B(w))\), \(\log u_\ell(w)\), and \(M_\ell(w)\uparrow r_B(B(w))\).

**Step 2: Rational factorization and holomorphic irreducible block decomposition ([Proof](../../claims/Yin_C_F0391_v1.md#proof)).**
Verified.
Passing to the algebraic closure \(F=\overline{\mathbb C(z)}\), a maximal common invariant flag and Burnside's theorem produce \(S\in\operatorname{GL}_m(F)\), \(F\)-irreducible diagonal tuples \(A^{(\ell)}\), and nonzero word-basis determinants \(d_\ell\in K\setminus\{0\}\) in a finite simple extension \(K=\mathbb C(z)(\theta)\).
Choosing the cleared minimal polynomial \(p(z,t)\in\mathbb C[z,t]\) primitive in \(\mathbb C[z][t]\) ensures by Gauss's lemma that every polynomial relation in \(\mathbb C[z,t]\) satisfied by \(\theta\) is divisible by \(p(z,t)\) in \(\mathbb C[z,t]\) and vanishes directly upon substituting a holomorphic branch \(\theta:\Omega\to\mathbb C\) on any simply connected \(\Omega\subset\mathbb C\setminus\Lambda\).
Excluding the zeros of the leading \(t\)-coefficient, \(t\)-discriminant, and constant terms of the cleared minimal polynomials of all denominators, \(d_\ell\), and chosen nonzero block entries preserves holomorphicity, irreducibility, and nonvanishing of every nonzero block on \(\Omega\).
Hypothesis **(H1)** yields finiteness of every \(V_{\rho,\ell}\), and Weyl's lemma with nonnegative Radon measures \(\nabla^2 V_{\rho,\ell}\) transfers harmonicity of \(U_{T_\rho}\) on \(U\subseteq\Omega\setminus\operatorname{supp}\mu_{T_\rho}\) to every block potential \(V_{\rho,\ell}\).

**Step 3: Elliptic affine pencils, \(0\le\rho<1\) ([Proof](../../claims/Yin_C_F0391_v1.md#proof)).**
Verified.
Picking \(z_*\in\mathbb C\setminus(\Lambda\cup\operatorname{spec}(T_\rho)\cup\overline D)\) and a simple polygonal arc \(\gamma\subset\mathbb C\setminus\Lambda\) meeting \(\overline D\) at one boundary point gives a simply connected tubular neighborhood \(\Omega\subset\mathbb C\setminus\Lambda\) containing \(D\) and \(z_*\).
For every nonzero irreducible block \(A^{(\ell)}\), since \(a_\rho,b_\rho>0\), the doubled \(2n\)-tuple \(\widetilde A^{(\ell)}(z)\) shares the same invariant subspaces and satisfies the no-intertwiner condition everywhere on \(\Omega\) (as \(A_j^{(\ell)}(z)H=HA_j^{(\ell)}(z)^*=-HA_j^{(\ell)}(z)^*\) forces \(\operatorname{Ran}(H)\subseteq\bigcap_j\ker A_j^{(\ell)}(z)=\{0\}\)).
Applying **(H2)** with \(k=2n\) gives \(\operatorname{spec}(T_\rho)\setminus\operatorname{supp}\mu_{T_\rho}\subseteq\Lambda\), which is finite and hence empty by Step 1, item 2.

**Step 4: Holomorphic rotation and boundary inclusion for \(\rho=1\) ([Proof](../../claims/Yin_C_F0391_v1.md#proof)).**
Verified.
The tracial free product embedding \((\mathcal M,\tau)\hookrightarrow(\widetilde{\mathcal M},\widetilde\tau)=(\mathcal M,\tau)*(L(\mathbb F_n),\tau_{\mathrm{free}})\) preserves \(\operatorname{spec}(T)\) and \(\mu_T\) and supplies a free standard semicircular copy \((t_1,\dots,t_n)\).
Real-orthogonal invariance yields the \(\widetilde\tau\)-preserving \(*\)-automorphism \(\alpha_x\) of \(W^*(s,t)\) with \((\operatorname{id}_{M_m}\otimes\alpha_x)(X(iy))=X(x+iy)\), making spectrum, Brown measure, and resolvent norms \(x\)-independent.
For \(z_0\in\mathbb C\setminus\operatorname{spec}(T)\), the uniform bound \(\|X(x+iy)-X(x)\|\le 2(|\cosh(y)-1|+|\sinh(y)|)\sum_j\|a_j\|\to 0\) justifies the bounded norm-holomorphic Neumann series \(R(w)=(X(w)-z_01_m)^{-1}\) on \(S_a\).
Step 1, item 4 and Gelfand's decreasing spectral-radius limit make both \(F(y)=r_B(R(iy))\) and \(G(y)=r_{\mathrm{op}}(R(iy))\) finite, convex, and continuous on \((-a,a)\).
For \(y\in(0,a)\), \(\rho_y=1/\cosh(2y)\in(0,1)\) satisfies \(a_{\rho_y}=\cosh(y)/\sqrt{\cosh(2y)}\) and \(b_{\rho_y}=\sinh(y)/\sqrt{\cosh(2y)}\), so Step 3 and rational mapping for \(f(\lambda)=(\lambda-z_0)^{-1}\) give \(F(y)=G(y)\), whence \(F(0)=G(0)\), \(\operatorname{dist}(z_0,\operatorname{spec}(T))=\operatorname{dist}(z_0,\operatorname{supp}\mu_T)\), and \(\partial\operatorname{spec}(T)\subseteq\operatorname{supp}\mu_T\).

**Step 5: Eliminating the open gap \(\operatorname{spec}(T)\setminus\operatorname{supp}\mu_T\) for \(\rho=1\) ([Proof](../../claims/Yin_C_F0391_v1.md#proof)).**
Verified.
Because \(\partial\operatorname{spec}(T)\subseteq\operatorname{supp}\mu_T\) and \(\operatorname{supp}\mu_T\) is closed, \(U=\operatorname{spec}(T)\setminus\operatorname{supp}\mu_T\) is open.
If \(U\neq\emptyset\), for every block \(\ell\in\mathcal I\) neither identically zero nor pointwise simultaneously similar to \(A^{(\ell)}(z_*)\) on \(\Omega\), the intertwiner locus \(E_\ell\) is closed in \(\Omega\) by minor vanishing; any nonzero intertwiner \(H\) has \(\operatorname{Ran}(H)=\mathbb C^{m_\ell}\) by irreducibility, so \(H\in\operatorname{GL}_{m_\ell}(\mathbb C)\) and \(\operatorname{Tr}(A_w^{(\ell)}(z))=\overline{\operatorname{Tr}(A_{w^{\mathrm{rev}}}^{(\ell)}(z))}\).
An interior disk in \(E_\ell\) would force all holomorphic word traces to be constant on \(\Omega\), whence Procesi's invariant theorem and reductive GIT separation of closed simple-representation orbits would yield simultaneous similarity throughout \(\Omega\), contradicting \(\ell\in\mathcal I\).
Thus \(\bigcup_{\ell\in\mathcal I}E_\ell\) is closed with empty interior, leaving a nonempty open disk \(D'\subset D\setminus\bigcup_{\ell\in\mathcal I}E_\ell\) on which **(H2)** forces invertibility of every block and hence of \(T-z1_m\), contradicting \(D'\subset U\subseteq\operatorname{spec}(T)\).

### Source completeness and review limits

Source completeness is reported separately from mathematical validity.

- *CKMYZ26 v2 correspondence:* **(H1)**, **(H2)**, and all CKMYZ26 v2 attributions match [Yin_U001.md](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) accurately without overclaiming an audit of Lemma 5.9 or Sections 5.2–5.6.
- *Standard external citations:* `[HS07]` is registered in `mathematics/literature/references.bib`, while `Procesi 1976, Theorem 1.3` is cited in prose without a bibliography entry in `mathematics/literature/references.bib`; the mathematical theorems invoked from both sources are standard and verified, while exact internal numbering in the `[HS07]` and Procesi (1976) PDFs was not separately inspected.
- *Limits:* This review certifies only the conditional implication from **(H1)** and **(H2)** to Parts 1 and 2 of [Yin_C_F0391_v1.md](../../claims/Yin_C_F0391_v1.md#statement); it does not independently audit CKMYZ26 v2 Lemma 5.9 or Sections 5.2–5.6, nor does it audit the unproved Schur-linearization remark outside the proved Statement.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0391_v1.md#statement) | Exact quantifiers, normalizations, conditional hypotheses (H1)–(H2), and degenerate/boundary cases independently verified. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0391_v1.md#proof) | Whole-proof independent audit of Steps 1–5 and all conditional interfaces with (H1) and (H2); conditional proof passes. |
