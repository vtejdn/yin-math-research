---
author: Yin
---

# Independent review of the single-position comparison for powers of one shift

## Finding

At 2027-01-02T02:06 UTC a separate agent for Yin reviewed the complete statement and argument of C3002 v1 and found no gap in either conclusion.
The reviewer had no role in developing the proof.
This initial review used the fixed mathematics, the A0006 v2 contract and the applicable rules, without prior assessments, reviews, development discussions or author defenses.
The checks below cover all new reasoning and the applicability of the cited inputs.
The upstream theorems are taken as given at the indicated scopes.

### The integral matrices and their limit

The denominators in the projection list divide \(30\), and the two copies of each complementary pair contribute \(2I_3\) to the sum of squares even when a projection is zero.
The opposite signs cancel in the sum and contribute the factor \(2\cdot30^2\) in the sum of squares, giving \(mc=3600|\mathcal E|\).
Two ordered differences of the listed representatives differ by less than \(4t^3<m\) in absolute value.
For \(i>j\), division of \(b_i-b_j\) by \(2t^2\) recovers \(i-j\) as quotient and \((i-j)(i+j)\) as remainder.
This verifies the intersection bound for every nonzero shift, including those that cross the end of the list.

The cyclic permutation of the basis defines an action of the infinite cyclic group even though the action has finite period.
Projection onto the exponent and then restriction to the free abelian kernel verify torsion-freeness of the semidirect factor.
The finite basis relations and the action give a finite presentation, and the factor \(V\) has the required properties by C2964.
Each \(U_n\) is self-adjoint over the integral group ring.
Conjugating \(Y_n\) by \(\operatorname{diag}(I_3,-I_3)\) gives \(Y_n^{-1}\), so their logarithmic determinants are both equal and opposite.
Both operators are boundedly invertible, hence the omitted logarithms vanish with the summed trace of the contract.
Each Gram matrix therefore has zero trace logarithm, and adding the second positive Gram matrix gives the join bound.

Conjugation by \(s^{-j}\) replaces \(f_i\) by \(f_{i-j}\).
Summation in \(j\) kills the off-diagonal blocks by \(\sum_iD_i=0\), giving the stated mean and the ordered factors in (2).
The right-coset restriction preserves the trace, and the abelian factor gives independent continuous laws on \([1,5]\).
Almost surely the maximum \(M>1\) has a unique index \(h\), and only \(i=h+j\) can contribute after division by \(M^n\) and passage to the limit.
Consequently \(M^{-2n}H_n\) converges in each such fiber to \(cI_3\), and \(M^n H_n^{-1/2}\) converges to \(c^{-1/2}I_3\).
This yields the limit in (2) without commuting \(H_n\) through \(U_{n,j}\).
The common bound \(m\) follows from the sum \(mI_6\), so a word of length \(k\) has integrable bound \(m^k\) even near ties.

### From the fourth moment to one fixed inequality

The sector \(h=0\) has mass \(1/m\), and its normalized trace factors as the normalized two-dimensional trace times the regular matrix trace divided by three.
The half-differences there give C3001 with the flip as \(J\), \(\lambda=30/\sqrt c\) and both copies of each complementary pair.
On every other sector at most one selected position differs from \(\operatorname{diag}(I_3,0)\), so at most one variable survives.
Every ordinary tuple normalized by its own mean has letters between zero and \(mI\), hence its half-differences satisfy C3001's fixed norm bound in every dimension.
The finitely many real fourth coefficients converge by word convergence, giving (3) with a single threshold in \(n\).

The disjoint residue pairs give \(\|d_x\|_\infty\le2\) and total mass zero.
The smallest tested weight is at least \(1/m-8u>0\) when \(16Rmu\le1/2\), and rational \(u\) may decrease further in any prescribed neighborhood.
Only the congruence identity (3) of C2998 at order one is required.
In \(2F\) the fourth coefficient is \(-\mathcal Q(x)/4\).
The fourth difference kills lower powers and multiplies the fourth coefficient by \(24u^4\).
Its absolute weights sum to \(16\), so the stated fifth-order remainder and a volume discrepancy \(\epsilon\) give an error bounded by a constant times \(u+\epsilon u^{-4}\) after division.
Interpolation in each variable uses five distinct nodes, with a fixed inverse independent of both \(n\) and matrix size.
Choosing \(u\) before \(\epsilon\) therefore gives a positive uniform distance on one finite grid of tests.

