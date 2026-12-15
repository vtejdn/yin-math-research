---
author: Yin
---

# Frozen polynomial families at all positive singular thresholds

<a id="statement"></a>
## A simultaneous count with a relative error

Use the [frozen constraint setting](Yin_C_F0409_v1.md#statement) on \(n\) sites for
\(M=1+\sum_j B_j\otimes W_j\), including the assumptions (L-off), (D-trunc), compact irreducible tuples excluding the zero tuple, and the option of independent prior specifications.
One can also use \(M^{\mathsf T}\) or \(M^*\).
Fix \(A,C>0\), a nonnegative integer \(p\) and \(\kappa,\delta>0\).
Use a prescribed list of at most \(e^{An}\) frozen row sets \(I\), allowing repetitions.
For each entry allow a polynomial family of complex matrices
\[
                     D(x):\mathbb C^{qn}\to\mathbb C^m,
                       \qquad x\in\mathbb R^p ,
\]
of degree at most \(e^{An}\), with any finite output dimension.
The coefficients and a set of input sites \(F\) are measurable in all diagonals, the edges meeting \(I\), and the independent prior data.
Require \(D(x)\) to vanish on columns of \(F\) identically.
The empty set is allowed.
No bounds on the coefficients or on the parameters are assumed.

There is \(\gamma>0\) such that for every fixed \(L<\infty\), with probability tending to one the following holds simultaneously for every entry of the list.
Suppose \(u\in\mathbb C^{qn}\) satisfies
\[
    \|Mu\|\le\gamma,\qquad
      \|\pi_{F^c}u\|\le e^{Cn},\qquad
       \kappa 1_q\preceq\sum_{i\in E}u_i u_i^*\preceq 1_q,\qquad
                        \max_{i\in E}\|u_i\|\le L/\sqrt n
\]
for some \(E\subset I^c\).
Here \(\pi\) denotes coordinate restriction.
Then for all \(x\in\mathbb R^p,\ r>0\),
\[
          \|D(x)u\|\le\gamma r
            \quad\Longrightarrow\quad
              \#\{s_i(D(x))\ge r\}<q|I|+\delta n .                    \tag{1}
\]
In particular the count works even when \(r\) is smaller than every fixed exponential scale.
Neither the values of \(u\) on \(F\) nor the choice of the parameters and threshold need to be known in the frozen data.

<a id="signs"></a>
## A finite estimate for polynomial signs

For real nonzero polynomials \(f_1,\ldots,f_l\) on \(\mathbb R^a\), the number of strict sign patterns, ignoring points with a zero value, is at most
\[
                          (2+2\textstyle\sum_i\deg f_i)^a .             \tag{2}
\]
For attribution, this bound for \(a\ge1\) also follows from [Milnor, Theorem 3, p. 279](../literature/pdf/Mil64.pdf#page=5), with [the Čech cohomology convention on p. 275](../literature/pdf/Mil64.pdf#page=1).
Indeed take one point per strict pattern and choose \(c>0\) below all their squared product values.
In the set \(\prod_i f_i^2-c\ge0\) the patterns are disjoint relatively open and closed pieces, giving at least that many independent degree-zero classes.
For \(D=2\sum_i\deg f_i\) the theorem bounds the sum of ranks by \((2+D)(1+D)^{a-1}/2\), which suffices.
The constant case is immediate.
The reference identifies an established bound.
We give a direct proof here independent of the cohomology estimate.
Take one point from each realized pattern and a radius \(R\) containing those finitely many points in the open ball.
The polynomial
\[
                       H(x)=(R^2-\|x\|^2)\prod_i f_i(x)^2
\]
is strictly positive at the selected points and vanishes on each boundary of the open sign regions inside the ball, including their boundary on the sphere.
Write \(d=2+2\sum_i\deg f_i\).
Perturb \(H\) by \(\epsilon\sum_{j=1}^a x_j^{d+1}\) with \(\epsilon>0\) small enough that the perturbation is uniformly less in absolute value on the closed ball than one third of the least selected value.
On the closure of each region a maximum of the perturbed polynomial occurs at an interior point.
Thus the gradient of this polynomial has at least as many distinct real zeros as there are patterns.

The gradient equations express each \(x_j^d\) as a polynomial of total degree at most \(d-1\).
By induction on total degree all polynomials restricted to the common zeros are spanned by the at most \(d^a\) monomials with all exponents below \(d\).
On any finite subset of the zeros polynomials give all functions by interpolation, for example using one linear projection separating the points.
This proves (2).

<a id="filter"></a>
## Discretizing a bounded function of the singular values

For a list entry use
\[
       T(x,r)=(D(x)^*D(x)+r^2 1)^{-1} D(x)^*D(x),\qquad r>0 .
\]
This is a positive contraction, zero on the columns of \(F\).
Its real and imaginary parts entrywise are rational functions of \(p+1\) real variables with common positive denominator and degrees at most \(2qn(1+e^{An})\) by the adjugate.
It has eigenvalues \(s^2/(s^2+r^2)\) for the singular values padded by zeros, so
\[
               \|T(x,r)u\|\le\|D(x)u\|/(2r),\qquad
                  \#\{s_i(T(x,r))\ge1/2\}=\#\{s_i(D(x))\ge r\}.        \tag{3}
\]

Use entry grids on \([-2,2]\) of mesh at most \(e^{-(C+2)n}\) and cardinality at most \(10e^{(C+2)n}\).
Compare all the real coordinates of \(T(x,r)\) to the grid levels by clearing the positive denominator, omitting identically zero differences.
The number of nonzero comparison polynomials and their degrees are bounded by \(e^{O(n)}\) independently of the output dimension and coefficient norms.
Thus by (2) the number of strict sign patterns is at most \(e^{O(n)}\), since \(p\) is fixed.
For each realized strict pattern on \(r>0\) retain a rational point of that open set.
These choices can be made by enumerating rational points and taking the first for each new pattern, using zeros as padding matrices up to the deterministic list bound.
The identically zero tests are recognized by their coefficients.
These are measurable choices using only the frozen data.

The closures of the associated grid boxes cover the image of \(T\).
Indeed the nonzero polynomials are simultaneously nonvanishing on a dense open set, and \(T\) is continuous on \(r>0\).
An identically zero test represents a constant coordinate and causes no error.
Thus every \(T\) has a retained matrix \(T_0\) with
\[
           \|T-T_0\|\le 2qn e^{-(C+2)n},\qquad
                              (T-T_0)_{:,F}=0.                          \tag{4}
\]
The total expanded list still has length \(e^{A'n}\) or less for a fixed \(A'\).

Apply [the fixed-matrix singular count](Yin_C_F0409_v1.md#statement), equation (3) there, to this expanded list at threshold \(1/3\), obtaining a constant \(\gamma_0>0\).
Take \(\gamma=\gamma_0/10\).
For the hypotheses of (1), (3)–(4) give
\[
                \|T_0u\|\le\gamma/2+2qn e^{-2n}\le\gamma_0/6
\]
for all large \(n\).
The count for \(T_0\) at \(1/3\) therefore applies.
By (4) it dominates the count for \(T\) at \(1/2\), proving (1) by (3).

## Current assessment

[Selected decision](#decision-filter-reviewed)

## Assessment history

### Decision filter-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:51 |
| status | open |
| reason | The bounded filter records the whole singular count at a fixed output threshold. The polynomial sign bound permits an exponential list independently of the smallest scale. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform count](#statement) | Polynomial families, unbounded erased inputs and arbitrary positive thresholds. |
| argument | [Sign patterns](#signs) | Full proof starting with the degree bound. |
| support | [Filter](#filter) | Measurable grid representatives and uniform transfer. |
| dependency | [Frozen constraints](Yin_C_F0409_v1.md#statement) | Input model, allowable data and the singular count for each entry of an exponential list. |
| support | [Milnor, Theorem 3](../literature/pdf/Mil64.pdf#page=5) | Attribution for (2) by one polynomial inequality, proved independently here. |
| support | [Milnor, convention](../literature/pdf/Mil64.pdf#page=1) | Cohomology and coefficients in the attribution. |

### Decision filter-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:00 |
| status | proved |
| reason | The sign count and bounded rational filter control a deterministic exponential list, regardless of the parameter sizes. Independent inspection verifies the relative implication and the attribution to Milnor's inequality for the sign bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform count](#statement) | Polynomial families, unbounded erased inputs and arbitrary positive thresholds. |
| argument | [Sign patterns](#signs) | Full proof starting with the degree bound. |
| support | [Filter](#filter) | Measurable grid representatives and uniform transfer. |
| dependency | [Frozen constraints](Yin_C_F0409_v1.md#statement) | Input model, allowable data and the singular count for each entry of an exponential list. |
| support | [Milnor, Theorem 3](../literature/pdf/Mil64.pdf#page=5) | Attribution for (2) by one polynomial inequality, proved independently here. |
| support | [Milnor, convention](../literature/pdf/Mil64.pdf#page=1) | Cohomology and coefficients in the attribution. |
| review | [Independent review](../audits/reviews/Yin_R_F0413_v2.md#finding) | All parameters, measurable discretization, unrestricted erased inputs and the source locator for the independently proved count. |
