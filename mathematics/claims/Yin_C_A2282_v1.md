---
author: Yin
---

# Uniformly few scalar multipliers even with small rank errors and relative inverses

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2222](Yin_C_A2222_v1.md#statement) bounds the set of exact multipliers of a balanced word at fixed Schur systems.
Here the factors can be presented by arbitrary projected equations.
The number of possible multipliers stays bounded even at a fixed positive rank tolerance.
Both bounds are independent of the ambient tracial algebra.
The invariant in the proof is a difference of two finite codimensions on polynomial columns.

## Statement

### A rank gap off a finite set

Use a finite von Neumann algebra with a faithful normal tracial state, its affiliated ring \(R\), and summed trace rank.
Fix systems of the form
\[
  \Gamma_i(z)=\{(x,y)\in R^n\oplus R^n:
                     \exists w,\quad Z_i(z)(x,y,w)^{\mathsf T}=0\}.     \tag{1}
\]
Here the notation means a block column, \(n\ge1\), and the matrices are polynomials with coefficients in \(R\) in \(s\) commuting complex parameters.
Use right modules and the dimension given by rank.
Fix trace-preserving star automorphisms \(\alpha_j\) acting on (1) by changing all operator coefficients, and a word
\[
  W=\alpha_1(\Gamma_{i(1)})^{e_1}\cdots
        \alpha_l(\Gamma_{i(l)})^{e_l},\quad
  e_j\in\{1,-1\},\qquad \sum_{j:\,i(j)=i}e_j=0\quad\text{for every }i .
\]
Use composition of relations from right to left, with inverse meaning reversal.
Write \(d\) for dimension and \(\pi_1,\pi_2\) for the two projections to \(R^n\).
For a multiplier \(\lambda\ne0\) measure the error by
\[
 \begin{split}
   E(z,\lambda)&=\sum_i\sum_{a=1}^2
       \big[d(\Gamma_i)-d(\pi_a\Gamma_i)+n-d(\pi_a\Gamma_i)\big]\\
    &\hspace{12mm}+d\{y-\lambda x:(x,y)\in W\}.                        \tag{2}
 \end{split}
\]
Every summand is nonnegative.
For graphs of units the first sum vanishes and the last term is the rank of the word minus \(\lambda I_n\), meaning the rank of their difference.

There exist an integer \(K\) and a real \(\eta>0\) depending **only** on the system sizes, parameter count, degree bounds and word pattern such that
\[
               \#\{\lambda\ne0:\exists z,\ E(z,\lambda)<\eta\}\le K.   \tag{3}
\]
The coefficients and automorphisms must be held fixed while counting the multipliers.
No effectiveness of \(K,\eta\) is asserted.
One can use matrices over any finite tracial algebra as the underlying algebra with normalized trace there, so all underlying matrix sizes are allowed with these same constants.

This applies to graphs given by fixed forms with arithmetic, blocks, adjoints and **relative inverses**, allowing arbitrary scalar parameters and any fixed tuple of affiliated operators.
In particular, given one fixed expression form for \(B(z)\) and a fixed unit \(H\), there are at most \(K\) multipliers with
\[
               \operatorname{rk}(H B(z)-\lambda B(z) H)<\eta
\]
at invertible values of \(B(z)\).
If \(P Q=e^{-c} Q P\) for units with \(c>0\), the rank distance of \(P^a Q^b\) from all values of any fixed form on any fixed finite tuple stays bounded below by a positive constant for \(\max(|a|,|b|)\) sufficiently large.
Allow also arbitrary nonzero scalar multiples of the powers.
This conclusion requires no discreteness of ranks.

### Group coefficients

For a group \(G\), use the regular trace and automorphisms induced by group automorphisms.
For (1) with coefficients in \(\mathbb QG\), every multiplier counted in (3) is algebraic of degree at most \(K\) over
\[
                    F(G)=R_{\mathbb Q}(G*\mathbb F_2)\cap\mathbb C
\]
as in [C1025](Yin_C_A1025_v1.md#statement).
This includes the bound for forms on fixed group labels with complex scalar slots.
At exact equality, \(E=0\), if \(G\) is torsion-free and \(|\lambda|\ne1\), the integral divergence conclusion [C2222 (3)](Yin_C_A2222_v1.md#balanced-products) follows.
We do not infer divergence from a small positive error or exhibit a torsion-free solution.

## Argument

### Polynomial columns of finite codimension

We first prove finiteness at error zero in a more general setting.
Take a unital von Neumann regular ring \(R\) with faithful normalized Sylvester matrix rank and a central uncountable algebraically closed field \(k\) of characteristic zero.
Use \(k\)-linear rank-preserving automorphisms.
All finite matrix images and kernels over \(R\) are summands.
Indeed any finitely generated right ideal is a summand by adjoining generators successively, splitting off the part in the complement using regularity.
Projecting to the first coordinate and lifting this summand proves by induction that every finitely generated submodule of a finite free module is a summand, with the remaining generators in the other coordinates after subtraction.
This also splits maps onto these images.
Use the rank of an idempotent for dimension.
It is invariant under isomorphism by factoring the two idempotents through one another with mutually inverse maps on their images.
Dimensions add in split sums.
Faithfulness detects zero modules and a full dimensional summand is the whole module.
In particular the dimensions in (2) are differences of ranks of polynomial matrices, by taking a kernel and subtracting the dimension of the kernel of the retained coordinates, as in [C982 (1)–(2)](Yin_C_A0982_v1.md#dimensions-of-projected-equations).

Let \(V=R[t]^q\) be polynomial columns with \(t\) central, \(V_m\) the part of degree below \(m\).
For an arbitrary right \(R\)-submodule \(A\subseteq V\) set
\[
    c(A)=\lim_{m\to\infty}\big(mq-d(A\cap V_m)\big),
\]
where the dimension on arbitrary submodules of a finite free module is the supremum over their finitely generated submodules.
The limit increases weakly, by projecting finite submodules to the newly added coordinates.
For \(A\subseteq B\subseteq V\) with \(c(B)<\infty\),
\[
 c(A)-c(B)=
   \sup_{J\subseteq B\ \mathrm{finitely\ generated}}
                        (d(J)-d(J\cap A)).    \tag{4}
\]
Indeed for any such \(J\subseteq V_m\), add \(J\) to a finitely generated \(I\subseteq A\cap V_m\).
The resulting dimension is \(d(J)+d(I)-d(J\cap I)\) by the kernel of addition.
This is at least \(d(J)+d(I)-d(J\cap A)\).
Take the supremum over \(I\) and then let \(m\) tend to infinity.
Conversely for any \(m\) approximate \(d(B\cap V_m)\) from below by \(d(J)\) with \(J\subseteq B\cap V_m\) and use \(d(J\cap A)\le d(A\cap V_m)\).
In particular (4) is invariant under any isomorphism of pairs of right modules.
Also the intersection of two submodules of finite codimension has finite codimension, by the same dimension identity on finitely generated approximations inside each \(V_m\).

For an isomorphism \(T:A\to B\) between two such finite codimension submodules of \(V\) define
\[
                            v(T)=c(B)-c(A).
\]
It is unchanged by restriction to a submodule of finite codimension, since (4) gives the same increment on each side and also proves that the image still has finite codimension.
It negates on inversion, is unchanged by coefficientwise rank-preserving automorphisms, and adds under composition.
For the last assertion intersect the two middle submodules and restrict both isomorphisms accordingly, using (4) in both directions.
For multiplication by \(t\) the value is \(q\), since the range misses precisely the constant coefficients.

### A one-variable obstruction for projected systems

Consider (1) with polynomial dependence on \(t\) alone, using \(q\) in place of \(n\), and assume both projections of the relation are bijective outside a countable set of \(t\in k\).
Take the polynomial pairs admitting polynomial witnesses in that system.
Each of the two projections is injective on these pairs, since vanishing of one coordinate forces vanishing of the other at all nonexceptional values and polynomial evaluation at sufficiently many points is injective.
They thus give an isomorphism between their two images in \(V\).

Both images have finite codimension.
To see this take a degree bound \(l_0\) on the entries of the system matrix \(Z\), and augment by either selector to get \(Z^+\).
By [C1022 (2)](Yin_C_A1022_v1.md#polynomial-sublevels) the ranks equal their suprema \(p,p^+\) off a countable set.
Indeed each rank sublevel at a fixed positive distance below the supremum is finite.
The selected image has dimension \(p^+-p=q\) there.
For inputs of degree below \(m\), including witnesses, take the maps given by multiplication by \(Z,Z^+\) with outputs of degree below \(m+l_0\).
The first map has rank at most \((m+l_0)p\) by evaluation at \(m+l_0\) distinct nonexceptional points.
The second has rank at least \(mp^+\) by evaluating at \(m\) such points and interpolating the inputs.
These are invertible Vandermonde changes on the respective full spaces of values, as in the section calculation of [C972](Yin_C_A0972_v1.md#a-fixed-coefficient-system).
Thus the selected coordinates of polynomial solutions of degree below \(m\) have dimension at least \(mq-l_0 p\).
This proves the bound for \(c\).
One can first clear scalar rational denominators in each equation, excluding their zeros.

If a balanced product of these relations agrees with multiplication by \(t\) outside a countable set, compose the isomorphisms of polynomial columns just obtained, on their common domain of finite codimension.
At every nonexceptional point the evaluation of this composition agrees with the prescribed product.
Hence it equals multiplication by \(t\) on that domain, by polynomial identity.
Balance and additivity give value zero, whereas multiplication by \(t\) gives \(q>0\).
This is impossible.


### Extracting a varying multiplier

Suppose now that there are infinitely many distinct exact multipliers for one choice of data over \(R,k\).
Select one solution for each of a sequence of distinct values.
By Noetherianity take a minimal closed set \(V_0\) in the affine space of \((z,\lambda)\) containing infinitely many of these points.
It is irreducible, and each proper closed subset contains only finitely many of the remaining points.
The multiplier coordinate is nonconstant.
For each of the finitely many ranks computing (2), its values on this subsequence converge to its supremum on \(V_0\).
Indeed the sublevel at each positive rational distance below the supremum is proper closed by C1022.
Off the union of the resulting countably many proper closed sets and the zero locus of \(\lambda\), all the ranks simultaneously equal their suprema.
Taking the limit in the rank formula gives \(E=0\) there.
By splitting and faithfulness, (1) then gives graphs of isomorphisms and the product equals the indicated scalar.

We detail the reduction to one variable from [C2222](Yin_C_A2222_v1.md#why-the-multiplier-cannot-vary).
Take a countable algebraically closed subfield \(k_0\subseteq k\) supporting defining equations for the variety and all the exceptional sets.
In the fraction field of the \(k_0\)-coordinate ring of \(V_0\), the coordinate \(t=\lambda\) is transcendental over \(k_0\).
Complete it to a transcendence basis \(t,u_1,\ldots,u_h\).
The fraction field is finite of some degree \(D\) over \(k_0(t,u)\).
Represent its coordinates by multiplication matrices of size \(D\) over this last field and send \(u\) to fixed elements of \(k\) algebraically independent over \(k_0\).
For every \(t\in k\) transcendental over the resulting countable field, the matrices simultaneously split by scalar similarity into the \(D\) embeddings extending that substitution.
Indeed the extension is separable in characteristic zero and evaluation at the distinct roots at each simple extension gives a Vandermonde change of basis.
Each embedding gives a point avoiding every exceptional set by injectivity.

Thus in (1) we may replace each scalar coordinate by its multiplication matrix, tensoring the operator coefficients with \(I_D\).
The same scalar similarity splits all equations including the auxiliary variables, and commutes with the automorphisms on coefficients.
The resulting systems have rational dependence on one variable, external size \(q=nD\) and a balanced product equal to \(tI_q\) outside a countable set.
This contradicts the one-variable obstruction.

### Uniform bounds and positive tolerance

If (3) fails for the stated data bounds, choose for each positive integer \(j\) a system with at least \(j\) distinct nonzero multipliers at errors below \(1/j\).
Pass to a subsequence with the same system shapes and word.
Use a nonprincipal ultrafilter on the sequence.
In the product of the affiliated rings quotient by the two-sided ideal of sequences with rank tending to zero along this ultrafilter.
The ultralimit of the matrix ranks gives a faithful normalized Sylvester rank on the quotient.
Indeed the rank difference is bounded in absolute value by the rank of the difference, in turn at most the sum of the entry ranks.
Each entry rank is at most the matrix rank and all the rank axioms pass to limits.
The quotient is regular by taking inner inverses coordinatewise.
The rank-preserving automorphisms descend together with their inverses.

The ultraproduct of the scalar fields embeds centrally since nonzero scalars have rank one.
It contains the constant copy of \(\mathbb C\), has characteristic zero and is algebraically closed by choosing roots coordinatewise for monic polynomials.
The descended automorphisms fix it pointwise.
Form each system by using the coefficient sequences for its finitely many monomials.
For each fixed positive integer \(a\), take the \(a\)-th of the chosen solutions from every sufficiently late system, with arbitrary earlier values.
The rank formulas give zero error in the quotient.
These multipliers are nonzero and pairwise distinct since this holds on every sufficiently late coordinate for each pair.
This contradicts exact finiteness there and proves (3).

### Expressions and group consequences

Use [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for graphs of the indicated expressions, allowing independent scalar slots for conjugates when passing to polynomial systems.
Restricting those slots back to conjugate pairs can only remove multipliers.
Use the word \(H B H^{-1}B^{-1}\) for the commutation test.
For the assertion about powers write \(T=\gamma P^a Q^b\) with \(\gamma\ne0\).
For \(H=P,Q\), respectively, the equality \(HTH^{-1}=\lambda T\) holds with \(\lambda=e^{-cb},e^{ca}\), respectively.
If \(\operatorname{rk}(B-T)=\delta\), the first sum in (2) is at most \(2\delta\) because the nullity and cokernel dimension of \(B\) are each at most \(\delta\).
The word as a relation consists of the pairs \((Bu,HBH^{-1}u)\).
The last term in (2) is thus at most \(2\delta\) by subtraction of the identity for \(T\).
For \(4\delta<\eta\) both multipliers lie in their respective finite sets, bounding both integers.

In the group case every automorphism of \(\mathbb C\) over \(F(G)\) preserves the ranks computing (2) by [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
It suffices to transform the scalar slots, including any independently varying ones for adjoints.
Thus the set in (3) is invariant.
As in C2222 a transcendental value would have infinitely many translates by extending translations of one member of a transcendence basis to the algebraic closure.
All conjugates of an algebraic value occur by the same extension principle, proving the degree bound.

Finally suppose \(G\) torsion-free with exact equality and \(|\lambda|\ne1\).
If any complex group-ring matrix has noninteger rank, use [C1114](Yin_C_A1114_v1.md#statement) directly.
Otherwise the star-regular closure of \(\mathbb CG\) is a division ring.
Indeed each nonzero scalar expression has integer rank by the graph formulas of C837, hence is invertible with inverse its relative inverse.
Eliminate (1) over that division ring.
The dimensions of its relation and projected images are unchanged in the affiliated ring since the same elementary eliminations reduce the system and its augmentations by selectors to identity and zero blocks.
Thus the relation already gives a unit matrix over the division ring.
Its graph extends to the specified one, since its columns give solutions and the output is unique.
Every entry is obtained using sums, products and ordinary inverses from \(\mathbb CG\), by moving adjoints inwards and replacing relative inverses of zero by zero.
Each such calculation has a square internal system with unique internal solution for every input as in [C2222](Yin_C_A2222_v1.md#orders-and-elimination).
For sums run the two systems in parallel and add outputs, for products identify the intermediate output with the next input, and for inversion impose the old output as given while treating the old input as an additional unknown.
Assemble entries in parallel and sum by rows.
This gives a full internal block and the full external transfer makes the whole block full.
Take the finitely many complex coefficients as scalar slots in systems over \(\mathbb QG\).
C2222 now applies with the same word and multiplier, proving the integral tail assertion.

## Current assessment

[Selected decision](#decision-reviewed-projected-multipliers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:22 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform finite sets at positive tolerance, separation of powers, field and integral consequences. |
| argument | [Argument](#argument) | Polynomial columns, varying scalar coordinates and passage to a quotient by vanishing rank. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Rank formulas for projected systems. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels over a central field. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Evaluation and interpolation of sections, detailed here. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Specialization by scalar matrices, system composition and the torsion-free tail for full systems. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Projected graphs including relative inverses and generation of the regular closure. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Field invariance of group ranks. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Integral divergence if integer rank fails. |

### Decision reviewed-projected-multipliers

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:24 |
| status | proved |
| reason | The index of an isomorphism of polynomial submodules is stable under every cofinite restriction. The scalar shift has nonzero index, ruling out variation, and the rank quotient gives both uniform constants. R2250 verifies the projection, specialization and group arguments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform finite sets at positive tolerance, separation of powers, field and integral consequences. |
| argument | [Argument](#argument) | Polynomial columns, varying scalar coordinates and passage to a quotient by vanishing rank. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Rank formulas for projected systems. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels over a central field. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Evaluation and interpolation of sections, detailed here. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Specialization by scalar matrices, system composition and the torsion-free tail for full systems. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Projected graphs including relative inverses and generation of the regular closure. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Field invariance of group ranks. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Integral divergence if integer rank fails. |
| review | [R2250](../audits/reviews/Yin_R_A2250_v1.md#finding) | Independent review of the entire argument including the positive error bound, separation of powers and the exact group implication. |
