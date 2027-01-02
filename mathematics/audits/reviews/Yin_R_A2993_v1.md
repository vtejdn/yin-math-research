---
author: Yin
---

# Independent review of the three translates in C3000

## Finding

At 2027-01-02T01:52 UTC an isolated agent who took no part in developing the proof checked the full [statement](../../claims/Yin_C_A3000_v1.md#statement) and [argument](../../claims/Yin_C_A3000_v1.md#argument) of C3000 v1 for Yin.
The inputs were the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical passages of the seven claims cited below.
No prior findings, development discussion or assessments of C3000 were supplied or consulted.
I find the proof valid, including the uniform finite tests and both changes of reference.
The example has zero omitted logarithm and leaves both lower-bound questions of A0006 v2 open.

### The integral input and the pairwise comparison

The finite basis, its commutations and the shift relations present the semidirect factor.
Any torsion element projects trivially to the infinite cyclic quotient and hence lies in the free abelian base.
The direct product with [C2964's group](../../claims/Yin_C_A2964_v1.md#a-single-presentation) preserves finite presentation and torsion-freeness.
The integral inverse shear is also the conjugate by the diagonal sign change, so the [shear calculation of C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives zero with the summed trace.
Thus \(\tau\log K_i=2\mathcal P_G(Y)/10=0\).
Along \(K_i+tK_j\) the [differentiation in C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) gives the trace of \(K_j^{1/2}(K_i+tK_j)^{-1}K_j^{1/2}\), which is nonnegative.

For \(r=s^{j-i}\), the shift exponent followed by an irrational rotation satisfies every table equation exactly and keeps each fixed positive power of \(r\) away from the identity in the constant sequence.
This proves \(q=\infty\) with [C2966's quantifiers](../../claims/Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices).
Conjugating the [regularization in C2951](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) of \(s^{-i}Ys^i\) by \(r\) gives the second regularized letter, with the same positive spectral bounds at each fixed \(n\).
Hence [C2972 (2)](../../claims/Yin_C_A2972_v1.md#all-binary-tensor-mixtures) applies to all binary laws and orders with data chosen separately for each pair and precision.

### Recovering the generators

Put \(Q=A^{-1/2}X_0^{-1/2}\).
Then \(Q^*K_0Q=I\) and \(YQ\) is invertible, so the same unitary \(YQ\) takes both \(Q^*K_jQ\) to \((Y^{-1})^*K_jY^{-1}\).
The shifts by two and three cancel exactly the period-two and period-three terms respectively.
The remaining coefficients commute with the corresponding self-adjoint blocks in the subgroup algebra, whose product trace is preserved by right cosets.

Adding the first relative matrix to its inverse and subtracting \(2I\) gives two copies of \(\xi^2D^2\).
Only coefficient five can exceed 16 after multiplication by \(|\xi|\), and the half-open intervals \(kJ\) are disjoint even where their closures touch.
Thus \(\tau(p_1)=\Pr(|\xi|\in J)/5>0\) by the two distinct torus coordinates.
All four crossings in each product must use the off-diagonal blocks of the second relative matrix since \(E^2\) preserves the two sides.
On the event supporting \(p_1\) the resulting entries in both copies are \(\eta^4 C_{11}C_{21}^* C_{2k}C_{1k}^*\) for \(k=2,3\).
The two other torus coordinates give \(\eta\ne0\) almost everywhere, so each absolute value has support \(p_1\).
The polar parts therefore act as \(a,b\) there.
Extending by the identity preserves every relator, and both squared distances equal \(2\tau(p_1)\) since the two nonidentity generators have zero regular trace.

### Real moments and finite matrices

Failure of (1) gives a sequence whose word moments converge in real part in every fixed degree.
The normalized letters lie between zero and \(3I\).
At each fixed approximation stage the inverse functions need agree only on the target spectra.
Bounded extensions give common compact intervals for successive real polynomial approximations, so the real parts of word traces suffice for every squared error, including relators with inverses written as adjoints.
Choose the polar regularization parameter first on the exact target products, then narrow the projection ramps at that fixed parameter.
The ramps converge pointwise even at the endpoints, and products and fixed continuous functional calculus are continuous in trace \(L^2\) on bounded sets.
Only after these choices does one take a sufficiently late ordinary triple for the finitely many errors.
The resulting norm bound of two permits telescoping after unitary polar completion, whose cost is bounded by the unitary defect since \(|t-1|\le |t^2-1|\) for \(t\ge0\).
[C2964 (1)](../../claims/Yin_C_A2964_v1.md#a-single-presentation) with \(f(t)=t\) then forces the sum of squared distances to vanish, contradicting the limit \(4\tau(p_1)>0\).

### Uniformity of the volume tests

The [finite tests in C2998](../../claims/Yin_C_A2998_v1.md#reading-symmetrized-products-of-moments) for real parts of moments need at most \(D_0-2\) columns, including the two-column variance test.
Choosing accuracy below \(\rho\) fixes the tolerance and a bounded test count before choosing the ordinary triple.
The rational perturbations retain at least half the uniform law in each block, so repetition and uniform padding preserve strict positivity and the marginal bound \(1/6\).

Include the uniform test and let \(M\) be the largest absolute discrepancy with the proposed references and regularization.
For constant paths, two choices of probability weights on the same side have ratios between \(1/6\) and \(6\), so their volumes per factor differ by at most \(\log(6)/(2N)\).
A reference independent of the test cancels exactly.
For \(Y^*Y\ge mI>0\) one can use \(\delta_n=(1-m/c^2)^{2n}/m\) in the multiplicative comparison.
Tensoring raises the comparison factor to the \(N\)-th power, canceled by division by \(N\) after taking logarithms.
Subtracting the uniform observation therefore gives
\[
   \epsilon\le 2M+\log(6)/N+\log(1+\delta_n)
\]
for the original gap in (2).
The thresholds on \(N,n\) can be chosen independently of each other and of the ordinary spectra.
Norm convergence also preserves a positive gap in the finitely many moments of (1) by continuity of normalization at the target.

### Source scope

The cited fixed passages supply the inputs used at their stated normalizations and hypotheses.
I found no missing substantive source for the new deductions.
I checked applicability of these inputs without independently re-auditing their full proofs or original external sources.
This finding concerns simultaneous tests of a common triple at each order and supplies no obstruction for one prescribed law alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3000 v1 statement](../../claims/Yin_C_A3000_v1.md#statement) | Integral shear, pairwise hypotheses, gap in real parts of moments, finite rational tests, changes of reference and regularization. |
| [Finding](#finding) | [C3000 v1 argument](../../claims/Yin_C_A3000_v1.md#argument) | Whole proof, including simultaneous conjugation, corner recovery, finite matrix transfer, uniform estimates and cited interfaces. |
