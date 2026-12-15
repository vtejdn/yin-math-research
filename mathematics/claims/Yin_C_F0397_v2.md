---
author: Yin
---

# Lindeberg necessity for products with positive quadratic factors and the diagonal contribution to a prescribed determinant

<a id="statement"></a>
## The product and the two converses

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) of size \(n\), with \(g\) colors.
All strict upper entries and real diagonal entries are mutually independent within each size, across colors as well as sites.
Each strict upper \(W_{j,ik}=\xi_{j,ik}/\sqrt n\) has \(\mathbb E\xi_{j,ik}=0\) and \(\mathbb E|\xi_{j,ik}|^2=1\).
The laws may vary with all the indices, with unrestricted pseudovariances and support directions.
Write \(D_i:=(W_{1,ii},\ldots,W_{g,ii})\) for the normalized diagonal tuple and \(W^\circ\) for the tuple with all diagonals erased.
Let \(s\) be a free standard semicircular family in a finite von Neumann algebra with faithful normal tracial state \(\tau\).

Take scalar polynomials in selfadjoint letters of the form
\[
       P:=b+aT,\qquad T:=F_1\cdots F_d,\qquad a,b\in\mathbb C,\quad a\ne0,\quad d\ge1.
\]
Each factor has one of the following forms, with the associated row \(Y\) of homogeneous complex linear forms, parameter \(t\) and exponent \(\beta\).
Every row is nonzero.
All coefficients and auxiliary dimensions are independent of \(n\).

| Factor \(F\) | Row \(Y\) | \(t\) | \(\beta\) |
| --- | --- | --- | --- |
| \(L\), a complex linear form | \((L)\) | \(0\) | \(1/2\) |
| \(H-iu\), a real linear form shifted by \(iu\), \(u\in\mathbb R\setminus\{0\}\) | \((H)\) | \(u^2\) | \(1/2\) |
| \(t+YY^*\) | Any such \(Y\) | \(t\ge0\) | \(1\) |

