---
author: Yin
---
# Vertical dimensions, central ranks and denominators on direct powers

## Finding

At 2026-12-21T16:32 UTC I found that the [argument of C1115 v1](../../claims/Yin_C_A1115_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1115_v1.md#statement), including both examples.
I checked the working file with Git blob ID `6ac69fc67eb9177149327b5152489f63d41eb7ed`.
I reviewed the mathematics for Yin in a separate agent context and took no part in development or repair.
I received the fixed input, scope, human objective and applicable rules without proposer dialogue, author defenses or a prior verdict.
I formed my initial findings from the statement, argument, mathematical inputs and [A0003 equation](../../tasks/Yin_T_A0003_v3.md#contract) before consulting the assessment of C1115 and the reviews of its dependencies.
This is a conditional obstruction for the regular trace on torsion-free groups.
Neither example exhibits such a group with positive excess, and this finding makes no Task completion judgment.

### Recovering the bounded trace and the graph

The square bound on a projection passes to every entry by compression.
Conversely the column \(V\) in the rescaling has \(V^*V=1\), so the projection built from \([1;V]\) contains half the rescaled entry.
The square witnesses are themselves bounded by the same equality, and each generating unitary has bound one.
On the assigned graph for \(V\), forgetting the witness retains at least half the squared norm because the whole output and the input have equal length.
Thus the coordinate map has closed image, and its image exhausts the smaller graph by equality of the summed traces and faithfulness.
The scalar map rule transports the bound under rescaling.
This justifies applying tightness and the tracial representation on \(B\).

The two scalar inclusions into the graph of \(P_Y\) send a graph vector to two equal copies and a complementary vector to itself paired with zero.
Consequently \(\phi(P_Y)\) is precisely the assigned projection, even for a graph with vertical vectors.
In (5) the common summand is the graph between the supports.
The other summands are the two kernels of the maps in opposite directions, placed in opposite coordinates after the swap.
For \(Y\) of size \(l\) by \(n\), the trace identity is \(l=n-(n-\mathrm t_\sigma(p_Y))+(l-\mathrm t_\sigma(q_Y))\).
An isomorphism of projection modules and its inverse extended by zero have exactly those support products, so equality holds for all equivalent projections.
In reverse, the two maps exhibiting equivalence to the free input module give the graph its required dimension.
The scalar orthogonality identities persist through the representation of \(B\).
The lower right block for a projection \(e\) recovers \(e/2\), so joint moments and evaluations on \(B\) determine each other by finite linear combinations in both directions.
This gives the affine homeomorphism.

### Ranks and relative inverses

Relative inversion splits the image map on projection modules, including when the image is zero.
Inclusion therefore gives dimension monotonicity, and the kernel of projection onto the lower output in the triangular case contains the first diagonal image.
Together with additivity and the mass at the identity this gives both product bounds and the remaining Sylvester axioms.
These checks use no faithfulness of the rank arising from \(\sigma\).

At each stage defining \(D\), coordinate exchange for a unit gives its inverse graph with zero vertical dimension.
The generator test gives a tight extension and the two inverse equations determine it.
For \(X\) with the original graph, applying (5) removes a subprojection of the horizontal kernel and adds only output vectors.
The new horizontal dimension is the old nullity minus \(\mathrm t_\sigma(I-p_X)\), exactly the claimed excess.
The same computation for \(Y\) over \(D\) gives \(r(Y)\le\widehat r_\sigma(Y)\).
When \(XY=0\), inclusion in the kernel of \(X\) bounds the latter by \(n-\widehat r_\sigma(X)\).
The restrictions to \(D\) and \(B\) give the same graph on their intersection, so either support projection over \(D\) forces equality of the ranks.
Tightness of a relative inverse over \(D\) gives the same conclusion directly.

For the projected system the image of \(C\) on \(\ker S\) has dimension \(\operatorname{rk}[S;C]-\operatorname{rk}S\) for each rank, by the split kernel calculation over \(R\).
The identification with the given projection is an equality of projections in the original affiliated algebra.
Thus equal ranks on \(A\) suffice even for a nonfaithful second rank.
At each further scalar relative inversion (5) now gives tightness, and uniqueness of the inverse on supports in the represented algebra fixes its graph.
Every expression occurs at a finite stage.
The reverse implication follows immediately from the usual graph of the relative inverse.

### Maximization over changes of trace

The center embedding is normal and preserves the trace, and each density has mass one and a positive lower bound.
Continuity on \(A\) fixes all its moments in a limit, whereas the fixed projection entries in \(B\) give the limiting ranks without continuity of their central traces.
The intersection of closed sets used for \(\mathcal L\) gives exactly the net limits by directing pairs of neighborhoods of the measure and the proposed graph law.

The countable base controls the exceptional set in the essential envelope bounds.
For a signed bounded combination, the continuous upper approximants decrease pointwise to the upper envelope by compactness and upper semicontinuity.
Each cell's open neighborhood bounds that envelope throughout the cell.
The redistribution therefore loses at most \(\epsilon\) in the integral before mixing, and mixing costs at most \(2\epsilon\|f\|_\infty\).
Overlapping target sets do not affect the displacement estimate or boundedness of each finite sum of densities.
Compactness supplies a graph subnet attaining the bound.
Subtracting the original ranks gives (2) with the indicated signs.

For the negative of a single rank the maximum excess with negative sign is zero, since the original law is available.
This proves equality almost everywhere with the lower envelope and gives (3).
Full support orders the two envelopes at every point.
Their agreement at a point forces continuity of the lower representative there by semicontinuity on both sides.
Continuity of any representative there forces agreement by the neighborhood bounds.
For an indicator, disagreement occurs precisely on the common support boundary.
A central projection in \(D\) is its own relative inverse, so its boundary is null.

### Both denominator bounds

The finite-index center calculation for finitely generated subgroups of \(\Delta\) uses only torsion-freeness.
Central Fourier coefficients vanish on infinite conjugacy classes by square summability, and projection onto the constant coefficients on each finite class gives its average.
This gives continuous symbols on the compact metrizable dual for all group polynomials.
For positive (3), a rational level strictly separating the envelopes on a set of positive measure sees both colors in every neighborhood there.
C991 applies to \(q_X\) over \(R\), giving the strict spectral cut in the rank closure.

The finitely many translates of the common boundary have intersection of positive measure for all sufficiently small increments by continuity of translation in \(L^1\).
After conditioning on \(L_S\), every other form retains a Haar marginal through a coefficient \(1\) or \(-1\).
The union bound by translation differences gives a continuous version of the remaining joint probability, including constraints still using the boundary.
Its positive integral on the boundary gives a neighborhood of a boundary point where the conditional weight is bounded below by a positive constant.
Each color has positive measure in that neighborhood.
The single-form case has remaining probability one.
All \(2^N\) products on the diagonal copies are therefore nonzero and orthogonal.
The trace gap for a finite denominator also applies to supports of differences, making the regular closure rank closed.
This proves the complex estimate.

For finite \(d_{\mathbb Q}(G)\), each simple Artinian block is complete in its discrete normalized rank.
Its center acts centrally in the affiliated cut, so the actual span \(B_e\) is a nonzero commutative \(F_e\)-algebra of normal operators.
Multiplication gives the required unital map from the tensor product even without any injectivity assertion.
If all these supports had null boundary, the masses of the blocks would tend to their positive original masses.
After dividing by those masses the ranks would converge on every \(b\in B_e\) by the same null boundary assumption for its support.
C1034 gives a compact face with at most one rank having those central values, so the entire net would converge on every matrix.
Each complex group matrix has a fixed lift on each cut, and there are only finitely many cuts.
The resulting agreement on \(A\) would force every graph limit to be original, contradicting (3).

For the resulting zero set, the entries \(u_i\) extended by zero are still rational regular elements.
The diagonal copies commute inside the abelian affiliated algebra.
Their minors and the corresponding kernel projections stay in the rational regular closure.
On each nonzero cell all subset ranks are fixed outside a common null set since there are finitely many minors.
The rows killing \(c\ne0\) span a space of dimension at most \(m-1\).
The indices of any basis determine all such rows by the fixed ranks, including the empty basis when only zero rows qualify.
Counting the possible index sets bounds the number of positive-probability patterns per cell by the divisor in (4).
The trace gap gives the rational bound, automatic also at infinite denominator, and clearing scalar denominators preserves rank.
The fixed \(m\) makes the logarithm of the divisor \(O(n)\).

### Application and examples

For a finitely generated group the same kernel entry in \(R\setminus D\) admits the existential fraction pair and finite-rank witnesses of C131.
The sign in the commutator equation agrees with A0003 after negating the tensor tuple.
C174 bounds the upper limiting angular probability by \(1/2\) for every nonconstant lift and attains that value by the half-plane lift.
A constant lift would put the entry in \(D\).

For the binary lamplighter the directed union of finite lamp algebras is closed under relative inversion, and the cyclic quotient supplies the Følner sets in C134.
Its rectangular bound makes the supremum in (1) the full nullity, even though C788 gives unequal closures.
In the circle example the deleted intervals have total length \(1/2\) and the remaining lengths tend to zero.
The period shift kills each required nonconstant moment because \(0<|i+aj|<l\).
The infinitely many distinct left endpoints give distinct phases, so vanishing on the indicated arcs annihilates every Laurent coefficient after the invertible substitution.
The nonzero set of \(X\) is open dense of measure \(1/2\), giving the asserted excess for this faithful law.

### Evidence and limits

I checked the dependency arguments at their uses and compared the selected findings [R1067](Yin_R_A1067_v1.md#finding), [R1020](Yin_R_A1020_v1.md#finding), [R1031](Yin_R_A1031_v1.md#finding) and [R791](Yin_R_A0791_v1.md#finding) for graphs, square bounds, tracial realization and finite systems.
Restoring the initial selectors and omitting the later decisions reproduced the reviewed blobs for C1111, C1062, C1074 and C788.
I checked the group and central rank inputs against [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R397](Yin_R_A0397_v1.md#diagonal-projections), [R949](Yin_R_A0949_v1.md#finding), [R857](Yin_R_A0857_v1.md#finding) and [R993](Yin_R_A0993_v1.md#finding).
The same selector restoration for C799 did not reproduce the original blob of [R751](Yin_R_A0751_v1.md#finding).
I checked the current conditional probability, diagonal embedding and trace gap arguments directly against their mathematical inputs and the corresponding reasoning in R751.
The resonance chamber estimates and their external refinements are unnecessary here.

The [selected C131 finding](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review.
I checked the implication used here against [the independent tensor calculation](Yin_R_A0172_v2.md#whole-finding), the [fraction and tensor conventions](../../manuscripts/Yin/Yin_T_F0001/paper/sections/preliminaries.tex) and [JZ19, Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
I compared the applications with the [angular](Yin_R_A0176_v1.md#angular-contractivity), [coamenable](Yin_R_A0166_v1.md#coamenable-subgroups) and [lamplighter](Yin_R_A0740_v1.md#finding) findings.

I found no unresolved source dependency in this scope.
I used the recorded inspections of [AP18, §7.2](../literature/AP18/readme.md#central-spectral-variables), [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [Den09, pp. 4–5](../literature/Den09/Yin_U001.md#group-fourier-convention).
The affiliated operations apply in finite amplifications and their rectangular corners, and the left translations give the characters in the Fourier convention of C455.
The trace pairing in [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) applies to the center and the subgroup algebra.
I did not re-audit the original external proofs or the parts of the earlier Claims outside the stated uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1115_v1.md#statement) | All graph laws, rank and vertical dimensions, trace limits, both estimates, the finite marking and the two examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1115_v1.md#argument) | Whole argument including (1)–(5), all finite sizes, signed optimization, the complete pattern count, rational transfer and both examples. |
| [Finding](#finding) | [C1111](../../claims/Yin_C_A1111_v1.md#decision-reviewed-graphs) | Scalar incidence, complements, compactness, tightness on generators and coordinate exchange. |
| [Finding](#finding) | [C1062](../../claims/Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | Matrix and entry bounds by squares and bounded witnesses. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Bounded left and right multiplication and faithful normal tracial realization. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Rectangular relative inverses and the representation of projection ranges by finite systems. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Abelian finite-conjugacy subgroup and the projection trace group over either coefficient ring. |
| [Finding](#finding) | [C455](../../claims/Yin_C_A0455_v1.md#decision-reviewed-diagonal-projections) | Fourier symbols, Haar trace and the diagonal pullbacks. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | Strict spectral cuts of the central trace of a matrix projection over the regular closure. |
| [Finding](#finding) | [C799](../../claims/Yin_C_A0799_v1.md#decision-reviewed-resonance) | Conditional continuity, diagonal embeddings, trace gap and rank closure in the finite denominator case. |
| [Finding](#finding) | [C900](../../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension) | Artinian decomposition over the rationals and centrality of the block fields in the affiliated algebra. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#decision-reviewed-central-measure) | Normal central elements, the compact face and uniqueness from central values on each block tensor product. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Existence of the fraction and finite-rank witnesses for the specified entry on each finite marking. |
| [Finding](#finding) | [C174](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) | Angular upper bound and attainment for that entry outside the division closure. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Rectangular annihilator ranks along Følner sets for a regular subgroup division closure. |
| [Finding](#finding) | [C788](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Unequal closures for the binary lamplighter with regular trace. |
