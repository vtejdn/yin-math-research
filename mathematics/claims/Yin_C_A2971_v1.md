---
author: Yin
---

# Three resolvents at a common later scale recover the full loss from differences of conjugates

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S110](../strategies/Yin_S_A0110.md#next-discriminating-step-and-decision-conditions), I used on 1 January 2027 UTC a second difference in the earlier scale of [C2969](Yin_C_A2969_v1.md#products-at-neighboring-scales).
The combined diagonal polynomial vanishes identically.
Even after summing the signed products in scale before taking absolute values, their variation still measures the entire negative logarithmic part.
The cutoff below includes arbitrarily late scales with capped weights so that no endpoint estimate for a decay rate is needed.

## Statement

### A sum on the coefficient indices

Use the coefficient convention \(\int_x\), normalized trace \(\tau\), real unitaries \(I,U,V\), \(R=I+U+V,\ H=R^*R,\ Q_t=(I+tH)^{-1}\) and probability law \(\mu_H\) of [C2969](Yin_C_A2969_v1.md#two-scales).
Assume \(U,V\) are permutations of the group and type coordinates with signs, with unsigned permutations \(U_0,V_0\) satisfying
\[
           \|I+U_0+V_0\|\le3-\delta,\qquad 0<\delta\le1 .
\]
For \(x=(a,b,g)\) they act on \((a,g)\) leaving \(b\) fixed.
Use the coefficient norms for \(\int_x\) and set
\[
      \mathcal V(h)=\|h-U_0 h\|_1+\|h-V_0 h\|_1 .
\]
Let \(\kappa=\delta^2/225,\ \rho=\kappa/18\), and fix \(r=1+\rho/16\).

**Definition.** For \(j\ge0\) let \(c_j(x)\) be the coefficients of
\[
                        Q_{r^j}-U Q_{r^j} U^* .
\]
For each positive integer \(N\) set \(w_j=\min(j+1,N)\) and form the ordered sum
\[
             F_N(x)=\sum_{j\ge0} w_j
                  \big(2c_{j+1}(x)-c_j(x)-c_{j+2}(x)\big)c_{j+2}(x).
                                                                    \tag{1}
\]
It converges in \(\ell^1\), allowing a kernel of \(R\).
The three products in the summand before multiplication by the weight use only entries \(11\) and \(22\) of the real coefficient matrices, and for each \(j\) use the same second scale \(r^{j+2}\).
They are the **symmetric** product of the linear functional \(X_{11}-X_{22}\) with itself, with coefficients summing to zero.
No absolute values are taken between scales.

Write
\[
                L_N=\int_{(0,1)}
                        \min\{N,\log(1/\lambda)\}\,d\mu_H(\lambda).
\]
There are computable constants \(a_\delta,b_\delta>0\), independent of the group, matrix size and cutoff, with
\[
       a_\delta L_N-b_\delta\ \le\ \int_x F_N
                 \ \le\ \|F_N\|_1\ \le\ b_\delta(1+L_N),\qquad
           \delta\|F_N\|_1\le\mathcal V(F_N)\le4\|F_N\|_1 .            \tag{2}
\]
Thus one can use just the signed total, the norm or the variation for an upper-bound test uniform in \(N\).
Finiteness of the omitted logarithm is also equivalent to convergence of \(F_N\) in \(\ell^1\) as \(N\to\infty\).

### Consequences

For the positive cubic templates of [C2957](Yin_C_A2957_v1.md#two-templates), use **any** coloring by three perfect matchings and multiply by the adjoint of the first matching on the left to form \(R\).
Use either orientation, with \(\delta=\min(1,\delta_g)\).
Then the individual and uniform lower-bound questions on torsion-free groups are each equivalent to the corresponding upper-bound tests in (2) on these templates.
In particular one can keep \(r\) fixed independent of the original size and coefficient bound by fixing the girth parameter.
For uniformity use the same bound at a given original size and coefficient budget, allowing the explicit template parameter changes of C2957.
The tests also work separately for its injective family with all the finite-section bounds there, and within the finitely presented torsion-free class.
These equivalences give no new uniform upper bound on the signed sums.

## Argument

### Summing the second differences

Write \(Q_j'=Q_{r^j}\), \(D_j=Q_j'-Q_{j+1}'\), and \(d_j=c_j-c_{j+1}\) for the coefficients of \(D_j-U D_j U^*\).
The \(D_j\)'s are positive contractions with \(\sum_j\tau D_j\le1\) by telescoping.
Consequently
\[
           \|c_j\|_2\le2,\qquad
           \|d_j\|_2\le2\|D_j\|_2,\qquad
                         \sum_j\|d_j\|_2^2\le4.                     \tag{3}
\]
Group the terms \(w_j(d_{j+1}-d_j)c_{j+2}\) in (1) by the index of the first difference.
At fixed \(N\) this gives
\[
 \begin{split}
           F_N &=\sum_{j\ge0} w_j d_j d_{j+1} + E_N,\\
           E_N &=-\sum_{j=0}^{N-1} d_j c_{j+1}
              =\tfrac12\left(c_N^2-c_0^2+
                                     \sum_{j=0}^{N-1}d_j^2\right).  \tag{4}
 \end{split}
\]
All products of coefficients are pointwise.
In fact the two coefficients of \(d_j\) give \(w_{j-1}c_{j+1}-w_j c_{j+2}\), taking \(w_{-1}=0\).
The difference \(w_{j-1}-w_j\) is minus one up to \(j=N-1\), then zero.
The unmatched term at an upper truncation \(J\) is \(w_Jd_{J+1}c_{J+2}\).
Its norm is at most \(2N\|d_{J+1}\|_2\to0\) by (3).
The main series on the right of (4) converges absolutely in \(\ell^1\) by (3).
Use \(2d_j c_{j+1}=c_j^2-c_{j+1}^2-d_j^2\) for the boundary identity.
In particular \(\|E_N\|_1\le6\), and \(E_N\) converges in \(\ell^1\) as \(N\to\infty\), since \(Q_N'\) tends in square norm to the kernel projection by bounded convergence.
That projection need not commute with \(U\).

### The size of one resolvent difference

On a scalar spectral value \(\lambda\), writing \(x=r^j\lambda\), one has
\[
      D_j(\lambda)=\frac{(r-1)x}{(1+x)(1+rx)},\qquad
       D_{j+1}(\lambda)=\frac{r(1+x)}{1+r^2x}D_j(\lambda).
\]
In particular \(D_j(0)=0\) and
\[
     \|D_{j+1}\|_2\le r\|D_j\|_2,\qquad
     \|D_{j+1}-D_j\|_2\le(r-1)\|D_j\|_2 .                            \tag{5}
\]
The scalar comparison of [C2867](Yin_C_A2867_v1.md#the-weighted-mixed-difference) here gives
\[
                1+\sum_{j\ge0}w_j\|D_j\|_2^2\asymp_\delta1+L_N .     \tag{6}
\]
For explicit bounds, if \(0<\lambda<1\) choose \(k=\lceil\log_r(1/\lambda)\rceil\).
Then \(1\le r^k\lambda\le r\),
\[
 D_k(\lambda)\ge\frac{r-1}{(1+r)(1+r^2)},\qquad
 D_j(\lambda)\le r(r-1)r^{-|j-k|}.
\]
Use \(w_j\le w_k(1+|j-k|)\) and compare \(w_k\) to \(1+\min(N,\log(1/\lambda))\) within factors depending only on \(r\).
For \(\lambda\ge1\) use \(D_j(\lambda)\le(r-1)r^{-j}\).
These geometric sums give computable constants in (6), and the argument also applies with uncapped weights for the full integral.

### Why the conjugation difference retains the loss

Let \(P=\mathbf1_{[0,\kappa/4]}(H)\) and \(B_j=PD_jP\).
By [C2970 (3)](Yin_C_A2970_v1.md#regular-operators), \(\|PUP\|^2\le1-\rho\).
The remaining part \(Z_j=D_j-B_j\) satisfies \(\|Z_j\|_2\le 4(r-1)r^{-j}/\kappa\) by the scalar formula.
Thus
\[
  \tau(B_j U B_j U^*)\le
         \|B_j\|_2\,\|(PUP)B_j(PUP)^*\|_2
                   \le(1-\rho)\|B_j\|_2^2 .
\]
Write \(\Delta B=B-U B U^*\).
Expanding the square gives \(\|\Delta B_j\|_2^2\ge 2\rho\|B_j\|_2^2\).
Consequently
\[
   \|d_j\|_2^2=\|\Delta D_j\|_2^2
       \ge\tfrac12\|\Delta B_j\|_2^2-\|\Delta Z_j\|_2^2
       \ge\rho\|D_j\|_2^2-(4+\rho)\|Z_j\|_2^2 .
\]
Here \(B_j,Z_j\) are orthogonal for the trace inner product.
By reality and (5),
\[
 \begin{split}
     \int_x d_j d_{j+1}
        &\ge\|d_j\|_2^2-\|d_j\|_2\|d_{j+1}-d_j\|_2\\
        &\ge (\rho-4(r-1))\|D_j\|_2^2-(4+\rho)\|Z_j\|_2^2,\\
     \int_x |d_j d_{j+1}|&\le4r\|D_j\|_2^2 .
 \end{split}
\]
The coefficient \(\rho-4(r-1)=3\rho/4\) is positive.
Even with weights \(j+1\) the error from \(Z_j\) has bounded total depending only on \(\delta\).
Combining with (4) and (6) proves the first inequalities of (2).

If the negative logarithmic part is finite, (6) with uncapped weights now gives \(\ell^1\) convergence of the main sum as \(N\to\infty\) by dominated convergence.
The boundary converges by (4).
If the negative part is infinite, the signed total tends to infinity by (2), precluding convergence in \(\ell^1\).

### Variation and the determinant comparison

Apply the norm gap to \(f=\sqrt{|F_N|}\) in each column separately.
The squared norm of \(f\) for the normalized sum is \(\|F_N\|_1\).
Thus
\[
          \delta\|F_N\|_1
             \le\|f-U_0 f\|_2^2+\|f-V_0 f\|_2^2
             \le\mathcal V(F_N),
\]
using \((\sqrt{|a|}-\sqrt{|b|})^2\le |a-b|\) in the second inequality and the same expansion as in [C2970](Yin_C_A2970_v1.md#approximate-eigenvectors) in the first.
The reverse upper estimate follows by the triangle inequality.

Finally \(\mathcal P(R)=\mathcal P(R_*)\) for the original positive cubic matrix \(R_*\), by unitary multiplication.
Such a coloring always exists by C2970.
The negative part of the logarithm with summed trace is \(m\lim_N L_N/2\) by monotone convergence, and the positive part is at most \(m\log3\).
Thus the upper-bound tests and the lower bounds for the templates imply each other, with computable constants and no test of the kernel.
Now apply the [quantifiers in C2957](Yin_C_A2957_v1.md#transfer-to-the-original-questions), taking fixed girth, fixed \(p_0\) and fixed admissible length choices there.
In particular its template size and coefficient sum are bounded in terms of the two initial parameters and (3) there preserves divergence in both directions.
No dependence on a particular coloring is needed.

## Current assessment

[Selected decision](#decision-reviewed-conjugation-differences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:17 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A weighted sum with a common later scale, vanishing diagonal restriction and no kernel term, equivalent in signed total, norm or variation to the original determinant questions via the two cubic families. |
| argument | [Argument](#argument) | The capped summation by parts, spectral multiplier estimates, coercivity on the low space, variation by square roots and transfer with the summed trace. |
| dependency | [C2969](Yin_C_A2969_v1.md#decision-reviewed-two-traces) | Real coefficient convention for the three unitaries and quadratic restriction. |
| dependency | [C2970](Yin_C_A2970_v1.md#regular-operators) | Matching ratio and low-space projection bound under the unsigned norm gap. |
| support | [C2867](Yin_C_A2867_v1.md#decision-reviewed-mixed-differences) | Adjacent differences at dyadic scales as the earlier form of the comparison. |
| dependency | [C2957](Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) | Cubic templates in both orientations, with the original individual, uniform and finite presentation quantifiers. |

### Decision reviewed-conjugation-differences

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:22 |
| status | proved |
| reason | The capped summation separates a convergent boundary from the paired increments. The compression estimate keeps a positive fraction of the full logarithmic mass even with a kernel. The signed total, norm and variation therefore give the stated tests for both cubic families. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A weighted sum with a common later scale, vanishing diagonal restriction and no kernel term, equivalent in signed total, norm or variation to the original determinant questions via the two cubic families. |
| argument | [Argument](#argument) | The capped summation by parts, spectral multiplier estimates, coercivity on the low space, variation by square roots and transfer with the summed trace. |
| dependency | [C2969](Yin_C_A2969_v1.md#decision-reviewed-two-traces) | Real coefficient convention for the three unitaries and quadratic restriction. |
| dependency | [C2970](Yin_C_A2970_v1.md#decision-reviewed-matching-gap) | Matching ratio and low-space projection bound under the unsigned norm gap. |
| support | [C2867](Yin_C_A2867_v1.md#decision-reviewed-mixed-differences) | Adjacent differences at dyadic scales as the earlier form of the comparison. |
| dependency | [C2957](Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) | Cubic templates in both orientations, with the original individual, uniform and finite presentation quantifiers. |
| review | [R2962](../audits/reviews/Yin_R_A2962_v1.md#finding) | Independent review of the entire result, including both limit orders, the kernel, angle and variation estimates, and the original determinant quantifiers. |
