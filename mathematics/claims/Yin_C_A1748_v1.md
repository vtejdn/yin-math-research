---
author: Yin
---

# Exact tensor costs and the continuous Brown potential of free group rational matrices

For an arbitrary matrix rational expression in free group generators we can test the optimal constant in a determinant inequality against independent operator coefficients.
After exponentiation this constant is semialgebraic, even when the expression uses unbounded inverses.
The only obstruction to a finite constant comes from ordinary eigenvalues away from the test point.

I derived these consequences on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
They apply the [tensor comparison of C1513](Yin_C_A1513_v1.md#statement) and [C1744](Yin_C_A1744_v1.md#statement).
For an atom formula over algebraic coefficients under an integral determinant hypothesis see [C347 v7](Yin_C_A0347_v7.md#statement).

## Statement

Take a defined \(k\)-square matrix expression \(X\) over a complex free group algebra as in [C1744](Yin_C_A1744_v1.md#statement), \(k\ge1\).
Let \(\mathrm t\) be the summed regular trace, \(\Delta\) the full determinant for this trace and \(\nu\) the trace of the kernel.
Use \(\mu_X\) for the Brown measure of mass \(k\).
Put
\[
           E=\{\lambda\in\mathbb C:\nu(X-\lambda I)>0\},\qquad
           m_\lambda=\nu((X-\lambda I)^k).
\]

1. The set \(E\) is finite and the atoms are exactly \(m_\lambda\delta_\lambda\) for \(\lambda\in E\), with positive integral multiplicities.
   Write \(\sigma\) for the remaining measure, of mass \(q=k-\sum_{\lambda\in E}m_\lambda\).
   The function
   \[
        V(z)=\int\log|z-u|\,d\sigma(u)
                              -\frac q2\log(1+|z|^2)
   \]
   extends to a finite Hölder continuous function in chordal distance on the sphere, with \(V(\infty)=0\).
   The exponential \(e^{V}\) is semialgebraic in spherical charts.
   In particular there are \(C,\alpha>0\) such that
   \[
                 \sigma(B_{\rm chord}(z,t))\le C t^\alpha
                    \qquad(z\in\mathbb C\cup\{\infty\},\ 0<t\le1),           \tag{1}
   \]
   with no mass assigned to infinity.
2. Normalize the trace on \(X\) by \(k\) for the tensor substitution of [C1513](Yin_C_A1513_v1.md#statement).
   The optimal multiplicative cost per degree and per unit of tested rank at \(w\in\mathbb C\) is
   \[
      K_w(X)=\exp(c_w(X))
           =1\vee\sup_{z\ne w}\frac{|z-w|}{\Delta(zI-X)^{1/k}} .            \tag{2}
   \]
   It is finite if and only if \(E\subseteq\{w\}\).
   In particular it is finite at every point for any nonconstant scalar element of the free division closure.
   Where finite it is effective semialgebraic in all scalar inputs and \(w\) over the rationals, and its infinite locus is also effectively semialgebraic.
   If some finite value exists, the minimum over \(w\) is attained and is effectively semialgebraic in the scalar inputs.
   In particular the finite costs for algebraic inputs and algebraic \(w\), and the finite optimal value over \(w\) for algebraic inputs, are real algebraic numbers.

Explicitly, for an independent finite von Neumann algebra with a tracial state as in C1513, a rectangular polynomial \(P\) of degree at most \(d\) with coefficients in its logarithmic ring, and \(h=\operatorname{rk}P(w)\), the bound in the finite case is
\[
                  J_{P(X)}(h)\ge
                     \log\Delta_+(P(w))-dh\log K_w(X).                   \tag{3}
\]
Here \(J\) integrates log singular values on the largest \(h\) units of mass, using product trace and the summed trace on the outer matrix indices.
If \(P(w)\) has maximal scalar rank and finite omitted-zero logarithm, (3) reaches the whole omitted-zero logarithm at \(X\).
Scalar affine tests alone already require the cost in (2).

## Argument

### Splitting off the primary parts

Over the realized [division ring in C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions), \(X\) acts on a right vector space of dimension \(k\) and scalar shifts are central.
For \(B=X-\lambda I\) the kernels of \(B^j\) stabilize by \(j=k\) since any equality persists.
Thus \(\ker B^k\) and \(\operatorname{im}B^k\) are disjoint, have complementary dimensions and are invariant under \(X\).
On the first summand \(X\) is \(\lambda I\) plus a nilpotent, on the second \(B\) is invertible.
Every other scalar shift is invertible on the first summand by a finite geometric sum.
Split off nonzero such summands until none remain.
At most \(k\) steps are possible.
The selected points give exactly \(E\), with dimensions \(m_\lambda\) by equality of division and regular ranks.

Let the remaining block be \(Y\) of size \(q\), with no scalar eigenvalue.
All basis changes, their inverses and block entries belong to the same division ring, hence are rational evaluations in the logarithmic ring by [C1744](Yin_C_A1744_v1.md#statement).
By [determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms),
\[
                  \Delta(zI-X)=\Delta(zI-Y)
                                \prod_{\lambda\in E}|z-\lambda|^{m_\lambda}. \tag{4}
\]
Indeed on a primary block use a basis adapted to the kernels of successive powers to triangularize the nilpotent.
At a nonzero shift from its eigenvalue the remaining unit triangular factor is a product of shears of determinant one, and at that eigenvalue both sides vanish.
Use determinant one for a block of size zero.

The first factor on the right is strictly positive at every \(z\) by C1744.
By the [Brown potential formula of Haagerup and Schultz](../audits/literature/HS07/Yin_U002.md#hs07-u002), the distributional Laplacian of the full logarithm divided by \(2\pi\) gives the Brown measure.
Thus (4) gives the stated atoms and \(\sigma=\mu_Y\).
Indeed the latter has no atom at any point since its potential is finite everywhere and has integrable positive logarithmic tail.

### Two charts

For finite \(z\)
\[
                     e^{V(z)}=\frac{\Delta(zI-Y)}{(1+|z|^2)^{q/2}} .
\]
In the chart \(v=1/z\) this equals
\[
                        \frac{\Delta(I-vY)}{(1+|v|^2)^{q/2}},
\]
which takes the value one at zero.
Both expressions are positive semialgebraic by C1744.
The two pencils have full rank throughout their charts, so their logarithms are Hölder on the closed disks of radius two by [C1745](Yin_C_A1745_v1.md#statement).
The two open disks cover the sphere.
On each closed disk chordal and Euclidean distance are comparable by the formula
\[
                        \chi(z,u)=\frac{|z-u|}
                                  {\sqrt{1+|z|^2}\sqrt{1+|u|^2}},
\]
unchanged by reciprocal coordinates.
This proves the global assertion by compactness, using the lesser exponent reduced to at most one.

To prove (1) near any center with chart coordinate of modulus at most one, a chordal ball of sufficiently small radius \(t\) is contained in the Euclidean disk of radius \(4t\) in the same chart.
Indeed on the complement of the radius two disk the chordal distance from the smaller disk is bounded away from zero and inside the larger disk \(\sqrt{2}\sqrt{5}<4\).
In the first chart use the potential \(\log\Delta(zI-Y)\).
In the other use \(\log\Delta(I-vY)=\int\log|1-vu|\,d\sigma(u)\), valid also at zero.
In either case the circular average at radius \(8t\) minus the center value bounds below \(\log 2\) times the mass inside radius \(4t\) in the chart.
This follows by the circular mean of the logarithm of the modulus of an affine function, with a zero at the appropriate chart coordinate of each mass point.
Indeed the mean of \(\log|a+b e^{i\theta}|\) is \(\log\max(|a|,|b|)\) when the moduli differ, by factoring out the larger and integrating the logarithmic power series.
For equal positive moduli take radial limits using the integrable logarithmic bound at the unique zero from \(|1-r e^{i\theta}|^2=(1-r)^2+4r\sin^2(\theta/2)\).
A constant for \(u=0\) in the second chart contributes zero.
Interchange is justified by integrability of the positive part on bounded chart disks and finiteness of the center value, since each circular mean dominates the corresponding center value.
The Hölder estimate bounds this difference by \(C_0 t^\alpha\) for small \(t\), and the total mass handles the rest.

### Finite and optimal costs

Since \(X\) belongs to the logarithmic ring, (2), (3) and optimality follow from [C1513](Yin_C_A1513_v1.md#statement), using the \(k\)-th root for the normalized trace.
If \(E\) contains a point different from \(w\), that point gives infinite cost in (2).
Otherwise (4) shows the ratio is locally bounded near \(w\), since the numerator vanishes to order one and the denominator has the factor \(|z-w|^{m_w/k}\) with \(m_w\le k\) and a positive continuous remaining factor.
Here \(m_w=0\) when \(w\notin E\).
The ratio tends to one at infinity by the reciprocal chart and (4).
It is continuous away from \(w\), proving finiteness.
In the scalar division ring case a nonscalar element has no scalar eigenvalue since every nonzero difference from a scalar is a unit.

If \(E\) is a singleton there is just one finite choice of \(w\).
If \(E\) is empty, the supremum can include \(z=w\) and defines a lower semicontinuous function of \(w\), being a supremum of continuous functions.
It tends to infinity as \(|w|\to\infty\) by using \(z=0\).
Thus the finite minimum is attained.
All domain, rank and determinant tests in (2) are effective by C1744, and conditions for a finite supremum and attained minimum use only ordered field quantifiers.
Apply [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) and the singleton argument of C1744 to obtain the final assertions.

## Current assessment

[Selected decision](#decision-reviewed-free-tensor-costs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:10 |
| status | open |
| reason | The spherical bound and the exact obstruction and optimality for the tensor tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Brown atom formula, residual potential and spherical mass bound, finite tensor costs and effective optimization. |
| argument | [Argument](#argument) | Primary decomposition, multiplicative determinant, potentials in both charts, circular means and the optimal comparison of C1513. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Division closure and its regular rank. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Logarithmic ring and effective determinant and rank tests. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Hölder continuity on both charts. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | The exact cost and its meaning for independent operator coefficients. |
| dependency | [HS07, multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Product rule on the logarithmic ring. |
| dependency | [HS07, Brown probability](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Logarithmic potential and distributional Laplacian for the unbounded expression. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination over the rationals. |

### Decision reviewed-free-tensor-costs

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:14 |
| status | proved |
| reason | I accept both results. R1708 verified the primary splitting, the chart at infinity and the sharp constant under the normalized trace on the tensor factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Brown atom formula, residual potential and spherical mass bound, finite tensor costs and effective optimization. |
| argument | [Argument](#argument) | Primary decomposition, multiplicative determinant, potentials in both charts, circular means and the optimal comparison of C1513. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Division closure and its regular rank. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Logarithmic ring and effective determinant and rank tests. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Hölder continuity on both charts. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | The exact cost and its meaning for independent operator coefficients. |
| dependency | [HS07, multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Product rule on the logarithmic ring. |
| dependency | [HS07, Brown probability](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Logarithmic potential and distributional Laplacian for the unbounded expression. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination over the rationals. |
| review | [R1708](../audits/reviews/Yin_R_A1708_v1.md#finding) | Independent inspection of multiplicities, spherical regularity, comparison, effective optimization and the invoked interfaces. |
