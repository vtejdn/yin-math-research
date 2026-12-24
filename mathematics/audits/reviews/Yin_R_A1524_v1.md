---
author: Yin
---
# The logarithm of a Gaussian integer polynomial in one ordered matrix through size three

## Finding

At 2026-12-24T03:25 UTC I independently checked the full statement and argument of [C1564 v1](../../claims/Yin_C_A1564_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development and received the fixed proposal and mathematical prerequisites without development discussions, defenses or prior findings on the proposal.
The deduction passes with C1561 v2, C1562 v1 and C1563 v1 taken as hypotheses at their initial decisions.
I checked the interfaces used here, without reauditing the proofs of those inputs or assessing Task completion.

### The stabilized case

C1559 applies to the Laurent entries, with the same marked quotient and summed trace.
Equality of two consecutive kernel dimensions gives equality of the nested kernels by faithfulness, and taking inverse images then gives stabilization.
Thus each strict increase costs at least one dimension and the mutually disjoint primary idempotents give \(\sum e_\mu\le n\).
On each corresponding summand the factors at other roots are units, and every factor acts invertibly on the remaining module.
The module image of a bounded matrix is represented by its closed image projection by polar decomposition.

When all multiplicities reach stabilization, \(p(X)\) kills the primary summands for its roots and acts invertibly on the remaining module.
Its restriction to \(W\) is therefore injective, so C1563 (1) with \(q=g=p\) applies.
Extending this restriction by zero gives \(p(X)P_W\) of rank \(\dim_G W\), the rank of \(p(X)\).
The product tail estimate in C1311 with threshold one for \(P_W\) bounds every positive tail of the extension by that of \(p(X)\).
Equal positive masses allow integration against the increasing truncated logarithm and passage to the limit from above.
This proves the claimed direction even for a nonreducing image.
The zero polynomial and a zero image give an empty positive spectrum, and a nonzero constant \(a\) gives \(n\log|a|\ge0\).

### The remaining multiplicities

An incomplete chain uses at least two dimensions, leaving at most one for other roots.
For \(A=X-\lambda I\) in C1562 (1), every embedding fixes \(X\) and changes only the shift.
The same holds at any other root.
Extending embeddings to the splitting field as in the proposal accounts for all conjugates, which are distinct roots of the minimal polynomial in characteristic zero.
Each positive dimension occurs at only one root in this case, forcing those roots into \(\mathbb Q(i)\).
The commuting characteristic polynomial has Laurent coefficients, so evaluation at \((1,1)\) preserves the vanishing and the monic leading coefficient in the convention \(\det(zI-X_{\rm c})\).
In a reduced fraction the denominator must divide a power of the numerator, hence is a unit.

Monic division therefore gives integral \(g,q\).
On the \(\lambda\)-summand \(q(\lambda)\ne0\) gives invertibility, and \(g(X)\) kills any other positive-dimensional primary summand.
The complementary module contributes no kernel, so C1563 (2) applies with the bounded \(Y=g(X)\), including when \(q\) is constant.
For a linear \(g\), part 1 of C1557 gives the sign directly.
With a second positive dimension the primary dimensions must be \(2,1\), and the two linear factors remove one dimension each.
For a repeated factor in \(g\), strict increase to three forces the successive dimensions \(0,1,2,3\), so the square also has rank one.
In both quadratic cases all entries have the support of C1560, since zero exponents allow linear and constant terms.
A nonzero entry supplies a nonzero collected Gaussian coefficient, whose modulus is at least one.
The resulting bound is independent of every parameter listed in the statement.

### Source scope

The cited project inputs cover the comparisons and decomposition used here.
The Gaussian arithmetic uses the Euclidean domain consequence recorded with Hungerford III.3 in C1550.
I found no missing source for this deduction and did not reinspect the original book.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1564_v1.md#statement) | All marked groups, ordered matrices of sizes one through three and Gaussian integer polynomials, including singular evaluations and the uniform bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1564_v1.md#argument) | Entire deduction, including compression, arithmetic, integral factorization and both quadratic cases, conditional on the specified initial inputs. |
| [Finding](#finding) | [C1559](../../claims/Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Shifted kernel dimensions, commuting determinant bound and affiliated splitting. |
| [Finding](#finding) | [C1561](../../claims/Yin_C_A1561_v2.md#decision-initial) | Marked quotient, number fields and embeddings assumed in C1562 and C1563. |
| [Finding](#finding) | [C1562](../../claims/Yin_C_A1562_v1.md#decision-initial) | Equation (1) assumed for shifted powers over the splitting field. |
| [Finding](#finding) | [C1563](../../claims/Yin_C_A1563_v1.md#decision-initial) | Equations (1) and (2) assumed on the indicated closed polynomial images. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tail inequality applied to right multiplication by a projection. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Unique factorization in the Gaussian integers. |
| [Finding](#finding) | [C1557](../../claims/Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Part 1 for an ordered linear factor. |
| [Finding](#finding) | [C1560](../../claims/Yin_C_A1560_v1.md#decision-reviewed-four-powers) | Rank-one estimate on four alternating powers, including zero exponents. |
