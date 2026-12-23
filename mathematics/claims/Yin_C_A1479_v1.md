---
author: Yin
---
# A boundary criterion for convergence of the uncut logarithm

If a finite propagation idempotent has the same kernel as the given matrix, the cost of the smallest positive singular values in a section can be tested on a matrix supported across the boundary.
For complementary idempotents the test is necessary as well as sufficient.
In particular a subgroup satisfying the determinant inequality gives convergence for every rational splitting of this kind, even without a spectral gap.

I developed this criterion on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It explains which part of the [two-level example of C1478](Yin_C_A1478_v1.md#two-adjacent-levels) has to be controlled.

## Statement

### Sections and the boundary matrix

Use [the coset convention of C1474](Yin_C_A1474_v1.md#a-whole-row-section) for a discrete group \(G\) and a subgroup \(K\).
Work with matrices of finite sums of group elements with scalar coefficients, allowing coefficients in the affiliated algebra \(U_K\) when \(K\) is normal.
Assume finite positive logarithm on each coefficient.
Use regular traces summed on matrix diagonals.
For an affiliated matrix \(Z\), write \(L_\pm(Z)\) for the integrals of the positive and negative parts of the logarithm on the positive singular spectrum.
Use \(\mathcal P(Z)=L_+(Z)-L_-(Z)\) when \(L_+(Z)<\infty\).

Take a net of finite nonempty \(P\subset K\backslash G\) with \(p=|P|\) and \(|Pg\setminus P|/p\to0\) for each \(g\in G\).
For \(Z\) as above use its whole **column** section \(Z_P\) over \(K\), the adjoint of the whole row section of \(Z^*\).
It takes inputs on \(P\) and includes all reached output sites.
One may pad with zero rows.
Say that \(Z\) has convergence on this net if
\[
           \mathcal P_G(Z)>-\infty,\qquad
           \frac{\mathcal P_K(Z_P)}p\longrightarrow\mathcal P_G(Z).
                                                                     \tag{1}
\]
The limit is on the entire positive spectrum.
An individual section is allowed to have value \(-\infty\).

Let \(Q\) be an \(n\)-square idempotent of the stated kind.
It need not be self-adjoint.
Write \(E\) for the site projection onto \(P\) in these \(n\) types, and take
\[
                  B_P=(1-E)Q E                                    \tag{2}
\]
in finite site coordinates, deleting zero rows beyond the propagation range.
Thus \(B_P\) is exactly the part of \(Q_P\) on the rows outside \(P\).
Let \(T\) be a matrix of the stated kind with \(n\) columns, finite \(L_-(T)\) and the same kernel as \(Q\) in the group affiliated algebra.
Then the following conditions hold.

1. \(T\) has (1) if and only if \(Q\) has (1).
2. The two matrices \(Q,I-Q\) both have (1) if and only if
   \[
                         L_-(B_P)/p\longrightarrow0 .                \tag{3}
   \]
   In particular (3) suffices for \(T\).
3. If \(Q\) has entries in \(\mathbb QG\) and \(\mathcal P_K\ge0\) on all integral matrices over \(K\), then (3) holds.
   This applies in particular to \(K=1\), hence to ordinary sections on any amenable group in the presence of the rational splitting.

All statements include the adjoint versions for whole row sections by taking the hypotheses on their adjoints.

## Argument

### Sections and tails

All fixed polynomials in the matrices here have finite positive logarithm by [the logarithmic arithmetic of C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
The column section is computed by the same blocks as in C1474 (1), with the column index in \(P\) and row index in \(PS^{-1}\) if \(S\) contains the displacements and \(1\).
Products act by ordinary block multiplication when all intermediate sites reached are included.
For scalar coefficients this follows from the site decomposition.
For affiliated coefficients and normal \(K\), group terms can first be collected over each coset.
Those coefficients are unique, since simultaneous left row cutoffs as in [C1474](Yin_C_A1474_v1.md#affiliated-coefficients-and-the-negative-logarithm) reduce a zero relation to bounded coefficients with disjoint Fourier supports, and the cutoffs tend to the identity in measure.
In multiplying two blocks the intermediate representative cancels and the intermediate coset is prescribed for each pair of displacements.
This proves the product rule also in that case.
Enlarging \(P\) to \(PS'\) for any fixed finite set \(S'\) containing \(1\) preserves the Følner condition and changes the size by \(o(p)\).

For varying matrices \(W_P\) over \(K\) write
\[
     F(W_P,a)=\int_{(0,\infty)}(\log s-a)_+\,d\mu_{|W_P|}(s),
     \qquad
     \lim_{a\to\infty}\limsup_P F(W_P,a)/p=0 .                      \tag{4}
\]
We refer to the limit condition as (4).
It is preserved by adjoints, sums and composable products, and holds for contractions.
Indeed the singular tail bounds of C1311 give, for \(a\ge0\),
\[
 \begin{split}
     F(U+V,a+\log 2)&\le F(U,a)+F(V,a),\\
     F(UV,2a)&\le 2F(U,a)+2F(V,a).
 \end{split}
\]
For the second inequality use thresholds \(e^{a+t/2}\) in each factor and integrate for \(t>0\).
The inequalities are independent of all matrix sizes.

For any fixed \(Z\) of the stated kind, \(Z_P\) satisfies (4).
Indeed \(2F(Z_P,a)\le\Phi_K(Z_P;e^{-2a})\), where \(\Phi(Z;t)=\mathrm t\log(I+t Z^*Z)\).
By [C1474 (2)](Yin_C_A1474_v1.md#a-whole-row-section) on the adjoint,
\[
                 \Phi_K(Z_P;t)/p\longrightarrow\Phi_G(Z;t)
\]
for each \(t>0\), and \(\Phi_G(Z;t)\to0\) as \(t\downarrow0\).
The regular ranks \(r_{Z_P}/p\to r_Z\) by [C1477](Yin_C_A1477_v1.md#two-finite-bounds).

Suppose \(L_-(Z)<\infty\).
Then (1) for \(Z\) is equivalent to (4) for \(Z_P^\dagger\), with \(\dagger\) denoting the affiliated relative inverse, zero on the orthogonal complement of the range.
In fact
\[
 \tfrac12\Phi_K(Z_P^\dagger;e^{-2a})
    =\tfrac12\Phi_K(Z_P;e^{2a})-a r_{Z_P}-\mathcal P_K(Z_P).         \tag{5}
\]
This follows by integrating the scalar identity over the positive singular spectrum, allowing \(+\infty\) on the left.
The analogous left side over \(G\) tends to zero as \(a\to\infty\).
Condition (1) therefore implies (4).
Conversely
\[
        \Phi_K(Z_P^\dagger;e^{-4a})
         \le 2F(Z_P^\dagger,a)+e^{-2a}r_{Z_P}
\]
by factoring out \(\max(1,s e^{-a})^2\) inside the logarithm at singular value \(s\) of the inverse.
Use (5) at \(2a\), first for fixed \(a\), and then send \(a\) to infinity.
This proves the converse.
In particular if \(Z\) is injective with finite \(L_-(Z)\), its sections have (1) by [C1477 (3)](Yin_C_A1477_v1.md#the-limit-at-the-predicted-rank) on the adjoint, so their relative inverses satisfy (4).

### Removing the factor with trivial kernel

For matrices over a finite affiliated algebra, \(AVA=A\) implies \(A^\dagger=A^\dagger A V A A^\dagger\).
Thus an inverse on the range can be used to bound the relative inverse, since the two outside factors \(A^\dagger A, AA^\dagger\) are projections.
For \(Q\) and \(I-Q\) even the identity serves as \(V\), so their relative inverses are contractions.
In particular both have finite \(L_-\).

The kernel assumption gives \(TQ=T\), and \(Q T^\dagger T=Q\).
Form the injective stack
\[
                        L=\binom{T}{I-Q}.
\]
It has finite \(L_-\) because \([Q T^\dagger,\ I]\) is a left inverse with finite positive logarithm.
Use a finite enlargement \(P'\) of \(P\) carrying the range of \(Q_P\), obtained by the fixed displacements as above.
Use compatible site coordinates and pad outputs by zeros so
\[
                 \binom{T_P}{0}=L_{P'}Q_P .
\]
Since \(L_{P'}\) is injective by the rank bound on the adjoint, \(Q_P^\dagger L_{P'}^\dagger\) inverts this product on the range.
By the preceding step \(L_{P'}^\dagger\) satisfies (4) since \(|P'|/p\to1\).
Thus (4) for \(Q_P^\dagger\) gives (4) for \(T_P^\dagger\).
In reverse, the relative inverse of the displayed stack multiplied on the right by \(L_{P'}\) inverts \(Q_P\) on the range, by injectivity of \(L_{P'}\).
The positive tails of \(L_{P'}\) satisfy (4) as well.
This proves part 1.

### Repairing the boundary

Use site projections as inclusions and restrictions according to their position, and extend vectors by zeros when needed.
The identities below are finite matrix identities over \(U_K\).
One can check them on columns of the free module over this ring.
If \(z=Qx\) with \(Ex=x\), put \(u=B_P^\dagger(1-E)z\) on the input sites.
Then
\[
              (1-E)Qu=(1-E)z,\qquad
              v=z-Qu=Ev,\qquad Qv=v .
\]
Consequently \(u+v\) maps to \(z\) under \(Q_P\).
An inverse on the range is therefore
\[
                      E+(I-EQE)B_P^\dagger(1-E) .
\]
All instances of \(Q\) here are sections or restrictions of sections.
Under (3), \(B_P^\dagger\) satisfies (4) since \(F(B_P^\dagger,0)=L_-(B_P)\).
The displayed formula implies (4) for \(Q_P^\dagger\), and replacing \(Q\) by \(I-Q\) just changes \(B_P\) to \(-B_P\).
This gives both convergences.

Conversely, write \(C=I-Q\) and take \(y=B_P x\), \(Ex=x\).
Put \(w=EQx\), so \(Qx=w+y\).
Then
\[
               Cw=-Cy,\qquad Q(x-w)=Qy .
\]
Both \(w,x-w\) are supported in \(P\).
The kernels of \(Q_P,C_P\) lie in the kernel of \(B_P\).
It follows that
\[
                   Q_P^\dagger Q y-C_P^\dagger C y
\]
equals \(x\) modulo that kernel.
Here the operators on \(y\) only need inputs on \(P'\setminus P\) and may be restricted from the sections on \(P'\).
If both convergences hold then (4) follows for each relative inverse in this expression.
This proves (4) for \(B_P^\dagger\).
Since \(r_{B_P}\le n|P'\setminus P|=o(p)\),
\[
                L_-(B_P)\le F(B_P^\dagger,a)+a r_{B_P}
                     \qquad(a\ge0)
\]
proves (3) by taking the upper limit after division by \(p\) and then increasing \(a\).

### Rational splittings

Clear the denominators of \(Q\) by one integer \(d\ge1\).
The matrix \(d B_P\) is integral over \(K\), and its norm is at most \(d\|Q\|\).
Rectangular matrices can be padded with zeros in the sign assumption.
Hence
\[
 L_-(B_P)\le L_+(B_P)+r_{B_P}\log d
             \le r_{B_P}\big(\log^+\|Q\|+\log d\big)=o(p),
\]
taking \(\log^+0=0\).
For \(K=1\) the product of the positive singular values squared of an integer matrix is the sum of the squares of its maximal rank minors by Cauchy–Binet, at least one.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-boundary-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:01 |
| status | open |
| reason | The reduction and both implications of the boundary test await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uncut logarithmic convergence for a matrix and an idempotent splitting its kernel, an exact boundary test for both complementary idempotents and the rational case under the determinant inequality. |
| argument | [Argument](#argument) | Tail comparison for relative inverses, an injective stack, two algebraic constructions of inverses on ranges and clearing denominators on the boundary. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular tail inequalities and logarithmic arithmetic. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Site formulas, row cutoffs and regularized logarithms of whole sections. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Rank bounds and the logarithmic limit at full column rank via the adjoint. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | The example motivating the boundary question. |

### Decision reviewed-boundary-test

| Field | Value |
| --- | --- |
| date | 2026-12-23T21:04 |
| status | proved |
| reason | I accept the proof. The injective stack transfers convergence to the splitting idempotent and the two range formulas characterize the joint obstruction for complementary idempotents. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uncut logarithmic convergence for a matrix and an idempotent splitting its kernel, an exact boundary test for both complementary idempotents and the rational case under the determinant inequality. |
| argument | [Argument](#argument) | Tail comparison for relative inverses, an injective stack, two algebraic constructions of inverses on ranges and clearing denominators on the boundary. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular tail inequalities and logarithmic arithmetic. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Site formulas, row cutoffs and regularized logarithms of whole sections. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Rank bounds and the logarithmic limit at full column rank via the adjoint. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | The example motivating the boundary question. |
| review | [R1436](../audits/reviews/Yin_R_A1436_v1.md#finding) | Independent inspection of the full statement and proof, including both boundary implications, affiliated coefficients and rational splittings. |
