---
author: Yin
---
# Independent review of the ordered matrix on a fixed square of exponents

## Finding

At 2026-12-24T02:39 UTC I independently checked the full statement and argument of [C1551 v1](../../claims/Yin_C_A1551_v1.md#decision-initial) as submitted at 02:37 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the submission and then its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on the submission.
The argument establishes all the stated conclusions.

The projections of the two associated lists are free because \(c=vf^{-1}\) and \(v=cf\) give the two changes of basis and distinct successive conjugating indices leave nonzero intervening powers of \(f\).
This also covers trivial or repeated labels in \(H\).
The HNN extension therefore embeds the base, and the fixed vertex of any finite cyclic subgroup puts its torsion into a conjugate of the torsion-free base.
Equation (3) recovers the marked generators using only \(u,v\), with finitely many added relations independent of the matrix.
The height map respects each relation.
In the base the map killing \(H,v\) and sending \(f\) to \(1\) sends \(c^j\) to \(-j\), excluding the next pinch after \(u^{-1}v^ju=c^j\) for every \(j\ne0\).
For \(k=1\) the two powers are already distinct in the free factor, and passing to the inverse of \(u^k\) covers negative \(k\).

Each \(f^{\pm1}\) contributes four letters and a single downward excursion in the second coordinate.
The four runs in (3) start at heights \(0,1,1,0\), and the excursions inside \(c^{\pm1}\) lower the first coordinate by one from \(0\) or \(-1\).
Thus the \(16i+6\) letters give the asserted closed path.
Inversion retraces it, concatenation restarts at zero and suffix sums negate complementary prefix sums.
The two action-order intervals consequently apply across all words.

Subtracting augmentation entrywise gives the input expansion.
In action order each increment adds the image of the current value under the letter minus the current value.
The two pivots thus give \(T\) and \(I-(L-JC)F\), with the triangular pivot a product of elementary shears.
Bounded invertible factors preserve kernel dimension by the induced isomorphism of kernels and preserve bounded invertibility in both directions.
The summed trace makes the full logarithm additive across blocks, and shear multiplication preserves it even at \(-\infty\).
The right cosets give identical copies of the original action with the same trace at the identity.
Consequently zero kernel dimension also transfers injectivity and gives the claimed equality for logarithms omitting zero.

With just one letter type present the total increment of each word vanishes.
This kills the quadratic correction in the formula for \(M_A^{-1}\).
The commuting determinant is one by the first pair of pivots, and setting the other variable to one leaves \(M_A\) and an identity block on the diagonal.
Its Laurent inverse is bounded on the circle, where the summed logarithm of its singular values is pointwise zero.
This proves the required zero logarithm for each cyclic pivot.
The remaining Schur expression has its last \(F_U\) on the right, and pivoting at the two identities in a block matrix with off-diagonal entries \(X,Y\) exchanges \(I-XY\) and \(I-YX\) without inverting either factor.
The resulting \(B_U B_V\) puts all \(u\)-powers before all \(v\)-powers, and either specialization at one kills the product.

For (5), column \(r\) of \(F_A D_A^{-1}L_{AB}\) gives the later increments in its own word with initial exponent shifted by \(-S_r\).
They sum to \(z^{-S_r}-1\), including zero for an empty tail.
Adding the direct column of \(C_B\) after weighting therefore gives precisely \(z^{-S_r}\) times that column.
The row factor from \(F_A D_A^{-1}J_A\) now gives the same exponent shift for the \(JC\) term even when the words differ.
Each exponent difference lies in \([-2,2]\).
After expanding integral or Gaussian integral weights into units, \(N\) counts the length bound with repetitions.
Each entry of \(JC\) uses at most one unit, giving coefficient sum at most four per entry of \(B_A\).
There are at most \(N^3\) products of such entries and at most \(N\) diagonal units.
The scalar identity handles the all-empty expansion irrespective of input size.

### Source scope

I found the source coverage adequate for these uses.
I checked the normal-form and tree conventions through C413 and the [normal-form](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [vertex-stabilizer](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) readings of DW13 v3.
For C513 I checked the [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and the [HS07 multiplicativity and trace conventions](../literature/HS07/Yin_U001.md#affiliated-logarithms).
These inputs apply to the bounded matrices here without any local indicability hypothesis.
I used the recorded source inspections without a new audit of the originals.
C1544 supplies a comparison for the embedding and increment equations.
This review covers C1551 alone and makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1551_v1.md#statement) | All marked groups, matrices and coefficient choices, the group assertions, (1)–(2), invertibility, injective logarithms and bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1551_v1.md#argument) | Whole proof including (3)–(5), both orders of reading the words, the two types of pivots, cross-word terms and empty input. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Base injection, oriented HNN reduction and the finite cyclic fixed point argument. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup compatibility, summed full logarithms and bounded shears. |
| [Finding](#finding) | [C1544](../../claims/Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | Comparison only with the earlier free lists and ordered increment system. |
