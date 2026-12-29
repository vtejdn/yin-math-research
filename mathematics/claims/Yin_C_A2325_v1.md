---
author: Yin
---

# Sharp logarithmic cost of an approximate inverse

I obtained this criterion for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S10](../strategies/Yin_S_A0010.md#route) for [A0002](../tasks/Yin_T_A0002_v2.md#contract).
The coefficient formula in [C2323](Yin_C_A2323_v1.md#statement) uses a free scale in the penalty.
The exact limiting cost is the squared inverse error times a logarithm of coefficient norms.
This cost matters even on one torsion-free amenable group with the identity as input.

## Statement

Take a discrete group \(G\), a column \(b\in(\mathbb QG)^l\) and a matrix \(B\) over the same ring with \(l\) rows, possibly with no columns.
Let \(p\) project onto the closure of the range of \(B\), and set
\[
           y=(1-p)b,\qquad D=\exp\left(\tfrac12\tau\log(y^*y)\right)
\]
for the group trace, counting the kernel.
Take the restricted wreath product
\[
                       \Gamma=(G\times\mathbb Z)\wr\mathbb Z
\]
with \(G\) at site zero and \(\alpha\) conjugation by the shift moving the sites forward by one.
This group retains finite generation, torsion-freeness and amenability when present.
Use scalar \(a,d\in\mathbb Q\Gamma\) and a compatible column \(z\) there.
All norms below are coefficient norms, summing squares over entries.
Put
\[
 \begin{split}
        w&=(b-Bz)^*,\qquad r=\|1-ad\|_2,\qquad S=\|\alpha(a)d w\|_2,\\
        H&=(1+\|w\|_2)(1+\|a\|_2\|d w\|_2).
 \end{split}
\]

For each real \(L\ge0\), over sequences of finite trials,
\[
       \boxed{\quad
         \inf\left\{\liminf S\ \middle|\
             r\to0,\quad\limsup r^2\log H\le L\right\}=D e^{-L}.
       \quad}                                                       \tag{1}
\]
The right value is attained as a limit.
A second formula uses all errors sufficiently close to zero and includes sequences of unbounded cost.
\[
       \boxed{\quad
          \lim_{\rho\downarrow0}\ \inf_{r\le\rho}
                        S^{1-2r^2}H^{r^2}=D .
       \quad}                                                       \tag{2}
\]
Take \(\rho<1/2\) in (2).
The limiting values in (1) and (2) are unchanged if \(z\) must lie over \(\mathbb QG\) and \(a,d\) must be commuting positive squares supported in the base group of the wreath product.
Here a positive square means \(u^*u\) with \(u\) in the rational group ring.

The following lower bound holds already in any overgroup of \(G\) and for any automorphism of that overgroup, with \(0<\epsilon\le1\).
\[
             D\le e^{2r}(H/\epsilon^2)^{r^2}(S+2\epsilon).           \tag{3}
\]
Thus if \(D\) is bounded away from zero and \(r,S\to0\), even on varying inputs, then eventually \(S>0\) and
\[
              \liminf\frac{r^2\log H}{\log(1/S)}\ge1.                \tag{4}
\]
For \(b=1\) and empty \(B\) on the trivial group, so \(\Gamma=\mathbb Z\wr\mathbb Z\), the ratio in (4) can tend to one.
One can prescribe any sequence \(L_j\to+\infty\) of positive reals and obtain \(r\to0,\ S=e^{-L_j}(1+o(1))\) and \(r^2\log H=L_j+o(1)\).

In particular a fixed corrected column of [C2323 (3)](Yin_C_A2323_v1.md#two-lower-bound-questions-and-the-domain-assertion) has zero determinant exactly when it permits \(r,S\to0\) with \(r^2\log H\to0\).
The same test with bounded cost suffices.
Unbounded cost alone permits such errors on the identity, so checking the two errors alone cannot decide A0006.

## Argument

### Recovering the coefficient of the logarithm

Use the positive operators \(P,Q\) and products \(K,L_0\) of [C2323 (5)–(7)](Yin_C_A2323_v1.md#controlling-the-inverse-error), renaming its \(L\) to \(L_0\).
For arbitrary \(\delta,\eta>0\) that argument gives
\[
  \Delta(K)=\Delta(L_0),\qquad |L_0|\ge\delta\eta,\qquad
                   \tau(1-|L_0|)_+^2\le r^2 .
\]
For \(s\ge\delta\eta\) put \(u=(1-s)_+\).
Then
\[
              -\log s\le u^2\log^+(1/(\delta\eta))+2u .
\]
Indeed for \(s<1\) the part with coefficient \(1-u^2=2s-s^2\) costs at most \(2(1-s)\) by \(s\log(1/s)\le1-s\).
Integrating and using Cauchy–Schwarz gives
\[
           \Delta(K)^{-1}
                  \le e^{2r}\max(1,1/(\delta\eta))^{r^2}.              \tag{5}
\]
Write \(A=\|a\|_2,\ J=\|d w\|_2,\ U=\|w\|_2\).
By C2323 (7),
\[
             D\,\Delta(K)\le S+\delta J+\eta (A+\delta)U .
\]
For \(U,J>0\) take \(\delta=\epsilon/J,\ \eta=\epsilon/((A+\delta)U)\).
This gives \(1/(\delta\eta)=U(AJ+\epsilon)/\epsilon^2\le H/\epsilon^2\).
If \(J=0\) use the same choices with a positive number tending to zero in place of \(J\), and if \(U=0\) then \(D=0\).
This proves (3).

For the lower bound in (1), hold \(\epsilon>0\) fixed, take a subsequence realizing the lower limit of \(S\) if finite, and then decrease \(\epsilon\) to zero.
For (2), a subsequence of bounded objective with \(r\to0\) has bounded \(S\).
At \(r=0\) take \(\epsilon\downarrow0\).
If \(S=0,\ 2r^2<1\), this same limit in (3) gives \(D=0\).
Otherwise take \(\epsilon=r S\) at positive errors on the bounded subsequence.
The resulting bound
\[
             D\le e^{2r} r^{-2r^2}(1+2r) S^{1-2r^2}H^{r^2}
\]
gives the lower limit in (2), and after taking logarithms also (4).

### Approximating the determinant at zero cost

Use the [commuting copies in C2323](Yin_C_A2323_v1.md#an-ordered-product-in-commuting-copies) on the \(G\)-sites.
For any prescribed accuracy take \(z\) over \(\mathbb QG\), then the cutoff and number of copies in that construction.
Before polynomial approximation it gives bounded commuting positive \(a_0,d_0\) with \(a_0d_0=1\) and \(S_0=\|\alpha(a_0)d_0 w\|_2\) arbitrarily close to \(D\).
Indeed the upper estimates there give the approximation from above and (3) at \(r=0\) gives the lower bound.
Each of these choices has finite \(H_0=(1+U)(1+\|a_0\|_2\|d_0 w\|_2)\).
The simultaneous polynomial approximations by commuting squares there make \(r\) arbitrarily small with \(S,H\) tending to \(S_0,H_0\) for each fixed choice.
Thus we obtain a sequence with \(r\to0,\ r^2\log H\to0,\ S\to D\).
This proves the upper bound in (2), including \(D=0\), and gives (1) at \(L=0\).

### An independent source of loss at any given cost

For \(L>0\) use the additional infinite cyclic coordinate at every site.
The real parts \(X_i\) of these group generators are independent random variables with a continuous law in the abelian von Neumann algebra of the direct sum.
This follows from the Haar circle law and the factorization of traces across sites.
For \(n\ge2\) take the window \(1,\ldots,n^3\).
Let \(J_n\) be the index of its maximum reduced modulo \(n\) to \(0,\ldots,n-1\).
Ties have probability zero.
Then \(J_n\) is uniform and
\[
           \Pr\big(\alpha(J_n)\ne J_n-1\bmod n\big)\le2/(n^3+1).
\]
Indeed if the maximum over the two windows together is neither the exiting nor the entering variable, the same site remains maximal with its index reduced by one.
Set
\[
 \begin{split}
       E_n&=\{J_n\ge1,\ \alpha(J_n)=J_n-1\},\\
       a_1&=\exp(L(J_n-1)),\qquad d_1=a_1^{-1}\mathbf1_{E_n}.
 \end{split}
\]
The following identities and bounds hold with the group trace as probability.
\[
 \begin{split}
     \|1-a_1d_1\|_2^2&=1/n+O(n^{-3}),\qquad
                  \alpha(a_1)d_1=e^{-L}\mathbf1_{E_n},\\
     \|a_1\|_2&\le e^{(n-2)L},\qquad \|d_1\|_2\le1 .                 \tag{6}
 \end{split}
\]
The constants here are independent of \(L\).

Multiply the initial \(a_0,d_0\) from the preceding proof by \(a_1,d_1\), respectively.
The two sets of sites are independent in their different direct factors, including after applying the shift.
Thus \(r^2=1/n+O(n^{-3})\),
\[
             S=S_0 e^{-L}\sqrt{\Pr(E_n)},\qquad
             H\le H_0 e^{(n-2)L}.
\]
Along choices with \(S_0\to D\), take \(n\to\infty\) sufficiently fast that \((\log H_0)/n\to0\).
These estimates give the upper bound in (1).

We justify the return to finite coefficients.
For fixed \(n,L\) the functions \(a_1,d_1\) are bounded nonnegative functions of finitely many \(X_i\).
Their square roots can be approximated in \(L^2\) by real rational polynomials in the \(X_i\), with a common finite uniform bound at these fixed parameters.
For example express the regions of strict maxima by products of indicators \(X_i-X_j>0\).
Replace each indicator by a continuous ramp of shrinking width around zero and approximate the ramps uniformly on \([-2,2]\) by rational polynomials, as in [C2321](Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts).
Approximating the finitely many scalar coefficients as well gives the claim by bounded convergence.
Squaring gives positive group-ring squares since \(X_i\) is half the sum of a generator and its inverse.
Combine with the approximations for \(a_0,d_0\).
The products across the two commuting parts are again squares, and \(a,d\) commute.
All relevant \(L^2\) norms converge by the uniform bounds for each fixed choice, telescoping products and trace preservation.
Choose the approximation errors last, tending to zero also in \(r^2\log H\).
Thus the same limits hold with the stated rational inputs.

### Sharpness on the identity

When \(b=1\) with empty \(B\), take \(a_0=d_0=1\) and \(L=L_j\to\infty\).
Choose \(n=n_j\to\infty\) with \(L_j/n_j\to0\).
Before polynomial approximation, (6) also gives
\[
          \|a_1\|_2\ge e^{(n-2)L_j}/\sqrt n,\qquad
          \|d_1\|_2\ge(1/n-2/(n^3+1))^{1/2},
\]
by retaining \(J_n=n-1\) for the first bound and \(\{J_n=1\}\cap E_n\) for the second.
Thus \(\log H=(n-2)L_j+O(1+\log n)\).
Multiplication by \(r^2\) gives \(L_j+o(1)\), and \(S=e^{-L_j}(1+o(1))\).
In returning to polynomials require the error in \(S\) also to be \(o(e^{-L_j})\).
This gives equality in the limiting ratio (4) and finishes the proof.

## Current assessment

[Selected decision](#decision-reviewed-inverse-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:15 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact cost curve, limiting infimum, universal estimate, sharp ratio and corrected-column test. |
| argument | [Argument](#argument) | Truncated inverse loss, parameter choice, commuting inputs, two windows of maxima and rational approximation. |
| dependency | [C2323](Yin_C_A2323_v1.md#decision-reviewed-one-shift) | Regularized factors, squared spectral defect, row estimate, commuting realizations and kernel correction. |
| dependency | [C2321](Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts) | Uniform polynomial approximation with rational coefficients on a compact interval. |

### Decision reviewed-inverse-cost

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:22 |
| status | proved |
| reason | The squared spectral defect controls the loss with coefficient one, and independent moving maxima realize the cost even at the identity. R2293 checks both limiting values, the uniform estimate and all uses of the project inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact cost curve, limiting infimum, universal estimate, sharp ratio and corrected-column test. |
| argument | [Argument](#argument) | Truncated inverse loss, parameter choice, commuting inputs, two windows of maxima and rational approximation. |
| dependency | [C2323](Yin_C_A2323_v1.md#decision-reviewed-one-shift) | Regularized factors, squared spectral defect, row estimate, commuting realizations and kernel correction. |
| dependency | [C2321](Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts) | Uniform polynomial approximation with rational coefficients on a compact interval. |
| review | [R2293](../audits/reviews/Yin_R_A2293_v1.md#finding) | Independent inspection of the full statement and argument at the declared interfaces. |
