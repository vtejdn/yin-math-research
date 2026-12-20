---
author: Yin
---

# The constant term of a regularized logarithm at any positive order

At an integer scale, keep the regularizing block while dividing the kernel columns one step at a time.
The surviving column is bounded and injective.
Its determinant gives the entire constant term, even if an intermediate coefficient has a divergent logarithm.
Between integers the surviving block is simpler.

## Statement

### A finite construction

Let \(A(z)\) be an \(m\)-by-\(n\) operator matrix holomorphic in norm near zero in a von Neumann algebra with a faithful normal tracial state.
We sum the traces on each matrix diagonal, writing \(\mathrm t\).
For such a matrix \(B\), put
\[
        F_\epsilon(B)=\tfrac12\mathrm t\log(B^*B+\epsilon^2 I),\qquad
        P(B)=\int_{(0,\infty)}\log s\,d\mu_B(s)
\]
with \(\mu_B\) the spectral measure of \(|B|\).
Use the Taylor coefficients of \(A\) in
\[
        b_j=\nu((A_{l-r})_{0\le l,r<j}),\qquad b_0=0,
\]
with negative indices zero and \(\nu\) the kernel dimension.
Define successive holomorphic matrices \(B_j\), kernel projections \(p_j\), and products \(G_j\) in the indicated order by
\[
 \begin{split}
        B_0(z)&=A(z),\qquad p_j=\pi_{\ker B_j(0)},\\
        B_{j+1}(z)&= B_j(z)(I-p_j+z^{-1}p_j),\\
        G_0&=I,\qquad G_j=p_0 p_1\cdots p_{j-1}\quad(j\ge1).
 \end{split}                                                       \tag{1}
\]
Use the removable values at zero.
Then \(\mathrm t(p_j)=b_{j+1}-b_j\).

Take \(\alpha>0\), \(k=\lfloor\alpha\rfloor\), \(r=\alpha-k\), and \(\lambda>0\).
The following column and number only require coefficients up to and including order \(k\):
\[
 C_{\alpha,\lambda}=
   \begin{cases}
     \displaystyle\binom{B_k(0)}{\lambda G_k}, &r=0,\\[4pt]
     \displaystyle\binom{B_k(0)}{\lambda G_k p_k}, &0<r<1 ,
   \end{cases}
       \qquad
       b(\alpha)=b_k+r\,\mathrm t(p_k).
\]
The column is injective and
\[
 \lim_{z\to0}\left\{ F_{\lambda |z|^\alpha}(A(z))
                         -b(\alpha)\log|z|\right\}
                         =P(C_{\alpha,\lambda}) .                  \tag{2}
\]
The limit is through all nonzero complex directions and may equal \(-\infty\).
It holds also along positive real \(h\) when the only assumption on \(A(h)\) is a polynomial expansion with remainder \(o(h^\alpha)\) in norm, using the polynomial for the construction in (1).
The analogous complex remainder gives the same conclusion.

For \(0<r<1\) the constant is
\[
           P(B_k(0))+\mathrm t_{p_k}\log|G_k p_k|
                           +\mathrm t(p_k)\log\lambda,              \tag{3}
\]
where the second term takes the input modulus in the corner \(p_k\) with the original trace restricted there, and is zero for an empty corner.
In particular for \(0<\alpha<1\) the value is \(P(A(0))+\nu(A(0))\log\lambda\).

### A perturbation estimate for full columns

The continuity assertion used below is useful separately.
Suppose \(C(h)\) is bounded below by \(c h^\alpha\) for \(0<h\le h_0\le1\) with \(c,\alpha>0\), \(C_*\) is bounded and injective, and
\(\|C(h)-C_*\|\le L h^\theta\) with \(0<\theta\le\alpha\).
Here being bounded below means \(|C(h)|\ge c h^\alpha I\).
Then \(P(C(h))\to P(C_*)\) including the divergent case.
More precisely let
\[
                   M(h)=\int\log\max(s,h^\theta)\,d\mu_{C_*}(s).
\]
For a constant \(K\) depending only on \(n,c,L,\|C_*\|,\alpha/\theta\),
\[
             (\alpha/\theta) M(h)-K\le P(C(h))\le M(h)+K .           \tag{4}
\]

## Argument

### Singular quantiles at a lower cutoff

Use the increasing singular quantiles on the trace interval \((0,n)\), the generalized inverses of \(s\mapsto\mu([0,s])\).
They integrate scalar functions against the singular law by the distribution identity for generalized inverses.
For a perturbation of norm at most \(\eta\) the two quantiles differ by at most \(\eta\).
Indeed the subspace below threshold \(s\) for either modulus has norm bound \(s+\eta\) for the other matrix.
Apply [the dimension comparison in C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) in both directions.

