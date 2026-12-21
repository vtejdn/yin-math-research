---
author: Yin
---
# Independent review of logarithmic singular value orders from exact ranks

## Finding

At 2026-12-21T19:41 UTC I found that the [argument of C1146 v1](../../claims/Yin_C_A1146_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A1146_v1.md#statement), including the unbounded case and both group comparisons.
I inspected the working file with Git content hash e10c9c067d5314f883c11251b6a0aaaf7b952b72 for Yin as a separate reviewing agent with no role in developing or repairing the proof.
I received the fixed claim, the applicable rules and human scope, with access to the mathematical inputs and no proposer discussion or defense.
I formed my initial findings before consulting assessments or prior project reviews.
This review makes no Task completion judgment.

### The observation and the rank axioms

In C1078 (2) polar decomposition transfers the trace to the input support, giving the factor of two in (1) even for a rectangle.
The integrated scalar function is bounded, including at zero, and the two logarithmic errors lie in the same interval of length \(\log 2\).
Thus no subtraction of infinite trace integrals occurs.
The length of the set of \(u\in[0,1]\) with \(s>e^{-uL}\) gives (9), including the endpoints.

The bounded restriction test is valid because the affiliated product with the input projection is densely defined and the operator is closed.
Its bound extends to the entire projected subspace.
Intersecting good subspaces loses at most the sum of their codimensions, also when the second subspace is a kernel.
This verifies the perturbation bound in rank.
Tightness on each finite word support makes coefficient errors tending to zero negligible in every fixed positive tail.
For \(0<b<1\) the fraction of the interval in (9) testing thresholds at most \(b\) tends to one.
The lower bound at continuity thresholds \(2b\) therefore gives the stated lower limit as \(b\downarrow0\).
The upper bound by actual rank proves the sufficient pencil test, and uniform boundedness allows moment approximation on a common compact spectral interval.

The ultralimit orders satisfy the valuation inequality since the cost of addition tends to zero.
Finite orders give inverses in the quotient, real exponentials realize all orders and the monic root bound ensures algebraic closedness.
The growth hypothesis puts the slots in \(O\).
Truncation costs at most the discarded support rank on each letter and its adjoint.
The product and sum estimates of C417 apply to these affiliated matrices, so finitely many occurrences have vanishing total cost regardless of the coefficients.
After truncation each word of fixed length has subexponential norm.
For any \(\delta>0\), an error of order at least one therefore contributes only for \(u>1-\delta\) in (9) on a set of indices in the ultrafilter.
Halving a threshold shifts \(u\) by \((\log 2)/L_i\), verifying invariance under these errors in either direction.

The product comparison with a nonzero left factor \(X\) costs at most the number of input columns times \(\log^+\|X\|/L_i\).
The adjoint has the same positive tails, so this gives both product bounds.
For the triangular axiom the term with no exponential in the integrated logarithm vanishes after division by \(2L_i\).
The Schur complement uses \(I-X(I+X^*X)^{-1}X^*=(I+XX^*)^{-1}\), valid for rectangular \(X\).
The shear path has zero traced logarithmic derivative by strict triangularity, while adding a positive summand gives nonnegative derivative by cyclicity.
The argument uses only bounded strictly positive invertible paths at each index, consistent with the finite trace calculation in FK52.
Normalization and block sums follow directly from the singular measures.

### Identification and restriction

Replacing a product by the enlarged block reduces the number of multiplications in the entries, and elimination of the unit pivot shows that the enlarged matrix has rank one greater than the original.
Zero padding preserves rank, so (2) identifies the restriction on every polynomial matrix.
The image of the free star algebra generates its actual star-regular closure by an epic map, as in C1145 using [JZ19, Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
The subsequent inclusion is dense in rank by definition.
Thus C1040 applies over \(\mathbb C\) to both scalar algebras \(A_1\) and \(B\).
Both ranks on \(R\otimes B\) restrict to \(r\), and their extensions are the restriction of (10) on the larger algebra and the pullback by the ordinary ultralimit, respectively.
Order reflection transfers the lower bound to \(E\otimes B\).

For a nonempty independent list of residues the maximum modulus has order zero, so normalization multiplies by a unit and leaves the residues independent.
The ordinary limit vector has maximum modulus one.
On the support \(p\) of the limit combination the lower bound and factorization through \(p\) give the same rank.
On its complement the eliminated central element is a linear combination of the others, so deletion preserves the joint support there.
The corresponding coefficient differences are independent modulo positive order since the transformation on the shorter list has independent rows.
The two central pieces add in rank by mutual factorization with their block diagonal.
This verifies the induction even when \(p=0\) and gives the exact test of C1145 (2).

The scalar rank is \((1-v(c))_+\).
Uniqueness therefore identifies both ultralimits in (3) using the same scalar representatives, whether or not a profile exists.
With (4) the resulting valuation realizes the given profile, so C1145 (3) and independence of realization give (5).
For a smaller coefficient algebra the scalar representatives in the realization of C1145 (7) are unchanged and each coordinate rank restricts to the actual smaller rank.
The same realization thus satisfies (7) for the center of the smaller ring, without assuming centrality in the larger one.
Uniqueness at each height and pullback along the coefficient maps justify the asserted restriction.

### Distribution and groups

Rescaling divides the valuation by \(t\), and \(tB_{tL_i}\) tests exactly \((t-x)_+\) at the original scale.
Together with fixed column mass these tests approximate every continuous function on the compact half-line by interpolation with a constant tail.
This proves (6) and the weak comparison without (4).
A constant matrix sends its positive singular mass to order zero and its kernel to infinity.
For the pencil the orders of scalar polynomials are their vanishing orders, independently of the direction of approach.
C1145 (6) then gives the difference of the two nullities in (7), with no mass at infinity since successive rank drops tend to zero.
The closed tail at a positive noninteger is a continuity set.
In the displayed example the smaller singular value is asymptotic to \(2|w|^2\), so the count at the integer threshold misses the mass one.
No first moment convergence is used.

Word traces and boundedness give weak spectral convergence on every fixed word matrix.
The omitted-zero bound controls the negative logarithmic integral by \(n\log C\), unchanged by zero padding.
It gives both the uniform small positive tail estimate and the bound on rank minus \(B_{L_i}\).
Separating the zero atoms then permits passage of every truncated logarithm to the limit, yielding \(D(G)\).
For permutation tuples the relevant nonzero Gram coefficient has integral absolute value at least one unless the rank is zero, when the omitted integral vanishes.

Relators minus one have vanishing limiting rank, so the rank descends through the ideal of relations.
The scalar and integral prescriptions follow at each height.
On a free abelian subgroup the coefficient normalization gives a nonzero Laurent polynomial on distinct elements in the limit.
Its regular rank is one by C1140, so the lower bound forces full rank.
On a finite cyclic subgroup the constant Fourier idempotents give all primitive lifts by uniqueness modulo the nil ideal.
Their regular weights and the complementary weights are lower bounds summing to one, hence exact.
The sequence field has cardinality at most the continuum and residue characteristic zero.
All four tests of C1144 apply, so its realization independence requires only the integer polynomial profile here.
At height one C1144 (5) with the stipulated chain ring lifts has the same limit as the complex observation.
This proves (8) without a comparison of the rates.

### Evidence and limits

I checked the direct inputs at these uses and compared the applicable independent findings [R359](Yin_R_A0359_v1.md#rank-filtrations), [R999](Yin_R_A0999_v1.md#finding), [R1035](Yin_R_A1035_v1.md#finding), [R1092](Yin_R_A1092_v1.md#finding), [R1095](Yin_R_A1095_v1.md#finding) and [R1096](Yin_R_A1096_v1.md#finding).
For the last four, restoring the initial selector and omitting the later decision in memory reproduced the recorded claim hashes.
I used the existing JZ19 and FK52 source inspections at the indicated passages without a fresh audit of the original papers.
I found no unresolved dependency at the stated uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1146_v1.md#statement) | All hypotheses and assertions (1)–(8), unbounded inputs, scalar profiles, threshold warning and mixed comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1146_v1.md#argument) | Whole proof including (9)–(10), the block triangular rank axiom, center tests, restriction, weak convergence and the group argument. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#what-the-points-are) | Empty-background quadratic formula, factor two and summed trace on affiliated matrices. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Affiliated supports, products, adjoints, perturbation in rank and truncation. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#decision-reviewed-base-change) | Extension and order reflection at fixed rank with both scalar tensor factors. |
| [Finding](#finding) | [C1145 statement](../../claims/Yin_C_A1145_v1.md#statement) | Unique rank, center tests, measure, independence of realization and kernel increments. |
| [Finding](#finding) | [C1145 decision](../../claims/Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | The same assertions with the regular realization in (7) used for restriction. |
| [Finding](#finding) | [C1144](../../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Limiting field, group prescriptions, integer profile and chain ring comparison at height one. |
| [Finding](#finding) | [C1140](../../claims/Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | Regular rank of nonzero Laurent polynomials on the indicated free abelian subgroups. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Comparison with the bounded invertible trace logarithm derivative and its finite tracial adaptation. |
