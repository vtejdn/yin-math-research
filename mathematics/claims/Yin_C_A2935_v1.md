---
author: Yin
---

# The spectral median of one coefficient at a prescribed power

For Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested the typical spectrum of the positive coefficients in [C2932](Yin_C_A2932_v1.md#positive-coefficients-at-a-fixed-shift-degree).
The matrix of [C2923](Yin_C_A2923_v1.md#two-choices-of-sites) gives a limit at each fixed ratio of power to shift degree.
With one more scalar coordinate, the single power \(q^2+1\) at shift degree \(q\) recovers the omitted logarithm.
All estimates for this second measurement up to the regularized quantity are uniform, including for matrices with kernel.

## Statement

### A single positive coefficient

Use a nonzero \(B\in M_k(\mathbb ZG)\) for any discrete group \(G\), with total absolute coefficient sum at most \(b\), and integers \(k,b\ge1,\ m\ge b^4+b^2\).
Use the independent matrix \(T=T_m\) of C2923, of size \(k^2+1\), on \(G^k\wr\mathbb Z\).
Write \(u\) for the shift, \(e\) for the last coordinate and \([\,\cdot\,]_q\) for the part of shift degree \(q\), including the shift.
Write \(\tau\) for the group probability trace and \(\mathrm t\) for its sum on matrix diagonals.
Let \(H=B^*B\), with summed spectral law \(\mu_H\), and put
\[
  \Phi(w)=\int\log(1+x/(w+x^2))\,d\mu_H(x)\quad(w>0),
   \qquad
  \log E=\mathrm t\log(I+H)-2\mathcal P_G(B)=\Phi(0+).
\]
Here \(\mathcal P_G\) omits zeros, so \(\log E\) may be infinite.

Use the integral matrix of size \(k^2+2\) and its scalar coefficient
\[
     \widehat T=\begin{pmatrix}T&e\\0&m\end{pmatrix},\qquad
     W_{n,q}=u^{-q}
       \begin{pmatrix}e^*&0\end{pmatrix}[\widehat T^{n+1}]_q
                  \begin{pmatrix}0\\1\end{pmatrix},\qquad n\ge q\ge1 .
\]
Then \(W_{n,q}\) is an integral group-ring element on the \(q\) consecutive sites, with \(W_{n,q}\ge m^{n-q}I\).
Define
\[
     D_{n,q}=\frac1q\log(m^{q-n}W_{n,q}),\qquad
     \Xi(t)=\inf_{y>0}\left\{\Phi(m(e^y-1))+(t-1)y\right\}
                                    \qquad(t\ge1).                     \tag{1}
\]
For \(t=n/q\ge2\) we have
\[
              \boxed{\quad
                 \tau|D_{n,q}-\Xi(t)I|
                      \le C_k\frac{\log(2n)}{\sqrt q}.
               \quad}                                                  \tag{2}
\]
Here and below the constants indicated by \(k\) are computable just in \(k\).

In particular for **any median** \(w_q\) of the regular spectral probability law of \(W_{q^2,q}\),
\[
         \boxed{\qquad
              \frac{\log w_q-(q^2-q)\log m}{q}
                     \longrightarrow \log E .
         \qquad}                                                       \tag{3}
\]
This holds also for any fixed interior quantile.
The difference from \(\Xi(q)\) is at most \(2 C_k\log(2q^2)/\sqrt q\) for medians at \(q\ge2\).
We do not assert such a uniform rate from \(\Xi(q)\) to \(\log E\).

Take \(m=b^4+b^2\), for example.
Boundedness of the normalized median logarithms is equivalent to individual finiteness.
Boundedness uniformly over a family at fixed \(k,b\) is equivalent to its uniform lower bound, including on one fixed original group, with explicit transfer both ways.
A common upper bound \(C\) gives \(\mathcal P_G(B)\ge-C/2\).
A lower bound \(-F\) gives the common upper bound \(k\log(1+b^2)+2F+C'_k\).
The zero input again needs no test.
All groups in the construction are torsion-free for torsion-free inputs.
The test does not establish such bounds on the whole class.

### The original coefficient without the extra coordinate

In the notation of [C2932 (1), (5)](Yin_C_A2932_v1.md#statement), use
\[
  r_0=m-\inf(\sigma(H^2)\setminus\{0\}),\qquad
  A(r)=r^{-1}\prod_{i=1}^k g_i(r-m),\quad r>r_0,\qquad
  P_{n,q}=u^{-q} e^*[T^n]_q e .
\]
The product uses the indicated independent copies, with support inverses as in that claim.
For every \(1\le t<\infty\), as \(q\to\infty,\ n\ge q,\ n/q\to t\),
\[
       q^{-1}\log P_{n,q}\quad\longrightarrow\quad
          \inf_{r>r_0}\{\tau\log A(r)+t\log r\}                          \tag{4}
\]
in trace probability.
Here a kernel contributes the value \(-\infty\).
Convergence means that the spectral mass outside any fixed neighborhood of the displayed finite value tends to zero.
We make no estimate of the log integral on that exceptional mass.

## Argument

### Independent sites and a change of weights

By [C2932 (5)–(6)](Yin_C_A2932_v1.md#positive-coefficients-at-a-fixed-shift-degree), with norm convergence,
\[
   A(r)=\sum_{j\ge1}a_j r^{-j},\quad a_1=I,\quad a_j\ge0,\qquad
   P_{n,q}=\sum_{j_1+\cdots+j_q=n}\bigotimes_{i=1}^q a_{j_i},
      \qquad
   \sum_{j\ge q}r^{-j}P_{j,q}= A(r)^{\otimes q}.
\]
All indices in tensor sums are positive.
The upper right block of the augmented power gives
\[
             W_{n,q}=\sum_{j=q}^n m^{n-j} P_{j,q}.                     \tag{5}
\]
This proves positivity and the lower bound since \(P_{q,q}=I\).
The coefficients use only \(q\) direct product sites after removing the shift.
By [C2923 (8) and the determinant calculation there](Yin_C_A2923_v1.md#moment-comparisons) and the [positive increments of C2922](Yin_C_A2922_v1.md#telescoping-the-positive-increments),
\[
              \tau\log(r A(r))=\Phi(r-m)\quad(r>m),
\]
with \(\Phi(0+)=\log E\) by monotone convergence, giving zero contribution from \(x=0\).

For each \(r>r_0\) put \(A=A(r)\) and
\[
     E_j=A^{-1/2}a_j r^{-j} A^{-1/2},\qquad
     E^{(q)}_l=\sum_{j_1+\cdots+j_q=l}\bigotimes_i E_{j_i}.
\]
Each family consists of positive operators summing to the identity.
We have
\[
     r^{-l}P_{l,q}
          =(A^{1/2})^{\otimes q} E^{(q)}_l (A^{1/2})^{\otimes q}.        \tag{6}
\]
The traces \(\tau E^{(q)}_l\) are the probabilities for a sum of \(q\) independent lengths, each with law \(\Pr(J=j)=\tau E_j\).
This follows by taking the product trace of each term and does not assume commutation of different \(E_j\).
The law has an exponential tail for each fixed \(r>r_0\) by convergence at a smaller radius.

We use the following consequence of (6).
If \(0\le C\le I\) and \(\tau C\ge1-\epsilon\), the projection \(Q=\mathbf1_{[1/2,1]}(C)\) has trace at least \(1-2\epsilon\).
For \(V=(A^{1/2})^{\otimes q}\), at any threshold \(a>0\) the spectral mass of \(V C V\) below \(a/2\) is at most that of \(V^2\) below \(a\), plus \(2\epsilon\).
Indeed intersect the spectral space of \(V^2\) at or above \(a\) with the kernel of \((I-Q)V\), losing at most \(2\epsilon\) in trace by the rank of the latter map.
The form of \(VCV\) on this intersection is at least \(a/2\).
This proves the claim by intersection with the lower spectral space.
The upper bound \(V C V\le V^2\) needs no such loss.

### Bounds on the random length

Take \(r=me^y,\ y>0\).
For \(b_i=B^*e_i,\ C_i=H^2+\sum_{j\le i}b_jb_j^*\) formed before placing the \(i\)-th pair \(b_i,C_{i-1}\) into its designated copy, the series of the \(i\)-th factor is
\[
      g_i(r-m)=1+\sum_{l\ge1} b_i^*(m-C_{i-1})^{l-1}b_i\,r^{-l}.
\]
Thus \(J\) has the law of \(1+\sum_i J_i\) for independent nonnegative lengths.
The probabilities for \(J_i\) are the traces of the terms in this series conjugated on both sides by \(g_i(r-m)^{-1/2}\).
Indeed \(A\) is the tensor product of these factors divided by \(r\), so the traces in the product expansion factor.
For \(l\ge1\),
\[
 \Pr(J_i=l+1)\le e^{-y}\Pr(J_i=l),\qquad
 \Pr(J_i=l)\le (b^2/m)e^{-ly}\le e^{-ly}.
\]
The first bound uses \(0\le m-C_{i-1}\le m I\), and the second also uses \(g_i\ge I\).
Therefore with \(\mu(y)=\mathbb E J\),
\[
     \mu(y)-1\le k e^{-y}/(1-e^{-y})^2,\qquad
     \Pr(J_i\ge l)\le e^{-(l-1)y}\quad(l\ge1).
\]
For \(0<y\le Y_k=\log(16k+1)\) this gives
\[
                     \operatorname{Var}(y J)\le C_k                  \tag{7}
\]
by summing \(y^2(2l-1)e^{-(l-1)y}\) and using the second moment bound on each factor.
In particular \(\mu(Y_k)<3/2\).
The mean is continuous for positive \(y\) by local uniform convergence.

For \(t=n/q\ge2,\ 1\le z\le\sqrt q\), choose \(0<y\le Y_k\) so that
\[
                   y(t-\mu(y))=z/\sqrt q .                            \tag{8}
\]
At \(Y_k\) the left side exceeds one and as \(y\downarrow0\) its limsup is at most zero since \(\mu(y)\ge1\).
Thus the choice exists and \(y\ge1/(t\sqrt q)\).
By (7) the probability of the interval
\[
                  n-2z\sqrt q/y\le J^{(q)}\le n
\]
for the sum \(J^{(q)}\) of the \(q\) lengths is at least \(1-C_k/z^2\), by the second moment inequality.
This allows the desired total length to exceed the typical length.
The extra scalar coordinate in (5) pays for precisely that difference.

### The uniform estimate

Write \(F_y=\Phi(m(e^y-1))+(t-1)y\).
Using \(V\) from (6) at \(r=me^y\), we have the exact equality
\[
        m^{q-n}W_{n,q}
                =m^q e^{ny} V\left(\sum_{l\le n}e^{-(n-l)y}
                                               E^{(q)}_l\right)V.      \tag{9}
\]
The middle sum is at most \(I\).
For \(y\) from (8) it is at least \(e^{-2z\sqrt q} C\), where \(C\) is the sum of the \(E^{(q)}_l\) over the interval just obtained.
In particular \(0\le C\le I\) and \(\tau C\ge1-C_k/z^2\).

For every \(y\ge1/(t\sqrt q)\),
\[
            0\le\log(r A(r))\le k\log(1+1/y)\,I
                              \le k\log(1+n)\,I .
\]
This follows from \(\|g_i\|\le1+b^2/(r-m)\) and \(b^2\le m\).
Consequently the spectral law of
\(q^{-1}\log(m^q e^{ny}V^2)\)
is the law of the average of \(q\) independent samples from the spectral law of \(\log(r A(r))\), shifted by \((t-1)y\).
Its mean is \(F_y\), and its variance is at most \(k^2\log^2(1+n)/q\).

For the upper tail choose \(y\ge1/(t\sqrt q)\) with \(F_y\le\Xi(t)+2/\sqrt q\).
Indeed raising any near-minimizer to this lower threshold if necessary increases the linear term by at most \(1/\sqrt q\), while \(\Phi\) is decreasing.
For the lower tail choose \(y\) from (8), using only \(F_y\ge\Xi(t)\).
The spectral comparisons after (6), the loss \(2z\sqrt q+\log2\) in the unnormalized logarithm for the lower bound in (9), and the variance estimate give
\[
  \tau\mathbf1_{(C_k z\log(2n)/\sqrt q,\infty)}(|D_{n,q}-\Xi(t)I|)
          \le C'_k/z^2 \qquad(1\le z\le\sqrt q).                       \tag{10}
\]
At all points \(D_{n,q}\ge0\), and the upper choice in (9) gives
\[
                  D_{n,q}\le \big(\Xi(t)+2/\sqrt q+k\log(1+n)\big)I .
\]
Also \(0\le\Xi(t)\le k\log(1+t)+1\) by using \(y=1/t\).
Thus the absolute difference is everywhere at most \(C_k\log(2n)\).
Increasing the constant in the threshold in (10), we may integrate that bound up to the end of the range.
The integral of \(z^{-2}\) from one to infinity is finite.
This proves (2).

### The logarithm at the endpoint

The function \(\Xi(t)\) increases weakly to \(\log E\) as \(t\to\infty\).
Its upper bound by \(\log E\) follows by letting \(y\downarrow0\).
For \(a>0\), splitting at \(a\) gives the lower bound
\[
          \Xi(t)\ge\min\{\Phi(m(e^a-1)),(t-1)a\}.
\]
Take \(t\to\infty\) and then \(a\downarrow0\), including the case of infinite \(\log E\).
An increasing affine transformation of \(\log W_{q^2,q}\) carries each median or interior quantile to one of \(D_{q^2,q}\).
If the transformed median differs from \(\Xi(q)\) by \(d\), at least half the mass has absolute deviation at least \(d\).
For a quantile of order \(v\in(0,1)\) use \(\min(v,1-v)\) instead.
This proves (3) and its estimate.

For the transfer use \(0\le\mathrm t\log(I+H)\le k\log(1+b^2)\).
The error in (3) relative to \(\Xi(q)\) has a computable common upper bound by maximizing \(\log(2q^2)/\sqrt q\) on \(q\ge2\).
At \(q=1\) the normalized logarithm vanishes.
The torsion assertion follows by projection to the shift group and then to every factor at every site.

### Locating a single unaugmented coefficient

For (4) put \(x_0=\log r_0,\ \psi(x)=\tau\log A(e^x)\), \(x>x_0\).
Use \(E_j\) from (6) at \(r=e^x\).
Differentiation gives
\[
 -\psi'(x)=\sum_j j\,\tau E_j=:\lambda(x),\qquad
 \psi''(x)=\tau\left(\sum_j j^2 E_j-D^2\right),
                   \qquad D=\sum_j j E_j .
\]
Indeed the series can be differentiated in norm on compact subintervals by using a smaller radius.
For the derivative of the logarithm under trace, expand about a sufficiently large scalar norm bound locally and cycle each term to obtain \(\tau(A^{-1}A')\), with derivatives in \(x\).
Differentiating again and cycling gives the displayed expression.
Inside the last trace the difference equals \(\sum_j(jI-D)E_j(jI-D)\).
It has positive trace since \(E_1\) is invertible and \(E_2\ne0\).
In fact zero trace would force first \(D=I\) and then \(E_2=0\), whereas \(a_2=\sum_i b_i^* b_i\) in the separate factors is nonzero.
Thus \(\lambda(x)\) decreases strictly from some \(\lambda_*>1\), possibly infinite, to one, with the latter limit from the first series term.

For any fixed \(x>x_0\), the log spectral law of \(A(e^x)^{\otimes q}\) divided by \(q\) concentrates at \(\psi(x)\) by the variance of an average of bounded independent variables.
The estimate \(P_{n,q}\le e^{nx} A(e^x)^{\otimes q}\) therefore gives the upper bound in probability in (4), testing each fixed \(x\).
The proposed value is finite since \(\psi(x)\ge-x\) and \(x_0\ge0\).

Suppose \(1<t<\lambda_*\) and take the unique \(x\) with \(\lambda(x)=t\).
This minimizes \(\psi(x)+t x\).
The estimate needed now is that \(E^{(q)}_n\) dominates a subexponential factor times a positive contraction of trace tending to one.
Choose a nonzero spectral projection \(K\) of \(E_2\) for an interval bounded away from zero, and \(d>0\) so small that both \(E_1,E_2\ge dK\).
Replace them in the list by \(E_1-dK,E_2-dK\) and add a single term \(2dK\).
Give the new term provisional length \(3/2\) and leave all other lengths unchanged.
The new list sums to \(I\) with the same scalar mean length \(t\).

Expand the tensor power of this list.
Each list of \(q\) choices has positive product operator, and the traces give the product probabilities.
The number \(l\) of new terms has mean \(2d(\tau K)q\).
Up to probability tending to zero we have \(l\ge d(\tau K)q\) and the provisional length differs from \(tq\) by at most \(q^{2/3}\), by the two variance bounds.
Call the sum of the product operators for these choices \(C_q\).
Then \(0\le C_q\le I\) and \(\tau C_q\to1\).

Split each new term equally between lengths one and two.
For a list retained in \(C_q\), the fraction of its operator going into \(E^{(q)}_n\) is \(2^{-l}\binom{l}{a}\), where the integer \(a\) is the number of lengths two needed among these \(l\) terms.
We have \(|a-l/2|\le |n-tq|+q^{2/3}=o(q)\) uniformly, so \(0\le a\le l\) eventually.
The central probability is at least \(1/(l+1)\), and moving \(o(q)\) steps from the center costs at most a factor two per step for all sufficiently large \(q\).
Hence \(E^{(q)}_n\ge e^{-o(q)} C_q\).
By (6) and the spectral comparison following it, this proves the required lower bound in probability at this \(t\).

### The two ends of the interval of lengths

For \(t=1\) the infimum is zero by letting \(x\to\infty\).
For \(n=q\) the coefficient is \(I\).
For \(n>q\) we use the following estimate, also needed at the other end.
For every \(0<\epsilon<r_0\) there is a projection \(K'\) of positive trace and a constant \(c>0\) with
\[
           a_j\ge c(r_0-\epsilon)^{j-2}K'\quad(j\ge2)
\]
by [C2932 (8)](Yin_C_A2932_v1.md#the-moment-exponent-of-the-active-part), taking the projection on an interval bounded away from zero of positive mass for the fixed positive operator there.
For \(l\) sites carrying total length \(l+b'\), \(b'\ge1\), keep the terms with all excess on a single site.
Since \(a_1=I\), these terms give
\[
    P_{l+b',l}\ge c (r_0-\epsilon)^{b'-1}
          \left(I-(I-K')^{\otimes l}\right).                            \tag{11}
\]
Indeed the sum of the \(l\) commuting copies of \(K'\) dominates the projection onto their joined ranges.
That projection has trace tending to one as \(l\to\infty\).
Taking \(l=q,\ b'=n-q=o(q)\) gives the result at \(t=1\).

It remains to consider \(\lambda_*<\infty\) and \(t\ge\lambda_*\).
Then \(\psi(x_0+)\) is finite by the bounded derivative near \(x_0\).
The infimum is \(\psi(x_0+)+t x_0\) by the sign of the derivative.
Fix \(1<t'<\lambda_*\) and take \(x'\) with \(\lambda(x')=t'\).
Reserve \(l=\lfloor\sqrt q\rfloor\) sites.
On the other \(q-l\) sites take the coefficient at length \(j=\lfloor t'(q-l)\rfloor\), to which the interior argument applies.
The remaining length is \(l+b'=n-j\), with \(b'/q\to t-t'>0\).
By [C2932 (6)](Yin_C_A2932_v1.md#positive-coefficients-at-a-fixed-shift-degree), \(P_{n,q}\) dominates the tensor product of these two coefficients.
Intersecting the high spectral events on the two separate factors costs a trace tending to zero.
Thus (11) gives the lower bound in probability
\[
                 \psi(x')+t'x'+(t-t')\log(r_0-\epsilon).
\]
Let \(t'\uparrow\lambda_*\), so \(x'\downarrow x_0\), and then \(\epsilon\downarrow0\).
This gives the required endpoint value and completes (4).

## Current assessment

[Selected decision](#decision-reviewed-single-median)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:57 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform trace deviation at finite ratios, one fixed power for the median and interior quantiles, bound transfer, and unaugmented coefficients at every finite limiting ratio. |
| argument | [Argument](#argument) | Positive weighted coefficients, spectral comparison, independent length estimates, the extra scalar coordinate, logarithmic endpoint and the two boundary regimes of the original coefficient. |
| dependency | [C2932](Yin_C_A2932_v1.md#decision-reviewed-exponential-copies) | Positive coefficient expansion and concatenation, support inverse and the long contribution at one site. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | Independent integral matrix, shift degree and trace logarithm of the product on independent sites. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Telescoping of positive increments and the omitted-zero identity. |

### Decision reviewed-single-median

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:02 |
| status | proved |
| reason | The augmented matrix gives the omitted logarithm from any median at the stated powers. The uniform error is relative to the regularized quantity. The proof for the unaugmented coefficient establishes convergence in probability at all the indicated ratios. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform trace deviation at finite ratios, one fixed power for the median and interior quantiles, bound transfer, and unaugmented coefficients at every finite limiting ratio. |
| argument | [Argument](#argument) | Positive weighted coefficients, spectral comparison, independent length estimates, the extra scalar coordinate, logarithmic endpoint and the two boundary regimes of the original coefficient. |
| dependency | [C2932](Yin_C_A2932_v1.md#decision-reviewed-exponential-copies) | Positive coefficient expansion and concatenation, support inverse and the long contribution at one site. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | Independent integral matrix, shift degree and trace logarithm of the product on independent sites. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Telescoping of positive increments and the omitted-zero identity. |
| review | [R2925](../audits/reviews/Yin_R_A2925_v1.md#finding) | Independent review of the power and degree, probability estimates with an explicit constant, quantile transfer, fixed ratios and endpoints. |
