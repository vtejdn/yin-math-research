---
author: Yin
---

# Small changes of covolume force concentration in a unimodular flag

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) I tested whether one can mix conjugate copies when the input projections in [C2369 (8)](Yin_C_A2369_v1.md#using-the-angles-in-a-flag) need not lie over an edge group in [C2354 v2](Yin_C_A2354_v2.md#statement).
The proposed change of coordinates needs a sublinear total variation of the logarithms of prefix covolumes and small diagonal compressions on average.
Already on orthogonal group labels these two requirements are incompatible.
On 30 December 2026 UTC I proposed comparing the entropies of a discrete Gaussian in the two bases.
The investigating agent for Yin obtained the quantitative bound below and checked the example.

## Statement

Let \(A\in {\rm GL}_m(\mathbb Z)\) have column Gram--Schmidt factorization \(A=UR\), where \(U=(u_1,\ldots,u_m)\) is orthogonal and \(R\) is upper triangular with diagonal \(r_j>0\).
Put \(s_j=\log r_j\) and \(w(s)=\min\{s^2,|s|\}\).
There is an absolute constant \(C\) such that
\[
  0\le m-\sum_{i,j=1}^m |u_j(i)|^4
  \le C\sum_{j=1}^m w(s_j).
  \tag{1}
\]
Thus \(\sum_j |s_j|=o(m)\) forces the sum of fourth powers to be \(m-o(m)\).
For example, consider the diagonal operator with entries \(g_i\), any distinct group unitaries in the left regular representation, and let \(L_j\) be its compression to the \(j\)-th orthogonal direction on the coordinate factor.
With the group trace \(\tau\) we have
\[
          L_j=\sum_i |u_j(i)|^2 g_i,\qquad
          \sum_j\tau(L_j^*L_j)=\sum_{i,j}|u_j(i)|^4 .                  \tag{2}
\]
One can take distinct conjugates of a single group element whenever its conjugacy class is infinite.
Thus even for centered labels the mean square compression tends to one under the sublinear variation hypothesis.
Here centered means that no \(g_i\) is the identity.

## Argument

Formula (2) follows from \(\tau(g_i^*g_l)=0\) for \(i\ne l\) and \(\tau(g_i^*g_i)=1\).
The prefix covolumes of the lattice on the columns are the partial products of the \(r_j\) by triangularity.

### The cost of a shift

Define
\[
 \Theta_r(t)=\sum_{n\in\mathbb Z} e^{-\pi r^2(n+t)^2},
 \qquad
 D_r(t)=\log\Theta_r(0)-\log\Theta_r(t).
\]
For every \(r>0\), \(D_r(t)\ge0\), and for \(4/5\le r\le5/4\) there is an absolute \(c>0\) with
\[
 D_r(t)\ge c(1-\cos(2\pi t)).
 \tag{3}
\]
Indeed, put \(f_r(x)=\sum_{n\in\mathbb Z}e^{-2\pi r^2(x+n)^2}\).
Unfolding the first sum and completing the square gives
\[
 \int_0^1 f_r(x)f_r(x+t)\,dx
 =\sum_{k\in\mathbb Z}\int_{\mathbb R}
    e^{-2\pi r^2(x^2+(x+t+k)^2)}\,dx
 =\frac{\Theta_r(t)}{2r}.
\]
Periodicity now gives
\[
 \Theta_r(0)-\Theta_r(t)=r\int_0^1 |f_r(x)-f_r(x+t)|^2\,dx.
\]
By Cauchy--Schwarz the right side is at least
\(r|1-e^{2\pi i t}|^2|J(1)|^2\), where
\(J(a)=\int_{\mathbb R} e^{-2\pi r^2 x^2}e^{-2\pi i a x}\,dx\).
Indeed \(J(1)\) is the first Fourier coefficient of \(f_r\) by unfolding.
Differentiation under the Gaussian integral and integration by parts give
\(J'(a)=-(\pi a/r^2)J(a)\), and \(J(0)=1/(\sqrt2 r)\).
Consequently
\[
 D_r(t)\ge\frac{\Theta_r(0)-\Theta_r(t)}{\Theta_r(0)}
 \ge \frac{e^{-\pi/r^2}}{r\Theta_r(0)}(1-\cos(2\pi t)).
\]
The coefficient has positive minimum on the specified interval, proving (3).

### Entropy in the two bases

Take \(X\) with independent integer coordinates of common law
\(p_n=e^{-\pi n^2}/\Theta_1(0)\).
Write \(Z=A^{-1}X\) and \(Y=U^{\mathsf T}X=RZ\).
Unimodularity makes the change from \(X\) to \(Z\) a bijection of \(\mathbb Z^m\).
Using natural logarithms for the discrete entropy \(H\), we have
\[
 H(Z)=H(X)=m\log\Theta_1(0)+\pi\mathbb E\|X\|^2<\infty .
\]
Given \(Z_{>j}=(Z_{j+1},\ldots,Z_m)\), the shift
\(T_j=r_j^{-1}\sum_{k>j}R_{jk}Z_k\) is fixed and \(Y_j=r_j(Z_j+T_j)\).
For a fixed tail with \(T_j=t\), let \(q_n\) be the conditional probabilities of \(Z_j\).
Applying Jensen's inequality for \(\log\) with weights \(q_n\) to \(e^{-\pi r_j^2(n+t)^2}/q_n\) yields
\[
 -\sum_n q_n\log q_n
 \le \pi r_j^2\sum_n q_n(n+t)^2+\log\Theta_{r_j}(t).
\]
Every tail and every \(n\) have positive probability, and the conditional second moments are finite.
Averaging and summing in reverse order, the conditional entropies add to \(H(Z)\) by the factorization of the joint probabilities.
Since \(\sum_jY_j^2=\|X\|^2\), the quadratic terms cancel, giving
\[
 \sum_j\mathbb E D_{r_j}(T_j)
 \le \sum_j \big(g(s_j)-g(0)\big),
 \qquad g(s)=\log\Theta_{e^s}(0).
 \tag{4}
\]
For each fixed \(r>0\) the logarithm of \(\Theta_r\) is bounded by continuity, positivity and periodicity.
The function \(g\) has bounded second derivative on every compact interval by termwise differentiation with Gaussian domination.
Also \(0\le g(s)\le\log(1+e^{-s})\), by bounding the sum over positive integers by the integral over the positive half-line.
Taylor's formula for \(|s|\le1\) and this growth bound elsewhere yield
\[
 g(s)-g(0)-g'(0)s\le C_0 w(s)
\]
for an absolute \(C_0\).
As \(\sum_js_j=\log|\det A|=0\), (4) is bounded above by \(C_0\sum_jw(s_j)\).

### The effect of spreading a column

For \(\phi(a)=\sum_n p_n e^{2\pi i na}\), retaining the two ordered pairs of indices \(0,1\) and \(1,0\) gives
\[
 1-|\phi(a)|^2
 =\sum_{n,k}p_n p_k(1-\cos(2\pi(n-k)a))
 \ge 2p_0p_1(1-\cos(2\pi a)).
\]
In particular \(|\phi(a)|\le e^{-p_0p_1(1-\cos(2\pi a))}\).
Fix a column \(j\) with \(4/5\le r_j\le5/4\), and remove one coordinate attaining \(M_j=\max_i|u_j(i)|\).
Every remaining coordinate has magnitude at most \(1/\sqrt2\) by the unit norm.
After division by \(r_j\) these coordinates belong to
\([-5/(4\sqrt2),5/(4\sqrt2)]\), where \(1-\cos(2\pi a)\ge c_1 a^2\) for an absolute \(c_1>0\) since \(5/(4\sqrt2)<1\).
Because \(Y_j/r_j-T_j=Z_j\) is integral, independence in the original coordinates gives
\[
 \left|\mathbb E e^{2\pi i T_j}\right|
 =\prod_i |\phi(u_j(i)/r_j)|
 \le e^{-b(1-M_j^2)},\qquad b=(4/5)^2p_0p_1c_1>0 .
\]
Using (3) and concavity of \(x\mapsto1-e^{-bx}\) on \([0,1]\), we get
\[
 \mathbb E D_{r_j}(T_j)
 \ge c(1-e^{-b})(1-M_j^2)
 \ge \tfrac12 c(1-e^{-b})\left(1-\sum_i |u_j(i)|^4\right).
\]
The last step uses \(\sum_i|u_j(i)|^4\ge M_j^4\).
For every excluded column \(w(s_j)\ge\log^2(5/4)\), while its fourth-power deficit is at most one.
Summing and applying (4) proves (1).

### The consecutive differences

For a check on the order of growth, take the unimodular lower triangular matrix with columns \(e_j-e_{j+1}\) for \(1\le j<m\), followed by \(e_m\).
The first \(j-1\) columns span the zero-sum subspace on the first \(j\) coordinates.
Projecting off this subspace gives
\[
 u_j=\frac{\sum_{i=1}^j e_i-j e_{j+1}}{\sqrt{j(j+1)}},
 \qquad r_j=\sqrt{\frac{j+1}{j}},
 \qquad 1\le j<m.
\]
At the last step \(u_m=m^{-1/2}\sum_i e_i\) and \(r_m=m^{-1/2}\).
Thus \(\sum_j |s_j|=\log m\), whereas
\[
 m-\sum_{i,j}|u_j(i)|^4
 =1-\frac1m+\sum_{j=1}^{m-1}\frac{2j-1}{j(j+1)}
 =2\sum_{j=1}^m\frac1j-2 .
\]
In particular a logarithmic loss in the fourth-power deficit is possible at logarithmic total variation.

### Scope

This excludes the indicated change of coordinates with negligible variation.
It gives no obstruction to other procedures for treating the shared inputs and does not decide the general torsion-free determinant questions.

A bounded search on 30 December 2026 UTC covered local Claims, drafts, strategies, ledgers and literature records for integer Gram--Schmidt flags, Plücker coordinates, discrete Gaussians and theta bounds.
The shared public ACME discovery check supplied no additional relevant project.
Web searches on unimodular Gram--Schmidt lengths, flat orthogonal directions and shifted Gaussian theta bounds returned general lattice basis and Gaussian sampling results.
I found no direct estimate of the fourth-power deficit there and used no external theorem from those results.
The calculation above suffices for the decision and makes no priority claim.

## Current assessment

[Selected decision](#decision-reviewed-concentration)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:34 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fourth-power estimate, the compression test and the example. |
| argument | [Argument](#argument) | The two entropy calculations, uniform shift loss, all directions and the consecutive differences. |
| support | [C2369](Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | The full blocks in (8) motivating the proposed mixing step only. |
| support | [C2354 v2](Yin_C_A2354_v2.md#decision-reviewed-single-crossing) | Shared coordinates at an edge, for context only. |

### Decision reviewed-concentration

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:39 |
| status | proved |
| reason | The entropy loss controls the mean fourth-power deficit with an absolute constant. In particular orthogonal group labels cannot be mixed in this way at sublinear total variation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fourth-power estimate, the compression test and the example. |
| argument | [Argument](#argument) | The two entropy calculations, uniform shift loss, all directions and the consecutive differences. |
| support | [C2369](Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | The full blocks in (8) motivating the proposed mixing step only. |
| support | [C2354 v2](Yin_C_A2354_v2.md#decision-reviewed-single-crossing) | Shared coordinates at an edge, for context only. |
| review | [R2495](../audits/reviews/Yin_R_A2495_v1.md#finding) | Independent review of both estimates and the example, with the two contextual passages checked. |
