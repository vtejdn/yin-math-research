---
author: Yin
---
# Finite polynomial tests for the measure of orders

## Finding

At 2026-12-21T20:20 UTC I found that the [argument of C1153 v1](../../claims/Yin_C_A1153_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1153_v1.md#statement), including the converse, continuity on attainable data and the comparison (2).
I inspected Git blob `039864f1cf827c03a72db98d921057352d801490` for Yin in a separate agent context and took no part in development or repair.
I received the fixed input, scope and applicable requirements without proposer discussion or defenses.
I formed my findings from the mathematics and necessary inputs before consulting assessment outcomes and prior reviews.
This finding concerns C1153 alone.

### The division rings and the rank at every height

The representation can have a kernel because the splitting takes place in \(E\), where the trace rank is faithful.
In the lattice case C1145 transfers the lattice to \(E\).
Each splitting of a nonminimal summand of \(E_E\) at a proper nonzero cyclic submodule increases the number of summands, each of rank at least \(1/h\).
The endomorphism ring of their final direct sum gives the asserted matrix rings.
For any such product, equivalence within each block and diagonal reduction give the weights \(w_j\) with \(\sum_j d_jw_j=1\), without a rationality assumption.

The specialization in C783 needs only a finitely generated commutative coefficient algebra over an algebraically closed field, with inverses adjoined for the coefficients to be preserved.
It works also with the residue field in place of the scalar extension.
In the domain so obtained, right multiplication is left linear and left multiplication is right linear.
The dimensions of the monomial spaces cannot double at every step, giving both common multiples.
An invertible change of coefficient basis over the trivially valued field preserves the minimum in (3).
Scaling to order zero gives nonzero residues with nonzero product, so the order is multiplicative and differences of orders are well defined on fractions.

For (4), the reduction of an order-zero denominator is invertible in \(D_k\).
Finitely many central errors of strictly positive value generate a nilpotent ideal at any fixed \(t\), so the image of the denominator is a unit.
A common right denominator scaled to order zero leaves both right multipliers of order zero.
This verifies equality and addition after mapping.
In \(cu=bx\) with \(u,b\) of order zero, \(x\) has the order of \(c\), and \(b^{-1}c=xu^{-1}\) gives the product denominator \(du\) in that order.
The zero numerator case is immediate.

The realizing field of C1145 has full real value group and the residue section fixes \(\mathbb C\), as required for C1136 with \(v/t\).
In each block, independence of the residue scalars and injectivity into the residue division ring make the central sum invertible whenever any coefficient on that block is nonzero.
Its rank is therefore the joint support rank.
Thus C1145 identifies the pullback on \(E\) and on \(R\).
Both quotients used to clear a least-order pivot are integral, so the elementary operations and their inverses survive (4) even when the pivot itself vanishes at height \(t\).
The idempotent formula gives \(w_j(t-s)_+\) per pivot, including zero at \(s=t\).
Padding to \(nd_j\) columns per block gives mass \(n\), with \(nh\) equal weights after subdivision in the lattice case.

### Specialization and the converse

The fraction field of each prime quotient embeds in every realizing field for that prime.
Tensor inclusion over a field and inversion of nonzero denominators preserve this embedding for the division rings.
Each pivot tree is finite because each step removes a row and a column.
Clearing central denominators in the common multiple identities leaves polynomial identities, and expansion in a basis tests them coefficient by coefficient.
The tests ensure that every required denominator stays nonzero and that each terminal rectangle stays zero or empty.
Thus the same formulas work on a constructible neighborhood for every allowable branch there.
The prime ideal axioms are closed conditions in a product of two-point spaces, giving a finite subcover even for the uncountable coefficient field.
For surviving entries only finite minima enter the differences, so cross products decide all comparisons, including ties.

If a projection lacks a finite decomposition into minimal pieces, regular splitting and the support projections of C1139 give a proper nonzero subprojection and its orthogonal complement in that projection.
At least one piece still lacks the decomposition.
The retained orthogonal pieces have summable traces, so the series defining \(a\) converges in rank to its bounded operator sum.
Its kernel at \(1/j\) has positive trace, whereas outside the displayed closed set the shifted operator is invertible.
C1145 identifies these nullities with the infinite atoms at trivial evaluations.
Finitely many univariate polynomials give a constant vector off a finite set even if some are identically zero.
This proves the converse for \(R=E\) without any regularity requirement on the proposed rule.

### Simultaneous integer tests

C1148 identifies the measure for each complex extension with that for its rational restriction and supplies an extension for every rational parameter.
For any lift to \(\overline{\mathbb Q}[z]\), (3) on the tensor product with \(\mathbb C\) extends the lift and computes the required complex orders as minima.
The finite Galois extension in (5) is separable, so its embedding matrix in a power basis is Vandermonde at distinct conjugates.
Both it and its inverse preserve the minimum order, also for the zero vector.
Translation permutes the subsets of conjugates, giving precisely the partial sums of sorted orders.
The first infinite sum fixes the entire remaining tail without subtracting infinities.

By maximality of \(S\), each \(\sigma\) giving finite orders throughout \(S\) gives infinite orders elsewhere.
There is at least one such \(\sigma\), and the constant \(1\) ensures \(s\ge1\).
Each distinct pair of candidate vectors rules out at most \(s-1\) positive integers \(q\), so the stated range suffices also for \(s=1\).
The finite minimum for the weighted product is attained by an actual Galois automorphism and identifies its vector uniquely, even if several automorphisms realize it.
Extending that automorphism to the algebraic closure preserves the rational profile.
All possible subset and exponent choices are finite in number, and comparisons of finite integer combinations reduce to products after moving negative terms across the inequality.
Clearing rational denominators costs zero order.

### Uniformity and limits

C476 with constant zero makes the group class closed, since each fixed complex word rank is continuous and the common lattice is closed.
On the compact subspace of zero and infinite orders, the prime quotient has a finitely generated fraction field over \(\mathbb Q\) embeddable in \(\mathbb C\).
Constant evaluations therefore suffice, and C1144 identifies the rank with the integral of \((1-s)_+\).
Its finite range makes the function locally constant.
A finite cover by word and scalar cylinders works for the whole coefficient template, so the same complex evaluation in two groups requires only the union of the word tests.

With the specified \(\ell\), C1150 bounds \(nh(1-H_\ell/H_{\ell+d})\) by \(nhkd/(knhd+1)<1\).
The positive degree bound and a dummy variable cover constant matrices.
The common basis choices give bounded row stacks on fixed word labels, including the identity.
Every increment is the exact observation of C1078 (2), and C1150 (4) gives equality of the distribution functions at all finite thresholds, including ties.
Equal total mass fixes the remaining atom at infinity.
A common complex lift thus suffices for each rational profile, and one representative per occurring word pattern gives the finite union.
In both settings the coordinate projection from the compact parameter space onto its Hausdorff image is a quotient map, giving the asserted continuity.

In (2) countability permits simultaneous subsequences for the two groups and both full integer profiles.
Subexponential growth excludes negative limiting orders on the complex side, and the triangle error tends to zero.
On the ring side only finitely many primes divide a fixed nonzero integer, and along those primes the relevant \(a_i\) tend to infinity.
The factor \(e_i/b_i\le2/a_i\) therefore gives the required triviality.
The two limiting profiles and groups agree on the finite data.
Marked convergence gives the word traces in C1146.
The base ranks \(\rho_i\) satisfy [C1141 (1)](../../claims/Yin_C_A1141_v1.md#ranks-at-one-modulus) by hypothesis, and C1144 (5) uses exactly the prescribed extensions \((\rho_i)_{T_i}\).
These theorems apply separately to the two limits and yield the same bounded continuous integral.
This proves convergence of the difference without a common marked limit or a claim about unbounded logarithmic moments.

### Evidence and limits

I checked the inputs at their uses and compared the applicable independent findings [R418](Yin_R_A0418_v1.md#finding), [R735](Yin_R_A0735_v1.md#finding), [R993](Yin_R_A0993_v1.md#finding), [R1035](Yin_R_A1035_v1.md#finding), [R1087](Yin_R_A1087_v1.md#finding), [R1090](Yin_R_A1090_v1.md#finding), [R1093](Yin_R_A1093_v1.md#finding), [R1095](Yin_R_A1095_v1.md#finding), [R1096](Yin_R_A1096_v1.md#finding), [R1098](Yin_R_A1098_v1.md#finding), [R1099](Yin_R_A1099_v1.md#finding) and [R1101](Yin_R_A1101_v1.md#finding).
Restoring the initial selectors and omitting later decisions in memory reproduced the eleven recorded Claim hashes.
R993 identifies C1034 by its initial registration and sections.

For the algebraic inputs I used [R776 on Hungerford IX.1.10 and IX.3.3](Yin_R_A0776_v1.md#source-scope), [Linnell on right fractions](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) and [The Stacks Project, Tag 00FV, part (1)](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
For (5) I used the [20 December selections](../literature/The26b/readme.md#yin-on-finite-field-extensions) and [R987](Yin_R_A0987_v1.md#source-coverage) for Lemma 9.19.1 and Lemmas 9.12.11–13 on primitive elements and embeddings.
I found no unresolved source dependency in this scope and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1153_v1.md#statement) | Both finite rules, weights, converse, continuity on attainable vectors and comparison (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1153_v1.md#argument) | Whole argument including (3)–(5), all pivot choices, joint descent, uniformity and both subsequential limits. |
| [Finding](#finding) | [C1145](../../claims/Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Tracial realization, central tests, restriction, lattice transfer, measure, endpoints and continuity. |
| [Finding](#finding) | [C1144](../../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Splitting with discrete ranks, constant evaluations, joint continuity and mixed characteristic limit with lifted orders. |
| [Finding](#finding) | [C783](../../claims/Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Specialization, domain and common multiples for arbitrary extensions of the algebraically closed base. |
| [Finding](#finding) | [C1136](../../claims/Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product rank and scalar formula on idempotents over the residue division blocks after rescaling. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#description-of-the-closed-face) | Compactness of the constructible prime spectrum. |
| [Finding](#finding) | [C1139](../../claims/Yin_C_A1139_v1.md#subspaces-and-comparison) | Support projections for split right submodules in the converse. |
| [Finding](#finding) | [C1148](../../claims/Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Complex lifts of rational orders, equality on restriction and compact parameter spaces. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Primitive element and distinct embeddings for a finite Galois number field in (5). |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Closure of the determinant bound and convergence of each fixed complex word rank. |
| [Finding](#finding) | [C1150](../../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Uniform dimension estimate and exact lattice formula from bounded stacks at every threshold. |
| [Finding](#finding) | [C1146](../../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Logarithmic order convergence on regular tuples under the integer tests and the growth condition. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#definition) | Exact background and rank increments on adjoining a row block in (2) of C1078. |
