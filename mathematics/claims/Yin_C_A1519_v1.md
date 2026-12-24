---
author: Yin
---
# Integrating a logarithmic potential after removing a point mass

For the substitution of independent tensor variables it is useful to take limits at several scalar points in order.
We give elementary closure and integration rules for logarithmic potentials that make this possible.
In particular one can average over an arbitrary compactly supported probability and take a decreasing limit without assuming bounds on the lower logarithmic tails.

I developed these rules on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) to use the finite scalar tests of [C1516](Yin_C_A1516_v1.md#statement) for several variables at once.

## Statement

For \(D\ge0\), use functions \(u\) on \(\mathbb C\) of the form
\[
  u(z)=C+\int k(z,b)\,d\gamma(b),\qquad
  k(z,b)=\log|z-b|-\log^+|b|,\qquad
                 C\in\mathbb R,\quad \gamma(\mathbb C)\le D,         \tag{1}
\]
where \(\gamma\) is a positive Borel measure, \(\log^+0=0\) and \(\log0=-\infty\).
Include also the function identically \(-\infty\).
Use \(m_u(a,r)\) for the circular mean of \(u\) on \(|z-a|=r>0\).

* This class is closed under decreasing pointwise limits and averages of jointly Borel families with a common upper bound on each compact set over a probability space.
* For (1) with finite \(C\), \(m_u(0,1)=C\).
  The function \(s\mapsto m_u(a,e^{-s})\) is convex, nonincreasing and \(D\)-Lipschitz, with limiting slope \(-q_a=-\gamma(\{a\})\) at positive infinity.
  In particular
  \[
                 l_a(u)=\lim_{s\to\infty}
                      \big(m_u(a,e^{-s})+q_as\big)                   \tag{2}
  \]
  exists as a decreasing limit, possibly equal to \(-\infty\).
* Let \(\mu\) be compactly supported probability on \(\mathbb C\).
  Suppose that for a nonempty finite set \(S\), positive weights of sum one and \(c\ge0\),
  \[
        \int\log|z-b|\,d\mu(z)\ge
                \sum_{a\in S}\theta_a\log^\#|b-a|-c
                              \quad(b\in\mathbb C),                 \tag{3}
  \]
  with \(\log^\#0=0\) and the ordinary logarithm elsewhere.
  Then every \(u\) as in (1) with finite \(C\) satisfies
  \[
                      \int u\,d\mu\ge
                          \sum_{a\in S}\theta_a l_a(u)-Dc .           \tag{4}
  \]

## Argument

### Circular means

On \(|z|\le R\) the kernel is bounded above by \(\log(1+R)\).
For \(|b|>2R+2\) it is bounded below by \(-\log2\), and on the remaining \(b\) the negative part is locally integrable in \(z\) with a uniform integral bound.
The function in (1) is upper semicontinuous by reverse Fatou and locally integrable.
By the circle identity for the scalar logarithm,
\[
      m_u(a,r)=C+\int
            \left(\log\max(r,|a-b|)-\log^+|b|\right)d\gamma(b).       \tag{5}
\]
For example the circle identity follows by integrating the real part of the power series for \(\log(1-z)\) inside the unit disk, factoring out the larger modulus, and at equality integrating \(\log|1-e^{it}|\) using the doubling formula for the sine.
Indeed \(\int_0^\pi\log(\sin t)\,dt\) is finite by linear behavior at the endpoints and equals \(-\pi\log2\) by that formula and symmetry.
The integrand of (5) is bounded and continuous in \(b\) for each fixed \(a,r\), tending to zero at infinity.
In particular (5) at \(0,1\) gives \(C\).
At radius \(e^{-s}\) the integrand is a maximum of a line of slope \(-1\) and a constant, up to a constant subtraction.
Bounded convergence of the slopes gives the claimed limiting slope.
The mean decreases to \(u(a)\) as the radius decreases to zero.
Removing the atom's linear term gives
\[
        l_a(u)=C+
             \int\left(\log^\#|a-b|-\log^+|b|\right)d\gamma(b)       \tag{6}
\]
by monotone passage on the complement of the atom.
Integrating (3) after subtraction of \(\log^+|b|\) on both sides gives (4), since the common upper bounds allow Fubini with values down to \(-\infty\).

### Compactness and the closure assertions

For fixed \(a,r\), extend the integrand in (5) continuously to the one-point compactification of the plane by value zero at infinity.
It depends continuously in uniform norm on \((a,r)\) for \(r>0\), by the uniform decay at infinity on compact parameter sets.
From any sequence of representing measures one may select a weakly convergent subsequence on this compact metric space, by the mass bound.
Equivalently, take convergent integrals on a countable dense set of continuous functions and represent the resulting bounded positive functional by a measure.
Mass at infinity in the limit contributes zero to every mean and can be dropped.

For a decreasing sequence, an identically minus infinite term settles the question.
Otherwise the constants \(C\) decrease by (5).
If they tend to \(-\infty\), the common kernel bound on compact sets gives the same pointwise limit.
If they have a finite limit, select the weakly convergent subsequence above.
By (5) the means of the limiting representation are the limits of all the means, which are also the means of the decreasing pointwise limit by monotone convergence after subtraction from a common upper bound.
These means recover the pointwise limit on shrinking circles.
Indeed each approximant dominates its own central value in circular mean, so the limiting means dominate the limiting value.
The reverse upper limit follows from upper semicontinuity of the decreasing limit.
This proves closure under decreasing limits.

For a jointly Borel family \(u_y\), its constants \(C_y=m_{u_y}(0,1)\) are measurable and bounded above, allowing \(-\infty\) for the exceptional function.
If \(\int C_y=-\infty\), the average function is identically minus infinite by the kernel bound.
Otherwise discard the null set of identically minus infinite functions.
The means of the average \(v\) are the averages of the means by the common upper bounds.
These means depend continuously on \(a,r\) for \(r>0\) by the uniform continuity just noted and the bound \(D\).
Also \(v(a)=\lim_{r\downarrow0}m_v(a,r)\) by monotone convergence under the averaging integral.

To avoid choosing a measurable field of representing measures, enumerate a countable dense set of pairs \((a,r)\), \(r>0\), including \((0,1)\).
Approximate the first \(n\) averaged means simultaneously within \(1/n\) by a finite convex combination of the corresponding vectors of means of the \(u_y\).
This is possible since the integral of a finite-dimensional integrable vector lies in the closed convex hull of its values, by separation.
Each finite convex combination has form (1).
The constants tend to \(\int C_y\), and a weakly convergent subsequence of representing measures gives a representation with the means of \(v\) on the dense set.
Continuity gives all the means and the shrinking circles give all point values.
This proves the second closure assertion.

## Current assessment

[Selected decision](#decision-reviewed-reduced-potentials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:41 |
| status | open |
| reason | The handling of singularities, weak limits and jointly measurable averaging awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Closure of logarithmic potentials under averaging and monotone limits, with an integration inequality for reduced values at finitely many centers. |
| argument | [Argument](#argument) | Use bounded normalized circle kernels, subsequential limits of measures and reconstruction by shrinking circles. |
| support | [C1516](Yin_C_A1516_v1.md#decision-reviewed-weighted-centers) | Finite scalar tests motivating the normalized kernel and reduced values. |

### Decision reviewed-reduced-potentials

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:43 |
| status | proved |
| reason | I accept the proof. Normalization of the kernel at infinity gives compactness of the circle means. These means determine the pointwise limit and recover the same reduced value in the integration inequality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Closure of logarithmic potentials under averaging and monotone limits, with an integration inequality for reduced values at finitely many centers. |
| argument | [Argument](#argument) | Use bounded normalized circle kernels, subsequential limits of measures and reconstruction by shrinking circles. |
| support | [C1516](Yin_C_A1516_v1.md#decision-reviewed-weighted-centers) | Finite scalar tests motivating the normalized kernel and reduced values. |
| review | [R1478](../audits/reviews/Yin_R_A1478_v1.md#finding) | Independent review of the normalized potentials, two closure assertions, circle slopes and weighted bound. |
