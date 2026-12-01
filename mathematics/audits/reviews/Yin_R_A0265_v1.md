---
author: Yin
---

# Independent review of the complete deformation-series classification of cyclic graph support

Review performed at 2026-12-01T19:43 UTC for Yin.
The inspected artifact is the entire [Statement](../../claims/Yin_C_A0121_v4.md#statement) and [Argument](../../claims/Yin_C_A0121_v4.md#argument) of C_A0121 v4 as present at this time.
The reviewer did not participate in this development and read no draft, development discussion or prior review conclusion about v4.
Initial findings were formed from the fixed statement and proof, followed by the necessary retained interfaces.
The earlier normal-twist and rectangular-corner interfaces were reused at their unchanged scope; the new complete-series equivalence, rationality and classification were checked directly.
A separate reviewer, supplied only fixed inputs and rules, independently checked the dichotomy, classification, endpoint example and rank-two discussion under the explicit premises of rational Q and graph trace one.
The primary reviewer independently checked those premises and the whole argument, including that later portion.
Neither reviewer supplied a repair of the candidate.

## Exact support classification for the original unmarked row

The complete argument establishes the stated rationality, rank-one/full-support dichotomy, finite original-input test and explicit Laurent-unit classification for every finite pair of vertex inputs in (1).
No mathematical correction is required for acceptance at that scope.
The Hardy consequence and the negative control for endpoint tests are also valid.
The proof preserves the original graph and does not establish an unknown row rank, a theorem for every vertex matrix, or the general A0001 contract.
The decisive verification follows.

### Fixed normal twist, rank and pivot

The actual double and paired finite representation are those of C_A0121 v1.
The normal regular twist, including its factor \(2d\) for unnormalized auxiliary trace, applies to all bounded rectangular matrices.
For an edge function it produces the repeated diagonal entries \(f_i(\zeta_jb)\), independently of the phase.
These facts require only the actual representations of the double and normal functional calculus, not polynomial edge coefficients or a nonunitary representation.

For arbitrary finite \(U_1,U_2\), the designated first left corner entry and second right corner entry remain invertible group-unit multiples of \(c_0\).
The C_A0123 rectangular bound therefore gives \(\operatorname{rk}Y=1\), and the complete graph has trace one by the bounded-below right-equivariant graph map.
This calculation does not use a generating-support or marker assumption.
For a bounded edge row, \(\eta P=0\) implies equality of the kernels in (9); conversely, rank one for that border forces equality of its kernel with the trace-one kernel of \(Y\), since it is contained there.
This proves both directions of (10).

The output order and the four input blocks give exactly (13)--(14).
Selecting input blocks two and three makes the zero pivot triangular with diagonal blocks \(A_2,A_1\), in that order, and lower-left block \(V_0\).
The inverse (17) has the correct noncommutative order \(-A_1^{-1}V_0A_2^{-1}\).
Both diagonal inverses are finite group monomials times constant matrices, so this inverse has finite group-ring entries.
The pivot is independent of every \(\eta_i\).
Its bounded analytic inverse near zero is the displayed Neumann series, whose coefficients remain finite group-ring matrices even though the full inverse need not be a polynomial.
All blocks in the Schur elimination have size \(2d\), and invertible bounded block operations prove the exact rank sum (20).

### Complete Taylor conditions are necessary and sufficient

Assume first that \(\eta P=0\).
The normal twist fixes the rank of \(F_\eta(t)\) at \(2d\) for every unit phase.
The C_A0022 finite-evaluation inequality for a degree-one polynomial with bounded finite-von-Neumann-algebra coefficients then gives the upper bound \(2d\) at every complex parameter by letting the number of phase evaluations increase.
On the pivot disc, (20) forces the bounded Schur matrix to have rank zero and hence to be zero by faithfulness.
Uniqueness of its norm-convergent analytic series gives zero for every Taylor coefficient.

Conversely, zero Taylor coefficients make the Schur matrix zero on that disc, so the polynomial matrix has rank exactly \(2d\) there.
Apply the same finite-evaluation inequality at the target parameter one, with arbitrarily many distinct evaluation points inside this disc.
This gives rank at most \(2d\) at one; the upper rows already have rank \(2d\) there by the known row rank and the normal twist.
The resulting equality yields \(\operatorname{rk}T_\eta=1\), hence the graph relation by (10).
The proof does not continue the inverse pivot to one and does not presume it to be invertible there.
Both uses of the rank inequality are legitimate for the actual bounded coefficient polynomial and retain the same trace normalization.
No continuity of rank at the singular parameter is used.

### Left linearity, coset orientation and phase rotation

The matrices \(D_i(t)\) in (23) reproduce both lower output blocks, including the factor \(t\) on their auxiliary E2 rows.
The unknowns multiply these matrices on the left through \(\Delta_i\).
Column permutation only splits each fixed coefficient matrix into two parts; the fixed inverse pivot introduces no additional dependence on the unknowns.
Consequently every Schur coefficient has the form \(\sum_i\Delta_i Z_{i,k}\) with finite group-ring \(Z_{i,k}\), as claimed.
This left linearity would not follow from a pivot depending on \(\eta\), but the chosen pivot avoids that problem.

For a fixed output row, the unknown factor is \(f_i(\zeta_\mu b)\).
Grouping the finite known coefficients into right cosets \(Hx\) gives \(p_{i,x}(b)x\), so all unknown functions still act on the left of their Laurent coefficients.
Bounded edge functions belong to the finite-trace \(L^2\) space, and distinct right cosets are orthogonal.
Thus this coefficient vanishes precisely under (26), without a finite-support assumption on \(f_i\).
The substitution \(w=\zeta_\mu z\) is Haar preserving and changes the known coefficient to \(p_{i,x}(\zeta_\mu^{-1}w)\).
The inverse phase in (27) is correct and no conjugation of the unknown row occurs.
There are only countably many equations, since each Taylor coefficient has finitely many entries and support cosets.

### Finite field basis and rational expected support

The Laurent ideal argument is valid: multiplication by a power of z moves a Laurent element into the polynomial intersection, and the generator of that polynomial ideal also generates the Laurent ideal.
The coordinate-image induction proves finite generation of the submodule, with generators that are finite combinations of the original columns.
It gives no asserted effective Taylor cutoff.

For measurable solutions it is enough to select at most three original columns forming a basis of their span over \(K\).
Every remaining column is a rational linear combination of these selected columns.
Its finitely many possible circle poles form a null set; the union over the countable family is still null.
Therefore the selected equations imply all the others almost everywhere, and the converse is immediate because the selected columns are original equations.
This proves (28) for all bounded rows, not just for rational rows.
A constant rank in an initial finite list does not certify stabilization, and the candidate correctly states that limitation.

Independence of the selected columns over \(K\) makes their rank equal to r almost everywhere on the circle, by a nonzero Laurent minor.
Their Gram \(C^\#C\) is therefore invertible over \(K\).
Formula (29) is a rational matrix equal almost everywhere to the orthogonal projection onto their column span, hence is essentially bounded.
Possible poles in the intermediate inverse do not prevent this bounded projection from being defined.
The case r equal to zero is treated by the zero projection.
Here the coefficient conjugation and inverse-variable substitution in \(\#\) are required for an adjoint; this is a different operation from the phase substitution in (27).

The annihilators of \(P\) among bounded edge rows agree with those of \(Q_C\).
Faithful expectation gives \(P\le Q\).
Applying the annihilator equality first to the rows of \(I-Q\) gives \(Q_C\le Q\), and applying it to the rows of \(I-Q_C\) gives \(P\le Q_C\).
Expectation then gives \(Q\le Q_C\).
Thus the rational projection is exactly the full expected graph support, rather than only a selected part of it.
C_A0120 applies to this same cyclic edge and graph projection, proving finite ordinary Hardy defect; full support makes \(\ker(PJ)=0\) and the defect zero.
Its established normal-dual criterion is reused through C_A0120, not newly source-audited here.

### Why a proper rational support forces the full graph into the edge algebra

For \(Q\ne I_3\), a nonzero rational row of \(I-Q\) can be multiplied on the left by a nonzero common Laurent denominator.
The resulting nonzero Laurent row is bounded and still annihilates \(P\).
No unbounded rational expression is applied to an individual Hilbert kernel vector.

When \(\eta_3=0\), the nonzero edge row has rank one because a nonzero Laurent polynomial in b is regularly injective.
Its kernel projection has trace one and dominates p, so it equals p and places p in the edge matrix algebra.
When \(\eta_3\ne0\), both rows (32) annihilate p.
Their specified entries have a nonzero coefficient at \(a_j\) in the commuting pair \(a_j,b\).
The matrix identity (34) embeds that pair as \(\mathbb Z^2\).
For almost every b-coordinate the coefficient \(\eta_3\) is nonzero, and the corresponding linear polynomial in the other circle coordinate has at most one zero.
Fubini therefore gives zero kernel for each specified scalar entry; subgroup inclusion preserves this in the vertex and ambient representations.
Both vertex rows have kernel trace one, so both kernel projections equal p.
Their intersection places p in the edge algebra.
This uses only the explicitly checked two-variable Laurent injectivity, not unknown scalar injectivity for a whole vertex group.

In either case, \(Lp=-Rp\) is simultaneously in the two vertex algebras and hence in their edge intersection.
The bounded column in (35) has exactly the full graph as its closed range and is bounded below on the p-range.
Its range projection is therefore in the edge algebra, giving \(P=Q\).
The graph trace is one, and a rational projection has constant almost-everywhere rank equal to its field rank.
This proves the rank-one/full-support dichotomy and excludes rank two.

### Finite original-input system and explicit classification

A nonzero common rational right-kernel column can be cleared on the right to a nonzero Laurent column.
One nonzero entry is regularly injective, so the column has trace-one range projection in the edge algebra.
Its range is contained in the full graph and therefore equals that graph by trace one.
Conversely a nonzero column of the rational edge projection \(P=Q\) is a common rational kernel column.

The finite coefficient decomposition of the original rows must use left cosets \(sH\), because the unknown column multiplies on the right.
After a common denominator is cleared, orthogonality of these left cosets yields exactly (37).
This is the opposite coset orientation from the earlier left-acting unknown rows and is correctly distinguished in the candidate.
The finite original-input test follows from the proven dichotomy; it is not an implicit rule for stopping the Taylor calculation.

Neither of the first two coordinates of a nonzero common rational column can vanish: the graph equations would otherwise place \(a_1\) or \(a_2\) in the edge algebra, contrary to its support.
After right normalization by the first coordinate, comparison in the first vertex forces \(U_1=a_1p_1+u_0\) and \(p_1w=-1\).
The second vertex forces \(U_2=a_2p_2+v_0\) and \(p_2=-w\).
Thus both w and its inverse are Laurent polynomials.
Additivity of highest and lowest exponents proves that such a unit is exactly \(cb^k\).
The two remaining edge equations give precisely (40), hence (3).
These comparisons can all be made after clearing a common Laurent denominator.
The nonzero coefficient p1 determines w, and then the edge equation determines the last coordinate; this also proves the one-dimensionality of the common rational kernel.

Conversely the stated vector v satisfies both original graph rows by direct substitution.
Its first coordinate is the identity, so its range is closed and \(v^*v\ge I\) has a bounded inverse.
Its trace-one range is the full graph, giving (4).
In the deficient case each collected support is contained in \(H\cup a_jH\), hence in the abelian subgroup generated by \(a_j,b\).
The vertices are nonabelian, so either generating-support hypothesis excludes this case.

### Endpoint false positive and independent full-graph verification

For (41), the border is the two-square matrix with rows \((a_1+b+a_2,a_2)\) and \((a_1+b,0)\).
The group-unit second entry in the first row and the injective two-variable Laurent scalar in the second row make its rank two.
Thus the proposed edge row is not a graph relation.

The zero-endpoint inclusions (42)--(43) nevertheless hold exactly.
Their persistence is not specific to the diagonal mod-five matrices: with general allowed auxiliary blocks A11 and A21, a repeated right row gives \((-A11,-A11)=-A11(A21)^{-1}(A21,A21)\).
The reversed left row gives the analogous factorization through its single nonzero corner; exchanging auxiliary indices gives the other endpoint.
The cancellation of the edge block uses the actual coefficient \(-b\) in the proposed edge row.
These arguments apply to two-weight representations of the prescribed type with the required invertible corners, and do not claim anything about representations outside those hypotheses.
Hence even all such endpoint tests retain this false positive.

The polynomial column (44) is obtained by solving the original row through the group unit a2 and then applying L, so it parametrizes the entire graph, not a proper submodule.
The four stated right cosets are distinct by amalgam normal form and the embedded \(\mathbb Z^2\) subgroups.
The three coefficient columns in (45) form a triangular Laurent matrix with determinant \(-1\).
Consequently the sum of their positive column Grams, contained in \(E_H(VV^*)\), has full support.
The first coordinate of V supplies \(I\le V^*V\le\kappa I\) for a finite constant.
The two-sided positive comparison in (46), followed by expectation, therefore proves full expected support for the actual graph projection independently of the new classification.
No unweighted substitute for the graph projection is silently used.

### Conditional rank-two implication and limits of coverage

If a rational expected support in this family had field rank two, C_A0007 v13 would give the rank sum one in (47).
The first and third entries of the first graph row are right-K independent by the distinct \(a_1H,H\) supports; the corresponding second and third entries give the same assertion for the other row.
Each right-K kernel has dimension at most one, so neither row can vanish on a rank-two rational projection.
Both regular ranks would therefore be positive and strictly less than one.
C_A0007's right-sided denominator clearing preserves them and produces finite vertex group-ring matrices, which would indeed contradict the complex-coefficient A0001 contract in these torsion-free vertices.
The proved dichotomy excludes that premise for every input in the present family.
This conditional interpretation is not a claimed counterexample or a reason to continue a rank-two search within this family.

The new support theorem keeps the original unmarked graph and is compatible with the earlier disappearing-marker example.
The known row rank supplied the saturated pivot size before the support proof; no upper bound for an unknown-rank input has been manufactured.
The cited prescribed-boundary correction in C_A0007 retains an arbitrary original rank in a vertex contribution and matches the stated limitation of padding arguments.
The general graph formula and the Hardy criterion are used at their established interfaces, without a new audit of their underlying external theorems.
No numerical computation, formal verification, effective Taylor cutoff, general vertex integrality theorem or completion of A0001 is asserted.
No unresolved mathematical or source-applicability issue was found within the selected proof and its declared scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Statement](../../claims/Yin_C_A0121_v4.md#statement) | Entire rationality, dichotomy, explicit classification, finite-test, generating-support and Hardy conclusions for arbitrary finite U1 and U2. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Argument](../../claims/Yin_C_A0121_v4.md#argument) | Whole argument, both Taylor directions, fixed pivot, left linearity, phase rotation, countable equations, rational support, bounded Laurent dichotomy, finite classification, endpoint false positive and scope limits. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Actual double](../../claims/Yin_C_A0121_v1.md#statement) | Torsion-free actual double, infinite cyclic edge and fixed commuting elements; no new whole-proof audit of the property-(T) result. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Paired finite representation](../../claims/Yin_C_A0121_v1.md#the-finite-quotient-detecting-the-commutator) | Equal edge blocks, paired phases and the invertible a corners used by the normal twist and fixed pivot. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Regular intertwiner](../../claims/Yin_C_A0118_v1.md#regular-trace-identity-and-the-specialization) | Unitary intertwining and identity-fiber trace normalization, normally extended to bounded coefficients. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Corner inequality](../../claims/Yin_C_A0123_v1.md#statement) | Known row rank one for all finite inputs in the stated family. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Normal twist](../../claims/Yin_C_A0123_v1.md#a-polynomial-with-affiliated-coefficients) | Normal bounded-coefficient and rectangular polynomial interfaces; no extra unbounded denominator step needed in v4. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Finite-evaluation inequality](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Degree-one bounded coefficient inequality used first from unit phases to the pivot disc and then from the disc to parameter one. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Earlier endpoint condition](../../claims/Yin_C_A0121_v2.md#from-a-graph-relation-to-an-exact-vertex-equation) | Exact necessary endpoint row-space condition reused in the negative control, without treating it as sufficient. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Marker-removal boundary](../../claims/Yin_C_A0121_v3.md#statement) | Comparison only with the unchanged previously inspected drop of expected support when the marker vanishes. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Expected graph support formula](../../claims/Yin_C_A0007_v13.md#statement) | Established graph-rank identity, including the conditional rank-two sum and the stated general applicability boundary. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Faithful support inclusion](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | P below its expected support and the bounded graph dimension interface. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Right denominator clearing](../../claims/Yin_C_A0007_v13.md#clearing-cyclic-denominators-in-the-vertex-matrices) | Integer trace of rational projections and rank-preserving right clearing to actual finite vertex group-ring matrices. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Padding limitation](../../claims/Yin_C_A0007_v13.md#the-correction-for-prescribed-boundaries) | Comparison with the retained original matrix rank in a separate vertex contribution; no new audit of the older constructed family. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Hardy criterion](../../claims/Yin_C_A0120_v1.md#statement) | Finite ordinary defect from rational Q on the actual cyclic edge, and zero defect when Q is the identity. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [Hardy kernel interface](../../claims/Yin_C_A0120_v1.md#proof-of-the-cyclic-criterion) | Kernel equality for PJ and its positive edge compression; underlying normal-dual theorem retained at its existing source scope. |
| [Exact support classification for the original unmarked row](#exact-support-classification-for-the-original-unmarked-row) | [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) | Scope comparison and the correct conditional meaning of finite complex vertex matrices with fractional regular ranks; no completion review. |
