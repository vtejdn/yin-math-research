---
author: Yin
---
# Polynomial matrices in a small ordered matrix or a diagonal product

## Finding

At 2026-12-24T03:42 UTC I independently checked the full [C1568 v1 proposal](../../claims/Yin_C_A1568_v1.md#decision-initial) of 2026-12-24T03:40 UTC for Yin.
I worked as an isolated agent outside proof development, with the fixed proposal, its mathematical prerequisites and applicable rules.
I received no development discussion, defense or earlier review of this proposal.
I checked the cited results at their uses and then verified the scope of the prerequisite review bindings.

Both alternatives give the asserted integer rank and inequalities, including the application to all sixteen translates.
I found no mathematical gap.

For the first alternative C1559 forces any eigenvalue to be a constant root of the commuting characteristic polynomial.
The coefficients are Laurent polynomials, so this identity survives specialization at \((1,1)\) with the monic term intact.
Applying C1562 to \(X-\lambda I\) in a splitting field fixes the coefficients of \(X\) and runs through every conjugate of \(\lambda\) over \(\mathbb Q(i)\).
The right side of C1562 (1) is independent of the embedding for every power.
C1564 gives the sign even for singular evaluations.

For the second alternative the diagonal entries are logarithmic units by boundedness and their finite full logarithms.
The constant factors \(L,R\) have full column and row rank respectively.
Thus \(T\) maps onto the whole affiliated module of dimension \(h\) and \(S\) identifies it with its image, proving (2) also for \(m=1\).
Nilpotence at \((1,1)\) rules out nonzero eigenvalues of \(B\) by the same specialization argument.
An eigenvector of \(X\) with nonzero eigenvalue would lie in the image of \(S\) and give one for \(B\).
This leaves only the rational shift zero to check for conjugacy.
For \(q(0)\ne0\) the polynomial in \(B\) is injective by factorization into nonzero shifts.
C1504 transfers its full logarithm to the invariant image of \(S\), of trace \(h\).
Clearing the upper block using \(q(0)^{-1}\) on the quotient costs zero by C513, giving precisely the additional \((n-h)\log|q(0)|\) in (3).

Before stabilization each rank drop is at least one, so \(j\le h-r\) when \(r>0\).
The full column rank of \(L\) and full row rank of \(R\) give \(\rho(LB^jR)=r\).
At \(j=0\) the selected determinant is a nonzero Gaussian integer.
At \(j=1\) C1557 supplies a full square of size \(r\le2\) and applies again to that square for the sign.
At \(j=2\) necessarily \(r=1\), and C1560 applies to a nonzero entry without any nilpotence assumption on \(B\) itself.
Multiplication by the selected diagonal factors preserves the full rank and lower bound in each case.
Coordinate projections are contractions, so the positive singular values of this square are bounded above by those of \(X^{j+1}\) in decreasing order by C1311.
The two positive spectra have equal mass \(r\), which is essential to (4).

If \(m-1>j\), equality of successive kernels makes \(B\) injective on \(V\), and equality of successive image dimensions makes it onto there in the affiliated module.
For \(m-1=j\) the remaining factor is simply \(q(B)\).
Thus C1563 applies to the ordered matrix \(B\) with \(g=z^j\), including \(g=1\).
The restriction of \(S\) identifies \(V\) with \(W\) in the affiliated modules, so C1504 transfers the logarithm with the same trace.
Only the polar calculation of C1563 (2) is needed on \(W\).
Indeed \(X^{j+1}=|(X^{j+1})^*|J\) with final support \(W\), and both the positive factor and \(f(X)|_W\) are injective in this corner.
Multiplicativity there adds the transferred logarithm, with \(f(X)X^{j+1}=X^m q(X)\).
Zero rank gives the zero product, and \(h=0\) gives only scalar evaluations at zero with the multiplicity \(n\).

In both alternatives the scalar sign applied to \(p^k\) for each \(k\) gives the limsup condition in C1566.
The kernel of each nonconstant Smith factor splits by the relatively prime powers of its distinct linear factors, and all their nullities are integers.
Nonzero constants have zero nullity, and the zero matrix has an empty sum.
This proves (1) by C1566 with the summed trace.

For the application each infinite order generator has uniform circle law by its trace moments.
The circle mean of \(\log|1-z|\) is finite by local logarithmic integrability and equals zero since \(1-z^2=(1-z)(1+z)\) makes the same mean twice itself.
Thus every translated difference has full logarithm zero by C513 and has zero commuting specialization.
The substitution \(z\mapsto 1+z\) and its inverse preserve Gaussian polynomial coefficients and divisibility, hence also primitivity and the Smith comparison.
The argument requires no determinant condition or row restriction.

The cited interfaces suffice for source coverage.
I used the proved decision of C1566 for the same Smith comparison cited at its initial decision in the proposal.
The logarithmic operations agree with the [recorded HS07 scope](../literature/HS07/Yin_U001.md#affiliated-logarithms).
This review covers the deduction in C1568 and its direct interfaces, without a new audit of the underlying source proofs or any Task completion claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1568 statement](../../claims/Yin_C_A1568_v1.md#statement) | Both alternatives, all rectangular polynomial matrices, integer ranks, both inequalities and the sixteen translates. |
| [Finding](#finding) | [C1568 argument](../../claims/Yin_C_A1568_v1.md#argument) | Whole deduction through (2)–(4), stabilization, invariant images, scalar tests, Smith comparison and translation. |
| [Finding](#finding) | [C1566](../../claims/Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) | Primitive factors, rank formula, limsup and conjugacy tests and lower bound. |
| [Finding](#finding) | [C1564](../../claims/Yin_C_A1564_v1.md#decision-reviewed-all-polynomials) | Sign for all scalar polynomials of an ordered matrix of size at most three. |
| [Finding](#finding) | [C1559](../../claims/Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Shifted power nullities, stabilization and commuting characteristic polynomial. |
| [Finding](#finding) | [C1562](../../claims/Yin_C_A1562_v1.md#decision-reviewed-stabilized-comparison) | Equality of power nullities under embeddings fixing Gaussian rationals. |
| [Finding](#finding) | [C1552](../../claims/Yin_C_A1552_v1.md#decision-reviewed-sixteen-translates) | Integral rank factorization and exact diagonal entries. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units, shears and multiplicativity in finite corners. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Transfer through the two rectangular intertwiners on their supports. |
| [Finding](#finding) | [C1557](../../claims/Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Full submatrix of an ordered matrix and its sign. |
| [Finding](#finding) | [C1560](../../claims/Yin_C_A1560_v1.md#decision-reviewed-four-powers) | Full logarithm of a nonzero entry with four alternating powers. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tail inequality for coordinate contractions at unchanged rank. |
| [Finding](#finding) | [C1563](../../claims/Yin_C_A1563_v1.md#decision-reviewed-polynomial-images) | Sign on the image of a power of the ordered matrix and the polar product calculation. |
