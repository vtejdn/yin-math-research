---
author: Yin
---
# A logarithmic bound for undoing a diagonal change of basis at a boundary

A similarity preserves the full logarithm of a square matrix, but can change the logarithm on its positive singular spectrum if it has a kernel.
For a lower triangular array over a coefficient algebra with additional rows at the top, only these extra rows need to be counted in a bound for the decrease.
This holds when the diagonal change of basis has a nonnegative increasing mean logarithm over the coefficient algebra.

I obtained the estimate on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It is designed for cyclic matrices where terms wrap around at the top.

## Statement

Let \(M\subset A\) be a unital inclusion of von Neumann algebras with faithful normal tracial state \(\tau\) on \(A\).
Use its restriction on \(M\), summed over matrix diagonals.
Let \(\ell\) denote the full logarithm of the absolute value and \(\mathcal P\) the logarithm omitting zero singular values.
Choose \(n\ge1\) and bounded \(D_j\in A\), \(0\le j<n\), with finite \(\ell(D_j)\).
Suppose for every projection \(p\in M\)
\[
                 \tau(p\log |D_j|)=c_j\tau(p),\qquad
                  0\le c_0\le c_1\le\cdots\le c_{n-1}.
\]
Put \(L=\max_j\log\|D_j\|\) and \(D^{(s)}=\operatorname{diag}(D_j I_s)_{0\le j<n}\).

Let \(B\) be a bounded \(n\)-by-\(n\) block array over \(A\), each block \(m\)-by-\(k\).
Suppose deleting its first \(l\) block rows, \(0\le l\le n\), leaves entries over \(M\), with all blocks of column index larger than row index zero, using the original indices.
Then
\[
           \mathcal P\big(D^{(m)} B (D^{(k)})^{-1}\big)
                                \ \ge\ \mathcal P(B)-lm L .          \tag{1}
\]
The product uses affiliated inversion.
All positive logarithmic parts are finite.
When \(m=k\) and \(B\) has full rank the two omitted-zero logarithms are equal.

## Argument

### Logarithms on moving subspaces

