---
author: Yin
---

# Exact finite observations of a faithful reduced trace

## Finding

At 2026-12-20T01:47 UTC a separate agent for Yin independently checked the full statement and argument of [C835 v1](../../claims/Yin_C_A0835_v1.md#decision-initial) registered at 2026-12-20T01:43 UTC.
The reviewer had no part in proof development and received the claim, its mathematical inputs, the applicable requirements and the Task scope, without proposer dialogue or prior findings on this claim.
After checking the finite integration argument, the reviewer also checked the added Bayer and Teichmann attribution against the supplied source.
The argument establishes all four simultaneous assertions and the adaptive conclusion for the specified observations.

### Reduced traces and spectral values

In [C834](../../claims/Yin_C_A0834_v1.md#group-and-trace) the squares of \(a,b,ab\) generate \(T\), and every nonidentity coset in \(H/T\) has a half-integral displacement along its fixed axis.
Thus \(G\) is torsion-free and \(K=F\times T\) is normal of index four.
The coset representation has zero diagonal off \(K\) and the four conjugate entries on \(K\).
Fourier transformation gives the reduced norm as the essential supremum for Haar measure, equal to the supremum by continuity.
The four diagonal traces averaged against Haar recover the group trace, with the external matrix trace still summed.
The Haar weight \(1-\delta>0\) ensures faithfulness and the difference of the two states has norm at most \(2\delta\).
The commuting right action is cyclic on the trace vector, hence the normal GNS trace is faithful.

Restriction of the faithful normal field trace identifies the generated algebra in its tracial representation.
Bounded spectral projections and their products are evaluated fiberwise, and separate monotone truncations handle both signs of a logarithm.
For a fixed group-ring matrix \(P\), the inverse of \(P^*P+\varepsilon^2 I\) has norm at most \(\varepsilon^{-2}\), allowing differentiation under the trace locally at positive scale.
For an admissible rational expression the bounded Schur system gives the graph on the domain of the pivot inverse applied to the input block.
Closing the coordinate image gives the affiliated graph, whose projection is the range support of the coordinate map times the system kernel projection.
The border ranks test every nested pivot after adjoining the finitely many coefficients to \(E\), which preserves countability.

### Uniform and countable tests

The [free rank calculation](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) permits an affine border with triangular invertible pivot and Laurent coefficients on the outputs.
A maximal rank \(b>0\) yields an invertible square submatrix over the free field by elimination.
The homogeneous substitution criterion includes a variable at the constant slot, and its matrix value can be made invertible by perturbation and normalized on the right.
For each dimension the nonvanishing coefficient condition is open in the Zariski topology.
The union is quasi-compact in the Noetherian coefficient space, and repeating diagonal blocks gives a common dimension \(d_b\).
The fixed substitution at a maximizer gives a nonzero determinant with each exponent bounded by \(bd_b\) times the coefficient bound.
Its nonvanishing forces rank \(b\) by the inner-rank bound.
Zero rank needs no substitution.
Subtracting the fixed pivot size and dividing by four recovers the regular rank since a nonzero Laurent polynomial vanishes on a Haar-null set.
The bounded border sizes and offsets therefore give a single \(D\), including the offsets through length \(4k\).

For \(N>2D\), distinct bounded pairs \((j,l)\) give distinct \(x\)-powers.
Each nonzero coefficient in \(s\) vanishes only finitely often on the circle.
This works for every surface and each bounded-complexity matrix separately, with no intersection over uncountably many sets of full surface measure.
Once \(N,M\) are fixed, rotation in \(y\) preserves product Haar measure, so Fubini gives a common conull set of \(y\)'s for all matrices over the enlarged countable field.

Including all sign transforms leaves finitely many forbidden \(N\)'s for the planes with \(B=0\).
For \(j=-Nl\) and \(l\ne0\) the remaining planes give \(|l_2|<M|l|\), excluding frequency zero since \(f\) starts at frequency one and negative powers are complex conjugates of positive powers.
The other nonconstant characters integrate to zero by a nonzero power of \(x\) or \(s\).
Conjugation preserves nontrivial free components, giving the asserted product subgroup laws.
Without a plane restriction, cancellation of the \(x\)-power leaves a nonconstant rational function of \(s\), with a zero or pole at \(-a\) when \(l\ne0\), hence finite level sets.
Diffuseness of \(g^4\) thus excludes atoms of \(g\).
For a short word its first positive power in \(K\) has length at most \(4k\) and is Haar by free regularity or the bounded character calculation.
All other powers outside \(K\) have zero trace.

### Integration, kernel and scope

The conditional averages of the integrable coordinates are integrable by Fubini.
A supporting hyperplane in the affine span at the mean forces concentration on that hyperplane, decreasing affine dimension.
In the relative interior a full-dimensional simplex in the affine span retains the mean under small vertex perturbations into the actual convex hull.
This proves finite representability on the required conull set, including the constant or empty vector case.
Discarding the exceptional sets for the finite sides of divergent integrals prevents opposite infinities, while the positive Haar weight preserves the divergent sides.

The nonzero Laurent factors remain nonzero under each sign transform.
Their product is invariant under the four transforms and vanishes on every chosen surface.
Its coset kernel has normalized trace one on those surfaces and zero almost everywhere for Haar measure.
Thus the mixture has nullity \(\delta\) and rank \(1-\delta\), separating its two constituent ranks.
The fields in a finite accepting transcript generate a countable field, and the lattice and integral lists and complexity bound remain finite.
The alternative therefore reproduces every answer in order.
The full edge trace would force regularity by [C834](../../claims/Yin_C_A0834_v1.md#a-reduced-norm-test), since the reduced norm restricts to that of \(F\).
The alternative rank is nonextreme.
This review covers the specified model for the observations and does not establish completion of [A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria) or [A0004](../../tasks/Yin_T_A0004_v2.md#contract).

### Source checks

The recorded source interfaces suffice.
The normal free subgroup and virtually abelian quotient meet [Lin93, Theorem 1.3](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems), giving the regular division rank.
For the positive free generators, [MSY23, corrected Proposition 6.3](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign), [Theorem 3.1](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [Theorem 5.6](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) identify analytic, inner and free-field ranks.
[GGOW20, Theorem 1.4](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) applies to the complex homogeneous coefficient tuple.
These inputs were checked through the cited source audits at their uses.
[Bayer and Teichmann, BT06, author version, Corollary 2 and Remark 2, p. 3](../../literature/pdf/BT06--author.pdf#page=3) give the probability formula by adjoining the constant coordinate on the chosen conull set.
This last citation identifies a result proved locally.
The review did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C835 statement](../../claims/Yin_C_A0835_v1.md#statement) | All simultaneous trace, rank and scalar tests, the prescribed kernel and the adaptive assertion. |
| [Finding](#finding) | [C835 argument](../../claims/Yin_C_A0835_v1.md#argument) | Entire proof including the spectral examples, parameter choices, integrals, signed divergences and separating element. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Group, coset representation, regular division rank and reduced characterization with full edge trace. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Complexity, free ranks, bounded affine borders and dehomogenization. |
| [Finding](#finding) | [GGOW20](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | Existence of finite nonsingular substitutions with the extra homogeneous variable. |
