---
author: Yin
---

# Independent review of stable finiteness for groups acting on sites

## Finding

At 2026-12-15T23:03 UTC I independently reviewed for Yin the [C701 v1 proposal](../../claims/Yin_C_A0701_v1.md#decision-initial) at unfiltered Git blob hash `a8064d940406f3087f9e020cbe0ab06a14ac3208`.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed proposal, scope and input locators without development dialogue, author defenses or prior review conclusions.
I formed my initial findings from the proposal, the relevant [A0008 v2 question](../../tasks/Yin_T_A0008_v2.md#original-question), the mathematical inputs and Phung's journal text before consulting the earlier independent review of C505 and checking the additional bibliographic locator for the comparison with Hopficity.

The whole argument establishes the statement, with the representative convention below and with powers compared at the same exponent.
I found no unresolved mathematical dependency.
This finding concerns a permanence result for stable finiteness and makes no completion assessment for A0008.

### The coset modules and the induction

Each \(L_S\) preserves \(K_S\), giving the unital inclusions for necessity.
For \(T\subseteq S\), an element of \(L_S\) fixes each site of \(T\) and preserves its complement.
Checking on each generating subgroup therefore gives equivariance of \(\pi_T\) under \(L_S\), even with nontrivial automorphisms at fixed sites.
The same check gives composition of deletions by intersection.
In (3) the first multiplier acts on the second lamp by the last label \(r_{ghc}^{-1}g r_{hc}\), canceling \(r_{hc}^{-1}\) in that lamp's argument.
This verifies the semidirect product law.
The scalar diagonal acts on the left of the coordinates of the free right module, so only commutation between coefficients and group labels is needed.
Finite propagation bounds both row and column supports because each \(g\) acts by a permutation.

For fixed \(b,c\), distinct \(g\) with \(gc=b\) give distinct basis labels in the decomposition of \(C_S\) over \(R[K_S]\) indexed by \(L_S\).
Taking \(c=g^{-1}b\) tests every output row for each \(g\).
Replacing \(r_b\) by \(r_b l\) applies an automorphism after deletion, proving both directions of (5).
For \(S=\varnothing\) take the sole representative \(r_G=1\) to obtain literally the deletion in the base case.
An arbitrary representative conjugates the result by \(r_G^{-1}\), which preserves the inverse identities.
Thus induction at a proper \(T\) transfers the reverse identity from its own coset module to the module for \(S\) by the same zero test.

In (6) one has \(F_U^{-1}=B_U P_U\) for every proper \(U\).
Recursion therefore needs only finite products of the given operators and never inverts \(F_S\) in advance.
If \(T\subseteq V\), deletion retains \(A_T\) and all the earlier factors of \(P_T\).
Otherwise the factors surviving in \(\rho_V(P_T)\) form exactly \(P_{T\cap V}F_{T\cap V}=A_{T\cap V}=\rho_V(A_T)\) in the prescribed order, proving (7).
For (8) the last label \(l=r_b^{-1}g r_c\) sends \(S\cap r_c^{-1}Y'\) to \(S\cap r_b^{-1}gY'\).
For a second label \(r_c^{-1}h r_d\) the product is \(r_b^{-1}gh r_d\), where \(gh\) belongs to the product of the two finite propagation sets.
Thus \(Y\cup PY'\) bounds the sites before applying \(r_b^{-1}\), uniformly over all rows.
Deleting a site missed in that row fixes its entries but annihilates \(F_S-I\) by (7).
All remaining rows have distinct tuples in \(Y^S\), since equality of tuples puts the two representatives in the same left coset of the pointwise stabilizer.

To test a single deletion, take \(G=\mathbb Z^2\) acting on the disjoint union of the two coset spaces of its coordinate subgroups.
Let \(S\) consist of their two identity cosets and take a group element with a nontrivial lamp at each of those sites in the restricted direct sum, with \(R=\mathbb Z\).
The common stabilizer is trivial, but deleting either site in (3) changes infinitely many rows indexed by its own stabilizer.
For the ordered product in C701, finite propagation gives finitely many columns once the nonzero rows of the difference have been bounded.
Compression to a common finite coordinate set preserves the right inverse equation for \(F_S\) and \(B_SP_S\) because \(F_S\) is block diagonal there.
Stable finiteness handles the enlarged matrix size over \(C_S\), and a zero difference needs no compression.
This makes \(A_S\) invertible with inverse \(B_S\).
Every coefficient in \(D\) uses only finitely many generators, so one finite \(S\) works for all of them and (5) with \(a=1\) gives \(D=0\).
This also covers finite or empty \(X\) and uses no countability condition.

### Graph products, wreath products and powers

Vertex deletion respects all edge relations and splits the map from the induced graph product.
For a complete graph the commuting factors with finite support give the restricted direct sum.
For the regular action every nonempty set has trivial pointwise stabilizer, and the possible finite cardinalities give exactly (2).
Trivial action of each site stabilizer makes \(L_S\) centralize all generators of \(K_S\).
For untwisted lamps locally embeddable in finite groups, take a finite table containing the identity, the labels in both matrices and the products in both orders.
Coordinatewise local embeddings of the finite product of lamps preserve equality and inequality of these labels, hence both the inverse equation and any nonzero reverse defect with coefficients in \(R[L_S]\).
The left regular representation of the resulting finite group ring is faithful by evaluation at its identity vector.
Stable finiteness of \(R[L_S]\) follows by inclusion in \(R[G]\) and excludes the defect at the enlarged matrix size.
Finite subgroups suffice for locally finite lamps, and reduction modulo an integer exceeding all relevant coordinate differences separates the finite table in a free abelian lamp.

For every finite \(r\ge1\) the \(r\) copies of the sites carry the respective coordinate actions of \(G^r\).
Thus the comparison for the wreath product \(W\) is between \(R[W^r]\) and \(R[G^r]\) for the same \(r\).
No inference from one power of \(G\) to another is used.
Taking \(R=\mathbb F_p\) for each prime and retaining all matrix sizes proves (9).
The disjoint union of \(G/H\) over all subgroups \(H\) is allowed.
If \(G\) is torsion-free, every element of finite order in the extension in (9) lies in the torsion-free kernel \(\mathbb Z^{(X)}\) and is trivial.
This supplies neither a determinant inequality nor a counterexample to one.

### Finite perturbations and sources

I checked Phung's [Definition 5.1](../../literature/pdf/Phu24.pdf#page=8), [products (5.1)–(5.2)](../../literature/pdf/Phu24.pdf#page=9) and [action (6.1)](../../literature/pdf/Phu24.pdf#page=11) on printed pp. 1096–1097 and 1099.
Writing the intermediate column as \(gt\) gives the ordered product
\[
  \big(\alpha_1(t)+\beta_1(g)(t)\big)
  \big(\alpha_2(t^{-1}g^{-1}h)+\beta_2(gt)(t^{-1}g^{-1}h)\big).
\]
Summation gives precisely (10) for the product, with no interchange of coefficients.
The first coordinate and the entries at \(h=gt\) recover both parts even for finite \(G\).
Given \(AB=I\) over \(D^1(R[G])\), let \(X,Y\) be the respective second coordinates in (10) and let \(U\) be the uniform part of \(X\).
Direct finiteness at size \(m\) in the first coordinate makes \(U\) invertible.
Then \(U^{-1}X\) has right inverse \(YU\) and differs from the identity on a finite block because the perturbation has finite support and every column of \(U^{-1}\) has finite support.
Stable finiteness of \(R\) suffices for this block and follows from stable finiteness of \(R[G]\).
The uniform inclusion gives the converse.
For fields the block argument works with direct finiteness of \(M_m(R[G])\) at the given \(m\), since all finite matrices over the field already satisfy direct finiteness.

I accept [Phung, Theorem 7.2 (i) and (iii)](../../literature/pdf/Phu24.pdf#page=14), pp. 1102–1103, for the dynamical consequence alone.
The field is arbitrary, \(G\) is infinite and \(n=m\ge1\).
[Definitions 1.1–1.2](../../literature/pdf/Phu24.pdf#page=2) on p. 1090 use one finite memory for the rule, constancy off a finite set and injectivity throughout the shift-orbit closure.
I checked the statement and its application without auditing the entire source proof.

The source identifications suffice at these scopes.
[C505](../../claims/Yin_C_A0505_v1.md#a-finite-trace-at-one-site) and the [independent finding R448](Yin_R_A0448_v1.md#finding) concern an analytic finite corner for abelian lamps under their own countability and stabilizer hypotheses.
No deduction here depends on that descent theorem or inherits its review.
The [journal Theorem 1.5 of Bradford and Fournier-Facio](https://link.springer.com/article/10.1007/s00209-024-03589-3) agrees with [arXiv:2211.01510v2, p. 3](../../literature/pdf/BFF24--arxiv.pdf#page=3).
For a finitely generated abelian base and finitely generated acting group it tests Hopficity of the wreath product through Hopficity of the acting group and direct finiteness at matrix sizes determined by the primary multiplicities over the acting group's prime-field algebras.
This verifies the comparison in C701 without using that theorem as a premise or auditing its proof.
The bounded comparison establishes no priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0701_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0701_v1.md#statement) | All hypotheses and conclusions, including twists, powers and fixed matrix size. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0701_v1.md#argument) | Whole proof of (1)–(10), all examples and consequences. |
| [Finding](#finding) | [Finite perturbations](../../claims/Yin_C_A0701_v1.md#the-case-of-a-finite-perturbation-of-convolution) | Both ring implications and translation of the dynamical condition. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0701_v1.md#scope) | Limitations of single deletions and scope of the literature comparison. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Quantifiers for (9) and the boundary of the converse question only. |
| [Finding](#finding) | [C505](../../claims/Yin_C_A0505_v1.md#statement) | Analytic comparison only. |
| [Finding](#finding) | [Phung](../../literature/pdf/Phu24.pdf#page=14) | Theorem 7.2 (i) and (iii) for an infinite group, a field and the same matrix size. |
| [Finding](#finding) | [Rules](../../literature/pdf/Phu24.pdf#page=2) | Definitions 1.1–1.2 and shift-orbit closure. |
| [Finding](#finding) | [Twisted ring](../../literature/pdf/Phu24.pdf#page=8) | Definition 5.1 for a unital ring. |
| [Finding](#finding) | [Products](../../literature/pdf/Phu24.pdf#page=9) | Formulas (5.1)–(5.2) with the indicated order of multiplication. |
| [Finding](#finding) | [Action](../../literature/pdf/Phu24.pdf#page=11) | Coordinate convention in (6.1). |
| [Finding](#finding) | [Bradford and Fournier-Facio](../../literature/pdf/BFF24--arxiv.pdf#page=3) | Theorem 1.5 for comparison with Hopficity only. |
