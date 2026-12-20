---
author: Yin
---

# Normalization of a varying scalar free rational function

A sequence of scalar rational functions can tend to zero through cancellation of all leading terms in a linear representation.
Dividing by a small number may then destroy boundedness of the coefficients.
We give a choice of one scalar and a new representation with converging coefficients, a full limiting denominator and a nonzero limiting function.
A finite matrix center permits the same construction when no scalar center is available.

## Statement

### A regular limiting representation

Use the free field \(\mathbb F\) of the free algebra \(\mathbb C\langle x_1,\ldots,x_g\rangle\).
Call a square affine matrix full if it is invertible over \(\mathbb F\).
Suppose \(M_j(x)\) are square affine matrices of fixed size \(b\) tending coefficientwise to a full \(M(x)\), and \(c_j,d_j\) are convergent constant complex rows and columns of length \(b\), respectively.
Then \(M_j\) are full for all sufficiently large \(j\).
Assume
\[
                            f_j=c_j M_j^{-1}d_j\ne0
                                   \quad\text{in }\mathbb F
\]
for those \(j\).

After passage to a subsequence there are bounded positive numbers \(\alpha_j\) with a limit in \([0,\infty)\), an integer \(k\ge1\), square affine matrices \(H_j\) of size \(bk\), and constant rows and columns \(u_j,v_j\), all the latter data converging coefficientwise, such that
\[
       f_j/\alpha_j=u_j H_j^{-1}v_j,\qquad
       H=\lim H_j\text{ is full},\qquad
       u H^{-1}v\ne0,\qquad u=\lim u_j,\quad v=\lim v_j .           \tag{1}
\]
Here \(k\) can be taken to be the size of any finite complex matrix point \(A\) where \(M(A)\) is invertible.
If \(c M^{-1} d=0\) for the original coefficient limits, then \(\alpha_j\to0\).

More precisely \(H_j\) is obtained from a sum of \(k\) copies of \(M_j\) by constant invertible row and column transformations.
The equality in (1) holds at substitutions into any unital complex algebra where \(M_j\) is invertible.
The untransformed and transformed expressions thus have exactly the same invertibility requirement on that denominator.
No boundedness assertion is made for the changes of bases.

## Argument

### Testing a scalar expression

