---
author: Yin
---
# An exposed border controls all truncated logarithms of a homogeneous sum

Consider a sum of a fixed matrix and a list of products, each with a single homogeneous operator between a column and a row.
Suppose the fixed data have integral ranks on their finite table of submatrices.
When the sums of degrees separate the relevant choices, one square matrix over the fixed data controls all the small singular values in integrated logarithmic scale.
The roles of the homogeneous operators in this comparison depend on which indices of the list enter the chosen matrix.

I developed this result for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It gives a determinant estimate in the setting of [the rank-one lamp formula in C1376](Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function) with an integrality hypothesis on the coefficient submatrices.
Here the middle operators need only transform under one circle action.
The proof uses a directed graph on the terms of the sum and [the clipped integral estimates of C1585](Yin_C_A1585_v1.md#elementary-estimates).

## Statement

### Degrees and bordered matrices

Let the circle act by trace preserving automorphisms on a finite von Neumann algebra with a faithful normal tracial state.
Use its affiliated algebra, summed matrix traces and rank given by the trace of the closed range.
Take affiliated matrices \(A,B,C\) fixed by the action of sizes \(m\)-by-\(n\), \(m\)-by-\(k\), \(k\)-by-\(n\), respectively.
Assume every submatrix of
\[
                        \begin{pmatrix}A&B\\ C&0\end{pmatrix}       \tag{1}
\]
has integral rank.
For \(S\subseteq\{1,\ldots,k\}\), use \(B_S,C_S\) for the corresponding columns and rows.
For sets of original rows \(I\) and columns \(J\) of equal size call \(S\) feasible for \(I,J\) if
\[
                    F_{I,J,S}=
                    \begin{pmatrix} A_{I,J}&B_{I,S}\\ C_{S,J}&0\end{pmatrix}
                                                                    \tag{2}
\]
has full rank.
Include the empty invertible matrix.
Let \(r\) be the largest \(|I|\) with a feasible choice.

Let \(Y_i\) be affiliated units of integral degrees \(w_i\), meaning that the action at \(z\) sends \(Y_i\) to \(z^{w_i}Y_i\).
Set
\[
                     T=A+B\,\operatorname{diag}(Y_i)\, C .
\]
Choose \(I,J\) as above of size \(r\).
Suppose \(S\) uniquely minimizes \(\sum_{i\in S}w_i\) among feasible sets for these \(I,J\).
This holds for the minimizing choice whenever all subset sums of the degrees are distinct.
Call \(F=F_{I,J,S}\) the exposed border.
We may also use a unique maximum by reversing the action.

### Rank and logarithms

Then \(T_{I,J}\) has full rank and
\[
          \boxed{\quad \operatorname{rk}T=r
              =\min_R\operatorname{rk}\begin{pmatrix}
                    A&B_R\\ C_{R^c}&0
                                     \end{pmatrix} .\quad}           \tag{3}
\]
Use \(J_u^\pm(X)\) for the integrals of \(\min(u,\log^\pm t)\) over strictly positive singular values in summed trace, and \(L_\pm=J_\infty^\pm\).
For a constant \(c\) depending only on the sizes, at every \(0<u\le\infty\),
\[
 \boxed{\quad
     J_u^-(T)\le c\left(1+J_u^-(F)+J_u^+(B)+J_u^+(C)
                  +\sum_{i\in S} J_u^-(Y_i)
                  +\sum_{i\notin S} J_u^+(Y_i)\right).
       \quad}                                                       \tag{4}
\]
Even the rank assertion requires no bound on full logarithmic integrals.

If \(A,B,C,Y_i\) have finite \(L_+\), write \(\mathcal P=L_+-L_-\) for logarithms omitting zero.
Then
\[
           \boxed{\quad\mathcal P(T)\ge \mathcal P(F)
                                  +\sum_{i\in S}\mathcal P(Y_i).\quad} \tag{5}
\]
In particular for homogeneous unitaries only the determinant of one border occurs.
The lower bound has no loss depending on the sizes or magnitudes of the degrees.

For example, use the regular wreath product of a free abelian lamp group by an arbitrary countable group \(\Gamma\), with matrices (1) over \(\Gamma\) satisfying the displayed integrality hypothesis.
Take monomials of the lamps with distinct subset sums of their exponent vectors.
A circle separating these sums acts by the corresponding character of the wreath product, summing the exponents at all sites.
One can even use arbitrary group labels between the columns and rows having these total exponents, since they are homogeneous unitaries.
Thus for integral inputs (4) and (5) require only one integral logarithmic test on the acting group.
This instance does not require independent phases at different occurrences of a lamp.

## Argument

### Interchanging selected terms and added coordinates

Products use affiliated closure.
An invertible row or column operation preserves rank by the product inequalities.
A square matrix of full rank is invertible in the affiliated algebra, and a scalar of integral rank is zero or an affiliated unit, by polar decomposition and faithfulness.

For now choose any feasible \(S\) of maximum original size \(r\), with \(I,J\) as in the statement.
Put
\[
                    A'=\begin{pmatrix}A&B_S\\ C_S&0\end{pmatrix}.
\]
Enlarge the selected row and column sets to \(I',J'\) by including the added coordinates.
For \(i\notin S\) let \(b'_i,c'_i\) be column \(i\) of \(B\) and row \(i\) of \(C\) extended by zeros.
For \(i\in S\) use the unit column and unit row at the corresponding added coordinates.
Put these columns and rows together as \(B',C'\), and set
\[
     Z_i=Y_i\quad(i\notin S),\qquad Z_i=-Y_i^{-1}\quad(i\in S).
\]
In \(T'=A'+B'\operatorname{diag}(Z_i)C'\), elimination of the bottom diagonal gives exactly \(T\).
The same elimination on \(I',J'\) gives \(T_{I,J}\).

The table (1) for the primed data still has all ranks integral.
Indeed each included new unit column or row can be eliminated by its only nonzero entry if present, or deleted if zero.
Each elimination simply deletes the pivot row and column for the residual rank.
What remains is a submatrix of (1).
In particular, bordering \(F=A'_{I',J'}\) by the primed columns and rows of a subset \(U\), with zero corner, gives a full matrix exactly when \(S\mathbin{\triangle} U\) is feasible.
For each index in \(S\cap U\) two unit pivots delete its original added row and column.
The same fact holds if the original \(I,J\) are enlarged.

In the rest of the proof write
\[
     B_1=B'_{I',:},\qquad C_1=C'_{:,J'},\qquad H=C_1 F^{-1}B_1 .
\]
Each nonzero entry of \(H\) is a unit.
It is up to sign the remaining scalar on adjoining one column and one row to \(F\), which has integral rank difference with that larger submatrix.
Also
\[
           S\mathbin{\triangle} U\text{ is feasible}
                     \quad\Longleftrightarrow\quad
           H[U,U]\text{ is invertible} .                            \tag{6}
\]
This follows by eliminating \(F\).

