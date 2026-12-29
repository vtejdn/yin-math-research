---
author: Yin
---

# Independent review of the uniform rank gap for cyclic differences

## Finding

At 2026-12-29T09:07 UTC I found the full statement of [C2293](../../claims/Yin_C_A2293_v1.md#statement) proved at its stated scope.
I reviewed the proposal through its initial decision of 2026-12-29T09:03 UTC, Git blob `a3ec419e48a9bb9bdad101f347def6ba79587475`.
I worked as an isolated agent outside proof development, with the fixed proposal and the inputs below, without proposer discussions, defenses or prior reviews.

For the linearization, triangular elimination in the affiliated algebra contributes exactly \(a\) to rank.
With the summed trace the limit in (4) consequently exceeds \(a\) at each unit coefficient vector whenever the columns are independent.
A finite subcover of that sphere and the largest of the corresponding exponents give a common strict margin, which persists locally since each moment uses finitely many word answers.
Homogeneity removes the normalization, and compression to one entry cannot increase matrix rank.

Signed common powers give Laurent numerators even for negative exponents.
At the fixed point, partial fractions at coincident poles use their total multiplicity.
Separation in C2251 kills the highest coefficients separately on every coset and then all lower coefficients, leaving no nonzero proper numerator.
The denominator has invertible constant and leading coefficients, so translations act invertibly on each principal fiber and all finite expansion identities persist under the indicated word equalities.
C2251 (3) applies directly to these order bounds for nonamenable \(L\).

For amenable noncyclic \(L\), the nonzero class of \(Z\) would force a character and a nonprincipal cocycle by invertibility of the differences.
Only finitely many orbits occur on the generators.
Lifting primitives through the ordinary submodule and the invariant fiber flag therefore reduces nonprincipality to a line on one orbit.
C2259 excludes trivial stabilizers and also the finite commensurator index case, since the cyclic commensurator there is malnormal and its grouped fibers are allowed.

In the infinite index case infinitely many finite \(a\)-orbits avoid the support of \(u(a^{-1})\), giving periodic points of the affine map in (9).
This rules out a nontrivial translation.
For finite affine order \(m\), the exceptional edges lift to finitely many edges modulo \(\langle a^m\rangle\).
Constancy outside a finite set there would imply constancy outside finitely many \(D\)-cosets and hence the indicated primitive.
For a multiplier of infinite order, all periodic points coincide, giving an infinite fixed-point level modulo \(D\) with finite boundary by (9).
Its complement is infinite by the same primitive argument.
In both cases the cyclic subgroup retains large commensurator.
One-endedness and torsion-freeness exclude a splitting over a finite subgroup, so Theorem 8.3 of SS03 applies with Hirsch length one.
The edge group is torsion-free virtually cyclic and infinite.
The height argument in C2289 covers both a fixed end and a preserved line, including reflections, and gives (8).

For (10), each original component is infinite and every finite component after cutting meets a cut endpoint.
Enlargement isolates its vertices without cutting any remaining infinite component.
Invertible transport and finite support force vanishing on those infinite components.
The second cut absorbs the ordinary terms from every principal lift, so the same reasoning after subtraction proves the full preimage assertion.
Thus \(\ker R\cap W=\Delta H\) at the chosen point.
Nearby, the formal determinant and the moment bound on the complementary columns suffice even if coset identifications change.

In (8) the recorded relations give a locally cyclic normal subgroup with cyclic quotient.
An infinite quotient gives local indicability by restriction to finitely generated subgroups, and a finite quotient makes the kernel finitely generated and hence cyclic.
In the latter case torsion-freeness gives cyclicity of \(L\) itself.
Each translate span has codimension strictly less than \(|S|/r\), so their intersection contains a nonzero \(D\).
The auxiliary linear combination equal to one and the distinctness tests certify nonvanishing in the actual group ring.
C513 with complex coefficients gives invertibility on \(L\), hence on all right cosets, justifying rank preservation in (12).

The finite witnesses require only symbolic identities, word answers and strict polynomial bounds on compact sets.
Subdivision eventually certifies the strict bounds because boxes surviving the sphere or circle tests approach the corresponding compact sets as the mesh shrinks.
Compactness excludes each impossible finite word pattern by finitely many enumerated constraints.
This gives a terminating cover search without deciding the group cases.
Only the word conditions select systems.
The cover gives necessity and a positive rational gap on the torus, while the expansion identities and invertibility give sufficiency for every nonzero complex specialization.

I checked the cited project results at the indicated interfaces and the hypotheses against the accepted 2003 source record for SS03.
I found no missing substantive source input at this scope.
I did not re-audit the original external proofs, implement the search or assess completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2293_v1.md#statement) | All admissible markings, unit phases and complex coefficients, uniform strict rank gap, computable tests, nonzero specialization and matrix scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2293_v1.md#argument) | Whole proof from the moment bound through both local constructions and the effective cover. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Affiliated invertibility for nonzero complex group-ring elements of locally indicable subgroups. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Separation at the highest pole order and closure for nonamenable generating groups. |
| [Finding](#finding) | [C2259](../../claims/Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Ends, virtual cyclicity, cocycle vanishing for the relevant fibers and the affine potential identities. |
| [Finding](#finding) | [C2289](../../claims/Yin_C_A2289_v1.md#decision-reviewed-disjoint-directions) | Integer height and increasing union of cyclic subgroups from the cyclic splitting. |
| [Finding](#finding) | [SS03 U001](../literature/SS03/Yin_U001.md#ss03-u001) | Ends of the pair and the splitting theorem for a cyclic subgroup with large commensurator. |
