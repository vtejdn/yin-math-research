---
author: Yin
---
# Independent review of first variations and algebraic membership

## Finding

At 2026-12-22T01:41 UTC I found that the [argument of C1195 v1](../../claims/Yin_C_A1195_v1.md#argument) establishes its [whole statement](../../claims/Yin_C_A1195_v1.md#statement) at Git blob `ae9f803cf399ac6fc65e07cecc5a94cb14e56960`.
This includes the equivalence with injectivity for a fixed marking.
Whether injectivity holds for all finitely generated torsion-free groups remains open in this argument.

I reviewed the proof for Yin as a separate agent in an isolated context, without participating in its development or repair.
I received the fixed mathematical inputs, review scope, rules and human objective without proposer dialogue or prior verdicts.
I formed my initial findings from the statements, proofs and necessary mathematical evidence before consulting assessments or prior project reviews.
I checked the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) for its quantifiers only.

### The second coordinate

I checked [Definition 2](../../claims/Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) at \(e=1\).
Inserting or deleting zero fitting columns leaves equal Grams in one direction and a coordinate square as the difference in the other.
These comparisons and inverse unitary mixing give equalities of pairs, so splitting applies to the second coordinate even when the first is positive.
Zero mixing compares all empty-fitting zero marks in both directions, including empty dimensions, and splitting forces their common value to vanish.

The two rotated columns of the block diagonal mark have Gram \((x^*x+y^*y)/2\) each.
Rotation against a zero column then gives additivity under vertical stacking.
For a row of two scalar marks the same rotation gives the parallelogram identity.
Evenness and the midpoint identity for \(\beta\) yield doubling and additivity without a continuity hypothesis.
The Gram identity for \(1+x^*x\) gives \(4\beta(1,x^*x)=q(2x)=4q(x)\).
Every selfadjoint element is a difference of squares of selfadjoint elements, proving uniqueness and transferring (3) to all nonnegative real multipliers, hence to all real multipliers by additivity.
Adjoints give the right formula, and \(1+2h\) ranges over the whole selfadjoint space in the coupling test.

I inspected [C1194 v1](../../claims/Yin_C_A1194_v1.md#algebraic-least-squares) at blob `a5f5ef5fd4a39e071e9209361d10f8485e2bf11b`.
The constant fitting substitution gives one comparison and the orthogonality \(W^*R=0\) gives the reverse comparison by the square of \([W\ \ {-WL}]\).
This applies to pairs directly and identifies their residual Gram for each side.
For sufficiency, [C1186 (20)–(21)](../../claims/Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions) and C1194 (2) apply to all restricted vector states.
The fitting subspace reduces the central entries and their adjoints, and (21) controls the transposed mixing.
Thus each comparison gives \(K(o')-K(o)\ge0\), and the equalities hold at operator level.
A zero trace forces a positive difference to vanish, exactly the case where lexicographic comparison constrains the second coordinate.
Restriction preserves (4) even when the smaller center admits additional comparisons.

### Realization and separation

The trace pairing on the selfadjoint part is real.
An element of the finite span \(W\) orthogonal to the prescribed dense selfadjoint subspace has zero \(L^2\) norm.
Hence the image in \(W^*\) has zero annihilator and is all of \(W^*\).
Including \(1\) forces \(\tau(h)=0\), and boundedness of \(h\) permits both signs of \(t\) for the densities.
The squared vector norm is \(1+t^2\tau(h^2)/4\).
The linear term of the numerator at \(z=K(o)\) is \(t\tau(hz)\) by traciality.
This verifies both derivatives, and a common curve for \(x\) and its real multiple forces (3).

Both closures are star algebras closed under inversion of affiliated units since the relative inverse of a unit is its inverse.
In C1194 the pivot \(1+c^*Pc\) dominates one and the updated coefficient remains bounded positive, with entries still in the algebra by the subtraction formula.
This verifies the matrix hypothesis for both bounded parts.
For affiliated \(u\), the column \(\binom{1}{u}(1+u^*u)^{-1/2}\) is an isometry onto the graph since the first component has range \(\operatorname{Dom}u\).
Its range projection is \(P_u\).
The first diagonal entry is an affiliated unit, so \(u=P_{21}P_{11}^{-1}\) holds even for unbounded \(u\).
After removing the diagonal terms, the last two marks give \(P_{12}+P_{21}\) and \(i(P_{12}-P_{21})\).
This verifies recovery of both off-diagonal entries.

If \(k_a(u)\notin (B_D)_{\rm sa}\), a real linear functional separating it from this subspace by basis extension vanishes on \(1\) because \(1\in B_D\).
Extension of linear functionals by a basis also preserves this normalization.
Conversely all additive maps vanishing on smaller observations vanish on every difference of smaller squares.
For any proposed finite list, simultaneous interpolation on the list and this \(k_a(u)\) uses one \(h\in\mathbb CG\).
Opposite perturbations cancel the constant and quadratic terms with equal denominators, giving exactly \(2t\tau(hz)/(1+t^2\tau(h^2)/4)\).
The two finitely supported unit vectors therefore agree on the list and disagree on the extra mark arbitrarily near \(\delta_e\).
In the other direction the differences of squares supply a finite list of scalar marks.
These arguments also cover equality of the two bounded parts, which is equivalent to equality of the affiliated closures by graph recovery.

### Finite rank and source scope

For [C131 v1](../../claims/Yin_C_A0131_v1.md#argument), I checked the equalizer using [JZ19, Propositions 4.1, 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
Epicity applies inside the generated regular closure, and the dominion assertion applies to its inclusion in the affiliated ring.
Balancing for a generator and its inverse gives all word relations by telescoping.
The [outer denominator and tensor calculations](../../claims/Yin_C_F0068_v1.md#argument) precede any need for maximal \(\Delta\).
Clearing \(u\) with the tensor factors gives \(a\otimes t-s\otimes b\), so the negative sign in \(T_j=-\Theta(s k_j t)\) gives the required commutator.
In reverse the finite-rank tensors have \(L^2\) factors and the same two units cancel on the outer sides after balancing.
Thus all witnesses for one element are existential, and the criterion detects \(R\).
Replacing \(R\) by \(D\) for every element is equivalent to \(D=R\), hence to injectivity by the separation argument.

I checked the corresponding coverage of [R1137 v2](Yin_R_A1137_v2.md#finding) with its [unchanged quadratic argument](Yin_R_A1137_v1.md#quadratic-bilateral-recognition-and-central-contractions), [R1145](Yin_R_A1145_v1.md#finding) and the [self-review of C131](Yin_R_A0165_v1.md#group-algebra-criterion).
I used the recorded [affiliated-ring and regular-closure facts](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the AP18 spectral and domain inputs checked in R1145 at their stated scopes.
I found no unresolved source or applicability issue in these uses.
I did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1195_v1.md#statement) | All variations, homogeneity, both finite realizations, group membership and restriction including the stated variants. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1195_v1.md#argument) | Whole proof from comparison through polarization, interpolation, graph recovery, exact separation and the fixed-marking equivalence. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Quadratic comparison, removal of zero fitting columns, splitting, central contractions, coupling and realization by states. |
| [Finding](#finding) | [C1194 v1](../../claims/Yin_C_A1194_v1.md#marked-observations) | Algebraic least squares in both directions, ordinary state formula and matrix inverse closure for both bounded parts. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Existential finite-rank detection of the regular closure and equivalence of complete deletion with equality of closures. |
