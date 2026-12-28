---
author: Yin
---

# Determinantal-process Shannon-entropy covolume bounds, all-rank torsion-free determinant excess and prime-pencil majorization on amenable groups

Replacing the marginal base-counting estimate in [C2165 v2](Yin_C_A2165_v2.md#statement) by relative-entropy nonnegativity on the projection determinantal point process \(\operatorname{DPP}(Q_\sigma)\) eliminates the factor-of-two loss near ranks \(0\) and \(1\), upgrading the amenable logarithmic determinant lower bound from \(\frac{1}{2}h(r)\) to \(-a\log a\) (\(a=\min(r,1-r)\)) across all number fields \(K\) with equality on every finite cyclic group \(\mathbb Z/k\mathbb Z\) at both \(r=1/k\) and \(r=1-1/k\).
When the amenable group is torsion-free, combining the Freiman \(3/2\) product-set bound on rank-one projected translates with a conditional Schur-complement third-moment bound on \(\operatorname{DPP}(S_W)\) yields a strictly positive all-rank excess \(+\frac{a}{172800}>0\) without any sign-character or cutting hypothesis.
By contrast, exact Smith Normal Form elimination on the wreath witnesses of [C1402](Yin_C_A1402_v1.md#statement) shows that their saturation torsion index has vanishing asymptotic Følner density \(O(1/n)\to0\), and the second-order mod-\(l^2\) lift densities of the adelic orthogonal pencil \(w_L=B+LZ\) in [C2165 v2](Yin_C_A2165_v2.md#statement) are majorized prime-by-prime by the single-operator mod-\(l\) nullity of \((B+Z)^2\).

These results were obtained for Yin on 28 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S10](../strategies/Yin_S_A0010.md#route), and revised in `v2` following [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2168-v1-finding).

## Statement

Let \(K\subset\mathbb C\) be a number field of degree \(D=[K:\mathbb Q]\) with ring of integers \(\mathcal O\) and discriminant \(\Delta_K\), and retain the Euclidean covolume \(\operatorname{covol}_2\), Minkowski covolume \(\operatorname{covol}_{\mathrm{Mink}}\), intrinsic Steinitz minor norm \(m_{\mathcal O}(L)\in\mathbb Z_{\ge1}\), regular rank \(r(a)\), and omitted-zero logarithmic potential \(\mathcal P_H(a)\) of [C2165 v2](Yin_C_A2165_v2.md#statement).
For a finite set \(E_0\) and a rank-\(m\) orthogonal projection \(Q\) on \(\ell^2(E_0)\) (\(0\le m\le |E_0|\)), let \(\operatorname{DPP}(Q)\) be the probability distribution on \(\binom{E_0}{m}\) assigning weight \(p_I=\det(Q_{I,I})\) to each \(m\)-subset \(I\subseteq E_0\), with Shannon entropy
\[
  H_{\mathrm{Shannon}}\bigl(\operatorname{DPP}(Q)\bigr)=-\sum_{|I|=m,\,p_I>0}p_I\log p_I
\]
(taking \(H_{\mathrm{Shannon}}(\operatorname{DPP}(0))=0\) at \(m=0\)).

1. **Minkowski covolume lower bound via projection-DPP Shannon entropy.**
   For every finite set \(E_0\), every saturated \(\mathcal O\)-submodule \(L=(KL)\cap\mathcal O[E_0]\subseteq\mathcal O[E_0]\) of \(K\)-rank \(m\in\{0,\ldots,|E_0|\}\), and the orthogonal projections \(Q_\sigma\) onto \(\operatorname{im}_{\mathbb C}(\sigma(L))\subseteq\ell^2(E_0)\) (\(\sigma\colon K\hookrightarrow\mathbb C\)),
   \[
     \frac{1}{D}\log\left(\frac{\operatorname{covol}_{\mathrm{Mink}}(L)^2}{|\Delta_K|^m}\right)
     \ge\max_{\sigma_0:K\hookrightarrow\mathbb C}H_{\mathrm{Shannon}}\bigl(\operatorname{DPP}(Q_{\sigma_0})\bigr)+\frac{2}{D}\log m_{\mathcal O}(L)
     \ge\frac{1}{D}\sum_{\sigma:K\hookrightarrow\mathbb C}H_{\mathrm{Shannon}}\bigl(\operatorname{DPP}(Q_\sigma)\bigr)+\frac{2}{D}\log m_{\mathcal O}(L). \tag{1}
   \]

2. **Sharp `-a log a` amenable determinant bound and strict all-rank torsion-free excess.**
   Let \(H\) be a countable amenable group, and let \(x\in\mathcal O[H]\) have finite support \(S=\operatorname{supp}(x)\) and common regular rank \(r(x^\sigma)=r\in(0,1)\) across all embeddings \(\sigma\colon K\hookrightarrow\mathbb C\).
   Put \(a=\min(r,1-r)\in(0,1/2]\), and for any left Følner sequence \(F\) of nonempty finite subsets of \(H\) let \(T_F\colon\mathcal O[F]\to\mathcal O[SF]\) be left multiplication by \(x\) with kernel \(K_{\mathcal O}[F]\), image \(\Lambda_F\), and saturation \(\Lambda_F^{\mathrm{sat}}=(K\Lambda_F)\cap\mathcal O[SF]\).
   * On every countable amenable group \(H\),
     \[
       \frac{1}{D}\sum_{\sigma:K\hookrightarrow\mathbb C}\mathcal P_H(x^\sigma)
       \ge -a\log a+\limsup_F\frac{\log[\Lambda_F^{\mathrm{sat}}:\Lambda_F]+\log m_{\mathcal O}(\Lambda_F^{\mathrm{sat}})+\log m_{\mathcal O}(K_{\mathcal O}[F])}{D|F|}, \tag{2}
     \]
     where \(-a\log a\ge\frac{1}{2}h(r)\) with strict inequality for every \(r\in(0,1)\setminus\{1/2\}\), and equality \(\mathcal P_H(x)=-a\log a=\frac{\log k}{k}\) holds on \(H=\mathbb Z/k\mathbb Z=\langle g\rangle\) (\(k\ge2\)) both at \(r=1/k\) (for \(x=\sum_{j=0}^{k-1}g^j\)) and at \(r=1-1/k\) (for \(x=1-g\)).
   * If \(H\) is in addition **torsion-free**, then
     \[
       \frac{1}{D}\sum_{\sigma:K\hookrightarrow\mathbb C}\mathcal P_H(x^\sigma)
       \ge -a\log a+\frac{a}{172800}+\limsup_F\frac{\log[\Lambda_F^{\mathrm{sat}}:\Lambda_F]+\log m_{\mathcal O}(\Lambda_F^{\mathrm{sat}})+\log m_{\mathcal O}(K_{\mathcal O}[F])}{D|F|}. \tag{3}
     \]

3. **Exact saturation torsion-index scaling on `C1402` wreath witnesses.**
   Let \(K_0\) be a finite group, \(a_0\in\mathbb Z[K_0]\) an element of normalized rank \(\theta=r_{K_0}(a_0)\in(0,1)\) whose left-multiplication image on \(\mathbb Z[K_0]\) is saturated, \(W=K_0\wr\mathbb Z=(\bigoplus_{j\in\mathbb Z}(K_0)_j)\rtimes\langle t\rangle\), and \(F_n=\{t^m u:0\le m<n,\ u\in K_0^{\{-(n-1),\ldots,0\}}\}\) (\(|F_n|=n|K_0|^n\)).
   Then the \(1\times 2\) row \(X=[t^{-1}-1,\ -a_0]\) of [C1402](Yin_C_A1402_v1.md#statement) has \([\Lambda_{F_n}(X)^{\mathrm{sat}}:\Lambda_{F_n}(X)]=1\) and \(\operatorname{rk}_{\mathbb Z}\Lambda_{F_n}(X)=|K_0|^n(n+1-(1-\theta)^n)\) for every \(n\ge1\).
   On \(L_0=(\mathbb Z/2\mathbb Z)^2\rtimes\langle g\rangle\) (\(\langle g\rangle\cong\mathbb Z/g_{\mathrm{len}}\mathbb Z\) with \(g_{\mathrm{len}}\ge2\) even swapping the two involutions \(s_1,s_2\)), \(h_0=(1-s_1)(1+s_2)\in\mathbb Z[L_0]\), and \(\widetilde F_n=L_0\times F_n\) (\(|\widetilde F_n|=4g_{\mathrm{len}}n|K_0|^n\)), the compressed scalar \(C=(t^{-1}-1)h_0-a_0 h_0 g\in\mathbb Z[L_0\times W]\) of [C1402](Yin_C_A1402_v1.md#statement) has exact image rank and saturation torsion index
   \[
     \operatorname{rk}_{\mathbb Z}\Lambda_{\widetilde F_n}(C)=g_{\mathrm{len}}|K_0|^n\bigl(n+1-(1-\theta)^n\bigr),\qquad
     \bigl[\Lambda_{\widetilde F_n}(C)^{\mathrm{sat}}:\Lambda_{\widetilde F_n}(C)\bigr]=2^{\,g_{\mathrm{len}}|K_0|^n(1-(1-\theta)^n)}, \tag{4}
   \]
   whose normalized logarithmic density \(|\widetilde F_n|^{-1}\log[\Lambda_{\widetilde F_n}(C)^{\mathrm{sat}}:\Lambda_{\widetilde F_n}(C)]=\frac{1-(1-\theta)^n}{4n}\log 2\) tends to \(0\) as \(n\to\infty\).

4. **Strengthened prime-pencil law and single-operator mod-\(l\) nullity majorization.**
   In the setting of [C2165 v2 Part 3](Yin_C_A2165_v2.md#statement) (\(B,Z\in\mathbb Z[H]\) positive self-adjoint with \(BZ=ZB=0\) and \(r(B)=r(Z)=1/2\), \(S_0=\operatorname{supp}(B)\cup\operatorname{supp}(Z)\cup\{1\}\), \(\bar K_l(F)=(K_{\mathbb Z}[F]\bmod l)\subseteq\mathbb F_l[F]\)), define
   \[
     \tilde\beta_{l,2}(B,Z)=\liminf_F\frac{1}{|F|}\dim_{\mathbb F_l}\bigl\{\bar v_0\in\bar K_l(F):Z\bar v_0\in\operatorname{im}_{\mathbb F_l}(B|_F\bmod l)\bigr\}.
   \]
   Then \(0\le\beta_{l,2}(B,Z)\le\tilde\beta_{l,2}(B,Z)\le\nu_{\mathbb F_l}((B^2+Z^2)\bmod l)\) for every prime \(l\) (with \(\beta_{2,2}(B,Z)=0\) and \(\tilde\beta_{2,2}(B,Z)=1/2\) whenever \(Z\equiv B\pmod 2\)), inequality (4) of [C2165 v2](Yin_C_A2165_v2.md#statement) strengthens by replacing \(\beta_{l,2}(B,Z)\) with \(\tilde\beta_{l,2}(B,Z)\), and whenever \(\nu_{\mathbb F_l}(Z\bmod l)=\nu_{\mathbb F_l}(B\bmod l)\) one also has
   \[
     2\Bigl(\nu_{\mathbb F_l}(B\bmod l)-\frac{1}{2}\Bigr)\le\nu_{\mathbb F_l}\bigl((B+Z)\bmod l\bigr)\le\nu_{\mathbb F_l}\bigl((B^2+Z^2)\bmod l\bigr). \tag{5}
   \]

## Argument

### Relative entropy on projection determinantal processes

In part 1, the case \(m=0\) is immediate (\(1=1\) and \(0\ge0\)).
Assume \(m\ge1\) and fix a Steinitz decomposition \(L=\mathcal O v_1\oplus\cdots\oplus\mathcal O v_{m-1}\oplus\mathfrak a v_m\) with \(V_\sigma=[\sigma(v_1)\ \cdots\ \sigma(v_m)]\), \(\delta_I=\det([v_1\ \cdots\ v_m]_I)\), and \(\mathcal B(L)=\{I\subseteq E_0:|I|=m,\ \delta_I\ne0\}\).
By the Minkowski Gram identity in [C2165 v2](Yin_C_A2165_v2.md#minkowski-covolumes-zero-atom-cancellation-and-l1-diagonal-convergence), \(\operatorname{covol}_{\mathrm{Mink}}(L)^2=|\Delta_K|^m\operatorname{N}_{K/\mathbb Q}(\mathfrak a)^2\prod_\sigma\det(V_\sigma^*V_\sigma)\).
For each embedding \(\sigma\), \(Z_\sigma=V_\sigma(V_\sigma^*V_\sigma)^{-1/2}\) has orthonormal columns spanning \(\operatorname{im}(Q_\sigma)\), so \(Q_\sigma=Z_\sigma Z_\sigma^*\) and \(p_{\sigma,I}=\det((Q_\sigma)_{I,I})=|\det(Z_\sigma)_I|^2=|\sigma(\delta_I)|^2/\det(V_\sigma^*V_\sigma)\), which is strictly positive precisely on \(\mathcal B(L)\) and sums over \(\mathcal B(L)\) to \(\det(Z_\sigma^*Z_\sigma)=1\) by Cauchy--Binet.
Fix any embedding \(\sigma_0\colon K\hookrightarrow\mathbb C\).
For every embedding \(\sigma\), applying \(-\log u\ge 1-u\) to \(u=p_{\sigma,I}/p_{\sigma_0,I}>0\) on \(I\in\mathcal B(L)\) yields \(\sum_{I\in\mathcal B(L)}p_{\sigma_0,I}\log(p_{\sigma_0,I}/p_{\sigma,I})\ge0\), whence
\[
  \log\det(V_\sigma^*V_\sigma)\ge H_{\mathrm{Shannon}}\bigl(\operatorname{DPP}(Q_{\sigma_0})\bigr)+\sum_{I\in\mathcal B(L)}p_{\sigma_0,I}\log|\sigma(\delta_I)|^2.
\]
Averaging over all \(D\) embeddings \(\sigma\), adding \(\frac{2}{D}\log\operatorname{N}_{K/\mathbb Q}(\mathfrak a)\), and using \(\operatorname{N}_{K/\mathbb Q}(\mathfrak a)|\operatorname{N}_{K/\mathbb Q}(\delta_I)|=\operatorname{N}_{K/\mathbb Q}(\mathfrak a\,\delta_I)\ge m_{\mathcal O}(L)\) together with \(\sum_{I\in\mathcal B(L)}p_{\sigma_0,I}=1\) proves (1).

### Complementary projections and the torsion-free third-moment DPP bound

In part 2, applying (1) to \(K_{\mathcal O}[F]\subseteq\mathcal O[F]\) and \(\Lambda_F^{\mathrm{sat}}\subseteq\mathcal O[SF]\) in place of [C2165 v2 (6)](Yin_C_A2165_v2.md#minkowski-covolumes-zero-atom-cancellation-and-l1-diagonal-convergence) and combining with [C2165 v2 (5) and (7)](Yin_C_A2165_v2.md#minkowski-covolumes-zero-atom-cancellation-and-l1-diagonal-convergence) yields
\[
  \frac{1}{D}\sum_\sigma\mathcal P_H(x^\sigma)\ge\limsup_F\left[\frac{1}{2D|F|}\sum_\sigma\Bigl(H_{\mathrm{Shannon}}\bigl(\operatorname{DPP}(Q_{F,\sigma})\bigr)+H_{\mathrm{Shannon}}\bigl(\operatorname{DPP}(Q'_{F,\sigma})\bigr)\Bigr)+\frac{\log[\Lambda_F^{\mathrm{sat}}:\Lambda_F]+\log m_{\mathcal O}(\Lambda_F^{\mathrm{sat}})+\log m_{\mathcal O}(K_{\mathcal O}[F])}{D|F|}\right], \tag{6}
\]
where \(Q_{F,\sigma}\le P_F(1-\pi'_\sigma)P_F\) projects onto \(\ker_{\mathbb C}(x^\sigma|_F)\subseteq\ell^2(F)\) and \(Q'_{F,\sigma}\le P_{SF}\pi_\sigma P_{SF}\) projects onto \(\operatorname{im}_{\mathbb C}(x^\sigma|_F)\subseteq\ell^2(SF)\).
For any finite set \(W\) and rank-\(m\) orthogonal projection \(Q=ZZ^*\) on \(\ell^2(W)\) completed to a unitary \(U=[Z\ \ Z']\) (\(I_W-Q=Z'(Z')^*\)), permuting any \(m\)-subset \(I\subseteq W\) to the top rows writes \(U=\begin{pmatrix}Z_I&B\\ C&Z'_{W\setminus I}\end{pmatrix}\); unitarity gives \(Z_I Z_I^*=I_m-BB^*\) and \((Z'_{W\setminus I})^*Z'_{W\setminus I}=I_{|W|-m}-B^*B\), which share the same non-unit eigenvalues with multiplicity because \(BB^*\) and \(B^*B\) share all nonzero eigenvalues, proving \(|\det Z_I|^2=|\det Z'_{W\setminus I}|^2\) and hence \(H_{\mathrm{Shannon}}(\operatorname{DPP}(Q))=H_{\mathrm{Shannon}}(\operatorname{DPP}(I_W-Q))\).

Fix \(\sigma\colon K\hookrightarrow\mathbb C\).
On \(W=F\), put \((S_W,P)=(Q_{F,\sigma},1-\pi'_\sigma)\) if \(1-r\le 1/2\) and \((S_W,P)=(I_F-Q_{F,\sigma},\pi'_\sigma)\) if \(1-r>1/2\); on \(W=SF\), put \((S_W,P)=(Q'_{F,\sigma},\pi_\sigma)\) if \(r\le 1/2\) and \((S_W,P)=(I_{SF}-Q'_{F,\sigma},1-\pi_\sigma)\) if \(r>1/2\).
Because \(r\in(0,1)\) forces \(S\ne\varnothing\), choosing \(s_0\in S\) gives \(|F|=|s_0 F|\le |SF|\le |s_0 F|+\sum_{s\in S}|(s_0^{-1}s)F\setminus F|=|F|+o(|F|)\), so \(|W|/|F|\to1\).
In all four cases, \(P\in\mathcal N(H)\) is an orthogonal projection of trace \(\tau_H(P)=a=\min(r,1-r)\in(0,1/2]\), \(S_W\) has rank \(m_W\) with \(m_W/|W|\to a\) by [C1092 (7)](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) and \(H_{\mathrm{Shannon}}(\operatorname{DPP}(S_W))\) equal to the corresponding entropy in (6), and \(R_W=S_W-A_W\) (\(A_W=P_W P P_W\), whose diagonal entries equal \(a\)) satisfies either \(0\le -R_W\le I_W\) or \(0\le R_W\le I_W\).
Writing \(p_x=(S_W)_{x,x}\), sign-definiteness of \(R_W\) gives
\[
  \sum_{x\in W}|p_x-a|=\operatorname{Tr}_W(|R_W|)=\bigl|m_W-a|W|\bigr|=o(|W|),\qquad
  \|S_W-A_W\|_{\mathrm{HS}}^2=\operatorname{Tr}_W(R_W^2)\le\operatorname{Tr}_W(|R_W|)=o(|W|). \tag{7}
\]
Moreover, when \(0\le S_W\le A_W\le I_W\), \(0\le S_W(I_W-A_W)S_W\le S_W(I_W-S_W)S_W=0\) gives \(S_W A_W S_W=S_W\) and \(\operatorname{Tr}_W(A_W^2)\ge\operatorname{Tr}_W(S_W A_W^2 S_W)\ge\operatorname{Tr}_W((S_W A_W S_W)^2)=m_W\), while when \(0\le A_W\le S_W\le I_W\) the same bound applied to \(0\le I_W-S_W\le I_W-A_W\le I_W\) gives \(\operatorname{Tr}_W(A_W-A_W^2)=\operatorname{Tr}_W((I_W-A_W)-(I_W-A_W)^2)\le m_W-a|W|\); hence in both cases
\[
  \sum_{x\in W}\sum_{y\in H\setminus W}|P_{x,y}|^2=\operatorname{Tr}_W(A_W-A_W^2)\le\bigl|m_W-a|W|\bigr|=o(|W|). \tag{8}
\]

For \(m_W\ge1\) and \(S_W=ZZ^*\) (\(Z^*Z=I_{m_W}\)), write \(D=\mathbf 1_I\) for the coordinate orthogonal projection onto \(\ell^2(I)\subseteq\ell^2(W)\) associated with a random subset \(I\sim\operatorname{DPP}(S_W)\) (writing \(x\in D\) for \(x\in I\)).
Whenever \(p_x=\|Z^*\delta_x\|_2^2>0\), choosing an orthonormal basis of \(\mathbb C^{m_W}\) with first vector \(p_x^{-1/2}Z^*\delta_x\) writes \(Z=[p_x^{-1/2}v_x\ \ Z_1]\) where \(v_x=S_W\delta_x\), row \(x\) of \(Z_1\) vanishes, \(Z_1^*Z_1=I_{m_W-1}\), and \(Z_1 Z_1^*=S_W-p_x^{-1}v_x v_x^*\).
For every \((m_W-1)\)-subset \(J\subseteq W\setminus\{x\}\), \(\det((S_W)_{\{x\}\cup J,\{x\}\cup J})=p_x|\det(Z_1)_J|^2=p_x\det(K^{(x)}_{J,J})\) where \(K^{(x)}=(S_W-p_x^{-1}v_x v_x^*)|_{W\setminus\{x\}}\).
Summing over \(J\) gives \(\mathbb P(x\in D)=p_x\) and identifies the conditional law of \(I\setminus\{x\}\) given \(x\in D\) with \(\operatorname{DPP}(K^{(x)})\); applying this marginal formula once more to \(K^{(x)}\) yields \(\mathbb P(x,y\in D)=p_x K^{(x)}_{y,y}=p_x p_y-|(S_W)_{x,y}|^2\) for \(x\ne y\) and conditional covariance \(\operatorname{Cov}(\mathbf 1_{\{y\in D\}},\mathbf 1_{\{z\in D\}}\mid x\in D)=\delta_{y,z}K^{(x)}_{y,y}-|K^{(x)}_{y,z}|^2\).

Whenever \(p_I=\det((S_W)_{I,I})>0\), \(DS_W D|_{\ell^2(I)}=(S_W)_{I,I}>0\) has \(\operatorname{Tr}_D\log(DS_W D)=\log p_I\), so \(H_{\mathrm{Shannon}}(\operatorname{DPP}(S_W))=-\mathbb E[\operatorname{Tr}_D\log(DS_W D)]\).
Setting \(B=a^{-1}DS_W D>0\) on \(\operatorname{im}(D)\) and \(\phi(t)=t-1-\log t\ge0\) (\(t>0\)),
\[
  H_{\mathrm{Shannon}}\bigl(\operatorname{DPP}(S_W)\bigr)=-m_W\log a+\mathbb E\bigl[\operatorname{Tr}_D(\phi(B))\bigr]-\mathbb E\bigl[\operatorname{Tr}_D(B-I_D)\bigr], \tag{9}
\]
where \(|W|^{-1}\mathbb E[\operatorname{Tr}_D(B-I_D)]=|W|^{-1}\sum_{x\in W}(a^{-1}p_x^2-p_x)\to 0\) by (7).
Dropping \(\operatorname{Tr}_D(\phi(B))\ge0\) in (9) gives \(\liminf_F |F|^{-1}H_{\mathrm{Shannon}}(\operatorname{DPP}(S_W))\ge -a\log a\) and proves (2).
On \((0,1/2]\), \(g(a)=-a\log a-\frac{1}{2}h(a)\) has \(g(0^+)=g(1/2)=0\) and \(g''(a)=\frac{2a-1}{2a(1-a)}<0\) on \((0,1/2)\), so \(-a\log a>\frac{1}{2}h(r)\) for \(r\ne 1/2\); on \(H=\mathbb Z/k\mathbb Z=\langle g\rangle\), \(x=\sum_{j=0}^{k-1}g^j=k P_{\mathrm{triv}}\) has \(r=1/k\) and \(\mathcal P_H(x)=\frac{\log k}{k}\), while \(x=1-g\) has \(r=1-1/k\) and \(\mathcal P_H(1-g)=\frac{1}{k}\sum_{j=1}^{k-1}\log|1-e^{2\pi i j/k}|=\frac{\log k}{k}\).

Now assume \(H\) is torsion-free.
For \(t>0\), \(\frac{d}{dt}\bigl(\phi(t)-\frac{(t-1)^2}{2(1+t)}\bigr)=\frac{(t-1)(t^2+t+2)}{2t(1+t)^2}\) vanishes at \(t=1\), is negative on \((0,1)\), and is positive on \((1,\infty)\), so \(\phi(t)\ge\frac{(t-1)^2}{2(1+t)}\), and Cauchy--Schwarz applied to \((B-I_D)^2=\bigl(|B-I_D|(I_D+B)^{-1/2}\bigr)\bigl(|B-I_D|(I_D+B)^{1/2}\bigr)\) under \(X\mapsto\mathbb E[\operatorname{Tr}_D(X)]\) gives
\[
  2\,\mathbb E\bigl[\operatorname{Tr}_D(\phi(B))\bigr]\,\mathbb E\bigl[\operatorname{Tr}_D\bigl((B-I_D)^2(I_D+B)\bigr)\bigr]\ge\Bigl(\mathbb E\bigl[\operatorname{Tr}_D\bigl((B-I_D)^2\bigr)\bigr]\Bigr)^2. \tag{10}
\]
Expanding \(\operatorname{Tr}_D(B^2)=a^{-2}\bigl(\sum_{x\in W}\mathbf 1_{\{x\in D\}}p_x^2+\sum_{x\ne y}\mathbf 1_{\{x,y\in D\}}|(S_W)_{x,y}|^2\bigr)\) and substituting \(\mathbb P(x\in D)=p_x\) and \(\mathbb P(x,y\in D)=p_x p_y-|(S_W)_{x,y}|^2\) (\(x\ne y\), which vanishes at \(x=y\)) gives
\[
  \mathbb E\bigl[\operatorname{Tr}_D(B^2)\bigr]=a^{-2}\left(\sum_{x,y\in W}p_x p_y|(S_W)_{x,y}|^2+\sum_{x\in W}p_x^3-\sum_{x,y\in W}|(S_W)_{x,y}|^4\right).
\]
By (7), \(\sum_{y\in W}|(S_W)_{x,y}|^2=p_x\), and (8), we have \(|W|^{-1}\sum_{x,y\in W}p_x p_y|(S_W)_{x,y}|^2\to a^3\), \(|W|^{-1}\sum_{x\in W}p_x^3\to a^3\), and \(|W|^{-1}\sum_{x,y\in W}|(S_W)_{x,y}|^4-|W|^{-1}\sum_{x\in W}\sum_{y\in H}|P_{x,y}|^4\to0\), while \(|W|^{-1}\mathbb E[\operatorname{Tr}_D(-2B+I_D)]=|W|^{-1}\sum_{x\in W}(-2a^{-1}p_x^2+p_x)\to -a\).
Right-translation invariance \(P_{x,y}=P_{xy^{-1},e}\) therefore yields \(\lim_F |W|^{-1}\mathbb E[\operatorname{Tr}_D((B-I_D)^2)]=a-\sum_{g\in H}a^{-2}|P_{g,e}|^4=\sum_{g\in H}|P_{g,e}|^2(1-u_g)\) with \(u_g=|P_{g,e}|^2/a^2\in[0,1]\).
Put \(A=\{g\in H:u_g\ge 23/24\}\); then \(e\in A=A^{-1}\) and \(\sum_{g\in H}u_g=1/a\).
For the unit vectors \(\xi_g=a^{-1/2}P\delta_g\) and rank-one projections \(\Pi_g=\xi_g\xi_g^*\), \(\|\Pi_g-\Pi_h\|_{\mathrm{HS}}^2=2(1-u_{gh^{-1}})\), so \(g,h\in A\) implies \(\|\Pi_{gh}-\Pi_e\|_{\mathrm{HS}}\le\|\Pi_g-\Pi_e\|_{\mathrm{HS}}+\|\Pi_e-\Pi_{h^{-1}}\|_{\mathrm{HS}}\le 2\sqrt{1/12}\) and hence \(u_{gh}\ge 5/6\) on \(A^2\).
Because \(H\) is torsion-free, if \(|A|>1\) then [C1646](Yin_C_A1646_v1.md#correlations-of-one-orbit) gives \(|A^2|\ge\frac{3}{2}|A|\), whence \(\frac{1}{a}\ge\sum_{k\in A^2}u_k\ge\frac{5}{6}\cdot\frac{3}{2}|A|=\frac{5}{4}|A|\) and \(|A|\le\frac{4}{5a}\) (which also holds if \(|A|=1\) since \(a\le 1/2\)).
Hence \(\sum_{g\notin A}|P_{g,e}|^2\ge a-a^2|A|\ge\frac{1}{5}a\), and \(1-u_g>\frac{1}{24}\) off \(A\) gives \(\lim_F |W|^{-1}\mathbb E[\operatorname{Tr}_D((B-I_D)^2)]\ge\frac{a}{120}\).

To upper-bound the third moment, fix \(\varepsilon\in(0,1)\) and set \(W_{\mathrm{bad}}=\{x\in W:p_x>(1+\varepsilon)a\}\) and \(W_{\mathrm{good}}=W\setminus W_{\mathrm{bad}}\), so \(|W_{\mathrm{bad}}|=o(|W|)\) by (7).
Write \(\operatorname{Tr}_D((DS_W D)^3)=\sum_{x\in W}\mathbf 1_{\{x\in D\}}\|S_W D v_x\|_2^2\).
The sites \(x\in W_{\mathrm{bad}}\) contribute at most \(|W_{\mathrm{bad}}|=o(|W|)\).
For \(x\in W_{\mathrm{good}}\) with \(p_x>0\), split \(v_x=v_{x,1}+v_{x,2}\) with \(v_{x,1}=\mathbf 1_{W_{\mathrm{good}}}v_x\) and \(v_{x,2}=\mathbf 1_{W_{\mathrm{bad}}}v_x\); then \(\|S_W D v_x\|_2^2\le(1+\varepsilon)\|S_W D v_{x,1}\|_2^2+(1+\varepsilon^{-1})\|v_{x,2}\|_2^2\), where \(\sum_{x\in W_{\mathrm{good}}}p_x\|v_{x,2}\|_2^2\le\sum_{y\in W_{\mathrm{bad}}}p_y\le |W_{\mathrm{bad}}|=o(|W|)\).
Conditioned on \(x\in D\), \(\mu_x=\mathbb E[D v_{x,1}\mid x\in D]=p_x\delta_x+w_x\) has \((w_x)_y=K^{(x)}_{y,y}(v_x)_y\) on \(W_{\mathrm{good}}\setminus\{x\}\) (\(0\le K^{(x)}_{y,y}\le p_y\le(1+\varepsilon)a\)), so \(\|S_W\mu_x\|_2\le p_x^{3/2}+\|w_x\|_2\le 2(1+\varepsilon)a p_x^{1/2}\), while \(\zeta_x=D v_{x,1}-\mu_x\) vanishes at \(x\) and has conditional covariance dominated by \(\operatorname{diag}(|(v_x)_y|^2 K^{(x)}_{y,y})\) (since \((|K^{(x)}_{y,z}|^2)\ge0\) as a diagonal compression of \(K^{(x)}\otimes\overline{K^{(x)}}\ge0\)), giving
\[
  \mathbb E\bigl[\|S_W\zeta_x\|_2^2\bigm|x\in D\bigr]\le\sum_{y\in W_{\mathrm{good}}\setminus\{x\}}p_y K^{(x)}_{y,y}|(v_x)_y|^2\le(1+\varepsilon)^2 a^2 p_x.
\]
Thus \(\mathbb E[\|S_W D v_{x,1}\|_2^2\mid x\in D]\le 5(1+\varepsilon)^2 a^2 p_x\); multiplying by \((1+\varepsilon)p_x\), summing over \(x\in W_{\mathrm{good}}\), dividing by \(a^3|W|\), letting \(F\) advance and then \(\varepsilon\downarrow0\) yields \(\limsup_F |W|^{-1}\mathbb E[\operatorname{Tr}_D(B^3)]\le 5a\).
Since \((t-1)^2(1+t)\le t^3+1\) for \(t\ge0\), \(\limsup_F |W|^{-1}\mathbb E[\operatorname{Tr}_D((B-I_D)^2(I_D+B))]\le 6a\), so dividing (10) by \(|W|^2\) and passing to the limit yields \(2(6a)\liminf_F |W|^{-1}\mathbb E[\operatorname{Tr}_D(\phi(B))]\ge(a/120)^2\), giving \(\liminf_F |W|^{-1}\mathbb E[\operatorname{Tr}_D(\phi(B))]\ge\frac{a}{172800}\) and proving (3).

### Wreath Smith Normal Form elimination and prime-pencil majorization

In part 3, writing \(\xi=\sum_{m=0}^{n-1}t^m\xi_m\) and \(\eta=\sum_{m=0}^{n-1}t^m\eta_m\) (\(\xi_m,\eta_m\in\mathbb Z[K_0^n]\)), \(X_{F_n}\binom{\xi}{\eta}=\sum_{m=-1}^{n-1}t^m\zeta_m\) has \(\zeta_{-1}=\xi_0\), \(\zeta_m=\xi_{m+1}-\xi_m-a_0^{(-m)}\eta_m\) (\(0\le m\le n-2\)), and \(\zeta_{n-1}=-\xi_{n-1}-a_0^{-(n-1)}\eta_{n-1}\), where \(a_0^{(-m)}=t^{-m}a_0 t^m\) acts on coordinate \(-m\) of \(K_0^n\).
Unimodular elimination of \(\xi_0,\ldots,\xi_{n-1}\) against heights \(-1,\ldots,n-2\) reduces \(X_{F_n}\) over \(GL(\mathbb Z)\) to \(I_{n|K_0|^n}\oplus M_n(a_0)\) with \(M_n(a_0)=[a_0^{(0)}\ \cdots\ a_0^{-(n-1)}]\colon\mathbb Z[K_0^n]^n\to\mathbb Z[K_0^n]\).
Because \(\operatorname{im}(a_0)=V_1\) is a saturated \(\mathbb Z\)-direct summand of \(\mathbb Z[K_0]=V_1\oplus V_0\) (\(\operatorname{rk}V_1=\theta|K_0|\), \(\operatorname{rk}V_0=(1-\theta)|K_0|\)), \(\operatorname{im}(M_n(a_0))=\bigoplus_{\epsilon\ne(0,\ldots,0)}V_{\epsilon_0}\otimes\cdots\otimes V_{\epsilon_{n-1}}\) is a direct summand of \(\mathbb Z[K_0]^{\otimes n}\) of rank \(|K_0|^n(1-(1-\theta)^n)\), proving \([\Lambda_{F_n}(X)^{\mathrm{sat}}:\Lambda_{F_n}(X)]=1\).
On \(\mathbb Z[(\mathbb Z/2\mathbb Z)^2]\cong\mathbb Z^4\) (ordered \(1,s_1,s_2,s_1 s_2\)), \(h_0 b=v_1\lambda_1(b)\) and \((h_0 g)(b g^r)=v_1\lambda_2(b)g^{r+1}\) with primitive \(v_1=(1,-1,1,-1)^{\mathsf T}\), \(\lambda_1(x)=x_1-x_2+x_3-x_4\), and \(\lambda_2(x)=x_1+x_2-x_3-x_4=-\lambda_1(x)+2(x_1-x_4)\).
Since \(\det\begin{pmatrix}1&-1&1&-1\\ 1&0&0&-1\\ 0&1&0&0\\ 0&0&0&1\end{pmatrix}=-1\), setting \(\alpha=\lambda_1(x)\) and \(\beta=x_1-x_4\) changes coordinates unimodularly on \(\mathbb Z^4\); eliminating \(\alpha_{\bullet,0},\ldots,\alpha_{\bullet,n-1}\) across heights \(-1,\ldots,n-2\) extracts \(n g_{\mathrm{len}}|K_0|^n\) unit invariant factors equal to \(1\) and reduces height \(n-1\) unimodularly to \(\bigoplus_{r=0}^{g_{\mathrm{len}}-1}(-2 M_n(a_0))\), which contributes \(g_{\mathrm{len}}|K_0|^n(1-(1-\theta)^n)\) invariant factors equal to \(2\), proving (4).

In part 4, the congruence \((B+lM_j Z)(v_0+lv_1)\equiv 0\pmod{l^2}\) in the proof of [C2165 v2 (4)](Yin_C_A2165_v2.md#orthogonal-pencil-scaling-across-all-primes) already holds for every \(\bar v_0\in\bar K_l(F)\) with \(Z\bar v_0\in\operatorname{im}_{\mathbb F_l}(B|_F\bmod l)\), giving \(b_{l,2}((w_L)_F)\ge\dim_{\mathbb F_l}\{\bar v_0\in\bar K_l(F):Z\bar v_0\in\operatorname{im}_{\mathbb F_l}(B|_F\bmod l)\}\) and strengthening [C2165 v2 (4)](Yin_C_A2165_v2.md#statement) from \(\beta_{l,2}\) to \(\tilde\beta_{l,2}\).
When \(Z\equiv B\pmod 2\), every \(v_0\in K_{\mathbb Z}[F]\) satisfies \(Zv_0\equiv Bv_0=0\pmod 2\), so \(Z\bar K_2(F)=\{0\}\), giving \(\beta_{2,2}(B,Z)=0\) and \(\tilde\beta_{2,2}(B,Z)=\lim_F |F|^{-1}\dim_{\mathbb F_2}\bar K_2(F)=1-r(B)=1/2\).
For any prime \(l\) and any \(\bar v_0\in\bar K_l(F)\) satisfying \(Z\bar v_0=B\bar w\) in \(\mathbb F_l[S_0 F]\) (\(\bar w\in\mathbb F_l[F]\)), \(ZB=0\) in \(\mathbb Z[H]\) implies \(Z^2\bar v_0=Z(B\bar w)=(ZB)\bar w=0\) and \(B^2\bar v_0=B(B\bar v_0)=0\) in \(\mathbb F_l[H]\), so \(\bar v_0\in\ker_{\mathbb F_l[F]}((B^2+Z^2)\bmod l)\) and \(\tilde\beta_{l,2}(B,Z)\le\nu_{\mathbb F_l}((B^2+Z^2)\bmod l)\).
Finally, \(\ker_{\mathbb F_l[F]}(B\bmod l)\cap\ker_{\mathbb F_l[F]}(Z\bmod l)\subseteq\ker_{\mathbb F_l[F]}((B+Z)\bmod l)\subseteq\ker_{\mathbb F_l[F]}((B^2+Z^2)\bmod l)\) (since \((B+Z)^2=B^2+Z^2\)) and subspace dimension intersection in \(\mathbb F_l[F]\) yield (5).

## Current assessment

[Selected decision](#decision-reviewed-dpp-covolume)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:38 |
| status | open |
| reason | Initial formulation in v1 before repairing the p_x^3 diagonal exponent in E[Tr_D(B^2)] identified in R2135. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Earlier v1 statement](Yin_C_A2168_v1.md#statement) | Initial statement of (1)--(5). |
| argument | [Earlier v1 argument](Yin_C_A2168_v1.md#argument) | Initial proof inspected in R2135. |
| review | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2168-v1-finding) | Independent review verifying all statement clauses and identifying the p_x^4 -> p_x^3 diagonal exponent repair. |

### Decision repaired-v2

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:16 |
| status | open |
| reason | Repaired the p_x^3 diagonal exponent in E[Tr_D(B^2)], defined D = 1_I explicitly, wrote (10) in denominator-free product form, and bound C2165 v2 to its proved decision per R2135; awaiting independent verification of v2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | DPP Shannon-entropy Minkowski covolume bound (1), sharp `-a log a` amenable bound (2) and strict torsion-free excess `+a/172800` (3), exact `C1402` wreath torsion-index scaling (4), and prime-pencil majorization (5). |
| argument | [Argument](#argument) | Complete proof via relative entropy across number-field embeddings, complementary projection unitaries, conditional Schur-complement DPP third-moment bounds, Freiman 3/2 orbit expansion, wreath unimodular elimination, and mod-l annihilator inclusions. |
| dependency | [C2165 v2](Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | Minkowski covolume product identity (5), Følner zero-atom cancellation bound (7), and prime-pencil lifting congruence modulo \(l^2\). |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Equation (7) giving amenable Følner convergence of finite-window kernel and image ranks to regular von Neumann rank. |
| dependency | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Torsion-free symmetric Freiman 3/2 product-set inequality for finite symmetric subsets of size greater than one. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Wreath row and compressed scalar definitions compared in (4). |
| support | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2168-v1-finding) | Initial isolated independent review of v1 motivating the diagonal exponent repair. |

### Decision reviewed-dpp-covolume

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:22 |
| status | proved |
| reason | Isolated independent gap-repair recheck R2135 verified the repaired p_x^3 diagonal term, denominator-free Cauchy--Schwarz product (10), and all four resolved dependencies, completing whole-argument independent coverage. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | DPP Shannon-entropy Minkowski covolume bound (1), sharp `-a log a` amenable bound (2) and strict torsion-free excess `+a/172800` (3), exact `C1402` wreath torsion-index scaling (4), and prime-pencil majorization (5). |
| argument | [Argument](#argument) | Complete proof via relative entropy across number-field embeddings, complementary projection unitaries, conditional Schur-complement DPP third-moment bounds, Freiman 3/2 orbit expansion, wreath unimodular elimination, and mod-l annihilator inclusions. |
| dependency | [C2165 v2](Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | Minkowski covolume product identity (5), Følner zero-atom cancellation bound (7), and prime-pencil lifting congruence modulo \(l^2\). |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Equation (7) giving amenable Følner convergence of finite-window kernel and image ranks to regular von Neumann rank. |
| dependency | [C1646](Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Torsion-free symmetric Freiman 3/2 product-set inequality for finite symmetric subsets of size greater than one. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Wreath row and compressed scalar definitions compared in (4). |
| review | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2168-v2-finding) | Isolated independent whole-argument verification of v2 and all declared dependencies. |
| support | [R2135](../audits/reviews/Yin_R_A2135_v1.md#c2168-v1-finding) | Initial isolated independent verification of unchanged proof steps. |
