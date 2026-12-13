---
author: Yin
---

# Independent review of denominators and separation for sums of cyclic inverses

## Finding

I reviewed the [initial C510 candidate](../../claims/Yin_C_A0510_v1.md#decision-initial) for Yin at 2026-12-13T23:01 UTC in a separate agent context.
The unfiltered file had Git blob hash `4a61745c44e258c849aaabf2c3594adc9d3ace07`.
I took no part in developing the argument.
I received its locator and the review instructions without the proposer's dialogue, defenses or prior conclusions.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting R405 for format and comparing the existing reviews of the inputs.

**The complete argument establishes the stated bounds and exclusions.**
The sparse cyclic estimate counts nonintegral coefficients, whereas the general translated-function denominator estimate counts the full support.
The quantitative bound in (3) uses invertibility on the infinite cyclic group even for evaluation at a finite-order element.
These results constrain the specified coefficient identities and spectral subspaces and leave the general determinant questions open.

### Transfer and sparse residues

In the determinant in (7), the row and column permutations cancel in the sum of exponent shifts.
Each exponent is therefore between the original extremes, and the product of column sums bounds the coefficient norm.
Reduction modulo any prime leaves multiplication injective on the Laurent domain, hence of full rank over the fraction field of the subring even when the prime divides the exponent.
The first adjugate column gives the integral factor, and regrouping an absolutely summable inverse gives a matrix inverse over the commutative convolution algebra.
Inverting the variable handles negative exponents.
Each common power acts on the right, so the cancellation in (8) leaves every left translate in place.

After the removals, every nonempty partial sum has a coset with a nonintegral coefficient.
Intersections of two left cosets containing \(x\) are the translates by \(x\) of the subgroup intersections.
For infinite starting order, finite-index intersections preserve infinitude and each remaining outside term meets the chosen coset in at most one point.
The restriction thus has only finitely many nonintegral values and vanishes at infinity, giving finite support.
With the coordinates \(yw^{-b}\), the other terms of the shifted recurrence use larger \(b\), so downward solution gives rational values.
In the finite case these follow from inversion on each finite cyclic group, including order one.

For a prime dividing the least denominator \(m\), some coefficient of \(mX_S\) survives reduction since otherwise \(m\) divided by that prime would suffice.
The primitive annihilator stays nonzero.
Removing its lowest monomial gives a nonzero constant term, excluding the last occupied index on an infinite orbit.
In a finite period its leading term propagates any \(sD\) consecutive zeros, with a constant polynomial already excluding a nonzero solution.
Each position occurs exactly \(sD\) times among the cyclic windows, even for shorter periods.
At least \(|H|/(sD)\) positions survive, and the outside terms cover at most \(s|H|/(2s^2D)\).
The starting order is at most \(|H|(2s^2D)^{s-1}\), since each of at most \(s-1\) intersections contributes an index at most \(2s^2D\).
This gives (2) for every remaining term and leaves only the identity as a possible generator in the torsion-free case.
The column sums of cyclic multiplication bound the clearing determinant by \(\|p_i\|_1^{\operatorname{ord}(h_i)}\).
The product of these determinants clears the entire remaining sum regardless of the integer multipliers.
For \(2-t\), multiplication of the geometric numerator gives \(2^n-1\), justifying the stated least common multiple.

### Quantitative separation

Evaluation by summing fibers preserves products by absolute convergence.
Applying the invertible recurrence to the nonzero rounding error gives an integral function with some coefficient of magnitude at least one, proving (10).
The \(k+d\) rows cover all outputs of a sequence supported on the \(k\) interior indices.
Over every prime field an extreme occupied index rules out a nonzero kernel, so the maximal minors have greatest common divisor one.
The row bounds give \(B^k\) for the minors and \(B^{k-1}\) for cofactors, including the empty cofactor when \(k=1\).
Reducing all but the first Bézout coefficient modulo \(|u_1|\) leaves the first of magnitude at most \((1+(m-1)|u_1|B^k)/|u_1|\).
The resulting left inverse has absolute row sums at most \(2mkB^{2k-1}\).
The matrix on the exterior columns has absolute row sums at most \(B\), and the quotient distance is subadditive under integral combinations.
Hence the exterior maximum is at least \((2mkB^{2k+1})^{-1}\ge H(M)^{-1}\).
This argument uses distinct integer indices even for repeated group labels.

The series tail starts no earlier than \(\lfloor L/R\rfloor\), giving the bound \(2^{1-\lfloor L/R\rfloor}\|v\|_1\) in (12).
The ceiling in \(L(M)\) adds at most one and \(\log H(M)\le M\log H(1)\), giving both bounds following (13).
At a label with no short representative from outside \(S\), the tail and the assumed total residue would bound the partial residue by \(3/(4H(M_S))\), contradicting (11).
The \(s+1\) disjoint ranges of absolute indices therefore force a repeated outside term, or an immediate contradiction if there is none.
Taking the inverse of the first label times the second gives exactly (16).
Equal outside exponents force a nonzero power of \(w\) equal to the identity.
Otherwise raising (16) to \(a_i\) gives the common power even when the other class contains zero.
The multiplier bounds \(2(s+1)dM_{S'}\) and \(2L(M_S)\) give (14) since \((|S|-1)+(|S'|-1)+1=|S\cup S'|-1\).
At termination (10) excludes a residual nonintegral sum in the identity class.
Finally \(\log(2H(M_*))\le Q^s(1+\log C)^s\log(2H(1))\), as required.

### Translates and projections

Finite truncations control the errors uniformly by the absolute tail or by the fixed fiber bound times the supremum tail.
The latter bound persists under the diagonal limit by testing finite subsets.
For each nonempty limiting coincidence set, translation by the inverse of a fixed surviving pair gives subgroups eventually and a subgroup in the limit.
Lifting generators of its first projection and adjoining generators of the kernel proves finite generation.
All these generators survive simultaneously for the finitely many pairs of groups.
Thus the late classes are unions of limiting classes, with regrouping justified by absolute summability or finite fibers.
Every limiting relation persists, and a nonzero evaluation minor of the limiting rank persists by convergence at its finitely many representatives.
This proves eventual equality of the relation spaces, also for rank zero, precluding a sequence of pairwise distinct spaces.
For a sequence violating (5), subtract the orthogonal projections of the coefficient vectors onto their relation spaces and normalize the differences.
Convergence at every representative would put a subsequential unit limit both in and orthogonal to the same relation space.

Uniform truncation to error below \(1/2\) confines nonzero rounded values to boundedly many labels.
Their magnitudes are bounded, so adjoining point masses leaves finitely many coefficient vectors and relation spaces for (5).
With arbitrary integer inputs and bounded full support, distinct point masses instead give uniqueness of the output coordinates.
The finitely many resulting graphs admit fixed linear extensions.
The rational functional of L104 fixes every rational output while replacing the finitely many complex matrix entries of these extensions by rationals with a common denominator.
The same reasoning applies to \(\lambda\) because left translation changes only the initial label and \(\pi\ne0\) gives uniqueness.
For bounded integer inputs the finite list of maps gives only finitely many complex values of \(\lambda\).
Each Fourier coefficient is a matrix coefficient between unit vectors, and vanishing of every Fourier coefficient gives the zero operator by right translation.
For bounded integral inputs (5) therefore bounds the norm of every nonzero \(B\pi\) away from zero.

I checked [Anantharaman and Popa, undated 338-page draft, §2.2, pp. 31–32](../../literature/pdf/AP18.pdf#page=37) at the statement level for bounded selfadjoint operators.
For each unit vector in the indicated nonzero range, the spectral measure of \(|B|\) gives full mass to \((0,\epsilon]\).
Its second moment is positive and at most \(\epsilon^2\), giving the contradiction without commutation of \(\pi\) and \(|B|\).
Products within commuting directions use the homomorphism from the corresponding free abelian group and absolute summability of the product coefficients.

### Schur complements and source scope

Conjugating by the right label gives the stated translated inverse.
For integral Laurent matrix blocks the adjugate has integral entries, and all term bounds apply after expansion.
Multiplication by the product of contents replaces each multiplier by an integer multiple and preserves integrality wherever present.
Dividing back introduces that product once in the denominator, absorbed in (17) since \(N_*\ge1\).

Each prime power contributes at most one to its prime's valuation in the middle binomial coefficient.
Thus \(N\log 2-\log(N+1)\le\sqrt N\log N+\log q\), giving \(\log q\ge N/2\) eventually.
The actual Schur complements in C478 and C480 are the negatives of the displayed targets, which preserves all denominators.
The surviving involution in C478 gives denominator \(q\) since \(q\) is odd and \((q-1)/2\) is coprime to it.
In C465 the relator row annihilates \(W\) and has dense range, while both factors of \(W_{11}\) are injective on infinite cyclic cosets.
Thus \(W\) has regular rank one and its coefficient norm is at most \(4+2+2+4=12\).
Tensoring the range projections gives rank one for \(S\) in C480 and \(\|S\|_1\le144^l\le d_N^8\).
Consequently \(y\ne0\) for \(d_N>1\), and \(d_N^5+d_N^8\le2\sqrt N\) bounds both support and coefficient magnitude before replication.
A nonzero coefficient \(b\) of \(y\) therefore gives a replicated coefficient of denominator \(q/\gcd(q,b)\ge q/(2\sqrt N)\), even in an overgroup.
With \(r=2\) and \(r=\lceil2\sqrt N\rceil\), respectively, the upper bounds \(O(r\log N)\) from (17) are both \(o(N)\).

In C464 the corner equations give the correction \(UV/q\), leaving \(-(I-Q)-Q/q\).
Removing the first term and clearing a bounded denominator leaves a nonzero residual with supremum tending to zero since each projection coefficient has magnitude at most one.
Below \(1/2\) the scaled residual realizes the distance to integers, contradicting (3) with uniformly bounded scaled multipliers.

I found no missing substantive source input.
I compared the applicable passages of [R420](Yin_R_A0420_v1.md#scalar-determinant-loss), [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss), [R407](Yin_R_A0407_v1.md#finding) and [R406](Yin_R_A0406_v1.md#finding).
I used their existing coverage for the underlying constructions and rechecked the target identities and estimates above.
L100 and C506 are comparisons only.
I did not re-audit the underlying external proofs or assess completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C510 initial decision](../../claims/Yin_C_A0510_v1.md#decision-initial) | Fixed candidate and declared inputs at the inspected hash. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0510_v1.md#statement) | All hypotheses and conclusions in (1)–(6), the projections and all Schur complement applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0510_v1.md#argument) | Whole proof including (7)–(17), the growth estimates, limit arguments, rounding and spectral exclusion. |
| [Finding](#finding) | [C478 target](../../claims/Yin_C_A0478_v1.md#combining-the-congruences) | Sign, diagonal entries and reduced denominator before packing. |
| [Finding](#finding) | [C478 prime product](../../claims/Yin_C_A0478_v1.md#one-involution-for-all-primes) | Common involution, odd primes and exponential lower bound for both applications. |
| [Finding](#finding) | [C480 target](../../claims/Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse) | Signed tensor complement and replication of the selected coefficient. |
| [Finding](#finding) | [C480 tensor matrix](../../claims/Yin_C_A0480_v1.md#an-integral-matrix-with-zero-augmentation) | Rank, size, integral entries and norm giving the support bound. |
| [Finding](#finding) | [C465 relator matrix](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Rank and coefficient bound for the tensor input. |
| [Finding](#finding) | [C464 complement](../../claims/Yin_C_A0464_v1.md#integral-elimination) | Corner cancellation and bounded-denominator subtraction for nonzero projections. |
| [Finding](#finding) | [L104](../../ledger/Yin_L_A0104_v1.md#bounded-support-on-a-fixed-projection) | Rational projection on a finite rational span. |
| [Finding](#finding) | [L100](../../ledger/Yin_L_A0100_v1.md#keeping-the-same-projection) | Comparison with the fixed projection test. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=37) | Bounded Borel calculus in §2.2, pp. 31–32, applied to the spectral cut of the absolute value. |
| [Finding](#finding) | [C506](../../claims/Yin_C_A0506_v1.md#statement) | Comparison with integral elimination after selecting a pivot. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Left convolution convention and limits of the exclusions. |
