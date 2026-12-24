---
author: Yin
---
# Exact kernel dimensions of truncated equations from a zero rectangle

Scaling a zero rectangle of a leading matrix is familiar in determinant valuation algorithms.
For the ordered group matrices below the size of that rectangle equals the actual rank deficiency plus the matrix size.
This equality allows one to remove one order of a truncated system, counting exactly the free variables that remain at its two ends.

I obtained the result on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
For the scaling step compare the [Val-Det algorithm in Hamada and Hirai, Section 4, pp. 20–21](../literature/pdf/HH21--arxiv-v1.pdf#page=20), which treats noncommutative rank over a residue field.
I use the same positions of the row and column powers, proving the rank and module assertions directly here.

## Statement

Let \(G=\langle u,v\rangle\) be torsion-free with the specified quotient onto \(\mathbb Z\wr\mathbb Z\) of [C1556](Yin_C_A1556_v1.md#statement).
Let \(U\) be the affiliated algebra, \(D_G\) the division closure of \(\mathbb CG\) in \(U\), and \(\mathscr R\) its intersection with the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Use the regular trace summed on matrix diagonals.
Let \(P(t)\) be a polynomial of square matrices of size \(1\le n\le3\), with central \(t\), whose entries in each coefficient are finite sums of \(f(u)g(v)\) for one-variable complex rational functions \(f,g\).
Write \(P_{\rm c}(t)\) for the corresponding matrix over \(\mathbb C(a,b)[t]\).
Assume
\[
           \det P_{\rm c}(t)\ne0,\qquad
           h=\operatorname{ord}_{t=0}\det P_{\rm c}(t).
\]
For \(m\ge1\) let \(T_m(P)\) be left multiplication by \(P(t)\) modulo \(t^m\) in increasing coefficient order, acting on columns over \(U\).
Use the empty matrix at \(m=0\).

There are positive integers \(d_1,\ldots,d_s\) with sum at most \(h\), the empty list allowed.
Extending by zeros thereafter, one has
\[
           \dim\ker T_m(P)=d_1+\cdots+d_m,\qquad
                  d_1\ge d_2\ge\cdots .                             \tag{1}
\]
Every such matrix is equivalent by invertible left and right changes over \(\mathscr R\) to a diagonal matrix with just zeros and ones.
Its Moore-Penrose inverse and kernel and range projections lie over \(\mathscr R\), and its logarithmic integral over positive singular values is finite.
The formal inverse \(P(t)^{-1}\) exists in \(M_n(\mathscr R((t)))\) and its pole order is exactly \(s\), with zero denoting a power series.

## Argument

### Scaling at an exact rank deficiency

The commuting symbol is intrinsic by the separate clearing of denominators in [C1557](Yin_C_A1557_v1.md#statement).
Put \(d=n-\rho(P(0))\) for the actual deficiency.
If \(d=0\), C1557 gives the inverse of \(P(0)\) over \(\mathscr R\), hence a power series inverse by formal multiplication.
Every truncation is then invertible over \(\mathscr R\).

Suppose \(d>0\).
By C1557 make the invertible changes on the left over \(\mathbb C(u)\) and on the right over \(\mathbb C(v)\) that put a zero rectangle of size \(p\times q\) in the upper left at degree zero, with \(p+q=n+d\).
Make the same changes at every degree.
These transformations preserve the indicated order of the rational functions, change neither the order of the commuting determinant nor the rank, and are invertible over \(\mathscr R\).
They act by invertible changes on each truncation too.
Write the result as
\[
         \widetilde P(t)=\begin{pmatrix}tA(t)&B(t)\\ C(t)&D(t)\end{pmatrix}
         \quad\text{and put}\quad
         P'(t)=\begin{pmatrix}A(t)&B(t)\\ C(t)&tD(t)\end{pmatrix}.    \tag{2}
\]
We have multiplied the first \(p\) rows by \(t^{-1}\) and the last \(n-q\) columns by \(t\).
Thus the commuting determinant order for \(P'\) is \(h-d\).
Iteration terminates with invertible constant term and the successive positive deficiencies sum to at most \(h\).
It gives a Laurent inverse over \(\mathscr R\) on reversing the steps, with pole order at most the number \(s\) of positive steps.

### Removing one order

At a positive step \(B_0=B(0)\) has full column rank \(n-q\) and \(C_0=C(0)\) has full row rank \(n-p\).
Indeed the rank of \(\widetilde P(0)\) is \((n-q)+(n-p)\).
Splitting off the top rows bounds it by \(\rho(B_0)+n-p\), and splitting off the first columns bounds it by \(\rho(C_0)+n-q\).
Each block has an invertible submatrix of its full rank with inverse over \(\mathscr R\) by C1557.
Thus \(B_0\) can be put in the form \(\binom I0\) by row operations over \(\mathscr R\), and \(C_0\) in the form \((I\ 0)\) by column operations there, allowing empty blocks.

For \(m\ge1\) write the input as \(x(t),y(t)\) with \(q,n-q\) entries.
The top equation at order zero uses only \(B_0 y_0\).
The input \(x_{m-1}\) occurs only in the bottom equation at order \(m-1\), there with coefficient \(C_0\).
Apply the row and column changes just described in those positions alone.
The first equation now gives \(n-q\) identity pivots and \(d\) zero rows.
The last input gives \(n-p\) identity pivots and \(d\) zero columns.
Clear the other occurrences of \(y_0\) using only the top equation at zero.
Clear other terms of the last bottom equation using only the pivot columns from \(x_{m-1}\).
These operations leave the other equations on the remaining variables unchanged, including when \(m=1\).

The remaining input is \(x_0,\ldots,x_{m-2}\) and \(y_1,\ldots,y_{m-1}\).
The remaining output is the top at orders one through \(m-1\) and the bottom at orders zero through \(m-2\).
Replacing \(y\) by \(t\) times the shortened column and dividing the top by \(t\) gives precisely \(T_{m-1}(P')\).
We have proved the equivalence over \(\mathscr R\)
\[
              T_m(P)\ \sim\
                    I_{n-d}\oplus 0_d\oplus T_{m-1}(P').             \tag{3}
\]
This proves the diagonal assertion and the dimension formula by iteration.

### Constant vectors and inverses

On \(\ker T_m(P)\) the map to the first input coefficient has kernel equal to \(t\ker T_{m-1}(P)\).
The dimension of its image is therefore \(d_m\), by rank and nullity on the projection-generated modules of [C1548](Yin_C_A1548_v1.md#eliminating-a-column-and-a-row).
The images decrease by truncation, proving monotonicity.
If \(s>0\), take a solution modulo \(t^s\) with nonzero constant coefficient, possible since \(d_s>0\).
An inverse of pole order at most \(s-1\) would make this input divisible by \(t\), a contradiction.
This proves the exact pole order.

For \(T=T_m(P)\), (3) and the terminal invertible case give a reflexive inverse \(J\) over \(\mathscr R\) by reversing the changes on a diagonal inverse, so \(TJT=T,\ JTJ=J\).
For an idempotent \(E\) over \(\mathscr R\), its orthogonal range projection is
\[
                            E(E+E^*-I)^{-1}
\]
by the [projection formula of C1538](Yin_C_A1538_v1.md#rationality-at-a-stabilized-shift).
The inverse is rational by Gram elimination and bounded since
\((E+E^*-I)^2=I+(E-E^*)^*(E-E^*)\).
Apply this to \(TJ\) and \(I-JT\) to obtain the range and kernel projections \(p,q\) of \(T\) over \(\mathscr R\).
Then \(T^\dagger=(I-q)Jp\) by multiplication on the two supports.
Both \(T\) and its Moore-Penrose inverse thus have integrable positive logarithm, proving the last integrability assertion by inverting positive singular values.

## Current assessment

[Selected decision](#decision-reviewed-truncated-equations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:02 |
| status | open |
| reason | The exact end pivots, module comparison, pole order and rational logarithmic inverse await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integer kernel increments, exact formal pole order, rational projections and finite positive-spectrum logarithm on all truncations of the ordered polynomial system through size three. |
| argument | [Argument](#argument) | Rescale a maximal zero rectangle, remove the first output and last input pivots, and identify the remaining truncated equation and the constant vectors. |
| dependency | [C1557](Yin_C_A1557_v1.md#decision-initial) | Exact zero rectangle and inverses of full square submatrices of the rational ordered coefficients. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and single-variable units. |
| dependency | [C1548](Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Projection modules and trace rank. |
| dependency | [C1538](Yin_C_A1538_v1.md#decision-reviewed-rank-two-tests) | Rational matrix inversion and orthogonal projection from an idempotent. |
| support | [Hamada and Hirai](../literature/pdf/HH21--arxiv-v1.pdf#page=21) | Attribution for the row and column scaling in Val-Det, checked at pp. 20–21. No valuation algorithm result is needed. |

### Decision reviewed-truncated-equations

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:06 |
| status | proved |
| reason | I accept the proof after checking the exact clearing at the two ends of the truncation, the constant-vector dimensions, the pole and the projection calculation against R1517. C1557 was accepted without mathematical change. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integer kernel increments, exact formal pole order, rational projections and finite positive-spectrum logarithm on all truncations of the ordered polynomial system through size three. |
| argument | [Argument](#argument) | Rescale a maximal zero rectangle, remove the first output and last input pivots, and identify the remaining truncated equation and the constant vectors. |
| dependency | [C1557](Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Exact zero rectangle and inverses of full square submatrices of the rational ordered coefficients. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and single-variable units. |
| dependency | [C1548](Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Projection modules and trace rank. |
| dependency | [C1538](Yin_C_A1538_v1.md#decision-reviewed-rank-two-tests) | Rational matrix inversion and orthogonal projection from an idempotent. |
| support | [Hamada and Hirai](../literature/pdf/HH21--arxiv-v1.pdf#page=21) | Attribution for the row and column scaling in Val-Det, checked at pp. 20–21. No valuation algorithm result is needed. |
| review | [R1517](../audits/reviews/Yin_R_A1517_v1.md#finding) | Independent inspection of the scaling, the truncated equivalence, all boundary cases, rational inverses and the Val-Det attribution. |
