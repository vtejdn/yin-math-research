---
author: Yin
---
# One matching for all pairs of polynomial values

## Finding

At 2026-12-20T14:14 UTC I independently reviewed the full statement and argument of [C959](../../claims/Yin_C_A0959_v1.md#decision-initial) in its open revision of 2026-12-20T14:10 UTC.
I was the separate reviewing agent and took no part in developing the proof.
I read the claim first, then checked its two cited arguments and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) at the scope of this finite commutative comparison.
I received no prior verdict on the claim, development discussion or author defense.

**Mathematical finding.**
The three conditions are equivalent with the stated order of quantifiers.
I found no missing mathematical step.
The comparison concerns finite lists and does not settle the general spectral problem.

For a nonzero column, unitary invariance reduces the normalized Gaussian square to the squared modulus of a variable of density \(\pi^{-1}e^{-|z|^2}\), hence to a mean-one exponential.
If \(a^*F=0\), the test vanishes even at a simultaneous zero, including \(F=0\).
The error in replacing \(g_b(r)\) by \((r/b)\log(1+b/r)\) for \(r>0\) is at most \((1+e^{-1})r/b\) by the two integral estimates.
After scaling, \(r\log(1+r/b)-r\log r\) is bounded uniformly, and the zero case is exact.
Thus the discrepancy for \(r\) is at most \(b/\log b\) times the supremum in (1) plus \(O(1/\log b)\), uniformly in the column and unit vector.
The empirical sums are finite and each realization uses allowed coefficients, so one may first take the limit in \(j\) for fixed \(b\).
Polarization recovers every entry.
In a fixed word, conjugating an entry reverses its indices and each repeated factor contributes its degree again to the tensor column.
If any column vanishes, both the product and the tensor projection vanish.
This verifies condition 2 with no uniformity in word length needed.

For the net, mesh \(\epsilon/(4\sqrt2)\) in each real coordinate suffices by the Frobenius norm bound.
Testing the denominator first handles the discontinuity at zero.
All other threshold comparisons are quadratic in the real coefficient coordinates, and lifting the monomials can only increase the number of patterns.
The strict region bound follows by the stated splitting recurrence, with at most one region for dimension zero or no tests.
At a realized point choose a basis for the span of the normals from among the vanishing equations.
Since all those equations hold at the point, the chosen at most \(D\) equations cut out the full intersection.
The intersection determines all the zero indices, and the remaining signs are strict there at the chosen point.
The two counts therefore give \(O_D((1+a)^{2D})\), including degeneracies.

The difference of two orthogonal projections lies between \(-I\) and \(I\).
Consequently the mean distance is at most \(\epsilon/2\) plus the probability of different grid data.
For an \(\epsilon\)-separated family the displayed sample size bounds the failure probability by \(\binom M2 M^{-3}<1\).
Thus \(M\le C_{d,L,\epsilon}(1+\log M)^{2D}\), which bounds the greedy construction even for repeated sites and arbitrary weights.

For fixed degree and accuracy the padded number of tests is fixed, so uniformity in condition 2 applies to the changing coefficients.
The product of projection spaces is compact and metrizable, and every subsequence admits a further one along which both probabilities converge weakly.
Polynomials in the entries and conjugates contain constants, separate points and are closed under conjugation, so polynomial approximation identifies the two limits.
Only countably many radii at each center can give positive boundary measure.
On the resulting finite continuity partition the unmatched fraction is half the sum of absolute cell mass discrepancies, tending to zero even for bounded list lengths.
On the compact space each leftover pair costs at most one, so the minimum mean distance tends to zero as the cell diameter can be arbitrarily small.
The two errors for a net representative sum to twice its mean error under \(\beta_j\), since a permutation preserves the second marginal.
At each index in the block for \(k\), a single permutation thus gives a supremum of mean distances at most \(3/(k+1)\) at every degree up to \(k\), including zero.
The first diagonal entry gives the reverse implication.
A mismatch of common-zero indicators costs one, and any pair of linear functionals on the monomial vector gives an allowed pair.
Lifting \(z\) to \((z,\bar z)\) applies the entire equivalence with the enlarged test class throughout.

**Source scope.**
I checked the [Hsu20 comparison](../literature/Hsu20/readme.md#yin) against the sampling and union bound on page 1 of Daniel Hsu's Spring 2020 note.
Its displayed sample size vanishes for \(M=2\), where the strict probability estimate would fail.
The positive integer size used here covers this case directly.
Neither the binary growth estimate nor the final quantitative bound from that note is needed.
The [C950 passage](../../claims/Yin_C_A0950_v1.md#necessity-and-a-matching-observation) supplies the common cell counts argument, with bounded diameter here dispensing with its tail estimates.
I checked the classical affine hyperplane region bound by the local recurrence.
A bibliographic attribution for this last bound remains to be checked separately.
I used weak convergence on compact metric spaces and polynomial approximation as standard background.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C959 statement](../../claims/Yin_C_A0959_v1.md#statement) | All three conditions, the order of the suprema and averages, zero sets, monomial tests and conjugate variables. |
| [Finding](#finding) | [C959 argument](../../claims/Yin_C_A0959_v1.md#argument) | Full proof from Gaussian averaging through joint moments, the uniform net, compact matching, the diagonal choice and the converse. |
| [Finding](#finding) | [Hsu20](../literature/Hsu20/readme.md#yin) | Sampling and union bound only, checked against page 1 of the Spring 2020 note. |
| [Finding](#finding) | [C950 matching observation](../../claims/Yin_C_A0950_v1.md#necessity-and-a-matching-observation) | Matching common counts in continuity cells and estimating the remaining fraction. |
