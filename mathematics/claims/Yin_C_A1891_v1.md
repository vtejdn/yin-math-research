---
author: Yin
---

# Lower bounds by changing directed weights along a potential

An exponential change of edge weights can preserve all the closed walks while changing the operator spectral radius and the distribution of singular values.
If one such change puts the positive logarithms of powers below linear growth, the closed walk formula gives a lower bound at every change, including the original weights.
In particular, on a recurrent lifted component one can obtain this lower bound without any assumption on the powers of the operator.

I obtained the comparison on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It extends the sign criterion in [C1887](Yin_C_A1887_v1.md#statement).
It uses convexity twice, first on the powers with a scalar damping and then on the logarithm of the pencil.

## Statement

Take a finite directed graph on \(k\) types with group labels, over any discrete group.
An edge \(e:i\to j\) labelled \(g_e\) lifts from \(x=(i,h)\) to \(y=(j,g_e h)\).
Write \(Z\) for the matrix formed by adding \(z_e g_e\) in row \(j\), column \(i\) with arbitrary complex weights \(z_e\).
Let \(D\) be a positive scalar diagonal on the types and set \(X=D^{-1}Z\).
Use the summed group trace \(\mathrm t\), the logarithm \(\ell(A)=\mathrm t\log|A|\) counting every nonzero kernel as \(-\infty\), and \(H(A)=\mathrm t\log^+|A|\) with \(\log^+0=0\).

Call a real vector \(b=(b_e)\) admissible if there is a real function \(p\) on the lifted sites with
\[
                        b_e=p(y)-p(x)
\]
for every lift of every edge.
There is no boundedness condition on \(p\).
Write \(Z_b,X_b\) for the corresponding matrices with edge factors \(e^{b_e}\).
Assume
\[
  \text{for every }0<v<1\text{ some admissible }b\text{ satisfies }
                  \lim_{n\to\infty} n^{-1}H((vX_b)^n)=0 .          \tag{1}
\]
For instance \(\inf_b r(X_b)\le1\) suffices, using the regular operator spectral radius.

Then \(|\mathrm t(X^n)|\le k\) for \(n\ge1\) and for \(0<u<1\),
\[
 \begin{split}
 \min_c\ell(D-uZ_c)&=P(u):=\ell(D)-
                    \operatorname{Re}\sum_{n\ge1}\frac{u^n}{n}\mathrm t(X^n),\\
                 \ell(D-Z_c)&\ge\limsup_{u\uparrow1}P(u)              \tag{2}
 \end{split}
\]
for every admissible \(c\), with minimization over the same space.
If (1) holds also at \(v=1\) for some \(b\), the radial limit exists, possibly \(-\infty\), and is the minimum of \(\ell(D-Z_c)\), attained at \(b\).

### Integral comparison and recurrent components

Suppose \(D\) is integral and \(W\) has weights \(w_e\) that are positive integers with \(w_e\ge|z_e|\).
Set \(K=D^{-1}W\).
Assume
\[
   \limsup_n\mathrm t(K^n)^{1/n}\le1,\qquad
   \text{there is no critical finite component in the lift}          \tag{3}
\]
in the sense of [C1886](Yin_C_A1886_v1.md#statement).
Under (1) every \(D-Z_c\) is injective and
\[
        \ell(D-Z_c)\ge\ell(D)-\operatorname{Re}
                       \sum_{n\ge1}\frac{\mathrm t(X^n)}n\ge0 .       \tag{4}
\]
The series is absolutely convergent.

There is an alternative sufficient condition for (4) under (3), with no power hypothesis.
Require that every lifted edge internal to a strongly connected component of the **type graph** lie on a closed directed walk of the lift.
At every site in an infinite strongly connected component of the lift require recurrence at the threshold,
\[
                          \sum_{n\ge0}(K^n)_{xx}=\infty .           \tag{5}
\]
In this case (4) holds, and its first inequality is attained on each diagonal type component for some admissible vector on that component.
This assertion about attainment uses the components separately.

## Argument

### Convexity and the powers

The admissible vectors form a real vector space.
All positive power traces are unchanged by these weights since each contributing walk closes at the same site.
For any admissible \(b,d\), write \(X_{b+z d}\) for the corresponding analytic matrix with \(z\) complex.
Changing the imaginary part by \(t\) conjugates this matrix by the unitary with diagonal entries \(e^{itp(x)}\) for a potential of \(d\).
Although that unitary need not be equivariant, conjugation preserves the regular diagonal entries at all sites, including after taking functions of the modulus of any polynomial in this matrix.

In particular the real functions
\[
        t\longmapsto\ell(D-uZ_{b+t d}),\qquad
        t\longmapsto\tfrac12\mathrm t\log(I+Y(t)^*Y(t)),\quad
        Y(z)=e^{-n M z}(vX_{b+z d})^n
\]
are convex, for any real \(M\), \(n\ge1\) and fixed \(u,v\) in the indicated ranges.
Indeed the regularized trace logarithms are subharmonic in \(z\) by [the differentiation in C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
The computation uses only analyticity and local norm bounds, and the extra scalar phase in \(Y\) has no effect on its modulus.
Independence of the imaginary coordinate gives convexity on the real line.
For the first function use \(\epsilon I\) in the squared modulus and send \(\epsilon\downarrow0\).
The convexity inequality persists with values in \([-\infty,\infty)\).

Fix \(0<u<v<1\) and take \(b\) as in (1).
Choose \(M=\max_e |d_e|\), taking zero for the empty list.
For fixed \(n\) the second convex function is bounded above on \(t\ge0\), since after the scalar damping every term in the finite expansion has nonpositive exponent.
It is therefore nonincreasing there.
Since
\[
           H(Y)\le\tfrac12\mathrm t\log(I+Y^*Y)
                       \le H(Y)+\tfrac k2\log2 ,
\]
using both \(d\) and \(-d\) shows
\[
      H((uX_{b+t d})^n)\le H((vX_b)^n)+\tfrac k2\log2
                     \quad\text{if }u\le v e^{-M|t|}.               \tag{6}
\]
Thus the growth condition for \(uX_{b+t d}\) holds on a whole interval about zero along every direction.

By [C1865 (2)](Yin_C_A1865_v1.md#statement) for \(vX_b\), with the trace divided by \(k\), we have \(v^n|\mathrm t(X^n)|\le k\).
Sending \(v\) to one proves the trace bound.
The radial formula there for \(uX_{b+t d}\), together with [multiplicativity in C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), now gives \(\ell(D-u Z_{b+t d})=P(u)\) on that interval, since the series is absolutely convergent at \(u<1\).
A convex function constant on an open interval takes its minimum there.
Using \(d=c-b\) proves the minimum formula.
The full logarithm is upper semicontinuous in norm as a decreasing limit of the continuous regularizations.
Hence passing to \(u=1\) gives the second part of (2).
When (1) holds at \(v=1\), apply C1865 directly at \(X_b\) to identify the limit and obtain equality.
The spectral radius test follows by choosing \(r(X_b)<1/v\) for each \(v<1\).

Under (3), absolute domination by the nonnegative walks and [C1886 (2)](Yin_C_A1886_v1.md#statement) give
\[
           \sum_{n\ge1}\frac{|\mathrm t(X^n)|}{n}
                    \le\sum_{n\ge1}\frac{\mathrm t(K^n)}n
                    \le\ell(D).
\]
This proves (4) under (1), including injectivity since the full logarithm is finite.

### Finding the potential at recurrence

Now take a strongly connected component of the type graph and discard all edges to other type components.
Every remaining lifted edge lies in a strongly connected component by the return hypothesis.
Starting in one such lifted component one can reach every type of the chosen block, and all lifted components there are its translates.
Hypothesis (3) passes to the block since every closed walk stays inside its type component.
If the lifted components are finite, the internal \(K\) is a direct sum of copies of a fixed finite matrix of spectral radius at most one by [C1886](Yin_C_A1886_v1.md#components-and-the-finite-case).
Domination gives the same radius bound on \(X\) there, so \(b=0\) works even at \(v=1\) by the norm spectral radius formula.

In an infinite lifted component let \(G_{yx}(u)\) be the total walk weight from \(x\) to \(y\) with weights \(u k_e\), \(k_e=w_e/d_j\) on an edge ending at type \(j\), including empty walks.
Write \(F_u(x,y)=G_{yx}(u)/G_{yy}(u)\).
As in [the first visit calculation of C1890](Yin_C_A1890_v1.md#finite-sets-and-the-weight-of-an-exit), this is nondecreasing in \(u\), satisfies the product inequality and is bounded above near one by \(1/F_u(y,x)\).
Thus the limit \(F(x,y)\) is positive and finite.
For each directed edge from \(x\) to \(y\),
\[
                F(x,y)F(y,x)=1
\]
by [C1890 (3)](Yin_C_A1890_v1.md#finite-sets-and-the-weight-of-an-exit).
Indeed \(u k_e G_{xy}(u)\) tends to infinity by (5) after prepending a fixed path from \(y\) to \(x\).
By multiplying along paths the equality extends to all pairs.
The product inequality in both directions then forces \(F(x,y)F(y,z)=F(x,z)\).

Choose an origin \(o\) in each component and set \(p(x)=\log F(x,o)\).
For edges the difference \(p(y)-p(x)=-\log F(x,y)\) depends only on the type edge by translation, giving an admissible \(b\).
The first step identity
\[
           F_u(x,o)=\frac{1_{x=o}}{G_{oo}(u)}
                   +\sum_{e:x\to y} u k_e F_u(y,o)
\]
gives \(\sum_{e:x\to y} k_e e^{b_e}=1\) in the limit.
Thus the changed nonnegative walk has column sums one.
Every power has the same property and row sums bounded by the number of types, since the total row sums and total column sums over one representative of each type agree by translation.
By Cauchy–Schwarz the powers are bounded in operator norm by the square root of that number, also for the dominated \(X_b\).
Consequently (1) holds at \(v=1\) on this block, proving (4) and the minimum assertion there.

Finally the whole matrix is block triangular in an ordering of the strongly connected type components.
Every admissible vector restricts to one on each block.
The finite full logarithms on diagonal blocks give inverses in the logarithmic ring by polar decomposition and integration of the negative logarithm.
Factoring out these blocks leaves a triangular matrix with identity diagonal and entries in that ring, a product of elementary shears of logarithm zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Adding block logarithms and power traces proves (4) as stated.

## Current assessment

[Selected decision](#decision-reviewed-potentials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:52 |
| status | open |
| reason | The two convexity arguments and the alternative using recurrent components await inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The minimum of the radial logarithm over changes by potentials, its boundary comparison and the sufficiency of return growth with recurrence. |
| argument | [Argument](#argument) | Convexity of the damped powers and logarithm, the first visit potential at recurrence and triangular factorization. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Subharmonicity calculation for bounded analytic matrices on a finite corner. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Trace bound and radial formula up to the boundary under sublinear positive logarithms of powers. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, products and shears. |
| dependency | [C1886](Yin_C_A1886_v1.md#decision-reviewed-logarithmic-returns) | Return series bound, component decomposition and finite restrictions. |
| dependency | [C1890](Yin_C_A1890_v1.md#decision-reviewed-directed-returns) | The first visit product estimate at an edge, including its limit when the return series diverges. |

### Decision reviewed-potentials

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:42 |
| status | proved |
| reason | I accept the convexity and recurrence arguments after the independent check in R1855. The minimizing potentials in the recurrence conclusion are chosen separately on the diagonal components. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The radial minimum, boundary comparison, integral majorant and recurrent component conclusions. |
| argument | [Argument](#argument) | Damped convexity, first visits, recurrence and triangular elimination. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Subharmonicity of the regularized logarithms. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Trace bound and radial formula after normalization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, products and shears. |
| dependency | [C1886](Yin_C_A1886_v1.md#decision-reviewed-logarithmic-returns) | Absolute summation, components and finite restrictions. |
| dependency | [C1890](Yin_C_A1890_v1.md#decision-reviewed-directed-returns) | First visit inequality and edge estimate at recurrence. |
| review | [R1855](../audits/reviews/Yin_R_A1855_v1.md#finding) | Independent whole-proof review including the five interfaces and the scope of attainment. |
