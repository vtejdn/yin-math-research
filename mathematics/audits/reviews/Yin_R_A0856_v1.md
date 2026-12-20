---
author: Yin
---

# Commuting fields and the actual quotient in an affiliated algebra

## Finding

At 2026-12-20T08:00 UTC I found the full statement of [C899](../../claims/Yin_C_A0899_v1.md#statement) supported by its argument, with the distinction about inner inverses below.
I reviewed the working revision registered at 2026-12-20T07:57 UTC for Yin as a separate agent who took no part in proof development.
This was an isolated initial review of the statement, argument, indicated inputs and applicable rules, with the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no proposer discussion, defense or earlier review of this claim.
The conclusion concerns extensions of an actual division subring and gives no existence criterion for that starting ring or completion verdict for the Task.

### The embedding

I checked the polynomial test directly in C898 while its initial decision was open, without relying on any subsequent review.
For a monic irreducible \(f\) over the current division ring \(E\), put \(V=E[s]/E[s]f\) and \(H=\operatorname{End}_{E[s]}(V)^{\mathrm{op}}\).
The remainder algorithm gives a simple left module of finite left \(E\)-dimension.
A right \(H\)-independent tuple generates \(V^l\), since a proper generated submodule would give a simple quotient and hence a nonzero coordinate endomorphism relation on the tuple.
If \(P\) is the evaluated kernel projection, applying the left polynomial combinations to a vanishing output in C898 recovers each input separately, since left multiples of \(f\) kill \(PU\).
The resulting injection \((PU)^l\to U\) gives \(l\tau(P)\leq 1\) by polar supports on affiliated columns.

For positive kernel trace this makes \(\dim_H V\) finite.
Applying the tuple assertion to a basis gives a surjection onto a simple matrix ring, necessarily with nonzero kernel since \(E[s]\) has the proper nonzero ideal \((s)\).
A least degree monic kernel element commutes with the constants by cancellation of the leading term.
It belongs to \(E[s]f\) by acting on the unit class, so a nonzero central polynomial would kill \(PU\).
This is impossible for a transcendental member of the commuting field.
Factorization by degree and finite tracial polar decomposition thus give actual units for every nonzero polynomial.
The exact trace ratio and the atom test of C898 are unnecessary here.

At each step a central fraction has a nonzero two-sided ideal of right denominators.
Its least degree monic denominator and the associated numerator commute with the coefficients, giving precisely the rational function field as center.
The next variable commutes with all preceding inverses and remains transcendental over this center.
The degree count in C778 uses left dimensions for \(up-vq\) and right dimensions for \(pu-qv\).
It gives common multiples on both sides, so the fractions of the multivariable polynomial domain form the smallest division subring containing it inside the iterated embedding.
This also covers the empty basis.
No estimate on the number of translates or on ranks in a larger closure enters this argument.

### Finite stages and ranks

For each tensor ring in (1), shortening by commutators after normalizing one coefficient forces every coefficient of a shortest nonzero ideal element into the center of the division factor.
Independence of the field factors is essential here and gives the center calculation as well.
Both multiplication maps are unital and hence injective by simplicity.
The algebraic field extension is finite by finite generation.
Nonzero right translates of a minimal left ideal are simple isomorphic left modules, each disjoint from the previous sum unless contained in it.
Their sum is a nonzero two-sided ideal.
Consequently the finite left dimension over \(D(t)\) is \(h\) times that of one copy, and taking the opposite of the endomorphism ring gives the asserted matrix algebra.

The field factors commute with both kinds of denominators.
For \(ay=0\) one clears \(y\) on the right, and for \(za=0\) one clears \(z\) on the left.
The denominators are units in the matrix algebra, so nonzero witnesses stay nonzero.
Thus its units on the original ring coincide with regular elements, and the two fraction descriptions give the classical quotient.
A singular element retains a nonzero annihilator in \(U\), while every necessary denominator is already invertible there.
This proves the actual division closure assertion independently of the chosen basis.

The matrix units split the right module into isomorphic summands of dimension \(1/h\).
Rectangular elimination over \(L\) preserves the image dimension and counts these summands.
For \(pU=eU\), the relations \(pe=e\) and \(ep=p\) give \(pa=a\) and \(ape=a\) for \(a\in eUe\).
Thus multiplication by \(p\) on the right defines the claimed ring isomorphism and preserves the actual column images in both directions, entrywise for matrices.
An operator in \(pUp\) has both supports under \(p\), so its restriction and extension by zero identify the affiliated projection corner.
Dividing by \(\tau(p)>0\) gives the corner normalization and dividing again by \(n\) gives the block divisor \(nh\).
No adjoint preservation of the idempotent corner map is needed.

### The union

Composita give directedness and actual inversion gives nesting.
Every finite expression lies in one stage, which supplies simplicity for ideals meeting it and an inner inverse \(y\) with \(xyx=x\) for each element \(x\) there.
This is the meaning needed for regularity in the phrase “relative inverse” before assuming adjoint stability.
Elimination alone would not ensure an inverse on orthogonal supports in a stage lacking that stability.
Centrality restricts to the containing stage, and all of \(K\) commutes with every stage.
Occurrence of \(1/h\) at each larger stage gives divisibility, and primitive idempotents realize the generators of the asserted rank group.

Under the star hypotheses adjoints preserve the union even if they exchange stages.
For \(xyx=x\), the idempotent \(b=I-yx\) generates the entire right kernel in \(U\).
In C783 the positive sum \(T=b^*b+(I-b)^*(I-b)\) has zero kernel since \(b\) and \(I-b\) have no common kernel.
Thus \(bT^{-1}b^*\) is available and is the kernel projection since it is selfadjoint, fixes \(b\) and has image in \(bU\).
Adding this projection to \(x^*x\) and using actual inversion gives the inverse on supports after multiplication by \(x^*\).
Conversely regularity forces the ambient inverse of every ambient unit in any competing unital regular subring.
This proves minimality.

### Source scope

I checked the recorded JL20 comparison for arXiv:2012.15844v1, Propositions 4.2 and 5.9, and the JZ19 conventions for regularity and inverses.
The comparison supplies no proof step here.
After forming my mathematical findings I checked the Hun74 source note linked from the updated C898.
The simple module over the action quotient matches Theorem IX.1.12 and its remark, with the opposite endomorphism ring acting on the right.
Finite left dimension makes the simple ring in C899 left Artinian as required in Theorem IX.1.14.
Both classical steps are proved locally.
I relied on the recorded source inspections for attribution and did not re-audit the originals.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0899_v1.md#statement) | All hypotheses and conclusions, including (1)–(3), rectangular ranks, corners, blocks and the star hypothesis. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0899_v1.md#argument) | Whole proof, from successive actual fraction embeddings to minimality of the star-regular closure. |
| [Finding](#finding) | [C898 test](../../claims/Yin_C_A0898_v1.md#one-variable) | From central polynomial units to the embedded fraction division ring. |
| [Finding](#finding) | [C898 proof](../../claims/Yin_C_A0898_v1.md#argument) | Independent inspection of the generation, kernel bound, central annihilator and passage to units needed for that test. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Affiliated right columns, polar supports and image dimensions. |
| [Finding](#finding) | [C783 fractions](../../claims/Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Two-sided degree count used by C898. |
| [Finding](#finding) | [C778](../../claims/Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Common multiples, minimal tensor length and normalized ranks only. |
| [Finding](#finding) | [C783 projections](../../claims/Yin_C_A0783_v1.md#translates-on-a-central-part) | Kernel idempotent formula and passage to inverses on supports. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular and star-regular closure conventions, Propositions 3.2 and 3.4. |
| [Finding](#finding) | [JL20](../literature/JL20/readme.md#yin) | Recorded uniqueness and polynomial restriction results for comparison. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#density-and-simple-artinian-rings) | Printed pp. 420–422, Theorems IX.1.12 and IX.1.14, for classical attribution. |