### The upper rank by a shortest path

Write the constant matrix with all the primed rows and columns in blocks
\[
           \begin{pmatrix}
                    F&A_{12}&B_1\\
                    A_{21}&A_{22}&B_2\\
                    C_1&C_2&0
           \end{pmatrix}.
\]
After eliminating \(F\), the remaining blocks are
\[
           \begin{pmatrix}0&V\\ W&-H\end{pmatrix},\qquad
              V=B_2-A_{21}F^{-1}B_1,\qquad
              W=C_2-C_1 F^{-1} A_{12}.
\]
Indeed each entry of the remaining matrix is zero or a unit by the integral rank test.
A nonzero upper left entry would give a feasible matrix with one more original row and column, contradicting maximality.

Interpret the nonzero entries as arrows from columns to rows, identifying the two copies of each of the last \(k\) indices.
There is no path from a remaining original input to a remaining original output.
Otherwise take a shortest one with internal indices \(U\).
These indices are distinct.
On the input, the internal indices in order and the output, the square matrix with columns all but the last vertex and rows all but the first is upper triangular with units on the diagonal.
Indeed any arrow advancing by more than one step shortens the path.
This matrix is therefore invertible.
Restoring \(F\) and deleting the unit pivots for \(S\cap U\) would make \(S\mathbin{\triangle}U\) feasible on one more original row and column, a contradiction.

Let \(R\) consist of all internal indices reachable from the remaining original inputs.
Then \(V_{:,R}=0,\ W_{R^c,:}=0,\ H[R^c,R]=0\).
It follows by eliminating \(F\) that
\[
             \operatorname{rk}\begin{pmatrix}
                                A'&B'_R\\ C'_{R^c}&0
                               \end{pmatrix}
                              =r+|S| .
\]
For \(i\in S\cap R\) eliminate the extra unit column with its added row, leaving the original column \(B_i\).
For \(i\in S\setminus R\) eliminate the extra unit row with its added column, leaving the original row \(C_i\).
The resulting unprimed block has rank \(r\).
For every \(R\), multiplication of that unprimed block on the left by
\([\,I\ \ B_{R^c}\operatorname{diag}(Y_i:i\notin R)\,]\)
and on the right by
\(\binom{I}{\operatorname{diag}(Y_i:i\in R) C_R}\)
gives \(T\).
Thus the minimum in (3) bounds \(\operatorname{rk}T\) from above and is at most \(r\).

