---
author: Yin
---

# Determinant size from ordinary matrix substitutions of a free pencil

For a fixed size of linear pencil in free group generators, the full determinant is comparable to a norm formed from coefficients of ordinary determinants in finitely many matrix sizes.
The constants are independent of all the complex coefficients of the pencil.
After linearization this gives the logarithm of the full determinant of any invertible rational matrix as a difference of logarithms of two polynomials with a bounded correction.
The correction is itself the logarithm of a semialgebraic function with fixed positive lower and upper bounds.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the balanced orbit limits of C833](Yin_C_A0833_v1.md#uniformity-in-the-coefficients) and [the exact determinants of C1744](Yin_C_A1744_v1.md#statement).
The purpose is to allow singular limits of coefficients in comparisons of logarithms.

## Statement

Let \(g_1,\ldots,g_d\) be a free group basis.
Use the summed regular trace and the full determinant \(\Delta\), counting any nonzero kernel as determinant zero.
Let \(A=(A_0,\ldots,A_d)\) be a tuple of complex matrices of size \(l\ge1\), and set
\[
                       P(A)=A_0+\sum_{j=1}^d A_j g_j .
\]
There are computable positive integers \(Q,D,C\) depending only on \(l,d\), with \(D\) divisible by \(1,\ldots,Q\), with the following property.
Let \(b_{q,i}(A)\) run over the coefficients of the ordinary determinant
\[
               \det\left(A_0\otimes I_q+\sum_{j=1}^d A_j\otimes Z_j\right)
\]
in the entries of \(d\) independent generic \(q\)-square matrices \(Z_j\).
Put
\[
                    T(A)=\sum_{q=1}^Q\sum_i |b_{q,i}(A)|^{2D/q}.
\]
Then
\[
                C^{-1} T(A)^{1/(2D)}
                          \le\Delta(P(A))\le C T(A)^{1/(2D)} .         \tag{1}
\]

Let \(Y(u)\) be any fixed square matrix rational expression over this free group algebra as in [C1744](Yin_C_A1744_v1.md#statement), with scalar inputs in real coordinates \(u\).
On its domain of definition and affiliated invertibility one has
\[
          \log\Delta(Y(u))=\frac1{2D'}\log\frac{T_1(u)}{T_2(u)}
                                  +\log B(u)                         \tag{2}
\]
for a fixed positive integer \(D'\), real polynomials \(T_1,T_2\) positive there and a semialgebraic function \(1/C'\le B\le C'\).
One can compute \(D',T_1,T_2,C'\) and a semialgebraic graph of \(B\) over the rationals, with \(C'\) independent of the scalar inputs.
All scalar constants in the expression can be treated as inputs before specialization.

## Argument

### Balanced limits

By [C1746](Yin_C_A1746_v1.md#zero-tests-over-the-free-group) one can choose \(Q\) so the coefficients through size \(Q\) vanish simultaneously exactly when the pencil is not full.
This is the affine fullness test there with arbitrary scalar entries in the coefficient matrices.
Indeed finite substitutions detect fullness by [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions), and the finite cutoff and termination argument of C1746 use polynomial ideals and the semialgebraic rank test.
Use \(D=Q!\).
In the nonfull case both sides of (1) vanish.

For full pencils, \(T^{1/(2D)}\) and \(\Delta\) are positive and continuous.
For the determinant this follows from [C1745](Yin_C_A1745_v1.md#statement) on each compact set of full pencils, applied for instance to a convergent sequence with full limit and that limit.
Both quantities are unchanged by simultaneous left and right multiplication of the coefficient matrices by determinant-one matrices.
For \(T\) this follows by tensoring the changes with \(I_q\).
For \(\Delta\) use determinant multiplicativity as in [C1744](Yin_C_A1744_v1.md#polynomial-and-rational-borders).
Both scale by \(|z|^l\) when the tuple is multiplied by \(z\ne0\), since \(b_{q,i}\) is homogeneous of degree \(lq\).

By [C833 (3)](Yin_C_A0833_v1.md#uniformity-in-the-coefficients) the orbit closure under the two determinant-one actions contains a tuple that after one nonzero scalar rescaling satisfies
\[
                          \sum_j A_j A_j^*=\sum_j A_j^* A_j=I_l .
\]
Every such balanced tuple is full by the subspace test there.
Consequently the ratio in (1) for the initial tuple equals its value at a balanced tuple, by continuity at the full limit and common scaling.
The balanced tuples form a compact set, proving (1).
The constants can be found by testing successively larger integers in (1) using [C1744](Yin_C_A1744_v1.md#statement) and [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients).

### Removing inverse letters and auxiliary pivots

By [the rational border construction in C1744](Yin_C_A1744_v1.md#polynomial-and-rational-borders), on the stated domain
\[
                          \Delta(Y)=\Delta(M_1)/\Delta(M_2)
\]
for full group polynomial matrices, with scalar coefficients polynomial in the real inputs.
The denominator is the auxiliary pivot and the numerator the full border.
Insert an identity pivot if needed.
Represent each group polynomial matrix in turn as a Schur complement of a pencil with only the positive generators and the identity.
For each occurrence of a word in the image of an input coordinate, introduce successive variables for the action of its letters, starting with the rightmost.
Equations \(y=g_j x\) for a positive letter and \(g_j y=x\) for an inverse one determine these variables successively.
Use the final variables with their coefficients in the output, keeping the identity terms directly.
This gives a triangular auxiliary block with diagonal entries the identity or \(g_j\).
Its determinant is one by factoring out the unitary diagonal and using elementary shears.
Thus the resulting full pencil has the same determinant as the group polynomial by [C1744 (4)](Yin_C_A1744_v1.md#polynomial-and-rational-borders).

Apply (1) to the two pencils and take a common multiple \(D'\) of the integers \(D\) that occur.
Raising each test polynomial to the corresponding power \(D'/D\) gives \(T_1,T_2\) in (2), polynomials with rational coefficients in the real coordinates.
By (1) the function
\[
                        B(u)=\Delta(Y(u))(T_2(u)/T_1(u))^{1/(2D')}
\]
lies between the reciprocal of the product of the two comparison constants and that product.
Its graph is effectively semialgebraic by C1744, taking the positive root.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-free-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:56 |
| status | open |
| reason | The comparison at orbit limits, positive-letter borders and effective uniformity await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform comparison between the free pencil determinant and a norm of finite substitution coefficients, with a consequence for rational matrices. |
| argument | [Argument](#argument) | Pass to balanced limits where both quantities are positive and continuous. Apply the comparison twice after linearizing the rational matrix and the pivot. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Finite substitutions, balanced limits and fullness of every balanced tuple. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Finite cutoff for coefficient tests on an affine pencil, including termination of its search. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Determinant continuity on a compact set of full pencils. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Formula (4), multiplicativity, rational borders, positivity and effective semialgebraic graph of the full determinant. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination for the constant search and graph. |

### Decision reviewed-free-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:58 |
| status | proved |
| reason | I accept the proof. The determinant quotient survives the balanced orbit limit at full rank, and the two linearizations introduce only explicit pivots with the stated determinant factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform comparison between the free pencil determinant and a norm of finite substitution coefficients, with a consequence for rational matrices. |
| argument | [Argument](#argument) | Pass to balanced limits where both quantities are positive and continuous. Apply the comparison twice after linearizing the rational matrix and the pivot. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Finite substitutions, balanced limits and fullness of every balanced tuple. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Finite cutoff for coefficient tests on an affine pencil, including termination of its search. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Determinant continuity on a compact set of full pencils. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Formula (4), multiplicativity, rational borders, positivity and effective semialgebraic graph of the full determinant. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination for the constant search and graph. |
| review | [R1769](../audits/reviews/Yin_R_A1769_v1.md#finding) | Independent inspection of the full statement, scaling, balanced limits, finite tests and effective rational expression formula. |
