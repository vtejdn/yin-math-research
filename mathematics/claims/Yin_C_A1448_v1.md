---
author: Yin
---
# A single subgroup matrix for two columns after ordered cancellations

Suppose \(h\) leading terms cancel and the next step separates the two columns.
One matrix of size \(h+2\) over the stabilizer then suffices for the determinant estimate.
For each of the \(h\) earlier steps we may choose either column to pay for that step.
No integrability of the intermediate inverses needs to be assumed.
If the stabilizer is trivial, one entry with coefficients of modulus one in an integral matrix suffices for a sign bound whenever the calculation using its row terminates.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It strengthens the [two-column calculation of C1446](Yin_C_A1446_v1.md#matrices) by retaining extra rows as in [C1447](Yin_C_A1447_v1.md#rows-and-columns).
The determinant estimate uses square matrices with additional columns, which permit exact subtraction of a scalar pivot cost per cancellation.

## Statement

### Calculation over the stabilizer

Let \(K\le G\) be any discrete groups with a right-invariant total order on \(X=K\backslash G\).
Take representatives \(u_x\) with \(u_K=1\).
Use \(k\subseteq\mathbb C\) a subfield closed under conjugation, the regular traces summed on matrix diagonals, affiliated algebras \(U\), division closures \(D\) of the \(k\)-group algebras and the logarithmic rings \(\mathscr L\) of [C1446](Yin_C_A1446_v1.md#ordered-cosets-and-the-calculation).
Write \(\ell\) for the ordinary logarithm counting the kernel, and \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the kernel.
Take
\[
               A=\begin{pmatrix}p_1&p_2\\c_1&c_2\end{pmatrix}
                      \in M_2(kG),\qquad p_1,p_2\ne0 .
\]
Use \(f_i,d_i\) of C1446 for \(p_i\) and let \([v]_y\) be the left coefficient at \(u_y\) of a finite coset sum with left coefficients in \(U_K\).

Start the current row at \(c=(c_1,c_2)\).
If it vanishes, stop with rank one.
Otherwise let \(x\) be the maximum of \(f_i^{-1}(y)\) over the current support positions \(y\) in each column \(i\).
For \(v_i\) the current coefficient at \(f_i(x)\) put
\[
                     \lambda_i=v_i d_i(x)^{-1}.
\]
Always require the two \(d_i(x)\) to have full rank over \(K\).
If the \(\lambda_i\) differ, stop with rank two, requiring their difference to have full rank.
Otherwise subtract \(\lambda_1 u_x(p_1,p_2)\) and continue.
For a row initially zero use the two scalar rank tests at \(x=K\).
These rules are [C1446, (3)](Yin_C_A1446_v1.md#matrices) written with the same sign on both columns.

The requirements on the encountered coefficients are automatic if \(D_K\) is a division ring.
They also follow from integer rank on the finite subgroup matrices specified below, without that division assumption.
With these tests the indicated ranks are correct at any termination.
In particular the number \(h\) of subtractions is at most \(b\) if either of the two intersections of C1446 for the numerator supports of \(c_1,c_2\) has at most \(b\) elements.

### The determinant estimate

Suppose the first \(h\ge0\) subtractions are at \(x_1>\cdots>x_h\) and the next comparison, at \(x_{h+1}\), gives rank two.
For each \(1\le j\le h\) choose \(i_j\in\{1,2\}\) arbitrarily.
Construct a square matrix \(T\) of size \(h+2\) over \(kK\) as follows.
Take the rows
\[
                 u_{x_j}(p_1,p_2)\quad(1\le j\le h+1),\qquad c .
\]
In each row, for the first \(h\) columns of \(T\) extract the coefficients at the positions
\[
                          (i_j,f_{i_j}(x_j))\quad(1\le j\le h).
\]
For its last two columns extract the coefficients at \((i,f_i(x_{h+1}))\), \(i=1,2\).
Then \(T\) has full rank and
\[
                \boxed{\quad
                 \ell_G(A)+\sum_{j=1}^h\ell_K(d_{i_j}(x_j))
                                      \ \ge\ \ell_K(T).\quad}          \tag{1}
\]
The three quantities can be interpreted with value \(-\infty\).
In particular finiteness on \(T\) alone suffices.
At rank one we have
\[
                 \mathcal P_G(A)\ge\ell_G(p_i)\ge\ell_K(d_i(K))
                                                           \quad(i=1,2). \tag{2}
\]
The inverse of a square submatrix of the resulting rank, the Moore–Penrose inverse and the support projections have entries in \(D_G\).
They have entries also in \(\mathscr L_G\) when the lower bound is finite, using the corresponding scalar pivot at rank one.

### Bounds for integral input

Suppose \(A\) is integral with total absolute coefficient sum \(M\), and that the number of subtractions is bounded by \(b\) by the intersection test.
It suffices for the rank hypotheses to assume integer rank over \(K\) on integral matrices with
\[
       \text{dimensions}\le b+2,\qquad
       \text{total absolute coefficient sum}\le (b+1)M,\qquad
       \text{word lengths}\le 4b+6                                 \tag{3}
\]
using just words in the original group labels and their inverses which evaluate in \(K\).
If every such test has \(\mathcal P_K\ge-L\) for \(L\ge0\), then
\[
             \mathcal P_G(A)\ \ge\
                 -L-b\log\min\{\|p_1\|_1,\|p_2\|_1\}.                 \tag{4}
\]
Here \(\|p_i\|_1\) is its absolute coefficient sum.
Thus uniform bounds on the indicated subgroup tests suffice for this family.
For \(K=1\) one may take \(L=0\).
At that subgroup, for a terminating integral instance it suffices that at each subtraction at least one of the two leading coefficients be a sign to give \(\mathcal P_G(A)\ge0\), irrespective of the number of subtractions.
This includes the case where all nonzero coefficients of just one of \(p_1,p_2\) are signs.
No assertion of termination for arbitrary right orders and supports is made.

## Argument

### Triangular columns and the rank test

The formulas of [C1446](Yin_C_A1446_v1.md#descent-of-the-points) use the right action on cosets and remain valid for arbitrary coefficients of the updated rows in \(U_K\).
The only divisions needed are by the indicated \(d_i(x)\).
The proof that the next point is strictly smaller and the argument with reachable positions therefore apply.
At any point with a subtraction, both leading coefficients \(v_i\) are nonzero since at least one is and the \(\lambda_i\) agree.
At a comparison with unequal \(\lambda_i\) the [last rank comparison of C1446](Yin_C_A1446_v1.md#the-last-comparison) needs just the two final \(d_i(x)\) and the difference to be units of \(U_K\).
In particular all \(p_i\) are affiliated units by the scalar test at the first point, or at \(K\) in the initially zero case.
This verifies the rank conclusions under the given requirements, including rank one at exhaustion.

To check the requirements themselves, distinct group terms at the leading position give distinct group elements in \(K\), so \(d_i(x)\ne0\).
Use the scalar integer rank tests on these elements.
At a comparison after \(h\) subtractions form the displayed \(T\) even if the outcome is not yet known.
The first \(h\) rows on the first \(h\) columns give an upper triangular block \(P\) with diagonal \(d_{i_j}(x_j)\), since the \(f_i\) are strictly increasing.
This block has full rank.
The next row is zero on the first \(h\) columns.
Subtract from the last row the combinations of the first \(h\) rows used in all preceding subtractions, using their actual left coefficients \(\lambda_1\) at the respective steps.
These row operations work over \(U_K\), since we extract coefficients on the left.
They kill the first \(h\) entries and leave the last two rows on the last two columns equal to
\[
                        \begin{pmatrix}
                         d_1(x)&d_2(x)\\ v_1&v_2
                        \end{pmatrix}.
\]
Right scaling by the two inverses and subtraction now give
\[
                      \operatorname{rk}_K T
                           =h+1+\operatorname{rk}_K(\lambda_2-\lambda_1).
                                                                        \tag{5}
\]
Thus integer rank of this single matrix distinguishes equality from an invertible difference.
All rank operations are in actual affiliated algebras with the original trace.
In particular at termination with rank two, \(T\) has full rank.
These tests can be used successively without using \(D_K\) as a division ring.

### A square matrix with the high terms removed

Let \(x=x_{h+1}\) and write \(P_0\) for the first \(h\) columns of \(T\), including their two bottom entries.
Let \(U\) denote the two original columns on the \(h+2\) rows used to define \(T\), before coefficient extraction.
In each column \(i\) of \(U\) discard the cosets strictly higher than \(f_i(x)\), giving \(U_{\le}\).
Set
\[
                       W=[P_0,U_{\le}],\qquad W'=[P_0,U].
\]
Both are bounded square group matrices.
Use [equal-level deletion in C1425](Yin_C_A1425_v1.md#levels-and-ordered-cosets) with all row levels \(K\), first \(h\) column levels \(K\), and final two column levels \(f_i(x)\), translating each level on the right by the site.
The retained matrix is \(T\) up to right translation of the last two columns by their representatives.
Consequently
\[
                                \ell_G(W)\ge\ell_K(T).                \tag{6}
\]
Indeed the retained matrix has full rank, so take the limit in the comparison of regularized logarithms after subtracting the common dimension times \(\log t\).

Only the case \(\ell_K(T)>-\infty\) needs further proof for (1).
Now \(W\) has an inverse over \(\mathscr L_G\) by [the logarithmic criterion](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Every discarded column of coefficients at a higher coset belongs to the right \(U_K\)-column span of \(P_0\).
To see this, perform the same bottom row subtraction as in (5) on \(P_0\) and on this column.
It kills the bottom coordinate of both, since each remaining entry of the updated row is at most \(f_i(x)\) in column \(i\).
The penultimate coordinate was already zero in both.
On the first \(h\) coordinates \(P\) is invertible, proving the assertion after undoing the row operation.

Multiplying each such coefficient column by its representative on the right and adding gives \(U-U_{\le}=P_0 Z\) with \(Z\) over \(U_G\).
In fact \(Z\) is over \(\mathscr L_G\), since
\[
                    \binom Z0=W^{-1}(U-U_{\le}).
\]
Thus \(W'\) is obtained from \(W\) by a column shear over the logarithmic ring, with determinant one by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
This argument does not divide by an earlier pivot in the logarithmic ring.

For each of the first \(h\) rows of \(W'\), subtract the penultimate row multiplied on the left by \(u_{x_j}u_x^{-1}\).
This kills the final two entries and leaves \(P\) unchanged.
The resulting block lower triangular matrix has diagonal blocks \(P\) and \(A\) with its top row translated by \(u_x\).
The [bounded triangular determinant identity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) and the determinant-one row operations give
\[
               \ell_G(W)=\ell_G(W')=\ell_K(P)+\ell_G(A)
                    =\sum_{j=1}^h\ell_K(d_{i_j}(x_j))+\ell_G(A).
\]
This proves (1), with the empty block omitted for \(h=0\).
At rank one [the equal-rank submatrix bound of C1420](Yin_C_A1420_v1.md#reducing-to-scalar-sums) gives the first inequality in (2), and the ordered scalar comparison gives the second.

At full rank the pivot \(p_1\) and its scalar Schur complement are affiliated units, so their inverses lie in \(D_G\) and give the inverse of \(A\) there.
If (1) gives a finite lower bound then \(A^{-1}\) lies over the logarithmic ring by the inverse criterion.
At rank one use a nonzero pivot \(p_i\), taking one giving a finite lower bound in (2) when applicable.
The [support and inverse formulas of C1420](Yin_C_A1420_v1.md#projections-and-the-moorepenrose-inverse) give the asserted entries.
Only the chosen pivot of the original matrix is needed for this rank-one step.

### Size of the tests

Changing a row representative multiplies the corresponding row of \(T\) on the left by a unit of \(K\), and changing a coefficient representative multiplies the corresponding column on the right by a unit of \(K\).
The current row as an operator is unchanged at each subtraction, since the changed multiplier and changed row cancel.
Thus it suffices to choose short representatives separately when measuring the tests.

At the \(j\)-th comparison a word for \(x_j\) has length at most \(2j\).
Indeed an initial position of the bottom row comes from a word of length one and pulling it back by \(f_i^{-1}\) adds one inverse letter.
An entry from a previous subtraction has the coset \(x_l s\), \(l<j\), with one new letter \(s\), and its pullback adds just one more.
Use this word for the row representative, and for each extracted position in the same step use a word of length at most \(2j+1\) by choosing a maximizing letter.
An extracted coefficient consists of the row word, one group label and the inverse of the position word.
This gives the length bound in (3).
At \(K\) the identity suffices for the row word.

The extracted positions are distinct in each column type.
Thus no term of a row is used twice within that row of \(T\).
The \(h+1\) translates of the top row and the single bottom row contribute total coefficient sum at most \((h+1)M\).
The scalar tests use at most \(M\).
By the step bound, \(h\le b\) at every comparison, giving (3).

Under the logarithmic hypotheses, (2) gives the result at rank one.
At rank two use (1) with the column of smaller coefficient sum at every earlier step and \(\ell_K(d_i(x_j))\le\log\|p_i\|_1\) by the operator norm bound.
This proves (4).
For \(K=1\) the product of the positive singular values of a nonzero integer matrix is at least one, since its square is the sum of squares of all minors of maximal nonzero size by the Gram determinant expansion.
The zero matrix has omitted-zero logarithm zero.
At a sign pivot the subtracted cost in (1) vanishes, and at rank one each nonzero leading integer at the identity gives a nonnegative logarithm in (2).
This proves all the sign assertions.

## Current assessment

[Selected decision](#decision-reviewed-single-window)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:59 |
| status | open |
| reason | The rank test and the logarithmic shear without assumptions on intermediate inverses require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A square stabilizer test of linear size, determinant estimates after ordered two-column cancellation, local integer rank hypotheses and the sign consequence. |
| argument | [Argument](#argument) | Triangular rank computations, removal of earlier terms by a logarithmic shear certified by the whole matrix, subtraction of repeated rows and the size bounds. |
| dependency | [C1446](Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) | Ordered elimination, termination by shared positions and the last rank comparison with the tested units. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Equal-level and scalar comparisons with ordered cosets. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Inverse criterion and multiplicativity in the logarithmic ring. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular determinant identity without prior logarithmic assumptions on the diagonal. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant-one shears over the logarithmic ring. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank submatrix comparison and formulas for projections and the Moore–Penrose inverse. |
| support | [C1447](Yin_C_A1447_v1.md#rows-and-columns) | Translated rows with earlier and current cosets. |

### Decision reviewed-single-window

| Field | Value |
| --- | --- |
| date | 2026-12-23T17:07 |
| status | proved |
| reason | I accept the proof after R1404. The full retained matrix controls the logarithmic shear that restores the higher columns, even without prior bounds for the intermediate inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A square stabilizer test of linear size, determinant estimates after ordered two-column cancellation, local integer rank hypotheses and the sign consequence. |
| argument | [Argument](#argument) | Triangular rank computations, removal of earlier terms by a logarithmic shear certified by the whole matrix, subtraction of repeated rows and the size bounds. |
| dependency | [C1446](Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) | Ordered elimination, termination by shared positions and the last rank comparison with the tested units. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Equal-level and scalar comparisons with ordered cosets. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Inverse criterion and multiplicativity in the logarithmic ring. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular determinant identity without prior logarithmic assumptions on the diagonal. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant-one shears over the logarithmic ring. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank submatrix comparison and formulas for projections and the Moore–Penrose inverse. |
| support | [C1447](Yin_C_A1447_v1.md#rows-and-columns) | Translated rows with earlier and current cosets. |
| review | [R1404](../audits/reviews/Yin_R_A1404_v1.md#finding) | Independent inspection of the full calculation, determinant comparison, rank tests, sizes and integral sign conclusions. |
