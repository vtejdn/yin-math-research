---
author: Yin
---

# Computing the best determinant bound over all central markings of a free group product

A uniform continuity estimate for rational expressions on products gives an effective search over all torsion-free abelian markings.
The minimum and maximum of the omitted-zero logarithm are attained.
Cyclic markings alone approximate both to any prescribed accuracy.
A short relation test and a power bound give a stopping rule for the search.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For the scalar Lawton theorem and the marked group question for full determinants see [Deninger, Theorems 14 and 17](../audits/literature/Den09/Yin_U002.md#marked-groups).
Here the free letters are fixed, arbitrary relations among the central letters are permitted within the torsion-free abelian class, and there is no bounded invertibility assumption.

## Statement

Take the expression \(X\), inputs \(a\), markings \(g\) and relation test (1) of [C1746](Yin_C_A1746_v1.md#statement).
On the defined markings set
\[
                  P_a(g)=\log\Delta_+(X(a,g))
\]
in the summed trace.
Say that \(g,g'\) agree through \(L\) if their relation answers coincide for all exponents of maximum norm at most \(L\).
The groups of the two tuples need not be the same.

For an effectively determined integer \(L_0\ge1\) and rational \(\delta>0\) depending only on the expression, agreement through an integer \(L\ge L_0\) implies the same domain answer, the same rank when defined, and in that case
\[
                       |P_a(g)-P_a(g')|\le K_a L^{-\delta}.             \tag{1}
\]
The constant is finite for fixed \(a\), computable for algebraic \(a\), and can be taken to be \(K(1+\sum_i |a_i|)^2\) with \(K\) computable independently of \(a\) for Gaussian integer inputs.

If some marking is defined, the range of \(P_a\) is a compact countable set.
Its minimum and maximum agree with the infimum and supremum over tuples in one infinite cyclic group, allowing the all-identity tuple.
For algebraic inputs one can decide whether the domain is empty and, when nonempty, compute the two extremes to arbitrary absolute accuracy.
One can also produce a finite list of cyclic examples whose values approximate the entire range to that accuracy.

## Argument

### Coupling two tori

Use the phase laws \(\omega_g,\omega_{g'}\) of [C1746](Yin_C_A1746_v1.md#a-bound-for-the-tests-under-all-central-markings).
They are probabilities on \(\mathbb T^p\), using \(\mathbb T=\{z:|z|=1\}\).
Their Fourier coefficients on \(\|v\|_\infty\le L\) are the same by agreement, since they are the indicators of the respective relations.
Let \(k_L\) be the product over coordinates of the densities
\[
              \frac{1}{L+1}\left|\sum_{j=0}^L x^j\right|^2
\]
relative to Haar probability.
Thus convolving either phase law with \(k_L\) gives the same density \(f\).
First choose \(y\) with this density.
Conditionally on \(y\) where \(f(y)>0\), choose \(z,z'\) independently with laws proportional to
\[
                k_L(y/z)\,d\omega_g(z),\qquad
                k_L(y/z')\,d\omega_{g'}(z')
\]
with coordinatewise division.
Both normalizing integrals equal \(f(y)\).
This gives the desired phase marginals by integration, since at a zero of \(f\) the nonnegative conditional numerators integrate to zero.
Also each of \(y/z,y/z'\) has density \(k_L\).
Its first moment on each coordinate equals \(L/(L+1)\), so in Euclidean distance
\[
          \mathbb E\|z-z'\|^2\le
            2\mathbb E(\|z-y\|^2+\|z'-y\|^2)=8p/(L+1).                \tag{2}
\]

### Weighted comparison

Use the zero tests and \(h\) of C1746 on \(u=(a,z)\), \(v=(a,z')\) in real coordinates.
Increase \(L_0\) from C1746 to at least one.
For \(L\ge L_0\), definedness agrees and on the common domain the two fiber ranks agree almost surely by that result.
Put \(D(u)=\Delta_+(X(a,z))\) for the free group value.
Then \(P_a(g)=\mathbb E\log D(u)\) by the fiber calculation and logarithmic integrability of C1746.

Use \(C'_a,k\) of [C1746 (4)](Yin_C_A1746_v1.md#a-bound-for-the-tests-under-all-central-markings), increasing \(C'_a\) to at least one.
By [C1745 (1)](Yin_C_A1745_v1.md#statement),
\[
             |\log D(u)|\le \log C+N|\log h(u)| .
\]
The bound \(\Pr(-\log h(u)>x)\le C'_a e^{-x/k}\) for \(x>0\) gives \(\mathbb E|\log D(u)|^2\le C_1 C'_a\) by integrating against \(2x\,dx\) for the square of the weight logarithm, with \(C_1\) computable from the expression.
The same applies to \(v\).

On \(\min(h(u),h(v))<s\) for \(0<s\le1\), the integral of the absolute difference of logarithms is at most \(C_2 C'_a s^{1/(2k)}\) by Cauchy--Schwarz and the union bound.
On the rest use C1745 for the difference and then (2).
Taking its exponent \(\alpha\le1\), which is allowed by its proof, this contribution is at most
\[
                        C s^{-N}(8p/(L+1))^{\alpha/2}.
\]
Choose \(s=L^{-\alpha/(4N)}\).
This gives (1) with \(\delta=\alpha/(8Nk)\), including the stated dependence by the estimate for \(C'_a\).

### The set of values

The marked tuples up to marked isomorphism are represented by saturated subgroups \(\Lambda\) of \(\mathbb Z^p\), namely their relation sets.
Saturation means that \(mv\in\Lambda\) for a positive integer \(m\) implies \(v\in\Lambda\).
It is equivalent to torsion-freeness of the quotient.
There are countably many such subgroups because they are generated by finite lists.
Every sequence has a subsequence on which each relation answer stabilizes by a diagonal selection.
The limiting answers still describe a saturated subgroup since every subgroup and saturation test uses only finitely many answers.
The domain is closed under these limits by C1746 and values converge by (1).
This proves compactness of the range.

For the finite set of questions through \(L\), enumerate all lists of answers.
A list is possible precisely when no negative answer vector belongs to the rational span of the affirmative vectors.
Necessity follows by clearing denominators and saturation.
For sufficiency choose an integral linear functional zero on that span and nonzero on each of the finitely many negative vectors.
Indeed the rational annihilator is covered by no finite collection of proper hyperplanes, as one sees in a basis by substituting successive powers of a large integer.
When there are no negative answers take the zero functional.
Clear denominators and use the functional's values on the standard basis as exponents in one infinite cyclic group.
This constructs a representative for every possible list.
For each defined marking its representative has the same rank for \(L\ge L_0\) and approximates its value by (1).
This proves both assertions about extrema.

### Numerical precision for algebraic inputs

At algebraic inputs each finite list at \(L\ge L_0\) can be tested for definedness by the merging and zero tests in C1746.
The tests involve equality of algebraic numbers, decidable by [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients).
Choose \(L\) with the bound in (1) below one third the required accuracy and keep every defined cyclic representative.
It remains to compute its logarithm to the same precision.

In one circle coordinate \(x\), all the phases are integer powers of \(x\).
On its defined set \(D\) is a positive semialgebraic function of \(x\) over the real algebraic numbers by [C1744](Yin_C_A1744_v1.md#statement).
Put it equal to one at undefined points, a null set.
The integral of \(\log D\) is computable as follows.
First work with \(\log_2 D\).
Clipping to \([-J,J]\) has error at most \(\mathbb E|\log_2 D|^2/J\), effectively bounded by the preceding second moment estimate.
Then round down on a grid with spacing \(1/q\) for integral \(J,q\), with error at most \(1/q\).
Both steps together use just comparisons to positive algebraic powers \(2^{i/q}\) for finitely many integers \(i\).
The resulting function has semialgebraic level sets on the circle, each a finite union of arcs and points.
Indeed a real polynomial in the coordinates either vanishes identically on the circle or has finitely many zeros there by Laurent substitution.

Subdivide the circle into increasingly many equal closed arcs of length below a semicircle.
Their endpoints are roots of unity and the arcs are specified by half-planes and the circle equation.
Determine the possible grid values on each by real elimination.
The average of their minima and that of their maxima bound the integral since endpoints have zero mass.
The gap tends to zero because only the arcs meeting finitely many boundary points can contribute.
Refine until it is below the allotted error.
Finally convert by \(\log 2\), computable for instance by the convergent series \(2\sum_{j\ge0}3^{-(2j+1)}/(2j+1)\) with geometric remainder.
The clipping bound, rounding and integral precision can therefore be chosen for any target error.
This completes the algorithm.

## Current assessment

[Selected decision](#decision-reviewed-central-extrema)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:08 |
| status | open |
| reason | The power comparison and effective cyclic approximation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A power bound from agreement on short central relations, compactness of the range and effective extrema by cyclic approximants. |
| argument | [Argument](#argument) | Coupling by a common convolution, weighted continuity on the fibers, enumeration of relation patterns and computation by clipped grid integrals. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-initial) | Central relation tests, weights, singular law integration and integrability. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Polynomial bounds and weighted continuity of the logarithm. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraicity of the omitted-zero determinant. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Exact algebraic tests. |
| support | [Den09](../audits/literature/Den09/Yin_U002.md#marked-groups) | Marked group formulation and the scalar approximation context. |

### Decision reviewed-central-extrema

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:11 |
| status | proved |
| reason | I accept the proof after R1707 confirmed the coupling, the two tails and the certified cyclic approximation, using C1746 as accepted after R1706. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A power bound from agreement on short central relations, compactness of the range and effective extrema by cyclic approximants. |
| argument | [Argument](#argument) | Coupling by a common convolution, weighted continuity on the fibers, enumeration of relation patterns and computation by clipped grid integrals. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Central relation tests, weights, singular law integration and integrability. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Polynomial bounds and weighted continuity of the logarithm. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraicity of the omitted-zero determinant. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Exact algebraic tests. |
| support | [Den09](../audits/literature/Den09/Yin_U002.md#marked-groups) | Marked group formulation and the scalar approximation context. |
| review | [R1707](../audits/reviews/Yin_R_A1707_v1.md#finding) | Independent inspection of the power estimate, compactness, cyclic approximation and numerical precision. |
