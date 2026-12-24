---
author: Yin
---
# From integral directions of approach to successive scalar tests

For a function with logarithmic potentials in separate variables, suppose every simultaneous approach to a grid of centers at integral exponential rates gives a nonnegative remainder after the linear loss is removed.
Then the same is true when singularities are removed one coordinate at a time.
The resulting comparison for independent variables adds the costs in each coordinate.

I obtained the argument on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It allows one compression to a square corner before testing all coordinates, including when a whole scalar slice vanishes.

## Statement

Let \(F:\mathbb C^b\to[-\infty,\infty)\) be Borel and bounded above on compact sets.
For each coordinate \(i\) suppose every slice with the other variables fixed belongs to the class of [C1519 (1)](Yin_C_A1519_v1.md#statement) with mass bound \(D_i\), including the possibility of an identically minus infinite slice.
Let \(\mu_i\) be compactly supported planar probabilities satisfying [C1519 (3)](Yin_C_A1519_v1.md#statement) with finite nonempty sets \(S_i\), positive weights of sum one and costs \(c_i\ge0\).
For \(a\in\prod_i S_i\), \(s\in[0,\infty)^b\), use the product Haar probability to define
\[
             f_a(s)=\int_{\mathbb T^b}
                  F(a_1+e^{-s_1}u_1,\ldots,a_b+e^{-s_b}u_b)\,du .
\]
Assume all \(f_a(0)\) are finite and nonnegative.
For each nonzero \(v\in\mathbb Z_{\ge0}^b\) assume
\[
  p_a(v)=-\lim_{t\to\infty} f_a(tv)/t
      \ \text{exists and is finite},\qquad
  f_a(tv)\ge-tp_a(v)\qquad(t\ge0).                                   \tag{1}
\]
Then
\[
                     \int F\,d(\mu_1\otimes\cdots\otimes\mu_b)
                                \ge-\sum_i D_i c_i .                  \tag{2}
\]
The bound does not require that \(F\) have a finite value at any grid point.

## Argument

### Rates and means

Write \(m_u\) for the circular mean in one coordinate.
By [C1519 (5)](Yin_C_A1519_v1.md#circular-means), for each finite slice constant and mass bound \(D\),
\[
 \begin{split}
  u(y)&\le m_u(a,1)+D\log(1+|y-a|),\\
  |m_u(a,1)-m_u(b,1)|&\le D\log(1+|a-b|).
 \end{split}                                                         \tag{3}
\]
Indeed \(|y-z|\le (1+|y-a|)\max(1,|a-z|)\), and comparing the two maxima in the circle formula gives the second line.
The one-sided inequalities also hold for identically minus infinite slices.
All means here can be taken successively by the compact upper bounds.
Changing one logarithmic radius by \(t\) changes the mean by at most \(D|t|\), again in both one-sided inequalities.
Consequently \(f_a\) is finite everywhere and Lipschitz with bound \(\sum_i D_i|s_i-t_i|\) on its differences.

Extend (1) to all nonnegative real vectors by homogeneity first on rational vectors and then by this uniform Lipschitz bound for the slopes.
More explicitly, \(v\mapsto-f_a(tv)/t\) have a common Lipschitz bound for \(t>0\), so convergence on rational vectors implies convergence at every vector.
We obtain a positively homogeneous function \(p_a\), with \(p_a(0)=0\), and
\[
                               f_a(s)\ge-p_a(s)
                          \quad(s\in[0,\infty)^b).                    \tag{4}
\]

### Removing the first coordinate

Use induction on \(b\), with the case of no coordinates being a nonnegative constant.
Fix \(a_1\) and denote the remaining centers by \(a'\).
Put \(q=p_a(1,0,\ldots,0)\), independent of \(a'\) by (3), which bounds the change of the other unit-circle means by a constant independent of the first radius.
For \(y\in\mathbb C^{b-1}\) define
\[
     G_{a_1}(y)=\lim_{t\to\infty}
       \left[\int_{\mathbb T} F(a_1+e^{-t}u,y)\,du+qt\right].          \tag{5}
\]
This is a decreasing limit.
In fact the integral is bounded above by \(f_a(t,0)+\sum_{j>1}D_j\log(1+|y_j-a_j|)\), by successive use of (3).
Thus for every slice not identically minus infinite its mass at \(a_1\) is at least \(q\), by division by \(-t\) and the limiting slope of C1519.
Removing only \(qt\) of the loss leaves the means nonincreasing by that circle formula.
This also holds for the identically minus infinite slice.

The function in (5) is Borel and bounded above on compacts by the bound at \(t=0\).
Its remaining coordinate slices belong to the same classes by averaging, adding a finite constant and passing to a decreasing limit in C1519.
For the remaining product means, monotone convergence with a common upper bound gives
\[
       g_{a'}(s')=\inf_{t\ge0}\big(f_a(t,s')+qt\big)
           \ \ge -p'_{a'}(s'),\qquad
       p'_{a'}(s')=\sup_{t\ge0}\big(p_a(t,s')-qt\big).                \tag{6}
\]
Here (4) gives the inequality.
The last supremum is finite by \(p_a(t,0)=qt\) and the Lipschitz bound, and it is positively homogeneous.
Thus \(g_{a'}\) is finite and \(g_{a'}(0)\ge0\).
For any fixed \(t\ge0\),
\[
       \limsup_{R\to\infty} g_{a'}(Rv')/R
                       \le -p_a(t,v')+qt
\]
by testing \(Rt\) in (6).
Taking the infimum over \(t\) gives the matching upper bound to the lower bound in (6).
Hence \(p'_{a'}\) gives the actual slopes of the new means, and (1) is preserved.

### Integrating the reduced limits

By induction applied separately at each \(a_1\) we have
\[
           \int G_{a_1}(y)\,d\mu'(y)\ge-\sum_{j>1}D_j c_j ,
           \qquad \mu'=\bigotimes_{j>1}\mu_j .
\]
This is finite by compact support and the upper bounds.
The function \(u(z)=\int F(z,y)\,d\mu'(y)\) belongs to the first coordinate class by C1519.
By monotone convergence in (5), using compact support once again,
\[
           \lim_{t\to\infty}\big(m_u(a_1,e^{-t})+qt\big)
                               =\int G_{a_1}\,d\mu' .
\]
In particular \(u\) is not identically minus infinite.
The finite limit forces the mass of its representing measure at \(a_1\) to equal \(q\), and identifies the limit with the reduced value \(l_{a_1}(u)\).
The same reasoning works at every first-coordinate test point, using its own \(q\).
Applying [C1519 (4)](Yin_C_A1519_v1.md#statement) to \(u,\mu_1\) now gives (2).

## Current assessment

[Selected decision](#decision-reviewed-successive-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:41 |
| status | open |
| reason | The coordinatewise closure, new slope computation and integrated point masses await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Product integration from simultaneous directional bounds, including vanishing slices and additive costs. |
| argument | [Argument](#argument) | Remove the first coordinate in a decreasing limit, identify all the new directional slopes by partial optimization and integrate by induction. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-initial) | Closure of the potential classes, circle means, slopes and weighted integration. |

### Decision reviewed-successive-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:43 |
| status | proved |
| reason | I accept the proof with the scalar closure assertions verified separately. The supremum formula gives the actual slopes after reducing a coordinate, and integration recovers the required mass at each center. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Product integration from simultaneous directional bounds, including vanishing slices and additive costs. |
| argument | [Argument](#argument) | Remove the first coordinate in a decreasing limit, identify all the new directional slopes by partial optimization and integrate by induction. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Closure of the potential classes, circle means, slopes and weighted integration. |
| review | [R1479](../audits/reviews/Yin_R_A1479_v1.md#finding) | Independent review of the directional limit, exceptional slices, induction, actual slopes and integrated reduced values. |
