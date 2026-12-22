---
author: Yin
---

# Independent review of the traversal bound with compatible embeddings

## Finding

At 2026-12-22T18:28 UTC I independently reviewed for Yin the [C1295 v1 proposal](../../claims/Yin_C_A1295_v1.md#decision-initial) registered at 2026-12-22T18:23 UTC.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal and scope without the proposer's discussions, defenses or prior verdicts.
I formed my findings from the statement, argument, necessary dependencies, applicable rules and [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) before consulting the earlier reviews of the dependencies.

**The full argument proves (2) and the stated consequences under the indicated hypotheses.**
The height and its extension are used only on \(P\).
The projections needed in both realizations belong to the common von Neumann algebra of the incidences.
No rank lattice, rationality of the projections over the edges or determinant sign on the graph group is required.
This is a restricted result within A0006, with no Task completion assessment.

### One height and its extension

By C676, \(D(P)\) gives a nonempty compact convex set of heights on all finite coordinate systems over \(R_P\).
The fiber permutation for \(\pi\) preserves the integral tests and relative inverses and multiplies the summed trace by \(m\).
Thus the divided twists preserve that set and commute by coordinate permutations, as in C730 (14).
Their common fixed set is preserved by automorphisms since precomposition permutes the finite actions.
For each fixed \(W\) all values \(h(\theta^{-1}W)\) are bounded by compactness at the coordinate \(W\) of the translated heights.
Inner invariance makes these functions on the quotient.
For \(\eta\in\mathcal T\), evaluation at \(\eta W\) replaces \(\theta\) by \(\eta^{-1}\theta\).
The left invariant mean therefore gives invariance, and the affine equalities and inequalities, including (3), survive averaging.
C731 (1) applies to every such common fixed height, so the scalar exception remains available.

Rank approximation of projections and continuity of finite meets, joins and images hold by [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits).
On a sequence realizing a finite relaxed height, the kernel and image projections converge in rank.
The restricted logarithm is upper semicontinuous by truncation and subtraction of the converging zero mass as in [C712](../../claims/Yin_C_A0712_v1.md#the-determinant-inequality-on-the-closure).
This justifies C731 (4), including finiteness of both heights and of the logarithm.
Direct sums preserve the relaxed height additively by approximation and the reverse inequality for a coordinate projection.
For fixed \(C\), the extended compression \(P_W C P_W+I-P_W\) has uniform positive lower and finite upper bounds.
Rank convergence of projections gives trace square norm convergence, hence continuity of its trace logarithm by polynomial approximation.
Approximating every finite relaxed trial and using \(\bar h\le h\) on original trials gives equality of the two infima.
Equality of the two heights at every original trial is unnecessary.

In C730 (4) the induced metric map on the quotient by \(K=\ker(X|_W)\) applies \(C^{1/2}\) on \(W\ominus K\) and projects off \(C^{1/2}K\).
Its doubled logarithm is \(\ell_W(C)-\ell_K(C)\) by triangularity.
All metric changes are bounded isomorphisms on the indicated supports.
The height inequality for the original restriction is exactly the one just checked on \(E_P\).
For addition with matching metrics the signed diagonal kernel and the two copies of the common range each contribute \(d(W\cap V)\log 2\) in doubled logarithms.
The remaining injective addition has Gram trace equal to its domain dimension, giving a nonpositive logarithm.
This proves submodularity.
Matching block projections remain contractions, giving the lower bound for block infima by successive kernels and images, and direct sums give the reverse bound.

### Location and integration

At differentiability the two difference quotients force all near-minimizing dimensions to the derivative.
The sum of the errors at a join and meet is bounded by the sum of the original errors.
The difference of those two dimensions bounds the rank distance of the projections, so C730 gives a unique rank limit in \(E_P\).
Lower semicontinuity gives attainment.
Automorphisms in \(\mathcal T_A\) preserve the metric and the objective, forcing constant Fourier coefficients on their orbits.
Square summability eliminates the infinite orbits.
For \(\pi\) trivial on \(A\), twisting original trials and repeating them both approach \(m j_C(t)\) on the same amplified metric.
Uniqueness there forces each surviving coefficient \(a_g\) to satisfy \(a_g(\pi(g)-I_m)=0\).
Thus (1) makes subgroup expectation fix the projection entrywise.
The centralizer test suffices because the indicated inner automorphisms already give infinite orbits outside \(A\).
For a trivial incidence C731 supplies an original scalar minimizer, hence the same unique limit.

There are only finitely many blocks in use, so simultaneous differentiability suffices for their direct sum.
For minimizers \(V,W\) at \(t<u\), the join and meet comparison saves at least \((u-t)(d(W)-d(V\cap W))\).
This forces \(W\subseteq V\).
Along right limits the rank distance between nested projections is their trace difference, so normality gives rank convergence as well as strong convergence.
The block algebras are strongly closed, and lower semicontinuity together with the uniformly bounded trial slopes preserves minimality.

Nonnegativity and the metric lower bound give the cutoff.
Absolute continuity of the infimum and the full trial give the first inequality of (4).
For trials below \(W\), intersection with \(S_t\) can only improve the objective by comparison with the join.
Summing the resulting bounds \(a\,d(W\cap S_t)\) for increments of length \(a\) gives the asserted lower bound on \(J_C(W)\), since the decreasing integrand vanishes beyond the cutoff.
For \(W=S_0\cap\ker X\), conjugating the extended inverse compression on \(S_0\) by \(C^{1/2}\) gives a projection, proving the comparison with \(C^{-1}\).
Pivoting on \(W\) leaves the Gram on \(S_0\ominus W\) plus the positive metric Schur complement.
C731 (4) gives \(2\mathcal P(XP_{S_0})\ge 2\bar h(W)-2\bar h(S_0)\).
The resulting \(J_C(W)-J_C(S_0)\) dominates the integral of ranks because \(W\cap S_t=S_t\cap\ker X\) for \(t\ge0\).
This checks both inequalities without any finite-slope assumption.

### The two realizations

In the graph group a centered edge block crosses between the two incidences and vanishes on the private coordinates.
Every return to a base block using crossings follows a positive-length closed path.
At an immediate reversal the intervening centered vertex entry is within a single incidence and remains centered after multiplication by the edge coefficients.
The two incidences of a loop are distinct.
Thus [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) gives the vanishing needed in C1287 for arbitrary edge groups.
For an infinite graph every alleged word identity uses finitely many relators, contained with the word in a finite subgraph connected by paths in the fixed tree.
Separate normality and subtraction of the subgroup expectations extend the centered tests to the von Neumann algebras.

The positive regularization in [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) uses the interior identity BBL21 (3.7) over this general base after normalizing the trace.
At fixed \(s>0\) the expected positive resolvents are bounded below by \((\|T\|+s)^{-1}I\), allowing inversion in the norm limit at \(-sI\).
The traced derivative identity then uses only the sum of the two shifts and their common inverse expectation.
The private term cancels since the second Gram vanishes there.
The two derivatives in incidence directions coincide at the respective shifts, so the upper tangent corrections at their midpoint sum to zero.
This gives (5) with the summed trace.
Reality of the Gram matrices in the group basis persists under resolvent, subgroup restriction and inversion, as required for trivial incidences.

In \(P\), the edge conjugation gives the terminal entry \(p_e^{-1}\phi_v(\iota_v(a))p_e=\phi_w(\iota_w(a))\).
The two trace preserving embeddings thus agree on every base block, including for tree edges.
The edge rows have integral representatives there by using \(p_e\) in the crossing and rotating reversed outputs, which preserves their Gram.
For each incidence the metric and height are literally the same for the two applications of (4).
The full private block minimizes below \(L=-\log s\), and \(g\ge sE_0\) gives the common cutoff.
Each rank is the trace of the support of a compressed Gram, \(U_tX_1^*X_1U_t\) or \(P_{S_t}X_2^*X_2P_{S_t}\).
Each of these belongs to its own algebra, and both compressing projections belong to the base.
This transports the ranks separately, without transporting the joint law to \(P\).

Back in the graph group the stacked restriction has kernel dimension at most \(\nu\) within \(U_t\).
The sum of ranks therefore integrates to at least \((n_1-\nu)L+\int_0^L d(S_t)\,dt\).
Adding \(n_1\log s+2\ell_{E_0}(g)-\ell_{E_0}(c)\) and using (4) leaves at least \(\nu\log s+\ell_{E_0}(g)-\ell_{E_0}(c)\).
Since \(g\ge c/2\), removing the kernel contribution and taking the monotone limit off zero gives \(2\mathcal P_G(Z)\ge -n_0\log 2\).
With no incidence inputs the subgroup sign and zero padding suffice.

### Chain, limits and examples

An integral basis of the column subgroup gives width \(r_\alpha=\operatorname{rank}_{\mathbb Q}A_\alpha\).
The path and its adjoint each use two such inputs per traversal, giving \(4hb\) shared inputs for \(b=\sum_\alpha r_\alpha s_\alpha\).
The unrotated auxiliary equations have unit triangular pivot and Schur complement the chain on the selfadjoint dilation \(Y\).
On \(\ker Y\) the shift has one copy of the kernel as nullspace and zero omitted logarithm.
On its orthogonal complement the chain is injective and triangularity gives the logarithm \(2h\mathcal P_G(B)\) for the tested matrix \(B\), allowing negative infinity initially.
Both elimination shears have ordinary logarithm zero and uniformly bounded norms and inverse norms for fixed \(B\) and its presentation.
C726 (4) charges these bounds against \(\nu(Y)\), independent of \(h\).
Hence \(4h\mathcal P_G(B)\ge -4hb\log 2-O(1)\), proving finiteness and (2) also for singular rectangles.

Every finite support is representable by loops.
Clearing denominators and applying [C516](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) by restriction of scalars gives individual finiteness for algebraic coefficients.
For loop lengths bounded by \(L_j\), the pencil hypothesis of C726 holds with \(C=2(\log 2)\sum_j L_j\) since each rank is at most the pencil size and adjoints reverse paths.
This covers its pointwise complex ranks, closed coordinate images, intersections and enlarged joint moments and ranks.

The star presentation identifies the copies of \(Y\) and imposes commutation with each \(J_i\), giving the stated product by the universal property.
Every test in the restricted direct sum uses a finite subproduct, and the simultaneous shift moves every nonempty finite support through infinitely many positions.
The quotient by inner automorphisms is cyclic, with an invariant mean from interval averages or finite averaging.
For ICC factors a single nonidentity coordinate already has infinite conjugacy orbit, dispensing with repetitions.
In the example one may take all factors equal to the single C590 group.
Its positive direct powers supply all signs, while restriction of a sofic quotient to \(Y\) has sofic image by restriction of finite approximation tests.
It therefore kills the nonidentity commutator of C590 (2).

### Source scope

I checked the applicable arguments and independent findings of [R627](Yin_R_A0627_v1.md#finding), [R681](Yin_R_A0681_v1.md#finding), [R682](Yin_R_A0682_v1.md#finding) and [R1237](Yin_R_A1237_v1.md#finding) for the height, twists, scalar exception, relaxation and metric calculations.
I used [R1244](Yin_R_A1244_v1.md#finding) and [R1238](Yin_R_A1238_v1.md#finding) for the unchanged placements, regularization and chain, [R677](Yin_R_A0677_v1.md#finding) for the tracial limit theorem and [R536](Yin_R_A0536_v1.md#finding) and [R537](Yin_R_A0537_v1.md#finding) for the single group with its power signs and fixed word.
I found no unresolved source issue at these uses.
I accept the recorded external inputs below at their stated scopes without a new audit of the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1295_v1.md#statement) | All assumptions, (1)–(2), algebraic and tracial consequences, direct products and nonsofic example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1295_v1.md#argument) | Whole proof including (3)–(5), rank closure, block choices, both realizations, singular elimination and applications. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Condition 2, existence, compactness, convexity and inner invariance under the sign. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product) | Quotient metrics, submodularity, block infima and the subsequent rank convergence argument. |
| [Finding](#finding) | [C730 twists](../../claims/Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations) | Common fixed set for permutation twists and action of automorphisms. |
| [Finding](#finding) | [C731](../../claims/Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Scalar minimum for every common fixed height and the relaxed inequality (4) on finite-height trials. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, projection approximation and complete projection lattice. |
| [Finding](#finding) | [C712](../../claims/Yin_C_A0712_v1.md#the-determinant-inequality-on-the-closure) | Upper semicontinuity by truncation for bounded restricted operators. |
| [Finding](#finding) | [C1286](../../claims/Yin_C_A1286_v1.md#common-minimizers-and-integration) | Nesting, restricted infima and Gram compression, without the abelian rationality conclusion. |
| [Finding](#finding) | [C1293](../../claims/Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) | Compatibility (1), centralizer test (2) and the separate placements with common base. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Freeness, (3)–(4) at positive regularization, traversal equations, chain and consequences. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced path test and group trace. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Interior subordination, positive shifts and traced identity. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | ArXiv v2 p. 8, (3.7) over a general von Neumann subalgebra for a bounded free pair. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and bounded multiplicativity on finite tracial supports. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24, (2.60) on bounded triangular operators with inherited traces. |
| [Finding](#finding) | [C736](../../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables) | Dilation, integral factorization and uniform shear norms in the chain. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) | Extension of individual finiteness to algebraic coefficients. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#statement) | Uniform integral pencils and both conclusions for tracial limits. |
| [Finding](#finding) | [C726 shears](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Formula (4) for possibly singular square matrices. |
| [Finding](#finding) | [C590](../../claims/Yin_C_A0590_v1.md#a-single-group) | Sign on all positive powers and infinite order word killed in every sofic quotient. |
