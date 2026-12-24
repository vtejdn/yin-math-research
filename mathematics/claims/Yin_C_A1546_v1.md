---
author: Yin
---
# Arbitrary logarithmic profiles with a prescribed commuting determinant

In the quadratic encoding of [C1544](Yin_C_A1544_v1.md#statement) one can keep a fixed group, fixed pair, bounded row and column sums and a bounded inverse for each output, while prescribing the limiting list of scaled negative logarithms.
The cost of the encoding on this list is of the same order as the contribution of the auxiliary coordinates in [C1222](Yin_C_A1222_v1.md#statement).
This gives a quantitative obstruction at nilpotency index three.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

There is a fixed finitely presented torsion-free group \(\Gamma=\langle x,y\rangle\) with an epimorphism to \(\mathbb Z^2\) sending \(x,y\) to its standard basis.
Use regular traces summed on matrix diagonals.
Let \(\eta=10^{-10}\).
For every nonnegative decreasing integrable function \(f\) on \((0,\infty)\) and every sufficiently large real \(P\) there are positive integers \(D,n\), \(n=6m\) with \(m\) even, and integral constant \(n\)-square matrices \(A,B\) satisfying [C1544 (1)](Yin_C_A1544_v1.md#statement), such that
\[
           L=A+I_n(x+2y)+B(x+y)(x+2y)
\]
is boundedly invertible in the regular representation.
Both \(A,B\) have cube zero, entries of modulus at most three and absolutely bounded row and column sums of absolute values.
Their ranks are \(n/2\), the ranks of their squares are \(n/6\), and their commuting determinant is fixed by \(n\) as in C1544.

Write \(w_{L,P,D}\) for the decreasing rearrangement of \(P^{-1}\log^-|L|\) in trace units \(D\), extended by zero beyond \(n/D\).
Then
\[
   n=P^{O(1)},\qquad n/D=O(P^{1-\eta}),\qquad
                   \|w_{L,P,D}-f\|_{L^1(0,\infty)}\longrightarrow0 . \tag{1}
\]
For a bounded step function of compact support the error is \(O(P^{-\eta})\).
In particular, for \(f\ne0\),
\[
             \frac{-\mathcal P(L)}{DP}\ \longrightarrow\
                                 \int_0^\infty f(u)\,du ,            \tag{2}
\]
so the negative logarithm per coordinate is unbounded.
Here \(\mathcal P\) omits zero singular values.
This concerns increasing sizes and gives no failure of determinant class for any single output.

## Argument

### Fixed labels and the supplementary summand

Use [C1222 (3)](Yin_C_A1222_v1.md#statement) on the fixed finitely presented group there, with a fixed generating list, at scale \(P/2\).
Call the matrix \(W\), of size \(M\), and use its trace unit \(D\).
In particular \(M/D=O(P^{1-\eta})\).
There are at most three terms of modulus one in each row and column of \(W\), so \(\|W\|\le3\).
For a matrix with group entries, the operator norm is at most the geometric mean of the largest row and column sums of absolute coefficients, by applying the scalar bound to the list of Hilbert norms.
That scalar bound follows by Cauchy-Schwarz in each row with the absolute coefficients as weights.

Apply the fixed [augmentation construction of C560 (4)](Yin_C_A0560_v1.md#the-reducing-summands) with \(t=2\), obtaining \(T\) on the product \(H\) with the lifted triangle group.
It is integral, boundedly invertible, has identity augmentation and size \(2M\), and uses a fixed finite set of group elements.
Its row and column sums of absolute coefficients are uniformly bounded, since the formula uses only a fixed number of additions and products with the fixed second factor.
Use the same finite generating list of \(H\) for all these matrices, including this finite set.
Then (3) of C1544 uses at most \(O(M)\) signed occurrences with word length one and bounded occurrences per row and per column.
C1544 gives the fixed group and pair in the statement, the desired coefficient bounds and \(n=O(M)\).

On a reducing summand \(T\) has exactly the singular law of \(W^*W\), so its contribution at scale \(P\) gives the input list at scale \(P/2\).
The remaining summand has trace \(M\) and contributes only \(O(M)\) to the integral of the negative logarithm.
Indeed the [spectral calculation of C560](Yin_C_A0560_v1.md#the-reducing-summands) on that summand gives
\[
     ((1-\lambda)W+\lambda I)^*((1-\lambda)W+\lambda I)
                                  +\lambda^2(1-\lambda)^2 I
\]
for the positive spectral parameter \(\lambda\) of the fixed auxiliary matrix.
For \(|1-\lambda|\le1/8\) the matrix before taking its Gram differs from the identity by at most \(1/2\).
Otherwise the last summand dominates \(\lambda^2 I/64\).
The measure on the positive part of the auxiliary matrix has finite negative logarithmic integral by C560.
This proves the stated cost.
Inserting further nonnegative values increases a decreasing rearrangement pointwise up to null sets, so the distance in \(L^1\) from the input list is at most \(O(M/(DP))\).

### Controlling the change of singular values

The encoding from \(T\) to \(L\) in C1544 uses a bounded number of matrix operations with uniform bounds in both directions after adjoining some invertible blocks of total size \(O(M)\).
Here are the details.
In the [triangular word system](Yin_C_A1544_v1.md#a-monic-affine-matrix) the diagonal pivots \(1-p,1-2p\) and their inverses are uniformly bounded by the circle formulas in that proof.
Each word block has bounded length, so its lower triangular inverse is bounded uniformly by finite triangular substitution.
This gives a bound for the direct sum independent of the number of blocks.
The copying and output maps have bounded row and column sums by the bounded occurrences already established, including the fixed norm bounds for \(s,t\) in that system.
Thus the two Schur eliminations have uniformly bounded shears and inverse shears.
The padding blocks have the same bounds as the diagonal pivots.
The last elimination in [C1544](Yin_C_A1544_v1.md#two-coefficients-with-cube-zero) uses bounded matrices by the row and column estimates for its coefficients, and \(X=x+2y\) has norm at most three and inverse norm at most one.

Explicitly, adjoining an identity of size \(2M\) to \(L\) permits the eliminations in reverse order.
After removing \(X\) there are two identity blocks of size \(2m\) and the monic matrix of size \(2m\).
Set aside the padding blocks and combine its unpadded part with the added identity.
The two Schur eliminations replace this pair by \(T\) and the direct sum of triangular word blocks.
Thus \(L\oplus I_{2M}\) is obtained from \(T\oplus D_0\) by boundedly many left and right multiplications by matrices with bounded norms and inverse norms, all bounds uniform in \(P\).
The auxiliary \(D_0\) has size \(O(M)\) and uniformly bounded norm and inverse norm.

To compare the lists at this common size, let a multiplier and its inverse have norm bounded by \(C\ge1\).
Left multiplication changes the decreasing singular values by factors in \([1/C,C]\) by comparison of the positive squares.
Indeed the spectral subspace below a threshold for one matrix intersects the spectral subspace strictly above the enlarged threshold for the other trivially, giving the dimension comparison as in [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
Right multiplication follows by adjoints.
Thus the decreasing lists of negative logarithms differ by at most \(\log C\) almost everywhere for one step.
The additions of identity blocks contribute nothing, and \(D_0\) contributes \(O(M)\) to the integral before scaling.
The total further error in the scaled lists is therefore \(O(M/(DP))=O(P^{-\eta})\).
This gives (1) with the claimed rate in the step function case.

Finally the bounded row and column sums give a uniform operator norm bound on \(L\).
The positive logarithmic integral divided by \(DP\) is \(O(n/(DP))\), tending to zero.
The negative one divided by \(DP\) is exactly the integral of the list in (1), proving (2).

## Current assessment

[Selected decision](#decision-reviewed-quadratic-profiles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:15 |
| status | open |
| reason | The uniform bounds on the encoding operations and the two list error estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary scaled negative logarithm profiles, bounded inverses at each size and unbounded negative logarithms per coordinate in the quadratic family with fixed commuting determinant. |
| argument | [Argument](#argument) | Keep one reducing summand in the augmentation step, bound all auxiliary logarithms linearly and compare the scaled lists through uniformly bounded block operations. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The spectral threshold dimension comparison. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The fixed augmentation construction, reducing summand and integrability of the auxiliary parameter. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse invertible inputs on a fixed finitely presented group and their profile bounds. |
| dependency | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | The overgroup, coefficients and operations giving the quadratic output. |

### Decision reviewed-quadratic-profiles

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:17 |
| status | proved |
| reason | I accept the transfer of arbitrary profiles after checking the fixed labels, the auxiliary spectral integral, all bounded changes of variables and the trace units after identity padding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary scaled negative logarithm profiles, bounded inverses at each size and unbounded negative logarithms per coordinate in the quadratic family with fixed commuting determinant. |
| argument | [Argument](#argument) | Keep one reducing summand in the augmentation step, bound all auxiliary logarithms linearly and compare the scaled lists through uniformly bounded block operations. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The spectral threshold dimension comparison. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The fixed augmentation construction, reducing summand and integrability of the auxiliary parameter. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse invertible inputs on a fixed finitely presented group and their profile bounds. |
| dependency | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | The overgroup, coefficients and operations giving the quadratic output. |
| review | [R1505](../audits/reviews/Yin_R_A1505_v1.md#finding) | Independent review of the full profile transfer and the step function error, including the distinction between individual and uniform inverse bounds. |
