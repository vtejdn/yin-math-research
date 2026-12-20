---
author: Yin
---

# Independent review of the first-order test for maximal scalar rank extensions

## Finding

At 2026-12-20T22:25 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1047_v1.md#statement) and [argument](../../claims/Yin_C_A1047_v1.md#argument) of C1047 v1 [registered at 2026-12-20T22:21 UTC](../../claims/Yin_C_A1047_v1.md#decision-initial).
I worked in a separate Codex context with no role in proof development.
I received the fixed claim, the applicable rules and human scope, with access to the named mathematical inputs and [Task A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I checked the argument and its dependencies before comparing the findings on the earlier claims, including [R1005](Yin_R_A1005_v1.md#finding) after reading C1046 with an open decision.
I then checked the additional source locator for nilpotent operators.
I received no development discussion, author defense or prior verdict on C1047.

**Mathematical conclusion.**
Both increasing limits, the assertion about the differences and the full maximality criterion hold as stated.
I found no unresolved mathematical step.
The choice of derivation uses only the fields and, when requested, one \(x\) outside \(K\).
This review concerns a scalar extension result and makes no Task completion assessment.

### Constants of the chosen derivation

The dual number algebra structure reduces to the inclusion of the smaller field.
Formal smoothness therefore lifts the identity, and the coefficient of the square-zero variable extends the original derivation by the product rule.
For an algebraic element, the nonzero derivative of its minimal polynomial in the polynomial variable gives uniqueness.
For a constant, differentiating just the coefficients gives a polynomial of strictly smaller degree vanishing there, so all coefficients are constants.
Conversely every element algebraic over the constants is killed by separability.

If \(L=K\), the zero derivation works and all the operations are identities.
Every extension in that case is maximal by [C1028](../../claims/Yin_C_A1028_v1.md#maximal-extensions).
Otherwise \(x\notin K\) is transcendental over \(K\) by transitivity of algebraicity.
For an infinite basis, removing \(x\) leaves an infinite set that can be partitioned into countably infinite sets.
In each rational function the successor of a last used variable is independent of every variable present and occurs only through the corresponding partial derivative.
Vanishing removes that variable by coprimality in one variable and characteristic zero.
After finitely many removals only \(K(x)\) remains, with constants \(K\).

For a finite basis the two divisibilities follow from coprimality in \(K(x)[y_1,\ldots,y_d]\).
The total degree bound puts the common multiplier in \(K(x)\), also when both derivatives vanish.
The logarithmic derivative of a nonzero rational function is zero or has negative degree at infinity.
Differences of the exponent weights for distinct multi-indices are nonzero polynomials in characteristic zero.
Thus even across numerator and denominator only one exponent occurs, leaving a constant in \(K(x)\), hence in \(K\).
The algebraic extension adds no constants inside \(L\) by relative algebraic closedness.

### Taylor expansion and rank limits

The factorials give a unital \(K\)-algebra map by Leibniz's rule.
For \(X=\sum_i A_i z_i\) with finitely many matrices \(A_i\) over \(R\), its Taylor coefficients lie in the finite \(L\)-span of the entries of these matrices.
Thus [C1046](../../claims/Yin_C_A1046_v1.md#statement) applies with coefficient algebra \(R_L\) and ground field \(L\), including its identification on \(R_L\otimes_L L((t))\).
Truncated multiplication gives the stated lower triangular blocks in the power basis.
Each coordinate of \(J_n\) is a fixed matrix evaluation divided by \(n\), giving continuity, affinity and order preservation.
There are \(n\) diagonal copies on \(R_K\), which also verifies normalization.

In C1046 the last output with earlier outputs zero has dimension \(a_n-a_{n-1}\) by [projection additivity](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules).
Prepending a zero input gives inclusion at the next order on every module.
Hence the increments increase from \(\rho(X)\), and their averages increase to the same limit, bounded by the smaller matrix size.
This includes empty sizes.
A discrete additive subgroup containing \(1\) is \(D^{-1}\mathbb Z\) for some positive integer \(D\), so the bounded increments stabilize for each matrix separately.

On Taylor images both coefficientwise differentiation and differentiation in \(t\) send \(\alpha(z)\) to \(\alpha(\partial z)\).
Subtracting their actions on a shortest relation differentiates only its scalar coefficients, killing the coefficient normalized to one.
Minimality forces all scalar coefficients into \(K\), contradicting independence at \(t=0\).
Equivalently the multiplication map from \(L\otimes_K\alpha(L)\) is injective, so independence also holds with the two factors exchanged.

### Specialization and the two field towers

In characteristic zero the separably algebraic part in C1028 is \(K\).
The greatest extension with the given restriction to \(R_K\) is the unique maximal extension above \(\rho\) with base restriction \(\rho|_R\).
For \(L\) algebraically closed, \(K\) is algebraically closed as every root over it in \(L\) is algebraic over \(k\).
Automorphisms over \(K\) preserve the fiber and its greatest rank.
Their fixed field is \(K\) by translation of a transcendence basis element and extension to an algebraic closure.
By [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) these scalar sublevels are closed for arbitrary normalized ranks.
Uniqueness of the reduced echelon bases of the vanishing spaces descends the equations to \(K\), giving the lower bound in (3).
For the opposite bound, a polynomial over \(L\) nonzero at \(z\) has a \(K\)-component \(p\) nonzero there in a basis of its coefficient span.
A [residue map](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) from \(K[z,1/p(z)]\) to \(K\) preserves the relations and this nonvanishing.
Independence of the basis over \(K\) preserves the original nonvanishing.
Thus the sublevel at the supremum contains \(z\).

For a relation over \(L\) at \(\alpha(z)\), the same expansion and disjointness force every \(K\)-component to vanish at \(z\).
The \(K\)-points in (3) therefore belong to the \(L\)-points of the scalar locus of \(\alpha(z)\) over \(L\).
Consequently [C1046, (1)](../../claims/Yin_C_A1046_v1.md#descent-by-a-change-of-variable) gives the lower bound (3) for the limit.
The pullback fixes the rank on \(R_K\), so greatestness supplies the matching upper bound.

Over \(\Omega\) the constants are exactly \(K'\) by both directions of the algebraic calculation.
For finite \(P/K\) in \(K'\), every monic factor over \(L\) of the minimal polynomial of a primitive element has coefficients in \(K'\cap L=K\).
Thus the same power basis works over \(L\) in \(LP\).
For each matrix over \(R_P\) the two restriction matrices coincide over \(R_K\) and the divisors are equal since \([LP:L]=[P:K]\).
Composition through \(LP\) on the \(L\) side and \(P\) on the \(K\) side gives (4) on all finite tests.
Writing \(r=\rho|_{R_K}\), the closed-field limit is
\[
 N_{\Omega/K'}(N_{K'/K}(r))=N_{\Omega/K}(r)=N_{\Omega/L}(N_{L/K}(r)).
\]
Every original truncation still has its original rank, and the right side restricts to \(M\rho\).
This comparison uses no assumption that \(\rho\) itself is natural.

### Iteration of one first-order operation

Triangularity gives domination for every \(k\)-derivation and the diagonal repetition on \(R\) preserves the base rank.
Hence maximality implies the test for all such derivations, which includes the chosen one.
Iterating the chosen substitution differentiates only the coefficients of earlier square-free monomials.
The coefficient for a subset of size \(j\) is \(\partial^j X\), since the \(j!\) orders of its variables cancel the Taylor factorial.

On the \(2^l\)-dimensional scalar algebra let \(s\) act by multiplication by \(u\).
The module over \(L[s]\) is killed by \(s^{l+1}\) and \(s^l\) acts nontrivially on the unit because \(l!\ne0\).
The module is finite over this principal ideal domain, and each summand is killed by \(s^{l+1}\), excluding a free summand.
The nonzero cyclic summands are therefore \(L[s]/(s^b)\) with \(1\le b\le l+1\), including \(b=l+1\).
Their power bases give precisely \(B_b(X)\), using invertible scalar changes on the input and output separately for a rectangular matrix.
With \(m_b\) summands of length \(b\), the weights \(b m_b/2^l\) sum to one.
Every summand rank \(J_b\rho(X)\) dominates \(\rho(X)\).
Equality in (2) on all matrices gives equality at every iteration, forcing equality for \(b=l+1\) by its positive weight.
The first limit now gives maximality.

For general \(\rho\) the iterates increase and are bounded at each matrix.
The rank axioms are closed under pointwise limits and evaluation at \(B_2(X)\) commutes with the limit.
The limit is consequently fixed by \(J\), hence maximal, and equals \(M\rho\) by uniqueness above \(\rho\).
The [complex characterization](../../claims/Yin_C_A1028_v1.md#the-case-of-complex-scalars) uses the same fixed field after exchanging tensor factors and requires no topological continuity of the derivation.

### Source coverage

I checked [Umemura, Definition 2.2 and Lemma 3.28](../literature/Ume11/readme.md#yin), printed pp. 266 and 278, for the one-variable Taylor normalization and linear disjointness with ambient constants \(L\).
These supply attribution for the direct calculation.
I checked [Jiang and Li, arXiv v2, Propositions 9.1 and 9.2](../../literature/pdf/JL21--arxiv-v2.pdf#page=32), pp. 32–35, for unrestricted towers and the finite restriction formula using right multiplication of rows in both calculations.
I checked The26b, [Lemma 158.8 and Proposition 158.9](../../literature/pdf/The26b--algebra-20261002.pdf#page=434), [Fields §§9.12 and 9.19](../literature/The26b/readme.md#yin-on-finite-field-extensions) and [Lemma 126.9](../../literature/pdf/The26b--more-algebra-20261002.pdf#page=387) for smoothness, separability, primitive elements and the module decomposition over the principal ideal domain \(L[s]\).
I accept these inputs at the stated uses, with no outstanding source issue.
I compared the dependent arguments with [R981](Yin_R_A0981_v1.md#polynomial-sublevels), [R987](Yin_R_A0987_v1.md#finding) and [R1005](Yin_R_A1005_v1.md#finding) at their fixed scopes.
I did not re-audit the underlying bivariant dimension theory, the homological proofs of formal smoothness or the differential Galois theory.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1047_v1.md#statement) | Any characteristic-zero extension, a single derivation with \(\partial x=1\) when prescribed, all normalized ranks, both limits, differences, stabilization, the three equivalent conditions and complex invariance. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1047_v1.md#argument) | Whole proof including both basis constructions, Taylor disjointness, specialization, both towers, all rectangular tests, nilpotent block weights and the fixed point limit. |
| [Finding](#finding) | [C1046](../../claims/Yin_C_A1046_v1.md#statement) | Truncation on the tensor subring, increasing averages and differences and their common limit, including discrete stabilization. |
| [Finding](#finding) | [C1046 comparison](../../claims/Yin_C_A1046_v1.md#descent-by-a-change-of-variable) | Inequality (1) with ground field \(L\) algebraically closed and the finite tuple specialization. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#statement) | Greatest rank at fixed algebraic restriction, uniqueness above the starting rank and complex invariance. |
| [Finding](#finding) | [C1028 descent](../../claims/Yin_C_A1028_v1.md#invariance-and-order) | Scalar locus formula over algebraically closed fields. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) | Closedness for arbitrary normalized Sylvester ranks on unital algebras. |
| [Finding](#finding) | [JL21 towers](../literature/JL21/Yin_U002.md#jl21-u002) | Composition and restriction of natural extensions over arbitrary intermediate fields. |
| [Finding](#finding) | [JL21 finite restriction](../literature/JL21/readme.md#comparison-for-field-extensions) | Same multiplication matrices and equal degree divisors in (4). |
| [Finding](#finding) | [The26b lifting](../literature/The26b/readme.md#yin-on-regular-parameters) | Formal smoothness in characteristic zero for the dual number lift. |
| [Finding](#finding) | [The26b finite extensions](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Separability and primitive elements for \(P/K\). |
| [Finding](#finding) | [The26b nilpotent operators](../literature/The26b/readme.md#yin-on-nilpotent-operators) | Cyclic summands with annihilators dividing \(s^{l+1}\) over the given field. |
| [Finding](#finding) | [Ume11](../literature/Ume11/readme.md#yin) | Factorial normalization and linear disjointness over the common constants. |
