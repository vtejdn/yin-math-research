---
author: Yin
---

# A critical tail for a ratio of two Gaussian rows

In the constrained divergence equation of [C936](Yin_C_A0936_v1.md#finite-rank-boundaries), the denominator and each numerator depend linearly on the same Gaussian variables.
A ratio can be invariant under all scalar phases and still be random.
Here a small tail after fixed deterministic weights forces the ratio to belong to the group affiliated algebra.
The proof gives a quantitative bound for the difference between two copies of that ratio.

## Statement

### Paired rows

Use exactly the two Gaussian fields and tracial algebra \(\mathcal Q\) over a countable discrete group \(G\) in [C936](Yin_C_A0936_v1.md#two-gaussian-fields).
Let \(M=\mathcal N(G)\) be the subalgebra of constant fields.
The trace is denoted by \(\tau\) on each algebra.
Take
\[
                  F=\mathcal D(w),\qquad D=\mathcal D(v)
                  \quad (w,v\in\ell^2(G)\otimes_2\ell^2(G)).
\]
More generally any two rows of the same finite width in \(L^2(\mathcal Q)\) may be used if they are complex linear in the Gaussian coordinates, in the sense that all matrix entries on the group basis belong to the closed scalar \(L^2\) span of the coordinates without their conjugates.
Suppose
\[
               F F^\dagger=I,\qquad F^\dagger F=E,\qquad
                  E\text{ is over }M,\qquad DE=D.
\]
Let \(Z=D F^\dagger\), so \(ZF=D\).
Use \(F_0,F_1\) and \(Z_0,Z_1\) for the corresponding operators with two independent copies of both Gaussian families, in the same covariant algebra over the doubled space.
The two copies share the original group shifts.

For deterministic affiliated units \(d,e\in L^0(M)^\times\), define
\[
       b(d,e)=\liminf_{t\to\infty}
                t\,\tau\big((|d Z e|-tI)_+\big).
\]
If \(b(d,e)<\infty\), then \(d Z e\in L^1(\mathcal Q)\) and for an absolute constant \(C\)
\[
                 \|d(Z_0-Z_1)e\|_1\le C\sqrt{b(d,e)} .             \tag{1}
\]
In particular the following are equivalent.

1. \(Z\in L^0(M)\).
2. For some bounded injective deterministic \(d,e\), \(d Z e\in L^2(\mathcal Q)\).
3. For some deterministic affiliated units \(d,e\), \(b(d,e)=0\).

If \(Z\) is not deterministic, the liminf is strictly positive, possibly infinite, for every such pair.
The order is sharp for general Gaussian rows already for the trivial group and scalar \(Z=\xi/\eta\) with independent standard circular Gaussians.

### A consequence at finite positive liminf

Suppose \(b(d,e)<\infty\) for some pair and \(Z_0-Z_1\) is an affiliated unit in the doubled algebra.
Then the affiliated unit
\[
                              T=-F_0 F_1^\dagger                    \tag{2}
\]
is similar there by an affiliated unit to a normal operator.
No injectivity of \(Z_0-Z_1\) is claimed for arbitrary numerators.
The three equivalent conditions and (1) apply separately to every \(Z_s\) in [C936 (7)](Yin_C_A0936_v1.md#finite-rank-boundaries), using its \(F\) and the paired row \(Z_s F\).
They do not supply a solution of that equation.

## Argument

### Rotation of copies

For a complex parameter \(z\), evaluate any field on the new inputs obtained by replacing both Gaussian families by their copies with indices 0 and 1 combined as
\[
                       \frac{\omega_0+z\omega_1}{\sqrt{1+|z|^2}} .
\]
This construction is the pullback of a single copy by a unitary mixing of the two families of samples.
It commutes with the group action, preserves the trace on the original copy and retains the deterministic fields.
Use \(Z(z)\) for the resulting version of \(Z\).
The assumed complex linearity gives
\[
          Z(z)(F_0+z F_1)=D_0+z D_1,\qquad
          Z(z)(zI-T)=D_0 F_1^\dagger+z D_1 F_1^\dagger.            \tag{3}
\]
Indeed the common scalar denominator in the first identity cancels, and the second follows by right multiplication.
The identity \(F_1^\dagger F_1=F_0^\dagger F_0=E\) gives \(T^{-1}=-F_1 F_0^\dagger\).
For \(Y(z)=d Z(z)e\), the second equation has the form of [C937 (1)](Yin_C_A0937_v1.md#a-polynomial-identity) with coefficient \(e^{-1}Te\) and an affiliated polynomial on the right.

If \(b=b(d,e)<\infty\), some positive-part integral is finite, hence \(Y=d Z e\) is trace integrable.
Then \(Y(z)\) is continuous into the same \(L^1\) space on the doubled model.
Indeed unitary mixing acts continuously in square norm by the argument on cylinder functions and the identity column in [C935](Yin_C_A0935_v1.md#rotating-an-independent-copy).
Approximation by bounded truncations in trace norm and isometry give continuity in trace norm.
The mixing matrices can be chosen continuously, using the other normalized row \((-\bar z,1)\).
The singular distribution of \(Y(z)\) is constant in \(z\).
In particular on a disk of radius \(R\) the liminf in C937 is \(\pi R^2 b\).

When \(b=0\), [C937](Yin_C_A0937_v1.md#decision-reviewed-planar-derivative) gives an entire trace norm holomorphic representative bounded in trace norm.
Continuity identifies it at every point, and it is constant.
For a quantitative assertion we use the same local bound before setting \(b=0\).

### Difference at orthogonal mixtures

Write \(z'=-1/\bar z\) for \(z\ne0\).
The two rows defining the normalized mixtures at \(z,z'\) are orthogonal unit vectors.
Consequently
\[
                \|Y(z)-Y(z')\|_1=\|d(Z_0-Z_1)e\|_1                \tag{4}
\]
by unitary invariance on the doubled probability space.
Let \(Y_\epsilon\) be a smooth convolution in \(z\) with a nonnegative smooth probability kernel supported in the disk of radius \(\epsilon<1\).
Then \(\sup_z\|Y_\epsilon(z)\|_1\le\|Y\|_1\).
Also for every \(R\ge2\),
\[
                  \int_{|u|\le R}\|\bar\partial Y_\epsilon(u)\|_1\,dA(u)
                                \le C_0 R\sqrt b                     \tag{5}
\]
for a fixed numerical constant \(C_0\).
In fact take the closed disk of radius \(2R\) inside the open disk of radius \(3R\) in [C937 (5)](Yin_C_A0937_v1.md#a-bound-in-trace-norm), with one fixed choice of its smoothing density.
The measure there has mass at most \(18 C_\chi\sqrt\pi\, R\sqrt b\).
For each \(u\) of interest, pair the distribution with the translated convolution kernel, supported in the interior of the closed disk.
Integrating the bound in \(u\) costs at most the mass of that measure times \(\pi\), proving (5).

Use a smooth cutoff \(\theta_R\) equal to one for \(|u|\le R\) and zero for \(|u|\ge2R\), between zero and one and with derivative bounded by \(C_1/R\).
Take \(R\ge8\).
The Cauchy formula with area derivative, applied to \(\theta_R Y_\epsilon\), expresses the difference at \(z,z'\) for \(z\) in the annulus \(L=\{1/2\le |z|\le 2\}\) as
\[
      -\frac1\pi\int
             \left(\frac1{u-z}-\frac1{u-z'}\right)
                                \bar\partial(\theta_R Y_\epsilon)(u)\,dA(u).
\]
This follows by scalar functionals and integration by parts outside two small disks.
The singularities are locally area integrable.
The integral over \(z\in L\) of the absolute scalar kernel is bounded by an absolute constant for \(|u|\le4\), using the bounded area Jacobian of the involution of \(L\) for the second pole.
For \(|u|>4\) the bound is \(C_2/|u|^2\) by subtraction.
Thus (5) on the disk of radius four and on the dyadic annuli beyond it gives a total bound \(C_3\sqrt b\) for the contribution of \(\theta_R\bar\partial Y_\epsilon\), since the cost at scale \(2^j\) is \(O(2^{-j}\sqrt b)\).
The derivative of the cutoff contributes at most \(C_4\|Y\|_1/R\).
Send \(R\to\infty\) and then \(\epsilon\downarrow0\).
The convergence is uniform in trace norm on the compact annulus by continuity.
Equation (4) and division by its area give (1).

If \(Z_0=Z_1\), apply the bounded transform \(Z(I+Z^*Z)^{-1/2}\).
Its matrix entries for the two copies are independent random variables equal almost surely and hence constant.
Countability and covariance give a deterministic operator commuting with the right translations, thus an element of \(M\).
Inverting the bounded transform proves \(Z\in L^0(M)\).
If \(b(d,e)=0\), (1) gives just this equality by cancellation of the two weights.
For a deterministic \(Z\), taking \(d=(I+ZZ^*)^{-1/2},e=I\) makes the product bounded.
Finally square integrability implies vanishing liminf by dominated convergence as in C937.
For the scalar example \(|\xi|^2,|\eta|^2\) are independent exponentials of mean one.
Thus \(\mathbb P(|\xi/\eta|>t)=1/(1+t^2)\), and \(b(I,I)=1\) by integration.

### Finite liminf and the inverse pencil

With the assumptions after (2), put \(V=Z_1-Z_0\).
Equation (3) and \(D_i=Z_i F_i\) give
\[
            Y(z)=d Z_1 e + d V T (zI-T)^{-1}e .
\]
The shifted inverse exists for every fixed \(z\) in the doubled affiliated algebra.
Indeed \(F_0+zF_1\) is a nonzero scalar multiple of a copy of \(F\), with the same initial projection \(E\) and full final projection.
Its product with \(F_1^\dagger\) is invertible by the two support identities.
Interchanging the copies gives a family of the same law with constant term \(d Z_0 e\), left factor \(-d V T^{-1}\) and inverse \((zI-T^{-1})^{-1}\).

Choose a bounded injective contraction \(b_0\) with \(e b_0\) bounded, and for each family multiply on the left by a bounded injective contraction \(a_j\) making its constant term and its left factor bounded.
Such contractions for a finite row or column are given by the inverse square roots in [C938](Yin_C_A0938_v1.md#multiplication-of-the-recovered-operators).
The new factors \(d_0=a_0 d V T\), \(d_1=-a_1 d V T^{-1}\) are bounded and injective.
On a bounded disk, subtracting the bounded constant costs its norm in the clipping threshold.
Thus each of the two inverses between its respective \(d_j\) and the common \(e b_0\) satisfies [C938 (1)](Yin_C_A0938_v1.md#two-charts).
Explicitly, for the resulting constant term \(C_j\), the integrated excess at threshold \(t+\|C_j\|\) is bounded by the disk area times \(\tau((|Y|-tI)_+)\), by clipping before the two contractions.

To use one left factor choose
\[
                   d_*=\Big(I+\sum_{j=0}^1
                                 d_j^{-1}(d_j^{-1})^*\Big)^{-1/2}.
\]
It is a bounded affiliated unit and \(d_* d_j^{-1}\) are contractions by the same row estimate.
This replaces both \(d_j\) by \(d_*\) without increasing any singular tail.
The [two-chart criterion](Yin_C_A0938_v1.md#decision-reviewed-planar-criterion) now applies with shift zero, since \(T\) is a unit.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-gaussian-tail)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:05 |
| status | open |
| reason | Test if the paired linear rows in the divergence equation can have a random ratio with small tails after fixed deterministic weights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rows with complex Gaussian linear entries and the common support as stated, the quantitative independent-copy bound, the deterministic criterion, the scalar endpoint and the conditional normalizability of the ratio of denominator rows. |
| argument | [Argument](#argument) | Mixing in a doubled sample, the two pencils, the area derivative and inverse-square cancellation at infinity, the antipodal identity, constant field recognition, and simultaneous weights for the last application. |
| dependency | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Paired linear Gaussian rows and the exact complementary supports in the boundary application. |
| dependency | [C935](Yin_C_A0935_v1.md#rotating-an-independent-copy) | Covariant algebra and strong continuity on Gaussian cylinder functions and the square norm. |
| dependency | [C937](Yin_C_A0937_v1.md#decision-reviewed-planar-derivative) | Weighted planar distribution bound for either polynomial identity. |
| dependency | [C938](Yin_C_A0938_v1.md#decision-reviewed-planar-criterion) | Full two-chart result at a finite critical liminf with one pair of weights. |

### Decision reviewed-gaussian-tail

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:09 |
| status | proved |
| reason | The two orthogonal mixtures have the joint law of independent copies. The planar derivative estimate controls their difference after fixed weights, and vanishing forces a constant field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rows with complex Gaussian linear entries and the common support as stated, the quantitative independent-copy bound, the deterministic criterion, the scalar endpoint and the conditional normalizability of the ratio of denominator rows. |
| argument | [Argument](#argument) | Mixing in a doubled sample, the two pencils, the area derivative and inverse-square cancellation at infinity, the antipodal identity, constant field recognition, and simultaneous weights for the last application. |
| dependency | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Paired linear Gaussian rows and the exact complementary supports in the boundary application. |
| dependency | [C935](Yin_C_A0935_v1.md#rotating-an-independent-copy) | Covariant algebra and strong continuity on Gaussian cylinder functions and the square norm. |
| dependency | [C937](Yin_C_A0937_v1.md#decision-reviewed-planar-derivative) | Weighted planar distribution bound for either polynomial identity. |
| dependency | [C938](Yin_C_A0938_v1.md#decision-reviewed-planar-criterion) | Full two-chart result at a finite critical liminf with one pair of weights. |
| review | [R898](../audits/reviews/Yin_R_A0898_v1.md#finding) | Entire proof, including both chart weights under the extra unit hypothesis and the precise use on each component of a given boundary solution. |
