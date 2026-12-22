---
author: Yin
---
# Exact logarithmic moment thresholds for two-term lamp operators

For a scalar two-term expression in the height generator, the critical coefficient in the small singular value law is half the asymptotic variance of a sum of logarithms.
The same variance controls the leading error in determinant approximation.
With no fixed lamps there is an alternative between exponential decay in the logarithmic variable and an inverse square law.
Adding fixed coordinates gives integral examples with every rational logarithmic moment threshold at least two.

A delegated researcher for Yin developed this project deduction on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The proof uses the [interval optimization of C1206](Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse), with a recurrence for the optimum, and the [periodic estimates of C1215](Yin_C_A1215_v1.md#statement).
It includes a [comparison of constants](#comparison-with-random-hopping-operators) with the random hopping literature.

## Statement

### Moving lamps

Use the groups \(G_s\) of [C1215](Yin_C_A1215_v1.md#singular-measures-and-averages), initially with \(b=0\).
Thus the lamps are copies of \(\mathbb Z^a\), \(a\ge1\), indexed by \(\mathbb Z\) at infinity and by \(\mathbb Z/n\mathbb Z\) at level \(n\), with an infinite cyclic generator \(u\) translating the lamps by one.
For a scalar operator \(X\) on the line and its images use the singular measure \(\sigma_s\) with canonical group trace, and put
\[
  F_s(t)=\sigma_s((0,e^{-t}]),\qquad
  D_{p,s}=\int_{(0,1]}|\log x|^p\,d\sigma_s(x),\qquad
  \mathcal P_s=\int_{(0,\infty)}\log x\,d\sigma_s(x).
\]
Here \(t\ge0,\ p>0\), and all integrals omit zero.

Take \(X=f-gu\) with \(f,g\) nonzero complex Laurent polynomials in finitely many lamps.
In the Haar coordinates let \(f_j,g_j\) denote simultaneous translations by \(j\) of their lamp variables.
On the line put
\[
   H_j=\log|g_j/f_j|,\qquad
   \alpha=\mathbb E\log|f_0|,\quad \mu=\mathbb E H_0,\qquad
   v=\operatorname{Var}H_0+2\sum_{j=1}^r\operatorname{Cov}(H_0,H_j),
\]
where the two polynomials use a common interval of \(r+1\) lamp positions.
The entries at distances greater than \(r\) are independent.
In particular \(v\) is the limiting variance per step of partial sums, so \(v\ge0\).
The operator on the line and all sufficiently large periodic images are injective, and \(\mathcal P_\infty=\alpha+\max(\mu,0)\).

* If \(\mu=0\) and \(v>0\), then as \(t,n\rightarrow\infty\) in the respective expressions,
  \[
  \begin{split}
       t^2 F_\infty(t)&=\frac v2+O\left(\sqrt{\frac{\log t}{t}}\right),\\
       \sqrt n\,(\mathcal P_n-\mathcal P_\infty)&\longrightarrow
                                                       \sqrt{v/(2\pi)},\\
       D_{2,n}&=\frac v2\log n+O(1),\qquad
       D_{p,n}\asymp_p n^{p/2-1}\quad(p>2).
  \end{split}                                                        \tag{1}
  \]
  The moment on the line is finite exactly for \(p<2\).
* If \(\mu\ne0\) or \(v=0\), there are \(c,C>0\) such that
  \[
          \sup_s F_s(t)\le C e^{-ct},\qquad
          |\mathcal P_n-\mathcal P_\infty|\le C e^{-cn}.              \tag{2}
  \]
  When \(\mu=v=0\) the two determinants agree at every sufficiently large period.

### Fixed coordinates and all rational thresholds

Take a single moving lamp generator \(x\) at the origin and \(b\ge0\) fixed generators \(y_1,\ldots,y_b\) in a direct factor \(\mathbb Z^b\).
For each integer \(m\ge1\) take the integral group-ring element
\[
        X=1-\left(1+\sum_{j=1}^b
                         ((1-y_j)(1-y_j^{-1}))^m\right)(1-x)u .
                                                                    \tag{3}
\]
Write \(\beta=b/(2m)\), \(p_*=2+\beta\) and \(v_0=\pi^2/12\).
For \(a\ge0\) set
\[
   \Phi(a)=\frac{a}{\exp(2a/v_0)-1},\qquad \Phi(0)=v_0/2,\qquad
   \Psi(a)=\mathbb E (Z-a)_+,\qquad Z\sim N(0,v_0),
\]
using \((w)_+=\max(w,0)\).
Define \(A(\xi)=\sum_{j=1}^b|\xi_j|^{2m}\) on \(\mathbb R^b\) and
\[
 c_{b,m}=\frac{1+\beta}{(2\pi)^b}\int_{\mathbb R^b}\Phi(A(\xi))\,d\xi ,
 \qquad
 d_{b,m}=\frac1{(2\pi)^b}\int_{\mathbb R^b}\Psi(A(\xi))\,d\xi .
\]
For \(b=0\) take the values of the integrands at the single point.
These constants are positive and finite.
The operator is injective at every level, including infinity.
With the averages over **all** the coordinates,
\[
 \begin{split}
           F_\infty(t)&\sim c_{b,m} t^{-p_*},\\
           \mathcal P_n-\mathcal P_\infty
                      &\sim d_{b,m} n^{-(1+\beta)/2},\\
           F_n(t)&\le C(1+t)^{-p_*}\exp(-c\min(t^2/n,t)),\\
           D_{p_*,n}&\sim \tfrac{p_*}{2}c_{b,m}\log n,\qquad
           D_{p,n}\asymp_p n^{(p-p_*)/2}\quad(p>p_*).
 \end{split}                                                         \tag{4}
\]
Thus \(D_{p,\infty}<\infty\) exactly for \(p<p_*\), and these moments converge from finite periods for every such \(p\).
For \(b>0\) almost every **fixed** \(y\) has the exponential bound (2) with constants depending on \(y\).
The larger finite threshold in (4) results from integration near \(y=(1,\ldots,1)\).
Here and below comparison constants may depend on the fixed operator and any indicated moment order.

## Argument

### Haar laws and the circle determinant

Use [C1208](Yin_C_A1208_v1.md#haar-coordinates-on-a-circle-of-lamps) on the circle and its [shift representation on the line](Yin_C_A1208_v1.md#rational-coefficients-and-the-shift).
At each position there is an independent Haar point of \(\mathbb T^a\), read periodically on a circle, and in the finite matrix a separate independent Haar phase \(z\) at the wrap.
The separate fixed coordinates, when present, are independent circle Haar variables held constant across all positions.
We first work without those coordinates.
The random variables \(|\log|f_j||,|\log|g_j||\) have a finite exponential moment by [C1207 (3)](Yin_C_A1207_v1.md#concentration-of-the-logarithms), also on every circle with \(n>r\).
Null sets of vanishing coefficients can therefore be omitted.
Put \(a_j=g_j/f_j\), \(P_n=\prod_{j=0}^{n-1}a_j\) on a circle, and \(S_n^\circ=\sum_{j=0}^{n-1}\log|a_j|\).
The finite matrix on rows \(0,\ldots,n-1\) sends \(w\) to \(f_jw_j-g_jw_{j+1}\) with \(w_n=zw_0\).
Its determinant is \(\prod_j f_j\) times \(1-zP_n\), nonzero almost surely.
Thus [C1208 (4) and its scalar reduction](Yin_C_A1208_v1.md#determinants-of-the-first-order-systems) give
\[
       \mathcal P_n=\alpha+\frac1n\mathbb E(S_n^\circ)_+
                                            \qquad(n>r).             \tag{5}
\]
This is the circle logarithm after integrating \(z\).
At infinity the rank is one by [C1208](Yin_C_A1208_v1.md#statement).
The variance of \(S_n^\circ\) equals \(nv\) for \(n>2r\), by the same covariance calculation as on the line, now using both directions around the circle.
Equation (5) and determinant convergence give \(\mathcal P_\infty=\alpha+\mu_+\).

### Fluctuations of the period sum

For use in both parts we give the Gaussian limit calculation.
Let \(B_j=H_j-\mu\) on the circle and \(T_n=n^{-1/2}\sum_j B_j\).
For \(n>4r\) write \(W_j\) for the sum of the \(B_i\) within circular distance \(r\) of \(j\), and \(V_j\) for the analogous sum at distance \(2r\).
Then \(B_j\) is independent of \(T_n-W_j/\sqrt n\), and \(B_j W_j\) is independent of \(T_n-V_j/\sqrt n\), by disjoint sets of letters.
Also \(\mathbb E B_j W_j=v\).

Write \(\varphi_n(s)=\mathbb E e^{isT_n}\).
Expand the difference of the exponentials at \(T_n\) and \(T_n-W_j/\sqrt n\) to first order at \(T_n\).
The absolute remainder is at most \(s^2 W_j^2/(2n)\), so
\[
   \varphi_n'(s)
      =-\frac{s}{n}\sum_j\mathbb E B_j W_j e^{isT_n}
                               +O(s^2/\sqrt n)
      =-sv\varphi_n(s)+O(s^2/\sqrt n).
\]
In the second equality remove \(V_j/\sqrt n\) from \(T_n\), use independence and restore the removed summands in the characteristic function.
The change of an exponential is at most \(|s V_j|/\sqrt n\).
All error bounds use only the fixed range and third moments.
Integrating the differential identity on bounded intervals gives \(\varphi_n(s)\rightarrow e^{-vs^2/2}\).

For any real \(a_n\rightarrow a\), it follows that
\[
         \mathbb E(T_n-a_n)_+\ \longrightarrow\
                           \mathbb E (Z_v-a)_+,\qquad Z_v\sim N(0,v),   \tag{6}
\]
where variance zero means the constant zero.
Indeed use \(w_+=(|w|+w)/2\) and the identity
\[
        |w|=c^{-1}\int_0^\infty(1-\cos(sw))\,\frac{ds}{s^2},
        \qquad c=\int_0^\infty(1-\cos s)\,\frac{ds}{s^2}\in(0,\infty)
\]
by scaling.
The expected integrand including \(s^{-2}\) is bounded by the minimum of a uniform second moment bound and \(2/s^2\).
The Gaussian characteristic function follows by integrating its density by parts.
Dominated convergence proves (6), also with \(-T_n\) in place of \(T_n\).
For \(\mu=0\), use \(\mathbb E(Z_v)_+=\sqrt{v/(2\pi)}\) in (5).

### The interval optimum

Define \(Z_j=H_j\) for \(\mu<0\), and \(Z_j=-H_j\) for \(\mu\ge0\).
Thus \(\mathbb E Z_j=-|\mu|\).
Use the line law.
For \(t>0\) let \(K_N(Z,t)\) be the maximum of
\[
                         \sum_I\left(\sum_{j\in I} Z_j-t\right)
\]
over disjoint nonempty intervals of the integer set \([0,N)\), permitting the empty family.
For a stationary integrable sequence, concatenation and cutting at a boundary show that
\[
       k_t(Z)=\lim_{N\rightarrow\infty}\frac{\mathbb E K_N(Z,t)}N,
       \qquad
       0\le k_t(Z)-\frac{\mathbb E K_N(Z,t)}N\le t/N.                 \tag{7}
\]
Indeed an interval cut at one boundary costs at most one extra penalty.
Comparing a long trial with length-\(N\) blocks and a remainder bounds the upper and lower limits within \(t/N\) for every \(N\).
Taking the complement of a family changes its number of components by at most one when adjacent intervals have been merged.
Hence \(\big|K_N(H,t)-\sum_{j<N} H_j-K_N(-H,t)\big|\le t\), where sums on the trial range begin at zero.

Write
\[
             J(t)=\tfrac12\tau\log(X^*X+e^{-2t})-\mathcal P_\infty .
\]
We will use
\[
 k_{t+C}(Z)\le J(t)\le k_{t-2u}(Z)+C'e^{-cu}
                      \qquad(0<2u<t),\qquad C=\log^+\|f\|_\infty.   \tag{8}
\]
For \(f=1\) we may use the more precise \(k_t(Z)\le J(t)\le k_{t-u}(Z)+\log(1+e^{-u})\) for \(0<u<t\).

Here are the changes to the [triangular inverse argument of C1206](Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse).
Use the upper bidiagonal matrix \(X_N\) on \(0,\ldots,N\) with diagonal \(f_j\) and entries \(-g_j\) in positions \(j,j+1\).
The mean of \((2N)^{-1}\log\det(X_N^*X_N+e^{-2t}I)\) tends to \(J(t)+\mathcal P_\infty\).
Indeed the normalized expected Gram moments converge by finite propagation, since the interior paths are exactly those in the line model and the coefficients are bounded.
Use polynomial approximation at each fixed \(t\).
The entries of \(X_N^{-1}\) in positions \(i\le j\) are \((\prod_{i\le k<j}a_k)/f_j\).
After removing the column multipliers \(1/f_j\) this matrix is diagonally similar to the upper triangular matrix of ones on and above the diagonal.
Thus its nonzero minors in increasing row and column order have indices
\[
                     i_1\le j_1<i_2\le j_2<\cdots<i_d\le j_d ,
\]
by successive column differences.
After restoring the multipliers and similarity, the log modulus of each such minor is \(\sum_l(\sum_{i_l\le k<j_l}H_k-\log|f_{j_l}|)\).

Factor off \(|\det X_N|^2\) before expanding the regularized determinant by Cauchy–Binet.
The remaining sum consists of exponentials of twice these log moduli minus \(2dt\), including the empty trial.
The largest term gives the lower bound with \(t+C\), since an optimal trial has no adjacent intervals and no empty intervals.
For the upper bound use \(-\log|f_{j_l}|\le u+(-\log|f_{j_l}|-u)_+\).
All the excesses together are at most the sum of these positive parts over all positions, of mean at most \((N+1)C'e^{-cu}\).
Reserve another \(u\) per interval to count the terms, using
\[
              \sum_{d=0}^{N+1}\binom{N+1}d^2 e^{-2du}
                                              \le (1+e^{-u})^{2N+2}.
\]
The remaining trial value is bounded by \(K_N(H,t-2u)\), since empty intervals can be removed.
If \(f=1\) only the counting allowance is needed.
The factored determinant contributes \(\alpha\) after normalization in the limit.
Apply (7) and the complement identity to subtract \(\mu_+\).
This proves (8).

### Reflection at the two endpoints

Start \(q_0=0\) and define
\[
  U_j=(q_j+Z_j-t)_+,\quad L_j=(-q_j-Z_j)_+,\qquad
  q_{j+1}=q_j+Z_j-U_j+L_j\in[0,t].
\]
Then \(K_N(Z,t)=\sum_{j=0}^{N-1} U_j\).
Indeed after \(j\) steps let \(C_j\) be the optimum for closed intervals and \(O_j\) the optimum with a final interval ending at the present boundary whose penalty is still unpaid, permitting that interval to be empty.
Starting both at zero gives
\[
 C_{j+1}=\max(C_j,O_j+Z_j-t),\qquad O_{j+1}=\max(C_j,O_j+Z_j).
\]
The difference \(O_j-C_j\) is \(q_j\), and \(C_{j+1}-C_j=U_j\).

Suppose \(\mu=0\).
The changes of \(q_j\) and its square give
\[
 \begin{split}
 \lim_{N\rightarrow\infty}\frac1N\sum_{j<N}\mathbb E U_j
      &=\lim_{N\rightarrow\infty}\frac1N\sum_{j<N}\mathbb E L_j=k_t(Z),\\
 q_{j+1}^2-q_j^2
      &=2q_j Z_j+Z_j^2-2t U_j-U_j^2-L_j^2 .
 \end{split}                                                         \tag{9}
\]
In each clipping event \(U_j+L_j\le |Z_j|\) and \(|q_{j+1}-q_j|\le |Z_j|\).
For \(j\ge r\), \(q_{j-r}\) is independent of \(Z_j\), so
\(|\mathbb E q_j Z_j|\le r\mathbb E Z_0^2\), using the last \(r\) changes.
The same bound for \(j<r\) follows from \(q_0=0\).
Summing (9) first gives \(k_t(Z)\le C/t\).
For \(j\ge r\) use the more precise identity
\[
   \mathbb E q_j Z_j=\sum_{i=1}^r\mathbb E Z_{j-i} Z_j
                         +\sum_{i=1}^r\mathbb E(L_{j-i}-U_{j-i}) Z_j .
\]
For \(R\ge1\) the second sum in absolute value is at most
\(R\sum_{i=1}^r\mathbb E(L_{j-i}+U_{j-i})+Ce^{-cR}\), by Cauchy–Schwarz on \(|Z_j|>R\) and the exponential moment.
Likewise \(\mathbb E(U_j^2+L_j^2)\le R\,\mathbb E(U_j+L_j)+Ce^{-cR}\).
Sum over \(j\), divide by \(N\) and let \(N\) tend to infinity.
The bounded number of endpoint terms disappear at fixed \(t\), and we find
\[
                   |2t k_t(Z)-v|\le C(R k_t(Z)+e^{-cR}).
\]
Choosing \(R\) and the \(u\) in (8) sufficiently large constant multiples of \(\log t\) gives
\[
              k_t(Z)=\frac{v}{2t}+O\left(\frac{\log t}{t^2}\right),
       \qquad J(t)=\frac{v}{2t}+O\left(\frac{\log t}{t^2}\right).      \tag{10}
\]

### Recovering the mass

For reference, the [comparison of C1206](Yin_C_A1206_v1.md#summing-the-profiles) gives
\[
 \begin{split}
             B(t)=-J'(t)&=\tau((1+e^{2t}X^*X)^{-1}),\\
       B(t+h)-e^{-2h}&\le F_\infty(t)
                              \le(1+e^{-2h}) B(t-h)\quad(0<h<t).
 \end{split}                                                         \tag{11}
\]
Indeed differentiate by spectral integration and compare the integrands on the two sides of \(e^{-t}\), using injectivity.
The first line decreases in \(t\).
Consequently \(B(t)\) lies between the forward and backward averages of \(B\) on intervals of length \(h\) adjacent to \(t\).
With \(h=\sqrt{t\log t}\) in (10), those averages equal
\[
          \frac{v}{2t^2}
               +O\left(\frac{h}{t^3}+\frac{\log t}{h t^2}\right).
\]
Applying the same estimate at \(t\pm h\) in (11) gives the first line of (1).

For later use the same monotonicity proves that if \(J(t)\sim K t^{-d}\) with \(d,K>0\), then \(F_\infty(t)\sim dK t^{-d-1}\).
Bound \(B(t)\) by the adjacent averages of length \(\eta t\) for \(0<\eta<1\), multiply by \(t^{d+1}\) and let \(t\) tend to infinity.
The two bounds tend to \(dK\) as \(\eta\downarrow0\).
Use \(h=\sqrt t\) in (11).

Now use the [two bounds of C1215 (1)](Yin_C_A1215_v1.md#uniform-bounds-and-approximation).
The identity
\[
                   D_{p,s}=p\int_0^\infty t^{p-1} F_s(t)\,dt           \tag{12}
\]
gives the threshold on the line for \(v>0,\ \mu=0\).
For \(p=2\), replacing \(F_n\) by \(F_\infty\) through \(\sqrt n\) costs \(O(1)\) by the \(C/n\) estimate, and the remaining finite-level integral is \(O(1)\) by the exponential factor.
The error term in the first line of (1) is integrable against \(dt/t\) for large \(t\).
This gives the second moment assertion.
For \(p>2\) the upper estimate is [C1215 (2)](Yin_C_A1215_v1.md#uniform-bounds-and-approximation).
The first line of (1) and the \(C/n\) comparison give \(F_n(t)\ge c/t^2\) for \(T\le t\le c'\sqrt n\), with \(T\) large and \(c'>0\) sufficiently small.
Integrating gives the lower bound and completes (1).

### Exponential tails in the remaining cases

Take \(n>2r\).
The inverse entry of the finite matrix from column \(j\) to row \(i\) has modulus
\[
             \frac{\prod_{k\in I}|a_k|}{|f_j|\,|1-zP_n|},              \tag{13}
\]
where \(I\) goes forward from \(i\) up to but excluding \(j\), empty when \(i=j\).
This follows from the equations preceding (5), since the wrap phase in the numerator has modulus one.
For \(\mu>0\) divide numerator and denominator by \(|P_n|\).
In this case use the complementary arc, including the full circle when \(i=j\), and replace the phase factor in the denominator by \(|1-z^{-1}/P_n|\).
For \(\mu<0\) leave (13) unchanged.
In either case the numerator is now \(\exp(\sum_{k\in I'} Z_k)\) on the chosen arc \(I'\).
For all complex \(w\) and \(0<\epsilon<1\),
\[
                 \Pr_z(|1-zw|\le\epsilon)\le C\epsilon .              \tag{14}
\]
For \(\epsilon<1/2\) a nonempty event requires \(1/2\le |w|\le3/2\), and the admissible angles lie in an arc of length \(O(\epsilon)\).
This proves (14) also for the inverse phase.
Thus negative moments of this factor of order below one are bounded uniformly in \(w\).

When \(\mu\ne0\) the mean of \(Z_j\) is negative.
Color the positions of the circle with at most \(2r+1\) colors so that positions within circular distance \(r\) have different colors.
Greedy coloring suffices, and each color uses disjoint sets of letters.
For sufficiently small \(\eta>0\), Hölder's inequality and independence within colors give
\[
           \mathbb E\exp\left(2\eta\sum_{k\in I'} Z_k\right)
              \le\big(\mathbb E e^{2\eta(2r+1) Z_0}\big)^{|I'|/(2r+1)}
              \le e^{-c|I'|}.
\]
Take \(\eta<1\) small enough also for \(\mathbb E |f_0|^{-2\eta}<\infty\).
By (14) and Cauchy–Schwarz the \(\eta\)-moment of each inverse entry is at most \(C e^{-c'|I'|}\).
There are at most \(n\) entries at each arc length.
For any finite matrix \(Y\), \(\sum_i s_i(Y)^\eta\le\sum_{i,j}|Y_{ij}|^\eta\) for \(0<\eta\le2\).
Indeed the diagonal entries of \(Y^*Y\) are convex combinations of its eigenvalues by a doubly stochastic matrix of squared unitary entries.
Use concavity of \(x^{\eta/2}\) and then subadditivity on each diagonal entry.
The averaged normalized inverse moment is therefore bounded, proving the claimed exponential tail for all these circles.
By (5) the determinant difference equals \(n^{-1}\mathbb E(\sum_{j<n}Z_j^\circ)_+\), so the same exponential moment bound on a full circle gives exponential convergence.

Suppose now that \(\mu=v=0\).
Translate the starting index of the letters so that \(H_j\) depends on positions \(j-r,\ldots,j\), and let \(\mathcal F_j\) be the past through \(j\).
Set
\[
       B_j'=\sum_{l=1}^r\mathbb E(H_{j+l}\mid\mathcal F_j),
             \qquad d_j=H_j+B_j'-B_{j-1}'.
\]
The last summand of \(B_j'\) has conditional mean zero given \(\mathcal F_{j-1}\) by independence, and the other terms telescope in conditional expectation, giving \(\mathbb E(d_j\mid\mathcal F_{j-1})=0\).
For \(r=0\) the sums are empty and the conclusion follows directly.
The \(B_j'\) depend only on the last \(r\) letters and have a finite exponential moment in absolute value by convexity.
The \(d_j\) are orthogonal with equal second moments.
The partial sums of \(H_j\) and of \(d_j\) differ by a boundary term bounded in \(L^2\).
Thus \(v=\mathbb E d_0^2=0\), proving \(H_j=B_{j-1}'-B_j'\) almost surely.
This identity of finite blocks holds also on every sufficiently large circle.
It gives \(S_n^\circ=0\) and the exact equality of determinants by (5).

Put \(D=\operatorname{diag}(e^{B_{j-1}'})\), and let \(U_z\) be the cyclic shift with wrap phase.
The finite matrix factors as
\[
    \operatorname{diag}(f_j) D
         \big(I-\operatorname{diag}(a_j/|a_j|)U_z\big) D^{-1}.
\]
The weighted unitary has the \(n\)-th roots of \(z\prod_j a_j/|a_j|\) as its eigenvalues.
Averaging their normalized counting measure in \(z\) gives circle Haar measure.
Thus the middle factor has an exponential small singular value bound on the logarithmic scale by (14).
So do each of the three diagonal factors by their log moments with exponential tails.
For a product of four square matrices the count at \(e^{-t}\), including zero, is at most the sum of their counts at \(e^{-t/4}\).
Indeed restrict successively to vectors whose intermediate images lie in each successive large singular subspace, losing at most its codimension at each step.
On the remaining subspace the product expands by a factor strictly above \(e^{-t}\).
This proves (2) on all large circles in this case as well.

Pass to the line by (1) of C1215 and absorb the finitely many remaining levels in the constants.
For each such level the smallest positive singular value has logarithm with exponentially decaying negative tail by the nonzero maximal minor argument of [C1215](Yin_C_A1215_v1.md#the-smallest-positive-singular-value), including the convention in case the matrix vanishes.

### An independent weight with small drift

In (3) write \(y_j=e^{i\theta_j}\) with \(-\pi\le\theta_j<\pi\).
For a fixed choice of these angles the operator is \(X_\delta=1-e^\delta(1-x)u\), where
\[
             \delta=\delta(\theta)=
                     \log\left(1+\sum_{j=1}^b |1-e^{i\theta_j}|^{2m}\right).
\]
In the remaining proof of (4) a subscript \(\delta\) denotes the law or quantity at this fixed drift, with the moving lamp and the phase still averaged.
We will use bounds uniform for \(0\le\delta\le D\) where \(D\ge1\) is any fixed upper bound.

For Haar \(x\) let \(W=-\log|1-x|\).
It has a finite exponential moment in absolute value, mean zero and variance \(v_0=\pi^2/12\).
For the last two assertions expand \(-\log|1-\rho e^{i\theta}|\) for \(0<\rho<1\) as \(\sum_{k\ge1}\rho^k\cos(k\theta)/k\).
The limit in \(L^2\) is the stated logarithm, by domination from \(|1-\rho e^{i\theta}|^2\ge\rho|1-e^{i\theta}|^2\) for \(\rho\ge1/2\) and square integrability of the logarithmic singularity.
Orthogonality gives variance \(\frac12\sum_{k\ge1} k^{-2}=\pi^2/12\), the sum evaluated for instance by Parseval on the function \(\theta\) on \((-\pi,\pi)\) with sine coefficients \(2(-1)^{k+1}/k\).
Thus \(\mu=\delta\) and the increments for (7) are the independent variables \(Z_j=W_j-\delta\) with \(W_j\) copies of \(W\).

Write \(k_t(\delta)=k_t(Z)\).
We prove
\[
 \begin{split}
       k_t(\delta)&\le C t^{-1}e^{-c\delta t}\quad(t\ge1),\\
       t k_t(\delta)&\longrightarrow\Phi(a)
             \quad\text{whenever }t\rightarrow\infty,\quad
                                    t\delta\rightarrow a\in[0,\infty).
 \end{split}                                                         \tag{15}
\]
The case \(\delta=0\) follows from (10).
For \(\delta>0\) use the reflected sequence \(q_j\) with gains \(U_j,L_j\) defined above.
The mean per step of the upper gains tends to \(k_t(\delta)\), and that of the lower gains to \(k_t(\delta)+\delta\) by telescoping \(q_j\).
For \(s>0\) small with \(\mathbb E e^{s(W-\delta)}\le1\), independence of \(q_j\) and \(Z_j\) gives
\[
 \mathbb E(e^{s q_{j+1}}-e^{s q_j})
       \le -e^{st}\mathbb E(e^{s U_j}-1)
                            +\mathbb E(1-e^{-s L_j}).                \tag{16}
\]
Indeed the two terms are exactly the corrections at the two endpoints.
Equality holds when the exponential moment is one.
Average over time at fixed \(t,\delta,s\).
The left average tends to zero by boundedness.
Using \(e^{sU}-1\ge sU\) and \(1-e^{-sL}\le sL\) gives
\[
                          (e^{st}-1)k_t(\delta)\le\delta.             \tag{17}
\]
Since \(\log\mathbb E e^{sW}=\tfrac12 v_0 s^2+O(s^3)\) by the exponential moment, one can take \(s=c_0\delta\) with \(c_0>0\) small uniformly on \([0,D]\).
This proves the upper bound in (15).

For sufficiently small \(\delta>0\) choose a positive \(s=s(\delta)\) with \(\log\mathbb E e^{sW}=s\delta\).
The expansion divided by \(s\) and continuity give such a root between \(\delta/v_0\) and \(3\delta/v_0\), with \(s/\delta\rightarrow 2/v_0\).
Suppose \(t\delta\) stays bounded.
Then \(e^{st}\) is bounded and the limiting mean per step of \(U_j+L_j\) is \(O(1/t)\).
The limit superior in time of the mean of \((U_j^2+L_j^2)e^{s(U_j+L_j)}\) tends to zero as \(t\) tends to infinity along these parameters.
Indeed for \(U_j+L_j\le R\) use \(R e^{sR}(U_j+L_j)\), and above \(R\) use the uniform exponential tail from \(U_j+L_j\le |W_j|+D\), taking \(s\) sufficiently small.
First send \(t\) to infinity for fixed \(R\), then send \(R\) to infinity.
Apply the second order exponential remainder bound to (16) with equality, average in time and divide by \(s\).
It follows that
\[
                    (e^{st}-1)k_t(\delta)=\delta+o(s).
\]
For \(t\delta\rightarrow a>0\) this gives the claimed limit.
When \(t\delta\rightarrow0\) through positive values, the error after solving for \(tk_t(\delta)\) is also \(o(1)\), since \(e^{st}-1\ge st\).
This gives \(v_0/2\), agreeing with (10) at \(\delta=0\).

For this family the sharper form of (8) with \(u=\sqrt t\) gives
\[
                   t J_\delta(t)\rightarrow\Phi(a)
              \quad\text{when }t\delta\rightarrow a,\quad t\rightarrow\infty .
\]
Using \(u=t/2\) instead gives \(0\le tJ_\delta(t)\le C e^{-c\delta t}\) for \(t\ge2\), decreasing \(c\) if necessary since \(\delta\le D\).

### The two leading constants with fixed coordinates

The angle measure is \(d\theta/(2\pi)^b\).
For fixed \(b,m\), throughout the angle box \(\delta(\theta)\) is comparable to \(A(\theta)\) by the sine bounds and boundedness of \(\sum_j|1-e^{i\theta_j}|^{2m}\).
Moreover
\[
          t\delta(t^{-1/(2m)}\xi)\rightarrow A(\xi)
\]
for every \(\xi\).
The integrated regularized difference for (3) is the mean of \(J_{\delta(\theta)}(t)\), by the conditional measure formula of [C1215](Yin_C_A1215_v1.md#singular-measures-and-averages).
The limiting logarithm at fixed \(\delta\) is \(\delta\), and the operators are injective by the circle formula for all \(n\ge1\) and the line rank.
Change variables to \(\theta=t^{-1/(2m)}\xi\) and extend the integrand by zero outside the scaled box.
The bound \(Ce^{-c A(\xi)}\) after multiplication by \(t\) is integrable.
Dominated convergence gives
\[
   \lim_{t\rightarrow\infty} t^{1+\beta}J(t)
              =\frac1{(2\pi)^b}\int_{\mathbb R^b}\Phi(A(\xi))\,d\xi .
\]
The limit is finite and positive.
Apply (11) and the monotonicity argument following it with \(d=1+\beta\) to obtain the first formula of (4).

Next (5) for this weight gives
\[
       \sqrt n\,(\mathcal P_{n,\delta}-\delta)
                =\mathbb E\left(n^{-1/2}\sum_{j=0}^{n-1}W_j
                                               -\sqrt n\,\delta\right)_+ .
\]
When \(\sqrt n\,\delta\rightarrow a\) this tends to \(\Psi(a)\) by (6).
For all sufficiently large \(n\) the expression is at most \(C e^{-\sqrt n\,\delta}\), since \(w_+\le e^w\) and \((\mathbb E e^{W/\sqrt n})^n\) is bounded by the expansion used for (17).
Change variables now by \(\theta=n^{-1/(4m)}\xi\).
The same domination proves the second formula of (4), again with positive finite constant.
If \(b=0\) both calculations simply use \(\delta=0\).

### Uniform estimates in both period and drift

We prove at fixed drift that
\[
    F_{n,\delta}(t)\le C(1+t)^{-2}
                   \exp\big(-c\delta t-c\min(t^2/n,t)\big)            \tag{18}
\]
with constants uniform for \(\delta\in[0,D]\).
Here the smallest positive singular value is the smallest singular value almost surely.
Let \(L_{n,\delta}\) be the positive part of minus its logarithm.
Use the complementary form of (13) also at \(\delta=0\).
Since \(f=1\), taking \(n\) times the largest inverse entry gives
\[
       L_{n,\delta}
        \le \log n+\max_I\left(\sum_{j\in I}(W_j-\delta)\right)_+
                   +\log^- |1-z^{-1}/P_n|,                           \tag{19}
\]
where \(\log^- v=(-\log v)_+\) and \(I\) ranges over cyclic arcs.
The product \(P_n\) is nonzero almost surely.
By (14) the last term has a uniform exponential tail conditional on the letters.

Two bounds for the arc maximum will be used.
A cyclic arc is a union of at most two ordinary intervals, so an arc sum above \(w\) gives an ordinary interval sum above \(w/2\).
For \(w\ge4\) this forces \(K_n(Z,w/4)\ge w/4\).
By (7), Markov's inequality and (15), the probability is at most
\[
                              C n w^{-2} e^{-c\delta w}.              \tag{20}
\]
For the second bound discard the nonpositive drift.
Every ordinary interval sum is a difference of two partial sums of \(W_j\).
For either sign the probability that a signed partial sum reaches \(h>0\) by time \(n\) is at most \(e^{-s h}(\mathbb E e^{\pm sW})^n\) for small \(s>0\).
Indeed condition on the time of the first such visit, and the remaining exponential moment is at least one by centering and independence.
Taking \(s\) a sufficiently small constant times \(\min(h/n,1)\) gives an upper bound \(C e^{-c\min(w^2/n,w)}\) for the arc event, using \(h=w/4\).

For \(t\ge\max(16,4\log n)\), (19) and these estimates at \(w=t/4\) bound the probability of \(L_{n,\delta}\ge t\) both by \(C(1+n/t^2)e^{-c\delta t}\) and by \(C e^{-c\min(t^2/n,t)}\).
One can use non-strict thresholds throughout the two arc bounds.
These estimates still hold for \(1\le t<\max(16,4\log n)\) after adjusting constants.
Indeed \((\log n)^2/n\) is bounded and \(n\ge e^{t/4}\) when \(t\le4\log n\), so for the first bound choose \(cD<1/4\).
Taking the geometric mean gives
\[
   \Pr(L_{n,\delta}\ge t)
        \le C(1+\sqrt n/t)\exp\big(-c\delta t-c\min(t^2/n,t)\big),
                     \qquad t\ge1 .                                  \tag{21}
\]

Apply the [repeated cutting proof of C1215 (15)–(16)](Yin_C_A1215_v1.md#cutting-a-period) at this fixed \(\delta\).
The rank cost is bounded independently of \(\delta\), since a cut changes only the boundary rows.
At a depth of the tree with nominal length \(l=n/2^j\), a nonzero discrepancy requires a small singular value at the node or a child, each of length at most \(2l\).
Thus (21) gives the upper bound
\[
        C e^{-c\delta t}\sum_l (l^{-1}+t^{-1}l^{-1/2})
                                    e^{-c\min(t^2/l,t)}
\]
for the normalized expected count at \(t\ge1\).
Use C1215 (16) with powers \(1\) and \(1/2\).
This proves (18), including \(0\le t<1\) by increasing the constant.
The conditional comparison by \(C/n\) in C1215 (1) passes the bound to infinity with the last exponential factor removed.

### Moments of the mixed law

For \(c>0\), the angle integral of \(e^{-c\delta(\theta)t}\) is \(O_c((1+t)^{-\beta})\) by the same change of scale as for \(J\).
This proves the finite-period estimate in (4) from (18).
For the difference between finite and limiting masses at fixed \(\delta\), take the geometric mean of the \(C/n\) comparison and the sum of the two bounds from (18) and its limit.
After integration in \(\theta\) we obtain
\[
            |F_n(t)-F_\infty(t)|\le C n^{-1/2}(1+t)^{-1-\beta}.        \tag{22}
\]
In particular \(F_n(t)\ge c t^{-p_*}\) for \(T\le t\le c'\sqrt n\) with sufficiently large \(T\) and small \(c'>0\), by the first line of (4).
Use (12) to obtain the lower bounds for \(p>p_*\).
For the upper bounds integrate the finite-period estimate through \(\sqrt n\), then use the exponential cutoff exactly as in [C1215](Yin_C_A1215_v1.md#integration-and-limits) with the power \(p-p_*-1\) of \(t\) in the tail.
For \(p=p_*\) the tail beyond \(\sqrt n\) contributes \(O(1)\), and (22) contributes only \(O(1)\) through \(\sqrt n\) when the finite mass is replaced by the limiting one.
The first line of (4) yields
\[
        p_*\int_1^{\sqrt n} t^{p_*-1}F_\infty(t)\,dt
                    \sim \tfrac{p_*}{2}c_{b,m}\log n .
\]
For \(p<p_*\) use (12) and dominated convergence.
This proves all the moment assertions, including the exact threshold on the line.
Every nonnegative rational number is \(b/(2m)\) for integers \(b\ge0,\ m\ge1\).

### Comparison with random hopping operators

For the self-adjoint matrix
\[
                      \mathcal H=\begin{pmatrix}0&X\\X^*&0\end{pmatrix}
\]
use half the sum of the two diagonal traces, so its spectral law has mass one.
Its absolute value has diagonal blocks \(|X^*|,|X|\) with the same law by polar decomposition.
Its spectrum with this trace is symmetric by conjugation by the diagonal signs.
Consequently \(F_\infty(t)\) is the mass of \(0<|E|\le e^{-t}\) for \(\mathcal H\), twice the mass on the positive side.
Changing the outer endpoints from closed to open does not affect a positive leading coefficient in (1), by comparison at \(t\) and \(t+1\).

For example choose \(f_j,g_j\) with independent identical nonconstant positive laws at every edge, using the same strictly positive Laurent polynomial on two distinct moving lamp coordinates at each site.
On interleaving the two components at successive positions the off-diagonal entries are the consecutive edge weights \(f_j,-g_j\).
A diagonal sign change on the line removes the signs, preserving diagonal spectral measures.
This is the independent edge setting of [Kotowski and Virág, Theorem 1.1, arXiv v1 p. 2](../literature/pdf/KV17--arxiv.pdf#page=2).
Our \(v\) is \(2\operatorname{Var}(\log f_0)\), and \(v/2\) agrees with their two-sided coefficient.
See also their [lamplighter discussion on p. 29](../literature/pdf/KV17--arxiv.pdf#page=29).
For the member \(b=0\) of (3) the moduli alternate between \(1\) and \(|1-x_j|\), so that independent identically distributed edge specialization does not apply.
We have made no use of the dependent version in their Theorem 3.10.

For a comparison with [De Moor, Sadel and Schulz-Baldes, arXiv v2 (1)](../literature/pdf/DSS23--arxiv-v2.pdf#page=2), take \(f=1,\ g=1-\rho x\) for \(0<\rho<1\).
The balanced scalar example has \(L=1\), on-site term one and successive coupling moduli \(|1-\rho x_j|\).
Indeed the phases of line edges can be removed successively by a diagonal unitary.
The moduli have the form \(1+2\rho\omega_j\) with \(|\omega_j|\le1/2\), and their logarithms have mean zero by the power series above.
With this constant on-site term their \(\kappa\) is the reciprocal of the coupling modulus.
Thus [Theorem 1 (3) there](../literature/pdf/DSS23--arxiv-v2.pdf#page=3) gives the one-sided coefficient \(\mathbb E[(\log\kappa)^2]/4=v/4\), agreeing with (1) after the change of normalization.
Their theorem gives a sharper remainder in that setting.
These comparisons concern the stated coefficients in the overlapping models.
The argument here works with overlapping blocks of letters, also allowing a Laurent coefficient to approach zero, and obtains the estimates for varying drift and periodic lamps directly.

## Current assessment

[Selected decision](#decision-reviewed-lamp-thresholds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:41 |
| status | open |
| reason | This proposal derives exact scalar asymptotics and integral examples with rational moment thresholds. The dependence on the drift, the phase estimate and the integration over fixed variables require review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) for moving lamps and the specified family with fixed coordinates, including kernel conventions, moments and determinant errors. |
| argument | [Argument](#argument) | Gaussian calculation, disjoint interval recurrence, spectral comparison, drift estimates, period bounds and both integrals of the leading constants. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | The triangular minor and complement calculation and the monotone comparison with the derivative, adapted here to different laws and two weights. |
| dependency | [C1207](Yin_C_A1207_v1.md#decision-reviewed-cyclic-products) | Equation (3) for exponential log moments of the Laurent coefficients and their inverses. |
| dependency | [C1208](Yin_C_A1208_v1.md#decision-reviewed-lamp-approximation) | Line and periodic Haar representations, scalar determinant formula, rank and convergence. |
| dependency | [C1215](Yin_C_A1215_v1.md#statement) | Equations (1)–(2) for singular mass comparisons, finite-period upper bounds and conditional measures. |
| dependency | [C1215 cutting argument](Yin_C_A1215_v1.md#cutting-a-period) | Repeated rank cuts and (15)–(16) there, used with the drift-dependent probability in (21). |
| support | [KV17](../literature/pdf/KV17--arxiv.pdf#page=2) | Theorem 1.1 and Section 4.3 for comparison of the two-sided coefficient in the independent edge case. |
| support | [DSS23](../audits/literature/DSS23/readme.md#unaudited-discovery-overview) | Model (1) and Theorem 1 (3) at unit on-site term and one orbital per component, for comparison of the one-sided coefficient. |

### Decision reviewed-lamp-thresholds

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:53 |
| status | proved |
| reason | I accept the variance calculation, clipping estimates, drift alternatives and integration of the conditional laws after independent inspection. The [deletion issue in KV17](../audits/literature/KV17/Yin_U001.md#kv17-u001) affects no input to these proofs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) for moving lamps and the specified family with fixed coordinates, including kernel conventions, moments and determinant errors. |
| argument | [Argument](#argument) | Gaussian calculation, disjoint interval recurrence, spectral comparison, drift estimates, period bounds and both integrals of the leading constants. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | The triangular minor and complement calculation and the monotone comparison with the derivative, adapted here to different laws and two weights. |
| dependency | [C1207](Yin_C_A1207_v1.md#decision-reviewed-cyclic-products) | Equation (3) for exponential log moments of the Laurent coefficients and their inverses. |
| dependency | [C1208](Yin_C_A1208_v1.md#decision-reviewed-lamp-approximation) | Line and periodic Haar representations, scalar determinant formula, rank and convergence. |
| dependency | [C1215](Yin_C_A1215_v1.md#statement) | Equations (1)–(2) for singular mass comparisons, finite-period upper bounds and conditional measures. |
| dependency | [C1215 cutting argument](Yin_C_A1215_v1.md#cutting-a-period) | Repeated rank cuts and (15)–(16) there, used with the drift-dependent probability in (21). |
| support | [KV17](../literature/pdf/KV17--arxiv.pdf#page=2) | Theorem 1.1 and Section 4.3 for comparison of the two-sided coefficient in the independent edge case. |
| support | [DSS23](../audits/literature/DSS23/readme.md#unaudited-discovery-overview) | Model (1) and Theorem 1 (3) at unit on-site term and one orbital per component, for comparison of the one-sided coefficient. |
| review | [R1167](../audits/reviews/Yin_R_A1167_v1.md#finding) | All parts of the statement, the argument, the uses of C1206–C1208 and C1215 and the normalization of the two comparisons. |
