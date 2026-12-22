---
author: Yin
---

# The same large singular tail on every part of a minimal equation

The [coset estimate for a smallest failure](Yin_C_A1311_v1.md#statement) bounds the truncated logarithmic loss by a multiple of the loss on a column plus a constant.
We compare the actual singular tails.
Their absolute difference is integrable on the positive logarithmic axis with a uniform bound, even for an individual infinite loss.
Under rank integrality the same holds for **every entry** of the inverse.
In a fixed row of the original equation the individual terms evaluated against the corresponding inverse column are linearly independent over the rationals, and their sum is one.
Every fixed nonconstant rational weighting retains the full large tail up to bounded integral error.

I developed these comparisons on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
They use [the expansion estimate of C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
No bound on logarithmic dispersion or jump in rank is assumed.

## Statement

### Rows, columns and parts

Use either [minimality condition of C1311](Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure).
In the uniform problem use the chosen sequence along which \(J_\infty(B^\dagger)\to\infty\), with a fixed pattern and fixed integer coefficients.
Put \(X=B^\dagger\).
For \(T\) write
\[
           N_T(s)=\operatorname{Tr}\mathbf1_{(e^s,\infty)}(|T|),
               \qquad J(T)=\int_0^\infty N_T(s)\,ds,
\]
with \(\operatorname{Tr}\) the sum of the group traces, and for possibly different sizes use
\[
             L(T,U)=\int_0^\infty |N_T(s)-N_U(s)|\,ds.
\]
Compare the laws directly, including when both integrals \(J\) are infinite.
Constants are uniform in the sequence problem.

We have
\[
                            L(T,X)\le C                              \tag{1}
\]
for each of the following matrices \(T\).

* Any row or column of \(X\).
* \(v X\) where \(v\) is any nonempty proper part of one row of \(B\), keeping the original coefficients on a subset of its edges.
* \(X u\) for the corresponding parts of columns of \(B\).

In particular \(\int_0^\infty(N_X(s)-1)_+\,ds\le C\).

### Under integral ranks

Now assume integral rank for all integral matrices over the groups in question.
Pass to the square invertible matrices of C1311, discarding a finite initial segment if needed.
Here and below invertibility is in the affiliated algebra.
For each row \(i\) of \(B\), write \(x=X e_i\) and
\[
          e_i^* B=\sum_{\alpha=1}^d v_\alpha,\qquad
          v_\alpha=b_\alpha g_\alpha e_{j_\alpha}^*,\qquad
          z_\alpha=v_\alpha x,
\]
one term per edge.
Then \(d\ge2\).

1. All entries of \(X\) are nonzero and satisfy (1), and the \(J\)'s of their scalar inverses are bounded.
2. Take rows \(w\) with fewer than \(d\) terms, with rational coefficients from a fixed finite set and arbitrary labels in the group.
   At every choice with \(w x\ne0\),
   \[
                   L(w x,X)\le C,\qquad J((w x)^{-1})\le C .         \tag{2}
   \]
   For this assertion in the individual problem, use any fixed finite list of such replacement rows.
   The uniform assertion allows varying labels with the same coefficient and size bounds.
   Ratios \((w x)(w' x)^{-1}\) and their inverses have bounded \(J\) when both tests are nonzero and satisfy these restrictions.
3. The \(z_\alpha\) are linearly independent over \(\mathbb Q\) in the individual problem.
   In the uniform problem each fixed nontrivial rational linear relation is excluded eventually.
   Their sum is one.
   For every fixed nonconstant vector \(a\in\mathbb Q^d\), the scalar \(y=\sum_\alpha a_\alpha z_\alpha\) satisfies
   \[
             L(y,X)\le C_a,\qquad
             J((y-a_\alpha)^{-1})\le C_a\quad (1\le\alpha\le d),     \tag{3}
   \]
   with all indicated inverses defined, eventually in the uniform problem.

The adjoint gives the left-right reversed assertions for columns.
In the sequence problem assertions requiring eventual nonvanishing are for each fixed test or fixed finite list, as specified.

## Argument

### Comparing without a change of scale

Put \(E(T,U)=\int_0^\infty(N_T-N_U)_+\,ds\).
This directed comparison satisfies the triangle inequality.
For any factors of matching sizes
\[
                    E(A U D,U)\le J(A)+J(D).                         \tag{4}
\]
Indeed write \(A=A_0 P\), with \(P=\max\{I,|A|\}\) and \(A_0\) a contraction.
Left contraction decreases positive singular tails by the square inequality and intersection of spectral subspaces.
For the positive expansion \(P\), [C1192 (4)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) bounds the area increase even on the whole logarithmic axis by \(\operatorname{Tr}\log P=J(A)\), with \(U\) arbitrary affiliated.
Taking adjoints gives the other side.
In particular \(J(A D)\le J(A)+J(D)\), by integrating the pointwise positive difference bound in (4).

If \(T=A U D+Z\), then
\[
                        E(T,U)\le J(A)+J(D)+J(Z)+C                   \tag{5}
\]
for a constant depending only on sizes.
Indeed write the sum by multiplying \(\operatorname{diag}(A U D,Z)\) on the left and right by the row and column of two identities.
Their norms are \(\sqrt2\), and the diagonal adds exactly \(N_Z\) to \(N_{A U D}\).
The same reasoning applies to stacking a bounded block with \(U\) along rows or columns, by a single multiplication of the block diagonal.
In (5) no logarithmic integral of \(U\) has to be subtracted from another.

### Deletion and splitting

Use the notation of [C1311 (5)](Yin_C_A1311_v1.md#deleting-a-row).
For deletion of row \(i\), \(Z=(1-p)X=B_0^\dagger B_0 X\) has bounded \(J\) since \(B_0 X\) is a contraction and deletion lowers the pair in C1311.
The formula
\[
                          X=x\,e_i^*(B X-B Z)+Z
\]
gives \(E(X,x)\le C\) by (4) and (5), since \(B X\) is bounded.
The other direction is a compression.
Taking adjoints also gives (1) for the rows.

Split any row into its part \(v\) and its complement.
The resulting matrix \(B'\) has the same number of terms and one more nonempty vertex, so the first coordinate in [C1311 (1)](Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure) decreases.
Thus \(J((B')^\dagger)\) is bounded.
Also \(\ker B'\subseteq\ker B\), so
\[
                            X=(B')^\dagger B' X .
\]
The stack \(B' X\) is obtained from the stack of \(B X\) and \(v X\) by a bounded scalar matrix, by subtracting the part from the whole row.
Use (4) and the stacking bound to get \(E(X,v X)\le C\).
The reverse follows from boundedness of \(v\) and (4).
This proves (1), including its column counterpart by adjoints.
A column has \(N\le1\), giving the final integral bound in the first assertion.

### Rows with fewer terms

Assume integral ranks.
C1311 gives \(B\) square invertible, eventually in a sequence.
The scalar case of an integral matrix with a single term has bounded \(J\) of its inverse, so it is excluded.
For size \(n>1\), no column can be supported at only one row, and no row at only one column.
Indeed a permutation, and if needed passage to the adjoint, would then give
\[
                    \begin{pmatrix} a&b\\0&D\end{pmatrix}.
\]
Full rank forces the scalar \(a\) to be injective by restriction to the first coordinate and \(D\) to have dense range by projection onto the remaining output.
Both are therefore affiliated invertible by equality of the two support traces.
Both have strictly smaller pair by deletion.
The inverse of the block matrix has diagonal \(a^{-1},D^{-1}\), off-diagonal \(-a^{-1}bD^{-1}\), and lower left zero.
This bounds its \(J\) by (4) and (5), which excludes the indicated pattern, eventually for a sequence.
Consequently \(d\ge2\) in all cases.

If entry \(j\) of \(x\) vanishes, delete column \(j\) of \(B\) to form \(B_1\).
It is injective, and deleting that entry of \(x\) gives \(B_1^\dagger e_i\) since \(B x=e_i\).
This gives bounded \(J(x)\), contrary to (1) and the loss on \(B\), eventually in the uniform case.
So all entries are nonzero.

Replace row \(i\) of \(B\) by a nonzero row \(w\) as in part 2 and call the result \(D(w)\).
There are fewer terms and no loss of a nonempty vertex by the support property just proved.
The pair decreases.
Clearing a bounded common denominator does not affect that decrease, and costs a bounded amount in \(J\) of the generalized inverse by (4).
Thus \(J(D(w)^\dagger)\) is bounded with the indicated dependence.
Multiplication on the right by \(X\) makes \(D(w)X\) the identity with row \(i\) replaced by \(w X\).
By column elimination using the unchanged rows, or directly by solving the system, the remaining scalar pivot is \(w x\).
The rank of \(D(w)X\) equals that of \(D(w)\), an integer, so the scalar pivot is either zero or invertible.
In the latter case \(D(w)\) is invertible and
\[
             D(w)^{-1}e_i=x(w x)^{-1},\qquad
                 (w x)^{-1}=e_i^* B D(w)^{-1}e_i .                  \tag{6}
\]
The second identity bounds \(J((w x)^{-1})\).
The first gives \(x=D(w)^{-1}e_i(w x)\), so (4) gives \(E(x,w x)\le C\) as well as \(E(w x,x)\le C\) using \(w\).
This proves (2) by (1).
The ratios are \(w D(w')^{-1}e_i\) and its counterpart with the roles reversed.
Taking \(w=e_j^*\) gives all the assertions about entries.

### Weighting the terms within a row

The equality \(\sum_\alpha z_\alpha=1\) is row \(i\) of \(B x=e_i\).
Suppose \(\sum_\alpha b'_\alpha z_\alpha=0\) for a fixed nonzero rational vector \(b'\).
Take \(\gamma\) with \(b'_\gamma\ne0\).
Then
\[
                 w=\sum_\alpha(1-b'_\alpha/b'_\gamma)v_\alpha
                       \quad\text{satisfies}\quad w x=1 .
\]
This row has fewer than \(d\) terms, so (2) bounds \(J(X)\) by a constant depending on the coefficients, which is impossible, eventually for a sequence.
This proves the independence assertion with its stated quantifiers.
For each \(\gamma\) take instead
\[
                     w=\sum_\alpha(a_\alpha-a_\gamma)v_\alpha .
\]
It is nonempty and shorter, and \(w x=y-a_\gamma\ne0\) by the independence assertion, eventually along a sequence.
Equation (2) applies, and shifting a scalar by a fixed constant changes \(L\) by a bounded amount by (5) in both directions.
This proves (3).

These comparisons do not give any upper bound on the common divergent part.
They distinguish the tests which would have to exhibit that same part in a minimal example.

## Current assessment

[Selected decision](#decision-reviewed-minimal-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:58 |
| status | open |
| reason | The integral comparisons and rational combinations on minimal matrices await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), integral beyond one unit, nonvanishing, ratios, independence, uniform and adjoint statements. |
| argument | [Argument](#argument) | One-sided area bound, deletion and splitting, smaller patterns, pivot and scalar combinations. |
| dependency | [C1311](Yin_C_A1311_v1.md#statement) | Minimality conditions, smaller-pair bounds, deletion and the square case under rank integrality. |
| dependency | [C1311 deletion](Yin_C_A1311_v1.md#deleting-a-row) | Equation (5) including the possible kernel. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Equation (4) for expansive affiliated factors and arbitrary rectangular tests. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |

### Decision reviewed-minimal-tails

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:01 |
| status | proved |
| reason | Directed areas avoid differences of infinite integrals. The row split and deletion give the full tail comparison, and the shorter replacement recovers the inverse column and controls the reciprocal in the integral rank case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), integral beyond one unit, nonvanishing, ratios, independence, uniform and adjoint statements. |
| argument | [Argument](#argument) | One-sided area bound, deletion and splitting, smaller patterns, pivot and scalar combinations. |
| dependency | [C1311](Yin_C_A1311_v1.md#statement) | Minimality conditions, smaller-pair bounds, deletion and the square case under rank integrality. |
| dependency | [C1311 deletion](Yin_C_A1311_v1.md#deleting-a-row) | Equation (5) including the possible kernel. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Equation (4) for expansive affiliated factors and arbitrary rectangular tests. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |
| review | [R1265](../audits/reviews/Yin_R_A1265_v1.md#finding) | Independent review of the area bounds, all minimum and coefficient quantifiers, pivot calculation, ratios and eventual independence. |
