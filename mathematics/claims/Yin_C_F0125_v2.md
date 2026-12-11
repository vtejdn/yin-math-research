---
author: Yin
---

# Ordered matrix minimax for strictly Hilbert--Schmidt-positive covariance and arbitrary selfadjoint drift; exact obstruction outside that class

## Revision overview and proof-version status

Record kind: revised complete proof version of the adopted matrix positive-Hilbert--Schmidt minimax theorem and negative-direction obstruction in [Yin_C_F0125_v1](Yin_C_F0125_v1.md#matrix-positive-hs-minimax) (equations (22)--(29) and [Exact Obstruction to Deleting Hilbert--Schmidt Positivity](Yin_C_F0125_v1.md#negative-hs-minimax-obstruction)) with unchanged mathematical statement and hypotheses.
Date: 2026-12-11.
Goal: [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This version preserves the original doubled-Dyson proof (and the preceding unregistered historical coupled-diagonal draft) in [Yin_C_F0125_v1](Yin_C_F0125_v1.md) untouched as historical alternative support, and retains the reviewed `v1` decision in `Current assessment` until this candidate proof passes isolated independent review.
The proof-version transition is recorded in the [affine proof-simplification ledger](../ledger/Yin_L_F0079_v3.md).

Compared with [Yin_C_F0125_v1](Yin_C_F0125_v1.md), this version replaces the \(2m\times 2m\) auxiliary doubled circular Dyson construction (\(\mathcal G\), \(\Xi\), \(2n\) selfadjoint Kraus matrices, Hadamard unitary diagonalization and \(\mathbb D\)-congruence) in the proof of uniqueness of the regularized inner maximizer \(V_\varepsilon(U)\) by a direct row-column contraction on \(Q_1-Q_2\) inside \(M_m(\mathbb C)\), and justifies \(r(\eta\mathcal S_R)<1\) directly from the strict subinvariant positive vector \(V\) by elementary positive-map power decay.

## Statement

Let \((M,\tau)\) be a finite von Neumann algebra with faithful normal tracial state, and let \(s_1,\ldots,s_n\in M\) be freely independent standard semicircular elements.
Let
\[
 S:=a\otimes 1+\sum_{j=1}^n b_j\otimes s_j\in M_m(M),
\]
where \(a,b_1,\ldots,b_n\in M_m(\mathbb C)\) are arbitrary selfadjoint matrices (not assumed to commute), and write \(\varphi:=\operatorname{tr}_m\otimes\tau\) with \(\operatorname{tr}_m:=\operatorname{Tr}/m\) and \(E:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau\); all finite matrix traces below are unnormalized.
Assume that the covariance map \(\eta(X):=\sum_{j=1}^n b_jXb_j\) is strictly positive as a Hilbert--Schmidt operator on \(M_m(\mathbb C)\):
\[
 \operatorname{Tr}\bigl(X^*\eta(X)\bigr)>0
 \qquad\text{for every nonzero }X\in M_m(\mathbb C).
 \tag{1}
\]
Put \(K:=\eta^{-1}\), which is positive definite and selfadjoint on Hilbert--Schmidt space.
For freely chosen Hermitian \(U\in M_m(\mathbb C)\) and positive semidefinite \(V\ge 0\), define
\[
 \mathcal H_a(U,V)
   :=\tfrac12\operatorname{Tr}\bigl((a-U)K(a-U)\bigr)
     -\tfrac12\operatorname{Tr}\bigl(VK(V)\bigr)
     +\log|\det(U+iV)|,
 \tag{2}
\]
with the value \(-\infty\) when \(U+iV\) is singular.
Then
\[
 \log\Delta_\varphi(S)
   =\frac1m\min_{U=U^*}\max_{V\ge 0}\mathcal H_a(U,V).
 \tag{3}
\]
Both successive extrema are attained and the value is finite.
The reduced objective \(U\mapsto\max_{V\ge 0}\mathcal H_a(U,V)\) is convex and coercive (\(\to+\infty\) as \(\|U\|_2\to\infty\)); no outer uniqueness at zero regularization and no global saddle-point interchange of extrema are asserted.
At \(a=0\), (3) reduces to the exact centered duality
\[
 \max_{V>0}\bigl\{\log\det V-\tfrac12\operatorname{Tr}(VK(V))\bigr\}
   =\min_{Q>0}\bigl\{-\log\det Q+\tfrac12\operatorname{Tr}(Q\eta(Q))\bigr\}-m
   =m\log\Delta_\varphi(S),
 \tag{4}
\]
with unique positive optimizers related by \(V=Q^{-1}\) and \(\eta(Q)=Q^{-1}\).

Moreover, hypothesis (1) cannot be deleted even for an invertible completely positive Hilbert--Schmidt selfadjoint covariance: for \(m=2\), \(Z=\operatorname{diag}(1,-1)\), \(X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), \(\eta(B)=ZBZ\) and \(a=tX\) (\(t>0\)), the right-hand side of (3) is at most \(-(1+t^2)/2\), whereas \(\log\Delta_\varphi(tX+Z\otimes s)=\frac12\tau\log(t^2+s^2)>-\frac12\), and inner coercivity fails away from \(U=0\).

## Proof dependencies and inputs

The proof uses three direct inputs:

- [Yin_C_F0119](Yin_C_F0119_v1.md#yin_c_f0119) for uniqueness of the half-plane resolvent solution \(R=E((S+i\varepsilon D)^{-1})\) and its logarithmic-determinant primitive after congruence by \(D^{-1/2}\).
- [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) together with [Yin_L_F0036](../ledger/Yin_L_F0036_v1.md) for bounded Fuglede--Kadison determinant multiplicativity, including singular factors in the \(\varepsilon\downarrow 0\) limit.
- [Yin_C_F0120](Yin_C_F0120_v1.md#yin_c_f0120) (or equivalently the centered case of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement)) for the centered capacity interpretation of (4).

## Argument

### Positive regularization and absence of boundary maxima

Hypothesis (1) implies \(n\ge 1\) and \(D:=\eta(I_m)=\sum_{j=1}^n b_j^2>0\): any vector \(v\in\ker D\) satisfies \(b_jv=0\) for all \(j\), so the rank-one projection \(vv^*\) would satisfy \(\eta(vv^*)=0\), contradicting (1).
For \(\varepsilon>0\), define
\[
 \mathcal H_{a,\varepsilon}(U,V)
   :=\tfrac12\operatorname{Tr}\bigl((a-U)K(a-U)\bigr)
     -\tfrac12\operatorname{Tr}\bigl((V-\varepsilon D)K(V-\varepsilon D)\bigr)
     +\log|\det(U+iV)|.
 \tag{5}
\]
Because \(K(D)=I_m\), one has \(\mathcal H_{a,\varepsilon}(U,V)-\mathcal H_a(U,V)=\varepsilon\operatorname{Tr}V-\frac12\varepsilon^2\operatorname{Tr}D\).

For fixed Hermitian \(U\), strict Hilbert--Schmidt positivity of \(K\) makes the negative quadratic term in (5) dominate the logarithmic term as \(\|V\|_2\to\infty\).
Because \(V\mapsto\log|\det(U+iV)|\) is upper semicontinuous into \([-\infty,\infty)\) and \(V=I_m\) yields a finite value (since \(\det(U+iI_m)\ne 0\)), a global maximum over \(V\ge 0\) exists; moreover, all maximizers for \(U\) in a compact set and \(0\le\varepsilon\le 1\) stay in a common bounded subset of \(\{V\ge 0\}\).

Now fix \(\varepsilon>0\) and let \(V\ge 0\) maximize \(\mathcal H_{a,\varepsilon}(U,\cdot)\).
Then \(\det(U+iV)\ne 0\); write
\[
 R:=(U+iV)^{-1}=P-iQ,
 \qquad P=P^*,\quad Q=Q^*.
\]
From \(R^{-1}=U+iV\) and \((R^*)^{-1}=U-iV\), the resolvent difference identity gives
\[
 2iQ=R^*-R=R^*(R^{-1}-(R^*)^{-1})R=2iR^*VR,
 \qquad
 2iQ=R^*-R=R(R^{-1}-(R^*)^{-1})R^*=2iRVR^*,
\]
so
\[
 Q=RVR^*=R^*VR\ge 0.
 \tag{6}
\]
In any Hermitian direction \(\delta V\), differentiating \(\log|\det(U+iV)|=\operatorname{Re}\log\det(U+iV)\) yields \(\operatorname{Re}\operatorname{Tr}(iR\,\delta V)=\operatorname{Tr}(Q\,\delta V)\), so the gradient of \(\mathcal H_{a,\varepsilon}(U,\cdot)\) at \(V\) is \(-K(V)+\varepsilon I_m+Q\).
Testing variations \(V+tA\) (\(A\ge 0\), \(t>0\)) and radial variations \((1+t)V\) (\(|t|\) small) at the maximizer \(V\ge 0\) gives
\[
 C:=K(V)-\varepsilon I_m-Q\ge 0,\qquad \operatorname{Tr}(CV)=0,
\]
without any concavity assumption.
Applying the positive map \(\eta=K^{-1}\) yields \(V=\eta(Q)+\varepsilon D+\eta(C)\ge\varepsilon D>0\).
Hence \(V\) is strictly positive definite, \(\operatorname{Tr}(CV)=0\) forces \(C=0\), and every global maximizer satisfies the interior stationary equation
\[
 V=\eta(Q)+\varepsilon D.
 \tag{7}
\]

### Direct \(M_m(\mathbb C)\) row-column contraction for uniqueness of \(V_\varepsilon(U)\)

Fix Hermitian \(U\) and \(\varepsilon>0\), and suppose \(V_1,V_2>0\) both satisfy (7), with \(R_s:=(U+iV_s)^{-1}=P_s-iQ_s\) (\(s=1,2\)).
By (6) and \(V_s>0\), both \(Q_1=R_1V_1R_1^*=R_1^*V_1R_1\) and \(Q_2=R_2V_2R_2^*=R_2^*V_2R_2\) are strictly positive definite.
Since \(R_1^{-1}-R_2^{-1}=i(V_1-V_2)=i\eta(Q_1-Q_2)\) and \((R_1^*)^{-1}-(R_2^*)^{-1}=-i\eta(Q_1-Q_2)\), the resolvent difference identity yields
\[
 R_1-R_2=-iR_1\eta(Q_1-Q_2)R_2,\qquad
 R_1^*-R_2^*=iR_1^*\eta(Q_1-Q_2)R_2^*.
\]
Subtracting the first identity from the second and dividing by \(2i\) gives
\[
 Q_1-Q_2
   =\frac12\Bigl(R_1\eta(Q_1-Q_2)R_2+R_1^*\eta(Q_1-Q_2)R_2^*\Bigr).
 \tag{8}
\]
Set \(W:=Q_1^{-1/2}(Q_1-Q_2)Q_2^{-1/2}\), and for each \(1\le j\le n\) define
\[
 X_j:=Q_1^{-1/2}R_1b_jQ_1^{1/2},\qquad
 \widetilde X_j:=Q_1^{-1/2}R_1^*b_jQ_1^{1/2},\qquad
 Y_j:=Q_2^{1/2}b_jR_2Q_2^{-1/2},\qquad
 \widetilde Y_j:=Q_2^{1/2}b_jR_2^*Q_2^{-1/2}.
\]
Congruence of (8) on the left by \(Q_1^{-1/2}\) and on the right by \(Q_2^{-1/2}\) gives
\[
 W=\frac12\sum_{j=1}^n X_jWY_j+\frac12\sum_{j=1}^n \widetilde X_jW\widetilde Y_j.
 \tag{9}
\]
Using \(b_j=b_j^*\), (6) and (7), together with \(\varepsilon D>0\) and invertibility of \(R_1,R_2\), the four row and column sums satisfy
\[
 \sum_{j=1}^n X_jX_j^*
   =Q_1^{-1/2}R_1\eta(Q_1)R_1^*Q_1^{-1/2}
   =I_m-\varepsilon Q_1^{-1/2}R_1DR_1^*Q_1^{-1/2}<I_m,
\]
\[
 \sum_{j=1}^n \widetilde X_j\widetilde X_j^*
   =Q_1^{-1/2}R_1^*\eta(Q_1)R_1Q_1^{-1/2}
   =I_m-\varepsilon Q_1^{-1/2}R_1^*DR_1Q_1^{-1/2}<I_m,
\]
\[
 \sum_{j=1}^n Y_j^*Y_j
   =Q_2^{-1/2}R_2^*\eta(Q_2)R_2Q_2^{-1/2}
   =I_m-\varepsilon Q_2^{-1/2}R_2^*DR_2Q_2^{-1/2}<I_m,
\]
and
\[
 \sum_{j=1}^n \widetilde Y_j^*\widetilde Y_j
   =Q_2^{-1/2}R_2\eta(Q_2)R_2^*Q_2^{-1/2}
   =I_m-\varepsilon Q_2^{-1/2}R_2DR_2^*Q_2^{-1/2}<I_m.
\]
Each of these four positive semidefinite matrices therefore has operator norm strictly less than \(1\).
Writing \(\sum_{j=1}^n X_jWY_j=[X_1\ \cdots\ X_n]\operatorname{diag}(W,\ldots,W)[Y_1^*\ \cdots\ Y_n^*]^*\) yields the row-column norm bound \(\|\sum_j X_jWY_j\|\le\|\sum_j X_jX_j^*\|^{1/2}\|\sum_j Y_j^*Y_j\|^{1/2}\|W\|\), and similarly for the tilded sum.
Applying the triangle inequality to (9) therefore gives \(\|W\|<\|W\|\) unless \(W=0\).
Hence \(W=0\), so \(Q_1=Q_2\), and (7) gives \(V_1=\eta(Q_1)+\varepsilon D=\eta(Q_2)+\varepsilon D=V_2\).
Consequently, for each Hermitian \(U\) and \(\varepsilon>0\), equation (7) has a unique positive solution, which is the unique global maximizer \(V_\varepsilon(U)\) of \(\mathcal H_{a,\varepsilon}(U,\cdot)\).

### The matrix reduced Hessian

At \(V=V_\varepsilon(U)\) with \(R=(U+iV)^{-1}=P-iQ\), define linear maps on the real Hilbert space of Hermitian matrices by
\[
 \mathcal S_R(X):=\tfrac12(RXR^*+R^*XR),\qquad
 \mathcal T_R(X):=\operatorname{Re}(RXR),\qquad
 \mathcal C_R(X):=\operatorname{Im}(RXR),
\]
where \(\operatorname{Re}(A):=\frac12(A+A^*)\) and \(\operatorname{Im}(A):=\frac{1}{2i}(A-A^*)\) denote the Hermitian and skew-Hermitian parts.
Each of \(\mathcal S_R\), \(\mathcal T_R\) and \(\mathcal C_R\) is selfadjoint for the real trace pairing by cyclicity of the trace, and \(\mathcal S_R\) is a positive linear map on \(M_m(\mathbb C)\).
By (6) and (7),
\[
 \eta\mathcal S_R(V)=\eta(Q)=V-\varepsilon D<V.
\]
Put \(\theta:=\|V^{-1/2}\eta\mathcal S_R(V)V^{-1/2}\|\in[0,1)\), so that \(\eta\mathcal S_R(V)\le\theta V\).
By positivity of \(\eta\mathcal S_R\), induction gives \((\eta\mathcal S_R)^k(V)\le\theta^k V\) for every \(k\ge 0\).
Every Hermitian \(X\in M_m(\mathbb C)\) satisfies \(-\alpha V\le X\le\alpha V\) with \(\alpha:=\|V^{-1/2}XV^{-1/2}\|\), hence \(-\alpha\theta^k V\le(\eta\mathcal S_R)^k(X)\le\alpha\theta^k V\); splitting arbitrary \(X\in M_m(\mathbb C)\) into Hermitian parts yields \(\|(\eta\mathcal S_R)^k\|=O(\theta^k)\), so \(r(\eta\mathcal S_R)\le\theta<1\).
The Hilbert--Schmidt selfadjoint operator \(\eta^{1/2}\mathcal S_R\eta^{1/2}\) (using the positive Hilbert--Schmidt square root \(\eta^{1/2}\), which is not asserted to preserve matrix positivity) is similar to \(\eta\mathcal S_R\), so its spectrum lies in \((-1,1)\), proving \(K-\mathcal S_R>0\) as a Hilbert--Schmidt quadratic form.

Using \(R=P-iQ\), direct expansion gives \((\mathcal S_R-\mathcal T_R)(X)=2QXQ\), which is positive semidefinite for the trace pairing since \(\operatorname{Tr}(XQXQ)=\operatorname{Tr}((Q^{1/2}XQ^{1/2})^2)\ge 0\) for Hermitian \(X\).
Hence \(B:=K-\mathcal T_R>0\).
Differentiating (5) twice on the real Hilbert space of Hermitian matrices gives
\[
 \mathcal H_{UU}=B,\qquad
 \mathcal H_{VV}=-B,\qquad
 \mathcal H_{UV}=\mathcal C_R.
\]
In particular, \(\mathcal H_{VV}=-B\) is invertible; combined with the uniqueness of \(V_\varepsilon(U)\), the implicit-function theorem implies that \(U\mapsto V_\varepsilon(U)\) is smooth and that the reduced objective \(F_{a,\varepsilon}(U):=\max_{V\ge 0}\mathcal H_{a,\varepsilon}(U,V)=\mathcal H_{a,\varepsilon}(U,V_\varepsilon(U))\) has Hessian
\[
 D^2F_{a,\varepsilon}(U)=B+\mathcal C_RB^{-1}\mathcal C_R>0.
 \tag{10}
\]
Thus \(F_{a,\varepsilon}\) is strictly convex on the real space of Hermitian matrices.
Testing \(V=I_m\) gives \(|\det(U+iI_m)|\ge 1\) and hence
\[
 F_{a,\varepsilon}(U)
   \ge\tfrac12\operatorname{Tr}\bigl((a-U)K(a-U)\bigr)-C_0
 \qquad (0\le\varepsilon\le 1),
 \tag{11}
\]
for a finite constant \(C_0\) independent of \(U\) and \(\varepsilon\in[0,1]\).
Therefore \(F_{a,\varepsilon}\) is coercive and attains a unique global minimum over Hermitian \(U\).

### Identification, removal of regularization and centered recovery

At the unique minimizer \(U\) of \(F_{a,\varepsilon}\) and \(V=V_\varepsilon(U)\), stationarity in \(U\) gives \(K(U-a)+P=0\), that is, \(U=a-\eta(P)\).
Combining this with (7) gives
\[
 R^{-1}=a+i\varepsilon D-\eta(R),\qquad \operatorname{Im}R=-Q<0.
\]
Conjugating \(S+i\varepsilon D\) by \(D^{-1/2}\) reduces this equation to the scalar-parameter Dyson equation of [Yin_C_F0119](Yin_C_F0119_v1.md#yin_c_f0119), which identifies \(R=E((S+i\varepsilon D)^{-1})\) and gives the regularized logarithmic determinant
\[
 m\log\Delta_\varphi(S+i\varepsilon D)
   =-\log|\det R|+\tfrac12\operatorname{Re}\operatorname{Tr}\bigl(R\eta(R)\bigr),
\]
using determinant multiplicativity from [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) to cancel the \(D^{-1/2}\) congruence factor.
Substituting \(a-U=\eta(P)\) and \(V-\varepsilon D=\eta(Q)\) into (5) shows that \(\mathcal H_{a,\varepsilon}(U,V)\) equals this exact right-hand side.
Hence
\[
 \log\Delta_\varphi(S+i\varepsilon D)
   =\frac1m\min_{U=U^*}\max_{V\ge 0}\mathcal H_{a,\varepsilon}(U,V).
 \tag{12}
\]

On every compact set of Hermitian matrices \(U\), the uniform bound on maximizing \(V\) for \(0\le\varepsilon\le 1\) and the identity \(\mathcal H_{a,\varepsilon}(U,V)-\mathcal H_a(U,V)=\varepsilon\operatorname{Tr}V-\frac12\varepsilon^2\operatorname{Tr}D\) give local uniform convergence \(F_{a,\varepsilon}\to F_{a,0}:=\max_{V\ge 0}\mathcal H_a(\cdot,V)\) as \(\varepsilon\downarrow 0\).
Consequently \(F_{a,0}\) is finite, continuous and convex.
The uniform lower bound (11) and the upper bound at \(U=0\) keep the minimizers of \(F_{a,\varepsilon}\) inside a common compact set, so \(\min_{U=U^*}F_{a,\varepsilon}(U)\to\min_{U=U^*}F_{a,0}(U)\) and the limiting outer minimum is attained.
On the operator side, put \(\widetilde S:=D^{-1/2}SD^{-1/2}=\widetilde S^*\).
Bounded determinant multiplicativity from [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001) and [Yin_L_F0036](../ledger/Yin_L_F0036_v1.md) (applicable also when \(\widetilde S\) is singular) and monotone spectral integration give
\[
 \log\Delta_\varphi(S+i\varepsilon D)
   =\frac1m\log\det D+\frac12\varphi\log(\widetilde S^2+\varepsilon^2I_m)
   \downarrow\frac1m\log\det D+\log\Delta_\varphi(\widetilde S)
   =\log\Delta_\varphi(S).
\]
Passing to \(\varepsilon\downarrow 0\) in (12) proves (3).

When \(a=0\), \(\mathcal H_0(-U,V)=\mathcal H_0(U,V)\) makes the convex function \(F_{0,0}\) even, so \(U=0\) minimizes it.
Excluding singular \(V\) (where the objective is \(-\infty\)) leaves
\[
 m\log\Delta_\varphi(S)=\max_{V>0}\bigl\{\log\det V-\tfrac12\operatorname{Tr}(VK(V))\bigr\}.
\]
Under (1), the function \(Q\mapsto-\log\det Q+\frac12\operatorname{Tr}(Q\eta(Q))\) on \(\{Q>0\}\) is strictly convex and tends to \(+\infty\) at the boundary and at infinity, so it has a unique positive minimizer satisfying \(\eta(Q)=Q^{-1}\).
Setting \(V:=Q^{-1}>0\) satisfies \(K(V)=V^{-1}\), which is the unique stationary point of the strictly concave objective \(V\mapsto\log\det V-\frac12\operatorname{Tr}(VK(V))\) on \(\{V>0\}\), and evaluating both sides gives \(-\log\det Q-\frac m2\) on the left and \(-\log\det Q+\frac m2-m\) on the right, establishing (4).
By [Yin_C_F0120](Yin_C_F0120_v1.md#yin_c_f0120) (or the centered case of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement)), this common value equals \(\frac12\log\operatorname{cap}(\eta)-\frac m2\).

### Exact obstruction to deleting Hilbert--Schmidt positivity

For \(m=2\), set
\[
 Z:=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 X:=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 \eta(B):=ZBZ,\qquad
 a:=tX\quad(t>0).
\]
Then \(\eta\) is completely positive, Hilbert--Schmidt selfadjoint and invertible with \(K=\eta^{-1}=\eta\), but \(K(X)=-X\), so (1) fails.
At the permitted real trial \(U=0\), the inner objective in (2) is \(-t^2+\log\det V-\frac12\operatorname{Tr}(VZVZ)\) for \(V>0\) (and \(-\infty\) for singular \(V\)).
For \(V>0\) with diagonal entries \(\alpha,\delta>0\), direct expansion gives \(\operatorname{Tr}(VZVZ)=(\alpha-\delta)^2+2\det V\).
Because \(\log x-x\le -1\) for \(x>0\), the maximum over \(V\ge 0\) is \(-t^2-1\), attained at \(V=I_2\).
Thus the normalized right-hand side of (3) is at most \(-(1+t^2)/2\).
By contrast, the operator \(S=tX+Z\otimes s\) satisfies \(S^2=(t^2+s^2)I_2\) and
\[
 \log\Delta_\varphi(S)=\tfrac12\tau\log(t^2+s^2)>\tfrac12\tau\log(s^2)=-\tfrac12,
\]
since \(t>0\) and \(\tau\log(s^2)=-1\) (from [MS24-U001](../audits/literature/MS24/Yin_U001.md#ms24-u001)).
Hence deleting (1) produces a strictly smaller variational value than \(\log\Delta_\varphi(S)\).
Moreover, inner coercivity fails away from \(U=0\): for \(U=uX\) (\(u\ne 0\)) and \(V\) diagonal in the \(X\)-eigenbasis with eigenvalues \(r,c/r\) (\(c>0\)), the penalty \(\frac12\operatorname{Tr}(VZVZ)=c\) stays fixed while \(\log|\det(U+iV)|\to+\infty\) as \(r\to\infty\).

## Scope and review boundary

This revision proves the exact same matrix ordered minimax theorem, centered reduction and negative-direction obstruction as the adopted continuation of [Yin_C_F0125_v1](Yin_C_F0125_v1.md#matrix-positive-hs-minimax), while replacing the \(2m\times 2m\) doubled Dyson uniqueness argument with the direct \(M_m(\mathbb C)\) row-column contraction (8)--(9).
The unregistered coupled-diagonal draft remains preserved untouched in [Yin_C_F0125_v1](Yin_C_F0125_v1.md#coupled-diagonal-minimax).
The reviewed `v1` assessment remains selected from [Yin_C_F0125_v1](Yin_C_F0125_v1.md#decision-finding-owned-review) until this revised proof passes isolated independent review.

## Current assessment
[Selected decision](#decision-isolated-review-v2-20261211)

## Assessment history

Prior decisions are retained in [Yin_C_F0125_v1](Yin_C_F0125_v1.md#assessment-history).

### Decision isolated-review-v2-20261211

| Field | Value |
| --- | --- |
| date | 2026-12-11T18:08 |
| status | proved |
| reason | Adopt the independently reviewed direct M_m(C) row-column contraction proof in Yin_C_F0125_v2; the adopted matrix positive-HS ordered minimax statement, centered duality reduction and exact negative-direction obstruction are unchanged, and Yin_C_F0125_v1 (including its historical coupled-diagonal draft) remains preserved untouched. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Exact ordered matrix minimax formula for strictly Hilbert--Schmidt-positive covariance and arbitrary selfadjoint drift, centered duality reduction and negative-direction obstruction. |
| argument | [Direct M_m(C) row-column contraction and reduced-Hessian proof](#argument) | Complete revised proof using positive regularization, direct M_m(C) row-column contraction for uniqueness of V_epsilon(U), elementary positive-map power decay for r(eta S_R)<1, matrix reduced Hessian and strict convexity, Dyson identification, zero-regularization limit, centered recovery and exact obstruction. |
| dependency | [Yin_C_F0119 affine Dyson primitive](Yin_C_F0119_v1.md#yin_c_f0119) | Half-plane resolvent uniqueness and logarithmic-determinant primitive after positive congruence by D^{-1/2}. |
| dependency | [MS24-U001 determinant conventions](../audits/literature/MS24/Yin_U001.md#ms24-u001) | Bounded Fuglede--Kadison determinant multiplicativity and standard semicircular log-determinant value -1/2. |
| dependency | [Yin_L_F0036 analytic dependency review](../ledger/Yin_L_F0036_v1.md) | Audited bounded Fuglede--Kadison determinant multiplicativity including singular factors in the zero-regularizer limit. |
| dependency | [Yin_C_F0120 centered capacity](Yin_C_F0120_v1.md#yin_c_f0120) | Centered capacity identity matching the zero-drift reduction. |
| review | [Isolated v2 whole-proof finding](../audits/reviews/Yin_R_F0392_v3.md#c-f0125-v2-finding) | Complete isolated independent mathematical review of Yin_C_F0125_v2 and its direct interfaces performed at 2026-12-11T18:03 UTC. |

