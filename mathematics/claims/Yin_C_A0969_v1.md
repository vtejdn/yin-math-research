---
author: Yin
---

# From traces on irreducible blocks to scalar entries in orthonormal bases

The traces of words on a matrix block are independent of the choice of orthonormal basis.
To apply the commutative comparison to all matrix entries we need to choose bases, even when the blocks approach a reducible tuple.
We first integrate over the choices, then select just one basis for each block.

## Statement

### Entry lists at fixed block size

Fix \(d,g\ge1\).
Let \(\beta_j,\gamma_j\) be Borel probabilities on \(g\)-tuples of \(d\)-square complex matrices, with no bound on their norms.
Assume [C968, (2)](Yin_C_A0968_v1.md#trace-polynomials-on-one-block-size) for these probabilities, for all fixed trace polynomial bounds, using the same definitions without any irreducibility requirement.
For a tuple \(Z\) and a unitary \(U\), let
\[
           z(Z,U)=\big((U^*Z_i U)_{ab}\big)_{i,a,b}\in\mathbb C^{gd^2}.
\]
Let \(p,q\) be scalar polynomials of degree at most \(l\) in these coordinates and their conjugates and write
\[
        f_{p,q}(Z,U)=
           \frac{|p(z(Z,U))|^2}{|p(z(Z,U))|^2+|q(z(Z,U))|^2}
\]
with value zero at a common zero.
Use normalized Haar probability \(dU\) on the unitary group.
For each fixed \(l\),
\[
         \sup_{p,q}\left|\int\!\!\int f_{p,q}(Z,U)\,dU\,
                                        d(\beta_j-\gamma_j)(Z)\right|\to0 .
                                                                      \tag{1}
\]
For uniform empirical probabilities of two lists of the same length \(N_j\to\infty\), one can choose one unitary for each list position on each side so that the resulting two entry lists satisfy [the scalar comparison of C959](Yin_C_A0959_v1.md#two-polynomial-values), also for conjugate variables.
The same choices work for all fixed degrees and arbitrary moving coefficients.

## Argument

### Haar integrals of entry polynomials

For any polynomial in entries of the conjugated matrices and their adjoints, its integral over the unitary is a trace polynomial, of bound depending only on \(d,g\) and the original degree bound.
Indeed replace adjoint entries by entries of a second formal tuple and regard all \(2g\) matrices as independent.
Integration gives a complex polynomial in these matrices unchanged by simultaneous unitary conjugation by left invariance of Haar probability.
It is then invariant under all invertible complex changes of basis.
To see this at fixed matrices, clear the determinant in the invariance identity.
A polynomial in a matrix vanishing on all unitaries vanishes identically.
Substitute the Cayley transform \((I+iT)(I-iT)^{-1}\), clear denominators and use that the Hermitian matrices form a real form on which polynomial vanishing implies identical vanishing.
The inverse transform covers the dense set with \(-1\) off the spectrum.

Apply [Procesi, Theorem 1.3](../audits/literature/Pro76/readme.md#yin), over the characteristic-zero field \(\mathbb C\), to these \(2g\) matrices.
Each invariant is a polynomial in traces of words, and we may now substitute the adjoints.
A bound for a fixed degree follows by doing this once for the finitely many monomials before integration and using linearity.
Replacing ordinary traces by normalized traces changes only constants.
This use requires no uniform bound on the scalar coefficients.

### Zeros in the orbital average

For fixed \(Z,p,q\) set
\[
          B=|p(z(Z,U))|^2,\qquad A=B+|q(z(Z,U))|^2,\qquad
                                 a=\int A\,dU.
\]
If \(a=0\) the ratio vanishes almost everywhere.
Otherwise put \(R=B/a\), \(S=A/a\).
Then \(0\le R\le S\), \(\int S\,dU=1\).
All such \(S\) lie in one fixed finite-dimensional space of continuous polynomials in entries of \(U,\bar U\) restricted to the group, since the degree in those entries is bounded by \(4l\).

The nonnegative elements of this space with integral one form a compact set in the uniform norm.
Indeed the integral of the absolute value is a norm by full support of Haar probability, hence equivalent to the uniform norm.
Each element has zero set of Haar measure zero.
For an elementary verification, choose \(T\) in a real ball of Hermitian matrices with a density and put \(V=(I+iT)(I-iT)^{-1}\).
For each fixed unitary \(U\), a nonzero polynomial function on the group evaluated at \(VU\) gives a nonzero rational function of the real coordinates of \(T\).
The full Cayley chart has dense image, and its denominators never vanish on Hermitian matrices.
The real zero set has Lebesgue measure zero by induction on the number of variables and the finite roots of a nonzero univariate polynomial.
Integrating also over \(U\) and using left invariance proves the assertion.

Consequently, uniformly in the compact set,
\[
                     \|S\|_{\infty}\le M,\qquad
                   \lim_{\delta\downarrow0}\sup_S
                               \Pr_U(S\le\delta)=0 .                \tag{2}
\]
For the latter bound a violating sequence has a uniformly convergent subsequence and would give positive mass to the zero set of its limit.
Use \(M\ge1\).
For \(a>0\) approximate \(f_{p,q}\) in mean by
\[
                \frac{R}{M}\sum_{h=0}^{k-1}(1-S/M)^h.
\]
Below \(\delta\) the error is bounded by one, and above it the error is at most \((1-\delta/M)^k\), since \(R\le S\).
For \(a=0\) take the approximation identically zero.
This is uniform in \(Z,p,q\) by (2).

The integrals of its terms are linear combinations of
\[
                        \frac{\int B A^r\,dU}{a^{r+1}},
                        \qquad 0\le r<k,
\]
again zero where \(a=0\).
The numerator there is zero as well.
These are quotients of trace polynomials of fixed bound for fixed \(k\), and their moduli are at most \(M^{r+1}\) by (2).
The [bounded quotient argument of C968](Yin_C_A0968_v1.md#bounded-quotients) applies without irreducibility, since only (2) of that claim is used for it.
For fixed \(k\) the averaged approximations therefore have uniformly vanishing integral differences.
Then let the approximation error tend to zero to prove (1).

### Selecting the actual bases

Fix a list \(Z_1,\ldots,Z_N\) and draw independent Haar \(U_i\).
At fixed degree bound consider the expected supremum over tests of the absolute difference between the empirical mean and the mean of the individual Haar integrals.
To avoid measurability assumptions about a supremum at zeros, first take the regularized family with denominator \(A+\eta\) for any \(\eta>0\), using its supremum to bound the one at \(\eta=0\) by dominated convergence at each fixed \(p,q\).
For this positive-parameter family the supremum is measurable, since the functions and their expectations are continuous in the parameters and a countable dense subset suffices.
Write \(f\) for its members.

With independent copies \(U'_i\) the expected supremum is bounded by
\[
           \mathbb E\sup_f \left|\frac1N\sum_i
                    \varepsilon_i\big(f(Z_i,U_i)-f(Z_i,U'_i)\big)\right|
\]
for independent uniform signs \(\varepsilon_i\) independent of all the unitaries.
Indeed for each test the centered mean is the conditional expectation of the difference from the copy.
The supremum of its absolute value is bounded by the conditional expectation of the supremum of the absolute differences.
Each pair is exchangeable, so its difference can then be multiplied by the independent sign.
This is the [independent-copy symmetrization used in C_F0398](Yin_C_F0398_v1.md#spread).
It only needs independence across the pairs.

Conditional on both lists of unitaries, quantize the \(2N\) values with a grid of mesh at most \(\rho>0\) in \([0,1]\).
The number of possible patterns is polynomial in \(1+N\) with exponent and constant depending on \(d,g,l,\rho\).
Use [the sign count in C959](Yin_C_A0959_v1.md#a-uniform-finite-net-for-varying-coefficients) on the coefficient variables and \(\eta\).
Indeed the denominator is positive and clearing it gives quadratic comparisons with the grid levels.
The extra variable \(\eta\) enters only linearly.
The supremum changes by at most \(2\rho\) under this quantization.
Each fixed pattern gives a signed average of quantities of modulus at most one with tail probability at most \(2\exp(-Nu^2/2)\) above \(u>0\), by the [exponential moment bound](Yin_C_A0962_v1.md#balancing-all-pencils) with bound one.
A union bound gives conditional expectation of the original supremum at most \(2\rho+u+o(1)\), uniformly in the data, by bounding the absolute quantized average by one on the exceptional event.
Taking \(N\to\infty\), then \(\rho,u\downarrow0\), proves the claimed vanishing of the positive-parameter bound.

Choose bases with this bound tending to zero for both lists at the fixed degree.
For instance require the sum of the two empirical discrepancies for the regularized families to be at most twice its expectation.
Increasing the degree at successive sufficiently large thresholds gives one sequence of choices working for all fixed degrees.
Together with (1) this proves the required scalar comparison for the entry lists.

## Current assessment

[Selected decision](#decision-reviewed-orbit-selection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:00 |
| status | open |
| reason | Select compatible bases through uniform orbit averages, including degenerate orbit polynomials and unbounded coefficient growth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparison of Haar-averaged entry ratios from the scalar trace polynomial comparisons. A single basis per position in empirical lists for all fixed degrees. |
| argument | [Argument](#argument) | Formal adjoint variables, invariant polynomials, uniform control of orbital small values, bounded quotients, independent symmetrization and a uniform count of grid patterns. |
| dependency | [C968](Yin_C_A0968_v1.md#bounded-quotients) | Comparison of bounded quotients of trace polynomials, using only the two-polynomial test at a fixed size. |
| dependency | [Pro76](../audits/literature/Pro76/readme.md#yin) | Theorem 1.3, p. 313, for polynomial invariants of simultaneous conjugation in characteristic zero, after introducing independent variables for the adjoints. |
| dependency | [C959](Yin_C_A0959_v1.md#a-uniform-finite-net-for-varying-coefficients) | Sign counts for a fixed number of continuous parameters and degree, applied to common grid data. |
| dependency | [C962](Yin_C_A0962_v1.md#balancing-all-pencils) | Tail bound for independent signed averages of bounded quantities. |
| support | [C_F0398](Yin_C_F0398_v1.md#spread) | Independent copies and signs. The conditional expectation and exchangeability steps are included here. |

### Decision reviewed-orbit-selection

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:03 |
| status | proved |
| reason | Normalization by the Haar integral bounds the orbital denominator in a compact space of functions, including arbitrary degeneracy before the scaling. Regularizing first permits a countable set of tests for the sampling bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparison of Haar-averaged entry ratios from the scalar trace polynomial comparisons. A single basis per position in empirical lists for all fixed degrees. |
| argument | [Argument](#argument) | Formal adjoint variables, invariant polynomials, uniform control of orbital small values, bounded quotients, independent symmetrization and a uniform count of grid patterns. |
| dependency | [C968](Yin_C_A0968_v1.md#bounded-quotients) | Comparison of bounded quotients of trace polynomials, using only the two-polynomial test at a fixed size. |
| dependency | [Pro76](../audits/literature/Pro76/readme.md#yin) | Theorem 1.3, p. 313, for polynomial invariants of simultaneous conjugation in characteristic zero, after introducing independent variables for the adjoints. |
| dependency | [C959](Yin_C_A0959_v1.md#a-uniform-finite-net-for-varying-coefficients) | Sign counts for a fixed number of continuous parameters and degree, applied to common grid data. |
| dependency | [C962](Yin_C_A0962_v1.md#balancing-all-pencils) | Tail bound for independent signed averages of bounded quantities. |
| support | [C_F0398](Yin_C_F0398_v1.md#spread) | Independent copies and signs. The conditional expectation and exchangeability steps are included here. |
| review | [R927](../audits/reviews/Yin_R_A0927_v1.md#finding) | All hypotheses, trace generation, zeros, small values, bounded quotients, empirical selection and measurability. |