Factors may repeat and share colors.
In particular, the third row allows any nonzero positive semidefinite coefficient matrix for the homogeneous quadratic part.
Call a color active if it occurs with nonzero coefficient in any \(Y_f\).
It suffices to use the active letters throughout.
Write (L-off) for the condition
\[
      \frac{2}{n(n-1)}\sum_{i<k}\mathbb E
      \big[|\xi_{j,ik}|^2\mathbf1_{\{|\xi_{j,ik}|>\eta\sqrt n\}}\big]
                  \longrightarrow0
         \quad\text{for every active }j\text{ and every }\eta>0.
\]
For the diagonals put
\[
   t_f':=\begin{cases}t_f& t_f>0,\\1&t_f=0,\end{cases}
   \qquad C_n:=\sum_{f=1}^d\frac{\beta_f}{n}
          \sum_{i=1}^n\log\big(1+\|Y_f(D_i)\|^2/t_f'\big).               \tag{1}
\]
The norm here is Euclidean.
Individual control \(n^{-1}\sum_i\log(1+|W_{j,ii}|)\rightarrow0\) on active colors implies \(C_n\rightarrow0\) in the same mode by the triangle inequality and fixed coefficients.
This allows the [diagonal log hypotheses of v1](Yin_C_F0397_v1.md#statement), including (D-trunc) with vanishing average expected positive log.

Let \(\mu_n\) count the eigenvalues of \(P(W)\) with algebraic multiplicity and mass \(1/n\) each, and let \(\mu\) be the Brown measure of \(P(s)\).
Write \(U_n(w):=n^{-1}\log|\det(P(W)-wI_n)|\) and \(U(w):=\tau\log|P(s)-w|\), allowing \(\log0=-\infty\).
Then
\[
          U(b)=\log|a|+\sum_f\beta_f\,\tau\log(t_f+Y_f(s)Y_f(s)^*)
                  \quad\text{is finite}.                               \tag{2}
\]

**Converse.**
Assume \(C_n\rightarrow0\) in probability.
Each of the following forces (L-off).

1. The mean measures \(\mathbb E\mu_n\) converge weakly to \(\mu\).
2. The prescribed values \(U_n(b)\) converge in probability to \(U(b)\).

In particular the first converse applies to weak convergence in probability or almost surely, and to local planar \(L^1\) convergence of potentials in probability.
The second concerns the specified \(b\), which can differ from \(P(0)\).
All assertions apply along any deterministic subsequence on which their hypotheses hold, with conclusions along that subsequence.
No independence across sizes is needed.

<a id="exact"></a>
## Regimes with both directions

Use (D-trunc) to denote \(n^{-1}\sum_i\mathbb E\min(1,|W_{j,ii}|^2)\rightarrow0\) for each active color.
The bounded average raw diagonal second moment condition means \(\sup_n n^{-1}\sum_i\mathbb E|\sqrt n W_{j,ii}|^2<\infty\) for each such color.

**Weak laws.**
Suppose (D-trunc) holds and, after possibly rotating the factors cyclically, \(T=XY\) for a polynomial row \(X\) and polynomial column \(Y\) of a common length \(l\), such that \(YX=q(K)\) for a selfadjoint matrix polynomial \(K\) and an ordinary complex polynomial \(q\).
Use only the active letters in this representation.
Here \(X,Y\) belong to the representation and may differ from the rows defining the factors.
Then (L-off), mean weak convergence, weak convergence in probability and almost-sure weak convergence for every coupling are equivalent.
For instance this covers any product of two positive quadratic factors \(A(t+VV^*)\), by taking \(Z:=(\sqrt t,V)\), \(X:=AZ\) and \(Y:=Z^*\).
The resulting \(Z^*AZ\) is selfadjoint.
With bounded average raw diagonal second moments the equivalent conditions also give almost-sure convergence of potentials in every finite local \(L^q,\ q\ge1\), and convergence of every positive finite moment of the norm error on each disk.
Conversely even local \(L^1\) convergence in probability forces (L-off) in this class under (D-trunc).

**Prescribed logarithms when all \(t_f>0\).**
For these assertions no cyclic representation is required.
If \(C_n\rightarrow0\) in probability, then (L-off) is equivalent to \(U_n(b)\rightarrow U(b)\) in probability.
The same equivalence holds almost surely in a given coupling if \(C_n\rightarrow0\) almost surely there.
With bounded average raw diagonal second moments these conditions are also equivalent to
\[
        \mathbb E\left|\Delta_n(P(W)-bI_n)-e^{U(b)}\right|^p\rightarrow0,
        \qquad \Delta_n(B):=|\det B|^{1/n},
\]
for any one, or every, \(0<p<\infty\).

Still assuming all \(t_f>0\), impose only (D-trunc) on the diagonals and define the deterministic quantity
\[
     d_n:=U(b)-\frac1n\mathbb E\log|\det(P(W^\circ)-bI_n)|.
\]
Then for every coupling
\[
          U_n(b)-U(b)=C_n-d_n+o(1)\qquad\text{almost surely}.             \tag{3}
\]
We have \(\liminf d_n\ge0\), and \(d_n\rightarrow0\) if and only if (L-off) holds.
In fact \(\liminf d_n>0\) along any subsequence with a fixed positive lower bound on one active Lindeberg tail at a fixed positive threshold.
Thus (3) gives the exact criterion in probability or almost surely, including possible compensation of a loss by large diagonals.
A [single diagonal example](#example) shows why (D-trunc) alone cannot enforce necessity at this point.

When all \(t_f>0\) and the weak-law representation above also holds, (D-trunc) gives a further equivalence.
Convergence of the potentials in every finite local \(L^q,\ q\ge1\), or just in local \(L^1\), holds precisely when (L-off) holds and \(C_n\rightarrow0\).
This is valid both in probability and almost surely in the chosen coupling, with the same mode for \(C_n\).

<a id="proof"></a>
## Proof of the quadratic comparison

This project deduction for Yin extends the [reviewed linear product argument](Yin_C_F0397_v1.md#decision-directed-reviewed) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and [F0014](../tasks/Yin_T_F0014_v2.md#contract).
The agent who proposed the resolvent comparison developed this argument for Yin.
The comparison of the two orientations still takes place at the center of a Hermitian dilation.
The new step compares the regularized logarithm at every strictly positive parameter by a row resolvent inequality integrated over the coefficient weights.
This also gives a uniform deficit down to zero.
The previous assessment and its review retain their scope on v1.

Fix one row \(Y\).
A constant unitary on the right and removal of zero coordinates give
\[
                YY^*=\sum_{h=1}^r a_h L_h L_h^*,\qquad
                a_h>0,\qquad L_h:=\sum_j c_{hj}x_j,\qquad cc^*=I_r .
\]
Indeed one diagonalizes the Gram matrix of the coefficient vectors.
This preserves the set of active colors of the row and its Euclidean norm on diagonal tuples.
We first work at positive weights \(\lambda=(\lambda_1,\ldots,\lambda_r)\), leaving \(a_h\) for the final rescaling.
Let
\[
    A_\lambda:= [\sqrt{\lambda_1}L_1(W^\circ)\ \cdots\,
                         \sqrt{\lambda_r}L_r(W^\circ)],\qquad
    X_\lambda:=\sum_h\lambda_h L_h(s)L_h(s)^*,\qquad
    h_0(\lambda):=\tau\log(1+X_\lambda).
\]
Group the \(rn\) columns by physical site, so that an entry at the ordered pair \(i,k\) is a row vector of length \(r\).
Define \(B_\lambda\) by making these vectors independent over all ordered pairs, keeping each entire vector's law.
One can use the same independent unweighted vectors for all \(\lambda\).
The diagonal vectors are zero.
Put
\[
               g_n(\lambda):=\frac1n\mathbb E\log\det(I_n+B_\lambda B_\lambda^*).
\]

<a id="directed"></a>
### The comparison keeps all coordinates together

For fixed \(\lambda\),
\[
            \frac1n\mathbb E\log\det(I_n+A_\lambda A_\lambda^*)
                         -g_n(\lambda)\longrightarrow0.                 \tag{4}
\]
We give the vector extension of the [tree comparison](Yin_C_F0397_v1.md#proof).
Write \(\mathcal H(M):=\left(\begin{smallmatrix}0&M\\M^*&0\end{smallmatrix}\right)\).
For \(M\) of size \(n\) by \(rn\), \(\log\det(I_n+MM^*)=\log|\det(\mathcal H(M)-iI)|\).
Changing \(M\) by rank one and norm \(v\) changes this logarithm by at most \(2\log(1+v)\).
Indeed, factor the determinant relative to either endpoint and use the rank-two change of the dilation and the resolvent norm bound one.

Each off-diagonal vector \(\xi\) in either matrix has mean zero and
\[
     \mathbb E\,\xi^*\xi=\Lambda/n,\qquad
     \Lambda:=\operatorname{diag}(\lambda_1,\ldots,\lambda_r),\qquad
     S:=\operatorname{Tr}\Lambda .
\]
This uses independence of colors and orthonormality of the coefficient rows, also for the reflected entries.
Erase each vector whose norm exceeds \(K>1\), then recenter each retained vector including the zeros produced by truncation.
The expected cost of erasure in the normalized logarithm is at most
\(2S\sup_{v>K}v^{-2}\log(1+v)\).
The removed means have norm at most \(S/(nK)\) each, hence form a matrix of Hilbert--Schmidt norm at most \(S/K\).
Differentiation on the straight segment of dilations and Cauchy--Schwarz against the resolvent give a normalized cost \(O_r(S/(K\sqrt n))\).

In the expected normalized trace of a fixed power of the resulting dilation, forget the side and coordinate of each vertex, keeping its physical site.
An unordered edge appearing only once gives zero by centering and independence over unordered pairs.
An edge appearing \(p\ge2\) times costs at most \(S(2K)^{p-2}/n\) in absolute expectation by Cauchy--Schwarz on two occurrences.
Loops vanish.
A pattern with \(v\) sites and \(e\) edges thus costs \(O_{K,\lambda,r}(n^{v-e-1})\) at fixed length.
Only trees can contribute in the limit.
On a tree each physical site has a fixed parity of distance from the initial site, and so is always on the same side of the dilation.
All occurrences of a given edge therefore use just one ordered vector and conjugates of its coordinates.
The two models have exactly the same tree contributions, even when different coordinates occur on the same edge.

For length \(2k\) the number of patterns, including coordinate choices, is at most \((2k(r+1))^{2k}\) by labeling sites in order of appearance.
The moment bound \((C_{K,\lambda,r} k)^{2k}\) follows and odd moments vanish.
As in the scalar comparison, subsequential limits have a finite exponential moment at a sufficiently small rate and are determined by their moments, by the power series for \(\cosh\) and analyticity of the characteristic function.
Higher even moments give convergence of moments on every weakly converging subsequence.
The two expected probability laws of the dilations thus have identical limits along every joint converging subsequence, and are tight by their second moments.
The same second-moment bound controls the tails of \(\log(1+x^2)\).
Its integral against the dilation law equals \(2/((r+1)n)\) times the logarithm in (4) before expectation.
Taking \(K\rightarrow\infty\) after \(n\) proves (4).

<a id="jensen"></a>
### A strict row inequality

Write \(p:=\nabla g_n(\lambda)\) and set
\[
 R:=(I_n+B_\lambda B_\lambda^*)^{-1},\qquad
 Q:=(I_{rn}+B_\lambda^*B_\lambda)^{-1},\qquad
 m_n:=\frac1n\mathbb E\operatorname{Tr}R .
\]
Let \(\pi_h\) project onto the \(h\)-th coordinate at all sites.
Differentiating the determinant and using \(Q=I-B_\lambda^*RB_\lambda\) gives
\[
 m_n=1-\sum_h\lambda_h p_h,\qquad
 \frac1n\mathbb E\operatorname{Tr}(\pi_h Q)=1-\lambda_h p_h,\qquad
 z_n:=\sum_h\lambda_h(1-\lambda_h p_h)\in[0,S].                        \tag{5}
\]
Indeed the sample derivative in coordinate \(h\) is
\((n\lambda_h)^{-1}\operatorname{Tr}(\pi_h B_\lambda^*RB_\lambda)\),
bounded by \(1/\lambda_h\), justifying differentiation under the expectation.

For a row \(b_i\) of \(B_\lambda\), form \(Q_i\) as \(Q\) after deleting that row and put \(Z_i:=b_i Q_i b_i^*\).
The row and \(Q_i\) are independent.
Schur complementation gives \(R_{ii}=f(Z_i)\) with \(f(z):=(1+z)^{-1}\).
Moreover
\[
          |\mathbb E Z_i-z_n|\le (S+\|\Lambda\|)/n.                    \tag{6}
\]
In fact the covariance of \(b_i\) is \(I_n\otimes\Lambda/n\) with the \(i\)-th block omitted.
Restoring this block costs at most \(S/n\).
Replacing \(Q_i\) by \(Q\) then costs at most \(\|\Lambda\|/n\), since \(0\le Q_i-Q\le I\) has rank at most one.
This proves (6) by (5).
Jensen's inequality gives the following bound on each compact positive box of weights, with the error uniform on the box.
\[
   \Phi(\lambda,p):=\sum_h\lambda_h p_h
                 +\frac1{1+S-\sum_h\lambda_h^2 p_h}-1
                   = f(z_n)-m_n\le O(1/n).                            \tag{7}
\]

Suppose a color active in this row fails (L-off) along a subsequence with a fixed positive lower bound at a fixed positive threshold.
We show that the right side of (7) improves to \(-c+O(1/n)\) there, where \(c>0\) can depend on the compact positive box.
All estimates that follow are uniform on that box.
The linear forms \(L_h\) are fixed, and the constants do not depend on \(i\) or \(n\).

Write \(\xi_{ik}\) for the vector block of \(b_i\) at site \(k\), distinguishing it from the three-index raw scalar entries.
For some fixed \(\eta,\delta>0\), at least \(\delta n\) rows satisfy
\[
      \sum_k\mathbb E\big[\|\xi_{ik}\|^2\mathbf1_{\{\|\xi_{ik}\|>\eta\}}\big]
                \ge\delta.                                             \tag{8}
\]
To see this, take a coordinate \(h\) with nonzero coefficient of the failing color.
As in the [scalar tail transfer](Yin_C_F0397_v1.md#volume), on strict upper sites the corresponding summand of the unweighted form exceeds twice a fixed threshold in modulus on that color's tail.
Independently the remaining summands have sum below the threshold in modulus with probability \(1-O(1/n)\), by their second moment.
The form then retains at least half the exceptional modulus.
The positive lower bound on \(\lambda_h\) gives a lower bound of order \(n\) on the sum over all rows at some \(\eta>0\).
Each row contributes at most \(S\), giving (8).

For a row in (8) let \(G_i\) be the event that all its blocks have norm at most \(\eta\).
Each block fails with probability at most \(S/(n\eta^2)\), so independence gives
\(\mathbb P(G_i)\ge \exp(-2S/\eta^2)\) for large \(n\).
This is the vector version of the row event in [Bai, Cui and Hu, Section 5](../audits/literature/BCH24/Yin_U001.md#bch24-u001).
Conditional on \(G_i\), the blocks remain independent.
The norm of each conditional mean is at most \(2S/(n\eta)\) by centering before truncation.
Consequently the squared norm of the conditional mean of \(b_i\) is \(O(1/n)\).
Define the positive block-diagonal matrix
\[
        M_i:=\bigoplus_k\mathbb E\big[
              \xi_{ik}^*\xi_{ik}\mathbf1_{\{\|\xi_{ik}\|>\eta\}}\big].
\]
Its trace is at least \(\delta\).
The conditional centered covariance of the row is bounded above by
\[
        (1-S/(n\eta^2))^{-1}(\mathbb E b_i^* b_i-M_i),
\]
by bounding each block's conditional second moment before subtracting its mean term.
Also \(\mathbb E Q_i\ge (1+\|\Lambda\|)^{-1}I\).
Indeed the expectation of the Gram matrix with the row deleted is bounded by \(I_n\otimes\Lambda\) by independence and centering of the blocks.
Apply scalar Jensen to the spectral measure of that Gram matrix at each unit vector, averaged over the randomness.
It follows from (6), \(Q_i\le I\) and row independence that
\[
            \mathbb E(Z_i\mid G_i)
                \le z_n-\delta/(1+\|\Lambda\|)+O(1/n).                 \tag{9}
\]
For \(x,z\ge0\) the tangent remainder of \(f\) is
\[
          f(x)-f(z)-f'(z)(x-z)=\frac{(x-z)^2}{(1+x)(1+z)^2}.
\]
At \(z=z_n\) its conditional expectation on \(G_i\) is bounded below by a fixed positive number by Jensen, (9) and \(0\le z_n\le S\).
It is nonnegative off \(G_i\).
Using (6) for the linear term and averaging the rows proves the strict bound in (7).

<a id="free"></a>
### Equality for the free gradient

Fix \(\lambda\) and abbreviate \(X:=X_\lambda\), \(A_h:=L_h(s)L_h(s)^*\) and \(m:=\tau((1+X)^{-1})\).
Then
\[
       \partial_h h_0(\lambda)=\tau(A_h(1+X)^{-1})
               =\frac{m}{1+\lambda_h m},
       \qquad 1=m+\sum_h\frac{\lambda_h m}{1+\lambda_h m}.              \tag{10}
\]
For the derivative use the norm-convergent logarithm series after dividing \(1+X\) by a fixed bound larger than its norm on a neighborhood of the weights.
Differentiating termwise inside the trace and using cyclicity gives the stated resolvent.

To check the second equality let
\(M(z):=\tau((1-zX)^{-1})\) and \(V_h(z):=\tau(A_h(1-zX)^{-1})\).
Near zero the [noncrossing pairing formula](../audits/literature/NS06/Yin_U004.md#ns06-u004) for standard semicirculars, with scalar coefficients, gives
\[
                  V_h(z)=M(z)+z\lambda_h V_h(z)M(z).
\]
Indeed in \(\tau(A_h X^k)\) the first letter \(L_h(s)\) can pair only at an even position.
Every such partner is starred, and orthonormality gives covariance one for index \(h\) and zero otherwise.
Pairing with the second letter contributes \(\tau(X^k)\).
Pairing with the last letter of the \(j\)-th quadratic term from \(X^k\), \(1\le j\le k\), contributes
\(\lambda_h\tau(L_h(s)^*X^{j-1}L_h(s))\tau(X^{k-j})\).
Cyclicity identifies the interior trace with \(\tau(A_h X^{j-1})\).
The resolvents are analytic along the negative real axis, so the identity holds at \(z=-1\).
Taking the trace of \((1+X)(1+X)^{-1}=1\) finishes (10).
In particular \(m\) is the unique positive solution of the scalar equation there by strict increase of its right side.

By (10),
\[
           \Phi(\lambda,\nabla h_0)=0,\qquad
           \partial_{p_h}\Phi(\lambda,\nabla h_0)
                              =\lambda_h+\lambda_h^2 m^2 .
\]
The denominators of \(\Phi\) at both gradients are positive by (5) and (10).
Convexity in the gradient variable on this half-space gives from (7)
\[
          \sum_h(\lambda_h+\lambda_h^2 m^2)
                         \partial_h(g_n-h_0)(\lambda)\le O(1/n),          \tag{11}
\]
with the same strict improvement on each compact positive box along the failing subsequence.

<a id="path"></a>
### Integrating the comparison, including at zero shift

For a target \(\lambda^*>0\) let \(m_*\) be its free solution in (10), and put
\[
 u_h:=\frac{\lambda_h^* m_*}{1+\lambda_h^* m_*},\qquad
 U_*:=\sum_h u_h=1-m_*,\qquad
 \lambda_h(v):=\frac{v u_h}{(1-vU_*)(1-vu_h)}
                    \quad (0\le v\le1).
\]
These weights start at zero and end at \(\lambda^*\).
For \(v>0\) the solution in (10) is \(m(v)=1-vU_*\), since each summand there becomes \(v u_h\).
Differentiation gives
\[
        \lambda_h'(v)=
        \frac{\lambda_h(v)+\lambda_h(v)^2 m(v)^2}{v m(v)} .
\]
For \(0<v_0<1\), integrating (11) along this path gives
\[
  (g_n-h_0)(\lambda^*)\le
       (g_n-h_0)(\lambda(v_0))+
       O(1/n)\int_{v_0}^1\frac{dv}{v m(v)}.
\]
On the failing subsequence, any subinterval where the strict estimate has constant \(c\) contributes a further subtraction of \(c\) times the integral over that subinterval.
For fixed \(v_0,\lambda^*\) the error tends to zero since the weights stay in a compact positive box.
Both \(g_n\) and \(h_0\) lie between zero and \(\sum_h\lambda_h\) by \(\log(1+x)\le x\) and the second moments.
Let \(n\rightarrow\infty\) first and \(v_0\downarrow0\) next.
We obtain
\[
               \limsup_n (g_n-h_0)(\lambda^*)\le0,                      \tag{12}
\]
strictly below zero on the failing subsequence by integrating the strict estimate on \([1/2,1]\).

The loss in (12) is uniform for targets \(\lambda^*=a/t\) as \(t\downarrow0\), where \(a=(a_1,\ldots,a_r)\) denotes the fixed positive weights of this row.
Indeed the smallest weight divided by the largest along the path is at least \(\min_h a_h/\max_h a_h\).
The order is that of the \(u_h\), and the ratio of the smallest to largest decreases with \(v\).
For targets with maximum at least one, take the segment on which \(\lambda_{\max}\) increases from \(1/2\) to \(1\).
It stays in one fixed compact positive box and
\[
       \int_{\text{segment}}\frac{dv}{v m(v)}
           =\int_{\text{segment}}
                  \frac{d\log\lambda_{\max}}{1+\lambda_{\max}m(v)^2}
           \ge \tfrac12\log2 .
\]
For each fixed target first take the limit in \(n\) with \(v_0\) below that segment and then take \(v_0\downarrow0\).
Thus the strict part has a lower bound independent of small \(t\), without any comparison error required to be uniform near zero.

Let
\[
   J_n(Y,t):=\frac1n\log\det(t I_n+Y(W^\circ)Y(W^\circ)^*),
   \qquad J(Y,t):=\tau\log(t+Y(s)Y(s)^*).
\]
For fixed \(t>0\), adding \(\log t\) in (4) and (12) gives
\[
                 \limsup_n \mathbb E J_n(Y,t)\le J(Y,t).               \tag{13}
\]
The strict improvement when an active color fails holds for every \(t>0\) and has the uniformity just proved.
For \(t=0\) the free logarithm is finite.
Indeed \(Y(s)Y(s)^*\ge a_1 L_1(s)L_1(s)^*\), and the latter has finite logarithm by the [one-form singular law](Yin_C_F0397_v1.md#test).
Apply trace monotonicity of the logarithm first with positive regularization, for instance by the trace derivative above on a positive segment, then use monotone convergence of the spectral integrals.
In particular \(J(Y,t)\rightarrow J(Y,0)\) as \(t\downarrow0\).

<a id="product"></a>
## Returning to the product

For every listed factor the decreasing singular values are \((t_f+s_i(Y_f)^2)^{\beta_f}\), since \(F_f F_f^*=(t_f+Y_fY_f^*)^{2\beta_f}\).
The analogous free logarithm identity follows by the equality of the spectral laws of \(F_f^*F_f\) and \(F_f F_f^*\).
All free inputs are bounded and thus in the logarithmic class.
[Determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and the [Brown potential formula, Theorem 2.7](../literature/pdf/HS07--author.pdf#page=8) give (2) and
\[
                \int\log|z|\,d\mu_{T(s)}^{\rm Br}(z)
                   =\sum_f\beta_f J(Y_f,t_f)=:L_* .
\]
We use the Brown formula at the [checked scope for v1](../audits/reviews/Yin_R_F0401_v1.md#finding), including zero and the distributional Laplacian.
The invertible affine output change \(z\mapsto b+az\) pushes forward the finite and free laws, so we may use \(T\) for both converses.

For \(0<\epsilon<1\) put \(\gamma:=\sum_f\beta_f\).
Fix \(K>\max(1,\|T(s)\|)\) and define the bounded continuous test
\(f_\epsilon(z):=\log\min(K,\max(\epsilon^\gamma,|z|))\).
By the [exterior-power estimate](Yin_C_F0397_v1.md#test),
\[
 \frac1n\sum_i f_\epsilon(\lambda_i(T(W)))
   \le\sum_f\frac{\beta_f}{n}
          \log\det\big((t_f+\epsilon)I_n+Y_f(W)Y_f(W)^*\big).           \tag{14}
\]
Indeed if \(k\) eigenvalues have modulus greater than \(\epsilon^\gamma\), their product in modulus is at most the product of the top \(k\) singular values of each factor, multiplied over factors.
The other \(n-k\) clipped terms cost \(\gamma\log\epsilon\) each, bounded by the corresponding terms on the right.
The same upper bound holds for \(n^{-1}\log|\det T(W)|\), without any clipping, by multiplicativity of finite determinants.

For a fixed positive regularizer \(u\), changing a rectangular matrix by rank one and norm \(v\) costs at most \(2\log(1+v/\sqrt u)\) in its unnormalized log Gram determinant at \(u\), by rescaling the dilation estimate.
Thus the right side of (14) differs from
\[
                  S_{n,\epsilon}:=\sum_f\beta_f J_n(Y_f,t_f+\epsilon)
\]
by \(o_{\mathbb P}(1)\) under (1) with \(C_n\rightarrow0\) in probability.
Indeed each diagonal site contributes rank at most one to each row matrix, with norm \(\|Y_f(D_i)\|\).
For fixed \(u,t_f'>0\), the average of \(\log(1+v/\sqrt u)\) tends to zero if the average of \(\log(1+v^2/t_f')\) does, by Cauchy--Schwarz for \(v\le1\) and comparison above one.
This also holds pathwise.

In the mean weak case the left side of (14) has limiting expectation at least \(L_*\), since \(K\) exceeds the free support radius.
In the determinant case the unclipped logarithm is at least \(L_*\) minus any fixed tolerance with probability tending to one.
In both cases
\[
                   \liminf_n\mathbb E S_{n,\epsilon}\ge L_* .            \tag{15}
\]
To see this restrict to the event of diagonal error at most the tolerance, also imposing the determinant lower bound in the second case.
On the exceptional event use \(S_{n,\epsilon}\ge\gamma\log\epsilon\) and boundedness of the clipped test in the first case.
Then let the tolerance tend to zero.
This requires no expectation of a diagonal logarithm.

If (L-off) fails, take a subsequence with a fixed tail deficit in some active color.
Apply (13) to all factors and the strict improvement to one containing this color.
For \(t_f=0\) the loss stays positive as \(\epsilon\downarrow0\) by the path estimate.
For \(t_f>0\) the weights \(a_h/(t_f+\epsilon)\) range over a compact positive box for small \(\epsilon\).
The paths on \([1/2,1]\) stay in a common compact positive box by the explicit formula, and the integral of \(1/(v m(v))\) there is at least \(\log2\).
Thus here too the loss stays positive.
Letting \(\epsilon\downarrow0\) contradicts (15) by continuity of each free logarithm from above.
Local \(L^1\) convergence in probability implies convergence against smooth compactly supported tests by the distributional Laplacian.
Taking bounded expectations and using full mass of the limit gives mean weak convergence.
This proves both converses.

<a id="weak"></a>
## Weak laws with a selfadjoint representation

Cyclic rotation preserves the finite and free laws by the [two square determinant identities](Yin_C_F0397_v1.md#cyclic).
After a rotation to the stipulated \(XY\), pad \(X\) below by zero rows and \(Y\) on the right by zero columns to square size \(l\).
The square products in the two orders are \(\operatorname{diag}(XY,0,\ldots,0)\) and \(YX\).
Using normalized traces, the finite laws and the Brown laws therefore each obey
\[
              \mu_{YX}=\tfrac1l\mu_T+(1-\tfrac1l)\delta_0 .
\]
The law on the left is the pushforward of the spectral law of the selfadjoint \(K\) by \(q\), by spectral calculus and the Brown potential formula.
Under (D-trunc) and (L-off), [v1's selfadjoint polynomial comparison](Yin_C_F0397_v1.md#weak) gives almost-sure weak convergence for \(K\) under every coupling.
The displayed identity and the affine output change give the conclusion for \(P\), hence also the probability and mean statements.

Conversely, under (D-trunc) alone, erasing the diagonals leaves the limiting mean weak law of \(K\) unchanged whenever it exists, by the [rank and norm comparison before any use of (L-off)](Yin_C_F0397_v1.md#weak).
More precisely, the two expected integrals differ by \(o(1)\) for every bounded continuous test even without convergence.
The input lists are tight in probability by their off-diagonal second moments and (D-trunc).
Cutting each input at a large fixed norm costs arbitrarily small rank fraction in probability, so the polynomial spectral lists are tight in probability too.
The rank and norm errors then suffice by continuous approximation on compact intervals and boundedness on the exceptional events.
Applying this to tests composed with \(q\), the displayed identity transfers the assumed mean weak limit for \(P\) to \(P(W^\circ)\).
The converse just proved with \(C_n=0\) gives (L-off).
Under the raw diagonal moment hypothesis the [potential and mean norm estimates](Yin_C_F0393_v1.md#statement) now apply to the fixed scalar polynomial, with compact free target.
The converse from local \(L^1\) follows through the mean measure as before.

<a id="offset"></a>
## Diagonal contribution for positive shifts

Assume now that all \(t_f>0\).
We first show that for each fixed row \(Y\) and \(t>0\),
\[
       J_n(Y,t)-\mathbb E J_n(Y,t)\longrightarrow0
                            \quad\text{almost surely}                    \tag{16}
\]
under every coupling even without (L-off).
Under (L-off), \(\mathbb E J_n(Y,t)\rightarrow J(Y,t)\).

Write \(A:=Y(W^\circ)\), and order singular values decreasingly.
The bounded expectation of \(n^{-1}\operatorname{Tr}AA^*\) gives uniform control of the tails of \(\log(1+s^2/t)\) in the mean singular laws.
For the almost-sure estimate we have
\[
                 \frac1n\sum_i s_i(A)^{1/2}=O(1)
                              \quad\text{almost surely}.                \tag{17}
\]
Indeed by concavity of \(x^{1/4}\) on the diagonal spectral measures of \(AA^*\), the left side is bounded by the average of the square roots of the row norms.
Each squared row norm is at most a constant times the sum of the squared off-diagonal moduli in that physical row over all active colors.
Splitting these moduli \(v\) at one, the fourth root of this latter sum is at most
\(1+\sum \psi(v)\), where \(\psi(v):=\min(v^2,v^{1/2})\).
Use \(x^{1/4}\le1+x\) on the sum of small squares and subadditivity on the large ones.
The resulting sum over all rows counts each independent strict upper twice.
For \(p=1,2,4\) we have \(\psi(v)^p\le v^2\), and the expected total of the squares is \(O(n)\).
The centered sum of the independent \(\psi(v)\)'s has fourth moment \(O(n+n^2)\) by expansion into single terms and pairs.
After division by \(n\) its fixed deviations are summable, proving (17).
In particular the largest \(o(n)\) singular values contribute \(o(n)\) to the sum of \(\log(1+s)\), by splitting at any fixed large cutoff and using \(\log(1+s)=o(s^{1/2})\).

Apply [independent row concentration](Yin_C_F0186_v4.md#row-concentration) to the selfadjoint polynomial \(AA^*\) with bounded upper truncations of the test \(x\mapsto\log(1+\max(x,0)/t)\).
The row groups are independent and each change costs bounded rank as there.
A countable sequence of clips and the two tail bounds give (16).
Under (L-off) the [weak comparison](Yin_C_F0397_v1.md#weak) for \(AA^*\) with zero diagonals gives the claimed expectation limit by the same mean tail bound.
This establishes all assertions about \(d_n\) by (13), its strict improvement and (2).
It also proves sufficiency for convergence of \(U_n(b)\) when \(C_n\rightarrow0\) in the relevant mode, by the rank-one estimate following (14), now used with \(u=t_f>0\).
For bounded average raw diagonal second moments, the [diagonal estimate](Yin_C_F0394_v4.md#proof) gives (D-trunc) and \(C_n\rightarrow0\) almost surely for every coupling.
The [conditional moment transfer](Yin_C_F0385_v16.md#array) applies since the total expected squared entry sum over active colors is \(O(n)\).
It upgrades convergence in probability of the root determinants to every finite positive moment of the error.
Conversely any such moment convergence implies convergence in probability, and the free target is positive by (2), so the logarithms converge in probability as well.

We prove (3) without (L-off).
Let \(D:=Y(W)-A\), a rectangular matrix whose rows are supported on the corresponding diagonal sites.
Its singular values are the norms \(\|Y(D_i)\|\), in decreasing order.
Under (D-trunc), for each fixed \(\eta>0\) the number of these norms above \(\eta\) is \(o(n)\) almost surely.
Indeed the expected fraction vanishes by the linear bound on \(Y\).
The indicators are independent across sites and the fourth-moment argument for bounded independent terms gives summable fixed deviations.
Use a countable sequence \(\eta\downarrow0\).

For rectangular \(M\) of the same size as \(A\) put
\[
     H_k(M):=\sum_{i\le k}\log(1+s_i(M)^2/t),\qquad 0\le k\le n .
\]
As in the [compression argument for the top singular logarithms](Yin_C_F0398_v2.md#proof),
\[
            |H_k(M+E)-H_k(M)|
                     \le 2\sum_{i\le k}\log(1+s_i(E)/\sqrt t).           \tag{18}
\]
For one direction compress to the left and right singular spaces of the top \(k\) singular values of \(M+E\).
Each singular value of the compressed \(M\) or \(E\) is bounded by the corresponding original one.
Expand the compressed \(E\) in singular rank-one terms and apply the dilation bound at \(t\) to the \(k\)-dimensional determinants.
Interchanging \(M\) and \(M+E\) proves (18).

Erase the rows of \(D\) with norm at most \(\eta\), leaving \(D'\) of rank \(k=o(n)\).
The erased part has norm at most \(\eta\), since distinct rows have disjoint supports.
Replacing \(D\) by \(D'\) in either \(H_n(D)\) or \(H_n(A+D)\) costs at most \(n\eta/\sqrt t\) by the singular-value norm inequality and the derivative of \(\log(1+s^2/t)\).
By (17) and (18),
\[
                       H_k(A+D')=H_n(D')+o(n).
\]
Rank interlacing gives, eventually with \(2k\le n\),
\[
 H_n(A)-H_{2k}(A)\le H_n(A+D')-H_k(A+D')\le H_n(A).
\]
Indeed \(s_{i+k}(A+D')\le s_i(A)\) and \(s_{i+k}(A)\le s_i(A+D')\) by rank-\(k\) approximation.
Now \(H_{2k}(A)=o(n)\) by (17).
Letting \(\eta\downarrow0\) proves
\[
                H_n(A+D)=H_n(A)+H_n(D)+o(n)
                           \quad\text{almost surely}.
\]
The logarithm of each Gram determinant is \(n\log t+H_n\) of the corresponding row matrix.
Multiplying by the \(\beta_f\), summing over factors and using (16) proves (3).

Finally all eigenvalues of \(P(W)\) lie at distance at least \(|a|\prod_f t_f^{\beta_f}>0\) from \(b\), by the least singular value of the product.
For the weak-law representation and (L-off) the same bound holds on the support of \(\mu\) by weak convergence.
On this closed set \(\log|z-b|-\log^+|z|\) is bounded and continuous and extends to a bounded continuous function on the plane by clipping the first logarithm below.
Thus given weak convergence the convergence of \(U_n(b)\) is equivalent to that of the positive log moments.
By the [centered kernel estimate](Yin_C_F0393_v1.md#kernel), this is equivalent to convergence of the potentials in all the stated local norms, or just local \(L^1\).
The same implication in probability follows by taking almost-surely convergent further subsequences, using integer disk radii and integer exponents for simultaneity.
Conversely local \(L^1\) convergence already forces (L-off) under the weak-law representation and (D-trunc), hence weak convergence.
Equation (3) with \(d_n\rightarrow0\) finishes the claimed equivalence.

<a id="example"></a>
## Compensation by one diagonal entry

Take \(P=x^2\) and \(b=-1\), so \(P-b=1+x^2\).
Let \(c:=\tau\log(1+s^2)>0\).
Use the [rare strict uppers](Yin_C_F0392_v1.md#a-prescribed-shift-where-the-tail-condition-is-unnecessary) with raw entries \(\pm n^3\) of probability \(n^{-6}/2\) each and zero otherwise.
These are centered with second moment one and the Lindeberg tail tends to one at every fixed positive threshold.
The probability of any nonzero strict upper is \(O(n^{-4})\).
Independently take a symmetric random sign times \(e^{nc/2}\) for the first normalized real diagonal and set all others to zero.
These diagonals are centered and satisfy (D-trunc).
Almost surely eventually
\[
              U_n(-1)=n^{-1}\log(1+e^{nc})\longrightarrow c=U(-1),
                 \qquad C_n\longrightarrow c.
\]
Thus the prescribed equality is compatible with complete loss of the off-diagonal variance in the typical samples when the diagonal log restriction is removed.
The empirical measures tend to \(\delta_0\), so there is no weak Brown convergence here.
This does not decide other prescribed levels or general nonnormal products outside the stated regimes.

## Current assessment

[Selected decision](#decision-quadratic-reviewed)

## Assessment history

### Decision quadratic-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:30 |
| status | open |
| reason | The proposed comparison integrates a strict inequality along the free weight path. The vector comparison, both converses, the equivalences and the diagonal contribution await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Product converses](#statement) | Active colors, factor classes, free determinant, diagonal control and necessity from the mean measure or prescribed logarithm. |
| support | [Exact regimes](#exact) | Weak and potential conclusions for the specified representations, positive shifts, root moments and the diagonal criterion. |
| argument | [Quadratic comparison](#proof) | Candidate argument from the rectangular comparison through the compensating example. |
| support | [Independent directed vectors](#directed) | Comparison at each fixed regularizer, preserving dependence within a vector. |
| support | [Row resolvent](#jensen) | Jensen inequality and uniform strict improvement on compact positive boxes. |
| support | [Free equation](#free) | Alternating semicircular moments and equality for the free gradient. |
| support | [Weight integration](#path) | Strict logarithmic deficit, including uniformity as the shift tends to zero after the size limit. |
| support | [Products](#product) | Exterior powers, exceptional diagonal events and the two implications. |
| support | [Weak equivalences](#weak) | Rectangular reduction to a selfadjoint matrix polynomial and mean-law transfer. |
| support | [Prescribed shifts](#offset) | Concentration, tails without Lindeberg, diagonal additivity and the potential criterion. |
| support | [Example](#example) | Exact compensation under truncated diagonal negligibility with one active color. |
| dependency | [Independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, unit raw second moments, (L-off) and (D-trunc). |
| dependency | [Scalar comparison](Yin_C_F0397_v1.md#proof) | Dilation and tree argument extended here to ordered vectors. |
| dependency | [Tail transfer](Yin_C_F0397_v1.md#volume) | Passage from one failing color to a coordinate of a linear row. |
| dependency | [Bai, Cui and Hu](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | Section 5 event of no large entry in a row, adapted to independent blocks. |
| dependency | [Semicircular moments](../audits/literature/NS06/Yin_U004.md#ns06-u004) | Equation (14.5) at scalar coefficients, expanded multilinearly for (10). |
| dependency | [Scalar law and product bound](Yin_C_F0397_v1.md#test) | Integrability for a normalized linear form, affine pushforward and exterior powers. |
| dependency | [Multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Proposition 2.5 for bounded products in the finite tracial algebra. |
| dependency | [Brown formula](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, potential at every level and distributional Laplacian. |
| dependency | [Array comparison](Yin_C_F0397_v1.md#weak) | Selfadjoint spectral convergence under (L-off) and (D-trunc), and diagonal removal without (L-off). |
| dependency | [Cyclic identity](Yin_C_F0397_v1.md#cyclic) | Finite and tracial cyclic rotations, including zero-padded matrix factors. |
| dependency | [Row concentration](Yin_C_F0186_v4.md#row-concentration) | Independent row groups and bounded-rank changes for the clipped spectral statistics in (16). |
| dependency | [Top logarithms](Yin_C_F0398_v2.md#proof) | Compression argument of (7) adapted to the rectangular regularized sum in (18). |
| dependency | [Diagonal implication](Yin_C_F0394_v4.md#proof) | Bounded average raw diagonal second moments give (D-trunc) and pathwise log control. |
| dependency | [Root moments](Yin_C_F0385_v16.md#array) | Conditional moment transfer for scalar polynomials from convergence in probability. |
| dependency | [Potential estimates](Yin_C_F0393_v1.md#statement) | Local norms and their moments under the raw diagonal bound and almost-sure weak convergence. |
| dependency | [Centered logarithm](Yin_C_F0393_v1.md#kernel) | Equivalence of local potential convergence and positive log convergence given weak convergence. |
| dependency | [Rare entries](Yin_C_F0392_v1.md#a-prescribed-shift-where-the-tail-condition-is-unnecessary) | Strict upper law used with a new diagonal and different prescribed point. |

### Decision quadratic-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:38 |
| status | proved |
| reason | The integrated strict convexity loss on a fixed part of the weight path is uniform down to zero regularization. Independent inspection verifies both converses, the selfadjoint reduction and the positive-shift offset formula. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Product converses](#statement) | Active colors, factor classes, free determinant, diagonal control and necessity from the mean measure or prescribed logarithm. |
| support | [Exact regimes](#exact) | Weak and potential conclusions for the specified representations, positive shifts, root moments and the diagonal criterion. |
| argument | [Quadratic comparison](#proof) | Candidate argument from the rectangular comparison through the compensating example. |
| support | [Independent directed vectors](#directed) | Comparison at each fixed regularizer, preserving dependence within a vector. |
| support | [Row resolvent](#jensen) | Jensen inequality and uniform strict improvement on compact positive boxes. |
| support | [Free equation](#free) | Alternating semicircular moments and equality for the free gradient. |
| support | [Weight integration](#path) | Strict logarithmic deficit, including uniformity as the shift tends to zero after the size limit. |
| support | [Products](#product) | Exterior powers, exceptional diagonal events and the two implications. |
| support | [Weak equivalences](#weak) | Rectangular reduction to a selfadjoint matrix polynomial and mean-law transfer. |
| support | [Prescribed shifts](#offset) | Concentration, tails without Lindeberg, diagonal additivity and the potential criterion. |
| support | [Example](#example) | Exact compensation under truncated diagonal negligibility with one active color. |
| dependency | [Independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, unit raw second moments, (L-off) and (D-trunc). |
| dependency | [Scalar comparison](Yin_C_F0397_v1.md#proof) | Dilation and tree argument extended here to ordered vectors. |
| dependency | [Tail transfer](Yin_C_F0397_v1.md#volume) | Passage from one failing color to a coordinate of a linear row. |
| dependency | [Bai, Cui and Hu](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | Section 5 event of no large entry in a row, adapted to independent blocks. |
| dependency | [Semicircular moments](../audits/literature/NS06/Yin_U004.md#ns06-u004) | Equation (14.5) at scalar coefficients, expanded multilinearly for (10). |
| dependency | [Scalar law and product bound](Yin_C_F0397_v1.md#test) | Integrability for a normalized linear form, affine pushforward and exterior powers. |
| dependency | [Multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Proposition 2.5 for bounded products in the finite tracial algebra. |
| dependency | [Brown formula](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, potential at every level and distributional Laplacian. |
| dependency | [Array comparison](Yin_C_F0397_v1.md#weak) | Selfadjoint spectral convergence under (L-off) and (D-trunc), and diagonal removal without (L-off). |
| dependency | [Cyclic identity](Yin_C_F0397_v1.md#cyclic) | Finite and tracial cyclic rotations, including zero-padded matrix factors. |
| dependency | [Row concentration](Yin_C_F0186_v4.md#row-concentration) | Independent row groups and bounded-rank changes for the clipped spectral statistics in (16). |
| dependency | [Top logarithms](Yin_C_F0398_v2.md#proof) | Compression argument of (7) adapted to the rectangular regularized sum in (18). |
| dependency | [Diagonal implication](Yin_C_F0394_v4.md#proof) | Bounded average raw diagonal second moments give (D-trunc) and pathwise log control. |
| dependency | [Root moments](Yin_C_F0385_v16.md#array) | Conditional moment transfer for scalar polynomials from convergence in probability. |
| dependency | [Potential estimates](Yin_C_F0393_v1.md#statement) | Local norms and their moments under the raw diagonal bound and almost-sure weak convergence. |
| dependency | [Centered logarithm](Yin_C_F0393_v1.md#kernel) | Equivalence of local potential convergence and positive log convergence given weak convergence. |
| dependency | [Rare entries](Yin_C_F0392_v1.md#a-prescribed-shift-where-the-tail-condition-is-unnecessary) | Strict upper law used with a new diagonal and different prescribed point. |
| review | [Independent review](../audits/reviews/Yin_R_F0401_v2.md#finding) | Full comparison and product proof, including vector orientations, trace derivatives, orders of limits, exact regimes and the diagonal counterexample. |