Write \(v,v_h\) for the two quantiles of \(C_*,C(h)\).
Then at each point
\[
      c h^\alpha\le v_h\le v+L h^\theta,\qquad
                              v_h\ge v-L h^\theta .
\]
In particular with \(w=\max(v,h^\theta)\) and \(a=\alpha/\theta\ge1\),
\[
                        c' w^a\le v_h\le(1+L)w
\]
for a constant \(c'>0\) with the stated dependence.
For \(v\ge 2(1+L)h^\theta\) use \(v_h\ge v/2\) and \(v\le\max(1,\|C_*\|)\).
Otherwise use \(w\le2(1+L)h^\theta\) and the given lower bound.
This proves (4) by taking logarithms and integrating.
The quantiles converge pointwise, with \(v>0\) almost everywhere.
When \(P(C_*)\) is finite the last inequalities dominate the negative logarithm by a constant plus \(a\log^-(v)\), where \(\log^-(v)=\max(0,-\log v)\).
The positive parts are uniformly bounded, so dominated convergence proves the limit.
If \(P(C_*)=-\infty\), the upper bound in (4) tends to \(-\infty\) by monotone convergence from above.
The same reasoning is uniform over any extra parameter with the same estimates and the same limit column.

### Right division of the regularized column

The division in (1) is holomorphic because \(B_j(0)p_j=0\).
By [the truncated column argument of C852](Yin_C_A0852_v1.md#a-column-that-measures-every-order), \(b_l(B_j)=\mathrm t(p_j)+b_{l-1}(B_{j+1})\) for \(l\ge1\).
Indeed multiplication modulo \(z^l\) by \(I-p_j+z p_j\) has kernel of dimension \(\mathrm t(p_j)\).
For a solution of the divided equation in the image the constant vector lies in \(I-p_j\) and must vanish, since \(B_{j+1}(0)(I-p_j)=B_j(0)\).
This gives the formula and \(\mathrm t(p_j)=b_{j+1}-b_j\).
Also \(p_j\) is injective on the range of \(p_{j+1}\) by this same identity.
Thus \(G_k\) is injective on the range of \(p_k\) by successive application of the projections from right to left.
This proves injectivity in both cases of \(C_{\alpha,\lambda}\).
Each division costs at most one Taylor coefficient, proving the order assertion.

Set \(h=|z|\), \(0<h<1\), and start with
\[
                      \binom{A(z)}{\lambda h^\alpha I}.
\]
It is bounded below by \(\lambda h^\alpha\) and its full trace logarithm of the modulus is \(F_{\lambda h^\alpha}(A(z))\).
Multiply on the right in order by \(I-p_j+z^{-1}p_j\) for \(0\le j<k\).
Each multiplier expands norms weakly and subtracts \(\mathrm t(p_j)\log h\) from the logarithm.
Indeed the phase is unitary and for right multiplication by \(\exp(t p_j)\) the derivative of the full trace logarithm is \(\mathrm t(p_j)\) by the [traced derivative of C832](Yin_C_A0832_v1.md#relative-logarithms) on the positive invertible Gram matrix.
The resulting top is \(B_k(z)\).
Multiplying the bottom row by the scalar phase \((z/h)^k\) gives the bottom block
\[
           \lambda h^r G_k(z),\qquad
              G_k(z)=\prod_{j=0}^{k-1}\big(p_j+z(I-p_j)\big)
\]
with factors in increasing order.

For \(r=0\) the resulting column differs from \(C_{\alpha,\lambda}\) by \(O(h)\) in norm.
For \(r>0\) multiply once more on the right by \(I-p_k+h^{-r}p_k\), subtracting \(r\,\mathrm t(p_k)\log h\).
The top tends to \(B_k(0)\) with error \(O(h^{1-r})\), since \(B_k(z)p_k=O(h)\).
The bottom is
\(\lambda G_k(z)(h^r(I-p_k)+p_k)\) with error \(O(h^r)\) from its stated limit.
The column is still bounded below by \(\lambda h^\alpha\).
Apply (4) and the convergence just proved with \(\theta=1\) in the integer case and \(\theta=\min(r,1-r)\) otherwise.
The constants can be uniform in the phase.
The full logarithm of the resulting column is exactly the left side in braces in (2), proving that formula.
When \(r>0\) the top and bottom have complementary input supports and orthogonal output blocks, giving (3).

Finally a norm error \(o(h^\alpha)\) makes \(o(1)\) change in \(F_{\lambda h^\alpha}\).
Indeed the scalar derivative of \(\frac12\log(s^2+\lambda^2 h^{2\alpha})\) in \(s\ge0\) is bounded by \(1/(2\lambda h^\alpha)\).
Use the singular quantile estimate before any column divisions.
This proves the finite expansion assertion.

## Current assessment

[Selected decision](#decision-reviewed-jet-constant)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:55 |
| status | open |
| reason | Check the full constant term, including fractional orders, all directions and possible negative infinity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Norm holomorphic rectangular curves and finite expansions, augmented columns at any positive scale and a separate quantitative log convergence estimate. |
| argument | [Argument](#argument) | Column divisions with a final fractional weight, triangular truncations, projection injectivity and singular quantile bounds. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Min-max bound for the singular quantiles. |
| dependency | [C852](Yin_C_A0852_v1.md#a-column-that-measures-every-order) | Truncated kernel recurrence and holomorphic division by input kernels. |
| dependency | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Trace derivative for the invertible input Gram matrix. |

### Decision reviewed-jet-constant

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:00 |
| status | proved |
| reason | After right division the regularizing block keeps a quantitative lower bound and has an ordered projection product as its limit. Comparison of singular quantiles gives convergence even if that limiting injective column has negative infinite logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Norm holomorphic rectangular curves and finite expansions, augmented columns at any positive scale and a separate quantitative log convergence estimate. |
| argument | [Argument](#argument) | Column divisions with a final fractional weight, triangular truncations, projection injectivity and singular quantile bounds. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Min-max bound for the singular quantiles. |
| dependency | [C852](Yin_C_A0852_v1.md#a-column-that-measures-every-order) | Truncated kernel recurrence and holomorphic division by input kernels. |
| dependency | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Trace derivative for the invertible input Gram matrix. |
| review | [R843](../audits/reviews/Yin_R_A0843_v1.md#finding) | Independent check of both orders, all directions, the projection product, quantitative cutoff, extended values and the little-o norm error for truncations. |