### Exposing the constant term

Now use the unique minimum assumption.
Let \(d_i\) be the degree of \(Z_i\), namely \(w_i\) outside \(S\) and \(-w_i\) on \(S\).
On each arrow \(j\to i\) of \(H\) use the weight \(d_j\).
Every directed cycle has strictly positive total weight.
To prove this, if cycles exist choose the smallest mean weight \(\theta\) among simple directed cycles, including loops, and a shortest cycle attaining this mean.
After subtraction of \(\theta\) from all edge weights no cycle has negative weight.
Shortest distances \(h_i\) from an auxiliary source with zero edges to all vertices then satisfy
\[
                         d_j-\theta+h_j-h_i\ge0
\]
on the arrows.
Indeed repeated vertices can be removed in minimizing a path.
Every arrow on the chosen cycle has equality since the sum there vanishes.

For its vertex set \(U\), \(H[U,U]\) is invertible.
To check this, index its columns by the origins of the chosen arrows and permute rows to put these arrows on the diagonal.
No other arrow between these vertices has equality, since it would close a shorter cycle of equalities.
All other arrows have strictly positive adjusted weight.
Because the weight depends on the origin alone before the adjustment, any other arrow \(j\to i\) satisfies \(h_i<h_{i(j)}\), where \(i(j)\) is the chosen successor of \(j\).
Thus the paired rows and columns ordered by the heights of the successors give an upper triangular matrix with unit diagonal entries in the sense of invertibility.
By (6) the toggled set is feasible.
Uniqueness of the minimizing sum gives
\[
           |U|\theta=\sum_{i\in U}d_i
               =\sum_{i\in S\mathbin{\triangle}U} w_i
                           -\sum_{i\in S}w_i>0 ,
\]
as claimed.

Clear the rational heights and mean by a positive integer \(l\) so that \(l(d_j+h_j-h_i)\ge1\) is integral on every arrow.
If there is no cycle, take \(\theta=1\) in the shortest distance argument, which gives the same conclusion.
Set
\[
                     K=H\,\operatorname{diag}(Z_i).
\]
Each nonzero entry \(K_{ij}\) is homogeneous of degree \(d_j\).
On the boundary of the disk, the matrix polynomial
\[
           I+\big(z^{l(d_j+h_j-h_i)}K_{ij}\big)_{ij}                \tag{7}
\]
has the law for singular values of \(I+K\).
Omit zero entries in this formula.
Indeed apply the given action at \(z^l\) and conjugate by the diagonal of \(z^{-l h_i}\).
The center is the identity.

### A bound without integrability

