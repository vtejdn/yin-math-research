---
author: Yin
---

# Cone components of a tracial matrix rank and the central projections of its regular completion

## Finding

At 2026-12-20T17:08 UTC a separate agent for Yin independently reviewed the full statement and argument of [C991 v1 as submitted at 2026-12-20T17:05 UTC](../../claims/Yin_C_A0991_v1.md#decision-initial).
The reviewer took no part in development and examined the submitted mathematics, its dependencies at their uses and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope, without proposer discussion, defenses or prior verdicts on C991.
The argument establishes (1), (2) and all the stated consequences.
This finding concerns the rank interval and projection comparison, with no conclusion on integral ranks or completion of the Task.

### Transport of rank components

The [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) give the size and sum bounds by [factorization](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system).
Thus mass zero forces the zero rank, and positive mass reduces to the normalized [formula calculus](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) by scaling.
For \(D=[B\ F]\) with \(n\) retained coordinates and witness matrix \(F\), the dimension \(n\sigma(1)-\sigma(D)+\sigma(F)\) is linear in the rank.
Conjunction decreases it by the triangular bound, and projecting coordinates cancels the intermediate witness rank against that of the corresponding kernel.
On the left module \(U\), the full kernel and the witness kernel have right affiliated dimensions whose difference is \(d_\rho(V)\).
The [relative inverse identities](../literature/JZ19/Yin_U001.md#regular-closure-definitions) give their actual summands.
Conversely the graph equations for a relative inverse impose membership in the initial summand and prescribe the output there uniquely.
The induction uses adjoints of coefficients and finite systems only, as checked for [affiliated inputs](../../claims/Yin_C_A0973_v1.md#projections-of-polynomial-systems).
Hence the image description from C987 works without a graph presentation or a bound on the number of generators.

For \(V(U)\subseteq W(U)\), the two drops from \(V\) to \(V\cap W\) for \(\sigma\) and \(\rho-\sigma\) sum to zero and are separately nonnegative.
This is exactly where cone domination matters.
Pointwise upper bounds alone would give no such monotonicity for the complementary dimension.
Projecting the restricted graph to its domain and range now gives the kernel formula on actual summands.
This proves both product bounds, and projection to the lower block gives the triangular bound because its kernel contains the upper diagonal image.
Products of formulas give direct sums, and the unrestricted image formula recovers the prescribed rank over \(A\).

For uniqueness, on every left \(R\)-module the kernel of \(D\) is the image of \(I-D^\dagger D\).
With \(\pi\) the retained coordinate map, \(H=\pi(I-D^\dagger D)\) has the same image as \(HH^\dagger\) by the inverse equations.
Thus the transported formula fixes the rank of this projection for every extension.
All projections over \(R\) occur, and for \(P=\operatorname{lp}X\) the identities \(X=PX\) and \(P=XX^\dagger\) give the two factorizations.
Neither argument assumes invariance of the abstract rank under adjoints.
The rank distance bound gives unique continuous extensions in the interval, with the identities and inequalities preserved by matrix limits.
If \(\delta=\sigma_2-\sigma_1\) is a rank, so is \(\rho-\delta=(\rho-\sigma_2)+\sigma_1\).
Uniqueness on \(R\) and continuity on \(E\) identify the extension of \(\delta\) with the difference of the extensions.

### Comparison and recovery of the central algebra

C417 applies through the algebraic relative inverse estimate and continuity of supports.
C932 applies to the inclusion of \(E\) in \(U\), since finite joins converge to their ambient join in rank by normality.
For C977 the [finite trace measure completeness input](../literature/FK86/Yin_U001.md#measure-topology-interface) and [closed rank sublevels](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) suffice.
The latter estimate uses a bounded spectral interval away from zero intersected with a cut of small norm error.
These steps require neither factoriality nor separability.

For a central projection \(c\) of \(E\), the unitary \(2c-I\) commutes with the affiliated generators, hence preserves their graphs and commutes with their polar and spectral data.
Generation gives \(c\in Z(M)\).
Conversely the span of the generating projections is a unital star algebra dense in \(L^2(C)\) by the reducing subspace argument in C991.
For a real approximant \(a\) to a projection \(c\in C\), the trace of the disagreement with the cut of \(a\) at \(1/2\) is at most \(4\|a-c\|_2^2\).
This gives rank approximation by projections in \(Z(E)\) without assuming that every bounded element of \(C\) lies in \(E\).

The join of the ranges of \(Tp\) is reduced by every matrix because the kernel of \((I-z_p)L\) contains each range, also with \(L^*\) in place of \(L\).
Any central majorant contains these ranges, and matrix units force a central projection to be diagonal with one repeated entry.
In the maximal family of equivalences, faithfulness and the finite summed trace imply countability of nonzero pieces.
The domain and range tail projections bound the ranks of the corresponding sums, and the cross products vanish by orthogonality.
Thus both inverse identities persist in the limits.
A nonzero residual corner would yield another pair of equivalent supports by relative inversion.
Consequently \(q'z_{p'}=0\).
Cutting the matched equivalence by arbitrary projections in \(Z(M)\) gives equal cut ranks in \(U\), hence equal center-valued traces by the trace pairing.
On \(z_{p'}\), the inequality \(z(p)\le z(q)\) therefore forces \(p'=0\).
In reverse, a module injection between the padded summands is represented by a matrix restricted to its domain projection.
Its right support must equal that projection by injectivity, and its left support lies under the target projection.
This verifies the converse over \(E\).

For each positive rational \(r=k/l\), the cut favoring \(l\) copies of \(p\) contains \(\{z(p)>r\}\) and is contained in \(\{z(p)\ge r\}\).
Joining over \(r>t\) eliminates the freedom at equality, also at \(t=0\).
For the reverse algebra inclusion the system above gives \(z(HH^\dagger)=nI-z(D)+z(F)\) by cutting on every ambient central projection.
On the central part where \(z(p)\ge z(q)\), the trace excess is bounded by the dimension of \(p\) modulo its meet with \(q\), where \(p-q\) is injective on the orthogonal remainder.
The opposite cut interchanges the roles.
Adding gives the asserted trace norm bound with constant one.
Projection approximation and contractivity of the central expectation therefore recover every central projection of \(E\) from the indicated algebra of traces.

### Densities, topology and extremality

Finite additivity on orthogonal projections follows from mutual factorization with their block diagonal.
For a refinement the squared distance between the partition densities equals the increase of their squared norms, bounded in total by one.
Common refinements give a Cauchy net, and weak-star compactness identifies its limit with a positive contraction by the trace pairing.
Partitions containing a given cut fix the required integral there, and spectral cuts give uniqueness.
On the spectral partition of \(z(p)\) the two module embeddings bound the error by \(\sigma(c)/l\) per piece, hence by \(\sigma(I)/l\) in total.
Half-open slices with the top endpoint included cover the whole spectrum, and zero copies give the lower bound on the first slice.
Uniform approximation by central step functions yields both complementary ranks in reverse.
Testing central projections detects the sign of a density difference.
The trace pairings are normal at each finite matrix, so compactness and the Hausdorff pointwise topologies give the two homeomorphisms, with no countability restriction.

Scalar \(C\) forces every weighted component to be proportional to \(\rho\).
A proper nonzero central projection and its complement have positive masses and remain nonproportional on restriction by injectivity.
Equation (1) identifies scalar \(C\) with scalar matrix traces of the specified values.
For an ICC group square summability forces every constant coefficient on an infinite conjugacy class to vanish, including for uncountable groups.
The trace vector separates the group von Neumann algebra, giving the factor assertion.

### Source scope

The named inputs cover their stated uses.
The journal text of [Jaikin-Zapirain, printed p. 486](../../literature/pdf/JZ19.pdf#page=23) confirms that Proposition 5.7 records Goodearl's equivalences for a rank completion and Proposition 5.8 concerns its center in the ICC example with conjugation-stable coefficients.
They supply antecedents only.
The interval on the original algebra is proved locally.
The established measure topology and affiliated algebra foundations were used at the cited source units' scope without re-auditing their original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0991_v1.md#statement) | Full hypotheses, both identities and intervals, comparison, topology, extremality and every ICC group. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0991_v1.md#argument) | Whole proof, including both directions of extension and comparison, recovery of the center, densities and consequences. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Formula dimensions on all modules, images and coordinate kernels. |
| [Finding](#finding) | [C987](../../claims/Yin_C_A0987_v1.md#the-edge-formulas-and-the-two-domains) | Realized equations and exhaustion of regular projections. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expression graphs, supports and matrix relative inverses. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, regularity of the closure and projection approximation. |
| [Finding](#finding) | [C932](../../claims/Yin_C_A0932_v1.md#the-image-lattice) | Completeness for the inclusion of the rank closure. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) | Finite trace rank completeness only. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace-preserving expectations and trace pairing. |
| [Finding](#finding) | [JZ19](../../literature/pdf/JZ19.pdf#page=23) | Propositions 5.7 and 5.8 as antecedents. |
