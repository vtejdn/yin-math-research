---
author: Yin
---

# Independent review of simultaneous denominators at the last Gram square

## Finding

At 2026-12-29T01:11 UTC I found the full [C2216 proposal](../../claims/Yin_C_A2216_v1.md#statement) mathematically sound at Git blob `3b39ac17d364eebdd33fa8f2af07e32f8cd572b8`.
I was an isolated reviewing agent for Yin, outside proof development.
I formed this initial finding from the fixed proposal, the five inputs below at their uses and the relevant [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior verdicts on the proposal, development discussion or author defenses.

The Gram bounds apply even at the last square because the ambient string continues.
The sign symmetry survives passage from the support subgroup to the full group and normalization of the trace by \(k\) for C2190.
Both factors of \(X_j\) are injective.
The C2074 lower estimate at \(t+\log(1+K/q)\) transfers to \(X_j\) at \(t\) by the displayed norm comparison and spectral dimension, giving the required lower bound of order \(1/t\).

C2190 excludes a one-point law and gives a unique branch vanishing at zero, of order two there, with all points positive away from zero.
The rational linear equations of C2191 determine the moment functions uniquely on the infinite spectrum, and Hankel inversion preserves rational coefficients.
For more than two points a second generic half-weight root would exhaust the probability, so the common divisor used in C2192 is linear over \(\mathbb Q(x)\).
Monicity precludes poles in a rational root, including for a split pair.
In an irreducible pair the symmetric product has no denominator zero on the spectrum and the factor from the larger root near zero has nonzero constant term.
Thus each transition doubles the order and only a pair squares the upper bound.
Positivity off zero and the zero kernel of \(X_n\) give injectivity throughout the final list.

The starting matrix \(bX_i\) is integral, including when \(i=n\).
In the interpolation step the coefficients act on the right, so the conditional expectation selects just the chosen value times \(Q/2\) without commutation of adjacent squares.
The positive denominator multiplier is independent of the power.
For a pair, twice the squared mean minus the mean square equals the product, and \(R^2\) is integral whenever \(R\) is.
Both operations include exponent zero and preserve strict positivity of the auxiliary function on the compact spectrum.

Polynomial approximation excludes labels outside \(J\).
After clearing the auxiliary denominator, Bézout and expansion of powers require just one copy of \(a(X_n)\) in front of each resolvent power.
For each pole \(c\) of \(z_i\), taking \(l=\operatorname{ord}_c a\ge0\) and power \(l+1\) leaves a simple resolvent with nonzero scalar coefficient after polynomial subtraction.
Partial fractions give finite support, and on that support the invertible denominator gives uniqueness for the rational linear system.

The summed trace counts at least one squared integer per label of \(B_i\).
The resulting support bound and the bound of \(1+K^2\) labels for \(X_n\) meet C2200 uniformly.
The distinct orders give two-sided power comparisons on one sufficiently small interval for the finite list.
The threshold is independent of that interval, while any resulting \(O(e^{-\beta t})\) contradicts the lower bound.

Commutation permits multiplication of all cleared sequences.
Adding any multi-index to a minimizer preserves the common divisibility by \(p^{a_p}\), so every \(A_p\) still clears all monomials.
Only \((l/p)A_p\) survives modulo \(p\), while \(lG_0\) supplies the strictly positive lower bound even for the empty prime set.
Minimality of \(d_i\) and (4) now give all of (5).

Clearing the equations in \(D\) before reduction handles primes dividing \(b\).
Suppose \(P(\overline D)\) acts injectively on columns for each nonzero \(P\in\mathbb F_p[x]\).
A zero numerator reduction would force the surviving denominator to kill a nonzero column.
Likewise a zero denominator reduction would give a nonzero polynomial annihilating the matrix.
The two nonzero numerator polynomials therefore have nonzero product, and commutation with \(D\) makes (5) impossible.
If a polynomial of degree \(m\) kills a nonzero column, its iterates of orders \(0,\ldots,m-1\) span an invariant space with finite joint support, which persists over a finite splitting field.
In the polynomial case transcendence preserves the minimum coefficient valuation on evaluation, and reduction of scaled polynomials gives additivity.
The fixed clearing factor therefore forces nonnegative valuation for \(F\), excluding \(p\mid d_i\).
Under either corresponding exclusion all denominators are one, so (3) bounds all \(n+1\) indices when the total pair count is bounded.

For integer \(N\ge1\) in the cyclic example, the orthogonal directions give eigenvalues \(s,1\) for \(Z\), with \(s=2+2\cos\theta\) vanishing only on a null set.
This gives norm four, the stated power formula and divisibility of \(B^2\) by \(d\).
The upper left coefficient of one at \(u\) verifies both minimal denominator and primitivity of \(A\).
The growing coefficients limit this example to the multiplier issue.

I found no missing substantive source at the cited interfaces.
I used the five established decisions at the scopes below without reauditing unrelated conclusions or their full antecedent chains.
This review covers the conditional tests and their limits, leaving the indicated modular defects, unbounded pair counts and the general determinant questions unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2216_v1.md#statement) | All run hypotheses, branch products, bounds, simultaneous divisibility, modular tests and consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2216_v1.md#argument) | Whole argument from the spectral comparison through both transfers, pole removal, counting, common multiplier, modular deductions and cyclic example. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram data, injectivity and the spectral lower tail. |
| [Finding](#finding) | [C2190](../../claims/Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Nondegenerate conditional laws, positive points, order two and half weights. |
| [Finding](#finding) | [C2191](../../claims/Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Rational moment coefficients and Hankel polynomial. |
| [Finding](#finding) | [C2192](../../claims/Yin_C_A2192_v1.md#decision-reviewed-rational-poles) | Rational distinguished root, interpolation and adaptation of the pole argument. |
| [Finding](#finding) | [C2200](../../claims/Yin_C_A2200_v1.md#decision-reviewed-local-powers) | Uniform threshold for distinct local powers of sparse commuting matrices. |
