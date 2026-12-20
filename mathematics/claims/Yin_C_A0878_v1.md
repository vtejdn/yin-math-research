---
author: Yin
---

# Comparing random singular laws at each scale by two free resolvents

Fix a list of operator coefficients.
A free circular sum gives an upper bound for every orthonormal system and a lower bound for several classical laws.
This comparison works at each positive scale before taking moments or limits.
It needs no maximization over a choice of coefficients.

## Statement

Let \(\mathcal M\) have a faithful normal tracial state \(\tau\).
Take any finite list \(a_i\in L^0(\mathcal M)\), and let
\[
           D_\xi=\sum_i a_i\otimes \xi_i,\qquad
           \delta_t(D)=\phi\big(I-(I+t D^* D)^{-1}\big),\quad t>0 .
\]
Here \(\xi_i\) are orthonormal in \(L^2(\mathcal N,\sigma)\) for any von Neumann algebra with a faithful normal tracial state and \(\phi\) is the corresponding product state.
For standard free circular elements \(c_i\) put \(d=\delta_t(D_c)\), the same value as for standard free semicircular elements.

1. For every such orthonormal system one has \(\delta_t(D_\xi)\le2d\).
2. For independent centered classical variables with unit second moments and fourth absolute moments bounded by \(m<\infty\),
   \[
         \frac{d}{\max(3,m)}\le \delta_t(D_\xi)\le2d .              \tag{1}
   \]
   When \(\sigma(\xi_i^2)=0\) for each \(i\), one can replace \(\max(3,m)\) by \(\max(2,m)\).
   In particular the lower bounds are \(d/3\) for independent uniform signs and real standard Gaussians and \(d/2\) for independent standard complex Gaussians or independent uniform phases.
   The lower bound \(d/2\) also holds for free Haar unitaries.
3. All these comparisons, with their respective constants, hold when the defect on both sides is replaced by any one of
   \[
       \operatorname{rk}(D),\qquad \phi\log(I+u D^*D)\quad(u>0),
                   \qquad \phi|D|^p\quad(0<p<2).
   \]
   Ranks use the product state.
   The integrals may be infinite.

At a fixed positive scale no constant lower bound by a positive multiple of \(d\) can be required uniformly over all orthonormal systems, even for one nonzero scalar coefficient.

## Argument

### Conditional second moments

First assume the \(a_i\) bounded.
Absorb \(\sqrt t\) in them and write \(T=D_\xi\) at this new scale, \(\delta=\delta_1\).
Take \(X,Y\) for the corresponding free sum as in [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures), taking equal probabilities and multiplying the entries by the square root of the list length.
With \(E={\rm id}\otimes\sigma\), set \(S=X^{1/2}T\), \(W=S Y^{1/2}\).
Tensor products with the identity are implicit.
The two equations of C874 and orthonormality give
\[
 \begin{split}
      E(S^*S)&=\sum_i a_i^* X a_i=Y^{-1}-I,\\
      E(W^*W)&=I-Y=:R,\qquad E(WW^*)=I-X=:L,\\
      \tau(R)&=\tau(L)=d .                                         \tag{2}
 \end{split}
\]
When only second moments are given these formulas mean trace pairings against bounded first-factor operators.
They follow by multiplication of the finite sums and Hilbert orthogonality.

### Upper bound

For bounded \(T\),
\[
 \begin{split}
      \delta(S)
        &=\phi\big(T^*X T(I+T^*X T)^{-1}\big)\\
        &\ge\phi\big(X T(I+T^*T)^{-1}T^*\big)
         \ge \delta(T)-d .
 \end{split}
\]
Indeed inversion reverses the order of the two regularized squares.
For the second inequality \(T(I+T^*T)^{-1}T^*\) is a positive contraction and \(\tau(I-X)=d\).
On the other hand
\[
     \delta(S)=\min_V\{\|I-V\|_2^2+\|S V\|_2^2\}
             \le\|I-Y\|_2^2+\|S Y\|_2^2=d .                        \tag{3}
\]
The minimum over bounded operators of the product algebra follows by completing the square at \(V=(I+S^*S)^{-1}\).
The last equality uses \(E(S^*S)=Y^{-1}-I\).
Both inequalities persist for \(T\in L^2\) by bounded truncation and the bounded continuous test in \(\delta\), keeping \(X,Y\) fixed.
In (3) one only needs the upper bound by the test \(Y\) in the limit.
This proves part 1.

### A fourth moment lower bound

