---
author: Yin
---

# Area, arcs and atoms for Brown measure over the free division ring

The determinant of a free group rational matrix can be described by real polynomial tests.
This also gives a finite description of its Brown measure, including singular parts on curves.
An issue in using the Laplacian is that the gradient on either side of an exceptional curve might be unbounded.
A finite measure as Laplacian forces finite normal limits except at finitely many points.

I obtained the argument on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It describes the laws entering the [tensor determinant formula in C1513](Yin_C_A1513_v1.md#companion-formula).

## Statement

For a defined square rational expression \(X\) in the generators of a free group as in [C1748](Yin_C_A1748_v1.md#statement), use the summed trace for its Brown measure \(\mu_X\).
There is a decomposition
\[
             \mu_X=\sum_{\lambda\in E}m_\lambda\delta_\lambda
                    +\frac{1}{2\pi}f\,dA
                    +\frac{1}{2\pi}\sum_{j=1}^l g_j\,ds_j .               \tag{1}
\]
The finite atomic part is that of C1748.
Here \(dA\) is ordinary planar area.
Off a proper real algebraic subset of the plane, \(f\) is a nonnegative real analytic semialgebraic function.
Each \(ds_j\) is arclength on an open real analytic semialgebraic arc lying in that subset, with a nonnegative real analytic semialgebraic density \(g_j\).
Arcs may be unbounded and can be taken pairwise disjoint and disjoint from the atoms.
There is no other part.
The support is semialgebraic.
For complex algebraic scalar inputs one can compute semialgebraic descriptions over the real algebraic numbers of the support, the atoms with multiplicities, the a.e. density \(f\), and the arcs and densities \(g_j\).

The geometric assertion about the two nonatomic terms also holds for any continuous \(U\) on the plane with distributional Laplacian \(2\pi\sigma\) for a finite nonnegative atomless measure \(\sigma\), under either of these conditions.

* The function \(U\) is \(C^1\) off a proper real algebraic subset with semialgebraic first derivatives there.
* The function \(U\) is a pointwise finite limit of \(C^1\) functions \(U_t\) as \(t\downarrow0\), with gradients jointly continuous and semialgebraic in position and \(0<t<1\).

In the geometric assertion use \(\sigma\) in place of \(\mu_X\), without an atomic term.

## Argument

### Elementary properties of the functions used below

Use [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) for semialgebraic sets and functions.
Limits, derivatives on their domains and continuity tests are first-order conditions on the given graphs.
Any semialgebraic set with empty interior lies in the zero set of a nonzero polynomial.
Take the product of the nontrivial polynomials in a quantifier-free description, since all signs are locally constant wherever the product is nonzero.
In one real variable such an exceptional set is finite.

On an open semialgebraic domain a real semialgebraic function is real analytic off a proper algebraic set, even if continuity was not assumed.
Indeed the graph satisfies a nonzero polynomial relation by the preceding observation.
View it as a polynomial in the function variable over the rational function field in the base coordinates.
It has positive degree on a nonempty domain.
Pass to the square-free part, excluding the zeros of finitely many nonzero base polynomials so that denominators, leading coefficient and discriminant do not vanish and the new relation holds.
For the last condition one can clear denominators in divisibilities in both directions, taking a sufficiently high power of the square-free part in one direction.
The simple real roots in increasing order are locally analytic by the implicit function theorem and continuity of polynomial roots.
Their number is locally constant and the choice of a particular ordered root is a semialgebraic condition.
Exclude the boundaries of these finitely many choice sets, each contained in an algebraic zero set by the same sign argument.
This proves the assertion.

We will use the following boundary observation in one and two base dimensions.
Suppose \(B(x,t)\) is a bounded continuous semialgebraic scalar function on the part above an open semialgebraic domain \(O\) with \(0<t<b(x)\), for a positive continuous semialgebraic \(b\).
It has a limit \(B_0(x)\) for every \(x\in O\) as \(t\downarrow0\).
Indeed if a level lies strictly between the lower and upper limits, both strict inequalities would occur arbitrarily close to zero in a single fiber.
This is impossible for two disjoint finite unions of points and intervals.
Moreover \(B\) extends continuously by this limit away from a proper algebraic subset of the base.

To prove the last assertion, first remove an algebraic set so \(B_0\) is continuous.
On any smaller open ball with closure in the remaining domain fix an integer \(j\ge1\).
The closed sets on the closed ball given by
\[
            |B(x,t)-B_0(x)|\le 1/j\qquad(0<t<1/m)
\]
for all sufficiently large integers \(m\) with \(1/m<\min b\) cover that ball as \(m\) varies.
The union of their interiors is dense in the open ball.
Otherwise a smaller closed ball of positive radius could be covered by countably many closed sets with empty relative interior, contradicted by nesting closed balls of positive radius successively avoiding each set.
The intersection of these dense open unions over \(j\) is dense by the same nesting argument.
At its points the extension is continuous by continuity of \(B_0\).
Failure of continuity of the extension is semialgebraic, hence lies in a proper algebraic subset by empty interior.
This gives the observation, including uniform convergence on compact subsets of the remaining domain.

### Regular regions

Under the second hypothesis on \(U\), apply the boundary observation to each component \(F(x,t)\) of the gradient, compressed by the function \(v\mapsto v/(1+|v|)\).
The limiting compressed value cannot equal \(1\) or \(-1\) on a nonempty open set.
Otherwise on a closed segment of positive length parallel to the corresponding coordinate in that open set, chosen off the exceptional algebraic set, the derivative would diverge uniformly with the same sign.
This contradicts convergence of the two endpoint values of \(U_t\).
The loci of these two limiting values are semialgebraic, so remove another proper algebraic set.
The gradients then have locally uniform finite limits with semialgebraic components.
Integration on coordinate segments in small boxes identifies the limits with the continuous first derivatives of \(U\).
Thus the first hypothesis holds.

Now remove further algebraic sets so both first derivatives are real analytic.
On the remaining open set the Laplacian
\[
                                f=\partial_{xx}U+\partial_{yy}U
\]
is real analytic and semialgebraic.
It gives \(2\pi\sigma\) there as a density by distributional differentiation and is nonnegative by continuity.

The union of the excluded sets can be enlarged to the zero set of a nonzero polynomial \(P(x,y)\).
It consists of finitely many disjoint open analytic semialgebraic arcs and finitely many further points.
Here are details allowing a change of orthonormal coordinates.
For nonconstant \(P\) choose a vertical direction where its leading homogeneous part does not vanish.
Then the leading coefficient in \(y\) is a nonzero constant.
Take its square-free part over \(\mathbb R(x)\) as above.
There are only finitely many exceptional abscissas, and on each complementary interval the real roots give ordered analytic semialgebraic graphs \(y=\phi(x)\).
On the exceptional vertical lines the original polynomial has only finitely many zeros since its leading coefficient is constant.
A constant \(P\) requires no arcs.

### Normal derivatives on an arc

Fix one graph \(y=\phi(x)\) and on each side put
\[
           F^\pm(x,t)=
             (U_y-\phi'(x)U_x)(x,\phi(x)\pm t)\qquad(0<t<b(x)).
\]
Here \(b\) can be taken as the minimum of one and half the distances in height to the neighboring graphs where present.
Apply the one-dimensional boundary observation to both compressed functions.
This gives locally uniform limits after compression, except at finitely many abscissas.

We claim that an infinite uncompressed limit on either side is possible only at finitely many abscissas.
It suffices by semialgebraicity to exclude an interval of such values of one sign.
Take a nonnegative smooth test function \(\psi\) of compact support in a narrow strip about a shorter segment of such an interval, positive at some points of the arc, and avoiding the finitely many exceptions.
Apply Green's identity to the part of the strip above \(\phi+t\) for the plus side, or below \(\phi-t\) for the minus side.
The test function vanishes near the other boundaries.
For instance on the upper part \(\Omega_t^+\) it gives
\[
  \int_{\Omega_t^+}(U\Delta\psi-\psi f)\,dA
    =\int \left[U(\phi'\psi_x-\psi_y)+\psi F^+(x,t)\right]\,dx ,          \tag{2}
\]
where the factors on the right are taken on the shifted graph.
For the lower part use the opposite signs and \(F^-\).
The left side stays bounded by continuity of \(U\) and local finiteness of the measure.
The term with derivatives of \(\psi\) stays bounded too.
But uniform divergence with a fixed sign forces the last integral to diverge since the integral of the shifted test values tends to a strictly positive number.
This contradiction proves the claim.

After a further finite subdivision the limits \(F^\pm_0\) are finite, locally uniform and real analytic semialgebraic.
Add (2) to its lower counterpart and pass to zero, now for an arbitrary compactly supported smooth test in such a strip.
The terms involving \(U\) on the two shifted graphs cancel in the limit by continuity.
On the left the area integrals converge to the integrals off the graph by local integrability.
Thus the remaining part of \(2\pi\sigma\) on the graph has arclength density
\[
                        g=\frac{F^+_0-F^-_0}{\sqrt{1+(\phi')^2}} .
\]
It is nonnegative by positivity of the measure and continuity.
These local identities cover the open arcs and only finitely many omitted points remain, carrying no mass by hypothesis.
The support is the closure of the union of the positive sets of these densities and the area density, hence semialgebraic.

### Application to the determinant

By [C1748](Yin_C_A1748_v1.md#statement) remove the stated atoms and use the continuous residual potential
\[
             U(z)=\int\log|z-u|\,d\sigma(u)
\]
for the remaining Brown measure \(\sigma\).
Its exponential \(D\) is positive semialgebraic, and off an algebraic subset it is analytic by the first step.
There the gradient of \(U\) is \(\nabla D/D\), semialgebraic by differentiation.
The first geometric hypothesis holds and gives (1).
One may cut the arcs at the atoms, which changes neither area nor arclength contributions.
Add the finite atom set to the computed support of \(\sigma\).

For algebraic data, [C1744](Yin_C_A1744_v1.md#statement) determines the finite eigenvalue set and multiplicities of C1748 by rank tests.
A finite semialgebraic set over the real algebraic numbers can be listed by projecting to each coordinate and isolating roots of the nontrivial polynomials in the tests.
For instance isolate the distinct real roots by counting them by first-order tests up to the degree bound and enumerating disjoint rational intervals each containing one until all roots have been accounted for.
The constant polynomials impose only constant conditions.
Away from these points compute
\[
                   D(z)=\frac{\Delta(z I-X)}
                               {\prod_{\lambda\in E}|z-\lambda|^{m_\lambda}},
\]
and take continuous limits at the points.
Thus no effective choices of division ring bases are required.

All the algebraic exceptional sets above are obtained by sign tests, square-free parts, discriminants and real elimination, including the boundary tests by quantified limits.
One can choose a vertical direction by testing integer vectors and normalizing, which uses only algebraic constants.
Ordered roots on intervals and all the remaining one-variable cuts are likewise effective.
Use the first-order definition of closure for the support.
This gives the specified descriptions over the real algebraic numbers.

## Current assessment

[Selected decision](#decision-reviewed-brown-densities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:13 |
| status | open |
| reason | The geometric assertion, the exclusion of extra singular terms and the effective Brown decomposition await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite description of Brown measure with area, arclength and atoms, and the geometric assertion for continuous potentials under either hypothesis. |
| argument | [Argument](#argument) | Semialgebraic limits off exceptional sets, Green's identity for normal traces, analytic arcs and effective extraction from the determinant. |
| dependency | [C1748](Yin_C_A1748_v1.md#decision-initial) | Atomic part and continuous residual Brown potential with semialgebraic exponential. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Effective rank and determinant conditions. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | First-order limit, derivative, projection and closure tests in semialgebraic geometry. |

### Decision reviewed-brown-densities

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:16 |
| status | proved |
| reason | I accept the proof. R1709 confirmed finite normal limits on the cut arcs, the flux calculation and effective recovery, and C1748 has been accepted after R1708. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite description of Brown measure with area, arclength and atoms, and the geometric assertion for continuous potentials under either hypothesis. |
| argument | [Argument](#argument) | Semialgebraic limits off exceptional sets, Green's identity for normal traces, analytic arcs and effective extraction from the determinant. |
| dependency | [C1748](Yin_C_A1748_v1.md#decision-reviewed-free-tensor-costs) | Atomic part and continuous residual Brown potential with semialgebraic exponential. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Effective rank and determinant conditions. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | First-order limit, derivative, projection and closure tests in semialgebraic geometry. |
| review | [R1709](../audits/reviews/Yin_R_A1709_v1.md#finding) | Independent inspection of both geometric hypotheses and the complete Brown decomposition with its effective description. |
