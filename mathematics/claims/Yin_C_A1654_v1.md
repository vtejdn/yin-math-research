---
author: Yin
---
# Invariant Bernoulli lower bounds with divergent logarithm on the two-generator free group

A positive invariant Bernoulli lower bound can persist when the determinantal kernel is injective with zero Fuglede–Kadison determinant.
The kernel can have coefficients summable with every polynomial weight.
Finite propagation examples with rational coefficients and strictly positive spectral margins also allow arbitrarily large logarithmic loss at bounded coefficient sum.

I derived these examples on 24 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
They test the converse of the [determinant comparison in C1640](Yin_C_A1640_v1.md#statement) in the setting of [Chen's Theorem 1.4](../audits/literature/Che26b/readme.md#unaudited-discovery-overview).
The coefficient restrictions distinguish these examples from the integral Task.

## Statement

Take \(G=\mathbb F_2=\langle a,b\rangle\) with its word length \(|g|\), group trace \(\tau\) and scalar left convolution operators.
For each of the following positive contractions \(K\), there exists a jointly invariant coupling of its determinantal process with a Bernoulli process of probability \(1/288\) contained in it.
Without the invariance requirement, probability \(1/12\) works.

1. One may have a kernel projection of trace at least \(1/3\).
2. One may have an injective \(K\) with \(\tau\log K=-\infty\) and
   \[
                   \sum_{g\in G}(1+|g|)^d |K_g|<\infty
                              \qquad(d\ge0),                        \tag{1}
   \]
   where \(K_g\) are the convolution coefficients.
   More precisely, for any prescribed sequence \(s_j\in(0,1)\) decreasing to zero one can arrange
   \[
       \tau\mathbf1_{(0,s_j]}(K)\ \ge\ \frac{1}{4\pi j}
                                      \qquad(j\ge1)                 \tag{2}
   \]
   in addition to the divergence.
3. For every sufficiently large integer \(N\) one may take \(K_N\in\mathbb Q G\) supported on the two cyclic subgroups up to word length \(N\), with
   \[
      2^{-N-1}I\le K_N\le(1-2^{-N-1})I,\qquad
      \sup_N\sum_g |(K_N)_g|<\infty,\qquad
      cN\le-\tau\log K_N\le (N+1)\log 2                             \tag{3}
   \]
   for an absolute \(c>0\).

## Argument

### Two functions on a circle

Write \(U_a,U_b\) for the two translation unitaries.
For a measurable function \(0\le f\le1\) on the unit circle, put
\[
                 K(f)=\tfrac12(f(U_a)+f(U_b)).
\]
On each cyclic subgroup the generator is multiplication by \(z\) in the basis of powers \(z^n\) for normalized arc measure \(m\).
Thus the common diagonal of the two summands before weighting is \(p=\int f\,dm\).
Whenever \(p\ge1/6\) the two probability bounds follow from [C1653](Yin_C_A1653_v1.md#statement), thinning the contained Bernoulli field by independent bits if necessary.

With \(f=\mathbf1_{\{\Re z\ge1/2\}}\) take the intersection of the two kernels of the summands.
It has trace at least \(1-2/3=1/3\), since the trace of the join of two projections is at most the sum of their traces by polar decomposition of their row.
This proves part 1.

### Half circles and injectivity

Choose a smooth nondecreasing function \(\psi\) on the real line with values in \([0,1]\), zero up to 1 and one from 2 onward.
For instance use the normalized integral of \(\exp(-1/((x-1)(2-x)))\) on \((1,2)\), extending the integrand by zero.
Set
\[
       f(z)=\sum_{m=1}^\infty a_m \psi(4m\Re z),\qquad
       a_1=1/2,\qquad
       a_m=2^{-m}\min(s_m,e^{-m^2})\quad(m\ge2).
\]
The series is smooth by uniform convergence of the derivative series of every order, since each fixed derivative introduces at most a polynomial in \(m\).
Thus its Fourier coefficients satisfy (1) by repeated integration by parts, and the same follows for \(K(f)\).
We have \(0\le f\le1\), \(f\ge1/2\) for \(\Re z\ge1/2\), and \(f>0\) exactly on the open right half circle.
In particular \(p\ge1/6\).

For \(h=a,b\) let \(E_h=\mathbf1_{\{\Re z\le0\}}(U_h)\) and \(S_h=2E_h-I\).
The \(S_h\) are trace zero symmetries.
The unitary \(S_a S_b\) has all nonzero integer moments zero.
Indeed the trace of any alternating product of centered trigonometric polynomials in the two unitaries vanishes by reduced words.
For the symmetries the same follows by approximation in \(L^2(m)\) with uniformly bounded centered trigonometric polynomials.
One can convolve with \(n^{-1}|1+z+\cdots+z^{n-1}|^2\), which preserves the mean and the sup bound and multiplies each Fourier coefficient of index \(k\) by \((1-|k|/n)_+\).
The \(L^2\) convergence follows by Parseval and passage in each fixed product by telescoping and trace Cauchy–Schwarz.
In particular \(S_a S_b\) has no fixed space of positive trace, since the average of its first \(n\) powers has squared \(L^2(\tau)\) norm equal to \(1/n\).
By faithfulness there is no nonzero vector common to \(E_a,E_b\).
This gives injectivity of \(K(f)\), since the kernel of a sum of positive operators is the intersection of their kernels.

For \(0<\Re z\le1/(4j)\) all the first \(j\) terms vanish and \(f\le\min(s_j,e^{-j^2})=:u_j\).
Intersect \(E_b\) with the spectral projection for \(\Re z\le1/(4j)\) on the \(a\) side.
The intersection has trace at least \(\arcsin(1/(4j))/\pi\ge1/(4\pi j)\) by the same dimension estimate.
On it the quadratic form of \(K(f)\) is at most \(u_j/2\) times the squared norm.
Thus the spectral subspace up to \(u_j\) has at least this trace, by intersecting with its orthogonal complement if necessary.
This gives (2) and \(-\tau\log K(f)\ge j^2/(4\pi j)\) for every \(j\), proving part 2.

### Rational polynomials of bounded coefficient sum

Put \(y=(1+\Re z)/2\) and \(h(t)=\min(1,(8t-5)_+)\) on \([0,1]\).
For a binomial variable \(X\) with \(N\) trials of success probability \(y\) use
\[
           b_N(y)=\mathbb E h(X/N),\qquad
           f_N(z)=2^{-N-1}+(1-2^{-N}) b_N(y).
\]
These are rational polynomials in the indicated real variable, giving rational Laurent coefficients for \(f_N\) through degree \(N\).
The margins in (3) follow immediately for \(K_N=K(f_N)\).
The uniform difference of \(b_N\) from \(h\) is at most \(4/\sqrt N\) by the Lipschitz bound and the variance.
Since \(h=1\) for \(y\ge3/4\), the mean of \(f_N\) is at least \(1/6\) for all sufficiently large \(N\).
Coupling the trials at two parameters by the same uniforms gives Lipschitz constant at most 8 for \(b_N\), hence angular derivative bounded by 4 for \(f_N\).
Parseval bounds \(\sum_k(1+k^2)|\widehat f_N(k)|^2\) by 17, giving the asserted uniform absolute sum by Cauchy–Schwarz.

When \(y\le9/16\) and \(t>0\),
\[
         b_N(y)\le\mathbb P(X>5N/8)
             \le\left[e^{-5t/8}(1+(9/16)(e^t-1))\right]^N .
\]
This follows by taking the exponential moment.
The bracket starts at one with strictly negative derivative, so \(f_N\le e^{-c_0 N}\) there for some \(c_0>0\) and all large \(N\).
The set corresponds to \(\Re z\le1/8\), of measure \(1/2+\arcsin(1/8)/\pi\).
The two associated spectral projections have intersection of trace at least \(2\arcsin(1/8)/\pi\).
As above this bounds the spectral mass of \(K_N\) up to \(e^{-c_0 N}\) from below.
Integrating the logarithm and using the lower margin for the other direction gives (3).
The rational denominators here cannot be dropped from the complexity analysis, since clearing a common denominator adds its logarithm to the logarithm of the injective kernel.

## Current assessment

[Selected decision](#decision-reviewed-free-group-examples)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:33 |
| status | open |
| reason | The prescribed tail, injectivity, comparison and rational polynomial estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous separation of invariant Bernoulli lower bounds from finite logarithm for smooth injective convolution, and quantitative rational finite propagation approximations to low spectral mass. |
| argument | [Argument](#argument) | Use two free factors, exclude the common kernel by centered symmetries, prescribe the low spectral mass by smooth cutoffs and estimate the absolute sums of binomial polynomials. |
| dependency | [C1653](Yin_C_A1653_v1.md#decision-initial) | Product lower bounds from two factors of equal weight and common diagonal. |

### Decision reviewed-free-group-examples

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:36 |
| status | proved |
| reason | I accept the proof with the reviewed free factor comparison after independent checks of both probability constants, the common kernel, the prescribed tail and finite propagation estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous separation of invariant Bernoulli lower bounds from finite logarithm for smooth injective convolution, and quantitative rational finite propagation approximations to low spectral mass. |
| argument | [Argument](#argument) | Use two free factors, exclude the common kernel by centered symmetries, prescribe the low spectral mass by smooth cutoffs and estimate the absolute sums of binomial polynomials. |
| dependency | [C1653](Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Product lower bounds from two factors of equal weight and common diagonal. |
| review | [R1614](../audits/reviews/Yin_R_A1614_v1.md#finding) | Independent inspection of all three examples, the comparison specialization and the limitations concerning integral coefficients. |
