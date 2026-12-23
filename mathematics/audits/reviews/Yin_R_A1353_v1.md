---
author: Yin
---
# Neighboring lamp variables and the width-four rank obstruction

## Finding

At 2026-12-23T10:43 UTC I completed an initial independent mathematical review for Yin of [C1395 v1 through its initial decision](../../claims/Yin_C_A1395_v1.md#decision-initial), dated 2026-12-23T10:38 UTC.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed proposal and scope without development discussion, author defenses or prior findings on this proposal.
I read the statement, argument and invoked mathematical inputs, then consulted the existing reviews of those inputs at the cited interfaces.

### Mathematical validity

The proof establishes the full statement, including both orientations, the strict bounds, the prescribed support in the four-neighbor case and the variant permitting four-cycles.
The exclusion of four neighbors uses injectivity of nonzero scalar convolutions on the acting group.
Integral matrix ranks there imply this injectivity because a nonzero scalar has positive rank at most one.
The argument gives necessary conditions and leaves the general case of three or more inverse pairs open.

Appending \(C\) to \(T\) gives the same rank as appending it to \(A\), by a bounded invertible row operation.
The difference from the original rank is the dimension lost from the kernel, hence the rank of the restricted observation by polar decomposition.
The adjoint gives the other difference, and both are positive by faithfulness and the nonzero observations.
The width-four hypothesis and failure of (1) give planes on both sides.
Conjugation in the definition of \(p_i\) makes the summands in (3) exactly the scalar products obtained by subtracting the operators.
With just one change, the original plane lies in the annihilator of the new \(V'_i\) and the dimensions force equality of the original and new planes.
The rational finite projections give a finite list of essential variables, with disagreement almost surely under replacement of any essential variable.
The empty list would permit singleton parts.

When both endpoints change, the pairing at the first is nonzero by exact annihilation and separate surjectivity of the observations.
Equation (3) forces the reverse dependence and identifies the two pulled-back forms up to nonzero scale.
On each side their representing vectors lie in the intersection of distinct planes.
This forces rank one and identifies the entire line, including on the conjugated adjoint side.
Torsion-freeness makes all inverse pairs distinct in their two entries.

Along a direction \(s\) the two consecutive lines span each plane and any finite string is independent.
Thus another direction \(t\) outside that inverse pair cannot be a power of \(s\).
The four lines from the two planes at \(i,ti\) contain a dependent subset with a fixed minimal pattern \(F\) under right translation.
For a right order, \(\max(Fi)=(\max F)i\) gives distinct eliminations, all but \(o(|E_l|)\) of the positions in a left Følner set.
The resulting dimension bound is uniform in the fiber.
The sum of the squared norms of the observations on these lines has expectation proportional to \(|E_l|\) with a positive constant, contradicting the Hilbert–Schmidt estimate.
A reduced triangle would force a power relation.
A reduced square with two letters of each type gives equal squares after inversions, a square of a two-letter word, commutation or inversion by conjugation.
Equal squares give \(s(s^{-1}t)s^{-1}=t^{-1}s\).
In the inversion case a common power of the generators is fixed and inverted, hence trivial, giving the asserted unique normal forms.
Right multiplication preserves lexicographic order in the displayed coordinates and left multiplication translates or reflects the sides of each box with bounded displacement of its center.
These and the abelian cases supply the excluded order and Følner sets.

For the half-rank estimate the relation on the two endpoint images is unique up to scale because \(2+2-3=1\).
Its components are nonzero by surjectivity onto each image.
Two consecutive scalar values determine the observation because their representing lines are independent.
Rescaling their rational representatives to norm one and normalizing the relation in the other direction preserve the zero pattern, so \(Q\) has bounded coefficients and fixed support almost surely.
The column at \(h\) is supported among \(h,sh,t^{-1}h,t^{-1}sh\).
On \(H\) the first two terms give either one nonzero shift or a recurrence with kernel dimension at most one.
A uniform finite kernel bound on an infinite cyclic orbit forces zero expected diagonal by covariance.
For the polar isometry of the restricted columns, right translation by \(h^{-1}\) turns the entry at row \(r\), column \(h\) into the entry at \(rh^{-1},e\) in law.
Summing the expected squared moduli over \(r=e,t^{-1}\) and \(h\in H\) gives one, the squared norm of the identity column.
The compressed range projection dominates \(E\), so its expected diagonal sum \(2\operatorname{rk}_W Q\) is at least one.

At equality the positive difference of the compressed projection and \(E\) has zero expected diagonal throughout \(Y\), hence vanishes almost surely.
The projection identity then makes \(Y\) and every right translate reducing.
Equal membership in all translates means \(Y^{-1}g=Y^{-1}h\), equivalently \(gh^{-1}\in L\).
For a fixed nonzero row \(r\) of the identity column, restricting to \(Lr\) keeps the translated entries from that coset and identifies their shifts with elements of \(r^{-1}Lr\).
This gives a nonempty finite support also for the adjoint, with almost surely nonzero extreme coefficients.
The recurrence argument on that cyclic group, or the single nonzero entry for the trivial group, gives dense range in the entire row space \(\ell^2(Lr)\).
Its inclusion in the projected range contradicts expected diagonal \(1/2\).
This proves the strict upper bounds on both sides without a condition on cycles in the full graph.

For (6), fixing the two distinct phases at \(i\) leaves the pairing at \(j\) on fixed planes as \(u,u'\) vary.
After factoring it, each pulled-back functional descends through the observation at \(i\) because the opposite functional is nonzero.
The first descent uses only \(u\) and the frozen data, and the other only \(u'\) and those data.
In rational frames, a generic pivot recovers the separated factors from a column and a row, so the resulting factors use just the indicated local data.
Resampling the two endpoints gives \(\gamma_{ij}(x)\gamma'_{ij}(y)=-1\), forcing constancy in the endpoint variables conditional on the exterior.
A further change outside both neighbor sets has zero pairing there, giving the same independence from each remaining remote variable.
Finite dependence permits discarding them all.

Without triangles the two exterior lists at an edge are disjoint, and the exterior lists at the neighbors of \(i\) avoid the whole changed star.
The negative reciprocal in the adjoint ratio cancels the subtraction sign to give precisely the coefficient in (7).
When only \(i,j,k\) change, the two-term identity follows directly from (3) and (6), avoiding specialization of a conull identity to coincident entries.
Disjoint exterior lists allow each term to be varied separately.
If they overlap, deterministic incidence makes the corner distinction hold on the same side almost surely, so the two tensor factors on that side are independent at the appropriate configuration.
The coefficients are then unique even with shared outside variables.
Multiplying the ratios along successive replacements removes the outside list from the general ratio, by Fubini with independent initial and final lists.
Fixing generic references gives the stated factorization, and taking reciprocals on reversed edges is consistent since no translation reverses an edge.
The two normalizations give exactly the symmetry and antisymmetry of (4) and the pairing (5).

Taking the two spans in succession in (5) gives annihilation for the nondegenerate pairing on a space of dimension \(4+2d\).
Single-coordinate changes give all \(d\) basis directions under \(h-Zf\), and each kernel contains the two-dimensional tuple space.
Thus both spans have dimension \(d+2\) and the kernels are exactly those tuples.
The inverse-pair coordinates determine the plane vector, so projection onto \((f,h)\) loses no dimension.
This gives (9), and the isomorphism onto each inverse pair makes every complementary minor nonzero almost surely and hence generically.
For \(d=2\) the projection is onto as well.
The two endpoint contributions on each edge are nonzero and depend only on its phases.
Independence of three consecutive lines permits the central value to be prescribed with both adjacent values zero.
This realizes the tuple line in the joint image, and (4) gives compatibility of the direct sums.
These equal-size edges form a locally finite translation-invariant family, so the overlap formula gives (1).

In (10) the incoming value is read by \(\lambda_s\) and the diagonal phase at \(si\) is given by \(\lambda_{s^{-1}}u\lambda_s\).
The cutoff costs at most \(4\Pr(E_l)\) in trace dimension and tends to zero.
On the restricted kernel all deleted tuples already vanish, and the bounded outgoing map has the same kernel as \(C\) by (4).
Normality and faithfulness give the asserted lower bound and also fiberwise density of the increasing union.
Applying the construction anew to the adjoint gives symmetric outgoing values there and the same graph.
Passing from \(P\) to \(P^*P\) preserves its kernel both before and after specialization.
The constant field comparison then puts the specialized nullity at least as high as the original nullity, hence at least \(\alpha\).
Equality with \(\alpha\) would give (1) by adding the two ranks and subtracting the integer \(d/2\).
This proves strictness at every circle point, also for the adjoint with \(\beta\).

A nonzero maximal minor of the scalar pencil permits a circle point of full row rank at which every column is nonzero, since deleting a different pair tests every column.
A nonzero component and its shift are independent on infinite cyclic orbits, so a solution requires at least two active components.
The scalar kernel has dimension two and projects onto the two coordinates of any active pair, since a proper image would give a scalar dependence of that component and its shift.
Consequently the expressions for the second pair hold on the entire specialized kernel and projection to \(a_s\) is injective there.
Polar decomposition transfers the lower bound to the kernel of (11).
Its four possible support points are distinct and the nonzero \(a_t\) forces a nonzero coefficient.
The cover by at most two left cosets gives the strict upper bound \(1/2\) on nullity.
Thus scalar injectivity forces all maximal minors to vanish identically.
For four neighbors both prescribed components are active, so the larger of the two bounds can be used with the specified ordered support.

Finally, an identically singular two-row pencil would have rank-one \(R,S\) with independent image lines and proportional row factors, since \([R\ S]\) has rank two.
All four row entries in (12) are nonzero by the complementary minors.
The cutoff images exhaust the finite-dimensional observations on almost every fiber, giving exactly the plane of (12) for the new square operator.
Each coordinate is nonzero on some plane vector, so resampling its phase changes this plane.
Sending the \(h\)-coordinate at \(i\) to the second row at \(hi\) with weight \(u_{h^{-1}}\) uses the common edge value and puts the phase at the correct opposite endpoint.
Squareness gives positive adjoint nullity.
The first row has dense range by the absence of shift eigenvectors, so \(q\) cannot vanish on that whole kernel.
Covariance and deterministic dimensions make every \(q(i)\) a nonzero functional almost surely.
The shared \(q(si)\) excludes dimension zero for \(G_i\), and dimension one would propagate equality along the powers of \(s^2\), contradicting weak decay.
Orthogonality bounds the dimension by two.
The two-position argument now forces adjacent intersection, while independence of consecutive lines forces zero intersection at distance two, contradicting the same \(q(si)\).
This use of the plane argument requires no rank-transfer assumption on \(P_0\).

### Source completeness

I found the five stated inputs sufficient.
I checked C1376, C1379, C1383, C19 and C468 against [R1332](Yin_R_A1332_v1.md#finding), [R1335](Yin_R_A1335_v1.md#finding), [R1339](Yin_R_A1339_v1.md#finding), [R50](Yin_R_A0050_v1.md#whole-argument-finding) and [R409](Yin_R_A0409_v1.md#lamp-comparison), respectively.
The original and auxiliary pencils and their adjoints meet the finite-observation hypotheses, including the individual \(q\)-coordinates.
The orthogonality calculation applies at arbitrary width.
The plane independence argument uses deterministic incidences, covariance, weak decay and torsion-freeness once dimension two is known.
C19 supplies cyclicity for the left stabilizer and the strict rank estimate for the constant scalar, with the variable-coefficient compression proved in the submission.
C468 applies to a square group-ring matrix on the regular transitive orbit and every invariant constant field.
This review covers the submitted proof and its interfaces, without a new audit of the underlying external sources, a priority search or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1395_v1.md#statement) | All hypotheses and conclusions, including both orientations, strict inequalities, prescribed scalar support, matrix test and four-cycle variant. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1395_v1.md#argument) | Entire proof from (3) through (12), including local normalization, variable-coefficient rank, the cutoff and the auxiliary adjoint. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates, trace, right translation and rational finite joint projections for the original and auxiliary kernels and their adjoints. |
| [Finding](#finding) | [C1379](../../claims/Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Orthogonality at arbitrary width, singleton reduction and weak decay of repeated lines. |
| [Finding](#finding) | [C1383](../../claims/Yin_C_A1383_v1.md#decision-reviewed-overlapping-sets) | Plane geometry, deterministic incidences, overlap formula for the edge lines and cutoff for unbounded projections. |
| [Finding](#finding) | [C19](../../claims/Yin_C_A0019_v1.md#decision-cyclic-cosets) | Coset compression argument, cyclic stabilizer of the two left cosets and strict rank bound for (11). |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Specialization of the Gram matrix of (10) to an arbitrary constant circle field and the direction of the nullity inequality. |
