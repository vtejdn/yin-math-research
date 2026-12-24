---
author: Yin
---

# Area and arclength densities of the residual Brown measure

## Finding

At 2026-12-24T19:15 UTC I independently checked the full statement and argument of [C1749 v1 through its initial decision](../../claims/Yin_C_A1749_v1.md#decision-initial) for Yin.
I worked in a separate agent context with no part in the proof development.
I read the fixed proposal and then its mathematical inputs, without proposer discussion, defenses or prior findings on C1749.
I find the geometric result valid under either hypothesis and the Brown measure conclusion valid subject to separate acceptance of the unchanged C1748 input specified below.

### Regularity and boundary limits

The sign argument works for boundaries as well as sets of empty interior since membership is locally constant wherever the defining nonzero polynomials stay nonzero.
For a graph over an open set the polynomial relation must involve the value variable.
Away from the excluded denominators and leading coefficients, the two divisibilities preserve its root set upon taking the square-free part.
The nonzero discriminant makes the ordered real roots locally analytic, and deleting the choice boundaries makes the selected root locally fixed.
The change of vertical direction for the plane curve also leaves finite fibers at exceptional abscissas because the original leading coefficient in height is constant and nonzero.

The fiber argument gives a unique bounded limit for each compressed function.
On the closed balls the bounds for all small positive heights define closed sets by intersection, with the height range independent of the base point.
The nested ball argument gives a dense set of points having a neighborhood and a common height bound for each tolerance.
Continuity of the limiting function there implies joint continuity at height zero.
Real elimination makes the failure set semialgebraic, so its empty interior suffices to exclude it by one polynomial.
Compactness then gives uniform convergence on compact subsets.
For the gradient family, saturation at either endpoint on an open set would force the integrated derivative on an interior coordinate segment to diverge despite finite endpoint limits.
On the remaining boxes the compressed limits stay away from both endpoints on compact sets, allowing inversion and passage to the limit along each coordinate segment.

### Singular part

The regular density is nonnegative and locally integrable up to the excluded curve by the finite measure bound.
On a compact subinterval the neighboring graphs leave room for a strip containing no other branch.
For the region above the shifted graph, outward normal times arclength is \((\phi',-1)\,dx\).
Integrating the divergence of \(U\nabla\psi-\psi\nabla U\) therefore gives exactly (2), and the lower region reverses both signs.
An interval of infinite one-sided limits would contain a smaller interval of uniform divergence of fixed sign after the finite cuts.
The nonnegative test has shifted integral bounded below by a positive constant there, contradicting the bounded area and test-derivative terms on that side alone.
Thus no cancellation between opposite divergences is needed.

With finite locally uniform traces the terms containing the common boundary value of \(U\) cancel.
The remaining measure is \((F_0^+-F_0^-)\,dx\) for \(2\pi\sigma\), giving the stated arclength factor and sign.
Continuity gives pointwise nonnegativity on each open arc.
Only finitely many points escape these local computations and atomlessness removes them.
Taking the closure of the positive loci includes the support at endpoints even for unbounded arcs.

### Determinants, effectivity and sources

In C1748 the residual potential is \(V+(q/2)\log(1+|z|^2)\), so its exponential is positive semialgebraic and its Laplacian uses the summed mass convention.
Formula (4) there gives the quotient off the atoms, with the constant one for an empty residual block.
Continuity uniquely fills the missing values.
The C1744 rank tests apply to the shifts and their \(k\)-th powers, and subtracting each rank from \(k\) gives the required kernel trace.
The proposed root isolation terminates since the distinct roots are finite and admit disjoint rational isolating intervals.
Testing the coordinate pairs retains exactly the desired points.
The algebraic rotations, graph derivatives, boundary limits, finite subdivisions and closure all admit the claimed real algebraic descriptions.

I found no missing substantive source input.
I used the accepted determinant and rank results of C1744 with its selected review and the recorded inspection of Coste's Theorems 1.9 and 2.6 and rational coefficient remark.
I did not re-audit the original literature or assess C1748's tensor costs or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1749 statement](../../claims/Yin_C_A1749_v1.md#statement) | Both geometric hypotheses, the entire Brown decomposition, support and effective descriptions. |
| [Finding](#finding) | [C1749 argument](../../claims/Yin_C_A1749_v1.md#argument) | All four sections, including the boundary argument, signs and integrability in (2), exceptional points, determinant quotient and root isolation. |
| [Finding](#finding) | [C1748 initial decision](../../claims/Yin_C_A1748_v1.md#decision-initial) | Part 1, factorization (4), residual potential and distributional Laplacian with summed trace, conditional on separate acceptance. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Parameterized full determinants and ranks for the defined square expression, its scalar shifts and their powers. |
| [Finding](#finding) | [Coste](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Real quantifier elimination with parameters and effective tests for algebraic inputs, including limits, derivatives, projections and closure. |
