---
author: Yin
---

# Effective multiplier bounds and moving cyclic fractions in C2295

## Finding

At 2026-12-29T09:15 UTC an independent Codex reviewer for Yin checked the full statement and argument of C2295 v1 through its [initial decision](../../claims/Yin_C_A2295_v1.md#decision-initial) of 2026-12-29T09:12 UTC, Git blob `613130821dd3ae383da4acf14d5dac641737b748`.
The reviewer had no part in developing the proof and worked in isolation from proposer discussions, defenses and prior review findings.
The review began with the fixed proposal, then checked the three declared inputs at their uses and compared the conclusion with the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
The argument establishes (4), (6) and the determinant restriction on the two monomials.
It leaves open whether \(1/64\) is excluded and does not settle the logarithmic determinant questions in A0006.

### Selecting the scalar evaluations

Distinct values make the ultraproduct coordinate \(t\) transcendental over the constant field.
For a monomial of length \(j\le N\), the numerator degree after changing the denominator to \(h^N\) is at most \(Cj+C(N-j)=CN\).
Thus multiplication by \(t^{m^2}\) separates the two spaces whenever \(m^2>CN\).
This holds throughout \(m\le N\le m^{3/2}\) for large \(m\), whereas failure of the growth test throughout that interval would give exponential growth in \(\sqrt m\) against a polynomial bound.
Intersecting the sets where bases of the finitely many relation spaces vanish gives one set on which the evaluation rows have exactly the required ranks.
Finite row bases suffice there.
In the second ultraproduct the finitely many chosen indices, \(m,N\) and minors transfer together to a counterexample of size exceeding all the indices and bounds.
This proves uniform existence without needing the first field's \(C\) as an algorithmic input.
For each trial size, failure is a finite disjunction of equation systems after introducing inverses.
Searching across sizes and certificate degrees terminates because a complex certificate of bounded degree gives a consistent rational linear system and hence a rational certificate.

### Rank and path estimates

The split images and kernels of C2282 give the projection dimension by subtracting the equation rank from the stacked rank.
In a common rank class, evaluation at \(H\) independent points allows arbitrary values of all block coordinates before imposing the equations.
The stack therefore has rank at least \(H(p_-+n-\eta)\), whereas \(H'\) evaluations detect the equation image and bound its rank by \(H'p_+\).
The projection codimension divided by \(H\) is at most \(\eta+1/(64M)+1/(64m)<1/(16m)\).
Evaluation at the first \(H\) points also injects each projection kernel into pointwise kernels of total dimension at most \(H\eta\).
All estimates persist under the commuting trace-preserving automorphisms.

For graphs the reversed path and the forward path have a common intermediate vector even for singular factors, giving (3).
For relations the four domain restrictions lose at most \(4\eta\), and the residual in \(W\) costs at most \(\eta\).
At crossing \((i,j)\), the \(P\) letter has passed \(j\) letters and the \(Q\) letter has passed \(i\), giving the same transform \(\varphi^i\psi^j\) on both.
The \(m^2\) swaps thus cost at most \(5m^2\eta\) pointwise.
Only the two paths of length \(2m\) restrict the interpolated input, leaving dimension at least \(nH-H/4\).
The vertical errors add at most \(4m\eta\) per point.
Since \(t\) never vanishes, (7) lets \(2H\) evaluations recover both outputs from their weighted difference.
Tracing zero backwards along the first path adds at most \(2mH\eta\) to their joint rank bound.
Consequently the common input has dimension at most \(H(10m^2+10m)\eta\le5H/32\), impossible already at \(n=1\).

### Uniformity over groups

Moving a right label \(y\) through an inner inverse replaces \(k\) by \(y^{-1}ky\) and preserves its infinite order.
Each side of each entry uses at most \(nB^2\) such terms, with outer labels \(g_i,\varphi(h_i)\) generating a torsion-free subgroup.
C2293 applies with two rows, up to reversing the sign of the discrepancy.
Entry compression cannot increase rank.
Taking all combinations of the finite tests after polynomial substitution requires no decision of the word problem.
For the given marking the selected systems imply equality at every complex solution because their phase parameters and \(t\) are constrained to be nonzero and C2293 gives sufficiency there.

The two graph equations have fixed format, and invertible left denominators preserve the numerator ranks.
For fixed labels the polynomial numerators have bounded operator coefficients, so C128 gives simultaneous strict rank lower bounds on a nonempty open subset of each component through a witness.
Choosing the bounds just below the observed ranks keeps \(E=2\nu(P)+2\nu(Q)<\eta\) on this subset, where (4) applies with the original labels and automorphisms.
A finite union of closed \(t\)-fibers then contains a dense open subset, so irreducibility forces a single value on the component.
The monic basis computation clears denominators in both ideal inclusions and the pair reductions.
Standard monomials span after localization and remain independent over \(\mathbb C(t)\), giving freeness.
Injectivity of multiplication by \(t-t_0\) forces a power of the separator to vanish in the localization.
If \(f(t_0)\ne0\), evaluation on the constant component contradicts this vanishing.
This yields a computable containing polynomial even with extraneous systems.
Finally the two product orders contribute factors \(\lambda_0^{-bc}\) and \(\lambda_0^{-ad}\).
The nullity terms and product error together cost at most four times the summed distances, and infinite order makes the integer powers distinct.

### Background and limits

The two Nullstellensatz uses can be checked directly over \(\mathbb C\).
The quotient of a finitely generated commutative complex algebra by a maximal ideal has at most countable vector-space dimension.
A transcendental element \(u\) in that field would give uncountably many linearly independent elements \(1/(u-a)\) by clearing denominators, so the field is \(\mathbb C\).
This gives the weak form, and adjoining an inverse of a vanishing polynomial and clearing powers gives the radical form.
Termination for monomial ideals follows because every infinite sequence of exponent vectors in finitely many variables has a coordinatewise nondecreasing subsequence by successive extraction.
The proposal gives the pair cancellation argument locally.
The review checked these algebraic steps and the declared project interfaces, without a new audit of the dependencies' underlying literature or a bibliographic verification of the named algebraic background.
It verifies termination and uniformity without running the searches or estimating their cost.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2295_v1.md#statement) | Both quantified bounds, the graph formula and the determinant restriction for approximating monomials. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2295_v1.md#argument) | Full scalar selection, rank interpolation, transformed paths, effective polynomial and moving group proof. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Relative Zariski openness of strict rank lower bounds for the two bounded numerator matrices. |
| [Finding](#finding) | [C2282](../../claims/Yin_C_A2282_v1.md#decision-reviewed-projected-multipliers) | Splitting of finite images and kernels, additive dimension and ranks of projected systems. |
| [Finding](#finding) | [C2293](../../claims/Yin_C_A2293_v1.md#decision-reviewed-cyclic-rank-gap) | Computable entry gaps at unit phases and finite tests with sufficiency for every nonzero complex phase parameter at fixed admissible marks. |
