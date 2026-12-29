---
author: Yin
---

# Small ranks and divisibility with two arbitrary first directions

## Finding

At 2026-12-29T13:52 UTC I independently checked the full statement and argument of [C2340 v1, initial decision](../../claims/Yin_C_A2340_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development and received the fixed proposal and its indicated inputs without proposer discussion, defenses or prior review conclusions.
The argument passes at its stated scope, including the alternative for amenable first subgroups.

**Simultaneous clearing.**
Right multiplication by a difference of an infinite-order element is injective on finite sums, since an invariant coefficient function with finite support vanishes on each infinite orbit.
This remains true for an ordered product.
The right Følner interior for each product therefore gives the asserted dimension in \(\mathbb Q F\).
Adding codimensions leaves more than \((1-\epsilon)|F|\) independent common multiples.
After clearing the multipliers too, the row adjoints are the images under \(W^*\) of the coordinate vectors at the identity.
The projection onto its closed range has compression trace \(|F|\operatorname{rk}W\) on \(F^{-1}\), which bounds their number from above.
This finite estimate persists with the sites distinct and the identities retained.
Conjugating all directions in each inner fraction together preserves their commutations and infinite orders, so C2333 applies to (8).
One column per entry works for the entire chosen basis, so the ranges of all corresponding linear combinations lie in the same kernel of dimension less than \(\epsilon\).
The empty list uses the identity column.

**Two directions.**
For a signed common power, each \(1-u_i\) divides \(1-w\) in its own Laurent ring, giving the asserted exact clearing.
Otherwise, in the nonamenable case, a sequence of unit pairs contradicting the lower bound would have asymptotically opposite components of norm tending to \(1/\sqrt2\).
Spectral calculus reduces small powers of the differences to small first differences on these bounded vectors.
The normalized first component would then be almost invariant for both generators, excluded by C2251 on the regular coset copies.
Separation, this single lower bound and (2) give precisely the source hypotheses of C2338.
Its word certificate needs no gap at the destination.

**Uniformity.**
The common diagonal right contraction preserves ranks and transfers the lower counts in the required direction by C764.
The triangular equations of C2334 follow the actual order of the factors, with invertible affiliated diagonal and the same bounded graph restrictions.
Successive \(L^2\) approximations in each trace word preserve strict margins even for uncountable \(H\).
Compactness of the perpendicular unit sphere thus gives a common threshold with count greater than \(4e\) on a neighborhood, by the entry comparison.
The empty sphere imposes no test.
Adding the discarded component loses less than \(e\) by intersecting the tested spectral subspace with its kernel, first using bounded spectral intervals to ensure the domain condition.
The entry losses sum to less than \(e\), and scaling restores the distance in (3).
All restrictions in the two-direction case are closed word conditions, and the alternative explicitly assumes closedness and amenability at all centers.
The finite subcover follows in either case.

**Effectivity and arithmetic.**
For trivial \(H\) and \(\eta=1\) the finite linear systems of C2338 yield rational subspaces at the separated nonamenable centers.
In the clearing cases the rational kernel of (8) contains the original entry kernel and coincides with it once the loss is below the positive rank bound on the perpendicular sphere.
Otherwise projection and normalization inside the larger kernel violate that bound.
The finite word derivations, integral column identities and strict moment tests are enumerable.
Strictness ensures success of interval subdivision, and compactness supplies a finite witness to coverage among the enumerable constraints.
The derived length example uses a word law and successive abelian extensions.

For (4), scaling preserves rank, so \((qn,m)\in V\) while the target rank forces \((0,m)\notin V\).
Rational coordinates on the span over \(\mathbb Q\) of the finitely many quotient images suffice even for complex \(V\).
Thus some nonzero row value is divisible by \(q\), and the product of the absolute values of all nonzero row evaluations gives the polynomial bound.
In (5) an integral defining row bounds the distance below by its reciprocal norm, and scaling the residual by \(q\) scales its threshold to \(\rho\).
The geometric expansions put the numerator powers next to the translation, preserving both directions.
Right multiplication by \(P\) mixes entries within each row, and both targets have rank \(\operatorname{rk}P\).
For the deficient square the kernel projection gives \(ZP=P/q\) as required.

I checked the six cited inputs at their uses in this proof.
The review does not cover their full supporting chains, external source completeness or Task completion.
In particular (3) allows positive rank inside the selected subspace away from its center.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2340_v1.md#statement) | All formats, bounds, effective assertions and applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2340_v1.md#argument) | Whole proof from the simultaneous clearing through divisibility. |
| [Finding](#finding) | [C2338](../../claims/Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Transfer at a separated marking and finite rational systems. |
| [Finding](#finding) | [C2334](../../claims/Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Moments, effective abelian certificates, finite covers, arithmetic and modular test. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Transfer of the cleared relations with fixed right coefficients. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Right Følner interiors and near invariance in the regular representation. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Compression trace inequality on a finite set. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Right contraction, matrix trace and spectral comparisons. |
