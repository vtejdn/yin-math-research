---
author: Yin
---
# Independent review of evaluation on additional right cosets

## Finding

At 2026-12-31T22:04 UTC an isolated agent outside proof development checked the full statement and argument of C2826 v1.
The initial inputs were the A0006 v2 contract for scope, the statements of C2822 v1 and C2823 v1 as given, and the mathematical text of C2826 v1.
The agent saw no prior assessment, review or development discussion.
All three conclusions follow under the stated assumptions.

For the coefficient map, a relation expressing a nonzero scalar by terms on cosets missing the identity would have empty overlap for that scalar in C2822(1).
The empty cover forces it to be zero.
Normalization of \(F\) makes the space to be killed a right \(F\)-space, so a right linear functional with the required restriction exists.
Replacing \(u_g\) by \(c u_g\) for \(c\in F^\times\) puts \(c^{-1}\) on the right inside \(\alpha\), where it cancels the factor \(c\) outside.
For a unit \(v\) of label \(h\), choosing \(u_gv\) at \(gh\) gives \(f(xv)_{gh}=f(x)_g v\), including the twist.
If \(g\notin Ht\), the coset \(Htg^{-1}\) misses the identity, which gives the support bound on right cosets.
Conjugating \(D_H\) by \(u_t\) gives \(D_{tHt^{-1}}\), so the bound holds for every left cover as well.
The trivial subgroup gives recovery on finite sums.

With amenability in its Følner form, the two input spaces together have right \(F\)-dimension \(2|T|\), strictly larger than the dimension available to the difference of the products.
The embedding in \(D\) ensures that a nonzero kernel pair gives a nonzero multiple.
For descent to a subgroup, left multiplication by either element of its ring preserves each right coset component, so one nonzero component of a common multiple suffices.
For \(bv=cw\ne0\) the identity \(b^{-1}c=vw^{-1}\) has the required order.
Common right multiples also test equality by clearing both denominators on the right, which remains valid after mapping them to units.
Thus the fraction and extension assertions hold, and agreement on generators persists under inversion on each common division subring.

For a finite relation defining the prescribed map, each nonempty part of the union with fixed coset membership lies in \(Kt\), where \(K\) is the intersection of the subgroups participating in that part and \(t\) belongs to it.
The part can be an arbitrary subset of \(Kt\) because restrictions are allowed in the full function space.
For a contributing term with subgroup \(J\) and unit \(v\), the restriction \(\zeta u_t\) has \(\zeta\in E(K)\) and \(u_t v^{-1}\in R_J\).
Its projected value is \(P_K(\zeta)u_t\) by compatibility, or by right linearity alone if \(K=J\).
The restricted coefficients sum to zero after translation by \(u_t^{-1}\), and there are only finitely many parts.
Multiplying the translating unit on the right proves module linearity on the prescribed sum.

The localization step needs injectivity only for the inclusion after tensoring.
If \(bq\ne0\), then \(a b^{-1}=a q(bq)^{-1}\), giving the directed system of free left modules used in the proof.
Any tensor relation involves finitely many coefficients and holds at a common stage, where freeness preserves the inclusion.
The map on the smaller tensor product sends \(a\otimes d\) to \(P_H(a)d\) using the prescribed values, so extension over a right vector space complement recovers those values on precomposition.
Torsion in the function module causes no difficulty.
For \(d b=a\in R_H\) with \(b\ne0\), right linearity gives \(P_H(f(d))b=a\), which proves recovery without assuming global injectivity of \(f\).

The same finite partition proves consistency of both maps on \(E_*\), since the extensions agree on \(D_K\) for each part.
Any two presentations in \(M\) fit in one finite family closed under intersections.
Recovery and evaluation there prove well-definedness and right linearity in part 1.
For \(z\in M\cap Y\), a piece on \(Kt\subseteq H_i g_i\) projects to \(d u_t\) with \(d\in D_K\).
Here \(d u_t u_{g_i}^{-1}\in D_{H_i}\), so evaluation in this summand agrees with \(P'\) on the piece.
The projected pieces sum to \(P f(z)=z\), proving agreement on the intersection.
The well-definedness alternative of C2823 applies to each finite presentation under the additional degree and calculation assumptions.
Its two-subgroup assertion supplies the initial evaluation for the stated special case.

Outside the overlap cosets and the chosen cover of \(f(z)\), at most one \(f(x_i)\) can contribute, and its coefficient must vanish.
One family therefore suffices for all \(f(x_i)\) and for recovery of all \(a_i\) and \(z\).
Right cancellation of \(b_i\) in \(D\) gives membership in \(M\) before any unit assumption on \(\varphi(b_i)\).
That assumption permits solving the evaluated equations on the right and summing them.
In the example, intersecting two left cosets through \(t\) gives \(t(J_i\cap J_j)\), a right coset of the conjugate subgroup, whose crossed product is isomorphic by conjugation.
These checks include empty overlaps and zero numerators.
Part 3 establishes the stated equality without asserting a unit test for nonzero sums.

The review checked the two supplied statements at their uses and treated the historical links as background.
It does not audit the proofs of those inputs, external attribution or completion of either determinant question in the contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2826_v1.md#statement) | All hypotheses and conclusions, including the two-subgroup case and the example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2826_v1.md#argument) | Entire proof, including twisted coefficients, compatible projections, extension and both cover arguments. |
| [Finding](#finding) | [C2822 statement](../../claims/Yin_C_A2822_v1.md#statement) | Given cover definitions and scalar overlap implication. |
| [Finding](#finding) | [C2823 statement](../../claims/Yin_C_A2823_v1.md#statement) | Given unit criterion and two-subgroup evaluation under the specified hypotheses. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
