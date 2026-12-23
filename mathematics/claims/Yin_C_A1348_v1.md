---
author: Yin
---

# From finitely many bounds on scalar polynomials to a finite test for every rank drop

Suppose an estimate for the logarithmic determinant of a polynomial matrix in commuting parameters costs only the logarithms of a fixed finite list of real polynomial values.
The rank can then change only in finitely many prescribed ways across the whole family of operators.
In fact tests of vanishing of **holomorphic** polynomials with algebraic coefficients suffice.
The coefficients of the operator matrix do not have to be algebraic.
The determinant assumption concerns the family including its parameter dependence.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It prepares the use of [C1345 v2](Yin_C_A1345_v2.md#a-sequence-of-graphs) with varying scalars.
It uses [C128](Yin_C_A0128_v1.md#statement) for closedness at each rank threshold and differs from the [arithmetic separation in C1272](Yin_C_A1272_v1.md#a-finite-list-for-all-low-ranks) in both the premise and the conclusion.

## Statement

### Uniform rank tests

Let \(X_j(z)\) be a family of rectangular matrices of one fixed shape, polynomial in the \(p\) commuting complex variables \(z\) with bounded operator coefficients in finite von Neumann algebras with faithful normal tracial states.
Use the sum of the trace on matrix diagonals for the rank \(r_j\) and for the integral \(\mathcal P_j\) of the logarithm on the positive singular values omitting the kernel.
Here \(j\) ranges over any index set.
For a finite set \(\mathcal B\) of nonzero polynomials in \(2p\) variables over \(\mathbb Z\), write \(x=(\operatorname{Re}z,\operatorname{Im}z)\) and set
\[
  H_{\mathcal B}(z)=1+\log\max(1,\|x\|_\infty)
          +\sum_{b\in\mathcal B,\ b(x)\ne0}|\log|b(x)|| .
\]
An empty tuple has norm zero.
Assume
\[
               \mathcal P_j(X_j(z))\ge -C H_{\mathcal B}(z)         \tag{1}
\]
for some finite \(C>0\), every \(j\) and every \(z\in\mathbb C^p\).

Then there is a **finite** collection of complex algebraic sets defined over \(\overline{\mathbb Q}\) that contains
\[
                        \{z:r_j(X_j(z))\le c\}                      \tag{2}
\]
for every real \(c\) and every \(j\), as a member of the collection.
Consequently the zero pattern on a single finite list of polynomials in \(\overline{\mathbb Q}[z]\) determines the rank for each \(j\).
Which rank is assigned to a pattern may depend on \(j\).
No rank denominator is required.
For this result it suffices to have a finite constant in (1) depending on \(j\), with the same \(\mathcal B\).

### Ranks at moving parameters

Now take a sequence, with the common \(C\) in (1), and assume \(X_j(z)\) is given by one fixed polynomial matrix in \(z\) and a fixed number of noncommuting letters and their adjoints.
Assume the evaluated letters are uniformly bounded in norm and converge in joint star moments along a nonprincipal ultrafilter \(\omega\) to a tuple in a finite von Neumann algebra with a faithful normal tracial state.
Write \(X(z)\) for the corresponding limiting polynomial.
For arbitrary complex tuples \(z_j\) let \(z_\omega\) be their image in the field ultrapower \(\mathbb C^\omega\), using equality on a set in \(\omega\).
For any field embedding \(\iota\) of \(\overline{\mathbb Q}(z_\omega)\) in \(\mathbb C\) fixing the algebraic numbers,
\[
                 \lim_\omega r_j(X_j(z_j))
                           =r(X(\iota z_\omega)).                  \tag{3}
\]
The right side uses the limiting trace with the same matrix normalization.
No compatibility with complex conjugation is needed on the scalar parameters.
When there is a common positive integer denominator for these ranks at the sites, equality with the right side already holds on a set in \(\omega\).
There is no bound required on the norms of the \(z_j\).

## Argument

### Continuity within a zero pattern

For fixed \(j\) divide the real coordinate space according to which members of \(\mathcal B\) vanish.
Around each point, on its own part, (1) is locally bounded below because the nonvanishing values stay away from zero there.
The matrix norms are locally bounded as well.
Hence the negative part integral on the positive singular values stays locally bounded, say by \(D\).
For \(0<u<1\) the trace on \((0,u]\) is then at most \(D/|\log u|\).
Integrating the continuous function \(s\mapsto\min(1,s/u)\) on the singular values therefore approximates rank uniformly there, with error at most this bound.
The integrals are continuous by norm continuity of the polynomial and continuous functional calculus on a common compact interval.
This proves continuity of rank within the part.

Each part has finitely many connected components by [Coste, Theorem 2.23](../audits/literature/Cos00/readme.md#components-of-a-semialgebraic-set).
Indeed its tests are real polynomial equalities and nonvanishings.
On a connected component rank must be constant.
Otherwise its image includes a nondegenerate interval.
Strictly decreasing attained ranks in this interval give an infinite strictly descending sequence of closed algebraic sets (2) by [C128, interpolation](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).
This is impossible by Noetherianity of the polynomial ring in the finite set of complex variables, as in [The Stacks Project, Tag 00FO](https://stacks.math.columbia.edu/tag/00FO).
This use of the Hilbert basis theorem is at the [checked finite polynomial algebra scope](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras).
The finite partition by components is independent of \(j\).
Consequently only finitely many sets (2) can occur.

### Algebraic points and the uniform list

Each component has dense real algebraic coordinate points in the ordinary topology.
Here are details to keep track of the ground field.
At a given point \(x\) of the real part under consideration choose a transcendence basis \(t\) from its coordinates over \(\mathbb Q\).
Use [The Stacks Project, Tag 030N](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) on the finite separable extension \(\mathbb Q(x)/\mathbb Q(t)\).
Write the coordinates as polynomials in a real primitive element \(u\) over \(\mathbb Q(t)\).
Allow \(u=0\) for the trivial extension.
Its monic minimal polynomial has nonzero derivative in the last variable at \((t,u)\).
On a sufficiently small ball around \(t\) the coefficients are defined and that simple real root continues continuously as a real root.
Indeed choose a small interval about it with opposite endpoint signs and derivative bounded away from zero throughout, and keep both properties after the perturbation.
The root is unique there and continuous by compactness of the interval.

After substitution, each polynomial in the given vanishing list is divisible by the minimal polynomial in \(\mathbb Q(t)[U]\).
All the resulting identities persist on a smaller ball because the basis is algebraically independent, and only finitely many denominators have to stay nonzero.
Nonvanishings persist by continuity.
Thus the points produced on that ball lie in the same component by connectedness.
A sequence of rational base values tending to \(t\) gives the promised algebraic points.
If the basis is empty the point itself is algebraic.

In particular the complex algebraic points of (2) are dense there.
For each fixed degree bound, the coefficient vectors of the polynomials vanishing on (2) are the solutions of the evaluation equations at its algebraic points.
A finite subset of these equations has the same span by finite dimensionality.
Therefore the solution space has a basis over \(\overline{\mathbb Q}\) after extending scalars to \(\mathbb C\).
Apply this at a degree bound covering a defining list, which exists by Noetherianity.
This gives a finite defining list over \(\overline{\mathbb Q}\) for each of the finitely many sets.
Their union of lists suffices for all rank tests.

### Moving scalars

Put \(w=\iota z_\omega\).
Every test polynomial on the common list vanishes on \(w\) exactly when it vanishes on \(z_j\) on a set in \(\omega\).
This uses only injectivity of the field map and the fixed algebraic coefficients.
There are finitely many tests, so on one set in \(\omega\) the rank of \(X_j(z_j)\) equals that of \(X_j(w)\).

At this fixed \(w\) the singular laws converge weakly along \(\omega\).
Indeed the squared singular values have convergence of polynomial integrals and a common compact spectral bound, so uniform approximation and the continuous square root suffice.
The bound at this one point in (1) is uniform, and the same norm bound controls the positive parts of the logarithms.
Thus the continuous rank approximations used above have error tending to zero uniformly over the sequence.
For the limiting law the approximations tend to its rank by bounded convergence.
This proves (3), and a finite list of possible ranks makes equality exact on a set in \(\omega\).

I use the cited statements of Coste and The Stacks Project at the indicated scopes.
I checked the component argument on the cited page and the two algebraic statements, without a new full proof audit of the sources.

## Current assessment

[Selected decision](#decision-reviewed-uniform-rank-loci)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T02:21 |
| status | open |
| reason | The uniform list, its algebraic coefficients and the transfer at moving parameters await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), simultaneous list, changing constants in the first part, and moving scalars in the second part. |
| argument | [Argument](#argument) | Continuity, finiteness of the components, density and field of definition, rank on a sequence. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Every sublevel of the rank of a polynomial in complex commuting parameters is algebraic. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#components-of-a-semialgebraic-set) | Theorem 2.23 for the finite partition at real polynomial zero tests. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity for a polynomial ring over a field. |
| dependency | [The26b on finite extensions](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element for the finite separable extension in the density argument. |
| support | [C1272](Yin_C_A1272_v1.md#a-finite-list-for-all-low-ranks) | Comparison with separation at a fixed rank gap. |

### Decision reviewed-uniform-rank-loci

| Field | Value |
| --- | --- |
| date | 2026-12-23T02:24 |
| status | proved |
| reason | I accept both conclusions. Within each connected component the continuous rank has algebraic sublevels and must be constant, which gives one finite collection before the moving parameters are evaluated. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), simultaneous list, changing constants in the first part, and moving scalars in the second part. |
| argument | [Argument](#argument) | Continuity, finiteness of the components, density and field of definition, rank on a sequence. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Every sublevel of the rank of a polynomial in complex commuting parameters is algebraic. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#components-of-a-semialgebraic-set) | Theorem 2.23 for the finite partition at real polynomial zero tests. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity for a polynomial ring over a field. |
| dependency | [The26b on finite extensions](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element for the finite separable extension in the density argument. |
| support | [C1272](Yin_C_A1272_v1.md#a-finite-list-for-all-low-ranks) | Comparison with separation at a fixed rank gap. |
| review | [R1303](../audits/reviews/Yin_R_A1303_v1.md#finding) | Independent verification of the full statement and argument, including algebraic density and the distinction between the varying and uniform constants. |
