---
author: Yin
---

# Sharp determinant bounds from a finite list of moments

For a singular distribution with power decay off zero, the number of known moments controls the logarithm with exactly the same exponent if the kernel dimension is given.
With no kernel information there is one logarithmic loss.
Both orders are sharp even on rational diagonal matrices.
For an upper comparison it suffices to control the small singular values of one of the two matrices.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For the passage from short group relations to matching moments compare [C805](Yin_C_A0805_v1.md#from-moments-to-small-singular-values).
Here we integrate a polynomial concentrated at zero.

## Statement

For a finite positive measure \(\mu\) on \([0,1]\) write
\[
           b_\mu(t)=\mu((0,t]),\quad z_\mu=\mu(\{0\}),\quad
           P(\mu)=\int_{(0,1]}\log v\,d\mu(v).
\]
Fix \(\alpha>0\) and an integer \(k>\alpha/2\).
Suppose \(b_\mu(t)\le B t^\alpha\) for \(0<t\le1\).
Use the moments of \(v^2\) of orders zero through \(N\ge1\).
Put \(m=1+\lfloor N/k\rfloor\).

There are explicit rational polynomials \(K,Q,R\) of degree at most \(N\), depending only on \(k,N\), with \(K(0)=1,\ R(0)=0,\ Q(0)\le0\), such that
\[
 \begin{split}
   0&\le \int K(v^2)\,d\mu-z_\mu \le C B m^{-\alpha},\\
   0&\le \int Q(v^2)\,d\mu-Q(0)z_\mu-P(\mu) \le C B m^{-\alpha},\\
   0&\le \int R(v^2)\,d\mu-P(\mu)\le C B m^{-\alpha}(1+\log m).
 \end{split}                                                             \tag{1}
\]
The upper estimates use a constant \(C\) depending only on \(k,\alpha\), effective for rational \(\alpha\).
The three lower estimates hold without the power hypothesis.
In particular for **any** other finite positive measure \(\nu\) on the same interval with the same indicated moments,
\[
 \begin{split}
         z_\nu-z_\mu &\le C B m^{-\alpha},\\
         P(\nu)-P(\mu)&\le C B m^{-\alpha}(1+\log m).
 \end{split}                                                             \tag{2}
\]
In the second line the factor \(1+\log m\) can be dropped if \(z_\nu\le z_\mu\).

The three orders in (2), including its improvement at equal kernel, are best possible up to constants as \(N\to\infty\), even if both measures satisfy the power bound with \(B=1\).
One can use singular distributions of nonnegative rational diagonal matrices with normalized trace and the same size within each pair.
In the equal-kernel examples both matrices are invertible.
No fixed-size or group-ring sharpness is asserted.

## Argument

### Integrating a polynomial

Put \(x=\sin^2(\theta/2)\) for \(0\le\theta\le\pi\) and take
\[
 \begin{split}
     K(x)&=\left(\frac{\sin(m\theta/2)}{m\sin(\theta/2)}\right)^{2k},\\
     Q(x)&=-\tfrac12\int_x^1 (1-K(y))\,\frac{dy}{y},\\
     R(x)&=Q(x)-Q(0)K(x).
 \end{split}
\]
The square of the sine ratio is the squared modulus of \(m^{-1}\sum_{a=0}^{m-1}e^{ia\theta}\).
It is a polynomial over the rationals of degree at most \(m-1\) in \(\cos\theta=1-2x\), by the cosine recurrence.
Its value at zero in the \(x\)-variable is one.
Thus the integrand in \(Q\) is polynomial and the degree bounds follow.
We have
\[
        0\le K(x)\le\min(1,(m^2x)^{-k}),\qquad
        0\le 1-K(x)\le 2k m^2 x .
\]
For the latter estimate, average \(1-\cos((a-b)\theta)\le 2(a-b)^2x\) over \(a,b\), then use \(1-u^k\le k(1-u)\) on \([0,1]\).
Splitting the integral at \(m^{-2}\) gives \(-Q(0)\le k+\log m\).

On \(v>0\),
\[
                Q(v^2)-\log v=\int_v^1 K(w^2)\,\frac{dw}{w}\ge0 .
\]
Hence the middle error in (1) is
\[
          \int_0^1 K(w^2)b_\mu(w)\,\frac{dw}{w}
                  \le B m^{-\alpha}\left(\frac1\alpha+
                                                    \frac1{2k-\alpha}\right).
\]
The first error is bounded on \(v\le m^{-1}\) off zero by \(B m^{-\alpha}\).
On \(2^j/m<v\le 2^{j+1}/m\), \(j\ge0\), it is bounded by \(2^{-2kj}B(2^{j+1}/m)^\alpha\), also when the right endpoint exceeds one.
Summing gives the first bound.
The identity for \(R\) gives the third.
Positivity of the errors is pointwise and does not require decay.
Integrating the same polynomials for \(\nu\) gives (2), using \(Q(0)\le0\) for the improvement.

### Interpolation away from zero

We construct a signed measure matching evaluation near zero, carried on \([1/N,1]\), for \(N\ge2\).
Use the \(N+1\) extrema of the Chebyshev polynomial \(T_N\) on \([-1,1]\), transported by the increasing affine map to \([N^{-2},1]\).
Here \(T_N(\cos t)=\cos Nt\), a polynomial by the cosine recurrence.
Denote these increasing nodes by \(x_j,\ 0\le j\le N\).
For \(0\le v_*<1/(2N)\), interpolate evaluation at \(v_*^2\) by Lagrange weights
\[
           w_j=\prod_{l\ne j}\frac{v_*^2-x_l}{x_j-x_l}.
\]
Each has sign \((-1)^j\).
The interpolating polynomial with those alternating signs as node values is \(T_N\) of the reversed affine coordinate sending \(N^{-2}\) to one and \(1\) to minus one.
Consequently
\[
       \sum_j |w_j|=T_N\left(1+\frac{2(N^{-2}-v_*^2)}{1-N^{-2}}\right)
                       \le \cosh 3 .
\]
Indeed \(T_N(\cosh u)=\cosh(Nu)\) by the same recurrence and \(\cosh u\ge1+u^2/2\), so \(Nu\le2N/\sqrt{N^2-1}\le3\).
For rational \(v_*\), perturb the square roots of the nodes within \([1/N,1]\) to rational points \(v_j\), preserving strict order.
Using the weights recalculated at \(x_j=v_j^2\), their absolute sum remains at most \(A=1+\cosh 3\) for sufficiently small perturbations by continuity at this finite set of distinct nodes.
Thus
\[
                 \sigma=\sum_j w_j\delta_{v_j}
\]
has rational weights, total mass one, variation at most \(A\), and the same moments through order \(N\) in \(v^2\) as \(\delta_{v_*}\).

There is an absolute constant \(D\) such that
\[
              \left|\int\log v\,d\sigma(v)+\log N\right|\le D .          \tag{3}
\]
To see this use \(Q,K\) from above with \(k=1,\ m=N+1\), independently of \(\alpha\).
At \(v\ge1/N\) the pointwise error is at most \(\int_{1/N}^1(mw)^{-2}dw/w\le1/2\).
At \(v=1/N\) this locates \(Q(N^{-2})\) within \(1/2\) of \(-\log N\).
The difference from \(Q(v_*^2)\) is at most \(m^2/N^2\) by the bound on \(1-K\).
Polynomial interpolation and the variation bound prove (3).

### The two pairs

Choose a fixed rational \(0<c<1/2\) with \(-\log c>D+1\).
First take \(v_*=0\), then take \(v_*=c/N\).
In each case \(\eta=\delta_{v_*}-\sigma\) has all indicated moments zero.
Its positive and negative parts have equal masses \(a\le1+A\).
Take rational \(\lambda\) between \((c/N)^\alpha/(2(1+A))\) and \((c/N)^\alpha/(1+A)\).
Use the probability measures
\[
              \lambda\eta^\pm+(1-\lambda a)\delta_1.
\]
Each has positive support above or at \(c/N\), and the mass below one is at most \((c/N)^\alpha\).
Thus the power estimate holds with \(B=1\).
They have identical indicated moments.

For \(v_*=0\) take the plus sign for \(\nu\).
Then \(z_\nu-z_\mu=\lambda\) and by (3) the logarithmic difference is at least \(\lambda(\log N-D)\).
For \(v_*=c/N\) take the minus sign for \(\nu\).
There are no zero atoms and the logarithmic difference is at least \(\lambda(-D-\log c)>\lambda\).
This gives all sharpness assertions since \(m\) and \(N\) are comparable for fixed \(k\).
Clearing a common denominator of the probability weights gives the asserted two diagonal matrices with rational entries.

## Current assessment

[Selected decision](#decision-reviewed-sharp-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:38 |
| status | open |
| reason | The moment bounds and optimal orders await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial estimates (1), one-sided comparisons (2) and sharp orders with or without the kernel dimension. |
| argument | [Argument](#argument) | Integrated trigonometric polynomial, exterior interpolation on rational nodes and the two pairs of distributions. |
| support | [C805](Yin_C_A0805_v1.md#from-moments-to-small-singular-values) | Comparison with the earlier passage from short words to moments. The estimates here are proved directly. |

### Decision reviewed-sharp-moments

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:40 |
| status | proved |
| reason | I accept the proof after R1715 checked the one-sided estimates and both sharp examples with rational data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial estimates (1), one-sided comparisons (2) and sharp orders with or without the kernel dimension. |
| argument | [Argument](#argument) | Integrated trigonometric polynomial, exterior interpolation on rational nodes and the two pairs of distributions. |
| support | [C805](Yin_C_A0805_v1.md#from-moments-to-small-singular-values) | Comparison with the earlier passage from short words to moments. The estimates here are proved directly. |
| review | [R1715](../audits/reviews/Yin_R_A1715_v1.md#finding) | Independent inspection of the polynomials, moment comparisons and sharpness with and without kernel information. |
