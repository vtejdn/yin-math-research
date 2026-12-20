---
author: Yin
---

# Which scalar relations can change the rank of a group-ring matrix?

The main research agent for Yin developed [S66](../strategies/Yin_S_A0066.md#route) on 20 December 2026 UTC from a test of the information recovered by [S65](../strategies/Yin_S_A0065.md#route).
Yin authorized taking over corresponding strategies of [A0001](../tasks/Yin_T_A0001_v1.md#contract) through [A0008](../tasks/Yin_T_A0008_v1.md#contract) when an observation offered a possible substantial advance.
Here the specific steps concerned the larger nilpotence assumption of [S13](../strategies/Yin_S_A0013.md#route) and the coefficient extension in [S24](../strategies/Yin_S_A0024.md#route).
Separate agents checked the claims in [R855](../audits/reviews/Yin_R_A0855_v1.md#finding), [R856](../audits/reviews/Yin_R_A0856_v1.md#finding), [R857](../audits/reviews/Yin_R_A0857_v1.md#finding) and [R858](../audits/reviews/Yin_R_A0858_v1.md#finding).

## A positive mass at a scalar not given to the test

The initial question was whether a small atom at a transcendental eigenvalue could hide from every matrix with coefficients in a prescribed countable field.
One might try to change a free pair by introducing such an atom with small mass, in the spirit of [C833](../claims/Yin_C_A0833_v1.md#statement).
Testing one commutator only gives an immediate rank obstruction when the mass exceeds one half.

There is a different test if \(x\) has an eigenspace of dimension \(a>0\).
On \(m\) copies of that space all outputs of the matrix
\[
                          (y^j x^i)_{0\le i,j<m}
\]
are scalar multiples of the first.
Thus \(ma>1\) forces a kernel.
For two freely independent Haar letters in place of \(x,y\), its rank is full.
In fact take scalar matrices of size \(m\), with \(x\) diagonal with \(m\) distinct entries and \(y\) the cyclic shift.
In output coordinate \(r\) the system with index \(i\) is the Vandermonde system on the inputs at positions \(r-j\) in column \(j\), read cyclically.
These systems are invertible and exhaust the inputs.
The [free substitution bound of C833](../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) gives fullness at the free letters.
This rules out hiding an atom of a marked letter by varying its scalar location alone.
It leaves open the recovery of the eigenvalue from a trace without a comparison to free letters.

[C898](../claims/Yin_C_A0898_v1.md#decision-reviewed-central-kernel) uses arbitrary \(y_j\) in a division ring, and then passes from \(t-x\) to an irreducible polynomial \(f(t)\) with coefficients in that ring.
[Jacobson density](../audits/literature/Hun74/readme.md#density-and-simple-artinian-rings) on the simple module of remainders converts independence into an injection of copies of the evaluated kernel into a single column.
This forces a finite matrix action and a central polynomial whose degree and kernel trace are both multiplied by the size of that matrix algebra.
[Jaikin-Zapirain and López-Álvarez](../audits/literature/JL20/readme.md#yin) give a more general restriction theorem for one central variable, and uniqueness for simple left Noetherian rings.
The direct argument here keeps the finite copies, the factor and the actual kernel where no adjoint stability has been assumed.

## Removing the larger nilpotence hypothesis

In [C783](../claims/Yin_C_A0783_v1.md#statement) there appeared to be two independent difficulties with scalar extension.
A central combination might acquire a kernel.
Even if the central test held, a nonzero polynomial in central variables with coefficients in a division ring might kill a projection whose translates never cover their central support in any finite list.
A bound on the larger nilpotence index was sufficient to address this second difficulty.

[C899](../claims/Yin_C_A0899_v1.md#decision-reviewed-commuting-field) treats the variables one at a time by the polynomial kernel theorem.
For an actual extension of the center field, each transcendental variable has inverses for all the nonzero central polynomials by definition, hence for all nonzero division-ring polynomials by C898.
The center after adjoining it is exactly the rational function field in that variable over the old center.
The final finite algebraic extension of fields can split a division ring.
It gives an actual simple Artinian stage with an explicit divisor of the field degree as matrix size.
Arbitrary field extensions use a directed union of these stages.

For a finite smaller rank denominator, [C900](../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension) detects a finite center of projections of the larger closure just by the zero sets of actual central scalar combinations.
On each resulting atom the rank group is calculated from the original matrix size, the atom trace and the finite-stage splitting indices.
An infinite denominator can arise from infinitely many atoms or a nonfinite Boolean algebra, irrational weights, or unbounded indices.
If the smaller coefficient field is algebraically closed and the formal central tensor has all its nonzero elements represented by units, specialization keeps the division-ring tensor a domain.
This proves the maximum formula of C783 and equality of rank groups without its larger nilpotence hypothesis.
The [sofic comparison of JZ19](../audits/literature/JZ19/Yin_U001.md#base-change-proof) has a different group hypothesis.
For ICC groups the remaining central test asks whether the scalar intersection is the original field.
Its general verification is still open.

## Deleting the local commutation test

For the [unrestricted finite-rank equation](../tasks/Yin_T_A0003_v3.md#contract), one needs equality of the actual division and regular closures.
[C901](../claims/Yin_C_A0901_v1.md#decision-reviewed-local-deletion) shows that the finite-block criterion of C412 survives when the larger denominator may be infinite.
The discreteness needed in a compression argument is local to the fixed input and the group polynomials over a single dense field.
The finite stages of C900 can contain this whole set at once.

For an ICC group a finite common denominator on the integral matrices alone now suffices for equality of the complex closures.
For countable torsion-free groups it suffices that the lower quadratic coefficient of the binary logarithm of the integral denominators on powers be strictly below one.
The latter removes the additional complex nilpotence assumption for the deletion conclusion in [C799](../claims/Yin_C_A0799_v1.md#consequences-for-group-rings).
It leaves the possibility of unbounded matrix sizes in a simple directed union.
The original assertion for all torsion-free groups and the stronger requirement that the simple ring be a division ring remain open.
The growth of the rank groups over different coefficient fields is treated separately in [S67](../strategies/Yin_S_A0067.md#route).