For each fixed weight \(p\) the normalized mixture lies between \(m\min_j p_j\) and \(m\max_j p_j\) times the identity.
This justifies passage to the logarithm by polynomial approximation and bounds the ordinary test vectors as well.
The limiting regular vector retains the positive distance from their closure.
For ordinary tuples of sizes \(a,b\), direct sums of \(k,l\) copies give trace weights \(ka/(ka+lb)\) and \(lb/(ka+lb)\), dense in the segment as the multiplicities vary.
Thus the closure is compact and convex, and projection onto it gives the stated separating inequality with the indicated sign.
Boundedness permits rational approximation of the normal, and adjustment at the zero uniform coordinate makes the cleared integer coefficients sum to zero.
The positive margin survives for all sufficiently late \(n\) simultaneously against every ordinary tuple.
Any test-independent subtractions cancel, giving the asserted error by the triangle inequality.

### Binary approximation, regularization and products

For \(i\ne j\), use \(s^{-i}Y_ns^i\) as the input and \(s^{j-i}\) as the distinguished label.
The exponent map followed by an irrational rotation gives one exact real table assignment whose distinguished image has no positive power equal to the identity.
The constant sequence witnesses \(q=\infty\) for any such finite table.
C2951 supplies the regularization formula alone, and C2966 allows the general table used by C2972.
For fixed \(n\) and a power of two \(a\ge\max(1,\|Y_n\|)\), the norm of \(I-Y_n^*Y_n/a^2\) is strictly below one.
The regularization commutes with conjugation and converges in norm, so the finitely many tested volumes preserve half the gap at high precision for that \(n\).
C2972 applies separately to each regularized pair at fixed precision for all binary tensor orders and laws.
Its quantifiers allow the ordinary data to depend on the pair.

The positive and negative integer multiplicities have equal nonzero total \(d\).
Product laws factor the mixtures, so additivity of the trace logarithm gives a gap of at least \(\delta/d\) per factor with the same tuple throughout.
For \(N\ge d\), the completed blocks occupy \(d\lfloor N/d\rfloor/N\ge1/2\) of the positions, and identical uniform padding cancels.
These are strictly positive rational product laws with potentially different marginals.
The result gives a fixed simultaneous obstruction and leaves the individual and uniform determinant bounds in A0006 v2 undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3002 v1 statement](../../claims/Yin_C_A3002_v1.md#statement) | Both conclusions, all quantifiers, trace conventions, regularization and binary scope. |
| [Finding](#finding) | [C3002 v1 argument](../../claims/Yin_C_A3002_v1.md#argument) | Entire proof from sparse placement through the signed comparison and product laws. |
| [Finding](#finding) | [C3001 v1 projections](../../claims/Yin_C_A3001_v1.md#projections-from-a-finite-presentation) | Projection list, denominators and labels. |
| [Finding](#finding) | [C3001 v1 fourth polynomial](../../claims/Yin_C_A3001_v1.md#allowing-other-summands) | Distinguished summand, remaining sectors and coefficient gap at fixed norm. |
| [Finding](#finding) | [C3000 v1 pair conditions](../../claims/Yin_C_A3000_v1.md#a-single-integral-input) | Meaning of the join and infinite table order for every pair. |
| [Finding](#finding) | [C3000 v1 construction](../../claims/Yin_C_A3000_v1.md#passing-to-two-relative-matrices) | Group, shear, join and relative-shift argument adapted to the new cycle. |
| [Finding](#finding) | [C2998 v1 volumes](../../claims/Yin_C_A2998_v1.md#centering-by-the-arithmetic-mean) | Probability traces and normalization at one position and on tensor products. |
| [Finding](#finding) | [C2998 v1 congruence](../../claims/Yin_C_A2998_v1.md#reading-symmetrized-products-of-moments) | Equation (3) at order one and additivity over independent blocks. |
| [Finding](#finding) | [C2951 v1 regularization](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) | Formula for the positive regularized Gram matrix only. |
| [Finding](#finding) | [C2972 v1 binary hypotheses](../../claims/Yin_C_A2972_v1.md#relative-singular-lists) | General finite table, positive lower bound and infinite order at fixed precision. |
| [Finding](#finding) | [C2972 v1 binary comparison](../../claims/Yin_C_A2972_v1.md#all-binary-tensor-mixtures) | All orders and distributions for each pair separately. |
| [Finding](#finding) | [C2964 v1 group](../../claims/Yin_C_A2964_v1.md#a-single-presentation) | Fixed finitely presented torsion-free group used in C3001. |
| [Finding](#finding) | [C2966 v1 order](../../claims/Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) | Quantifiers defining infinite table order. |
| [Finding](#finding) | [C2966 v1 inputs](../../claims/Yin_C_A2966_v1.md#the-two-differences) | Regularized matrices for the general group and distinguished element. |
| [Finding](#finding) | [C513 v1 shear](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Invertible shear and equality of the two logarithm conventions. |
| [Finding](#finding) | [C1192 v1 trace identity](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Bounded positive congruence and differentiation of the trace logarithm. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero summed trace and limits of the implication for the two lower-bound questions. |
