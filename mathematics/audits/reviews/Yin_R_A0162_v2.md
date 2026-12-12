---
author: Yin
---

# Independent review of exact recovery in one free product

## One free product

At 2026-12-12T19:42 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A0124_v2.md#statement) and [argument](../../claims/Yin_C_A0124_v2.md#argument) of the [candidate dated 2026-12-12T19:40](../../claims/Yin_C_A0124_v2.md#decision-one-free-product).
I was the separate reviewing agent and took no part in development or repair.
I received the fixed worktree candidate, the assignment and the research objective without drafts, development discussion, defenses or a prior verdict on this candidate.
I reconstructed the argument and formed my initial findings from the claim and its mathematical inputs before consulting the earlier reviews of those inputs.
The proof establishes the simultaneous intersection, both choices of supplementary group, the Gram and graph formulas, the four equivalent conditions and the countable regular extension with the stated transfer criterion.

### The two support computations

I use the [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) at the scope of its [independent review](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
On each right coset the restricted left regular representation is a copy of the subgroup representation.
This preserves the trace at the identity, spectral supports, actual inverses and relative inverses, including in matrices.
It gives inclusion of both closures into their respective larger closures without a descent assumption.

With the unnormalized matrix trace the block kernel in (2) has dimension \(r+(c-r)=c\).
After \(i<c\) rows the matrix formed by stacking them below \(T\) is bounded over the factor containing the first \(i\) letters and has nullity \(c-i\).
The [free cyclic row formula](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) applies with the full \(n+b\) columns and a new infinite cyclic generator, including the last step from one to zero.
Its full row rank on each nonzero scalar support follows from the distinct powers in a nonzero Laurent polynomial.
The final stacked matrix has zero kernel, so its Gram matrix \(B\) has full support and an affiliated inverse.
Each initial column block is injective as well.
Its Gram matrix is the corresponding leading principal block of \(B\), so successive Schur complements give scalar units by block elimination.
This checks [Gram elimination](../../claims/Yin_C_A0132_v1.md#argument) even when the scalar division closure has zero divisors.

For \(P=\pi_{\ker T}\), the kernel of \(VP\) is exactly the complement of \(P\) by stacked injectivity.
The final projection of \(VP\) has the same trace as \(P\), namely \(c\), the trace of the whole target.
Faithfulness and the [relative inverse identities](../literature/JZ19/Yin_U001.md#regular-closure-definitions) give \(VP(VP)^{[-1]}=I_c\) and \((VP)^{[-1]}VP=P\).
Thus \(k=(VP)^{[-1]}Va\) belongs to the kernel of \(T\) and \(Vk=Va\).
For \(z=Ta\) one gets \(B(a-k)=T^*z\), so \(TB^{-1}T^*\) fixes \(z\).
It kills \(\ker_U T^*\), and these two modules decompose the target by the left support of \(T\).
This proves (3) without assuming a closed Hilbert space range.
If \(c=0\) the kernel is zero and the argument uses no row.
Integral \(r\) permits omission of the auxiliary block, including for \(X=0\).
For rectangular \(X\) the first block is the range projection of \(X\).
To obtain its kernel projection by subtraction one applies (2) to \(X^*\), whose nullity is \(r+m-n\).
The row count in that application is \(c+m-n\) and the auxiliary nullity is still \(c-r\).

### Arbitrary affiliated elements and the simultaneous choice

In the [finite graph construction](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems), the equations \(y=x^*w\) and \(x^*(xy-v)=0\) force \(y\) into the initial support of \(x\) and \(xy=xx^{[-1]}v\).
Their unique output is \(x^{[-1]}v\), and its membership in \(x^*U\) supplies a lift.
These identities hold also at \(x=0\) and over every ambient affiliated algebra used here.
Induction over the finite expression therefore gives existence and output uniqueness for each input in the enlarged module.
For a general graph system, uniqueness also follows by applying its output row to the kernel projection of \(L\), which is unchanged under subgroup inclusion.
The lift for input one places the stacked right side of (4) in the image of \(T\), with zero auxiliary coordinates.
By (3) the stated column solves the system, so its extracted entry equals the original \(u\), without a boundedness restriction.

I reused the [independent range finding](Yin_R_A0201_v2.md#all-real-nullities) for the unchanged dichotomy, countability and row argument.
For fixed finite supports and sizes, [closed rank sublevels](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) and Noetherianity exclude a strictly decreasing sequence of realized ranks.
Disjoint intervals to successors count all nonmaximal ranks, and the supports, sizes and groups in the family are countable in number.
This counts the needed nullities even for arbitrary complex coefficients.
If no positive complement occurs, including for the empty family, \(\mathbb Z\) suffices.
Otherwise a single noninteger rank persists in the finitely generated subgroup of its finite support.
That subgroup is torsion-free and is amenable when the family is amenable.
Hence the second alternative of the [range theorem](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) holds in the relevant class.
Its simultaneous construction uses disjoint progressions \(2^i(2l+1)\) for the countable list and permits positive integral matrices of varying sizes in one group.
This provides every complementary nullity, including irrational ones, without choosing a group separately for each \(u\).
Any group realizing a nonintegral nullity is nontrivial.

For nontrivial \(G\), the interior of a nonidentity syllable of the second factor in (5) has form \(g h' g^{-1}\) with \(h'\ne1\).
For index \(j\ge2\) it is a nonzero power of \(g\).
Distinct adjacent indices leave a nonzero power of \(h\) between these interiors.
An intervening original \(G\)-syllable also survives, since the neighboring exterior powers of \(h\) are nontrivial.
This proves the required free product inside \(G*H\) and allows every finite row count.
For trivial \(G\) the intersection is already \(\mathbb C\).
In the opposite direction the [independently reviewed descent theorem](Yin_R_A0172_v2.md#whole-finding) applies to the graph with two vertices and one trivial edge.
The edge support automatically lies over \(\mathbb C\), so it gives \(R_{G*H'}\cap U_G=R_G\) even for countable \(H'\) with torsion.
Every inverse of a unit is its relative inverse, giving (6) and thus (1).

### Two generators and sources

In the first list, collecting consecutive powers at equal indices yields intervening powers of \(a\) with nonzero exponents between nonzero powers of \(b\).
The second list maps upon killing \(H\) to the same free basis pattern with \(a,b\) interchanged.
Thus the indicated correspondence is an isomorphism of subgroups, and the HNN normal form embeds the whole base.
In its Bass–Serre tree a finite cyclic subgroup preserves the finite subtree spanned by one orbit.
Successive removal of the leaves gives an invariant vertex or an invariant edge.
In the edge case the action has no inversions, so both endpoints are fixed.
The subgroup therefore lies in a conjugate of the torsion-free base.
The relation for index zero yields \(a=t^{-1}bt\), and the others give \(h_i=t^{-1}a^{-i}ba^it\,b^{-i}a^{-1}b^i\).
Thus \(b,t\) generate the extension.
The induced free product embedding preserves all the previously obtained actual inverses, while (6) still bounds the intersection.
The amenable choice precedes this replacement and carries no simultaneous two-generator requirement.

I checked the source coverage separately and found it sufficient for these uses.
I reused the source inspections of DW13 arXiv v3 for [normal forms and vertex injections](Yin_R_A0304_v3.md#review-arrangement-and-inputs) on pp. 20–25 and the [tree action](Yin_R_A0304_v4.md#review-arrangement-and-inspected-inputs) on pp. 25–27, also used in [the general-prime review](Yin_R_A0304_v5.md#general-prime-finding).
These general group facts require no compatible analytic ambient map.
For Higman and the Neumanns I relied on the [candidate's recorded inspection](../../claims/Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) of the 1949 article, Theorem IV, p. 251, solely for the historical attribution.
I did not obtain a new copy or use its statement to infer the basis formulas or preservation of torsion-freeness.
For the two-row input the recorded [BBL21 trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) uses \(X_j-b_j\) in the kernel.
Here the common base is a finite-dimensional scalar matrix algebra, so full support after adjoining the complementary projection gives the required bounded inverse.
I accepted the established external inputs at their cited statements and checked applications without a new full audit of their proofs.
The [earlier cyclic result](Yin_R_A0162_v1.md#whole-finding) concerns its own finite depths and rank approximation.
The present argument imposes no effective bound on the new group's relations.

### The original test and passage to the union

I checked [the unrestricted equation](../../tasks/Yin_T_A0003_v3.md#contract) against [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) and the independent [finite-rank check](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The original C131 review was a self-review.
By [JZ19, Propositions 6.1 and 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization), \(R_G\) gives the equalizer in \(U_G\otimes_{\mathbb CG} U_G\).
The forward implication follows by epicity and the reverse by applying pairs of maps agreeing on \(R_G\), whose dominion is \(R_G\).
Balancing telescopes over the finite marking, with inverses obtained by a minus sign and an inverse on both adjacent legs.
Clearing the outer legs, including \(u\), gives \(a\otimes t-s\otimes b\).
The identification \(v\otimes w\mapsto(\xi\mapsto v\tau(w\xi))\) converts the generator differences into right multiplication commutators.
Negating the tuple gives the required sign.
Conversely the finite-rank tensors in two \(L^2\) factors balance to zero on the commutator side, and cancellation of the outer units restores the equality for that same \(u\).
For each \(u\), including unbounded \(u\), existence of some such fractions and tuple is therefore equivalent to \(u\in R_G\).

Thus deletion for all \(u\) is \(D_G=R_G\).
It forces condition 2 by (6) and subgroup inclusion.
Restriction gives condition 3, which supplies condition 4 by the two-generator choice.
Condition 4 uses the equality with \(D_G\) for a group already satisfying (1), so it forces \(D_G=R_G\).
For fixed \(u\) and every \(H\) satisfying (1), membership in the larger division closure tests membership in \(R_G\).

At each stage \(H_j\) and all \(G*H_j\) form a countable family of countable torsion-free groups by free product normal form.
Associativity of the free product gives (7) for all entries of the family with the same \(K_j\).
Every relative inverse expression in the union involves finitely many group elements, so it lies at a single stage with unchanged evaluation.
The next stage contains its value in the division closure, proving equality of the two closures in both unions.
For \(H_\infty\), (7) at \(j=0\) gives the inclusion of \(R_G\) in \(D_{G*H_\infty}\) and (6) bounds the intersection in the other direction.
Conversely a regular division closure equals the regular closure by its inherited proper involution and adjoint stability.
The same finite-expression argument extends universal deletion from finitely generated to countable torsion-free groups.
For the reverse transfer it suffices to descend regularity from \(G*H_\infty\) to \(G\), even if the transfer hypothesis also requires regularity for \(H_\infty\).
This construction supplies a countable overgroup without a finite-generation conclusion for it.
It leaves open universal deletion, [integrality](../../tasks/Yin_T_A0001_v1.md#contract) and [absence of group-ring zero divisors](../../tasks/Yin_T_A0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [One free product](#one-free-product) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [One free product](#one-free-product) | [Statement](../../claims/Yin_C_A0124_v2.md#statement) | All group and element quantifiers, simultaneous recovery, choices, matrix formula, equivalent tests and regular overgroup. |
| [One free product](#one-free-product) | [Argument](../../claims/Yin_C_A0124_v2.md#argument) | Whole argument (1)–(7), including the graph lift, free embeddings, both alternatives, directed unions, transfer criterion and limits. |
| [One free product](#one-free-product) | [Subgroup supports](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite homogeneous graph systems and free-factor descent with trivial edge and arbitrary countable factors. |
| [One free product](#one-free-product) | [Nullity range](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Fixed-group countability, simultaneous integral realization in each applicable class and successive free cyclic rows. |
| [One free product](#one-free-product) | [Gram elimination](../../claims/Yin_C_A0132_v1.md#argument) | Scalar pivots and inverse entries in the actual division closure. |
| [One free product](#one-free-product) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, supports and inverse operations on the original subgroup. |
| [One free product](#one-free-product) | [HNN normal form](../../claims/Yin_C_A0377_v3.md#matching-both-possible-britton-pinches) | Injective edge maps and the embedded base in the one-loop presentation. |
| [One free product](#one-free-product) | [Tree action](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Action without inversions and conjugate vertex stabilizers for the torsion check. |
| [One free product](#one-free-product) | [Finite-rank test](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular-closure membership, existential bounded fractions for the same element and complete deletion. |
| [One free product](#one-free-product) | [Original question](../../tasks/Yin_T_A0003_v3.md#contract) | Witness quantifiers and scope of the equivalences only. |
