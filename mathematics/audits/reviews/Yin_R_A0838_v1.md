---
author: Yin
---
# Unstarred polynomial continuity and simultaneous normal similarity

## Finding

At 2026-12-20T06:32 UTC I independently reviewed the full statement and argument of [C881 v1 registered at 2026-12-20T06:28 UTC](../../claims/Yin_C_A0881_v1.md#decision-initial).
I was the isolated reviewing agent for Yin and took no part in proof development.
For this initial review I received the fixed claim, the applicable rules and human requirements, the named mathematical inputs and [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I checked the claim and the relevant dependency arguments before comparing findings on those dependencies.
I received no proposer discussion, defense or earlier review of this claim.

I find the argument valid for every stated control probability, with the indicated directions of absolute continuity, matrix normalization, finite tuple hypothesis and range of exponents.
This finding covers the classical spectral integration question in the claim and makes no completion judgment on A0009.

### Approximation in scalar measure

Each marginal has at most countably many charged lines in either orientation, so the outside square and all subdivision lines can avoid them with arbitrarily fine mesh.
On shrinking the finitely many rectangles the lost mass tends to the boundary mass, which is zero.
Disjoint compact rectangles have connected complement by the indicated path detours, and prescribed constants extend holomorphically to disjoint open neighborhoods.
The [Runge statement in GW25](../literature/GW25/Yin_U001.md#gw25-u001) applies to the whole union even when the union itself is disconnected.
The exceptional set for the joint law has mass at most the sum of the marginal losses.
For a fixed grid the finitely many products of one-variable approximants converge uniformly on the retained product to the cell indicators, using only unstarred variables.
Choosing the large squares before the mesh permits uniform continuity on that compact product even for an unbounded support.

Complement and intersection use subtraction from one and multiplication in the closed algebra.
Increasing finite unions approximate arbitrary countable unions in measure.
The distance cutoffs therefore give all Borel indicators, including the empty and full sets by constants, and simple functions give all finite almost everywhere classes.
For each polynomial the two errors from rounding are bounded by sums of coefficient errors weighted by the corresponding monomial suprema on the compact set and monomial norms at \(T\).
Both sums can be made smaller than \(1/n\) for the \(n\)-th polynomial, regardless of its degree, while the exceptional mass tends to zero.
This verifies the rational test in both directions.

### Extension, signs and the bounded realization

The constant sequence test kills every polynomial in the null ideal.
The projection neighborhoods of the [finite trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) admit a countable base by taking both tolerances \(1/n\).
Sequential continuity at zero thus gives continuity, and additivity gives uniform continuity for differences.
Completeness yields a unique extension and continuity of products on both sides preserves multiplication.

All scalar signs have modulus one, so one sufficiently small nonzero scaling puts every sign inside any prescribed zero neighborhood.
Applying continuity at threshold one and undoing the scaling proves the uniform tail condition.
The sign images are commuting involutions.
Every finite list generates a group of size at most two to the power of its length.
Right translation by a fixed element permutes each sufficiently large finite subgroup in the directed family, so any weak-star cluster mean is right invariant.
This verifies criterion 1 of C873, including for uncountable groups.
In its proof inversion permutes the group and polar decomposition controls the inverse orbit, so [C872](../../claims/Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) applies in both directions.
Congruence sends \(g^*g\) to \((gh)^*(gh)\), and uniqueness for the same mean makes the resulting metric invariant.

After this single conjugation, the projections for disjoint sets are orthogonal by multiplicativity.
Normality of the trace gives convergence of their partial sums in \(L^2\) to their join, which agrees by uniqueness in measure with the image of the union.
Thus \(Q\) is a projection-valued measure with total projection \(I\) and \(\rho=\tau Q\ll\nu\).
Finite absolute continuity transports convergence in measure to \(\rho\).
For a simple function \(f\) the trace of the modulus tail of its spectral integral above \(s\) is exactly \(\rho(|f|>s)\).
Spectral calculus and simple approximation identify the conjugated extension on all \(L^0(\nu)\), including the possibly unbounded coordinates.

For \(N=ST_jS^{-1}\), the cutoff \(p=1_{[0,n]}(|N|)\) reduces this normal affiliated operator.
As in C870, \(S^{-1}p\) identifies the nonzero cutoff module with an invariant range module of equal trace by the [inverse between supports](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns).
C869 applies to the two bounded corners with their normalized traces.
The [Brown support bound](../literature/CDSZ20/Yin_U001.md#cdsz20-u001) in the range corner and the ordinary spectral law in the normal corner exclude mass above \(\|T_j\|\).
Faithfulness and increasing the cutoffs bound \(N\) before application of C869 to the full tuples.
The coordinate preimages generate the joint Borel sets, so \(Q\) is their joint spectral measure.
The graph argument in C869 identifies the two idempotent images under the affiliated unit, giving equal traces of their range projections by polar decomposition.
Hence \(\rho=\mu_T\).

Conversely the same identity and \(\mu_T\ll\nu\) make (2) well-defined and continuous, and polynomial evaluation follows by cancellation of the similarities.
Faithfulness gives precisely the stated kernel.
At \(\nu=\mu_T\) the tail identity applied to differences preserves Cauchy sequences in both directions before conjugation, giving a closed image by completeness.
Conjugation is a homeomorphism in measure, so density identifies the asserted closure.
Both tests of C870 characterize this same normal similarity.

### Matrix orders and separate similarities

At each fixed \(k\) spectral integration sends a simple matrix to its constant blocks over the orthogonal partition.
The modulus law is the corresponding mixture of normalized matrix laws.
For measurable entries one may take pointwise almost everywhere simple approximations on common finite partitions.
Entrywise convergence in measure suffices at this fixed order.
Testing against bounded continuous functions gives equality of the limiting modulus laws, hence equality of all Borel tails even at atoms.
Here the scalar side uses dominated convergence, and the operator side uses continuous calculus in measure and convergence of the traces of uniformly bounded elements, as in the [sequential spectral convergence check](Yin_R_A0824_v1.md#sources-and-limits).
For \(0\le h_n\le1\) and \(0<a<1\),
\[
 \int h_n\,d\mu_T\le a+\mu_T(h_n>a),\qquad
 \nu(h_n>a)\le a^{-1}\int h_n\,d\nu .
\]
This transfers vanishing integrals of the normalized tail functions by absolute continuity, with the reverse transfer when \(\nu\ll\mu_T\).

Write \(D_X(t)\) for the singular tail in the current normalized matrix algebra and \(U=I_k\otimes S\).
The rank decomposition of C868 gives, for \(K\ge1\),
\[
 D_{U X U^{-1}}(s)
 \le D_U(K)+D_X(s/K^2)+D_{U^{-1}}(K).
\]
Indeed the retained product has norm at most \(s\) and telescoping the discarded factors costs at most the sum of their normalized ranks.
The two outside tails are independent of \(k\), and the same bound holds with \(U\) inverted.
Choosing \(K\) before taking the sequence limit proves the assertions for varying matrix orders.
Conversely a \(\mu_T\)-null set of positive \(\nu\)-mass has an indicator approximable in both measures by one polynomial sequence using the average law.
Its evaluations tend to zero by (2) at \(\mu_T\), while scalar convergence to zero fails for \(\nu\).
Order one already detects this obstruction.

For distinct indices apply C869 first with intertwiner \(T_i\) for \(T_j\), then with \(E_{T_j}(B)\) for \(T_i\).
This gives commutation of all coordinate idempotents.
Within each coordinate products of signs remain signs, and each family is bounded in measure by conjugating its orthogonal realization back.
At most \(d\) factors remain after regrouping, giving one uniform tail bound by C868.
The finite subgroup argument and C873 give one orthogonalization.
C870 supplies the singleton commutant equality from each separate similarity, so its argument makes each coordinate bounded normal under this same orthogonalization.

### Disk example and source scope

The invariant first coordinate has trace \(1/2\), and both normalized corners have the area law.
[CDSZ20 v3, Theorem 6.7 (20)](../literature/CDSZ20/Yin_U002.md#cdsz20-u002) gives their equally weighted mixture.
The formula for polynomial evaluation follows from \(N^2=0\).
For \(0<r<\infty\), averaging the logarithm of each linear factor gives the asserted circle inequality outside finitely many radii by the convergent logarithm series.
Convexity of the exponential and radial integration give the disk mean bound for every such \(r\), including \(r<1\).
On an intermediate compact disk a single positive radius works for all centers.
Cauchy's estimate on the smaller disk controls derivatives, also for the essential supremum bound by continuity.
The omitted annuli have arbitrarily small area, which bounds the normalized trace loss.

For the other sequence write \(\delta_n>0\) for the least margin of the enlarged rectangles.
Uniform error \(o(\min(1,\delta_n))\) gives derivative error \(o(1)\) by Cauchy's estimate at radius \(\delta_n/2\).
The values on the original rectangles are bounded by their maximal diameter plus that approximation error.
Their discarded area tends to zero, giving the limit \(N\), whose modulus has mass \(1/2\) at one.
This verifies failure of (1) for the very same operator.

I accept the recorded external statements at the indicated uses, including GW25 published Theorem 2 and preprint Theorem 2.1, FK86 §§1.2 and 1.4–1.5, and CDSZ20 v3 (20) with normalized corners.
I found no unresolved source issue at these uses.
I used the linked source inspections without a new audit of the original proofs.
I compared [R824](Yin_R_A0824_v1.md#finding), [R825](Yin_R_A0825_v1.md#finding), [R826](Yin_R_A0826_v1.md#finding), [R828](Yin_R_A0828_v1.md#finding) and [R829](Yin_R_A0829_v1.md#finding) at the product estimate, covariance, bounded realization, resolvent center and invariant mean steps respectively.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0881_v1.md#statement) | All scalar and matrix implications, exact control laws, extension and closure, finite simultaneous similarity and the disk separation for every stated exponent. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0881_v1.md#argument) | Whole argument from unstarred density through the common realization, normalized matrix bounds and the disk separation. |
| [Finding](#finding) | [GW25](../literature/GW25/Yin_U001.md#gw25-u001) | Uniform polynomial approximation on both finite unions of rectangles. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Metrizable complete topological algebra for finite traces. |
| [Finding](#finding) | [C873](../../claims/Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization) | Criterion 1 using right invariant means for both sign groups. |
| [Finding](#finding) | [C870](../../claims/Yin_C_A0870_v1.md#decision-reviewed-integral-criterion) | Bound for normal images, equivalence of normal similarity with the conjunction of the two tests and use of the singleton commutants. |
| [Finding](#finding) | [C869](../../claims/Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Boolean identities, normal case, graph covariance for affiliated intertwiners and Brown laws in normalized corners. |
| [Finding](#finding) | [C868](../../claims/Yin_C_A0868_v1.md#common-cutoffs-and-weights) | Two-sided rank splitting under fixed and varying normalized traces. |
| [Finding](#finding) | [CDSZ20 U002](../literature/CDSZ20/Yin_U002.md#cdsz20-u002) | Formula (20) on the invariant half-trace corner of the disk operator. |
