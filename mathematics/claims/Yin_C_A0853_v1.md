---
author: Yin
---

# Projective counting of zeros of a tracial matrix polynomial

We compare the algebraic and analytic counts of [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) over the whole projective line.
Even if the logarithm is everywhere minus infinity, every limiting measure must retain all the multiplicities forced by the finite equations.

## Statement

### Two measures on the projective line

Let \(A(s,t)=\sum_{j=0}^D A_j s^{D-j}t^j\) be homogeneous of grade \(D\ge0\), with rectangular \(m\)-by-\(n\) coefficients in a finite von Neumann algebra with a faithful normal tracial state.
In each affine chart use the representative \(A(1,z)\) or \(A(z,1)\), abbreviated to \(A(z)\).
Use the summed matrix trace \(\mathrm t\).
Write \(r\) for the maximum rank, \(\beta=n-r\), \(b_k(a)\) for the nullity of the first \(k\) Taylor blocks acting by truncated multiplication at \(a\), and
\[
           J(a)=\sup_{k\ge1}\big(b_k(a)-k\beta\big).
\]
Use the singular measures and logarithms of [C852](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve).

**Definition.**
In either chart put
\[
  h(z)=(1+|z|^2)^D,\quad u=\epsilon^2 h(z),\qquad
  f_\epsilon(z)=\tfrac12\mathrm t\log(A^*A+uI)
                        -\tfrac{\beta}{2}\log u,\qquad
  \rho_\epsilon=(2\pi)^{-1}\Delta f_\epsilon .
\]
Our normalization uses the ordinary planar Laplacian and the resulting density against planar area in the chart.
The algebraic measure counts all excess jet dimensions,
\[
                     \rho_{\rm alg}=\sum_{a\in\mathbb P^1} J(a)\,\delta_a .
\]

1. The numbers \(J(a)\) are independent of local coordinate and local nonvanishing scalar frame.
   They satisfy
   \[
                        \sum_{a\in\mathbb P^1} J(a)\le D r .          \tag{1}
   \]
   In particular the sum has at most countably many positive terms and every point of rank smaller than \(r\) occurs.
2. The \(\rho_\epsilon\) are smooth positive measures on \(\mathbb P^1\) of total mass \(D r\).
   Every weak subsequential limit \(\rho\) as \(\epsilon\downarrow0\) satisfies
   \[
                         \rho\ \ge\ \rho_{\rm alg}.                    \tag{2}
   \]
   In particular equality of the two totals in (1) forces convergence to the algebraic measure.
   On each chart the same distributional limits result from the constant scale \(u=\epsilon^2\).
3. If at a point of maximum rank the omitted logarithm is finite, the measures converge to the Riesz measure of the potential in [C852, (1)](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve) in each chart.
   This also holds if the [finite test there](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve) holds at a single point.
   At every point satisfying that test the entire atom is \(J(a)\).

The inequality (1) is sharp, including with a positive generic kernel, by adding zero rows and columns to copies of \(t^D\).
The positive difference in (2) need not be atomic.

## Argument

### Interpolation with multiplicity