We use [the affine substitution and rank facts in C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
A full complex affine matrix has an invertible substitution at a finite complex matrix tuple.
Conversely an invertible such substitution implies fullness, since free-field rank is the inner rank over the free polynomial algebra and any factorization through a smaller size survives every substitution.
A finite list of full matrices admits a common such substitution by taking one for their block diagonal sum.
In particular \(M_j(A)\to M(A)\) proves eventual fullness.

For a full affine matrix \(B\) and a scalar expression \(a B^{-1}e\) with constant row and column, the expression is nonzero over \(\mathbb F\) if and only if it has a nonzero value at some finite tuple with \(B\) invertible there.
Indeed a nonzero expression makes
\[
                         \begin{pmatrix} B&e\\ a&0\end{pmatrix}
\]
full by the Schur formula, hence the two matrices have a common invertible substitution.
A zero expression makes the free rank of the border equal to the size of \(B\), so the upper bound by polynomial factorization forces zero output at every such substitution.
It is enough that a single entry of the finite output be nonzero to conclude nonvanishing over \(\mathbb F\).

### Expansion at a matrix tuple

Use \(A=(A_1,\ldots,A_g)\) as in the statement.
Introduce \(gk^2\) independent noncommuting letters \(z_h\) in \(g\) matrices \(Z_l\) of size \(k\), indexed by \(h=(l,r,s)\).
Use the tensor order with the \(b\) coordinates first and the \(k\) coordinates second.
Write
\[
        M_j(A+Z)=M_j(A)\left(I-\sum_h B_{j,h}z_h\right),\qquad
        C_j=c_j\otimes I_k,\qquad E_j=M_j(A)^{-1}(d_j\otimes I_k).
\]
All these constant data converge.
The matrix output in the enlarged letters is
\[
                 G_j(Z)=C_j\left(I-\sum_h B_{j,h}z_h\right)^{-1}E_j.
\]
At a substitution by matrices of size \(a\), this is exactly the original scalar expression on the \(ka\)-dimensional tuple with blocks \(A_l\otimes I_a+Z_l\).
Write \(B_{j,w}\) for the ordered product along a word \(w\), with the empty product equal to the identity.
For the general realization and coefficient conventions see [Porat and Vinnikov, Theorem 2.4 and Lemma 2.12](../audits/literature/PV21/readme.md#yin).
Here the affine factorization gives the expansion directly by the geometric series.
The coefficients in the expansion are \(C_j B_{j,w} E_j\).

For each \(j\) some such coefficient is nonzero.
If all vanish, then at every fixed matrix size the output is zero on a neighborhood of \(Z=0\) by the geometric series.
The entries are ordinary rational functions of the matrix variables, so they vanish everywhere the denominator is invertible at that size.
This covers all substitutions in the original letters of sizes divisible by \(k\), and thus every size by taking direct sums of a tuple with itself.
The preceding scalar test would give \(f_j=0\).
Conversely, any nonzero word coefficient gives a finite substitution with nonzero output.
For a word of length \(l\), use matrices of size \(l+1\) whose entries in position \((i,i+1)\) are one for the letter at position \(i\) of the word and zero for the other letters, all other entries zero.
The upper right entry in the matrix-size coordinates of the finite geometric series selects exactly that coefficient.
The constant coefficient is tested by zero increments.
This also proves that if \(c M^{-1}d=0\), every word coefficient of the original limiting expansion vanishes.

### A bounded collection of words and a basis

There is a finite collection of words \(W\) containing the empty word with the following property.
For every letter \(h\) and \(w\in W\), the columns of \(B_{j,h} B_{j,w} E_j\) are linear combinations of the columns of \(B_{j,w'}E_j\), \(w'\in W\), with coefficients bounded independently of \(j\).
To see this take formal matrices \(B_h,E\) of the indicated shapes with independent commuting entries and work over the polynomial ring in these entries over \(\mathbb C\).
It is Noetherian by [the Hilbert basis theorem](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
Submodules of its finite free module of rank \(bk\) are finitely generated, by projecting to one coordinate ideal, lifting generators and inducting on the kernel.
Apply this to the submodule generated by columns of \(B_w E\) for all words.
A finite subset of these columns already generates, by expressing a finite generating set in them.
Use their words and the empty word as \(W\).
In particular all products by one additional letter have expressions with polynomial coefficients in the entries.
There are finitely many of these expressions for \(w\in W\), and the actual entries are bounded, proving the assertion.
All word columns are spanned after specialization, including when dimensions drop.

Take
\[
           \alpha_j=\max_{w\in W,\,r,s}
                                |(C_j B_{j,w} E_j)_{rs}|.
\]
It is bounded, converges and is positive by the preceding two steps.
It tends to zero if the original scalar limit vanishes.
Make a matrix of columns consisting of all columns of \(B_{j,w}E_j\), \(w\in W\), and the columns of \(\alpha_j I_{bk}\).
Choose a square submatrix \(P_j\) of these columns with determinant of largest modulus, using all rows.
It is invertible.
Every listed column has coordinates of modulus at most one in this basis by Cramer's rule.

The transformed data
\[
    \widehat B_{j,h}=P_j^{-1}B_{j,h}P_j,\qquad
    \widehat E_j=P_j^{-1}E_j,\qquad
    \widehat C_j=\alpha_j^{-1} C_j P_j
\]
are bounded.
For the first assertion use the controlled linear combinations above on the word columns and bounded entries of \(B_{j,h}\) on the scaled coordinate columns.
The second assertion uses the empty word.
For the last one use the defining maximum for \(\alpha_j\) on word columns and boundedness of \(C_j\) on the added columns after cancellation.
Pass to a subsequence on which these matrices converge and denote the limits by dropping the index \(j\).
The maximum of the moduli of the word coefficients for the transformed data on \(W\) equals one, hence the limiting data have some nonzero word coefficient.

### Returning to the original letters

Write
\[
         K_j(Z)=I-\sum_h\widehat B_{j,h} z_h
                  =P_j^{-1} M_j(A)^{-1} M_j(A+Z) P_j .
\]
At every substitution the constants are amplified as needed.
Use the affine substitution
\[
                Z_l=I_k x_l-A_l,\qquad H_j(x)=K_j(I_k x-A).
\]
Here \(I_k x_l\) has entry \(x_l\) on each diagonal and zero elsewhere.
After permutation of indices \(M_j(I_k x)\) is a direct sum of \(k\) copies of \(M_j(x)\).
This proves the assertion on invertible transformations, at any substitution over a unital complex algebra.
The coefficients of \(H_j\) converge.
At invertible evaluations,
\[
   \widehat C_j H_j(x)^{-1}\widehat E_j
                    = I_k\, c_j M_j(x)^{-1}d_j/\alpha_j .          \tag{2}
\]
Take \(u_j\) to be the first row of \(\widehat C_j\), \(v_j\) the first column of \(\widehat E_j\).
This gives the first identity in (1).

It remains to show that specializing the enlarged variables has preserved a nonzero limiting value and a full denominator.
At every finite tuple \(Z\) of matrix size \(a\) we have
\[
        \det K_j(Z)=
          \frac{\det M_j(A\otimes I_a+Z)}{\det M_j(A)^a} ,
\]
where the notation for \(Z\) on the right means the matrices of size \(ka\) assembled from the blocks.
The equality passes to the limit because the determinant on the bottom has nonzero limit.
In particular at a tuple \(X\) of size \(t\),
\[
                         \det H(X)=
                    \frac{\det M(X)^k}{\det M(A)^t}.                \tag{3}
\]
The right side is nonzero at \(X=A\), proving fullness.

Use the word substitution above on a nonzero coefficient of the transformed limiting data, at some size \(a\).
Then \(K(Z)\) is invertible by strict upper triangularity of the increments and
\(\widehat C K(Z)^{-1}\widehat E\ne0\).
Put \(X=A\otimes I_a+Z\), now a tuple of ordinary matrices of size \(ka\).
The determinant formula gives invertibility of \(M(X)\), and (3) gives invertibility of \(H(X)\).
At this **same** \(X\) the scalar output using \(u_j,H_j,v_j\) equals the matrix output
\(\widehat C_j K_j(Z)^{-1}\widehat E_j\) for all sufficiently large \(j\).
Indeed the first equals \(c_j M_j(X)^{-1}d_j/\alpha_j\) by (2), and the second equals the very same matrix by the expansion at \(A\).
Both have size \(ka\).
Taking limits shows \(u H(X)^{-1}v\ne0\).
The scalar test at the beginning proves nonvanishing in (1).

## Current assessment

[Selected decision](#decision-reviewed-free-normalization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:27 |
| status | open |
| reason | Recover a nonzero leading scalar rational function under arbitrary coefficient cancellation, on the original letters, with a new denominator regular at its limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Normalization of a scalar output of a converging realization with full limiting affine denominator, bounded scalar factor and repeated invertibility at arbitrary substitutions. |
| argument | [Argument](#argument) | Finite scalar witnesses, expansion at an arbitrary finite center, finite generation of the word columns, maximal minors, preservation of determinant values and the nonzero output on the original letters. |
| dependency | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner rank, finite invertibility witnesses and the scalar bordered test for affine matrices. |
| dependency | [C_F0091](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Stacks Project, Lemma 10.31.3 on Noetherianity of a polynomial ring over a field. |
| support | [PV21](../audits/literature/PV21/readme.md#yin) | Theorem 2.4, Definition 2.7 and Lemma 2.12 for the known matrix center, repeated substitution and word coefficient constructions. The affine case is calculated directly. |

### Decision reviewed-free-normalization

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:31 |
| status | proved |
| reason | A fixed collection of words controls a basis after adjoining scaled coordinate columns. The determinant identities preserve both required domains at the same finite tuple witnessing the nonzero limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Normalization of a scalar output of a converging realization with full limiting affine denominator, bounded scalar factor and repeated invertibility at arbitrary substitutions. |
| argument | [Argument](#argument) | Finite scalar witnesses, expansion at an arbitrary finite center, finite generation of the word columns, maximal minors, preservation of determinant values and the nonzero output on the original letters. |
| dependency | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner rank, finite invertibility witnesses and the scalar bordered test for affine matrices. |
| dependency | [C_F0091](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Stacks Project, Lemma 10.31.3 on Noetherianity of a polynomial ring over a field. |
| support | [PV21](../audits/literature/PV21/readme.md#yin) | Theorem 2.4, Definition 2.7 and Lemma 2.12 for the known matrix center, repeated substitution and word coefficient constructions. The affine case is calculated directly. |
| review | [R921](../audits/reviews/Yin_R_A0921_v1.md#finding) | Whole normalization argument, including all matrix centers, word columns, transformations at arbitrary substitutions and specialization of the limiting output. |
