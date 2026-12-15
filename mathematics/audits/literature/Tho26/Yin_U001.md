---
author: Yin
---
# Thom: conditional-median no-drift for infranormal Kazhdan subgroups in matrix ultraproducts

<a id="tho26-u001"></a>
## Conditional-median normalization of internal relative commutants and the amalgamated double

The inspected edition is [arXiv:2609.27795v1](readme.md#yin) (14 September 2026, 14 pages), read across all 14 pages on 15 December 2026 UTC at full statement, proof-mechanism, and dependency depth (awaiting formal local Claim assembly and independent full-chain review).
Page 13 carries an explicit AI-assistance acknowledgment for GPT 5.6 and OpenAI's GPT Astra during proof simplification and drafting.

### Exact statements and conventions

As in [ALT26/Yin_U001](../ALT26/Yin_U001.md#alt26-u001), let \(\mathcal M=\prod_{n\rightarrow\mathcal U}(M_{d_n}(\mathbb C),\operatorname{tr}_{d_n})\) be the tracial ultraproduct along a free ultrafilter \(\mathcal U\) on \(\mathbb N\) with normalized trace \(\operatorname{tr}_d(I_d)=1\) and Hilbert--Schmidt norm \(\|X\|_2=\sqrt{\operatorname{tr}_d(X^*X)}\).
Call a subgroup \(H\le G\) **infranormal** in \(G\) if the compression semigroup \(P_H=\{t\in G : tHt^{-1}\le H\}\) generates \(G\) as a group.

1. **Centralizer internality problem (p. 2):**
   Given a Kazhdan group \(G\) and a homomorphism \(\pi:G\rightarrow U(\mathcal M)\), do there exist finite-dimensional unital \(*\)-subalgebras \(A_n\subseteq M_{d_n}(\mathbb C)\) such that \(\pi(G)'\cap\mathcal M=\prod_{n\rightarrow\mathcal U} A_n\)?
   ([ALT26/Yin_U001](../ALT26/Yin_U001.md#alt26-u001) Theorem B proves unconditionally that \(\pi(G)'\cap\mathcal M=\prod_{n\rightarrow\mathcal U} A_n\) for every finitely generated Kazhdan group \(G\).)
2. **Infranormal Kazhdan normalization in \(U(\mathcal M)\) (Theorem 1.2, pp. 2, 12):**
   Assume the centralizer problem has a positive answer for Kazhdan groups.
   Let \(H<G\) be Kazhdan groups with \(H\) infranormal in \(G\), and let \(\pi:G\rightarrow U(\mathcal M)\) be any homomorphism into a tracial matrix ultraproduct.
   Then \(\pi(g)(\pi(H)'\cap\mathcal M)\pi(g)^{-1}=\pi(H)'\cap\mathcal M\) for every \(g\in G\).
3. **Non-hyperlinear amalgamated double (Theorem 1.3, pp. 3, 13):**
   Under the same internality input, if \(H<G\) are Kazhdan groups and \(H\) is infranormal and not normal in \(G\), then the amalgamated double \(G*_H G\) is not hyperlinear.
   Explicitly, for any prime power \(q\) and integers \(r,d\ge 3\), the pair \(H=\operatorname{EL}_r(\mathbb F_q[x_1,\dots,x_d])<G=\operatorname{EL}_r(\mathbb F_q[x_1^{\pm 1},\dots,x_d^{\pm 1}])\rtimes\operatorname{SL}_d(\mathbb Z)\) satisfies these assumptions, so \(G*_H G\) is finitely generated and non-hyperlinear.

### Proof mechanism and self-contained dependency structure

- **Relative finite-dimensional near-inclusion repair (Proposition 3.1 and Proposition 5.1, pp. 5--7, 12):**
  Because both \(H\) and \(G\) are Kazhdan, internality gives aligned internal models \(D_n\subseteq A_n\subseteq M_{d_n}(\mathbb C)\) for \(D=\pi(G)'\cap\mathcal M\subseteq A=\pi(H)'\cap\mathcal M\), together with unitary representatives \(u_{\ell,n}\in D_n'\) of \(u_\ell=\pi(t_\ell)\) for finitely many compressors \(t_1,\dots,t_m\in P_H\) generating \(G\) over \(H\).
  For each \(t_\ell\in P_H\), \(t_\ell H t_\ell^{-1}\le H\) gives \(u_\ell^* A u_\ell\subseteq A\) and hence one-sided near inclusion \(A_n^-=u_{\ell,n}^* A_n u_{\ell,n}\subset_{2,\varepsilon_n} A_n^+=A_n\) (\(\varepsilon_n\rightarrow_{\mathcal U}0\)) over the common subalgebra \(D_n\).
  Applying finite-dimensional Stinespring dilation to the ucp map \(B\otimes A'\rightarrow M_d(\mathbb C)\), \(b\otimes a\mapsto E_A(b)a\), followed by Haar averaging over \(U(B)\), spectral projection \(Q=\mathbf 1_{[1/2,1]}(h)\), and polar decomposition of \(QV\), Proposition 3.1 replaces \(A_n^-\subset_{2,\varepsilon_n} A_n^+\) by an **exact** inclusion \(\widehat A_n^-\subseteq\widehat A_n^+\) in dimension \(\widehat d_n=(1+o_{\mathcal U}(1))d_n\) carrying \(D_n\) to a common subalgebra on asymptotically full corners.
- **Bratteli scale ratio and \(D_n\)-conditional median no-drift (Lemma 4.1 and Theorem 4.2, pp. 7--11):**
  For an exact unital inclusion \(B=\bigoplus_i(M_{p_i}(\mathbb C)\otimes 1_{q_i})\subseteq C=\bigoplus_j(M_{r_j}(\mathbb C)\otimes 1_{s_j})\subseteq M_d(\mathbb C)\) with central scale operators \(\Delta_B=\sum_i(p_i/q_i)w_i\) and \(\Delta_C=\sum_j(r_j/s_j)z_j\), the ratio \(R=\Delta_C\Delta_B^{-1}\) satisfies \(R\ge 1\) cellwise and Haar integration over \(U(C)\times U(B')\) yields \(\sup_{a\in C,\|a\|\le 1}\|a-E_B(a)\|_2\le\sqrt 2\operatorname{tr}_d(1-R^{-1})^{1/2}\) (`Lemma 4.1`, p. 8).
  Setting \(\Delta_n=\sum_i(r_{n,i}/s_{n,i})z_{n,i}\in Z(A_n)_+\) and \(\beta_S(T)=T(T+S)^{-1}\), `Theorem 4.2` chooses the unique \(D_n\)-conditional median \(m_n\in Z(D_n)_+\) such that \(x_n=\beta_{m_n}(\Delta_n)\) satisfies \(E_{D_n}(x_n)=\frac{1}{2}1\).
  Because \(u_{\ell,n}\in D_n'\), the corrected scales satisfy \(0<x_n^-\le x_n^+<1\), passing in \(\mathcal M\) to \(u_\ell^* x u_\ell\le x\) for \(x=(x_n)_{n\rightarrow\mathcal U}\).
  Since \(\tau_{\mathcal U}(u_\ell^* x u_\ell)=\tau_{\mathcal U}(x)\), faithfulness of \(\tau_{\mathcal U}\) forces \(u_\ell^* x u_\ell=x\) for every \(\ell=1,\dots,m\), whence \(x\in A\cap\bigcap_{\ell=1}^m\{u_\ell\}'=D\) and therefore \(x=E_D(x)=\frac{1}{2}1\)!
  Consequently \(R_n^{-1}=\frac{x_n^-(1-x_n^+)}{x_n^+(1-x_n^-)}\rightarrow 1\) in measure, \(\widehat{\operatorname{tr}}_n(1-R_n^{-1})\rightarrow_{\mathcal U}0\), and Lemma 4.1 gives \(A\subseteq u_\ell^* A u_\ell\).
  (`Remark 4.3`, p. 11 explicitly exhibits why internality of the ambient commutant \(D=\pi(G)'\cap\mathcal M\)—and thus Property (T) of \(G\), not merely of \(H\)—is essential to anchor the conditional median against boundary-loss drift.)
- **Thirteen-line group-double contradiction (Proof of Theorem 1.3, p. 13):**
  Choosing a strict compressor \(t\in P_H\) (\(tHt^{-1}<H\)) and \(h\in H\setminus tHt^{-1}\), the element \(c=t_1^{-1}t_2\in G*_H G\) centralizes \(H\), so \(\pi(c)\in A=\pi(H)'\cap\mathcal M\) for any homomorphism \(\pi:G*_H G\rightarrow U(\mathcal M)\).
  Since \(\pi(G_1)\) normalizes \(A\) by Theorem 1.2, \(\pi(t_2 t_1^{-1})=\pi(t_1 c t_1^{-1})\in A\) commutes with \(\pi(h)\), killing the reduced alternating normal-form commutator \([h,t_2 t_1^{-1}]=(ht_2)(t_1^{-1}h^{-1}t_1)t_2^{-1}\ne 1\).
- **External inputs of `Tho26` alone:**
  Beyond `ALT26` Theorem B, `EJZ10` Theorem 1.1, and `KT26` Theorem E (1 page on `KT26--arxiv-v3.pdf` p. 15), `Tho26` uses only finite-dimensional Stinespring dilation (`Stinespring 1955`), polar decomposition, Haar unitary integration, and amalgamated free-product normal forms.
