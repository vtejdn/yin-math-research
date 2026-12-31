---
author: Yin
---

# Local sums of squares and the cost of decreasing the minimum norm

For A0006 v2 on S49, one can test the full logarithmic question by real positive semidefinite matrices on finite word balls.
The objective charges each Fourier coefficient once, regardless of how many products represent it.
Both the minimum over sums of squares and the maximum over local functionals decrease to the actual kernel trace.
The weighted decreases account for the logarithm with a bounded error per input, including for singular matrices.
One may also use just the correlations of a single integral column in an infinite group.

The polynomial comparison uses the Fejér kernel of [C1757](Yin_C_A1757_v1.md#statement).
That claim tests a prescribed sequence of polynomial matrices.
Here all the local functionals are allowed, without requiring extensions.
For related uses of sums of squares and column correlations see [C1201](Yin_C_A1201_v1.md#two-formulae-on-the-original-algebra) and [C1322](Yin_C_A1322_v1.md#statement).

## Statement

### Two finite optimizations

Let \(A\in M_{b,k}(\mathbb ZG)\) for any discrete group \(G\), \(b,k\ge1\), and take an integer \(K\ge\max(1,\|A\|_{\ell^1})\), where the norm sums all absolute coefficients.
Use left convolution, regular trace summed on matrix diagonals, denoted \(\mathrm t\), and \(\|F\|_2^2=\mathrm t(F^*F)\).
Write \(S\) for the union of the supports of the entries of \(A\), their inverses and the identity.
Use
\[
 X=A^*A/K^2,\qquad
 \nu=\mathrm t\mathbf1_{\{0\}}(X),\qquad
 L=\int_{(0,1]} \log(1/\sqrt x)\,d\mu_X(x)
                          =(k-\nu)\log K-\mathcal P_G(A).
\]
Here \(\mu_X\) has mass \(k\) and \(\mathcal P\) omits zero.

For every integer \(m\ge1\) take the real Hilbert space \(E_m\) of selfadjoint matrices in \(M_k(\mathbb R G)\) supported in \(S^{2m}\), with inner product \(\mathrm t(FB)\).
Let \(\mathcal C_m\) be the cone of finite sums of \(v^*v\) for real group-ring rows \(v\) of width \(k\) supported in \(S^m\).
Set
\[
 \begin{split}
       B_m&=I-m^2 X,\qquad
       H_m=B_m+Q_m,\quad Q_m\in\mathcal C_m,\\
       \gamma_m&=\|H_m\|_2^2=
                       \min_{Q\in\mathcal C_m}\|B_m+Q\|_2^2 .          \tag{1}
 \end{split}
\]
The minimizer is unique as a matrix.
Equivalently
\[
       \gamma_m=\max_{\substack{0\ne F\in E_m\\
                                \mathrm t(FQ)\ge0\ (Q\in\mathcal C_m)}}
                       \frac{(\mathrm t(FB_m))_+^2}{\|F\|_2^2}.       \tag{2}
\]
The positive part in the numerator is taken after evaluating the trace.
The constraint is just positivity of the real quadratic form \(v\mapsto\mathrm t(Fv^*v)\) on \(k|S^m|\) coefficients.
In particular the data consist of the marked products in the indicated ball and the coefficients of \(A\).
No positive definiteness on a larger ball is assumed.

For \(n\ge m\) there is a decomposition into nonnegative terms
\[
 \gamma_m-\gamma_n=
    \|H_m-H_n\|_2^2+2(n^2-m^2)\mathrm t(H_n X)
                                   +2\mathrm t(H_n Q_m).             \tag{3}
\]

### The column test

For a nonzero matrix \(V\) with \(k\) rows and any positive finite number of columns over \(\mathbb ZG\), take
\[
      \frac{(\|V\|_2^2-m^2\|A V\|_2^2/K^2)_+^2}
           {\displaystyle\sum_{g\in S^{2m}}
                      \|\widehat{VV^*}(g)\|_{\rm HS}^2}.               \tag{4}
\]
The hat denotes the ordinary matrix of coefficients at a group element.
Let \(\sigma_m\) be its supremum.
There is no support restriction on \(V\) itself.
In an infinite group the same supremum results with just one column \(v\), in which case
\[
                   \widehat{vv^*}(g)=\sum_{x\in G}v(gx)v(x)^{\mathsf T}
\]
in ordinary coefficient notation.

### Kernel and omitted logarithm

For \(x=\sin^2 u\), \(0\le u\le\pi/2\), let
\[
                K_m(x)=\frac{\sin^2(mu)}{m^2\sin^2 u},\qquad K_m(0)=1 .
\]
Then
\[
          \mathrm t\big((B_m)_+^2\big)
             \ \le\ \sigma_m\ \le\ \gamma_m
             \ \le\ \mathrm t\big(K_m(X)^2\big).                    \tag{5}
\]
In the first term the trace is of the square of the operator positive part.
Both sequences are nonincreasing with limit \(\nu\).
For \(a_m=\gamma_m\) or \(a_m=\sigma_m\),
\[
 \begin{split}
   \mathcal E(a)
     &=\sum_{j\ge0}(j+1)(a_{2^j}-a_{2^{j+1}})
       =\sum_{j\ge0}(a_{2^j}-\nu),\\
         L-5k\log 2\ &\le\ (\log 2)\mathcal E(a)
                                           \ \le\ L+5k\log 2 .        \tag{6}
 \end{split}
\]
The comparison holds also in the extended sense.
In fact
\[
  \sum_{j\ge0}(\gamma_{2^j}-\sigma_{2^j})\le5k,\qquad
  \sum_{j\ge0}\|H_{2^j}-K_{2^j}(X)\|_2^2\le5k .                       \tag{7}
\]
Thus individual finiteness is equivalent to convergence in (6), and a uniform lower bound at fixed \(k,K\) is equivalent to a common upper bound for the finite partial sums of weighted decreases.
Explicit bounds transfer in both directions for any specified family of groups or templates.
The first sum in (6) requires no supplied kernel trace.
The assertion does not bound those partial sums independently of the scale.

## Argument

### Projection onto the translated cone

Index the row basis by the \(k|S^m|\) choices of coordinate and group label.
A positive semidefinite matrix of coefficients on these indices maps to the corresponding linear combination of the products of adjoint basis rows with basis rows.
The image is exactly \(\mathcal C_m\), by decomposition into real rank-one forms.
Its coefficient trace is the ordinary trace of the parameter, since the basis rows are orthonormal.
Thus any convergent sequence of images has bounded positive parameters, admitting a convergent subsequence, and the cone is closed.

The minimum in (1) now exists by finite dimensionality and is unique by strict convexity.
For \(Q\in\mathcal C_m\), differentiation along the segment from \(Q_m\) to \(Q\) gives \(\mathrm t(H_m(Q-Q_m))\ge0\).
Using zero and \(2Q_m\) gives
\[
             \mathrm t(H_m Q_m)=0,\qquad
             \mathrm t(H_m Q)\ge0\quad(Q\in\mathcal C_m).
\]
Thus any \(F\) in (2) satisfies \(\mathrm t(F B_m)\le\mathrm t(FH_m)\le\|F\|_2\|H_m\|_2\).
When \(H_m\ne0\) it gives equality.
When it is zero all the quotients vanish and \(I\) is feasible.
Products of basis rows and the coefficient pairing suffice to evaluate both constraints and objectives.
For (3) expand the squared difference, use \(\mathrm t(H_n H_n)=\mathrm t(H_n B_n)\) and write \(H_m-B_n=Q_m+(n^2-m^2)X\).
Both \(Q_m\) and \(X\) are in \(\mathcal C_n\).

### Integral columns

Restrict the coefficients of \(VV^*\) to \(S^{2m}\) to obtain \(F\).
This preserves the trace pairing with the whole of \(E_m\), by symmetry of the set, so \(F\) is feasible in (2).
It is nonzero because its trace is \(\|V\|_2^2>0\).
The resulting quotient is exactly (4).
For each fixed \(V\) the numerator decreases weakly and the denominator increases weakly, so \(\sigma_m\) is nonincreasing.

For the other direction of comparison take \(R=(B_m)_+\) by functional calculus.
If \(R\ne0\), approximate \(R^{1/2}\) in operator norm by real rational-coefficient polynomials in \(X\), using uniform polynomial approximation on \([0,1]\) and rational approximation of the coefficients.
These are rational group-ring matrices.
Clearing a common denominator does not change (4).
Before clearing, the products with their adjoints converge to \(R\) even in trace Hilbert norm.
The denominator in the limit is nonzero by the trace and at most \(\mathrm t(R^2)\).
The numerator tends to \(\mathrm t(R^2)^2\) since \(B_m R=R^2\).
This proves the first inequality in (5), which is automatic if \(R=0\).

For an infinite group, write \(V\) in columns \(v_i\).
Take the single column \(\sum_i v_i g_i\) for suitable \(g_i\in G\).
Having chosen the preceding \(g_i\), require for each earlier index \(i\) that
\[
         (\operatorname{supp}v_j)g_j\,
                         ((\operatorname{supp}v_i)g_i)^{-1}
                               \ \cap\ S^{2m}=\varnothing
\]
when choosing \(g_j\), using the union of the supports in one column.
This forbids only finitely many choices.
The reverse products also miss \(S^{2m}\), so all cross terms disappear on the tested coefficients.
These determine the numerator as well since \(B_m\in E_m\).
This proves the one-column assertion.

### A majorant with short squares

We show
\[
                          K_m(X)-B_m\in\mathcal C_m .                 \tag{8}
\]
First \(X,I-X\in\mathcal C_1\).
Indeed write \(A=\sum_{i=1}^K A_i\) in signed single terms, each a matrix unit with a group label and sign, padding by zero matrices.
Then
\[
       K^2 I-A^*A=
           K\sum_i(I-A_i^*A_i)+
                      \sum_{i<j}(A_i-A_j)^*(A_i-A_j).
\]
Each first difference is a diagonal projection.
In particular \(0\le X\le I\).

Expanding the squared modulus of the exponential sum as in C1757 gives
\[
  1-K_m(x)=\frac4{m^2}\sum_{d=1}^{m-1}(m-d)\sin^2(du).
\]
The cosine recurrence shows that \(K_m\) has degree at most \(m-1\).
Using the same formula at \(d\) yields
\[
             d^2 x-\sin^2(du)
                    =4x\sum_{\ell=1}^{d-1}(d-\ell)\sin^2(\ell u).
\]
Consequently \(K_m(x)-(1-m^2 x)\) is a nonnegative combination of \(x\) and \(x\sin^2(\ell u)\) for \(1\le\ell\le m-2\).
Indeed the coefficient left on \(x\) is \(m^2-4m^{-2}\sum_{d=1}^{m-1}(m-d)d^2=m^2-(m^2-1)/3\).

By the sine recurrence \(\sin(\ell u)=\sin(u) U_{\ell-1}(\cos u)\) with \(U_{\ell-1}\) a polynomial of degree and parity \(\ell-1\).
For odd \(\ell\) this makes \(x\sin^2(\ell u)\) a square of a polynomial in \(x\) of degree at most \((\ell+1)/2\) before squaring.
For even \(\ell\) it is \(1-x\) times a square of degree at most \(\ell/2\) before squaring.
At \(X\) the first square uses rows supported in \(S^{\ell+1}\).
In the second case multiply the rows of the decomposition of \(I-X\) on the right by the polynomial in \(X\).
Again their supports lie in \(S^{\ell+1}\).
This proves (8) even with the empty sums at small \(m\).

By (1) we obtain the upper bound in (5).
The projection inequality used for (3), now with the feasible matrix \(K_m(X)\) in place of another minimizer, gives
\[
           \|H_m-K_m(X)\|_2^2\le\mathrm t(K_m(X)^2)-\gamma_m.         \tag{9}
\]

### Summing the comparison

At \(x=0\) the two scalar functions in (5) equal one.
For positive \(x\le1\) set \(t=\log_2(1/\sqrt x)\).
We have
\[
  (1-m^2 x)_+^2\le K_m(x)^2\le\min(1,(m^2 x)^{-2}),
\]
by the preceding scalar expansion, the exponential average and the sine bound.
Both functions tend to zero.
Thus (5) gives the common limit \(\nu\) by dominated convergence.

For \(m=2^j\), \(0\le j\le t\), the lower function is within \(2\cdot4^{j-t}\) of one.
These errors sum to at most \(8/3\).
For \(j>t\) the upper function is at most \(16^{t-j}\), with sum at most \(16/15\).
Hence the sum of their differences is at most five, also at zero.
By (5) and (9) this proves (7).
For \(x>0\) the number of terms in the first range is between \(t\) and \(t+1\), so the sum of either function is within five of \(t\).
Integrate over the positive spectrum, with the kernel removed exactly in each term.
This gives the two bounds in (6).
The first equality there follows by summing \(a_{2^j}-\nu=\sum_{i\ge j}(a_{2^i}-a_{2^{i+1}})\) in either order, using nonnegativity.
Finally \(0\le(k-\nu)\log K\le k\log K\) gives the stated transfer of bounds.

## Current assessment

[Selected decision](#decision-reviewed-local-squares)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:30 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite cone and dual tests, the column supremum, dyadic comparisons and the two logarithmic equivalences for every discrete group. |
| argument | [Argument](#argument) | Finite projection, approximation by integral columns, local polynomial majorant and all kernel and error estimates. |
| dependency | [C1757](Yin_C_A1757_v1.md#decision-reviewed-local-squares) | The Fejér expansion used in the majorant, rederived at the needed scope. |
| support | [C1201](Yin_C_A1201_v1.md#decision-reviewed-measured-cost) | Comparison only with the use of sums of squares in measured relative entropy. |
| support | [C1322](Yin_C_A1322_v1.md#decision-reviewed-single-column) | Comparison only with the successive one-column moves. |

### Decision reviewed-local-squares

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:35 |
| status | proved |
| reason | Projection on the finite cone identifies the decreasing dual values. The polynomial majorant uses rows inside the stated ball and differs from the lower spectral comparison by summable errors including at the kernel. The independent review covers the single-column test and both uniform implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite cone and dual tests, the column supremum, dyadic comparisons and the two logarithmic equivalences for every discrete group. |
| argument | [Argument](#argument) | Finite projection, approximation by integral columns, local polynomial majorant and all kernel and error estimates. |
| dependency | [C1757](Yin_C_A1757_v1.md#decision-reviewed-local-squares) | The Fejér expansion used in the majorant, rederived at the needed scope. |
| support | [C1201](Yin_C_A1201_v1.md#decision-reviewed-measured-cost) | Comparison only with the use of sums of squares in measured relative entropy. |
| support | [C1322](Yin_C_A1322_v1.md#decision-reviewed-single-column) | Comparison only with the successive one-column moves. |
| review | [R2671](../audits/reviews/Yin_R_A2671_v1.md#finding) | Independent check of (1) through (9), locality, the scalar polynomial expansion, support radii, error constants and quantifiers. |
