---
author: Yin
---

# What a holomorphic pencil forgets about the involution

For the [early spectral mapping test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) we ask which properties can be read from unstarred holomorphic probes, and what metric information is needed to go farther.
Already one marked element distinguishes these questions.

## Statement

### A point test for normality

For \(X\) in a finite von Neumann algebra with a faithful normal tracial state, write
\[
  D=z-X,\quad H=D^*D+uI,\quad K=DD^*+uI,\qquad
  F(z,u)=\tfrac12\tau(\log H),\qquad z\in\mathbb C,\ u>0 .
\]
Then
\[
 -2\,\partial_u^2 F(z,u)-\frac{1}{2u}\Delta_z F(z,u)
          =\frac12\|H^{-1}-K^{-1}\|_2^2 .                           \tag{1}
\]
Equality to zero at a single point and positive scale is equivalent to normality.
In the normal case, for the spectral probability \(\mu_X\),
\[
 \frac1{2\pi}\Delta_z F(z,u)
      =\int \frac{u}{\pi(|z-w|^2+u)^2}\,d\mu_X(w).                   \tag{2}
\]
The right sides recover \(\mu_X\) weakly as \(u\downarrow0\).

### All holomorphic matrix levels

For every \(d\ge2\) there is a nonnormal bounded \(X\) with the following properties in comparison with a Haar unitary \(Z\).

1. Both spectra are the unit circle.
   For every square matrix of functions holomorphic on a neighborhood of the circle, ordinary spectra, traces, Brown measures, and full logarithms agree at \(X\) and \(Z\).
   The same holds for the traces of holomorphic functions of the evaluated square matrix.
   All rectangular matrices of such functions have identical ranks and all injective square evaluations have identical omitted logarithms.
   On the polynomial alphabet these ranks are the ordinary ranks over \(\mathbb C(t)\).
2. The star algebra of \(X\) has faithful extreme rank with smallest positive value \(1/d\).
   Its scalar division closure and matrix rational closure are both isomorphic as rings to \(M_d(\mathbb C(w))\).
   On the star algebra of \(Z\) all ranks are integral.
   A single singular two-by-two unstarred pencil distinguishes the omitted logarithms.
3. For \(d=3\) one may also take a second nonnormal \(Y\) such that **every scalar** holomorphic \(f\) as above gives the same singular distribution at \(f(X)\) and \(f(Y)\), while a fixed star polynomial has different ranks.
   A two-by-two affine pencil distinguishes their positive-scale logarithms.

## Argument

### Metric at a single point

