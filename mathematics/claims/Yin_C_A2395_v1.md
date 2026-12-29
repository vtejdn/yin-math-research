---
author: Yin
---

# Explicit pointwise Bloch-probe formulas for quadratic lower envelopes and products

In [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand), the quadratic lower envelope \(\mathcal Q_{\mathcal G}(f)\) on a Bloch-probed compact convex space \((K,\mathcal G)\) was defined extrinsically from above as the pointwise least element of the continuous affine majorant set \(\mathcal U_{\mathcal G}(f)\), and in [C2373 v1](Yin_C_A2373_v1.md#decision-reviewed-automatic-algebraicity) extreme-point contact \(\mathcal Q_{\mathcal G}(f)(e)=\max_{\gamma\in\mathcal G,\,\gamma(e_1 e_1^*)=e}\|\gamma^\#(f)e_1\|_2^2\) was established for \(e\in\partial_{\mathrm e}K\) and used to eliminate axiom `(G3a)` under forward \(2\)-positivity `(2-Pos)`.
Here we prove that the explicit pointwise fiber supremum \(F_{\mathcal G}(f)(x):=\sup_{\gamma\in\mathcal G,\,\gamma(e_1 e_1^*)=x}\|\gamma^\#(f)e_1\|_2^2\) admits equivalent matrix-free scalar-difference and rotation-invariant formulations at every point \(x\in K\), automatically satisfies \(\sup_{x\in K}F_{\mathcal G}(f)(x)=\|f\|_{\mathcal G}^2\) together with scaling and unit-shift covariance whenever \(\mathcal G\) contains the constant probes and is invariant under Bloch-ball unitary conjugation, and under `(G1)` alone is an attained, upper semicontinuous, concave function on \(K\) satisfying \(F_{\mathcal G}(f)(x)=\inf_{h\in\mathcal U_{\mathcal G}(f)}h(x)\) everywhere on \(K\).
Consequently, axiom `(G2)` is equivalent to \(F_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\) for all \(f\in\operatorname{Aff}(K)\), `(G1) + (G2)` yields the exact pointwise formula \(\mathcal Q_{\mathcal G}(f)=F_{\mathcal G}(f)\) at every point of \(K\) (pure or mixed), and under `(G1) + (G2) + (G3a)`—and a fortiori under `(G1) + (G2) + (2-Pos)` and on \((S(\mathcal A),\mathcal G(\mathcal A))\) for every unital \(C^*\)-algebra \(\mathcal A\)—any probe maximizing \(F_{\mathcal G}(g)(x)\) computes the polarized product \((f\star g)(x)\) directly at \(x\) without four-term polarization.

## Statement

Throughout, let \(K\subseteq E\) be a compact convex space (a non-empty compact convex subset of a real locally convex Hausdorff topological vector space \(E\) equipped with the subspace topology), and use the Bloch ball \(B^3:=\{\rho\in M_2(\mathbb C)_+\mid\operatorname{Tr}_2(\rho)=1\}\), standard orthonormal basis \(\{e_1,e_2\}\) of \(\mathbb C^2\), Pauli matrices \(\sigma_1,\sigma_2,\sigma_3\), distinguished states \(\rho_0=\frac{1}{2}I_2\) and \(\rho_k^\pm=\frac{1}{2}(I_2\pm\sigma_k)\) (\(k\in\{1,2,3\}\), noting that \(\rho_3^+=e_1 e_1^*\)), constant probes \(\gamma_x(\rho):=x\), matrix pullbacks \(\gamma^\#(f)\in M_2(\mathbb C)\), \(M_2\)-convex combinations \(\mathcal C_{(W_1,\dots,W_r)}(\gamma_1,\dots,\gamma_r)\), probe quantity \(\|f\|_{\mathcal G}:=\sup_{\gamma\in\mathcal G}\|\gamma^\#(f)\|\), majorant sets \(\mathcal U_{\mathcal G}(f):=\{h\in\operatorname{Aff}_{\mathbb R}(K)\mid\gamma^\#(h)\ge\gamma^\#(f)^*\gamma^\#(f)\text{ in }M_2(\mathbb C)\text{ for all }\gamma\in\mathcal G\}\), quadratic lower envelope \(\mathcal Q_{\mathcal G}(f)\), polarized product \(f\star g\), and axioms `(G1)`, `(G2)`, `(G3a)`, and `(G3b)` of [C1281 v2, Lemma 1 and Definition 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes), together with forward \(2\)-positivity `(2-Pos)` of [C2373 v1](Yin_C_A2373_v1.md#statement).

Write \(U(2):=\{U\in M_2(\mathbb C)\mid U^*U=I_2\}\).
For any \(\gamma\in\operatorname{Aff}(B^3,K)\) and \(U\in U(2)\), define \(\gamma_U\colon B^3\rightarrow K\) by \(\gamma_U(\rho):=\gamma(U\rho U^*)\) (\(\rho\in B^3\)).
Say that a subset \(\mathcal G\subseteq\operatorname{Aff}(B^3,K)\) is **unitarily invariant** if \(\gamma_U\in\mathcal G\) for all \(\gamma\in\mathcal G\) and all \(U\in U(2)\).
Whenever \(\mathcal G\subseteq\operatorname{Aff}(B^3,K)\) contains \(\{\gamma_x\mid x\in K\}\), define for each \(f\in\operatorname{Aff}(K)\) the bounded function \(F_{\mathcal G}(f)\colon K\rightarrow[0,\infty)\) by
\[
 F_{\mathcal G}(f)(x):=\sup_{\substack{\gamma\in\mathcal G\\\gamma(e_1 e_1^*)=x}}\bigl\|\gamma^\#(f)e_1\bigr\|_2^2
 \qquad(x\in K),                                                              \tag{1}
\]
and define the polarized operation \(\star_{\mathcal G}\colon\operatorname{Aff}(K)\times\operatorname{Aff}(K)\rightarrow\mathbb C^K\) pointwise on \(K\) by
\[
 \bigl(f\star_{\mathcal G}g\bigr)(x):=\frac{1}{4}\sum_{k=0}^3\mathrm i^k\,F_{\mathcal G}\bigl(g+\mathrm i^k f^*\bigr)(x)
 \qquad\bigl(f,g\in\operatorname{Aff}(K),\ x\in K\bigr).                      \tag{2}
\]

**Theorem 1 (Explicit pointwise Bloch-probe formulas, concavity under `(G1)`, and single-probe products).**
Let \(K\subseteq E\) be a compact convex space and let \(\mathcal G\subseteq\operatorname{Aff}(B^3,K)\).
1. *(Pointwise representations, norm supremum, and covariance under unitary invariance).*
   Assume that \(\mathcal G\) contains \(\{\gamma_x\mid x\in K\}\) and is unitarily invariant.
   - `(a)` For every \(\gamma\in\operatorname{Aff}(B^3,K)\) and every \(U\in U(2)\), one has \(\gamma_U\in\operatorname{Aff}(B^3,K)\) and \(\gamma_U^\#(f)=U^*\gamma^\#(f)U\) for all \(f\in\operatorname{Aff}(K)\).
     For every \(f\in\operatorname{Aff}(K)\) and every \(x\in K\),
     \begin{align}
      F_{\mathcal G}(f)(x)
      &=|f(x)|^2+\sup_{\substack{\gamma\in\mathcal G\\\gamma(e_1 e_1^*)=x}}\bigl|e_2^*\gamma^\#(f)e_1\bigr|^2 \notag \\
      &=|f(x)|^2+\sup_{\substack{\gamma\in\mathcal G\\\gamma(\rho_3^+)=x}}\left|\frac{f(\gamma(\rho_1^+))-f(\gamma(\rho_1^-))}{2}+\mathrm i\,\frac{f(\gamma(\rho_2^+))-f(\gamma(\rho_2^-))}{2}\right|^2 \notag \\
      &=\sup_{\substack{\gamma\in\mathcal G,\ u\in\mathbb C^2\\\|u\|_2=1,\ \gamma(uu^*)=x}}\bigl\|\gamma^\#(f)u\bigr\|_2^2, \tag{3}
     \end{align}
     and when \(h\in\operatorname{Aff}_{\mathbb R}(K)\),
     \[
      F_{\mathcal G}(h)(x)=h(x)^2+\sup_{\substack{\gamma\in\mathcal G\\\gamma(\rho_3^+)=x}}\left(\frac{h(\gamma(\rho_1^+))-h(\gamma(\rho_1^-))}{2}\right)^2. \tag{4}
     \]
   - `(b)` For all \(f,g\in\operatorname{Aff}(K)\) and \(\lambda\in\mathbb C\), one has \(\|f\|_\infty\le\|f\|_{\mathcal G}\le 2\|f\|_\infty\), \(|f(x)|^2\le F_{\mathcal G}(f)(x)\le\|f\|_{\mathcal G}^2\) (\(x\in K\)),
     \[
      \sup_{x\in K}F_{\mathcal G}(f)(x)=\|f\|_{\mathcal G}^2,\qquad
      F_{\mathcal G}(\lambda f)=|\lambda|^2 F_{\mathcal G}(f),\qquad
      F_{\mathcal G}(g+\lambda 1)=F_{\mathcal G}(g)+\bar\lambda g+\lambda g^*+|\lambda|^2 1, \tag{5}
     \]
     \[
      f^*\star_{\mathcal G}f=F_{\mathcal G}(f),\qquad
      1\star_{\mathcal G}f=f=f\star_{\mathcal G}1,\qquad
      \overline{(f\star_{\mathcal G}g)(x)}=\bigl(g^*\star_{\mathcal G}f^*\bigr)(x)\quad(x\in K), \tag{6}
     \]
     and
     \[
      \mathcal U_{\mathcal G}(f)=\bigl\{h\in\operatorname{Aff}_{\mathbb R}(K)\;\big|\;h(x)\ge F_{\mathcal G}(f)(x)\text{ for all }x\in K\bigr\}. \tag{7}
     \]
     In particular, if \(F_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\) for a given \(f\in\operatorname{Aff}(K)\), then \(\mathcal U_{\mathcal G}(f)\) possesses a pointwise least element \(\mathcal Q_{\mathcal G}(f)\) equal to \(F_{\mathcal G}(f)\), and \(F_{\mathcal G}(f)(x)=\sup_{\gamma\in\mathcal G,\,\rho\in B^3,\,\gamma(\rho)=x}\operatorname{Tr}_2(\rho\,\gamma^\#(f)^*\gamma^\#(f))\) for every \(x\in K\).
2. *(Attainment, concavity, and equivalence of `(G2)` with affinity under `(G1)`).*
   Assume that \((K,\mathcal G)\) satisfies `(G1)`.
   Then \(\mathcal G\) contains \(\{\gamma_x\mid x\in K\}\) and is unitarily invariant, and for every \(f\in\operatorname{Aff}(K)\):
   - `(a)` Every supremum in (1), (3), and (4) is attained as a maximum, and for every \(x\in K\),
     \[
      F_{\mathcal G}(f)(x)=\max_{\substack{\gamma\in\mathcal G,\ \rho\in B^3\\\gamma(\rho)=x}}\operatorname{Tr}_2\bigl(\rho\,\gamma^\#(f)^*\gamma^\#(f)\bigr). \tag{8}
     \]
   - `(b)` The function \(F_{\mathcal G}(f)\colon K\rightarrow[0,\|f\|_{\mathcal G}^2]\) is upper semicontinuous and concave on \(K\), and satisfies
     \[
      F_{\mathcal G}(f)(x)=\inf\bigl\{h(x)\;\big|\;h\in\mathcal U_{\mathcal G}(f)\bigr\}
      \qquad(x\in K).                                                         \tag{9}
     \]
   - `(c)` The space \((K,\mathcal G)\) satisfies `(G2)` if and only if \(F_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\) for every \(f\in\operatorname{Aff}(K)\) (equivalently, \(F_{\mathcal G}(f)\) is convex and lower semicontinuous on \(K\) for every \(f\in\operatorname{Aff}(K)\)); whenever `(G1)` and `(G2)` hold, \(\mathcal Q_{\mathcal G}(f)=F_{\mathcal G}(f)\) and \(f\star g=f\star_{\mathcal G}g\) hold pointwise on all of \(K\).
3. *(Single-probe product formula at arbitrary points and explicit realization on \(C^*\)-state spaces).*
   - `(a)` Assume that \((K,\mathcal G)\) satisfies `(G1)`, `(G2)`, and `(G3a)`.
     Then for every \(x\in K\), every \(g\in\operatorname{Aff}(K)\), and every \(\gamma\in\mathcal G\) satisfying \(\gamma(e_1 e_1^*)=x\) and \(\|\gamma^\#(g)e_1\|_2^2=\mathcal Q_{\mathcal G}(g)(x)\), one has
     \[
      (f\star g)(x)
      =e_1^*\gamma^\#(f)\,\gamma^\#(g)e_1
      =f(x)\,g(x)+\bigl(e_1^*\gamma^\#(f)e_2\bigr)\bigl(e_2^*\gamma^\#(g)e_1\bigr)
      \qquad\bigl(f\in\operatorname{Aff}(K)\bigr).                            \tag{10}
     \]
     If \((K,\mathcal G)\) satisfies `(G1)`, `(G2)`, and `(2-Pos)`, then `(G3a)` holds automatically and every such maximizer \(\gamma\in\mathcal G\) satisfies the stronger vector identity \(\gamma^\#(f\star g)e_1=\gamma^\#(f)\,\gamma^\#(g)e_1\) (and hence (10)) for all \(f\in\operatorname{Aff}(K)\).
   - `(b)` Let \(\mathcal A\) be a unital \(C^*\)-algebra, with canonical Bloch-probed state space \((S(\mathcal A),\mathcal G(\mathcal A))\) and isometric \(*\)-isomorphism \(\Gamma\colon\mathcal A\rightarrow(\operatorname{Aff}(S(\mathcal A)),+,\star,*,\|\cdot\|_{\mathcal G(\mathcal A)})\) of [C1281 v2, Theorem 1](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality).
     Then for every \(a\in\mathcal A\) with \(f:=\Gamma(a)\) and every state \(\varphi\in S(\mathcal A)\), \(\mathcal Q_{\mathcal G(\mathcal A)}(f)(\varphi)=F_{\mathcal G(\mathcal A)}(f)(\varphi)=\varphi(a^*a)\) is attained by a probe \(\gamma\in\mathcal G(\mathcal A)\) with \(\gamma(e_1 e_1^*)=\varphi\) and \(e_2^*\gamma^\#(f)e_1=(\varphi(a^*a)-|\varphi(a)|^2)^{1/2}\), and (10) holds at \(\varphi\).
     Furthermore, \(\mathcal A\) is commutative if and only if \(\mathcal Q_{\mathcal G(\mathcal A)}(f)(\psi)=|f(\psi)|^2\) for all \(f\in\operatorname{Aff}(S(\mathcal A))\) and all \(\psi\in\partial_{\mathrm e}S(\mathcal A)\) (equivalently, \(e_2^*\gamma^\#(f)e_1=0\) whenever \(f\in\operatorname{Aff}(S(\mathcal A))\) and \(\gamma\in\mathcal G(\mathcal A)\) satisfies \(\gamma(e_1 e_1^*)\in\partial_{\mathrm e}S(\mathcal A)\)).

## Argument

### Proof of Theorem 1, Clause 1

1. *Unitary conjugation and the four pointwise formulas (3)–(4).*
   Let \(U\in U(2)\).
   For every \(\rho=D^*D\in B^3\) (\(D\in M_2(\mathbb C)\), \(\operatorname{Tr}_2(\rho)=1\)), one has \(U\rho U^*=(DU^*)^*(DU^*)\in M_2(\mathbb C)_+\) and \(\operatorname{Tr}_2(U\rho U^*)=\sum_{i,j=1}^2(U\rho)_{ij}\overline{U_{ij}}=\operatorname{Tr}_2(\rho U^*U)=\operatorname{Tr}_2(\rho)=1\), so \(\theta_U(\rho):=U\rho U^*\) maps \(B^3\) into \(B^3\).
   Because \(\rho\mapsto U\rho U^*\) is real-linear and operator-norm continuous on \(M_2(\mathbb C)_{\mathrm{sa}}\), \(\theta_U\colon B^3\rightarrow B^3\) is continuous and affine; hence for every \(\gamma\in\operatorname{Aff}(B^3,K)\) the composite \(\gamma_U=\gamma\circ\theta_U\) belongs to \(\operatorname{Aff}(B^3,K)\).
   For every \(f\in\operatorname{Aff}(K)\) and \(\rho\in B^3\), [C1281 v2, Lemma 1, Clause 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes) gives
   \[
    f\bigl(\gamma_U(\rho)\bigr)
    =f\bigl(\gamma(U\rho U^*)\bigr)
    =\operatorname{Tr}_2\bigl(U\rho U^*\gamma^\#(f)\bigr)
    =\operatorname{Tr}_2\bigl(\rho\,U^*\gamma^\#(f)U\bigr),
   \]
   whence uniqueness in [C1281 v2, Lemma 1, Clause 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes) yields \(\gamma_U^\#(f)=U^*\gamma^\#(f)U\).

   Now assume that \(\mathcal G\) contains \(\{\gamma_x\mid x\in K\}\) and is unitarily invariant, and fix \(x\in K\).
   Notice first that \(\mathcal G_x:=\{\gamma\in\mathcal G\mid\gamma(e_1 e_1^*)=x\}\) is non-empty because \(\gamma_x\in\mathcal G_x\).
   For every \(M=\bigl(\begin{smallmatrix}a&b\\\bar b&d\end{smallmatrix}\bigr)\in M_2(\mathbb C)_{\mathrm{sa}}\), put \(r:=((a-d)^2+4|b|^2)^{1/2}\ge 0\) and \(\mu_\pm:=\frac{1}{2}(a+d\pm r)\in\mathbb R\).
   If \(b=0\), then \(M=\operatorname{diag}(a,d)\) satisfies \(M=\mu_+ u_+ u_+^*+\mu_- u_- u_-^*\) for the orthonormal basis \(\{u_+,u_-\}=\{e_1,e_2\}\) (ordered so that \(\mu_+\ge\mu_-\)).
   If \(b\ne 0\), then \((\mu_+-a)(\mu_+-d)=\frac{1}{4}(r^2-(a-d)^2)=|b|^2>0\), and setting \(u_+:=(|b|^2+(\mu_+-a)^2)^{-1/2}\binom{b}{\mu_+-a}\) and \(u_-:=(|b|^2+(\mu_+-a)^2)^{-1/2}\binom{a-\mu_+}{\bar b}\) produces an orthonormal basis \(\{u_+,u_-\}\) of \(\mathbb C^2\) satisfying \(Mu_\pm=\mu_\pm u_\pm\) and \(M=\mu_+ u_+ u_+^*+\mu_- u_- u_-^*\).
   In both cases, for every \(v=\alpha_+ u_++\alpha_- u_-\in\mathbb C^2\) with \(\|v\|_2=1\) (\(|\alpha_+|^2+|\alpha_-|^2=1\)), one has \(\|Mv\|_2^2=|\alpha_+|^2\mu_+^2+|\alpha_-|^2\mu_-^2\le\max(|\mu_+|,|\mu_-|)^2=\max(|u_+^*Mu_+|,|u_-^*Mu_-|)^2\), so \(\|M\|=\max_{\|u\|_2=1}|u^*Mu|\).
   Applying this to \(M=\gamma^\#(h)\in M_2(\mathbb C)_{\mathrm{sa}}\) for \(h\in\operatorname{Aff}_{\mathbb R}(K)\) and \(\gamma\in\mathcal G\) (noting that \(uu^*\in B^3\) and \(u^*\gamma^\#(h)u=\operatorname{Tr}_2(uu^*\gamma^\#(h))=h(\gamma(uu^*))\) whenever \(\|u\|_2=1\)) gives \(\|\gamma^\#(h)\|\le\|h\|_\infty\), while splitting any \(f\in\operatorname{Aff}(K)\) into \(f=h_1+\mathrm i h_2\) with \(h_1:=\frac{1}{2}(f+f^*)\in\operatorname{Aff}_{\mathbb R}(K)\) and \(h_2:=\frac{1}{2\mathrm i}(f-f^*)\in\operatorname{Aff}_{\mathbb R}(K)\) gives \(\|\gamma^\#(f)\|\le\|\gamma^\#(h_1)\|+\|\gamma^\#(h_2)\|\le 2\|f\|_\infty\).
   Evaluating at \(\gamma_x\in\mathcal G\) (\(x\in K\)) gives \(\sup_{x\in K}\|\gamma_x^\#(f)\|=\|f\|_\infty\), so \(\|f\|_\infty\le\|f\|_{\mathcal G}\le 2\|f\|_\infty<\infty\).

   Next, let \(f\in\operatorname{Aff}(K)\), \(x\in K\), and \(\gamma\in\mathcal G_x\).
   Since \(e_1 e_1^*=\frac{1}{2}(I_2+\sigma_3)=\rho_3^+\in B^3\), one has \(e_1^*\gamma^\#(f)e_1=\operatorname{Tr}_2(e_1 e_1^*\gamma^\#(f))=f(\gamma(e_1 e_1^*))=f(x)\), so \(\gamma^\#(f)e_1=\binom{f(x)}{e_2^*\gamma^\#(f)e_1}\) and
   \[
    \bigl\|\gamma^\#(f)e_1\bigr\|_2^2=|f(x)|^2+\bigl|e_2^*\gamma^\#(f)e_1\bigr|^2,
   \]
   giving the first equality in (3).
   By formula (6) of [C1281 v2, Lemma 1, Clause 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes),
   \[
    \gamma^\#(f)=c_0 I_2+c_1\sigma_1+c_2\sigma_2+c_3\sigma_3
    =\begin{pmatrix}c_0+c_3&c_1-\mathrm i c_2\\c_1+\mathrm i c_2&c_0-c_3\end{pmatrix},
   \]
   where \(c_0:=f(\gamma(\rho_0))\) and \(c_k:=\frac{1}{2}(f(\gamma(\rho_k^+))-f(\gamma(\rho_k^-)))\) (\(k\in\{1,2,3\}\)).
   Thus \(e_2^*\gamma^\#(f)e_1=c_1+\mathrm i c_2=\frac{1}{2}(f(\gamma(\rho_1^+))-f(\gamma(\rho_1^-)))+\frac{\mathrm i}{2}(f(\gamma(\rho_2^+))-f(\gamma(\rho_2^-)))\), establishing the second equality in (3).
   For the third equality in (3), taking \(u=e_1\) gives \(F_{\mathcal G}(f)(x)\le\sup_{\gamma\in\mathcal G,\,\|u\|_2=1,\,\gamma(uu^*)=x}\|\gamma^\#(f)u\|_2^2\).
   Conversely, for any \(\gamma\in\mathcal G\) and any unit vector \(u=\binom{u_1}{u_2}\in\mathbb C^2\) (\(|u_1|^2+|u_2|^2=1\)) satisfying \(\gamma(uu^*)=x\), the matrix \(U:=\bigl(\begin{smallmatrix}u_1&-\bar u_2\\u_2&\bar u_1\end{smallmatrix}\bigr)\in U(2)\) satisfies \(Ue_1=u\), so \(\gamma_U\in\mathcal G\) satisfies \(\gamma_U(e_1 e_1^*)=\gamma(Ue_1 e_1^*U^*)=\gamma(uu^*)=x\) and
   \[
    \bigl\|\gamma^\#(f)u\bigr\|_2^2=\bigl\|U^*\gamma^\#(f)Ue_1\bigr\|_2^2=\bigl\|\gamma_U^\#(f)e_1\bigr\|_2^2\le F_{\mathcal G}(f)(x),
   \]
   proving all three equalities in (3).

   Suppose now that \(h\in\operatorname{Aff}_{\mathbb R}(K)\).
   For every \(\gamma\in\mathcal G_x\), the coefficients \(c_1(\gamma):=\frac{1}{2}(h(\gamma(\rho_1^+))-h(\gamma(\rho_1^-)))\) and \(c_2(\gamma):=\frac{1}{2}(h(\gamma(\rho_2^+))-h(\gamma(\rho_2^-)))\) are real, so \(c_1(\gamma)^2\le c_1(\gamma)^2+c_2(\gamma)^2=|e_2^*\gamma^\#(h)e_1|^2\).
   Conversely, put \(s:=(c_1(\gamma)^2+c_2(\gamma)^2)^{1/2}\ge 0\), choose \(\omega\in\mathbb C\) with \(|\omega|=1\) and \(\bar\omega(c_1(\gamma)+\mathrm i c_2(\gamma))=s\) (setting \(\omega:=1\) if \(s=0\) and \(\omega:=s^{-1}(c_1(\gamma)+\mathrm i c_2(\gamma))\) if \(s>0\)), and put \(U:=\operatorname{diag}(1,\omega)\in U(2)\).
   Then \(U\rho_3^+U^*=\rho_3^+\), so \(\gamma_U\in\mathcal G_x\), and its real Pauli coefficients \(c_1(\gamma_U),c_2(\gamma_U)\in\mathbb R\) satisfy \(c_1(\gamma_U)+\mathrm i c_2(\gamma_U)=e_2^*\gamma_U^\#(h)e_1=e_2^*U^*\gamma^\#(h)Ue_1=\bar\omega(c_1(\gamma)+\mathrm i c_2(\gamma))=s\in[0,\infty)\), forcing \(c_2(\gamma_U)=0\) and \(c_1(\gamma_U)^2=s^2=c_1(\gamma)^2+c_2(\gamma)^2\).
   Taking the supremum over \(\gamma\in\mathcal G_x\) proves (4).

2. *Bounds, norm identity, covariance, polarization, and majorant set (5)–(7).*
   Testing \(\gamma_x\in\mathcal G_x\) in (1) gives \(F_{\mathcal G}(f)(x)\ge\|\gamma_x^\#(f)e_1\|_2^2=|f(x)|^2\), while \(\|\gamma^\#(f)e_1\|_2^2\le\|\gamma^\#(f)\|^2\le\|f\|_{\mathcal G}^2\) for all \(\gamma\in\mathcal G_x\) gives \(F_{\mathcal G}(f)(x)\le\|f\|_{\mathcal G}^2\).
   Partitioning the set \(\{(\gamma,u)\in\mathcal G\times\mathbb C^2\mid\|u\|_2=1\}\) according to the value \(x:=\gamma(uu^*)\in K\) and applying the third line of (3) yields
   \[
    \sup_{x\in K}F_{\mathcal G}(f)(x)
    =\sup_{x\in K}\ \sup_{\substack{\gamma\in\mathcal G,\ \|u\|_2=1\\\gamma(uu^*)=x}}\bigl\|\gamma^\#(f)u\bigr\|_2^2
    =\sup_{\gamma\in\mathcal G}\ \sup_{\|u\|_2=1}\bigl\|\gamma^\#(f)u\bigr\|_2^2
    =\sup_{\gamma\in\mathcal G}\bigl\|\gamma^\#(f)\bigr\|^2
    =\|f\|_{\mathcal G}^2.
   \]
   For any \(\lambda\in\mathbb C\) and \(\gamma\in\mathcal G_x\), \(\|\gamma^\#(\lambda f)e_1\|_2^2=|\lambda|^2\|\gamma^\#(f)e_1\|_2^2\) gives \(F_{\mathcal G}(\lambda f)=|\lambda|^2 F_{\mathcal G}(f)\).
   Similarly, for any \(g\in\operatorname{Aff}(K)\), \(\lambda\in\mathbb C\), \(x\in K\), and \(\gamma\in\mathcal G_x\), linearity of \(\gamma^\#\) and \(\gamma^\#(1)=I_2\) give \(\gamma^\#(g+\lambda 1)e_1=\binom{g(x)+\lambda}{e_2^*\gamma^\#(g)e_1}\), whence
   \[
    \bigl\|\gamma^\#(g+\lambda 1)e_1\bigr\|_2^2
    =|g(x)+\lambda|^2+\bigl|e_2^*\gamma^\#(g)e_1\bigr|^2
    =\bigl\|\gamma^\#(g)e_1\bigr\|_2^2+\bar\lambda g(x)+\lambda\overline{g(x)}+|\lambda|^2.
   \]
   Taking the supremum over \(\gamma\in\mathcal G_x\) yields \(F_{\mathcal G}(g+\lambda 1)=F_{\mathcal G}(g)+\bar\lambda g+\lambda g^*+|\lambda|^2 1\), completing (5).

   Inserting the two covariance formulas of (5) into (2) gives
   \[
    (f^*\star_{\mathcal G}f)(x)=\frac{1}{4}\sum_{k=0}^3\mathrm i^k|1+\mathrm i^k|^2 F_{\mathcal G}(f)(x)=F_{\mathcal G}(f)(x)
   \]
   and
   \[
    (1\star_{\mathcal G}f)(x)=\frac{1}{4}\sum_{k=0}^3\mathrm i^k\bigl(F_{\mathcal G}(f)(x)+\mathrm i^{-k}f(x)+\mathrm i^k\overline{f(x)}+1\bigr)=f(x).
   \]
   Because \(F_{\mathcal G}\) is real-valued and \(|\mathrm i^{-k}|=1\), (5) gives \(F_{\mathcal G}(g+\mathrm i^k f^*)=F_{\mathcal G}(\mathrm i^{-k}(g+\mathrm i^k f^*))=F_{\mathcal G}(f^*+\mathrm i^{-k}g)\), so taking complex conjugates in (2) and re-indexing \(m\equiv -k\pmod 4\) gives \(\overline{(f\star_{\mathcal G}g)(x)}=(g^*\star_{\mathcal G}f^*)(x)\), and taking \(g=1\) gives \(f\star_{\mathcal G}1=\overline{1\star_{\mathcal G}f^*}=f\), proving (6).

   To prove (7), let \(h\in\operatorname{Aff}_{\mathbb R}(K)\).
   If \(h\in\mathcal U_{\mathcal G}(f)\), then for every \(x\in K\) and \(\gamma\in\mathcal G_x\), positivity of \(\gamma^\#(h)-\gamma^\#(f)^*\gamma^\#(f)\in M_2(\mathbb C)_+\) tested on \(e_1\) gives \(h(x)=e_1^*\gamma^\#(h)e_1\ge\|\gamma^\#(f)e_1\|_2^2\), so \(h(x)\ge F_{\mathcal G}(f)(x)\).
   Conversely, suppose \(h(x)\ge F_{\mathcal G}(f)(x)\) for all \(x\in K\).
   For every \(\gamma\in\mathcal G\) and every unit vector \(u\in\mathbb C^2\), putting \(x:=\gamma(uu^*)\in K\) and using the third line of (3) gives
   \[
    u^*\bigl(\gamma^\#(h)-\gamma^\#(f)^*\gamma^\#(f)\bigr)u
    =h(x)-\bigl\|\gamma^\#(f)u\bigr\|_2^2
    \ge F_{\mathcal G}(f)(x)-\bigl\|\gamma^\#(f)u\bigr\|_2^2
    \ge 0.
   \]
   By homogeneous scaling to all vectors in \(\mathbb C^2\), the Hermitian matrix \(\gamma^\#(h)-\gamma^\#(f)^*\gamma^\#(f)\in M_2(\mathbb C)_{\mathrm{sa}}\) belongs to \(M_2(\mathbb C)_+\) ([Con90](../audits/literature/Con90/readme.md#yin), Theorem VIII.3.8, printed p. 242), so \(h\in\mathcal U_{\mathcal G}(f)\), establishing (7).
   Consequently, whenever \(F_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\), (7) implies that \(F_{\mathcal G}(f)\in\mathcal U_{\mathcal G}(f)\) is the pointwise least element \(\mathcal Q_{\mathcal G}(f)\) of \(\mathcal U_{\mathcal G}(f)\).
   Moreover, whenever \(F_{\mathcal G}(f)\) is concave on \(K\) (in particular whenever \(F_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\)), decomposing any \(\rho\in B^3\) in an orthonormal eigenbasis \(\{u_+,u_-\}\) of \(\rho\in M_2(\mathbb C)_{\mathrm{sa}}\) as \(\rho=\mu_+ u_+ u_+^*+\mu_- u_- u_-^*\) (where \(\mu_\pm\ge 0\) since \(\mu_\pm=u_\pm^*\rho u_\pm=\|Du_\pm\|_2^2\ge 0\) for \(\rho=D^*D\), and \(\mu_++\mu_-=\operatorname{Tr}_2(\rho)=1\)) gives \(\gamma(\rho)=\mu_+\gamma(u_+ u_+^*)+\mu_-\gamma(u_- u_-^*)\) for every \(\gamma\in\mathcal G\); hence if \(\gamma(\rho)=x\),
   \begin{align*}
    \operatorname{Tr}_2\bigl(\rho\,\gamma^\#(f)^*\gamma^\#(f)\bigr)
    &=\mu_+\bigl\|\gamma^\#(f)u_+\bigr\|_2^2+\mu_-\bigl\|\gamma^\#(f)u_-\bigr\|_2^2 \\
    &\le\mu_+ F_{\mathcal G}(f)\bigl(\gamma(u_+ u_+^*)\bigr)+\mu_- F_{\mathcal G}(f)\bigl(\gamma(u_- u_-^*)\bigr)
    \le F_{\mathcal G}(f)(x),
   \end{align*}
   while taking \(\rho=e_1 e_1^*\) gives the reverse inequality, so \(F_{\mathcal G}(f)(x)=\sup_{\gamma\in\mathcal G,\,\rho\in B^3,\,\gamma(\rho)=x}\operatorname{Tr}_2(\rho\,\gamma^\#(f)^*\gamma^\#(f))\).

### Proof of Theorem 1, Clause 2

Assume `(G1)`.
For every \(\gamma\in\mathcal G\) and \(U\in U(2)\), \(U^*U=I_2\) implies \(t_1(\rho):=\operatorname{Tr}_2(U\rho U^*)=1\) for all \(\rho\in B^3\), so formula (8) of [C1281 v2, Lemma 1, Clause 2](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes) gives \(\mathcal C_{(U)}(\gamma)(\rho)=\gamma(U\rho U^*)=\gamma_U(\rho)\), whence \(\gamma_U\in\mathcal G\) by `(G1)`.
Thus \(\mathcal G\) contains \(\{\gamma_x\mid x\in K\}\) and is unitarily invariant, so all conclusions of Clause 1 apply.

1. *Attainment of maxima and concavity.*
   By [C1281 v2, Proposition 2, Clause 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes), \(\mathcal G\) is compact Hausdorff in the pointwise topology inherited from \(K^{B^3}\).
   For each \(x\in K\), the evaluation map \(\gamma\mapsto\gamma(e_1 e_1^*)\) from \(\mathcal G\) into the Hausdorff space \(K\) is continuous, so the fiber \(\mathcal G_x=\{\gamma\in\mathcal G\mid\gamma(e_1 e_1^*)=x\}\) is closed in \(\mathcal G\) and non-empty (\(\gamma_x\in\mathcal G_x\)), hence compact ([Mun00](../audits/literature/Mun00/readme.md#yin), Theorem 26.2, printed p. 165).
   By [C1281 v2, Lemma 1, Clause 1](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes), \(\gamma\mapsto\gamma^\#(f)\) is continuous from \(\mathcal G\) to \(M_2(\mathbb C)\), so \(\gamma\mapsto\|\gamma^\#(f)e_1\|_2^2\), \(\gamma\mapsto|e_2^*\gamma^\#(f)e_1|^2\), and (when \(h\in\operatorname{Aff}_{\mathbb R}(K)\)) \(\gamma\mapsto\bigl(\frac{1}{2}(h(\gamma(\rho_1^+))-h(\gamma(\rho_1^-)))\bigr)^2\) are continuous real-valued functions on \(\mathcal G_x\) and therefore attain their maxima on \(\mathcal G_x\) ([Mun00](../audits/literature/Mun00/readme.md#yin), Theorem 27.4, printed p. 174).
   In particular, a maximizer \(\gamma_0\in\mathcal G_x\) attains the pure-state supremum in the third line of (3) at \((\gamma_0,e_1)\).

   We next prove that \(F_{\mathcal G}(f)\) is concave on \(K\).
   Let \(x_1,x_2\in K\) and \(t\in[0,1]\), and put \(x:=t x_1+(1-t)x_2\in K\).
   If \(t\in\{0,1\}\), then \(F_{\mathcal G}(f)(x)=t F_{\mathcal G}(f)(x_1)+(1-t)F_{\mathcal G}(f)(x_2)\) holds trivially; assume now that \(t\in(0,1)\).
   Choose maximizers \(\gamma_1\in\mathcal G_{x_1}\) and \(\gamma_2\in\mathcal G_{x_2}\) so that \(\gamma_j^\#(f)e_1=\binom{f(x_j)}{z_j}\in\mathbb C^2\) satisfies \(F_{\mathcal G}(f)(x_j)=|f(x_j)|^2+|z_j|^2\) for \(j\in\{1,2\}\).
   Form the vector
   \[
    w:=\begin{pmatrix}\sqrt{t(1-t)}\bigl(f(x_1)-f(x_2)\bigr)\\\sqrt{t}\,z_1\\\sqrt{1-t}\,z_2\end{pmatrix}\in\mathbb C^3,
   \]
   and set \((\alpha,b_1,b_2)^{\mathsf T}:=\|w\|_2^{-1}w\in\mathbb C^3\) if \(\|w\|_2>0\), or \((\alpha,b_1,b_2)^{\mathsf T}:=(1,0,0)^{\mathsf T}\in\mathbb C^3\) if \(\|w\|_2=0\).
   In both cases \(|\alpha|^2+|b_1|^2+|b_2|^2=1\) and
   \[
    \bar\alpha\sqrt{t(1-t)}\bigl(f(x_1)-f(x_2)\bigr)+\bar b_1\sqrt{t}\,z_1+\bar b_2\sqrt{1-t}\,z_2=\|w\|_2.
   \]
   Define the two upper-triangular matrices
   \[
    W_1:=\begin{pmatrix}\sqrt{t}&\sqrt{1-t}\,\alpha\\0&b_1\end{pmatrix}\in M_2(\mathbb C),\qquad
    W_2:=\begin{pmatrix}\sqrt{1-t}&-\sqrt{t}\,\alpha\\0&b_2\end{pmatrix}\in M_2(\mathbb C).
   \]
   Direct multiplication gives
   \[
    W_1^*W_1+W_2^*W_2
    =\begin{pmatrix}
     t+(1-t) & \sqrt{t(1-t)}\,\alpha-\sqrt{t(1-t)}\,\alpha \\
     \sqrt{t(1-t)}\,\bar\alpha-\sqrt{t(1-t)}\,\bar\alpha & \bigl((1-t)+t\bigr)|\alpha|^2+|b_1|^2+|b_2|^2
    \end{pmatrix}=I_2,
   \]
   so \(\gamma:=\mathcal C_{(W_1,W_2)}(\gamma_1,\gamma_2)\in\mathcal G\) by `(G1)`.
   Because \(W_1 e_1=\sqrt{t}\,e_1\) and \(W_2 e_1=\sqrt{1-t}\,e_1\) with \(t,1-t>0\), one has \(t_1(e_1 e_1^*)=\operatorname{Tr}_2(W_1 e_1 e_1^*W_1^*)=t\) with \(t^{-1}W_1 e_1 e_1^*W_1^*=e_1 e_1^*\), and \(t_2(e_1 e_1^*)=1-t\) with \((1-t)^{-1}W_2 e_1 e_1^*W_2^*=e_1 e_1^*\); hence (8) of [C1281 v2, Lemma 1, Clause 2](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes) gives \(\gamma(e_1 e_1^*)=t\gamma_1(e_1 e_1^*)+(1-t)\gamma_2(e_1 e_1^*)=t x_1+(1-t)x_2=x\), so \(\gamma\in\mathcal G_x\).
   By (9) of [C1281 v2, Lemma 1, Clause 2](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes),
   \[
    \gamma^\#(f)e_1
    =\bigl(W_1^*\gamma_1^\#(f)W_1+W_2^*\gamma_2^\#(f)W_2\bigr)e_1
    =\sqrt{t}\,W_1^*\begin{pmatrix}f(x_1)\\z_1\end{pmatrix}+\sqrt{1-t}\,W_2^*\begin{pmatrix}f(x_2)\\z_2\end{pmatrix}
    =\begin{pmatrix}t f(x_1)+(1-t)f(x_2)\\\|w\|_2\end{pmatrix},
   \]
   and therefore
   \begin{align*}
    F_{\mathcal G}(f)(x)
    &\ge\bigl\|\gamma^\#(f)e_1\bigr\|_2^2
    =\bigl|t f(x_1)+(1-t)f(x_2)\bigr|^2+\|w\|_2^2 \\
    &=\bigl|t f(x_1)+(1-t)f(x_2)\bigr|^2+t(1-t)\bigl|f(x_1)-f(x_2)\bigr|^2+t|z_1|^2+(1-t)|z_2|^2 \\
    &=t\bigl(|f(x_1)|^2+|z_1|^2\bigr)+(1-t)\bigl(|f(x_2)|^2+|z_2|^2\bigr)
    =t F_{\mathcal G}(f)(x_1)+(1-t)F_{\mathcal G}(f)(x_2).
   \end{align*}
   This proves concavity of \(F_{\mathcal G}(f)\) on \(K\).
   Combining concavity of \(F_{\mathcal G}(f)\) with the final paragraph of the proof of Clause 1(b) and attainment at \((\gamma_0,e_1 e_1^*)\) for a maximizer \(\gamma_0\in\mathcal G_x\) yields (8), completing Clause 2(a).

2. *Upper semicontinuity, lower-envelope identity (9), and equivalence with `(G2)`.*
   Put \(M_0:=\|f\|_{\mathcal G}^2\ge 0\), so \(0\le F_{\mathcal G}(f)(x)\le M_0\) for all \(x\in K\).
   To verify upper semicontinuity of \(F_{\mathcal G}(f)\) on \(K\), let \(c\in\mathbb R\) and let \((x_\nu)\) be a net in \(\{x\in K\mid F_{\mathcal G}(f)(x)\ge c\}\) converging to \(x\in K\).
   Choose maximizers \(\gamma_\nu\in\mathcal G_{x_\nu}\) with \(\|\gamma_\nu^\#(f)e_1\|_2^2=F_{\mathcal G}(f)(x_\nu)\ge c\); by compactness of \(\mathcal G\), extract a convergent subnet \(\gamma_{\nu_\mu}\rightarrow\gamma\in\mathcal G\).
   Continuity of \(\gamma'\mapsto\gamma'(e_1 e_1^*)\in K\) into Hausdorff \(K\) gives \(\gamma(e_1 e_1^*)=\lim_\mu x_{\nu_\mu}=x\) (so \(\gamma\in\mathcal G_x\)), and continuity of \(\gamma'\mapsto\|\gamma'^\#(f)e_1\|_2^2\) gives \(F_{\mathcal G}(f)(x)\ge\|\gamma^\#(f)e_1\|_2^2=\lim_\mu\|\gamma_{\nu_\mu}^\#(f)e_1\|_2^2\ge c\).
   Thus \(\{x\in K\mid F_{\mathcal G}(f)(x)\ge c\}\) is closed in \(K\) for every \(c\in\mathbb R\), i.e., \(F_{\mathcal G}(f)\) is upper semicontinuous on \(K\).

   In the real locally convex Hausdorff product space \(E\times\mathbb R\), consider the truncated hypograph
   \[
    H_0:=\bigl\{(x,s)\in K\times[-1,M_0]\;\big|\;s\le F_{\mathcal G}(f)(x)\bigr\}.
   \]
   Since \(K\ne\varnothing\) and \(F_{\mathcal G}(f)\ge 0\), \(H_0\) is non-empty (containing \((x,F_{\mathcal G}(f)(x))\) for every \(x\in K\)), and concavity of \(F_{\mathcal G}(f)\) together with convexity of \(K\) and \([-1,M_0]\) makes \(H_0\) convex.
   Moreover, if a net \((x_\nu,s_\nu)\) in \(H_0\) converges in \(K\times[-1,M_0]\) to \((x,s)\), choosing \(\gamma_\nu\in\mathcal G_{x_\nu}\) with \(\|\gamma_\nu^\#(f)e_1\|_2^2=F_{\mathcal G}(f)(x_\nu)\ge s_\nu\) and passing to a convergent subnet \(\gamma_{\nu_\mu}\rightarrow\gamma\in\mathcal G\) yields \(\gamma\in\mathcal G_x\) and \(F_{\mathcal G}(f)(x)\ge\|\gamma^\#(f)e_1\|_2^2=\lim_\mu\|\gamma_{\nu_\mu}^\#(f)e_1\|_2^2\ge\lim_\mu s_{\nu_\mu}=s\), so \((x,s)\in H_0\).
   Thus \(H_0\) is a closed subset of the compact product space \(K\times[-1,M_0]\) ([Mun00](../audits/literature/Mun00/readme.md#yin), Theorem 37.3, printed p. 234), hence compact in \(E\times\mathbb R\) ([Mun00](../audits/literature/Mun00/readme.md#yin), Theorem 26.2, printed p. 165) and therefore closed in the Hausdorff space \(E\times\mathbb R\).

   Now fix any \(x_0\in K\) and any \(\varepsilon>0\).
   The singleton \(\{(x_0,F_{\mathcal G}(f)(x_0)+\varepsilon)\}\) is compact and convex in \(E\times\mathbb R\) and disjoint from the closed convex set \(H_0\).
   By strict Hahn–Banach separation ([Con90](../audits/literature/Con90/readme.md#yin), Theorem IV.3.9, printed p. 111), there exist a continuous real linear functional \(L\in(E\times\mathbb R)^*\) and \(\alpha\in\mathbb R\) such that \(L(x,s)<\alpha<L(x_0,F_{\mathcal G}(f)(x_0)+\varepsilon)\) for all \((x,s)\in H_0\).
   Setting \(\ell(y):=L(y,0)\) (\(y\in E\), so \(\ell\in E^*\)) and \(c:=L(0,1)\in\mathbb R\) writes \(L(x,s)=\ell(x)+cs\).
   Evaluating at \((x_0,F_{\mathcal G}(f)(x_0))\in H_0\) gives \(\ell(x_0)+c F_{\mathcal G}(f)(x_0)<\alpha<\ell(x_0)+c(F_{\mathcal G}(f)(x_0)+\varepsilon)\), whence \(c>0\).
   Defining \(h_\varepsilon(x):=c^{-1}(\alpha-\ell(x))\) (\(x\in K\)) produces \(h_\varepsilon\in\operatorname{Aff}_{\mathbb R}(K)\) satisfying \(h_\varepsilon(x)>F_{\mathcal G}(f)(x)\) for every \(x\in K\) (testing \((x,F_{\mathcal G}(f)(x))\in H_0\), so \(h_\varepsilon\in\mathcal U_{\mathcal G}(f)\) by (7)) and \(h_\varepsilon(x_0)<F_{\mathcal G}(f)(x_0)+\varepsilon\).
   Combined with \(h(x_0)\ge F_{\mathcal G}(f)(x_0)\) for all \(h\in\mathcal U_{\mathcal G}(f)\) from (7), this proves (9) and Clause 2(b).

   For Clause 2(c), if `(G2)` holds, then for every \(f\in\operatorname{Aff}(K)\) the pointwise least element \(\mathcal Q_{\mathcal G}(f)\in\mathcal U_{\mathcal G}(f)\subseteq\operatorname{Aff}_{\mathbb R}(K)\) satisfies \(\mathcal Q_{\mathcal G}(f)(x)=\inf_{h\in\mathcal U_{\mathcal G}(f)}h(x)=F_{\mathcal G}(f)(x)\) for every \(x\in K\) by (9), so \(F_{\mathcal G}(f)=\mathcal Q_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\) and \(f\star g=f\star_{\mathcal G}g\) by definition.
   Conversely, if \(F_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\) for every \(f\in\operatorname{Aff}(K)\), then Clause 1(b) shows that \(F_{\mathcal G}(f)\) is the pointwise least element \(\mathcal Q_{\mathcal G}(f)\) of \(\mathcal U_{\mathcal G}(f)\), so `(G2)` holds.
   Finally, because \(F_{\mathcal G}(f)\) is already concave and upper semicontinuous on \(K\) by Clause 2(b), \(F_{\mathcal G}(f)\) is affine and continuous on \(K\) if and only if \(F_{\mathcal G}(f)\) is convex and lower semicontinuous on \(K\).

### Proof of Theorem 1, Clause 3

1. *Single-probe product formula (10) and vector identity under `(2-Pos)`.*
   Assume first that \((K,\mathcal G)\) satisfies `(G1)`, `(G2)`, and `(G3a)`.
   Let \(x\in K\), \(g\in\operatorname{Aff}(K)\), and \(\gamma\in\mathcal G\) satisfy \(\gamma(e_1 e_1^*)=x\) and \(\|\gamma^\#(g)e_1\|_2^2=\mathcal Q_{\mathcal G}(g)(x)\), and write \(\Phi:=\gamma^\#\).
   Since \(e_1^*\Phi(g^*\star g)e_1=(g^*\star g)(x)=\mathcal Q_{\mathcal G}(g)(x)=\|\Phi(g)e_1\|_2^2\), the positive matrix \(D(w):=\Phi(w^*\star w)-\Phi(w)^*\Phi(w)\in M_2(\mathbb C)_+\) (from \(w^*\star w=\mathcal Q_{\mathcal G}(w)\in\mathcal U_{\mathcal G}(w)\) for every \(w\in\operatorname{Aff}(K)\)) satisfies \(e_1^*D(g)e_1=0\).
   By `(G3a)` and complex-linearity of \(\Phi\) with \(\Phi(u^*)=\Phi(u)^*\), for every \(c\in\operatorname{Aff}(K)\) and every \(t\in\mathbb C\),
   \[
    0\le e_1^*D(g+tc)e_1
    =2\operatorname{Re}\Bigl(t\,e_1^*\bigl(\Phi(g^*\star c)-\Phi(g)^*\Phi(c)\bigr)e_1\Bigr)+|t|^2 e_1^*D(c)e_1.
   \]
   Dividing by \(|t|>0\) along \(t=r\omega\) (\(r\downarrow 0\), \(|\omega|=1\)) forces \(e_1^*\Phi(g^*\star c)e_1=e_1^*\Phi(g)^*\Phi(c)e_1\).
   Since \(\gamma(e_1 e_1^*)=x\) gives \(e_1^*\Phi(g^*\star c)e_1=(g^*\star c)(x)\), substituting \(c=f^*\) (\(f\in\operatorname{Aff}(K)\)), taking complex conjugates via \((g^*\star f^*)^*=f\star g\) ([C1281 v2, Proposition 2, Clause 2](Yin_C_A1281_v2.md#bloch-probed-compact-convex-spaces-and-quadratic-lower-envelopes)), and expanding along the orthonormal basis \(\{e_1,e_2\}\) of \(\mathbb C^2\) (using \(e_1^*\Phi(f)e_1=f(x)\) and \(e_1^*\Phi(g)e_1=g(x)\)) yields
   \[
    (f\star g)(x)
    =e_1^*\Phi(f)\,\Phi(g)e_1
    =\bigl(e_1^*\Phi(f)e_1\bigr)\bigl(e_1^*\Phi(g)e_1\bigr)+\bigl(e_1^*\Phi(f)e_2\bigr)\bigl(e_2^*\Phi(g)e_1\bigr)
    =f(x)\,g(x)+\bigl(e_1^*\Phi(f)e_2\bigr)\bigl(e_2^*\Phi(g)e_1\bigr),
   \]
   proving (10).

   Now assume that \((K,\mathcal G)\) satisfies `(G1)`, `(G2)`, and `(2-Pos)`.
   By [C2373 v1, Theorem 1, Clause 2](Yin_C_A2373_v1.md#statement), `(G3a)` holds automatically, so \(\star\) is complex-bilinear and associative on \(\operatorname{Aff}(K)\) and the first coordinate identity \(e_1^*\Phi(g^*\star c)e_1=(\Phi(g)e_1)^*\Phi(c)e_1\) already holds for every \(c\in\operatorname{Aff}(K)\).
   Write \(-\Phi(g)e_1=\binom{v_1}{v_2}=v_1 e_1+v_2 e_2\in\mathbb C^2\), so \(\Phi(g)e_1+v_1 e_1+v_2 e_2=0\) and \(|v_1|^2+|v_2|^2=\|\Phi(g)e_1\|_2^2\).
   For any \(c\in\operatorname{Aff}(K)\) and any \(t\in\mathbb C\), apply `(2-Pos)` to \(g_1:=g+v_1 1\) and \(g_2:=tc+v_2 1\) and evaluate the \(4\times 4\) positive matrix \(M_\gamma(g_1,g_2)\in M_4(\mathbb C)_+\) on \(\xi:=\binom{e_1}{e_2}\in\mathbb C^4\).
   Using complex-bilinearity of \(\star\), \(1\star u=u=u\star 1\), \(\Phi(1)=I_2\), and \(e_1^*e_2=0\), one computes
   \begin{align*}
    e_1^*\Phi(g_1^*\star g_1)e_1 &= e_1^*\Phi(g^*\star g)e_1+2\operatorname{Re}\bigl(v_1 e_1^*\Phi(g)^*e_1\bigr)+|v_1|^2, \\
    2\operatorname{Re}\bigl(e_1^*\Phi(g_1^*\star g_2)e_2\bigr) &= 2\operatorname{Re}\bigl(v_2 e_1^*\Phi(g)^*e_2\bigr)+2\operatorname{Re}\Bigl(t\bigl(e_1^*\Phi(g^*\star c)e_2+\bar v_1 e_1^*\Phi(c)e_2\bigr)\Bigr), \\
    e_2^*\Phi(g_2^*\star g_2)e_2 &= |v_2|^2+2\operatorname{Re}\bigl(t\,\bar v_2 e_2^*\Phi(c)e_2\bigr)+|t|^2 e_2^*\Phi(c^*\star c)e_2.
   \end{align*}
   At \(t=0\), summing the three lines gives
   \[
    e_1^*\Phi(g^*\star g)e_1+2\operatorname{Re}\bigl(e_1^*\Phi(g)^*(v_1 e_1+v_2 e_2)\bigr)+|v_1|^2+|v_2|^2
    =\|\Phi(g)e_1\|_2^2-2\|\Phi(g)e_1\|_2^2+\|\Phi(g)e_1\|_2^2=0.
   \]
   Hence
   \[
    0\le\xi^*M_\gamma(g_1,g_2)\xi
    =2\operatorname{Re}\Bigl(t\bigl[e_1^*\Phi(g^*\star c)e_2-(\Phi(g)e_1)^*\Phi(c)e_2\bigr]\Bigr)+|t|^2 e_2^*\Phi(c^*\star c)e_2
   \]
   for all \(t\in\mathbb C\), which forces \(e_1^*\Phi(g^*\star c)e_2=(\Phi(g)e_1)^*\Phi(c)e_2\).
   Combining both coordinates in \(\mathbb C^2\) gives \(e_1^*\Phi(g^*\star c)=(\Phi(g)e_1)^*\Phi(c)\) for all \(c\in\operatorname{Aff}(K)\); taking matrix adjoints with \(c=f^*\) yields \(\Phi(f\star g)e_1=\Phi(f)\,\Phi(g)e_1\).

2. *Explicit attainment and extreme-boundary commutativity criterion on \((S(\mathcal A),\mathcal G(\mathcal A))\).*
   Let \(\mathcal A\) be a unital \(C^*\)-algebra.
   By [C1281 v2, Theorem 1, Clause 1](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality), \((S(\mathcal A),\mathcal G(\mathcal A))\) satisfies `(G1)`, `(G2)`, `(G3a)`, and `(G3b)` (in particular `(2-Pos)`), and \(\Gamma\colon\mathcal A\rightarrow\operatorname{Aff}(S(\mathcal A))\) is an isometric \(*\)-isomorphism satisfying \(\gamma_\Phi^\#(\Gamma(b))=\Phi(b)\) and \(\mathcal Q_{\mathcal G(\mathcal A)}(\Gamma(b))=\Gamma(b^*b)\) for all \(b\in\mathcal A\) and \(\Phi\in S_2(\mathcal A)\).
   Clause 2(c) therefore gives \(\mathcal Q_{\mathcal G(\mathcal A)}(f)=F_{\mathcal G(\mathcal A)}(f)\) on \(S(\mathcal A)\) for every \(f\in\operatorname{Aff}(S(\mathcal A))\).
   Fix \(a\in\mathcal A\), put \(f:=\Gamma(a)\), and fix \(\varphi\in S(\mathcal A)\).
   Set \(\alpha:=\varphi(a)\) and \(y_0:=a-\alpha 1\); since \(y_0^*y_0\in\mathcal A_+\) satisfies \(\varphi(y_0^*y_0)=\varphi(a^*a)-|\alpha|^2\ge 0\), put \(\beta:=(\varphi(a^*a)-|\alpha|^2)^{1/2}\ge 0\).
   If \(\beta=0\), the constant probe \(\gamma_\varphi\in\mathcal G(\mathcal A)\) satisfies \(\gamma_\varphi(e_1 e_1^*)=\varphi\) and \(e_2^*\gamma_\varphi^\#(f)e_1=0=\beta\).
   If \(\beta>0\), set \(x_1:=1\) and \(x_2:=\beta^{-1}y_0\), and define \(\Phi\colon\mathcal A\rightarrow M_2(\mathbb C)\) by \(\Phi(b):=(\varphi(x_i^*bx_j))_{i,j=1}^2\) (\(b\in\mathcal A\)).
   Then \(\Phi(1)=I_2\), and for every \(D=(d_{pq})_{p,q=1}^2\in M_2(\mathcal A)\) and \(\eta=(u_{1,1},u_{1,2},u_{2,1},u_{2,2})^{\mathsf T}\in\mathbb C^4\),
   \[
    \eta^*\Phi_2(D^*D)\eta
    =\sum_{r=1}^2\varphi\Biggl(\biggl(\sum_{q,j=1}^2 d_{rq}x_j u_{q,j}\biggr)^*\biggl(\sum_{q,j=1}^2 d_{rq}x_j u_{q,j}\biggr)\Biggr)\ge 0,
   \]
   so \(\Phi\in S_2(\mathcal A)\) and \(\gamma_\Phi\in\mathcal G(\mathcal A)\) satisfies \(\gamma_\Phi(e_1 e_1^*)(b)=e_1^*\Phi(b)e_1=\varphi(b)\) (\(b\in\mathcal A\), i.e. \(\gamma_\Phi(e_1 e_1^*)=\varphi\)) and \(e_2^*\gamma_\Phi^\#(f)e_1=e_2^*\Phi(a)e_1=\varphi(x_2^*a)=\beta\), attaining \(|\alpha|^2+\beta^2=\varphi(a^*a)=\mathcal Q_{\mathcal G(\mathcal A)}(f)(\varphi)\), whence Clause 3(a) yields (10) at \(\varphi\).

   Finally, if \(\mathcal A\) is commutative, [C1281 v2, Theorem 1, Clause 2](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality) shows that restriction \(f\mapsto f|_{\partial_{\mathrm e}S(\mathcal A)}\) is a \(*\)-isomorphism from \((\operatorname{Aff}(S(\mathcal A)),+,\star,*)\) onto \((C(\partial_{\mathrm e}S(\mathcal A)),+,\cdot,\overline{\,\cdot\,})\), so \(\mathcal Q_{\mathcal G(\mathcal A)}(f)(\psi)=(f^*\star f)(\psi)=|f(\psi)|^2\) for all \(f\in\operatorname{Aff}(S(\mathcal A))\) and \(\psi\in\partial_{\mathrm e}S(\mathcal A)\).
   Conversely, suppose \(\mathcal Q_{\mathcal G(\mathcal A)}(f)(\psi)=|f(\psi)|^2\) for all \(f\in\operatorname{Aff}(S(\mathcal A))\) and \(\psi\in\partial_{\mathrm e}S(\mathcal A)\) (which by the first line of (3) is equivalent to \(e_2^*\gamma^\#(f)e_1=0\) whenever \(\gamma\in\mathcal G(\mathcal A)\) satisfies \(\gamma(e_1 e_1^*)\in\partial_{\mathrm e}S(\mathcal A)\)).
   Then for all \(f,g\in\operatorname{Aff}(S(\mathcal A))\) and all \(\psi\in\partial_{\mathrm e}S(\mathcal A)\),
   \[
    (f\star g)(\psi)
    =\frac{1}{4}\sum_{k=0}^3\mathrm i^k\,\mathcal Q_{\mathcal G(\mathcal A)}\bigl(g+\mathrm i^k f^*\bigr)(\psi)
    =\frac{1}{4}\sum_{k=0}^3\mathrm i^k\bigl|g(\psi)+\mathrm i^k\overline{f(\psi)}\bigr|^2
    =f(\psi)\,g(\psi)
    =(g\star f)(\psi).
   \]
   Since \(f\star g-g\star f\in\operatorname{Aff}(S(\mathcal A))\) is continuous and affine on \(S(\mathcal A)\) and vanishes on \(\partial_{\mathrm e}S(\mathcal A)\), the Krein–Milman theorem ([Con90](../audits/literature/Con90/readme.md#yin), Theorem V.7.4, printed p. 142) implies \(f\star g=g\star f\) on \(S(\mathcal A)=\overline{\operatorname{co}}(\partial_{\mathrm e}S(\mathcal A))\), and [C1281 v2, Theorem 1, Clause 2](Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality) concludes that \(\mathcal A\) is commutative.
\(\square\)

## Current assessment

[Selected decision](#decision-reviewed-explicit-bloch-envelopes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:22 |
| status | open |
| reason | Complete statement and self-contained proof of the explicit pointwise Bloch-probe formulas for quadratic lower envelopes and products, concavity and lower-envelope duality under `(G1)`, affinity characterization of `(G2)`, single-probe product formula at arbitrary points, and explicit attainment and extreme-boundary commutativity criterion on \(C^*\)-state spaces; awaiting isolated independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Theorem 1 (Clauses 1–3). |
| argument | [Argument](#argument) | Complete proof of Theorem 1 (Clauses 1–3). |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1, Definition 1, Proposition 2, and Theorem 1. |
| dependency | [C2373 v1](Yin_C_A2373_v1.md#decision-reviewed-automatic-algebraicity) | Forward \(2\)-positivity `(2-Pos)` and Theorem 1, Clause 2 (automatic `(G3a)` under `(G1) + (G2) + (2-Pos)`). |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of closed subsets, attainment of extrema of continuous real functions on compact spaces, and Tychonoff product compactness (Theorems 26.2, 27.4, and 37.3). |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Strict Hahn–Banach separation of disjoint closed convex and compact convex sets, Krein–Milman theorem, and numerical-range positivity characterization in \(M_2(\mathbb C)_+\) (Theorems IV.3.9, V.7.4, and VIII.3.8). |

### Decision reviewed-explicit-bloch-envelopes

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:31 |
| status | proved |
| reason | Adopts the complete statement and argument of C2395 v1 following the isolated independent whole-claim review in R2365 v1, which verified all pointwise Bloch-probe formulas, norm and covariance identities, \(M_2\)-convex concavity and hypograph Hahn–Banach lower-envelope duality under `(G1)`, the affinity characterization of `(G2)`, the single-probe product and vector formulas, explicit attainment and extreme-boundary commutativity on \(C^*\)-state spaces, all degenerate cases, and source completeness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Theorem 1 (Clauses 1–3). |
| argument | [Argument](#argument) | Complete proof of Theorem 1 (Clauses 1–3). |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1, Definition 1, Proposition 2, and Theorem 1. |
| dependency | [C2373 v1](Yin_C_A2373_v1.md#decision-reviewed-automatic-algebraicity) | Forward \(2\)-positivity `(2-Pos)` and Theorem 1, Clause 2 (automatic `(G3a)` under `(G1) + (G2) + (2-Pos)`). |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of closed subsets, attainment of extrema of continuous real functions on compact spaces, and Tychonoff product compactness (Theorems 26.2, 27.4, and 37.3). |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Strict Hahn–Banach separation of disjoint closed convex and compact convex sets, Krein–Milman theorem, and numerical-range positivity characterization in \(M_2(\mathbb C)_+\) (Theorems IV.3.9, V.7.4, and VIII.3.8). |
| review | [R2365 v1](../audits/reviews/Yin_R_A2365_v1.md#finding) | Isolated independent whole-claim review of C2395 v1 (at identical pre-adoption statement/argument Git blob `10656ce9f4d2e138e0321c0e887866821e51f7ae`) covering Theorem 1 (Clauses 1–3), all Claim interfaces, and all literature support locators. |
