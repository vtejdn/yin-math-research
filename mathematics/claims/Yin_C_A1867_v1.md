---
author: Yin
---

# Uniform logarithmic tails on a circle from the positive logarithms of powers

For the pencil \(I-\zeta X\), with \(\zeta\) uniform on the unit circle, convergence of a sequence of positive logarithms controls exactly the loss at small singular values.
The criterion works for noncommuting weights in a shift and allows unbounded coefficients.
One inequality uses powers in disjoint triangular blocks.
The other removes alternate sites of a cycle.

I obtained the comparison on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the [limit in C1505](Yin_C_A1505_v1.md#statement) with a block version of the [scalar interval argument in C1789](Yin_C_A1789_v1.md#statement).

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
In the affiliated algebra put
\[
  H_t(Z)=\tau\log^+(e^{-t}|Z|),\qquad H=H_0,\qquad
  \ell(Z)=\tau\log|Z| ,
\]
using \(\log^+0=0\) and counting a kernel as \(-\infty\) in \(\ell\).
Assume \(H(X)<\infty\).
Let \(U\) be the circle coordinate in the tensor product of \(M\) with the Haar probability space of the circle, and use the same trace notation for the product trace.
Put
\[
 B_X=I-U X,\qquad
 L(X)=\ell(B_X)=\int\log^+|z|\,d\mu_X(z)
              =\lim_{n\to\infty} H(X^n)/n,
 \qquad D_n(X)=H(X^n)/n-L(X)\ge0,                                 \tag{1}
\]
where \(\mu_X\) is Brown probability.
In particular \(B_X\) has an affiliated inverse, and for \(t\ge0\) set
\[
 b_t(X)=H_t(B_X^{-1})
       =\int_t^\infty \tau 1_{[0,e^{-s}]}(|B_X|)\,ds .
\]
Then for \(n\ge1\)
\[
                 D_n(X)-\frac{\log(1+e^t)}{n}\le b_t(X).           \tag{2}
\]
For \(N=2^k\), \(k\ge0\), \(a_j\ge0\) and \(t\ge 2\sum_{j=0}^{k-1}(a_j+\log2)\),
\[
  b_t(X)\le D_N(X)+\frac{\log2}{N}
                      +\sum_{j=0}^{k-1}2^{-j}H_{a_j}(X^{2^j}).    \tag{3}
\]

Consequently for any family, even with varying algebras, in which \(H_t(X)\to0\) uniformly as \(t\to\infty\), the following are equivalent.

* The negative parts of the logarithms of the singular values of \(B_X\) are uniformly integrable.
* \(D_n(X)\to0\) uniformly.
* \(D_{2^k}(X)\to0\) uniformly.

If the singular law of \(I-\zeta X\) is independent of the unit scalar \(\zeta\), all the conclusions hold with \(B_X=I-X\).
For instance the dual circle action gives this independence for any degree one element of a tracial crossed product by the integers with its canonical trace.
This includes integral matrices supported in degree one of a group admitting a homomorphism onto the integers, with normalized matrix trace.

Here are two quantitative consequences for \(t\ge2\).

1. If \(\|X\|\le K\), one has \(b_t(X)\le D_N(X)+O_K(1/t)\) for some dyadic \(N\asymp_K t\) depending only on \(K,t\).
2. If \(\|\log^+|X^n|\|_p\le C n^\gamma\) for \(n\ge1\), where \(1<p<\infty\) and \(0<\gamma<1\), then \(L(X)=0\) and
\[
  b_t(X)+t\,\tau 1_{[0,e^{-t}]}(|B_X|)
      \le C' t^{1-\min(p,1/\gamma)}
                     (1+\log t)^{p\,1_{\{p\gamma=1\}}} .            \tag{4}
\]
The constant depends only on \(C,p,\gamma\).

## Argument

### Logarithms and singular values

Use [the logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) in every finite tracial algebra.
The circle mean in [HS07](../audits/literature/HS07/Yin_U002.md#hs07-u002) gives the Brown integral in (1), and [C1505 (5)](Yin_C_A1505_v1.md#statement) gives the limit.
The subadditivity
\[
                   H_{s+t}(VW)\le H_s(V)+H_t(W)                   \tag{5}
\]
is [C927 (3)](Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) applied after scaling.
It implies \(D_n\ge0\) by taking multiples of \(n\).
The inverse singular law is the reciprocal law by polar decomposition, hence the formula for \(b_t\) by integration.

We use three elementary comparisons, with equal trace conventions on all corners.
Multiplication on either side by contractions decreases singular values, addition of an operator of norm at most one increases them by at most one, and a perturbation of rank \(\eta\) changes the trace above any threshold by at most \(\eta\).
Indeed the trace above \(s\) for \(|Z|\) is the smallest trace rank to be discarded to leave norm at most \(s\).
Spectral truncation attains this rank, and the kernel of any discarded term of smaller rank meets \(1_{(s,\infty)}(|Z|)\) nontrivially by the dimension formula, using a finite upper spectral cutoff if necessary.
These comparisons therefore hold also for affiliated matrices, with rectangular compressions padded by zeros.

### A triangular inverse

Use the normalized trace on \(m\) sites, except where we explicitly sum over blocks.
Let \(S\) be the forward shift with zero wrap and set
\[
            T_m=I-S\otimes X,\qquad
            R_m=T_m^{-1}=\sum_{j=0}^{m-1} S^j\otimes X^j .
\]
The full logarithm of \(T_m\) is zero by triangular factorization.
Thus
\[
    H_t(R_m)=\tau_m\log\max(e^{-t}I,|T_m|)
                     \longrightarrow L(X)+b_t(X).                 \tag{6}
\]
To see the limit, use a cyclic shift with wrap \(U\) in place of \(S\).
Its \(m\) eigenvalues are the \(m\)-th roots of \(U\), uniform on the circle after averaging the roots and the wrap.
Diagonalizing in the scalar matrix algebra at each wrap gives exactly the singular law of \(B_X\).
The two matrices differ by rank at most \(1/m\).
Truncate the logarithm also from above to pass to the limit by the rank comparison.
The upper truncation can then be removed uniformly since the singular values of either matrix are bounded by one plus those of \(I_m\otimes X\) and \(H(X)<\infty\).

Take the columns at sites \(jn\) and the rows at \((j+1)n\) in \(R_m-I\), starting with site zero and \(0\le j<d=\lfloor(m-1)/n\rfloor\).
The resulting block matrix is lower triangular with \(X^n\) on the diagonal, because the subtracted identity kills every entry where the two sites coincide.
Write \(X^n=v|X^n|\) and \(e=1_{(e^s,\infty)}(|X^n|)\), \(s=\log(1+e^t)\).
Compress the input at each of the chosen sites to \(e\) and multiply each output by \(ev^*\).
After scaling by \(e^{-s}\) the diagonal in this corner is \(e^{-s}|X^n|e\), invertible there with bounded inverse.
The full logarithm of the triangular compression with summed trace is therefore \(d H_s(X^n)\).
If \(e=0\) this value is zero by convention.
Taking the positive logarithm can only increase the trace.
The comparisons above give
\[
  \frac{d}{m} H_s(X^n)\le H_s(R_m-I)\le H_t(R_m),
\]
where the last step uses \((1+x)/(1+e^t)\le\max(1,e^{-t}x)\).
Letting \(m\to\infty\) in (6) and using \(H_s(X^n)\ge H(X^n)-s\) proves (2).

### Two sites at a time

With normalized trace the two-site cycle also has the law of \(|B_X|\) for its absolute value.
Factor it as
\[
  \begin{pmatrix} I&-UX\\-X&I\end{pmatrix}
  =\begin{pmatrix} I&0\\-X&I\end{pmatrix}
   \begin{pmatrix} I&0\\0&I-U X^2\end{pmatrix}
   \begin{pmatrix} I&-UX\\0&I\end{pmatrix}.
\]
Each inverse shear has \(H_{a+\log2}\) at most \(H_a(X)/2\) by the unit norm addition comparison for its diagonal, since \(a\ge0\).
Applying (5) to the inverse yields
\[
           b_{u+2(a+\log2)}(X)\le H_a(X)+\tfrac12 b_u(X^2)
                             \qquad(u\ge0).
\]
Iteration reaches \(X^N\).
There \(L(X^N)=NL(X)\) by (1), and
\[
 b_0(X^N)=H(B_{X^N})-NL(X)\le \log2+H(X^N)-NL(X).
\]
This proves (3) by monotonicity.

### Uniform estimates

Uniform integrability of a nonnegative variable is equivalent to uniform decay of the means of its excess above \(t\), by comparison at \(t/2\).
Thus the first assertion in the equivalence says exactly \(b_t\to0\) uniformly.
By (2) it implies the second assertion, which implies the third.
For the converse, first choose a common large dyadic \(N\) in (3).
At this fixed \(N\), (5) gives \(H_a(X^m)\le m H_{a/m}(X)\) for every \(m=2^j<N\), so the remaining sum can be made uniformly small.
The circle invariance assertion follows by taking the average of the common singular law.
In a graded group the action multiplying each group element in degree \(k\) by \(\zeta^k\) is implemented by the corresponding diagonal unitary in the regular representation.

Under the norm bound use \(a_j=2^j\log^+ K\) in (3).
The cost \(2\sum_{j<k}(a_j+\log2)\) is at most \(2(N-1)(\log^+ K+\log2)\), so a dyadic \(N\asymp_K t\) suffices and the sum of excesses vanishes.

Under the \(p\)-moment bound, (1) gives \(L=0\) and \(D_N\le C N^{\gamma-1}\).
Choose dyadic \(N\asymp t^{1/\gamma}\), so for large \(t\) one has \(2k\log2\le t/2\).
Use
\[
  w_j=2^{j(\gamma-1/p)},\qquad W=\sum_{j<k}w_j,\qquad
                   a_j=\frac{t w_j}{4W}\quad(0\le j<k).
\]
Since \((x-a)_+\le x^p a^{1-p}\) for \(x\ge0\), \(a>0\), the sum in (3) is bounded by
\[
                     C^p(4/t)^{p-1} W^p.
\]
The three cases \(\gamma<1/p,\gamma=1/p,\gamma>1/p\) give \(W=O(1),O(\log t),O(N^{\gamma-1/p})\), respectively.
This gives the claimed order for \(b_t\), with bounded \(t\) covered by \(b_0\le\log2+C\).
Finally \(\tau 1_{[0,e^{-t}]}(|B_X|)\le 2 b_{t/2}(X)/t\), proving (4).

## Current assessment

[Selected decision](#decision-reviewed-circle-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:05 |
| status | open |
| reason | The estimates for the compressed triangular inverses and the iteration with a normalized trace await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided estimates, a uniform convergence criterion and quantitative bounds for the circle mean. |
| argument | [Argument](#argument) | Compressing an inverse with its diagonal removed and eliminating one site of a two-cycle. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | The limiting positive logarithm in (1). |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Circular means of the affiliated logarithm. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion and triangular factorization. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | Subadditivity of positive logarithms under multiplication. |

### Decision reviewed-circle-powers

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:08 |
| status | proved |
| reason | I accept both estimates and the uniform test after checking the common endpoints in the compressed inverse, upper truncations and the trace factors in the two-site elimination against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided estimates, a uniform convergence criterion and quantitative bounds for the circle mean. |
| argument | [Argument](#argument) | Compressing an inverse with its diagonal removed and eliminating one site of a two-cycle. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | The limiting positive logarithm in (1). |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Circular means of the affiliated logarithm. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion and triangular factorization. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | Subadditivity of positive logarithms under multiplication. |
| review | [R1830](../audits/reviews/Yin_R_A1830_v1.md#finding) | Independent inspection of the full statement and proof, including affiliated operators and quantitative estimates. |
