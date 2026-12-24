---
author: Yin
---
# Tests with a nonmonic polynomial of degree below the fiber size

For a vanishing factor with a nonunit leading coefficient, using more roots than its degree gives an integral section test.
The price is a specific logarithm at the roots.
For a rational root one can compare that price with the actual potential there.

I obtained the extension on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It supplements the tests of [C1524](Yin_C_A1524_v1.md#statement) and [C1525](Yin_C_A1525_v1.md#statement).

## Statement

Allow an additional test \((p,m)\) for any complex polynomial \(p\) and positive integer \(m\) satisfying \(p(0)\ne0\) and \(\deg p<m\).
Use
\[
  k_{p,m}(w)=
    \begin{cases}
           m^{-1}\log|p(w)|,&p(w)\ne0,\\
           \log|w|,&p(w)=0,
    \end{cases}
    \qquad
  \int u\,d\lambda_{p,m,t}
     =\int_{\mathbb T}\frac1m\sum_{p(z)=e^{-t}\xi z^m}u(z)\,d\xi .    \tag{1}
\]
As before, roots count with multiplicity and \(d\xi\) is Haar probability.

The entire assertion of C1524 still holds with any of these additional tests in its finite lists.
If their polynomials have Gaussian integer coefficients, the rank and logarithmic conclusions of C1525 still hold with terms \(\theta_{i,(p,m)} k_{p,m}(w)\) allowed in its potential lower bounds, using the same total weight constraint across both types of polynomial tests.
For instance \(p(z)=a z+b\) with \(ab\ne0\) and \(m=2\) uses \(\frac12\log|aw+b|\) off the root and \(\log|b/a|\) at the root.

## Argument

### New means

For fixed \(t\), the fiber polynomial
\[
                            x^m-e^t\bar\xi p(x)
\]
is monic of degree \(m\), with bounded coefficients and nonzero constant term.
The continuity and probability argument in [C1524](Yin_C_A1524_v1.md#means-of-one-potential) applies.
For its potential \(u\) with finite constant and measure \(\gamma\), the mean has the same formula as (5) there with
\[
           K_{p,m}(t,w)=
             \frac1m\max\{m\log|w|,\,t+\log|p(w)|\} .                  \tag{2}
\]
Indeed the product over the fiber gives \(w^m-e^t\bar\xi p(w)\) and the circle mean gives (2).
At time zero the normalized kernel \(K_{p,m}(0,w)-\log^+|w|\) is continuous and bounded since the two polynomials have no common root and the degree of \(p\) is less than \(m\).

The kernel is convex with change at most \(|t-t'|/m\) and limiting slope \(1/m\) off the roots of \(p\), zero on those roots.
Thus the signed quantity in C1524 (6) is now
\[
                        q_{p,m}(u)=-\gamma\{p\ne0\}/m .
\]
Subtracting the respective pointwise slopes times \(t\) gives decreasing kernels with limit (1).
The normalized kernels have a common upper bound after this adjustment, so (6) and (7) of C1524 hold by monotone convergence and integration.

For clarity, these are all properties of the tests used in the induction of [C1524](Yin_C_A1524_v1.md#successive-limits).
The bounded normalized kernels at time zero give (8) there and comparison between different tests, and the Lipschitz bounds extend the directional hypotheses to real directions.
The slice upper bound from (8) implies the slice value of \(q_{p,m}\) is at least the one-coordinate parameter \(q\) of (9), irrespective of its sign.
Thus (9) is decreasing and each step of the induction still uses averaging over a compactly supported law at fixed time.
Formula (10) and the identification of the reduced slopes use only these properties and the given directional bounds.
Finally (6) and (7) of C1524 with these new kernels give the same integration step, proving the first assertion.

### Integral directions

In [C1525](Yin_C_A1525_v1.md#realizing-one-integral-direction) use for this test the matrix of multiplication by \(x\) in the monomial basis modulo
\[
                             x^m-u_i^{-1}\xi^{-v_i}p(x),
\]
where \(u_i\) is the independent central Haar coordinate, \(v_i\) the direction component and \(\xi\) the section variable.
The exponents of \(\xi\) in the entries belong to \(\{0,-v_i\}\).
They have Gaussian integer coefficients over the Haar group.
Include the size \(m\) in the product of matrix sizes, and include \(d_i v_i\) from this coordinate in the clearing exponent \(a\) there.
Then clearing works for every monomial of the given multidegree, before or after taking the fixed corner.

At each fixed nonzero \(\xi\), a repeated root would be a nonzero root of \(x p'(x)-m p(x)\) and would determine \(u_i\).
This gives a null set since that polynomial has nonzero constant term.
Any prescribed root likewise determines the phase, so the averaged law is atomless.
Consequently the diagonalization, rank and spectral integration arguments give exactly (4) of C1525 with the new size and clearing exponent, by (1).
The coefficients after clearing still give integral sections, so the passage to the corrected directional slopes is unchanged.
The first assertion now proves (3) of C1525 at this enlarged scope.
Conjugation replaces \(p\) by \(\overline{p(\bar z)}\) without changing \(m\), and reflection preserves the corresponding test by (1).
This gives the same alternating product argument and proves the second assertion.

## Current assessment

[Selected decision](#decision-reviewed-nonmonic-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:01 |
| status | open |
| reason | The slope at a vanishing factor and the realization in the integer sections await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extension of polynomial integration and substitution to nonmonic tests with a prescribed value at roots. |
| argument | [Argument](#argument) | Use the varying monic polynomial obtained from a Laurent power, compute the corrected kernel at its roots and clear powers in the multiplication matrices. |
| dependency | [C1524](Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | Kernel conditions for the successive limits and integration. |
| dependency | [C1525](Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Integral matrices realizing the directions and the rectangular transfer. |

### Decision reviewed-nonmonic-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:03 |
| status | proved |
| reason | I accept the additional test after checking the value and slope at the roots, the clearing exponent and the independent review of the induction and integral section arguments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extension of polynomial integration and substitution to nonmonic tests with a prescribed value at roots. |
| argument | [Argument](#argument) | Use the varying monic polynomial obtained from a Laurent power, compute the corrected kernel at its roots and clear powers in the multiplication matrices. |
| dependency | [C1524](Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | Kernel conditions for the successive limits and integration. |
| dependency | [C1525](Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Integral matrices realizing the directions and the rectangular transfer. |
| review | [R1486](../audits/reviews/Yin_R_A1486_v1.md#finding) | Independent inspection of both transfers, the nonmonic linear example and the Laurent realizations. |