By [C852, (7)](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means),
\(\Delta_z F=2u\,\tau(H^{-1}K^{-1})\).
Differentiation in \(u\) gives \(-2\partial_u^2 F=\tau(H^{-2})\).
By the trace or polar decomposition, \(D^*D\) and \(DD^*\) have the same spectral distribution including zero.
Thus \(\tau(K^{-2})=\tau(H^{-2})\), proving (1).
Equality forces \(H=K\) by faithfulness, and \(H-K=X^*X-XX^*\).
For a normal \(X\) these two matrices coincide and the spectral theorem gives (2).
The kernels are probability densities by polar integration and have vanishing tails outside any fixed ball centered at \(w\).
This also agrees with [C847, (3)](Yin_C_A0847_v1.md#integrated-heat-and-joint-spectral-mass) for two commuting real coordinates and exponent two.

### Weighted cycles

Take Haar probability on the circle, coordinate \(z\), and use normalized matrix trace of size \(d\) over it.
Use external summed traces for the probe matrices.
Choose distinct \(c_j>0\), \(j=0,\ldots,d-1\), with product one.
Let \(U\) cyclically send the \(j\)-th basis vector to the next, with indices modulo \(d\), and set
\[
                      X=z U \operatorname{diag}(c_j).
\]
Since \(X^*X\) and \(XX^*\) have cyclically displaced diagonal entries \(c_j^2\), the element is nonnormal.
A fixed diagonal similarity carries \(zU\) to \(X\), using diagonal entries \(s_0=1,\ s_{j+1}=c_j s_j\).
This is consistent around the cycle by the product condition.

The unitary \(zU\) has Haar distribution by direct integration and spectrum the full circle.
Every holomorphic matrix evaluation is similarly conjugate to its evaluation on \(zU\), using the corresponding two sizes for a rectangular matrix.
This follows directly from the holomorphic calculus by conjugating the resolvents, or by Laurent series on a smaller annulus about the circle.
A constant unitary diagonalizes \(U\) with eigenvalues the \(d\)-th roots of unity.
The evaluation on \(zU\) thus averages copies of the scalar-coordinate evaluation with rotated Haar parameter.
On square probes the spectrum in either normal-coordinate model is the compact union of the pointwise spectra.
Away from that union the inverses are continuous and uniformly bounded, and a singular fiber gives approximate kernel vectors supported on small arcs by continuity and full support.
All claimed trace identities follow by cyclicity and the Haar change of variable.
A boundedly invertible multiplier on each side preserves the range dimension, giving the rectangular ranks.
For a polynomial matrix a nonzero minor of largest size over the field \(\mathbb C(t)\) vanishes at only finitely many points, so this field rank integrates to the same rank.

For square probes use [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) at every scalar shift.
The two constant similarity factors have opposite trace logarithms, both finite, and hence cancel even at a divergent full logarithm of the evaluated matrix.
Taking distributional Laplacians gives identical Brown measures by [C852](Yin_C_A0852_v1.md#argument-principle).
At injective probes the full logarithm equals the omitted one.

### Identifying the star algebra

Conjugate \(X\) unitarily by \(G(z)=\operatorname{diag}(1,z,\dots,z^{d-1})\), taking \(G^*XG\).
Its non-wrapping lower shift entries are \(c_0,\dots,c_{d-2}\), and its wrapping entry is \(c_{d-1}w\) with \(w=z^d\).
The diagonal coordinate projections are polynomials in \(X^*X\) by interpolation at the distinct values \(c_j^2\).
They isolate the non-wrapping matrix units.
Products and adjoints now give the full set of matrix units.
The \(d\)-th power of \(X\) is \(wI\), and its adjoint gives the inverse circle coordinate.
Thus the conjugated star algebra is exactly
\[
                        M_d(\mathbb C[w,w^{-1}]).
\]
There are no additional scalar polynomial relations on \(w\) since it has Haar law.

Inverting nonzero central polynomials in \(w\) in the affiliated algebra already gives \(M_d(\mathbb C(w))\).
Any square matrix over this ring with an affiliated inverse has full rank over \(\mathbb C(w)\) after scalar expansion.
Indeed ordinary field elimination is invertible almost everywhere off the finite pole and exceptional sets and a failed field pivot leaving rank deficiency gives positive kernel mass.
Thus the inverse is over the same ring.
This proves both closure assertions.
Every external rank is the expanded field rank divided by \(d\).
Extremality among normalized Sylvester ranks follows by the [simple Artinian localization argument in C833](Yin_C_A0833_v1.md#matrix-units-and-extremality).
In a convex decomposition both ranks must be full at the inverted matrices and therefore descend through the common rank-zero ideal to the unique normalized rank of the simple Artinian closure.
The corresponding star algebra for \(Z\) is the scalar Laurent algebra with its integral rank.
In particular the division rank test on the unstarred alphabet alone does not test the whole star algebra.

The singular pencil \(\left(\begin{smallmatrix}1&X\\0&0\end{smallmatrix}\right)\) has omitted logarithm
\[
            \tfrac12\tau\log(I+XX^*)=\frac1{2d}\sum_j\log(1+c_j^2)
                      >\tfrac12\log 2 .
\]
This follows by taking the output Gram matrix and applying strict convexity of \(t\mapsto\log(1+e^t)\) at the distinct numbers \(\log c_j^2\) of mean zero.
The value for \(Z\) is exactly \(\tfrac12\log 2\).

### The scalar metric can also miss the order of the letters

Use \(d=3\) and \((c_0^2,c_1^2,c_2^2)=(1,2,1/2)\).
Let \(Y(z)=X(z)^{\mathsf T}\), the matrix transpose at each \(z\).
The elementary fact that transpose preserves all singular values applies also to \(f(Y)=f(X)^{\mathsf T}\) for scalar holomorphic \(f\), by the resolvent formula.
Both \(X\) and \(Y\) are nonnormal.
Let \(p_j\) be the scalar interpolation polynomials with \(p_j(c_i^2)=\delta_{ij}\).
Use
\[
                     p_0(X^*X)\,p_2(XX^*).
\]
Its value is the zeroth diagonal unit, of rank \(1/3\), since the second diagonal list has entries \(c_{i-1}^2\).
For \(Y\) these two lists interchange.
The projections then occupy positions one and two, so the product has rank zero.

Finally take \(L(X)=\left(\begin{smallmatrix}X&I\\0&\sqrt2 X\end{smallmatrix}\right)\).
The pivot of \(I+L(X)^*L(X)\) in the upper left is \(I+X^*X\).
The Schur complement is
\[
             I+2X^*X+(I+XX^*)^{-1},
\]
using \(X(I+X^*X)^{-1}X^*=I-(I+XX^*)^{-1}\).
Write \(d_i=c_i^2\).
Multiplying the two diagonal determinants gives
\[
            \prod_i \big((1+d_{i-1})(1+2d_i)+1\big)
                 =(11/2)\,11\,7=847/2.
\]
For \(Y\) the interchange gives \(5\cdot10\cdot(17/2)=425\).
The two scale-one logarithms are therefore \(\tfrac16\log(847/2)\) and \(\tfrac16\log425\), with the external trace summed.
This distinguishes the laws by one positive-scale unstarred two-by-two pencil.

## Current assessment

[Selected decision](#decision-reviewed-weighted-cycles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:03 |
| status | open |
| reason | Check the local derivative identity, the all-size comparison, the marked rational closures, and both separating metric probes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Normality from one point and scale, equivalence on all unstarred holomorphic matrix levels at the stated observables, and the two failures after adding adjoints. |
| argument | [Argument](#argument) | Trace differentiation, cyclic matrix weights, diagonal gauge, field rank and explicit three-dimensional transpose comparison. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Positive-scale mixed derivative and the Brown normalization. |
| dependency | [C847](Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Continuous inversion for two commuting real coordinates. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Similarity invariance of the full logarithm even at a singular matrix. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Extremality at a simple Artinian tracial rational closure. |

### Decision reviewed-weighted-cycles

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:06 |
| status | proved |
| reason | The positive-scale derivative criterion detects normality. Holomorphic data without adjoints preserve the division rank on the polynomial alphabet but can miss arbitrary matrix denominators on the star algebra. The scalar metric also misses the displayed change in the order of factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Normality from one point and scale, equivalence on all unstarred holomorphic matrix levels at the stated observables, and the two failures after adding adjoints. |
| argument | [Argument](#argument) | Trace differentiation, cyclic matrix weights, diagonal gauge, field rank and explicit three-dimensional transpose comparison. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Positive-scale mixed derivative and the Brown normalization. |
| dependency | [C847](Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Continuous inversion for two commuting real coordinates. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Similarity invariance of the full logarithm even at a singular matrix. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Extremality at a simple Artinian tracial rational closure. |
| review | [R814](../audits/reviews/Yin_R_A0814_v1.md#finding) | Independent review of the simultaneous all-size probes, both closures, the specified tracial rank of each model and the scalar and size-two metric tests. |