For the bounded and classical fourth moment cases below, the Hilbert pairing of
\(S(I+S^*S)^{-1/2}\) with \(S Y(I+S^*S)^{1/2}\) equals \(\phi(Y S^*S)=d\).
Thus
\[
             d^2\le\delta(S)\big(\tau(Y-Y^2)+\phi((W^*W)^2)\big).
                                                                    \tag{4}
\]
Indeed the second squared norm expands as
\(\phi(Y S^*S Y)+\phi(Y S^*S Y S^*S)\), giving the two terms by (2).
For bounded inputs this is just cyclicity.
In the classical case of finite fourth moments all products in these identities can also be evaluated on fibers by [C876](Yin_C_A0876_v1.md#bounded-tests-and-arbitrary-orthonormal-systems), with trace integrals bounded by a constant times \(1+(\sum_i|\xi_i|)^4\).
The Hilbert inequality then follows by integration or by truncating on the sets where the scalar entries are bounded.

Write \(b_i=X^{1/2}a_i Y^{1/2}\), so \(\sum_i b_i^*b_i=R\), \(\sum_i b_i b_i^*=L\).
In the classical case let \(m_i=\sigma(|\xi_i|^4)\), \(\rho_i=\sigma(\xi_i^2)\).
Expanding the fourth moment gives
\[
 \begin{split}
       \phi((W^*W)^2)
         &=\tau(R^2)+\tau(L^2)
           +\sum_{i\ne j}\overline{\rho_i}\rho_j
                                 \tau(b_i^* b_j b_i^* b_j)\\
         &\hspace{12mm}+\sum_i(m_i-2)\tau((b_i^*b_i)^2).
 \end{split}
\]
A singleton index vanishes by centering and independence.
The two noncrossing pairings count the equal-index term twice, accounting for the subtraction.
The absolute value of each trace in the off-diagonal sum is at most \(\tau(b_i^*b_j b_j^* b_i)\) by Hilbert Cauchy–Schwarz.
These bounds over \(i\ne j\) sum to \(\tau(L^2)-\sum_i\tau((b_i^*b_i)^2)\).
Since \(|\rho_i|\le1\), we have
\[
           \phi((W^*W)^2)\le\tau(R^2)+k\tau(L^2),\qquad
           k=\max(2,m-1).
\]
If all \(\rho_i=0\) one may take \(k=\max(1,m-1)\).
The numerical Gaussian moments here are three in the real case by one-variable integration by parts and two in the complex case by summing two independent real squares divided by two.
For free Haar unitaries the expectation of the word \(\xi_i^*\xi_j\xi_k^*\xi_l\) vanishes unless it reduces to the identity.
This follows directly by freeness of the centered nonzero powers after reduction.
The two noncrossing matches then count the all-equal case twice, so the fourth moment is \(\tau(R^2)+\tau(L^2)-\sum_i\tau((b_i^*b_i)^2)\).
Thus \(k=1\) works.

Since \(R=I-Y\), \(\tau(Y-Y^2)+\tau(R^2)=d\), and \(\tau(L^2)\le d\).
By (4) and \(\delta(S)\le\delta(T)\) by contraction, we get \(\delta(T)\ge d/(1+k)\) when \(d>0\), with the zero case automatic.

### Truncation and integral consequences

Truncating each \(a_i\) in modulus and taking limits in measure proves the pointwise results for affiliated inputs, including equality of the free defects.
We use continuity of finite sums and products in measure and [the sequential spectral law comparison](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) with a bounded continuous integrand.
The rank is the increasing limit of the defect as \(t\to\infty\).
Integration against \(dt/t\) from zero to \(u\) gives the regularized logarithm.
Integration on the whole ray against \(t^{-p/2}dt/t\) gives
\[
               \phi|D|^p\int_0^\infty \frac{v^{-p/2}}{1+v}\,dv
\]
by substitution at each positive singular value and Tonelli's theorem.
The scalar factor is finite and positive for \(0<p<2\).
This proves part 3.
For the failure of uniform lower bounds take \(a_1\) a fixed nonzero scalar and \(\xi_1\) the indicator of an event of probability \(\epsilon\) divided by \(\sqrt\epsilon\).
Its defect at fixed scale is at most \(\epsilon\), while \(d>0\) by the positive free second moment.

## Current assessment

[Selected decision](#decision-reviewed-pointwise-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:17 |
| status | open |
| reason | Check the pointwise bounds with no dependence on list length and the moment consequences including infinite values. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Free circular reference, arbitrary orthonormal upper estimate, independent finite fourth moments and free Haar lower estimates, ranks, logarithms and positive powers. |
| argument | [Argument](#argument) | Two free conditional second moments, a least squares test, Hilbert Cauchy–Schwarz and fourth moments, followed by singular truncation and integration. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Two resolvents and conditional equations for bounded free sums. |
| dependency | [C876](Yin_C_A0876_v1.md#bounded-tests-and-arbitrary-orthonormal-systems) | Tensor Hilbert pairing and integration of classical scalar fibers. |
| dependency | [C875](Yin_C_A0875_v1.md#truncation-and-weights) | Contraction of singular tails. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Sequential spectral convergence in measure. |

### Decision reviewed-pointwise-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:21 |
| status | proved |
| reason | Scaling one side by the free conditional resolvent yields a least squares test. The opposite resolvent identifies the fourth moment contribution in the Hilbert lower bound. Truncation then passes both constants to affiliated entries. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Free circular reference, arbitrary orthonormal upper estimate, independent finite fourth moments and free Haar lower estimates, ranks, logarithms and positive powers. |
| argument | [Argument](#argument) | Two free conditional second moments, a least squares test, Hilbert Cauchy–Schwarz and fourth moments, followed by singular truncation and integration. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Two resolvents and conditional equations for bounded free sums. |
| dependency | [C876](Yin_C_A0876_v1.md#bounded-tests-and-arbitrary-orthonormal-systems) | Tensor Hilbert pairing and integration of classical scalar fibers. |
| dependency | [C875](Yin_C_A0875_v1.md#truncation-and-weights) | Contraction of singular tails. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Sequential spectral convergence in measure. |
| review | [R835](../audits/reviews/Yin_R_A0835_v1.md#finding) | Independent check of the pointwise upper and lower inequalities, constants for each system, all integral consequences and the limitation for general orthonormal systems. |