We justify the resulting estimates even when the entries are unbounded.
For \(u>0\) replace each \(K_{ij}\) by its product on the right with the spectral projection of \(|K_{ij}|\) for \([0,e^u]\), giving \(\widetilde K\).
The projections are fixed by the circle, so (7) for this truncation has the same boundary symmetry.
By the [regularized submean inequality](Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) for this bounded analytic matrix and passage to the logarithm,
\[
                     L_-(I+\widetilde K)\le L_+(I+\widetilde K),
                 \qquad I+\widetilde K\text{ is injective}.
\]
The right side is at most \(c(1+\sum_{ij} J_u^+(K_{ij}))\) by [the elementary addition and product bounds of C1585](Yin_C_A1585_v1.md#elementary-estimates), since each truncated entry has this bound without clipping.
The rank lost in the modification is at most the sum of the tail traces above \(e^u\) of the entries.
Multiplying this sum by \(u\) costs at most \(\sum_{ij}J_u^+(K_{ij})\).
The same elementary comparisons therefore give
\[
     J_u^-(I+K)+u\,\mathrm t\mathbf1_{\{0\}}(|I+K|)
        \le c\left(1+J_u^-(F)+J_u^+(B)+J_u^+(C)
                                    +\sum_i J_u^+(Z_i)\right).      \tag{8}
\]
Here we used \(K=C_1F^{-1}B_1\operatorname{diag}(Z_i)\) and the equality of the upper integral of \(F^{-1}\) with the lower one of \(F\).
Throughout \(c\) can be enlarged in terms of the sizes alone.
The right side divided by \(u\) tends to zero by dominated convergence on the finite trace spaces, omitting zero in every lower integral.
Thus \(I+K\) is an affiliated unit.

Write \(Z=\operatorname{diag}(Z_i)\).
The selected enlarged square \(T'_{I',J'}=F+B_1 Z C_1\) has inverse
\[
             F^{-1}-F^{-1}B_1 Z (I+K)^{-1} C_1 F^{-1}
\]
by block elimination.
Eliminating the bottom diagonal on \(S\) also shows \(T_{I,J}\) is invertible, with inverse the corresponding corner of this expression.
This proves (3).
The upper integral of that corner is bounded by the right side of (8), using the elementary comparisons again.
The positive singular values of \(T\) dominate those of \(T_{I,J}\) in decreasing order since the latter is a compression of equal rank, as in [C509](Yin_C_A0509_v1.md#stabilization-and-iteration).
This proves (4), including \(u=\infty\) by monotone convergence.

### Keeping the exact coefficient in the full logarithm

Under the hypotheses of (5) suppose the right side is finite, since otherwise the inequality is automatic.
All \(Z_i\) and \(F^{-1}\) then have finite \(L_+\).
We have
\[
                         \mathcal P(I+K)\ge0 .
\]
In fact write (7) as \(\sum_j z^j E_j\) with \(E_0=I\).
Multiply it on the left by the bounded
\(D=(I+\sum_j E_j E_j^*)^{-1/2}\).
All coefficients become bounded and \(D^{-1}\) has finite \(L_+\) by the logarithmic ring properties and functional calculus.
The boundary law of singular values is still constant because the action with diagonal conjugation multiplies each \(E_j\) by \(z^j\) and fixes \(D\).
The same submean inequality now gives a lower bound \(\mathcal P(D)\) for the boundary logarithm.
Cancel this finite term by [multiplicativity in the logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), as in [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

Eliminating the two diagonal blocks in turn in
\[
                    \begin{pmatrix}F&B_1 Z\\ -C_1&I\end{pmatrix}
\]
therefore gives
\[
             \mathcal P(T'_{I',J'})
                   =\mathcal P(F)+\mathcal P(I+K)\ge\mathcal P(F).
\]
The shears have logarithm zero by sign conjugation.
Eliminating the bottom diagonal on \(S\) subtracts \(-\sum_{i\in S}\mathcal P(Y_i)\) from this logarithm to give \(\mathcal P(T_{I,J})\).
Equal-rank compression again proves (5).

## Current assessment

[Selected decision](#decision-reviewed-exposed-border)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:00 |
| status | open |
| reason | The mixed rank table, sign of the trial sum, adjusted graph and both integral estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank formula, single-border truncated inequalities and exact full logarithm bound under a unique extremal degree sum, including the example with prescribed total lamp degrees. |
| argument | [Argument](#argument) | Interchange selected terms with added coordinates, find a minimum rank by reachability, prove positive cycle weights using a shortest critical cycle and apply the circle inequality to the resulting polynomial. |
| dependency | [C1585](Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Elementary clipped estimates for sums, products and rank modifications with and without a kernel term. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Submean for a bounded analytic matrix and comparison of a submatrix of equal rank. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring of affiliated elements with integrable upper logarithm and multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The common positive multiplier and sign conjugation for shears. |
| support | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Rank formula with a separate column and row for each lamp. |

### Decision reviewed-exposed-border

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:04 |
| status | proved |
| reason | I accept the proof after checking the unit pivots at a toggled index, the triangular ordering on a shortest cycle of minimum mean, the kernel cost and the signs of both logarithmic eliminations against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank formula, single-border truncated inequalities and exact full logarithm bound under a unique extremal degree sum, including the example with prescribed total lamp degrees. |
| argument | [Argument](#argument) | Interchange selected terms with added coordinates, find a minimum rank by reachability, prove positive cycle weights using a shortest critical cycle and apply the circle inequality to the resulting polynomial. |
| dependency | [C1585](Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Elementary clipped estimates for sums, products and rank modifications with and without a kernel term. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Submean for a bounded analytic matrix and comparison of a submatrix of equal rank. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring of affiliated elements with integrable upper logarithm and multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The common positive multiplier and sign conjugation for shears. |
| support | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Rank formula with a separate column and row for each lamp. |
| review | [R1587](../audits/reviews/Yin_R_A1587_v1.md#finding) | Independent inspection of (3)–(5), reversal of the action and arbitrary labels of the specified total degrees at the stated scopes. |