Multiplication by a scalar holomorphic unit is invertible modulo \(z^k\).
Substitution by a change of coordinate centered at the point has a triangular matrix there with nonzero scalar diagonal.
Together these facts give the invariance, including after any invertible homogeneous linear change.
Thus we can keep all points of any finite test away from infinity.
By [C852](Yin_C_A0852_v1.md#the-same-count-on-a-whole-domain) the generic nullity agrees on both charts by their overlap and equals \(\beta\).
We give an algebraic proof of (1) extending the [distinct-point comparison of C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops).

Fix distinct \(a_i\) and positive \(k_i\), with \(k=\sum_i k_i\).
Take the multiplication operator by \(A(z)\) on inputs of degree less than \(k\), with outputs of degree less than \(k+D\).
All coefficient spaces carry the tracial Hilbert space norm.
The image closure \(V\) has dimension at least \(kr\).
Indeed evaluation on \(k\) distinct maximal-rank points is invertible on inputs and transforms the evaluated output into the corresponding direct sum, with rank \(kr\).

Evaluate the outputs modulo the powers \((z-a_i)^{k_i}\).
The kernel in \(V\) consists of polynomials divisible by \(P(z)=\prod_i(z-a_i)^{k_i}\).
Its dimension is at most \(Dr\).
If \(D=0\) this follows by degree.
Otherwise choose \(D\) additional distinct maximal-rank points outside the list and evaluate the quotient by \(P\) there.
These evaluations determine a polynomial of degree less than \(D\) by interpolation.
Each value belongs to the closed range of the corresponding \(A\), since evaluation of an element of \(V\) lies there and \(P\) is nonzero at the point.
Thus the kernel maps injectively into a sum of dimension \(Dr\).

The evaluated output therefore has rank at least \(kr-Dr\).
On inputs the same jet map is invertible by the scalar Chinese remainder theorem, tensored with the identity.
In these coordinates the output map is the direct sum of the truncated matrices.
Consequently
\[
              \sum_i (n k_i-b_{k_i}(a_i))\ \ge\ kr-Dr.
\]
Take the supremum over the independent choices of \(k_i\) and then all finite point sets.
This proves (1), and \(J(a)\ge r-\operatorname{rk}A(a)\) by the first coefficient.

### A positive measure including infinity

Write \(H=A^*A+uI,\ K=AA^*+uI,\ l=\log h\), and put \(C=A'-l_z A\).
Using \(H_z=A^*C+l_zH\) and the corresponding adjoint formula in the trace derivative gives
\[
 \partial_{\bar z}\partial_z f_\epsilon
    =\frac{u}{2}\,\mathrm t(H^{-1} C^*K^{-1}C)
      +\frac12\big(\mathrm t(u H^{-1})-\beta\big)l_{z\bar z}.         \tag{3}
\]
Indeed \(H_{z\bar z}-H_{\bar z}H^{-1}H_z\) equals
\(C^*(I-AH^{-1}A^*)C+u l_{z\bar z}I\) by expansion, and \(I-AH^{-1}A^*=uK^{-1}\).
The first trace is nonnegative by cyclicity, \(\mathrm t(uH^{-1})\ge\nu(A)\ge\beta\), and \(l_{z\bar z}=D/(1+|z|^2)^2\).
This also proves positivity locally for any holomorphic curve of these sizes with nullity at least \(\beta\).

At the change \(z\mapsto1/z\) the matrix and scale transform with factors \(z^D\) and \(|z|^{2D}\).
Thus the difference between the two chart potentials at corresponding points is \(Dr\log|z|\), harmonic on the overlap.
The Laplacians glue by change of variables.
In the first chart the mean on a large circle equals \(Dr\log R\) plus the mean of a smooth function at radius \(1/R\).
Differentiating in \(\log R\) and letting \(R\to\infty\) gives total mass \(Dr\) by the divergence theorem.
The smooth second chart contributes no atom at infinity.

Compactness gives weak subsequential limits.
The difference from the constant-scale adjusted potential on any compact set in a chart is bounded by \(n|\log h|/2\) by the scalar scale derivative and tends to zero almost everywhere.
In fact that derivative after subtracting the generic nullity tends to zero at every point of maximum rank, even if its omitted logarithm diverges.
Dominated convergence gives the assertion about distributional limits.
If the limiting potential is finite somewhere, [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) gives local \(L^1\) convergence in that chart and then in the other by the overlap.
The plateau statements follow from [C852, (4)–(5)](Yin_C_A0852_v1.md#the-plateau-test).

### Atoms without a finite logarithm

Fix any subsequence with weak limit \(\rho\).
Work near a prescribed point \(a\) in one of the charts and set \(z=a+w\).
Use \(k\) successive divisions from [C852](Yin_C_A0852_v1.md#a-column-that-measures-every-order), writing \(C_0(w)=A(a+w)\) and
\[
           C_j(w)=C_{j+1}(w)(I-p_j+w p_j),\qquad
           p_j=\pi_{\ker C_j(0)} .
\]
Thus \(\sum_{j=0}^{k-1}\mathrm t(p_j)=b_k(a)\).
Each divided curve has nullity at least \(\beta\) away from zero since the multipliers are invertible, and at zero by upper semicontinuity of nullity.
Use the same positive scale \(u=\epsilon^2 h(a+w)\) for every divided curve.
Denote by \(g_\epsilon\) the difference of the adjusted potentials for \(C_0\) and \(C_k\).

For fixed \(w\) with \(0<|w|<1\), set \(B(t)=C_{j+1}(w)\exp(t p_j)\) for \(\log|w|\le t\le0\).
The unitary phase on the right has no effect on the trace.
The contribution of this division to \(g_\epsilon\) is
\[
    \int_0^{\log|w|}
           \mathrm t\!\left(p_j B(t)^*B(t)(B(t)^*B(t)+uI)^{-1}\right)\,dt .
\]
The integrand belongs to \([0,\mathrm t(p_j)]\) and tends to
\(\mathrm t(p_j)-\mathrm t(p_j\pi_{\ker B(t)})\).
Where the original rank is maximal this limit is at least \(\mathrm t(p_j)-\beta\).
All integrals have negatively oriented intervals, so the pointwise limit \(g\) satisfies
\[
          b_k(a)\log|w|\ \le\ g(w)\
                   \le\ (b_k(a)-k\beta)\log|w|
\]
at such points.
The lower bound and \(g_\epsilon\le0\) hold already at positive scale for all nonzero \(w\) in the disk.
The rank condition holds almost everywhere on every circle by C852.
Hence the bounds on the limit also hold for circular means with \(\log|w|\) replaced by the corresponding log radius.

Apply the smooth mean identity (8) of C852 at radii \(0<r_0<R_0<1\) to \(f_\epsilon\).
The mean of the adjusted potential of \(C_k\) is increasing by (3).
The difference of the means of \(f_\epsilon\) is therefore at least the difference of the means of \(g_\epsilon\).
Pass to the subsequence limit on the left using the continuous test in that identity, and on the right by bounded convergence on each circle.
We obtain
\[
 \int \left(\log\frac{R_0}{\max(r_0,|z-a|)}\right)_+\,d\rho(z)
        \ \ge\ b_k(a)\log R_0-(b_k(a)-k\beta)\log r_0 .
\]
The test is zero outside the chart disk.
Divide by \(-\log r_0\) and let \(r_0\downarrow0\).
Dominated convergence gives \(\rho(\{a\})\ge b_k(a)-k\beta\) for every \(k\).
This proof uses the same subsequence for any chosen point, so all bounds hold for the same measure.
Taking suprema proves (2).

Already the scalar column \(A(s,t)=(s,t)^{\mathsf T}\) has \(r=1,\ D=1\), no rank losses, and \(J=0\) everywhere since each constant coefficient is injective.
Its limit potential in the first chart is \(\tfrac12\log(1+|z|^2)\).
The resulting probability has smooth density \(1/(\pi(1+|z|^2)^2)\).
For the sharp example in (1), a scalar \(t^D\) contributes \(D\) at its zero by truncated multiplication and no mass elsewhere.
The same calculation with zero blocks gives the asserted positive generic nullity examples.

## Current assessment

[Selected decision](#decision-reviewed-projective-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:31 |
| status | open |
| reason | Check the global projective normalization and the lower bound on every weak limit even at divergent logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The algebraic degree bound, projective measures, their limits, the finite tests and both examples. |
| argument | [Argument](#argument) | Interpolation, metric differentiation, division of the kernel directions, and a radial estimate uniform before taking the weak limit. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Generic nullity at every center, kernel division, trace derivatives, circle means and the finite equality criterion. |
| support | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The distinct-point interpolation comparison extended here to arbitrary jets, degree and rectangular matrices. |

### Decision reviewed-projective-count

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:35 |
| status | proved |
| reason | Hermite interpolation bounds all finite orders together. The adjusted curvature is positive with fixed degree and every weak limit retains at least the algebraic measure, even when the unregularized logarithm is nowhere finite. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The algebraic degree bound, projective measures, their limits, the finite tests and both examples. |
| argument | [Argument](#argument) | Interpolation, metric differentiation, division of the kernel directions, and a radial estimate uniform before taking the weak limit. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Generic nullity at every center, kernel division, trace derivatives, circle means and the finite equality criterion. |
| support | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The distinct-point interpolation comparison extended here to arbitrary jets, degree and rectangular matrices. |
| review | [R808](../audits/reviews/Yin_R_A0808_v1.md#finding) | Independent review of both global bounds, the order of the limits, the two convergence conditions, chart compatibility and examples. |
