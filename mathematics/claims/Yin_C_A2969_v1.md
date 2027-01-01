---
author: Yin
---

# Two scalar functions determine the signed totals for a sum of three real unitaries

On 1 January 2027 UTC along [S110](../strategies/Yin_S_A0110.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I considered the vanishing quadratic restriction left by [C2895](Yin_C_A2895_v1.md#a-lower-bound-after-summation).
Its antisymmetric part loses the signed spectral contribution at every pair of large scales.
Differences of symmetric forms can still detect the entire logarithmic integral.
The estimates also apply to three matchings of a regular cover.

## Statement

### Two scales

Use \(m\)-square matrices over the real part of a group von Neumann algebra, meaning that all group coefficients are real.
Take the regular trace \(\tau=\mathrm t/m\), with \(\mathrm t\) summed over the diagonal, and use its square norm.
Take real unitaries \(U_1=I,U_2=U,U_3=V\), and set
\[
  R=I+U+V,\quad H=R^*R,\qquad
  Q_t=(I+tH)^{-1},\quad p_t=\tau Q_t,\qquad A=(U-U^*)/2.
\]
Use the space of indices \(x=(a,b,g)\) with two matrix indices and \(g\) in the group.
Write \(\int_x\) for the sum over all these indices divided by \(m\).
Let \(M_t(x)_{ij}\) be the coefficient at \(x\) of \(U_i Q_t U_j^*\).
For \(m=1\) and the signed elements of C2895 these are exactly its entries, since \(\tau(Q_t U_i^*gU_j)\) is the conjugate of the corresponding coefficient by cyclicity.

Let \(C\) have diagonal entries one and other entries \(-1/2\), and \(J\) be skew-symmetric with \(J_{12}=J_{23}=J_{31}=1\).
For a real bilinear form \(B(X,Y)=\sum B_{ij,kl} X_{ij}Y_{kl}\) on pairs of real three by three matrices set
\[
   a_B=\sum B_{ij,kl} C_{ik} C_{jl},\qquad
   b_B=\sum B_{ij,kl} J_{ik} J_{jl},\qquad
   \|B\|_1=\sum |B_{ij,kl}|.
\]
For \(s,t\ge1\),
\[
 \begin{split}
      \int_x B(M_s(x),M_t(x))
        &=a_B\,\tau(Q_s Q_t)+b_B\,\tau(Q_s A Q_t A^*)\\
        &\quad +O\left(\|B\|_1
                 (\sqrt{p_t/s}+\sqrt{p_s/t})\right).                 \tag{1}
 \end{split}
\]
The two displayed traces are nonnegative, symmetric and decreasing in the two parameters separately.
Both coefficients depend only on the quadratic restriction \(B(X,X)\) on the space \(W\) of matrices with zero row and column sums.
Here and below constants are absolute unless indicated.

### Products at neighboring scales

Fix an integer \(d\ge1\), let \(0\le i_\nu\le d\) be integers, and take finitely many \(B_\nu\) with
\[
       \sum_\nu B_\nu(X,X)=0\quad(X\in W),\qquad
                          \sum_\nu\|B_\nu\|_1\le1 .
\]
For \(j\ge d\) write
\[
         h_j(x)=\sum_\nu B_\nu(M_{2^{j-i_\nu}}(x),M_{2^j}(x)).
\]
With \(L_\alpha=\int_{(0,1)}(-\log\lambda)^\alpha\,d\mu_H(\lambda)\) for the spectral probability law, one has
\[
 \begin{split}
       \sum_{j\ge d}(j+1)\left|\int_x h_j\right|
                                    &\le C_d(1+L_1),\\
       \int_x|h_j|&\le C_d\left(\sqrt{p_{2^j}(p_{2^{j-d}}-p_{2^j})}
                                  +\sqrt{p_{2^j}/2^j}\right).        \tag{2}
 \end{split}
\]
The upper estimates allow the forms and offsets to vary with \(j\).
No kernel exclusion is needed.
If every form separately vanishes on the diagonal of \(W\), the first sum is bounded by an absolute multiple of \(1+d\), also for infinite \(L_1\).
In particular this holds for all antisymmetric forms.

On the other hand for \(d=1\) the choice
\[
                 h_j(x)=\tfrac12(M_{2^{j-1}}(x)_{11}
                          -M_{2^j}(x)_{11})M_{2^j}(x)_{11}
\]
satisfies
\[
          1+\sum_{j\ge1}(j+1)\int_x h_j\asymp 1+L_1                 \tag{3}
\]
with each signed integral nonnegative.
Here \(mL_1/2\) is the entire negative logarithmic part of \(R\) omitting its kernel.

### Absolute sums and the wreath example

When \(R\) is injective, for any \(\alpha>1/2\),
\[
         \sum_{j\ge d}(j+1)^\alpha\int_x |h_j|
                               \le C_{d,\alpha}(1+L_{\alpha+1/2}).   \tag{4}
\]
On the wreath product in C2895, for any fixed forms and offsets the series with \(\alpha=1\) is finite **if and only if** the combined quadratic restriction vanishes.
The sufficiency holds even for \(0\le\alpha<3/2\).
For signed integrals, the example in (3) on this same group gives divergence with weight \((j+1)^2\).

More generally on this wreath product one may replace the earlier dyadic scales by arbitrary \(s_{\nu,j}\in[2^{j-d_j},2^j]\).
Allow \(0\le d_j\le j/2\) real and set \(D_k=\sup_{2^k\le j<2^{k+1}}(1+d_j)\).
For uniformly bounded total norm, vanishing of the combined quadratic restriction at each \(j\) and
\[
                            \sum_{k\ge0}\sqrt{D_k/2^k}<\infty        \tag{5}
\]
suffice for finiteness of the series with \(\alpha=1\).
This includes \(d_j=O(j^{1-\varepsilon})\) for any \(\varepsilon>0\), after ignoring finitely many indices.

## Argument

### Pairing the coefficients

For any two entries, reality and the group trace give
\[
      \int_x M_s(x)_{ij}M_t(x)_{kl}
                =\tau(Q_s U_i^*U_k Q_t U_l^*U_j).                   \tag{6}
\]
The sums converge absolutely by Cauchy–Schwarz, since each entry has square norm at most \(\sqrt{p_t}\) at scale \(t\).
This extends the calculation of [C2895 (4)](Yin_C_A2895_v1.md#restriction-to-four-coefficients).
We have
\[
     \|R Q_t\|_2\le\|R Q_t\|\le1/(2\sqrt t),\qquad
     I+U+U^*=R^*(I+U)-V^* R .
\]
Thus between \(Q_s,Q_t\) one may replace \(U\) by \(-I/2+A\), or \(U^*\) by \(-I/2-A\), at trace norm cost \(O(\sqrt{p_t/s}+\sqrt{p_s/t})\) by the tracial Cauchy–Schwarz inequality.
For the other off-diagonal entries use \(V=R-I-U,\ U^*V=U^*R-U^*-I\) and their adjoints.
This gives the replacement
\[
                    U_i^*U_k\ \longmapsto\ C_{ik}I+J_{ik}A
\]
with precisely the same error.
Apply it to each factor of (6), moving the second one between \(Q_t,Q_s\) by cyclicity and using the uniform norm bounds for the other factor.
The terms linear in \(A\) vanish, since \(Q_s Q_t\) is real selfadjoint and \(A\) real skew-adjoint.
The last term has the indicated positive sign because \(J_{lj}=-J_{jl}\) and \(A^*=-A\).
This proves (1), with symmetry by cyclicity and nonnegativity and monotonicity by positivity of both \(Q\)'s.

Both arrays \(C_{ik}C_{jl}\) and \(J_{ik}J_{jl}\), viewed as matrices on the two pairs of indices, are symmetric with range in \(W\) by the row and column sums.
Each is a linear combination of tensor squares of real elements of \(W\) by diagonalization.
Contracting them with \(B\) therefore uses only the stated restriction.

### Weighted estimates

Write \(r_j=p_{2^j}\), allowing real indices, and \(\nu=\tau\mathbf1_{\{0\}}(H)\).
For \(\beta>0\),
\[
 \begin{split}
   1+\sum_{j\ge0}(j+1)^{\beta-1}(r_j-\nu)
   &\asymp_\beta 1+L_\beta,\\
   \sum_{j\ge d}(j+1)^\beta(r_{j-d}-r_j)
   &\le C_{d,\beta}(1+L_\beta).                                    \tag{7}
 \end{split}
\]
Indeed at \(0<\lambda<1\) sum first up to \(\lfloor\log_2(1/\lambda)\rfloor\), where the resolvent stays between \(1/2\) and one.
The remaining terms decrease geometrically apart from the weight, and the range \(\lambda\ge1\) contributes a bounded amount.
This proves the first line by integration.
For the second, telescope in a finite sum after subtracting \(\nu\), discard the negative end terms and use that \((j+d+1)^\beta-(j+1)^\beta\le C_{d,\beta}(j+1)^{\beta-1}\).

Subtract the term with both scales \(2^j\) in each of the two traces in (1), which is allowed after summing because the combined coefficients vanish.
Both changes are nonnegative and at most \(r_{j-d}-r_j\), since \(A\) is a contraction and the first resolvent difference is positive.
Equation (7) proves the first estimate in (2).
For the residuals alone, use
\[
                        \sum_{j\ge d}(j+1)2^{-(j-d)/2}=O(1+d).
\]
This gives the assertion for separate diagonal vanishing.

For the absolute sum first change only the earlier matrices to the later ones.
Each changed entry costs at most \(\sqrt{r_{j-d}-r_j}\) in square norm by positivity and contractivity of the resolvent difference.
Each later entry has square norm at most \(\sqrt{r_j}\).
For the remaining equal-scale polynomial, [complete the first two rows and columns as in C2895](Yin_C_A2895_v1.md#restriction-to-four-coefficients).
Each row or column sum is the coefficient list of a matrix \(U_i Q_t R^*\) or \(R Q_t U_j^*\), of square norm at most \(1/(2\sqrt t)\).
The unique completion in \(W\) keeping the upper two by two block therefore changes each entry by \(O(1/\sqrt t)\) in square norm and has entry norms at most \(4\sqrt{p_t}\).
It annihilates the combined quadratic polynomial.
Cauchy–Schwarz proves the second estimate of (2) and the same proof allows real earlier scales in the indicated intervals.
For (4) apply Cauchy–Schwarz to the sum over \(j\), using the two lines of (7) with \(\beta=\alpha+1/2\) and \(\nu=0\).

For (3) the signed sum is half the regular trace of \((Q_{2^{j-1}}-Q_{2^j})Q_{2^j}\).
At spectral parameter \(x=2^j\lambda\) this uses half of
\[
                         \frac{x}{(2+x)(1+x)^2}.
\]
It is nonnegative, zero at zero, bounded below on \([1,2]\) and bounded above by \(\min(x,x^{-2})\) for \(x>0\).
Thus the same geometric summation as in [C2867](Yin_C_A2867_v1.md#the-weighted-mixed-difference) gives (3), and also the version with weight \((j+1)^\beta\) and \(L_\beta\) for any \(\beta>0\).

### The critical example

On the wreath product [C2895 (1)](Yin_C_A2895_v1.md#a-lower-bound-after-summation) gives \(\nu=0\) and \(r_j\asymp (j+1)^{-2}\) for \(j\ge0\).
By (7), \(L_\beta<\infty\) exactly for \(0<\beta<2\).
This gives the asserted sufficiency by (4) and decreasing the weight if necessary, rescaling the finite list of fixed forms to meet the norm condition.
Divergence at weight two in (3) follows as well.
If the combined quadratic restriction of the fixed forms is nonzero, C2895 (2) bounds the absolute sum below by a positive multiple of \(r_j\) eventually.
Hence the series with weight \(j+1\) diverges.

Finally let \(J_0=2^k\).
Throughout \(J_0\le j<2J_0\), use \(r_j=O(J_0^{-2})\).
For \(J_0\ge4\), the sum of \(r_{j-d_j}-r_j\) on this interval is \(O(D_k J_0^{-2})\).
Indeed replace all offsets by the integer ceiling of their maximum, at most \(J_0\), and use the telescope on the portion \(j\ge J_0+J_0/2\).
On the earlier portion take the ceiling of the maximum there, which is at most \(3J_0/4\).
Each telescope leaves at most \(D_k\) positive terms with indices at least \(J_0/4\).
The second line of (2) and Cauchy–Schwarz on the interval now cost \(O(\sqrt{D_k/J_0})\) with weight \(j+1\), apart from the summable residual error.
This proves (5).

## Current assessment

[Selected decision](#decision-reviewed-two-traces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:11 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two contractions depending only on the diagonal restriction, the weighted signed and absolute sums, retention of the first logarithmic moment and the cancellation criterion on the wreath product. |
| argument | [Argument](#argument) | Pairing real matrix coefficient lists, replacing the off-diagonal group factors between resolvents, summing positive differences, completing at the equal scale and comparing growing offsets on dyadic blocks. |
| dependency | [C2895](Yin_C_A2895_v1.md#decision-reviewed-wreath-products) | The real coefficient pairing, completion by row and column sums, the wreath law and its lower bound for nonzero quadratic restriction. |
| support | [C2867](Yin_C_A2867_v1.md#decision-reviewed-mixed-differences) | Comparison with the mixed difference and the geometric sum over neighboring scales. |

### Decision reviewed-two-traces

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:16 |
| status | proved |
| reason | The two contractions annihilate separately alternating forms, while a difference of two evaluations of the same quadratic form retains the whole weighted logarithmic mass. The wreath absolute sums use the neighboring-scale estimate and the nonzero case of C2895. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two contractions depending only on the diagonal restriction, the weighted signed and absolute sums, retention of the first logarithmic moment and the cancellation criterion on the wreath product. |
| argument | [Argument](#argument) | Pairing real matrix coefficient lists, replacing the off-diagonal group factors between resolvents, summing positive differences, completing at the equal scale and comparing growing offsets on dyadic blocks. |
| dependency | [C2895](Yin_C_A2895_v1.md#decision-reviewed-wreath-products) | The real coefficient pairing, completion by row and column sums, the wreath law and its lower bound for nonzero quadratic restriction. |
| support | [C2867](Yin_C_A2867_v1.md#decision-reviewed-mixed-differences) | Comparison with the mixed difference and the geometric sum over neighboring scales. |
| review | [R2960](../audits/reviews/Yin_R_A2960_v1.md#finding) | Independent review of both traces, coefficient conventions, kernel subtraction, moment bounds and the wreath criterion including growing offsets. |
