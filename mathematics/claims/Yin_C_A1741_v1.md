---
author: Yin
---

# Rank and support diameter in the polynomial index of a free group matrix

The degree bound on a polynomial cokernel can use the rank of the varying part of the matrix instead of its full size.
This matters for singular values away from zero, where a shift by a scalar can make a very large matrix invertible.
There is also a geometric improvement from the midpoint of a path in the free group tree, even when the midpoint is not a vertex.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
Use the [shear substitution and polynomial index of C1739](Yin_C_A1739_v1.md#both-signs-of-each-letter) and the [strict block argument of C1740](Yin_C_A1740_v1.md#counting-only-the-blocks-that-can-approach-zero).

## Statement

Take a free group \(\Gamma\) on finitely many specified generators, with reduced word length \(|\cdot|\).
Use free-field rank, equivalently regular rank with summed trace.
Write \(\iota(Q)\) for the group algebra index of [C1739](Yin_C_A1739_v1.md#statement) for a full square matrix \(Q\) over \(\mathbb C\Gamma\).
Here full means invertible over the free field.

1. For a square matrix \(B\) of rank \(r\) with words of length at most \(D\) and a complex scalar \(z\ne0\) such that \(zI+B\) is full,
   \[
                            \iota(zI+B)\le 2rD .                             \tag{1}
   \]
2. In row \(a\) of a full square \(Q\) let \(d_a\) be the diameter of its support in the metric \(d(g,h)=|g^{-1}h|\), taking the union over columns.
   In column \(b\) let \(e_b\) use the metric \(d'(g,h)=|gh^{-1}|\), taking the union over rows.
   Then
   \[
                    \iota(Q)\le\sum_a d_a .                                   \tag{2}
   \]
   The number of group algebra noninvertible blocks in the stabilized triangular forms of C1739 is at most \(\min(\sum_a d_a,\sum_b e_b)\).
   These bounds for the count hold also after any row and column translations, since these are invertible changes of bases.

Consequently, for the full submatrix in [C1740](Yin_C_A1740_v1.md#statement) one can use the smaller sum of diameters in place of the denominator \(2rD\) in its exponent.
A zero bound gives a gap above zero.
This improvement is sharp for every common positive row diameter \(d\) and rank \(r\).
Similarly the denominator \(2rD\) from (1) works for the positive singular mass of the full shift, even when the size is much larger than \(r\).

## Argument

### Polynomial columns of bounded rank

Let \(D_0\) be a division ring over \(\mathbb C\), and \(t\) central.
Suppose \(F(t)\) is a square polynomial matrix of degree at most \(k\) with
\[
                        \operatorname{rk}_{D_0} F(a)\le l
                                  \qquad(a\in\mathbb C).
\]
Suppose \(M=I+F\) is invertible at zero.
We prove
\[
                                b(M)\le kl                                   \tag{3}
\]
for the polynomial cokernel dimension [C1739 (2)](Yin_C_A1739_v1.md#substitutions-and-the-polynomial-index).
In this reference the index is defined on polynomial columns, with dimensions on the right.

Let \(N\) be the image of \(F\) on polynomial columns and \(N_j\) its subspace of degree at most \(j\), with \(N_{-1}=0\).
Evaluation at \(j+1\) distinct complex points is injective on \(N_j\) by scalar interpolation.
Each evaluation lands in a space of dimension at most \(l\), so \(\dim N_j\le(j+1)l\).
The increments \(\dim N_j-\dim N_{j-1}\) are nondecreasing, since multiplication by \(t\) injects each successive quotient into the next.
Hence all increments are at most \(l\).

The map \(M\) is injective by its constant term.
It takes \(N_j\) into \(N_{j+k}\), so the image of \(N_{j+k}\) in its cokernel has dimension at most \(kl\).
These images exhaust that cokernel because every column \(v\) is congruent to \(-Fv\) modulo the image of \(M\).
This proves (3).

Apply (3) after the [two-by-two substitution of C1739](Yin_C_A1739_v1.md#both-signs-of-each-letter), with \(D_0\) the free field on the entries of the matrices \(B_i,C_i\) there.
Use \(F\) given by substituting into \(z^{-1}B\), so \(k\) can be taken to be the integer part of \(D\).
The index is unchanged by the invertible constant factor \(z\).
The constant term of \(M\) is invertible by fullness of \(zI+B\), as proved in C1739.

At every complex \(a\) all the substituted letters are invertible two-by-two matrices over \(D_0\), and \(F(a)\) has rank at most \(2r\).
For this last assertion use the [rational border argument in C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
The target \(D_0\) lies in a free group affiliated algebra.
For the polynomial border a free inner-rank factorization of width \(w\) gives width \(2w\) under substitution into two-by-two matrices over \(D_0\).
The pivot for the inverse letters stays invertible, so subtracting its doubled size proves the bound.
Equivalently the factorization can be used directly over the division ring after substitution.
This verifies (1).

### Midpoints

Left translate each row separately.
A finite set of diameter \(d_a\) in the word tree lies in the closed ball of radius \(d_a/2\) about the midpoint of a path attaining the diameter.
Indeed project a point onto that path and use its two endpoint distance bounds.
For \(d_a=2k\) translate the midpoint to the identity.
Both rows after the shear substitution have degree at most \(k\).

For \(d_a=2k+1\) translate one endpoint of the middle edge to the identity.
All words have length at most \(k+1\), and every word of length \(k+1\) begins with the **same signed letter**, the edge going to the other endpoint.
In (3) of C1739 the coefficient of degree one of this letter has rank one over \(D_0\).
It is \(B_i e_{12} C_i\) for the generator or \(-C_i^{-1}e_{12}B_i^{-1}\) for its inverse, where \(e_{12}\) is the matrix unit.
Thus in the entire doubled row the top coefficients have image in one common line, since this first factor acts last on columns.
By an invertible constant change on the two output coordinates over \(D_0\) the two resulting row degrees are at most \(k+1,k\).
This does not change the cokernel dimension.
The row translations also preserve the index by additivity and the zero criterion of C1739.
The polynomial degree bound of that result now gives (2).

The block count is at most \(\iota(Q)\).
For the column version, transpose and reverse words as in C1739.
Reversal preserves length and converts the indicated column metric to the row metric.
Reverse the block order as well, preserving the number of blocks without algebraic inverse.

### Singular mass

Apply [C1740, the block count step](Yin_C_A1740_v1.md#counting-only-the-blocks-that-can-approach-zero) with either upper bound on the number of blocks.
That proof uses the count only for the number of diagonal inversions which can cost \(1/t\) at singular threshold \(t\).
If the count is zero the full submatrix has a bounded inverse and the comparison with the original rectangular matrix gives the gap.
For sharpness take \(Q=(1-x)^d I_r+J_r\) on the infinite cyclic group with the superdiagonal matrix of C1740.
Every row and column has diameter \(d\).
The positive-word example there gives singular mass comparable to \(s^{1/(rd)}\) at zero.

## Current assessment

[Selected decision](#decision-reviewed-support-diameter)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:45 |
| status | open |
| reason | The shift, diameter improvements and implications for singular mass await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank-sensitive index of a full shift, support diameters for stabilized block counts, singular estimates and sharpness. |
| argument | [Argument](#argument) | Polynomial image filtration and interpolation, rational rank comparison after shearing, and a common leading line at an edge midpoint. |
| dependency | [C1739](Yin_C_A1739_v1.md#decision-reviewed-word-index) | Polynomial index, group algebra shear, triangular counts and invariance under invertible changes. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Rational substitution bound from a polynomial border and free inner rank. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Passage from a block count to the power bound or gap, and the positive-word cyclic examples. |

### Decision reviewed-support-diameter

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:48 |
| status | proved |
| reason | I accept the proof. The filtered image bound uses only evaluation at central scalars, and the common leading line is available for either sign of the central edge. Reversing words gives the count without an invariance assumption on the index. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank-sensitive index of a full shift, support diameters for stabilized block counts, singular estimates and sharpness. |
| argument | [Argument](#argument) | Polynomial image filtration and interpolation, rational rank comparison after shearing, and a common leading line at an edge midpoint. |
| dependency | [C1739](Yin_C_A1739_v1.md#decision-reviewed-word-index) | Polynomial index, group algebra shear, triangular counts and invariance under invertible changes. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Rational substitution bound from a polynomial border and free inner rank. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Passage from a block count to the power bound or gap, and the positive-word cyclic examples. |
| review | [R1701](../audits/reviews/Yin_R_A1701_v1.md#finding) | Independent verification of the full shift, both diameter bounds, implications for the small spectrum and the cyclic example. |