For a square unit \(D\) in the logarithmic ring and a projection \(p\) in the same finite matrix algebra, write
\[
                        J(D,p)=\mathcal P(Dp).
\]
Its value is finite.
Indeed \(Dp\) maps \(p\) invertibly onto its range support, with inverse given there by restricting \(pD^{-1}\), also in the logarithmic ring.
Identifying the two supports by the polar isometry gives an ordinary unit on the initial corner.
Logarithms add on compositions of such maps with matching supports, using these identifications and [multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
This works as well if a map between the matching supports has full rank there but logarithm minus infinity, since positive logarithmic parts are integrable.

For bounded \(D\) with finite logarithm we have
\[
                       J(D,p)\ge\tau(p\log |D|).                     \tag{2}
\]
To see this put \(H=D^*D+\epsilon I\), \(\epsilon>0\).
For \(s\ge0\), on \(p\) the inverse of \(p(H+sI)p\) is at most \(p(H+sI)^{-1}p\).
This follows by eliminating the complementary block, which subtracts a positive operator before inversion.
Integrate the resolvent inequality using
\[
               \log t=\int_0^\infty
                    \big((1+s)^{-1}-(t+s)^{-1}\big)\,ds .
\]
This gives \(\log_p(pHp)\ge p(\log H)p\) with \(\log_p\) the functional calculus on \(p\).
Take traces, divide by two and let \(\epsilon\downarrow0\) by monotone convergence with a bounded upper part.
Both sides are finite by the unit property and integrability.

We also have
\[
          J\big((D^*)^{-1},p\big)=J(D,I-p)-\ell(D)
                                  \ \ge\ -\tau(p\log |D|).            \tag{3}
\]
Indeed let \(q\) be the range support of \(D(I-p)\).
The range of \((D^*)^{-1}p\) has support \(I-q\), by orthogonality and equality of traces.
Use the column splitting \(I-p,p\) and row splitting \(q,I-q\) for \(D\).
Its lower left block vanishes and its lower right block \((I-q)Dp\) has as inverse the adjoint of the restricted map \((D^*)^{-1}p:p\to I-q\).
Their composition on \(p\) is the identity by cancellation.
This also gives the reverse identity by equal traces.
Identify the two matching pairs of supports by their polar isometries, which together give a unitary.
Elimination of the off-diagonal block by a [unit shear](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives the displayed equality, and (2) gives the inequality.

Let \(e,f\) be the final and initial supports of \(B\).
Then
\[
 \begin{split}
 \mathcal P\big(D^{(m)}B(D^{(k)})^{-1}\big)
     &=\mathcal P(B)+J(D^{(m)},e)+J\big(((D^{(k)})^*)^{-1},f\big)\\
     &\ge\mathcal P(B)+\tau(e H_m)-\tau(f H_k),\qquad
                   H_s=\log |D^{(s)}| .                             \tag{4}
 \end{split}
\]
For the equality compose the restriction of \(B\) from \(f\) to \(e\) on the left with \(D^{(m)}e\) and on the right with the adjoint of \(((D^{(k)})^*)^{-1}f\), using matching supports.
All entries of the product belong to the logarithmic ring by its ring property.
At full square rank \(e=f=I\) the two contributions cancel.

### Counting the boundary

Let \(p\) denote projection onto the first \(l\) block rows and put \(C=(I-p)B\) with supports \(e_0,f_0\) in the coefficient algebra.
Then
\[
           e\le e_+=p+e_0,\qquad f\ge f_-=f_0,\qquad
           \tau(e_+-e)+\tau(f-f_-)=lm .
\]
The two inclusions come from the ranges, and the trace identity uses equality of the two support traces for each matrix.
Since \(H_m,H_k\le L I\), the difference in (4) is at least
\[
                         \tau(e_+ H_m)-\tau(f_- H_k)-lm L .
\]

On the two coefficient projections the logarithms in these traces may be replaced by \(N_s=\operatorname{diag}(c_j I_s)\), by the mean hypothesis on \(M\) extended by linearity and bounded spectral approximation.
The assertion follows if \(\tau(e_0 N_m)\ge\tau(f_0 N_k)\), because \(p\) contributes nonnegatively.
Write \(N_s\) as a nonnegative linear combination of final interval projections \(Q_s(t)\) onto indices \(j\ge t\), using the successive differences of the \(c_j\).
For each \(t\), the range support of \(C Q_k(t)\) lies under both \(e_0\) and \(Q_m(t)\) by the lower triangular condition.
Hence
\[
              \tau(e_0 Q_m(t))\ge\operatorname{rk}(C Q_k(t))
                      =\operatorname{rk}(f_0 Q_k(t))
                      \ge\tau(f_0 Q_k(t)).
\]
The rank equality follows from injectivity on \(f_0\), and the last bound uses the squared absolute value of a contraction.
Summing gives (1).

## Current assessment

[Selected decision](#decision-reviewed-boundary-logarithm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:21 |
| status | open |
| reason | The dual support formula, logarithmic compression and boundary count await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A decrease bound counting only the top rows when undoing a diagonal transformation of a lower triangular array over a coefficient algebra. |
| argument | [Argument](#argument) | Estimate logarithms on moving supports by compression of the logarithm and compare the two remaining coefficient projections by their dimensions in final intervals. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion at finite logarithm and unit shears. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on identified corners. |

### Decision reviewed-boundary-logarithm

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:24 |
| status | proved |
| reason | I accept (1) after checking the dual support map, logarithmic limits and exact dimension charge with the independent inspection, including the example attaining the loss. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A decrease bound counting only the top rows when undoing a diagonal transformation of a lower triangular array over a coefficient algebra. |
| argument | [Argument](#argument) | Estimate logarithms on moving supports by compression of the logarithm and compare the two remaining coefficient projections by their dimensions in final intervals. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion at finite logarithm and unit shears. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on identified corners. |
| support | [HP03 U001](../audits/literature/HP03/Yin_U001.md#hp03-u001) | Operator Jensen inequality for attribution of the regularized compression, proved directly here. |
| review | [R1491](../audits/reviews/Yin_R_A1491_v1.md#finding) | Independent inspection of the full statement, compression, boundary term and equality at full square rank. |
