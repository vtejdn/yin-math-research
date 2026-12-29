---
author: Yin
---

# Automatic algebraicity from Bloch-probe \(2\)-positivity and three-axiom \(C^*\)-duality

In [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand), the intrinsic converse characterization of unital \(C^*\)-algebras among Bloch-probed compact convex spaces \((K,\mathcal G)\) imposed four axioms: Bloch-probe closure `(G1)`, existence of pointwise least quadratic majorants `(G2)`, complex-bilinearity and associativity `(G3a)` of the polarized envelope product \(\star\), and \(2\)-positivity saturation `(G3b)`.
While [C2349 v1](Yin_C_A2349_v1.md#decision-reviewed-balls-and-associativity) proved that `(G1)` and `(G2)` alone do not imply associativity on the seven-dimensional Euclidean unit ball \(B^7\), we prove here that `(G1)` and `(G2)` together with the forward \(2\)-positivity half of `(G3b)` unconditionally force both complex-bilinearity and associativity of \(\star\) on every compact convex space \((K,\mathcal G)\), and that every admissible `(G1) + (G2)` probe family on \(B^7\) violates forward \(2\)-positivity with explicit negative eigenvalue \(-4\).
Consequently, the algebraic axiom `(G3a)` is completely redundant under `(G1) + (G2) + (G3b)`, and unital \(C^*\)-algebras are characterized up to contravariant categorical equivalence solely by the three convex-geometric and \(2\times 2\) matrix-order axioms `(G1)`, `(G2)`, and `(G3b)`.

## Statement

Throughout, let \(K\subseteq E\) be a compact convex space (a non-empty compact convex subset of a real locally convex Hausdorff topological vector space \(E\) with the subspace topology), and use the Bloch ball \(B^3:=\{\rho\in M_2(\mathbb C)_+\mid\operatorname{Tr}_2(\rho)=1\}\), standard basis \(\{e_1,e_2\}\) of \(\mathbb C^2\), Pauli matrices \(\sigma_1,\sigma_2,\sigma_3\), distinguished states \(\rho_0=\frac{1}{2}I_2\) and \(\rho_k^\pm=\frac{1}{2}(I_2\pm\sigma_k)\) (\(k\in\{1,2,3\}\)), matrix pullback \(\gamma^\#(f)\in M_2(\mathbb C)\), \(M_2\)-convex combinations \(\mathcal C_{(W_1,\dots,W_r)}(\gamma_1,\dots,\gamma_r)\), probe norm \(\|\cdot\|_{\mathcal G}\), upper-bound sets \(\mathcal U_{\mathcal G}(f)\), quadratic lower envelope \(\mathcal Q_{\mathcal G}(f)\), polarized envelope product
\[
 u\star v:=\frac{1}{4}\sum_{k=0}^3\mathrm i^k\,\mathcal Q_{\mathcal G}\bigl(v+\mathrm i^k u^*\bigr)
 \qquad\bigl(u,v\in\operatorname{Aff}(K)\bigr),                              \tag{1}
\]
and axioms `(G1)`, `(G2)`, `(G3a)`, and `(G3b)` of [C1281 v2, Lemma 1 and Definition 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes).
Whenever `(G1)` and `(G2)` hold on \((K,\mathcal G)\), say that \((K,\mathcal G)\) satisfies **forward \(2\)-positivity** `(2-Pos)` if for every \(\gamma\in\mathcal G\) and all \(g_1,g_2\in\operatorname{Aff}(K)\),
\[
 M_\gamma(g_1,g_2)
 :=\begin{pmatrix}
  \gamma^\#(g_1^*\star g_1) & \gamma^\#(g_1^*\star g_2) \\
  \gamma^\#(g_2^*\star g_1) & \gamma^\#(g_2^*\star g_2)
 \end{pmatrix}\in M_4(\mathbb C)_+.                                           \tag{2}
\]

**Theorem 1 (Extreme-point contact, automatic `(G3a)` from `(2-Pos)`, and three-axiom \(C^*\)-duality).**
Let \((K,\mathcal G)\) be a Bloch-probed compact convex space satisfying `(G1)` and `(G2)`.
1. *(Extreme-point contact and Hilbert-seminorm criterion for complex-bilinearity).*
   For every \(e\in\partial_{\mathrm e}K\), the functional
   \[
    N_e(f):=\max\bigl\{|e_2^*\gamma^\#(f)e_1|\;\big|\;\gamma\in\mathcal G,\ \gamma(e_1 e_1^*)=e\bigr\}
    \qquad\bigl(f\in\operatorname{Aff}(K)\bigr)                               \tag{3}
   \]
   is well-defined and is a complex seminorm on \(\operatorname{Aff}(K)\) satisfying \(N_e(1)=0\) and \(N_e(f)\le 2\|f\|_\infty\).
   For every \(f\in\operatorname{Aff}(K)\) and every \(e\in\partial_{\mathrm e}K\), there exists \(\gamma_1\in\mathcal G\) with \(\gamma_1(e_1 e_1^*)=e\) such that
   \[
    e_1^*\gamma_1^\#(f^*\star f)e_1
    =\mathcal Q_{\mathcal G}(f)(e)
    =\bigl\|\gamma_1^\#(f)e_1\bigr\|_2^2
    =|f(e)|^2+N_e(f)^2.                                                       \tag{4}
   \]
   Consequently, \(\star\) is complex-bilinear on \(\operatorname{Aff}(K)\) if and only if \(N_e(u+v)^2+N_e(u-v)^2=2N_e(u)^2+2N_e(v)^2\) holds for every \(e\in\partial_{\mathrm e}K\) and all \(u,v\in\operatorname{Aff}(K)\).
2. *(Automatic complex-bilinearity and associativity under `(2-Pos)`).*
   If \((K,\mathcal G)\) satisfies `(2-Pos)` in (2), then for every \(f\in\operatorname{Aff}(K)\), every \(e\in\partial_{\mathrm e}K\), and every \(\gamma_1\in\mathcal G\) satisfying \(\gamma_1(e_1 e_1^*)=e\) and (4), one has
   \[
    \gamma_1^\#(a\star f)e_1=\gamma_1^\#(a)\,\gamma_1^\#(f)e_1
    \qquad\bigl(a\in\operatorname{Aff}(K)\bigr);                              \tag{5}
   \]
   moreover, \(\star\) is complex-bilinear and associative on \(\operatorname{Aff}(K)\)—that is, `(G3a)` holds automatically—so \(\mathcal A_K:=(\operatorname{Aff}(K),+,\star,*,\|\cdot\|_{\mathcal G})\) is a unital \(C^*\)-algebra and point evaluation \(\mathrm{ev}\colon K\rightarrow S(\mathcal A_K)\), \(\mathrm{ev}_x(f):=f(x)\), is a surjective affine homeomorphism satisfying all conclusions of [C1281 v2, Theorem 2, Clause 1](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality).
3. *(Redundancy of `(G3a)` under `(G1) + (G2) + (G3b)`).*
   If \((K,\mathcal G)\) satisfies `(G1)`, `(G2)`, and `(G3b)` (with no prior bilinearity, associativity, or norm-submultiplicativity hypothesis on \(\star\)), then `(G3a)` holds automatically, \(\mathcal A_K\) is a unital \(C^*\)-algebra, and \(\mathrm{ev}\colon K\rightarrow S(\mathcal A_K)\) satisfies \(\mathrm{ev}_*(\mathcal G)=\mathcal G(\mathcal A_K)\).
   Consequently, the assignments \(\mathcal A\mapsto(S(\mathcal A),\mathcal G(\mathcal A))\) and \((K,\mathcal G)\mapsto\mathcal A_K\) establish the contravariant equivalence of categories (together with the unital \(2\)-positive morphism correspondence) of [C1281 v2, Theorem 2, Clause 2](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality) between unital \(C^*\)-algebras and Bloch-probed compact convex spaces satisfying solely `(G1)`, `(G2)`, and `(G3b)`.

**Proposition 1 (Universal failure of `(2-Pos)` on the seven-dimensional Euclidean ball).**
Let \(K=B^7\subseteq\mathbb R^7\) be the closed Euclidean unit ball of dimension \(7\), identify each \(a\in\mathbb R^7\) with the real linear functional \(x\mapsto\langle a,x\rangle\) on \(B^7\), and let \(\mathcal G\subseteq\operatorname{Aff}(B^3,B^7)\) be any probe family satisfying `(G1)` and `(G2)`, with unique induced cross product \(\times\colon\mathbb R^7\times\mathbb R^7\rightarrow\mathbb R^7\) given by [C2349 v1](Yin_C_A2349_v1.md#statement).
Choose any orthonormal pair \(e_1,e_2\in\mathbb R^7\), put \(e_3:=e_1\times e_2\), choose any unit vector \(e_4\in\operatorname{span}\{e_1,e_2,e_3\}^\perp\), and set \(e_{4+j}:=e_j\times e_4\) for \(j\in\{1,2,3\}\).
Then \(\{e_1,\dots,e_7\}\) is an orthonormal basis of \(\mathbb R^7\), the probe \(\gamma\in\mathcal G\) defined on \(\rho(t):=\frac{1}{2}\bigl(I_2+\sum_{j=1}^3 t_j\sigma_j\bigr)\) (\(|t|\le 1\)) by \(\gamma(\rho(t)):=t_1 e_1+t_2 e_2+t_3 e_3\) belongs to \(\mathcal G\), and for \(f_1:=e_4+\mathrm i e_5\in\operatorname{Aff}(B^7)\) and \(f_2:=e_6+\mathrm i e_7\in\operatorname{Aff}(B^7)\) one has
\[
 M_\gamma(f_1,f_2)
 =\begin{pmatrix}
  2 & -2 & -2 & 2 \\
  -2 & 2 & -2 & 2 \\
  -2 & -2 & 2 & 2 \\
  2 & 2 & 2 & 2
 \end{pmatrix},
 \qquad
 M_\gamma(f_1,f_2)\begin{pmatrix}1\\1\\1\\-1\end{pmatrix}
 =-4\begin{pmatrix}1\\1\\1\\-1\end{pmatrix}.                                 \tag{6}
\]
In particular, \(M_\gamma(f_1,f_2)\notin M_4(\mathbb C)_+\), so no probe family \(\mathcal G\) on \(B^7\) satisfies `(G1)`, `(G2)`, and `(2-Pos)`, and among all finite-dimensional Euclidean balls \(B^d\) (\(d\ge 0\)), a probe family satisfying `(G1)`, `(G2)`, and `(G3b)` (or `(G1)`, `(G2)`, and `(2-Pos)`) exists if and only if \(d\in\{0,1,3\}\).

## Argument

### Proof of Theorem 1

1. *Proof of Clause 1.*
   By [C1281 v2, Proposition 2, Clause 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes) and its proof, \(\mathcal G\) is a non-empty compact Hausdorff space in the pointwise topology inherited from \(K^{B^3}\), and every \(\gamma\in\operatorname{Aff}(B^3,K)\) satisfies
   \[
    \gamma(\rho)=\gamma(\rho_0)+\frac{1}{2}\sum_{k=1}^3\operatorname{Tr}_2(\rho\sigma_k)\bigl(\gamma(\rho_k^+)-\gamma(\rho_k^-)\bigr)
    \qquad(\rho\in B^3)
   \]
   in \(E\).
   Because \(\gamma\mapsto\gamma(\rho_0)\) and \(\gamma\mapsto\gamma(\rho_k^\pm)\) are continuous from \(\mathcal G\subseteq K^{B^3}\) into \(E\), \(\rho\mapsto\operatorname{Tr}_2(\rho\sigma_k)\) is continuous on \(B^3\), and addition and real scalar multiplication are continuous in \(E\), the evaluation map \((\gamma,\rho)\mapsto\gamma(\rho)\) is jointly continuous from \(\mathcal G\times B^3\) to \(K\).

   For each \(e\in\partial_{\mathrm e}K\), the set \(\mathcal G_e:=\{\gamma\in\mathcal G\mid\gamma(e_1 e_1^*)=e\}\) is non-empty (as \(\gamma_e\in\mathcal G_e\) by `(G1)`) and closed in \(\mathcal G\) (as \(K\) is Hausdorff), hence compact ([Mun00](../audits/literature/Mun00/readme.md#yin), Theorem 26.2, printed p. 165).
   For each fixed \(f\in\operatorname{Aff}(K)\), \(\gamma\mapsto|e_2^*\gamma^\#(f)e_1|\) is continuous on \(\mathcal G_e\) by [C1281 v2, Lemma 1, Clause 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes), so the maximum \(N_e(f)\) in (3) is attained on \(\mathcal G_e\) ([Mun00](../audits/literature/Mun00/readme.md#yin), Theorem 27.4, printed p. 174).
   Since \(f\mapsto e_2^*\gamma^\#(f)e_1\) is complex-linear with \(e_2^*\gamma^\#(1)e_1=e_2^* I_2 e_1=0\) and \(|e_2^*\gamma^\#(f)e_1|\le\|\gamma^\#(f)\|\le\|f\|_{\mathcal G}\le 2\|f\|_\infty\) ([C1281 v2, Proposition 2, Clause 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes)), \(N_e\) is a complex seminorm on \(\operatorname{Aff}(K)\) with \(N_e(1)=0\) and \(N_e(f)\le 2\|f\|_\infty\).

   Now fix \(f\in\operatorname{Aff}(K)\).
   For every \(x\in K\), the fiber \(\mathcal F_x:=\{(\gamma,\rho)\in\mathcal G\times B^3\mid\gamma(\rho)=x\}\) contains \((\gamma_x,\rho_0)\) and is closed in the compact Hausdorff product \(\mathcal G\times B^3\) ([Mun00](../audits/literature/Mun00/readme.md#yin), Theorem 37.3, printed p. 234), hence is non-empty and compact.
   Continuity of \((\gamma,\rho)\mapsto\operatorname{Tr}_2(\rho\,\gamma^\#(f)^*\gamma^\#(f))\) on \(\mathcal G\times B^3\) therefore defines
   \[
    F_f(x):=\max_{(\gamma,\rho)\in\mathcal F_x}\operatorname{Tr}_2\bigl(\rho\,\gamma^\#(f)^*\gamma^\#(f)\bigr)\in\bigl[0,\|f\|_{\mathcal G}^2\bigr]
    \qquad(x\in K).
   \]
   We check first that an element \(h\in\operatorname{Aff}_{\mathbb R}(K)\) belongs to \(\mathcal U_{\mathcal G}(f)\) if and only if \(h(x)\ge F_f(x)\) for all \(x\in K\).
   Indeed, for any \(\gamma\in\mathcal G\), \(M:=\gamma^\#(h)-\gamma^\#(f)^*\gamma^\#(f)\) lies in \(M_2(\mathbb C)_{\mathrm{sa}}\); if \(M\in M_2(\mathbb C)_+\), then every \(\rho\in B^3\) gives \(h(\gamma(\rho))-\operatorname{Tr}_2(\rho\,\gamma^\#(f)^*\gamma^\#(f))=\operatorname{Tr}_2(\rho^{1/2}M\rho^{1/2})\ge 0\), so \(h\ge F_f\) on \(K\), whereas if \(h\ge F_f\) on \(K\), testing every unit vector \(u\in\mathbb C^2\) via \(\rho:=uu^*\in B^3\) gives \(u^*Mu=h(\gamma(uu^*))-\operatorname{Tr}_2(uu^*\gamma^\#(f)^*\gamma^\#(f))\ge F_f(\gamma(uu^*))-F_f(\gamma(uu^*))=0\), whence \(M\in M_2(\mathbb C)_+\) ([Con90](../audits/literature/Con90/readme.md#yin), Theorem VIII.3.8, printed p. 242).

   Next, \(F_f\) is upper semicontinuous on \(K\): for any \(c\in\mathbb R\) and any net \((x_\alpha)\) in \(\{x\in K\mid F_f(x)\ge c\}\) converging to \(x\in K\), choosing \((\gamma_\alpha,\rho_\alpha)\in\mathcal F_{x_\alpha}\) attaining \(F_f(x_\alpha)\ge c\) and extracting a convergent subnet \((\gamma_\beta,\rho_\beta)\rightarrow(\gamma,\rho)\) in the compact space \(\mathcal G\times B^3\) yields \(\gamma(\rho)=\lim_\beta x_\beta=x\) and \(F_f(x)\ge\operatorname{Tr}_2(\rho\,\gamma^\#(f)^*\gamma^\#(f))=\lim_\beta F_f(x_\beta)\ge c\), so \(\{x\in K\mid F_f(x)\ge c\}\) is closed in \(K\).
   Putting \(M_0:=\|f\|_{\mathcal G}^2\), the bounded hypograph \(H_0:=\{(x,s)\in K\times[-1,M_0]\mid s\le F_f(x)\}\) is non-empty and closed in \(K\times[-1,M_0]\) (if \((x_\alpha,s_\alpha)\rightarrow(x,s)\) in \(H_0\), then for every \(\eta>0\) one eventually has \(F_f(x_\alpha)\ge s_\alpha\ge s-\eta\), whence \(F_f(x)\ge s-\eta\) and thus \(s\le F_f(x)\)).
   Its closed convex hull \(C_-:=\overline{\operatorname{co}}(H_0)\subseteq K\times[-1,M_0]\) in \(E\times\mathbb R\) is therefore compact and convex.

   Fix an extreme point \(e\in\partial_{\mathrm e}K\), let \((e,t)\in C_-\), and let \(\delta>0\).
   By upper semicontinuity of \(F_f\), the set \(U:=\{x\in K\mid F_f(x)<F_f(e)+\delta\}\) is a relatively open neighborhood of \(e\) in \(K\).
   If \(U=K\), every \((x,s)\in H_0\) satisfies \(s<F_f(e)+\delta\), so \(t\le F_f(e)+\delta\).
   If \(U\ne K\), then \(K\setminus U\) is non-empty and compact, its closed convex hull \(C_U:=\overline{\operatorname{co}}(K\setminus U)\subseteq K\) is compact and convex, and \(e\notin C_U\) (otherwise \(e\in\partial_{\mathrm e}K\) would be an extreme point of \(C_U\), forcing \(e\in K\setminus U\) by Milman's theorem, [Con90](../audits/literature/Con90/readme.md#yin), Theorem V.7.8, printed p. 144).
   Choosing a net of finite convex combinations \(\sum_{i=1}^{m_\alpha}\lambda_{\alpha,i}(x_{\alpha,i},s_{\alpha,i})\rightarrow(e,t)\) with \((x_{\alpha,i},s_{\alpha,i})\in H_0\), the weight \(\Lambda_\alpha:=\sum_{i:\,x_{\alpha,i}\notin U}\lambda_{\alpha,i}\in[0,1]\) must satisfy \(\Lambda_\alpha\rightarrow 0\) (otherwise a subnet with \(\Lambda_\beta\rightarrow\Lambda\in(0,1]\) and \(\Lambda_\beta^{-1}\sum_{x_{\beta,i}\notin U}\lambda_{\beta,i}x_{\beta,i}\rightarrow y\in C_U\) would decompose \(e=\Lambda y+(1-\Lambda)z\) in \(K\) with \(y\ne e\), contradicting \(e\in\partial_{\mathrm e}K\)), whence
   \[
    \sum_{i=1}^{m_\alpha}\lambda_{\alpha,i}s_{\alpha,i}
    \le(1-\Lambda_\alpha)\bigl(F_f(e)+\delta\bigr)+\Lambda_\alpha M_0
    \longrightarrow F_f(e)+\delta
   \]
   again gives \(t\le F_f(e)+\delta\).
   Since \(\delta>0\) was arbitrary, \(t\le F_f(e)\).
   Thus \((e,F_f(e)+\varepsilon)\notin C_-\) for every \(\varepsilon>0\), and Hahn–Banach separation in \(E\times\mathbb R\) ([Con90](../audits/literature/Con90/readme.md#yin), Theorem IV.3.9, printed p. 111) yields \(\ell\in E^*\) and \(c,\alpha\in\mathbb R\) such that \(\ell(x)+cs<\alpha<\ell(e)+c(F_f(e)+\varepsilon)\) for all \((x,s)\in C_-\).
   Testing \((e,F_f(e))\in H_0\subseteq C_-\) forces \(c>0\), so \(h_\varepsilon(x):=c^{-1}(\alpha-\ell(x))\in\operatorname{Aff}_{\mathbb R}(K)\) satisfies \(h_\varepsilon(x)>F_f(x)\) on \(K\) (hence \(h_\varepsilon\in\mathcal U_{\mathcal G}(f)\)) and \(h_\varepsilon(e)<F_f(e)+\varepsilon\).
   Therefore \(F_f(e)\le\mathcal Q_{\mathcal G}(f)(e)\le h_\varepsilon(e)<F_f(e)+\varepsilon\) for every \(\varepsilon>0\), proving \(\mathcal Q_{\mathcal G}(f)(e)=F_f(e)\).

   Choose \((\gamma_0,\rho)\in\mathcal F_e\) attaining \(F_f(e)\), and write \(\rho=\lambda u_1 u_1^*+(1-\lambda)u_2 u_2^*\) for an orthonormal basis \(\{u_1,u_2\}\) of \(\mathbb C^2\) and \(\lambda\in[0,1]\).
   Since \(e=\gamma_0(\rho)=\lambda\gamma_0(u_1 u_1^*)+(1-\lambda)\gamma_0(u_2 u_2^*)\) and \(e\in\partial_{\mathrm e}K\), every index \(i\in\{1,2\}\) with positive weight satisfies \(\gamma_0(u_i u_i^*)=e\), and at least one such index satisfies \(\|\gamma_0^\#(f)u_i\|_2^2\ge\lambda\|\gamma_0^\#(f)u_1\|_2^2+(1-\lambda)\|\gamma_0^\#(f)u_2\|_2^2=F_f(e)\).
   Selecting a unitary matrix \(U\in M_2(\mathbb C)\) with \(Ue_1=u_i\), condition `(G1)` places \(\gamma_1:=\mathcal C_{(U)}(\gamma_0)\) in \(\mathcal G\) with \(\gamma_1(e_1 e_1^*)=\gamma_0(Ue_1 e_1^* U^*)=\gamma_0(u_i u_i^*)=e\) (so \(\gamma_1\in\mathcal G_e\)) and \(\|\gamma_1^\#(f)e_1\|_2^2=\|U^*\gamma_0^\#(f)u_i\|_2^2=\|\gamma_0^\#(f)u_i\|_2^2=F_f(e)\).
   On the other hand, for every \(\gamma\in\mathcal G_e\), \(e_1^*\gamma^\#(f)e_1=\operatorname{Tr}_2(e_1 e_1^*\gamma^\#(f))=f(\gamma(e_1 e_1^*))=f(e)\) gives \(\|\gamma^\#(f)e_1\|_2^2=|f(e)|^2+|e_2^*\gamma^\#(f)e_1|^2\le F_f(e)\).
   Combining this with \(f^*\star f=\mathcal Q_{\mathcal G}(f)\) ([C1281 v2, Proposition 2, Clause 2](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes)) and \(e_1^*\gamma_1^\#(f^*\star f)e_1=(f^*\star f)(e)\) yields (4).

   Finally, if \(\star\) is complex-bilinear, then expanding \((u+v)^*\star(u+v)+(u-v)^*\star(u-v)=2(u^*\star u)+2(v^*\star v)\) at each \(e\in\partial_{\mathrm e}K\) and subtracting the scalar identity \(|(u+v)(e)|^2+|(u-v)(e)|^2=2|u(e)|^2+2|v(e)|^2\) from (4) yields the parallelogram identity for \(N_e\).
   Conversely, suppose \(N_e\) satisfies the parallelogram identity for every \(e\in\partial_{\mathrm e}K\).
   Fix \(e\in\partial_{\mathrm e}K\) and set \(q_e(w):=\mathcal Q_{\mathcal G}(w)(e)=|w(e)|^2+N_e(w)^2\) (\(w\in\operatorname{Aff}(K)\)); then \(q_e(\lambda w)=|\lambda|^2 q_e(w)\) (\(\lambda\in\mathbb C\)), \(q_e(u+v)+q_e(u-v)=2q_e(u)+2q_e(v)\), and subadditivity of \(N_e\) together with the triangle inequality on \(\mathbb R^2\) makes \(q_e^{1/2}\) a seminorm on \(\operatorname{Aff}(K)\) satisfying \(q_e(w)^{1/2}\le\|w\|_{\mathcal G}\).
   Put \(S_e(u,v):=\frac{1}{4}(q_e(u+v)-q_e(u-v))\).
   For any \(u_1,u_2,v\in\operatorname{Aff}(K)\), applying the parallelogram law to \((u_1+v,u_2)\) and \((u_1-v,u_2)\) and subtracting gives \(q_e(u_1+u_2+v)-q_e(u_1+u_2-v)+q_e(u_1-u_2+v)-q_e(u_1-u_2-v)=2(q_e(u_1+v)-q_e(u_1-v))\); taking \(u_1=u_2\) gives \(S_e(2u_1,v)=2S_e(u_1,v)\), and substituting \((u_1+u_2,u_1-u_2)\) then yields \(S_e(u_1+u_2,v)=S_e(u_1,v)+S_e(u_2,v)\).
   Additivity and \(S_e(-u,v)=-S_e(u,v)\) give \(S_e(ru,v)=rS_e(u,v)\) for all \(r\in\mathbb Q\), which extends to all \(r\in\mathbb R\) because \(|q_e(w_1)-q_e(w_2)|\le q_e(w_1-w_2)^{1/2}(q_e(w_1)^{1/2}+q_e(w_2)^{1/2})\) makes \(w\mapsto q_e(w)\) continuous for \(\|\cdot\|_{\mathcal G}\); symmetry \(S_e(u,v)=S_e(v,u)\) makes \(S_e\) real-bilinear.
   Using \(q_e(\mathrm i w)=q_e(w)\), one checks \(S_e(\mathrm i u,\mathrm i v)=S_e(u,v)\), \(S_e(\mathrm i u,v)=S_e(u,-\mathrm i v)\), and
   \[
    B_e(u,v):=S_e(u,v)+\mathrm i S_e(u,-\mathrm i v)
    =\frac{1}{4}\sum_{k=0}^3\mathrm i^k q_e(v+\mathrm i^k u)
    =(u^*\star v)(e),
   \]
   which satisfies \(B_e(u,\mathrm i v)=\mathrm i B_e(u,v)\) and \(B_e(\mathrm i u,v)=-\mathrm i B_e(u,v)\); hence \((f\star g)(e)=B_e(f^*,g)\) is complex-bilinear in \((f,g)\) at every \(e\in\partial_{\mathrm e}K\), and this extends to all of \(K\) because \(K=\overline{\operatorname{co}}(\partial_{\mathrm e}K)\) by the Krein–Milman theorem ([Con90](../audits/literature/Con90/readme.md#yin), Theorem V.7.4, printed p. 142).

2. *Proof of Clause 2.*
   Assume `(2-Pos)`.
   We first record an unconditional scalar-shift identity for \(\star\) that uses neither bilinearity nor associativity.
   For any \(f,c\in\operatorname{Aff}(K)\) and \(\alpha,\tilde\beta\in\mathbb C\), set \(w_k:=c+\mathrm i^k f\) and \(\nu_k:=\tilde\beta+\mathrm i^k\alpha\) (\(k\in\{0,1,2,3\}\)).
   Using \((f+\alpha 1)^*=f^*+\bar\alpha 1\) and the shift formula \(\mathcal Q_{\mathcal G}(w_k+\nu_k 1)=\mathcal Q_{\mathcal G}(w_k)+\bar\nu_k w_k+\nu_k w_k^*+|\nu_k|^2 1\) from [C1281 v2, Proposition 2, Clause 2, (16)](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes), substituting into (1) and summing over \(k\in\{0,1,2,3\}\) with \(\sum_{k=0}^3\mathrm i^{mk}=4\) when \(4\mid m\) and \(0\) otherwise gives
   \[
    (f+\alpha 1)^*\star(c+\tilde\beta 1)
    =\frac{1}{4}\sum_{k=0}^3\mathrm i^k\Bigl(\mathcal Q_{\mathcal G}(w_k)+\bar\nu_k w_k+\nu_k w_k^*+|\nu_k|^2 1\Bigr)
    =f^*\star c+\bar\alpha c+\tilde\beta f^*+\bar\alpha\tilde\beta 1.          \tag{7}
   \]

   Now fix \(f\in\operatorname{Aff}(K)\), \(e\in\partial_{\mathrm e}K\), and any probe \(\gamma_1\in\mathcal G\) with \(\gamma_1(e_1 e_1^*)=e\) satisfying (4) (which exists by Clause 1), and put \(\Phi_1:=\gamma_1^\#\colon\operatorname{Aff}(K)\rightarrow M_2(\mathbb C)\).
   Let \(c\in\operatorname{Aff}(K)\) be arbitrary, and let \(u\in\mathbb C^2\) be any vector such that \(\{e_1,u\}\) is a basis of \(\mathbb C^2\).
   Expand \(-\Phi_1(f)e_1\in\mathbb C^2\) uniquely as
   \[
    -\Phi_1(f)e_1=\alpha e_1+\beta u
    \qquad(\alpha,\beta\in\mathbb C).                                         \tag{8}
   \]
   For every \(\varepsilon>0\) and every \(\omega\in\mathbb C\) with \(|\omega|=1\), set \(\tilde\beta:=\varepsilon^{-1}\bar\omega\beta\in\mathbb C\) (so that \((\varepsilon\omega)\tilde\beta=\beta\), \(\varepsilon^2\overline{\tilde\beta}=\varepsilon\omega\bar\beta\), and \(\varepsilon^2|\tilde\beta|^2=|\beta|^2\)), and define
   \[
    g_1:=f+\alpha 1\in\operatorname{Aff}(K),\qquad
    g_{2,\varepsilon}:=c+\tilde\beta 1\in\operatorname{Aff}(K),\qquad
    \eta_\varepsilon:=\begin{pmatrix}e_1\\\varepsilon\omega u\end{pmatrix}\in\mathbb C^4.
   \]
   By `(2-Pos)`, \(M_{\gamma_1}(g_1,g_{2,\varepsilon})\in M_4(\mathbb C)_+\), so \(\eta_\varepsilon^* M_{\gamma_1}(g_1,g_{2,\varepsilon})\eta_\varepsilon\ge 0\).
   Expanding the four blocks of \(\eta_\varepsilon^* M_{\gamma_1}(g_1,g_{2,\varepsilon})\eta_\varepsilon\) via (7) together with complex-linearity of \(\Phi_1\), \(\Phi_1(1)=I_2\), and \(\Phi_1(w^*)=\Phi_1(w)^*\) yields:
   - for the \((1,1)\) block,
     \[
      e_1^*\Phi_1(g_1^*\star g_1)e_1
      =e_1^*\Phi_1(f^*\star f)e_1+2\operatorname{Re}\bigl(\alpha e_1^*\Phi_1(f)^*e_1\bigr)+|\alpha|^2;
     \]
   - for the sum of the \((1,2)\) and \((2,1)\) blocks (using \((g_{2,\varepsilon}^*\star g_1)^*=g_1^*\star g_{2,\varepsilon}\) from [C1281 v2, Proposition 2, Clause 2, (17)](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes)),
     \[
      2\operatorname{Re}\bigl(\varepsilon\omega\,e_1^*\Phi_1(g_1^*\star g_{2,\varepsilon})u\bigr)
      =2\varepsilon\operatorname{Re}\Bigl(\omega\bigl[e_1^*\Phi_1(f^*\star c)u+\bar\alpha e_1^*\Phi_1(c)u\bigr]\Bigr)
      +2\operatorname{Re}\bigl(\beta e_1^*\Phi_1(f)^*u+\bar\alpha\beta e_1^*u\bigr);
     \]
   - for the \((2,2)\) block,
     \[
      \varepsilon^2 u^*\Phi_1(g_{2,\varepsilon}^*\star g_{2,\varepsilon})u
      =\varepsilon^2 u^*\Phi_1(c^*\star c)u+2\varepsilon\operatorname{Re}\bigl(\omega\bar\beta u^*\Phi_1(c)u\bigr)+|\beta|^2\|u\|_2^2.
     \]
   Collecting powers of \(\varepsilon\), the \(\varepsilon^0\) contribution is
   \[
    e_1^*\Phi_1(f^*\star f)e_1+2\operatorname{Re}\Bigl(e_1^*\Phi_1(f)^*(\alpha e_1+\beta u)\Bigr)+\|\alpha e_1+\beta u\|_2^2
    =\bigl\|\Phi_1(f)e_1\bigr\|_2^2-2\bigl\|\Phi_1(f)e_1\bigr\|_2^2+\bigl\|\Phi_1(f)e_1\bigr\|_2^2
    =0
   \]
   by (4) and (8), while \(\bar\alpha e_1^*+\bar\beta u^*=-(\Phi_1(f)e_1)^*\) turns the remaining inequality into
   \[
    0\le 2\varepsilon\operatorname{Re}\Biggl(\omega\Bigl[e_1^*\Phi_1(f^*\star c)u-\bigl(\Phi_1(f)e_1\bigr)^*\Phi_1(c)u\Bigr]\Biggr)
    +\varepsilon^2 u^*\Phi_1(c^*\star c)u.
   \]
   Dividing by \(\varepsilon>0\) and letting \(\varepsilon\downarrow 0\) shows that \(z:=e_1^*\Phi_1(f^*\star c)u-(\Phi_1(f)e_1)^*\Phi_1(c)u\in\mathbb C\) satisfies \(\operatorname{Re}(\omega z)\ge 0\) for all \(|\omega|=1\), forcing \(z=0\) (otherwise \(\omega:=-\bar z/|z|\) gives \(-|z|\ge 0\)).
   Applying \(e_1^*\Phi_1(f^*\star c)u=(\Phi_1(f)e_1)^*\Phi_1(c)u\) separately to \(u=e_2\) and to \(u=e_1+e_2\) (each linearly independent of \(e_1\)) and subtracting gives equality on \(e_1\) as well, whence \(e_1^*\Phi_1(f^*\star c)=(\Phi_1(f)e_1)^*\Phi_1(c)\) in \(M_{1,2}(\mathbb C)\).
   Taking matrix adjoints and setting \(a:=c^*\in\operatorname{Aff}(K)\) (so \((f^*\star a^*)^*=a\star f\)) yields (5).

   We now deduce complex-bilinearity and associativity of \(\star\) from (5).
   First, left-multiplying (5) by \(e_1^*\) and using \(e_1^*\Phi_1(w)e_1=w(\gamma_1(e_1 e_1^*))=w(e)\) gives
   \[
    (a\star f)(e)=e_1^*\Phi_1(a)\,\Phi_1(f)e_1
    \qquad\bigl(a\in\operatorname{Aff}(K)\bigr).                              \tag{9}
   \]
   Because \(\gamma_1\) was chosen from \((e,f)\) independently of \(a\) and \(a\mapsto\Phi_1(a)\) is complex-linear, for any \(a_1,a_2\in\operatorname{Aff}(K)\) and \(\lambda_1,\lambda_2\in\mathbb C\) the continuous affine function \(d_0:=(\lambda_1 a_1+\lambda_2 a_2)\star f-\lambda_1(a_1\star f)-\lambda_2(a_2\star f)\in\operatorname{Aff}(K)\) satisfies \(d_0(e)=0\) for every \(e\in\partial_{\mathrm e}K\).
   Since \(K=\overline{\operatorname{co}}(\partial_{\mathrm e}K)\) ([Con90](../audits/literature/Con90/readme.md#yin), Theorem V.7.4, printed p. 142), affinity and continuity of \(d_0\) give \(d_0=0\) on \(K\), proving complex-linearity of \(\star\) in its first variable.
   Using \((u\star v)^*=v^*\star u^*\) and conjugate-linearity of \(w\mapsto w^*\), for all \(b_1,b_2\in\operatorname{Aff}(K)\) and \(\mu_1,\mu_2\in\mathbb C\) one has
   \[
    f\star(\mu_1 b_1+\mu_2 b_2)
    =\Bigl(\bigl(\bar\mu_1 b_1^*+\bar\mu_2 b_2^*\bigr)\star f^*\Bigr)^*
    =\Bigl(\bar\mu_1(b_1^*\star f^*)+\bar\mu_2(b_2^*\star f^*)\Bigr)^*
    =\mu_1(f\star b_1)+\mu_2(f\star b_2),
   \]
   so \(\star\) is complex-bilinear on \(\operatorname{Aff}(K)\).

   Second, for any \(f,c\in\operatorname{Aff}(K)\) and \(e\in\partial_{\mathrm e}K\), applying (9) with \(a:=f^*\star c=(c^*\star f)^*\) and then (5) with \(a:=c^*\) on the same contact probe \(\gamma_1\) for \((e,f)\) gives
   \[
    \bigl((f^*\star c)\star f\bigr)(e)
    =e_1^*\Phi_1(c^*\star f)^*\Phi_1(f)e_1
    =\bigl(\Phi_1(c^*\star f)e_1\bigr)^*\Phi_1(f)e_1
    =\bigl(\Phi_1(f)e_1\bigr)^*\Phi_1(c)\,\Phi_1(f)e_1.
   \]
   Replacing \(c\) by \(c^*\) in this identity and taking complex conjugates, using \(\overline{w(e)}=w^*(e)\) and \(((f^*\star c^*)\star f)^*=f^*\star(c\star f)\), yields
   \[
    \bigl(f^*\star(c\star f)\bigr)(e)
    =\overline{\bigl((f^*\star c^*)\star f\bigr)(e)}
    =\overline{\bigl(\Phi_1(f)e_1\bigr)^*\Phi_1(c)^*\Phi_1(f)e_1}
    =\bigl(\Phi_1(f)e_1\bigr)^*\Phi_1(c)\,\Phi_1(f)e_1
    =\bigl((f^*\star c)\star f\bigr)(e)
   \]
   for every \(e\in\partial_{\mathrm e}K\), whence \(f^*\star(c\star f)=(f^*\star c)\star f\) on \(K\) by Krein–Milman separation.
   For arbitrary \(a,c,d\in\operatorname{Aff}(K)\), setting \(f_k:=d+\mathrm i^k a^*\) (so \(f_k^*=d^*+\mathrm i^{-k}a\)) for \(k\in\{0,1,2,3\}\) and expanding \(\frac{1}{4}\sum_{k=0}^3\mathrm i^k f_k^*\star(c\star f_k)=\frac{1}{4}\sum_{k=0}^3\mathrm i^k(f_k^*\star c)\star f_k\) by complex-bilinearity of \(\star\) cancels all terms except \(k\)-invariant \(\mathrm i^k\mathrm i^{-k}=1\), yielding \(a\star(c\star d)=(a\star c)\star d\).
   Thus `(G3a)` holds, and [C1281 v2, Theorem 2, Clause 1](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality) applies directly.

3. *Proof of Clause 3.*
   Since `(G3b)` includes `(2-Pos)` as its forward implication, Clause 2 shows that `(G1) + (G2) + (G3b)` implies `(G3a)`, whereupon every hypothesis of [C1281 v2, Theorem 2, Clause 2](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality) is satisfied (and conversely [C1281 v2, Theorem 1, Clause 1](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality) gives `(G1)`, `(G2)`, and `(G3b)` for \((S(\mathcal A),\mathcal G(\mathcal A))\)).

### Proof of Proposition 1

Let \(\mathcal G\subseteq\operatorname{Aff}(B^3,B^7)\) satisfy `(G1)` and `(G2)`.
By [C2349 v1](Yin_C_A2349_v1.md#statement) and its proof, \(\mathcal G\) determines a unique real-bilinear alternating product \(\times\) on \(\mathbb R^7\) satisfying \(a\times b\perp a,b\) and \(|a\times b|^2=|a|^2|b|^2-\langle a,b\rangle^2\) (\(a,b\in\mathbb R^7\)), for every unit vector \(x\in\mathbb R^7\) the operator \(J_x(b):=x\times b\) on \(x^\perp\) is a skew-adjoint orthogonal map satisfying \(J_x^2=-I_{x^\perp}\), the trilinear form \(\langle a\times b,c\rangle\) is alternating, \(\mathcal G\) contains the map \(\gamma(\rho(t)):=t_1 u+t_2 v+t_3(u\times v)\) for every orthonormal pair \(u,v\in\mathbb R^7\), and \(\star\) is complex-bilinear on \(\operatorname{Aff}(B^7)\) with \(a\star b=\langle a,b\rangle 1+\mathrm i(a\times b)\) for all \(a,b\in\mathbb R^7\).

Fix an orthonormal pair \(e_1,e_2\in\mathbb R^7\) and put \(e_3:=e_1\times e_2\), so \(\{e_1,e_2,e_3\}\) is an orthonormal basis of \(P:=\operatorname{span}\{e_1,e_2,e_3\}\) with \(e_2\times e_3=e_1\) and \(e_3\times e_1=e_2\), and \(\gamma:=\gamma_{e_1,e_2}\in\mathcal G\) satisfies \(\gamma^\#(1)=I_2\), \(\gamma^\#(e_j)=\sigma_j\) for \(j\in\{1,2,3\}\), and \(\gamma^\#(w)=0\) for all \(w\in P^\perp\).
Pick a unit vector \(e_4\in P^\perp\) and set \(e_{4+j}:=e_j\times e_4=-J_{e_4}(e_j)\) for \(j\in\{1,2,3\}\).
For any \(u,z\in P\) and \(w\in P^\perp\), alternation gives \(\langle u\times w,z\rangle=\langle z\times u,w\rangle=0\) (as \(z\times u\in P\)), so \(P\times P^\perp\subseteq P^\perp\); since \(-J_{e_4}\) is an orthogonal operator on \(e_4^\perp\supseteq P\), \(\{e_5,e_6,e_7\}\) is an orthonormal triple in \(P^\perp\cap e_4^\perp\), making \(\{e_1,\dots,e_7\}\) an orthonormal basis of \(\mathbb R^7\).
Moreover, for \(j\in\{1,2,3\}\),
\[
 e_4\times e_{4+j}=J_{e_4}\bigl(-J_{e_4}(e_j)\bigr)=-J_{e_4}^2(e_j)=e_j.
\]
Next, for any pairwise orthogonal vectors \(u,v,w\in\mathbb R^7\) with \(|u|=|v|=1\), the unit vector \(z:=(u+v)/\sqrt 2\) satisfies \(w\in z^\perp\) and hence \(-w=J_z^2(w)=\frac{1}{2}\bigl(J_u^2(w)+J_v^2(w)+u\times(v\times w)+v\times(u\times w)\bigr)=-w+\frac{1}{2}\bigl(u\times(v\times w)+v\times(u\times w)\bigr)\), giving \(u\times(v\times w)=-v\times(u\times w)\).
Applying this to the pairwise orthogonal unit triples \((e_4,e_1,e_6)\), \((e_4,e_2,e_7)\), and \((e_4,e_3,e_5)\) gives
\[
 e_4\times(e_1\times e_6)=-e_1\times(e_4\times e_6)=-e_1\times e_2=-e_3=e_4\times(-e_7),
\]
and similarly \(e_4\times(e_2\times e_7)=-e_1=e_4\times(-e_5)\) and \(e_4\times(e_3\times e_5)=-e_2=e_4\times(-e_6)\); since \(\langle e_1\times e_6,e_4\rangle=\langle e_6\times e_4,e_1\rangle=-\langle e_2,e_1\rangle=0\) (and analogously \(e_2\times e_7,e_3\times e_5\in e_4^\perp\)), injectivity of \(J_{e_4}\) on \(e_4^\perp\) forces \(e_1\times e_6=-e_7\), \(e_2\times e_7=-e_5\), and \(e_3\times e_5=-e_6\).
Consequently, \(|e_5\times e_6|=1\) and \(\langle e_5\times e_6,e_3\rangle=\langle e_6,e_3\times e_5\rangle=-1\) force \(e_5\times e_6=-e_3\), and cyclically \(e_6\times e_7=-e_1\) and \(e_7\times e_5=-e_2\) (so \(e_5\times e_7=e_2\)).

Now put \(f_1:=e_4+\mathrm i e_5\) and \(f_2:=e_6+\mathrm i e_7\).
Using complex-bilinearity of \(\star\) on \(\operatorname{Aff}(B^7)\) and \(a\star b=\langle a,b\rangle 1+\mathrm i(a\times b)\) on the orthonormal set \(\{e_4,e_5,e_6,e_7\}\), one computes
\begin{align*}
 f_1^*\star f_1&=(e_4-\mathrm i e_5)\star(e_4+\mathrm i e_5)=2\cdot 1-2(e_4\times e_5)=2\cdot 1-2e_1, \\
 f_2^*\star f_2&=(e_6-\mathrm i e_7)\star(e_6+\mathrm i e_7)=2\cdot 1-2(e_6\times e_7)=2\cdot 1+2e_1, \\
 f_1^*\star f_2&=(e_4-\mathrm i e_5)\star(e_6+\mathrm i e_7)=\mathrm i(e_4\times e_6+e_5\times e_7)-(e_4\times e_7-e_5\times e_6)=2\mathrm i e_2-2e_3,
\end{align*}
and \(f_2^*\star f_1=(f_1^*\star f_2)^*=-2\mathrm i e_2-2e_3\).
Applying \(\gamma^\#\) (\(\gamma^\#(1)=I_2\), \(\gamma^\#(e_j)=\sigma_j\) for \(j=1,2,3\)) gives \(\gamma^\#(f_1^*\star f_1)=2(I_2-\sigma_1)\), \(\gamma^\#(f_2^*\star f_2)=2(I_2+\sigma_1)\), and \(\gamma^\#(f_1^*\star f_2)=2\mathrm i\sigma_2-2\sigma_3=\bigl(\begin{smallmatrix}-2&2\\-2&2\end{smallmatrix}\bigr)\), producing the \(4\times 4\) matrix in (6) and direct verification of \(M_\gamma(f_1,f_2)(1,1,1,-1)^{\mathsf T}=-4(1,1,1,-1)^{\mathsf T}\).
Since \(\xi^*M_\gamma(f_1,f_2)\xi=-16<0\) for \(\xi:=(1,1,1,-1)^{\mathsf T}\), \(M_\gamma(f_1,f_2)\notin M_4(\mathbb C)_+\).
Combining this exclusion of \(d=7\) with [C2349 v1](Yin_C_A2349_v1.md#statement) (which restricts `(G1) + (G2)` on \(B^d\) to \(d\in\{0,1,3,7\}\)) and [C1281 v2, Theorem 1, Clause 1](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality) applied to \(\mathbb C\), \(\mathbb C^2\), and \(M_2(\mathbb C)\) (whose state spaces are affinely isomorphic to \(B^0\), \(B^1\), and \(B^3\)) completes the proof.
\(\square\)

## Current assessment

[Selected decision](#decision-reviewed-automatic-algebraicity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:33 |
| status | open |
| reason | Complete statement and self-contained proof of extreme-point contact, automatic complex-bilinearity and associativity from forward \(2\)-positivity `(2-Pos)`, redundancy of `(G3a)` under `(G1) + (G2) + (G3b)`, and universal failure of `(2-Pos)` on \(B^7\); awaiting isolated independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Theorem 1 (Clauses 1–3) and Proposition 1. |
| argument | [Argument](#argument) | Complete proofs of Theorem 1 and Proposition 1. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1, Definition 1, Proposition 2, Theorem 1 (Clause 1), and Theorem 2 (Clauses 1–2). |
| dependency | [C2349 v1](Yin_C_A2349_v1.md#decision-reviewed-balls-and-associativity) | Classification of `(G1) + (G2)` probe families on Euclidean balls \(B^d\) (\(d\in\{0,1,3,7\}\)), induced alternating cross product, forced oriented \(3\)-plane probes, and polarized product formula on \(B^7\). |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of closed subsets, attainment of extrema of continuous real functions on compact spaces, and Tychonoff product compactness (Theorems 26.2, 27.4, and 37.3). |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach separation of disjoint compact convex sets, Krein–Milman and Milman theorems, and vector-positivity characterization in \(M_2(\mathbb C)_+\) (Theorems IV.3.9, V.7.4, V.7.8, and VIII.3.8). |

### Decision reviewed-automatic-algebraicity

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:47 |
| status | proved |
| reason | Adopts the complete statement and argument of C2373 v1 following the isolated independent whole-claim review in R2342 v1, which verified extreme-point contact, non-circularity and degenerate cases of the \(4\times 4\) scalar-shift perturbation, automatic complex-bilinearity and associativity under `(2-Pos)`, redundancy of `(G3a)` under `(G1) + (G2) + (G3b)`, the universal \(-4\) eigenvalue obstruction on \(B^7\), and source completeness across all dependencies and literature records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Theorem 1 (Clauses 1–3) and Proposition 1. |
| argument | [Argument](#argument) | Complete proofs of Theorem 1 and Proposition 1. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1, Definition 1, Proposition 2, Theorem 1 (Clause 1), and Theorem 2 (Clauses 1–2). |
| dependency | [C2349 v1](Yin_C_A2349_v1.md#decision-reviewed-balls-and-associativity) | Classification of `(G1) + (G2)` probe families on Euclidean balls \(B^d\) (\(d\in\{0,1,3,7\}\)), induced alternating cross product, forced oriented \(3\)-plane probes, and polarized product formula on \(B^7\). |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of closed subsets, attainment of extrema of continuous real functions on compact spaces, and Tychonoff product compactness (Theorems 26.2, 27.4, and 37.3). |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach separation of disjoint compact convex sets, Krein–Milman and Milman theorems, and vector-positivity characterization in \(M_2(\mathbb C)_+\) (Theorems IV.3.9, V.7.4, V.7.8, and VIII.3.8). |
| review | [R2342 v1](../audits/reviews/Yin_R_A2342_v1.md#finding) | Isolated independent whole-claim review of C2373 v1 (at identical pre-adoption statement/argument Git blob `49d129de686c8629f22b7b59fd967dbe406b5328`) covering Theorem 1 (Clauses 1–3), Proposition 1, all Claim interfaces, and all literature support locators. |
