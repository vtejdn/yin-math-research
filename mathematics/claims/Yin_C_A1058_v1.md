---
author: Yin
---

# A product formula when only one logarithm is finite somewhere

## Statement

Let \(A,B\) be homogeneous square matrix polynomials of size \(m\) and grades \(a,b\) over a finite von Neumann algebra with a faithful normal tracial state.
Assume each attains rank \(m\) somewhere on the projective line, with summed matrix trace \({\rm t}\).
Use [C853](Yin_C_A0853_v1.md#two-measures-on-the-projective-line) for the projective measures \(\rho_{X,\epsilon}\) and the atomic measure \(\alpha_X\) of the orders from truncated multiplication.
Give both products grade \(a+b\).
Then
\[
                        \alpha_{AB}=\alpha_{BA}=\alpha_A+\alpha_B .
\]
Assume in addition that \({\rm t}\log|A|\) is finite at a single point in a local frame, counting zeros as minus infinity.
Let \(\rho_A\) be its projective limit.
Then as \(\epsilon\downarrow0\),
\[
          \rho_{AB,\epsilon}-\rho_{B,\epsilon}
                  \ \longrightarrow\ \rho_A,\qquad
          \rho_{BA,\epsilon}-\rho_{B,\epsilon}
                  \ \longrightarrow\ \rho_A                         \tag{1}
\]
weakly on the sphere.
In particular the limit sets of positive residual measures \(\rho-\alpha_X\) for both products are exactly that for \(B\) translated by \(\rho_A-\alpha_A\), along the same sequences.
This applies even when the logarithm of \(B\) is identically minus infinity.
We do not assume convergence for \(B\).

## Argument

In either chart each matrix has full rank almost everywhere by [C852](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve), using the overlap to pass between charts.
So do the products by the rank inequality.
All four polynomials are full in the natural scalar extension of the tracial rank to the rational function field.
Indeed evaluation at any full point bounds the generic rank from below by [C1046](Yin_C_A1046_v1.md#statement) after translation to zero, using its Laurent extension and restriction to rational functions.
Equivalently the greatest rank over the purely transcendental extension is invariant under translation and the Laurent rank restricts to it by natural extension in towers as in [C1052](Yin_C_A1052_v1.md#argument).
At a finite point of either chart the positive order in [C1052](Yin_C_A1052_v1.md#local-orders) is exactly the limiting nullity of the truncated multiplication matrices, since the residue degree is one.
These nullities increase by embedding into the next level by the local variable.
They give the atoms in C853 since the generic nullity is zero.
Thus the local product rule there for full matrices in C1052 gives the asserted equality, using the reversed chart at infinity.

On a compact disk of either chart use
\[
                  f_\epsilon(X)=\tfrac12{\rm t}\log(X^*X+\epsilon^2 I).
\]
We prove
\[
        f_\epsilon(AB)-f_\epsilon(B)
                       \longrightarrow {\rm t}\log|A|
                         \quad\text{in local } L^1 .                \tag{2}
\]
The right hand side is locally integrable by [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means), again passing through the overlap.
First assume \(\|A\|\le1\) on the disk.
At each point put \(D=I-A^*A,\ H=B^*B+\epsilon^2 I,\ Q=B H^{-1/2}\).
Then twice the difference in (2) is
\[
       {\rm t}\log(I-Q^*D Q)
            ={\rm t}\log(I-D^{1/2} Q Q^* D^{1/2}).                 \tag{3}
\]
Indeed \(H-tB^*D B\) and \(I-t Q^*D Q\) are related by congruence with \(H^{1/2}\) and are positive invertible for \(0\le t\le1\).
Their trace logarithms have the same derivative by the inverse rule for the trace logarithm and cyclicity, as in [C853](Yin_C_A0853_v1.md#a-positive-measure-including-infinity).
Integrate from zero to one.
The equality in (3) follows by the equal traces of powers of the two subtracted terms and their norms strictly below one.

At every point of full rank for \(B\), \(QQ^*=BB^*(BB^*+\epsilon^2 I)^{-1}\) increases strongly to \(I\) since the final support is full.
Thus the last positive argument in (3) decreases strongly to \(A^*A\).
Its trace logarithm is between \({\rm t}\log(A^*A)\) and zero and tends to the lower endpoint.
For detail, trace monotonicity on positive invertibles follows by differentiation along a positive increment.
Add \(\eta I\) to compare also at singular endpoints and let \(\eta\downarrow0\) by scalar spectral integration.
For convergence from above first bound by the trace logarithm with \(\eta I\) added, which converges at fixed \(\eta>0\) by uniform polynomial approximation and strong convergence on the trace Hilbert space.
Then let \(\eta\downarrow0\).
The integrable lower bound now gives (2) by dominated convergence.

For arbitrary \(A\), choose \(c\ge1\) bounding its norm on the disk.
Apply the contraction calculation to \(A/c\) at scale \(\epsilon/c\), using
\(f_\epsilon(AB)=m\log c+f_{\epsilon/c}((A/c)B)\).
The extra difference \(f_{\epsilon/c}(B)-f_\epsilon(B)\) is bounded in absolute value by \(m\log c\) and tends to zero almost everywhere by spectral integration at points of zero kernel, regardless of integrability of \(\log|B|\).
This proves (2).
For \(BA\) apply the pointwise argument to \(A^*,B^*\) in that order using equality of the singular laws of a square matrix and its adjoint.
No holomorphic dependence is needed for this estimate.

Take distributional Laplacians divided by \(2\pi\) in (2).
By C853 the constant scales have the same distributional limits as the projective regularizations, with differences tending to zero on compactly supported tests in a chart.
The right side gives \(\rho_A\).
These chart identities imply (1) by a partition of unity and uniform bounds on total variation from the fixed masses in C853.
Subtracting the already additive atomic measures proves the residual formula, with positivity for every subsequential limit by C853.

## Current assessment

[Selected decision](#decision-reviewed-relative-product)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T23:07 |
| status | open |
| reason | Check the two uses of local charts and the domination estimate when the second logarithm is nowhere finite. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Additive algebraic orders and the same-sequence weak difference of projective measures for a product in either order with one determinant-class value. |
| argument | [Argument](#argument) | Full generic rank, the local order formula, a relative trace logarithm, dominated convergence and passage to the projective measures. |
| dependency | [C852](Yin_C_A0852_v1.md#statement) | Generic full rank and local integrability from a finite value. |
| dependency | [C853](Yin_C_A0853_v1.md#statement) | Projective measures, residual positivity, constant scales, trace derivatives and compactness. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Laurent rank and the evaluation lower bound. |
| dependency | [C1052](Yin_C_A1052_v1.md#statement) | Natural rank in the rational function field and the additive local order. |

### Decision reviewed-relative-product

| Field | Value |
| --- | --- |
| date | 2026-12-20T23:10 |
| status | proved |
| reason | The relative regularized logarithm has an integrable bound supplied by just one factor. The same sequence therefore gives the comparison in either order, even if the second logarithm is nowhere finite. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Additive algebraic orders and the same-sequence weak difference of projective measures for a product in either order with one determinant-class value. |
| argument | [Argument](#argument) | Full generic rank, the local order formula, a relative trace logarithm, dominated convergence and passage to the projective measures. |
| dependency | [C852](Yin_C_A0852_v1.md#statement) | Generic full rank and local integrability from a finite value. |
| dependency | [C853](Yin_C_A0853_v1.md#statement) | Projective measures, residual positivity, constant scales, trace derivatives and compactness. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Laurent rank and the evaluation lower bound. |
| dependency | [C1052](Yin_C_A1052_v1.md#statement) | Natural rank in the rational function field and the additive local order. |
| review | [R1017](../audits/reviews/Yin_R_A1017_v1.md#finding) | Full statement and argument, generic and pointwise orders in both charts, common scales and both directions along every subsequence. |
