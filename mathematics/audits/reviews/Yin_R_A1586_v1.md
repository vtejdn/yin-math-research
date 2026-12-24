---
author: Yin
---
# Rational lamp comparisons and the cost for monomials

## Finding

At 2026-12-24T09:59 UTC I independently reviewed for Yin the [proposal of 09:56 UTC](../../claims/Yin_C_A1626_v1.md#decision-initial).
I had no role in its development.
In an isolated context I read the fixed statement and proof, checked the mathematical prerequisites at their invoked scope and then consulted the corresponding prerequisite findings.
I received no development discussion, defense or earlier verdict on this proposal.
The entire argument supports the stated equivalences, the extension across poles in (1) and the uniform costs, including (4).

### Coefficients and logarithms

Swapping the two choices in each selected column permutes the coefficients without a permutation sign.
For a nonempty index set the new constant determinant has modulus one, so factoring its matrix gives precisely a phase times the principal minor expansion.
For each matrix in the compact set of C960 with entries of modulus at most one and some cycle product of modulus one, a shortest nonzero cycle gives a nonzero principal minor.
The continuous maximum of the principal minor moduli over nonempty index sets therefore has a positive minimum \(c_{|S|}\).
Consequently a bound of one on the principal minors bounds the largest cycle mean by \(\max(1,c_{|S|}^{-1})\).
The path scaling works with bound one even for acyclic support.
Passing to a subsequence with the same swaps gives a limiting matrix and phase, hence a determinant of the original form with coefficient norm still one.
The empty set contributes just one.

Factoring at any nonsingular numerical value and padding unused coordinates gives (3), and its test polynomial has value one at the center.
Under (3) no normalized determinant belongs to the kernel of the cleared coefficient map.
The product of the denominators is nonzero almost everywhere, so this assertion is equivalent to almost sure nonvanishing for each fixed test.
Compactness gives a strictly positive minimum of the maximum coefficient modulus for each admissible map.
For fixed input coefficients the partitions of the finitely many formal products by equal exponents give finitely many maps up to relabeling, including cancellations.
The same finiteness applies to every nonzero denominator.
Equation (5) of C1614 now bounds the logarithmic means from below, while the coefficient sums bound them from above.
Subtracting the finite denominator means is legitimate even at unit circle zeros.

### Operator comparisons and necessity

For (2) each bounded law has compact support, and normalization subtracts the same logarithm of the largest coefficient in both tests.
For (1) the right phase multiplication is unitary and jointly stationary with the system, so cyclicity preserves the expected trace.
The input map \((u,v)\mapsto(v,0)\), output map \((s,t)\mapsto(Bs,-t)\) and constant part \((u,v)\mapsto(Au,Cu)\) give exactly the phased operator.
Its marks are bounded independently of any poles and independent of the background.
Taking \(I+HX\) gives a block triangular determinant with lower diagonal block \(I_k\).
Expansion by columns in its upper diagonal block gives (6) with principal submatrices and the same polynomials for the two laws.

For a subset attaining \(c\), successive circle means dominate the logarithm of the modulus of that phase coefficient, including the case of the constant coefficient.
For fixed test matrices the polynomials are bounded above in modulus.
Subtracting the logarithm from a finite upper bound permits Tonelli, and the chosen coefficient has finite logarithmic mean by the cleared estimate.
Summing the coefficient bounds gives the opposite inequality.
Both means therefore lie within a fixed cost of \(\log c\).
Independence gives the same single-site laws upon conditioning in C1625, so both costs transfer without a dimension factor or a common norm bound over the lists.
The two kernel inequalities give equality, and cancellation of the zero spectral masses gives the extended inequalities on the positive spectrum.

Failure of (3) makes the cleared test vanish on a set of positive measure and hence identically.
The independent test has full rank almost surely since its polynomial is one at \(\lambda\).
The lower block determinant contributes \(\prod_i(-b_i)\) almost everywhere, so the trivial group detects a strict rank loss even with poles.
For convolution coefficients the origin lamp acts at the inverse site in the Fourier coordinates of C1376, preserving the identity trace and giving precisely its criterion.

### Monomials

Distinct subset sums preserve the coefficient moduli of each phase coefficient separately.
The maximal central binomial factor for at most \(2^k\) characters is \(\binom{2^k-1}{2^{k-1}}\), and the sum of the term counts is at most \(3^k\).
The width of the common interval gives (4) once, also for the direct test with at most \(2^k\) terms.
After removing the common indices of a collision, either the difference is a signed \(y_i-1\) or every use of a cycle entry forces the full cycle.
Choosing its sign gives precisely the difference of the two monomials, including when one product is empty.
This supplies a nonzero determinant killed by substitution.

### Sources and limits

I checked the cited interfaces against the arguments and the applicable portions of [R1585](Yin_R_A1585_v1.md#finding), [R918](Yin_R_A0918_v1.md#finding), [R1574](Yin_R_A1574_v1.md#finding) and [R1332](Yin_R_A1332_v1.md#finding).
The recorded [scaling criterion](../literature/Ser13/readme.md#yin), [sparse coefficient attribution](../literature/AV19/readme.md#yin) and [Jensen formula](../literature/Den09/Yin_U001.md#mahler-measure) match these uses.
The LS09 record identifies Theorem 1 and (1) on p. 2 of the third preprint version for the complex principal minor image and column choices.
The local scaling argument supplies the needed compactness.
I found no unresolved source issue at these interfaces.
I used the recorded source inspections and did not audit the original external proofs or assess completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1626_v1.md#statement) | Both systems, all regularizations, rank tests, omitted zeros, coefficient uniformity and the monomial criterion and cost. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1626_v1.md#argument) | Complete proof including compactness, clearing, phase tests, rank obstruction, term counts and collision determinants. |
| [Finding](#finding) | [C1625](../../claims/Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Both single-site inequalities with stationary independent backgrounds, kernel traces and positive spectral limits. |
| [Finding](#finding) | [C960](../../claims/Yin_C_A0960_v1.md#decision-reviewed-interpolation-estimate) | Diagonal scaling and principal minor control of cycle means. |
| [Finding](#finding) | [C1614](../../claims/Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Equation (5) for distinct characters and integrability of the logarithm. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Regular orbit Fourier model and rank criterion for one column and row per lamp, including cleared denominators. |
| [Finding](#finding) | [LS09](../literature/LS09/readme.md#yin) | Recorded attribution for complex principal minors and column choices on p. 2. |
