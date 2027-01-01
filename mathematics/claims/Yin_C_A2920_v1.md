---
author: Yin
---

# Integer multiplicities on the boundary of the disk and central powers

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) I extended the disk calculation for [C2918](Yin_C_A2918_v1.md#the-logarithm-on-the-cycles).
Sweeping the Brown law to the circle preserves the moments needed for an arithmetic classification.
In a torsion-free central quotient the multiplicity of each boundary branch is an integer even after conditioning.
This gives a quantitative concentration estimate and an exact test for the sign of the full logarithm.
For the omitted logarithm we also compare the successive kernels with the Brown mass.

## Statement

### Conditional laws

Let \(G\) be any discrete group with a central free abelian subgroup \(Z\) of finite rank \(s\ge0\), with basis \(c=(c_1,\ldots,c_s)\).
Take \(B\in M_k(\mathbb ZG)\) with \(k\ge1\).
Use left convolution and the group trace \(\mathrm t\) summed on matrix diagonals.
Assume the Brown measure of \(B\) is supported on the closed unit disk, without a norm bound of one.
Write \(\mu_z\) for the conditional Brown law given the central characters \(z\in\mathbb T^s\), using Haar probability \(dz\) and fiber mass \(k\) as in [C2916](Yin_C_A2916_v1.md#conditional-law).

There is a finite decomposition, unique up to null sets,
\[
   \mu_z=\eta_z+\sum_{r,a,\xi}\frac{b_{r,a,\xi}}r
                          \sum_{u^r=\xi z^a}\delta_u,\qquad
          \int\lambda^j\,d\eta_z(\lambda)=0\quad(j\ge1)               \tag{1}
\]
almost everywhere.
Here \(r\ge1\), \(a\in\mathbb Z^s\) and \(\gcd(r,a_1,\ldots,a_s)=1\).
The \(\xi\)'s are roots of unity, with equal positive weights \(b_{r,a,\xi}\) on each full cyclotomic orbit for fixed \(r,a\), listing each triple only once.
The nonnegative remainder \(\eta_z\) has constant integer mass \(b_0=k-\sum b_{r,a,\xi}\).
It has no boundary atoms.
For each fixed pair \((r,a)\) the sum over \(\xi\) is an integer.

The following strengthenings concern individual weights.

* If \(G\) is torsion-free then every \(b_{r,a,\xi}\) is an integer.
  The orders of the roots of unity divide \(\operatorname{lcm}(1,2,\ldots,2k)\).
* If \(G/Z\) is torsion-free then every \(b_{r,a,\xi}/r\) is an integer.
  Thus \(r\le k\) for every occurring direction and there are at most \(k\) boundary atoms in a generic fiber.

### Polynomials without zeros in the open disk

Let \(f(y,z)\) be a nonzero polynomial in \(y\) with coefficients in the integral Laurent ring on the central variables.
Suppose \(f(\cdot,z)\) has no zero in the open disk for almost every \(z\).
Use \(X=f(B,c)\), and let \(m\) be the sum of the \(b_{r,a,\xi}\) for which \(f\) vanishes identically on the indicated torus \(u^r=\xi z^a\).
If \(\mu_X\) denotes the Brown measure of \(X\) of mass \(k\), then
\[
           \mu_X(\{0\})=m,\qquad
           \int_{w\ne0}\log|w|\,d\mu_X(w)\ge0.                        \tag{2}
\]
In particular the full logarithm, counting a kernel as \(-\infty\), is nonnegative for \(m=0\) and is \(-\infty\) for \(m>0\).

For the omitted-zero logarithm \(\mathcal P_G\) put \(d_j=\mathrm t\mathbf1_{\{0\}}(|X^j|)\) for \(j\ge0\), so \(d_0=0\).
Then \(d_j\le m\), and
\[
 \begin{split}
  d_j=m&\quad\Longrightarrow\quad
                      \mathcal P_G(X^l)\ge0\quad(l\ge\max(1,j)),\\
  d_j=d_{j+1}<m&\quad\Longrightarrow\quad
                      \mathcal P_G(X^l)=-\infty\quad(l>j).             \tag{3}
 \end{split}
\]
Thus for torsion-free \(G\) and \(m>0\), if \(d_m<m\) then some torsion-free group has an integral matrix with divergent omitted logarithm.
When the first \(m\) nullities are integers one can use \(X^m\) itself.
The assertion with \(d_m=m\) does not bound earlier powers whose kernels have smaller dimension.

### Concentration at a central power

Take \(D\ge1,\ a\in\mathbb Z^s\) with \((D,-a)\) primitive, and \(X=B^D-c^a I_k\).
Write \(b_\xi=b_{D,a,\xi}\), using zero for absent terms.
Then
\[
     \ell_G(X)=\sum_{\xi:\, b_\xi>0} b_\xi\log|1-\xi|,\qquad
     \mu_X(\{0\})=b_1 .                                               \tag{4}
\]
Here \(\ell_G\) is the full logarithm.
If \(G/Z\) is torsion-free and \(D>k\) then \(\ell_G(X)=0\).
If \(G\) is torsion-free then, uniformly in the data,
\[
    \int\mu_z\{0<|\lambda^D-z^a|\le x\}\,dz\ \le\ C(k)x
                              \qquad(0<x\le1).                        \tag{5}
\]
Consequently in [C2918 (4)](Yin_C_A2918_v1.md#what-survives-on-the-bounded-input) the concentration integral is at most \(C(k)/D\) when the disk hypothesis holds, \(s=1,a=1\) and \(b_1=0\).
An atom with \(b_1>0\) makes that integral infinite even if the kernel accounts for the atom.

## Argument

### Sweeping while retaining the central coordinates

Write \(d\nu(\lambda,z)=d\mu_z(\lambda)\,dz\) for the joint measure.
Use the [disk calculation of F0835](Yin_C_F0835_v1.md#sweeping) for the Poisson probability
\[
           P_\lambda(du)=\frac{1-|\lambda|^2}{|u-\lambda|^2}\,du
                         \quad (|\lambda|<1),\qquad
           P_\lambda=\delta_\lambda\quad (|\lambda|=1)
\]
where \(du\) is Haar probability on the circle.
Expanding the two geometric series in the density gives \(\int u^j\,dP_\lambda=\lambda^j\) for \(j\ge0\).
Define \(\sigma\) on the torus of dimension \(1+s\) by integrating \(P_\lambda(du)\) against \(d\nu(\lambda,z)\), retaining \(z\).
The central marginal is \(k\,dz\).
For \(j\ge0\) and \(a\in\mathbb Z^s\), the [moment computation of C2916](Yin_C_A2916_v1.md#conditional-trace-moments) gives
\[
                \int u^j z^{-a}\,d\sigma=\mathrm t(B^j c^{-a})
                                                     \in\mathbb Z.    \tag{6}
\]
Negative first exponents follow by simultaneous conjugation of the characters.
In any direction choose its sign with first exponent nonnegative.
All positive multiples then use traces of powers of the same integral matrix in (6).
The [directional congruences of C2426](Yin_C_A2426_v1.md#arithmetic-of-directional-moments) apply with mass \(k\), including the prime power version for torsion-free \(G\).

We use precisely the [circle](Yin_C_A2426_v1.md#what-positivity-and-integrality-force-on-a-circle) and [torus reconstruction](Yin_C_A2426_v1.md#reconstructing-the-tori) arguments there.
Their inputs are positivity, integral Fourier coefficients, equality of a coefficient with the one at its prime multiple for all sufficiently large primes depending on that direction, and the prime power congruences for the order bound.
The large-prime equality follows from the congruence and the bound \(k\) on the absolute values.
Thus \(\sigma\) is a finite sum of Haar probabilities on translates of connected subtori by torsion points.
The sum of the weights at each fixed annihilator lattice is integral, with equal weights for all cyclotomic conjugates.
The order bound in the torsion-free case is exactly that of C2426 (2) with no interval coordinates.

For a positive-weight term the annihilator lattice has no nonzero vector with zero first coordinate.
Such a vector would give a constant nontrivial central character on a set of positive mass, contradicting the Haar marginal.
The lattice is therefore either zero or generated by one primitive vector \((r,-a)\) with \(r>0\), by projection to the first coordinate and saturation of that lattice.
The nontrivial translates are exactly the sets in (1).
The corresponding Haar probability disintegrates as uniform measure on the \(r\) roots over \(dz\), by invariance under the kernel of projection and surjectivity to the central torus.
Different such terms are mutually singular since a nonconstant character on a connected subtorus has Haar law.

The sweep from the open disk is absolutely continuous relative to full Haar measure by its density formula and disintegration.
It contributes nothing to those proper translates.
Since boundary points are unchanged, the original boundary part has exactly the displayed restrictions to them.
Subtract these terms to obtain the nonnegative remainder \(\eta_z\).
Its sweep is \(b_0\,du\) almost everywhere, proving the moment assertion and excluding any boundary atoms from the remainder.
Conversely these moment identities and its mass determine that sweep by trigonometric approximation.
Thus the decomposition is unique by the uniqueness of the torus decomposition in C2426.

### Divisibility of the weights

Fix \((r,-a)\) as in (1) and write \(b_\xi=b_{r,a,\xi}\) in this paragraph.
For \(j\ge1\) only the terms in this direction contribute to the corresponding character, giving
\[
              M_j=\mathrm t(B^{rj}c^{-aj})=\sum_\xi b_\xi\xi^j .
\]
If \(G\) is torsion-free then
\[
                    \exp\left(-\sum_{j\ge1}M_j t^j/j\right)
                                      \in 1+t\mathbb Z[[t]]            \tag{7}
\]
by the [cycle and product calculation in C2208](Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) applied to \(B^r c^{-a}\).
Explicitly each primitive cycle with product label one, coefficient product \(b\) and length \(l\) gives a factor \(1-b t^l\) by its \(l\) rotations.
A cycle with nonidentity label cannot return upon repetition, and only finitely many factors matter in each degree.

If \(G/Z\) is torsion-free, then \(G\) is torsion-free too, and (7) holds also for \(M_j/r\).
This time count the primitive cycles in \(B\) itself.
A contributing repeated cycle has primitive length \(l\), label \(g\) and repetition count \(e\) satisfying
\[
                              le=rj,\qquad g^e=c^{aj}.
\]
Thus \(g\in Z\) by torsion-freeness of the quotient, so \(e\mid a_i j\) for every \(i\), in addition to \(e\mid rj\).
Primitivity now gives \(e\mid j\).
Consequently \(l=r l'\) with \(l'=j/e\), and \(g=c^{a l'}\).
Conversely such a primitive cycle contributes at every multiple \(j\) of \(l'\), with \(e=j/l'\).
All rotations have the same central product.
The rotation count divided by \(r\) is \(l'\), so its factor for the divided moments is \(1-b t^{l'}\).
This proves the assertion.

Let \(d=1\) or \(r\) according to the integral series just established.
The formal series is
\[
                         \prod_\xi (1-\xi t)^{b_\xi/d},
\]
using formal logarithms at constant term one.
Let \(w_l\) be the common exponent at the primitive roots of order \(l\), zero for missing orders.
The product of \(1-\xi t\) over all \(l\)-th roots is \(1-t^l\).
Thus the displayed series is a finite product \(\prod_l(1-t^l)^{u_l}\) where \(w_l=\sum_{l\mid j}u_j\), solving downward in the finite set of divisors of the occurring orders.
All \(u_l\) are integers.
Indeed divide out the known factors of smaller index and read the coefficient \(-u_l\) in degree \(l\) of the remaining integral series.
Hence every \(w_l\) is an integer.
This proves both multiplicity assertions.
Distinct branches cannot give coincident roots on a positive-measure set of central characters, since raising the equations to a common power gives a nonconstant character equation for distinct primitive directions.

### The logarithm after removing the zero set

By [C1511 (1)](Yin_C_A1511_v1.md#statement) the Brown measure of \(X\) is the pushforward of \(\nu\) by \(f\), using normalized trace and then multiplying by \(k\).
On the boundary terms in (1), the [logarithm calculation of C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates) applies directly.
On each translate \(f\) either vanishes identically or has a null zero set.
The identically vanishing terms form full cyclotomic orbits.
On each remaining orbit the sum of the logarithmic integrals is finite and nonnegative.
Indeed parameterize by monomials times roots of unity and multiply the restrictions over conjugates to obtain a nonzero integral Laurent polynomial, allowing the same number of repetitions of each term on the orbit.
Its logarithmic integral is nonnegative by the circle formula in successive variables.
Equal weights preserve the estimate.

The original remainder charges no zeros, since there are no open disk zeros almost everywhere and its boundary part is dominated by \(b_0\,du\,dz\).
For a fixed good \(z\) and \(|\lambda|\le1\) one has
\[
             \log|f(\lambda,z)|
                    =\int \log|f(u,z)|\,dP_\lambda(u).                \tag{8}
\]
On the boundary this uses the point mass.
Inside, factor the polynomial into a constant and factors \(1-\alpha y\) with \(|\alpha|\le1\).
Use the logarithmic series for \(|\alpha|<1\), and take the radial limit for \(|\alpha|=1\) by [C1868](Yin_C_A1868_v1.md#poisson-averages-of-the-limiting-logarithm), since the Poisson density at a fixed interior point is bounded.
All logarithms of \(|f|\) are bounded above on the compact set.
Thus integration of (8) on the remainder is justified by nonnegative integration after subtraction from a constant.
It gives \(b_0\) times the full torus logarithmic integral of \(f\), finite and nonnegative.
This proves (2) and the assertions on the full logarithm.

### Stable and growing kernels

As in [C1565](Yin_C_A1565_v1.md#truncating-the-singular-values-of-a-power), the increasing kernels of \(X^j\) are invariant under \(X\) and contribute their trace at zero under the invariant corner formula.
Indeed the successive kernel layers give a zero diagonal for that restriction.
This proves \(d_j\le m\).
Once equality holds it persists, and [C929 (1)](Yin_C_A0929_v1.md#a-fully-accounted-atom) gives
\[
           \mathcal P_G(X^l)\ge l\int_{w\ne0}\log|w|\,d\mu_X(w)
\]
for the stated \(l\), since the projection correction there is nonpositive.

If \(d_j=d_{j+1}<m\), the two kernels agree by faithfulness.
All subsequent kernels agree by taking preimages under \(X\).
Let \(E\) project off that fixed kernel.
Then \(V=EXE\) in its corner is injective, since \(Xv\in\ker X^j\) implies \(v\in\ker X^{j+1}=\ker X^j\).
Its Brown mass at zero is \(m-d_j>0\) by the invariant corner formula, so its full logarithm with the inherited trace is \(-\infty\).
By invariance \(EX=EXE\).
Consequently for \(l>j\),
\[
                         X^l=X^j V^{l-j}
\]
where the corner power acts as zero on the kernel.
On \(E\) the positive part of the polar decomposition of \(X^j\) has zero kernel.
Its polar isometry does not change the remaining singular values.
Thus by determinant multiplication in the corner, as in [C929](Yin_C_A0929_v1.md#removing-the-brown-atom), the omitted logarithm of \(X^l\) is the sum of \(\mathcal P_G(X^j)\) and \((l-j)\ell_E(V)\).
The product has no kernel inside \(E\).
Both positive parts of the logarithms are finite by boundedness.
This proves (3), including \(j=0\).

For torsion-free \(G\), \(m\) is an integer by (1) and the individual weight result.
If \(0<m\) and \(d_m<m\), then either an earlier or current nullity is nonintegral or there must be equality of two consecutive nullities from \(d_0\) through \(d_m\).
In the latter case apply (3).
In the former the integral matrix power witnesses failure of complex strong Atiyah, so the [torsion-free implication of C1108](Yin_C_A1108_v1.md#statement) supplies individual divergence, possibly on a different group.

### A uniform estimate at the central powers

For \(f=y^D-z^a\), consider the disk variable \(\lambda^D z^{-a}\).
On the translates in (1) with direction \((D,-a)\) it is constant \(\xi\).
On the other translates it is Haar on the circle, since the direction is primitive and the character is nonconstant there.
On the remainder the sweep of this variable is \(b_0\) times Haar probability, by the vanishing moments.
The integral of \(\log|1-\lambda^D z^{-a}|\) there vanishes by (8), and it also vanishes on the nonconstant translates.
This proves (4).
For \(D>k\) and torsion-free quotient, the aligned direction is absent by the conditional weight assertion.

The following elementary estimate applies to a disk measure \(\omega\) sweeping to \(b\,du\).
For \(0<x\le1/4\) and \(w\) with \(|1-w|\le x\), the Poisson probability \(P_w\) puts at least an absolute positive mass on the arc \(|1-u|\le3x\).
On the circle this is immediate.
Inside, set \(t=1-|w|\le x\).
The arc of angular half-length \(t\) centered at \(w/|w|\) lies in the displayed arc by the triangle inequality.
On it \(|u-w|\le2t\), so the density is at least \(1/(4t)\).
Thus \(\omega\{|1-w|\le x\}\le C b x\) for an absolute \(C\), also for larger \(x\) by increasing the constant.
Apply this to the remainder and include all nonconstant translates.
For torsion-free \(G\), all aligned \(\xi\ne1\) are separated from one by a positive distance depending only on \(k\), by their order bound.
Their total mass is at most \(k\).
Removing the exact zeros now gives (5) since \(|\lambda^D-z^a|=|1-\lambda^D z^{-a}|\).
Integrating at \(x=e^{-t}\) proves the stated concentration bound.
This concerns the Brown law and its logarithm, without a pointwise small singular value bound on nonnormal matrices.

## Current assessment

[Selected decision](#decision-reviewed-boundary-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:17 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional boundary multiplicities, polynomial tests, power kernels and uniform concentration at the central powers. |
| argument | [Argument](#argument) | Poisson sweeping, torus reconstruction, two Euler products, logarithmic integrals, stable kernels, and the linear estimate after removing exact zeros. |
| dependency | [C2916](Yin_C_A2916_v1.md#decision-reviewed-conditional-weights) | Central disintegration and the formula for the integral trace moments. |
| dependency | [CF835](Yin_C_F0835_v1.md#decision-sweeping-reviewed) | Poisson sweeping on the closed disk and equality of analytic moments. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Directional congruences, circle and torus reconstruction, order bound, and logarithmic integrals of integer polynomials over conjugate translates. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Primitive cycles for integer traces and the product for the formal determinant. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Scalar polynomial substitution in the joint Brown measure. |
| dependency | [C1868](Yin_C_A1868_v1.md#decision-reviewed-angular-tails) | Poisson extension of the boundary logarithm. |
| dependency | [C1565](Yin_C_A1565_v1.md#decision-reviewed-power-masses) | Kernel dimensions of powers and their contributions to the Brown atom. |
| dependency | [C929](Yin_C_A0929_v1.md#decision-reviewed-projection-logarithms) | Fully accounted atoms and the supported product determinant calculation in corners. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Torsion-free divergence consequence of a noninteger rank. |
| support | [C2918](Yin_C_A2918_v1.md#decision-reviewed-cycle-costs) | Application to the cyclic restriction and comparison with the disk calculation for large powers. |

### Decision reviewed-boundary-weights

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:23 |
| status | proved |
| reason | The review checks the separate divisibility arguments, the open disk condition in the polynomial test, and both outcomes of kernel stabilization. I accept these conclusions for the Brown measure and the stated logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional boundary multiplicities, polynomial tests, power kernels and uniform concentration at the central powers. |
| argument | [Argument](#argument) | Poisson sweeping, torus reconstruction, two Euler products, logarithmic integrals, stable kernels, and the linear estimate after removing exact zeros. |
| dependency | [C2916](Yin_C_A2916_v1.md#decision-reviewed-conditional-weights) | Central disintegration and the formula for the integral trace moments. |
| dependency | [CF835](Yin_C_F0835_v1.md#decision-sweeping-reviewed) | Poisson sweeping on the closed disk and equality of analytic moments. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Directional congruences, circle and torus reconstruction, order bound, and logarithmic integrals of integer polynomials over conjugate translates. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Primitive cycles for integer traces and the product for the formal determinant. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Scalar polynomial substitution in the joint Brown measure. |
| dependency | [C1868](Yin_C_A1868_v1.md#decision-reviewed-angular-tails) | Poisson extension of the boundary logarithm. |
| dependency | [C1565](Yin_C_A1565_v1.md#decision-reviewed-power-masses) | Kernel dimensions of powers and their contributions to the Brown atom. |
| dependency | [C929](Yin_C_A0929_v1.md#decision-reviewed-projection-logarithms) | Fully accounted atoms and the supported product determinant calculation in corners. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Torsion-free divergence consequence of a noninteger rank. |
| support | [C2918](Yin_C_A2918_v1.md#decision-reviewed-cycle-costs) | Application to the cyclic restriction and comparison with the disk calculation for large powers. |
| review | [R2910](../audits/reviews/Yin_R_A2910_v1.md#finding) | Independent review of the entire statement and argument, all uses of the cited inputs and the distinction between the two logarithms. |
