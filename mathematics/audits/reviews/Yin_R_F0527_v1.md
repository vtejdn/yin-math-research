---
author: Yin
---

# Independent review of ordered changes and recovery through one scalar channel

## Finding

At 2026-12-16T03:33 UTC I independently checked the full [F0523 v1 candidate](../../claims/Yin_C_F0523_v1.md#decision-packets-candidate) dated 2026-12-16T03:30 UTC for Yin.
I was an isolated Codex reviewer with no role in developing the proof.
I formed my findings from the candidate, the Task scope, the necessary mathematical inputs and the applicable rules before consulting the reviews of the inputs.
I received no development dialogue, strategy notes or proposer defenses.

The argument establishes the array tests, ordered choices, response labels on the sheet and the conditional recovery bound (5) in both orientations.
The probability bound concerns failure with membership in the specified event under the remaining product law.
The array tests may enter that event without a failure rate at each size.
The application still requires the wedge, least singular value and residual hypotheses for the chosen columns.
This finding does not assess Task completion.

### Ordinary sites and measurable tests

The projection onto the site range has trace at most the fixed number of colors times \(|T|\).
Its diagonal thus permits the stated deterministic rate of deletion using only the revealed cross entries.
On at most \(r_n\) retained sites the sum of the squared projected coordinate norms is at most \(1/4\).
The projection \(P\) including channels consequently has norm at most \(1/2\) on that support, also after conjugation.
For a source supported there,
\[
 \tfrac{\sqrt3}2\|Ly\|\le \|(I-P)Ly\|=\|(I-P)M_{O,O}y\|.
\]
Each zero-diagonal norm exceeds \(n^2\) with probability at most \((n-1)n^{-4}\).
The ordinary diagonal bound and compact coefficient bounds then give (1) eventually, including under arbitrary cross-size coupling.

Projection on the restricted correction range gives a linear choice of correction on a frame, with a linear lift to values at \(T\) and no norm cost required for the lift.
In F0502 the first range of the exterior estimate misses the sources because they avoid \(A\), and the second can absorb them since their number is bounded.
The trace argument after restriction also permits the extra columns at \(J\).
This proves the sufficient visibility test even without a prescribed operator \(K\).
For (2), inserting \(y\) in the first copy in F0495 gives exactly the first-channel observation and the same correction distance.
Projection back to that copy is contractive.
The omitted set \(T\) fits any fixed positive allowance eventually.
Taking the enlargement parameter below \(\epsilon/2\) and the dimension exponent \(1/10\) gives one \(S\) per orientation before \(J',U\), with the finite exclusions independent of the enlargement parameter.

In the compactness argument take the Grassmannians for \(U'\) in the orthogonal complement of the coordinate space on \(S\).
Projecting any witness there preserves the sum and cannot increase dimension.
This makes the distance continuous even where an unrestricted sum of two subspaces could drop dimension.
For fixed \(S,J',U\) and range projections the universal inequalities are closed, and projecting out that compact witness gives a closed condition for each allowed dimension.
Finite union over dimensions and intersection over \(U,J'\) preserve closedness.
The first admissible \(S\) is Borel since the range projections, including the restricted ones, are Borel on rank strata.
Visibility fails by weak inequalities on compact frames, functionals and levels for one of finitely many site choices and widths.
Even a direct failure test for (1) can use unit \(y\), \(\|K\|\le m\) and excess at least \(1/m\) for some integer \(m\).

### Ordered choices

The choice of \(V_0\) precedes all marks internal to it.
With one color of coefficient one the two weights are conjugate and nonzero.
Each opposite half has size at least \(0.45n-1\), so \(sn/100\) deficient centers on one side would contradict the required cut density \(0.4\).
In either direction the retained rows use disjoint unordered pairs and still have the product law after the other marks are fixed.
Their means lie in \([b_n/10,b_n]\).
For a row count \(X\) of mean \(\mu\), \(\mathbb E e^{tX}\le\exp(\mu(e^t-1))\) at \(t=\pm\log 2\) gives both stated exponential tails.
Independence and the \(2^n\) subset bound absorb the cost of testing for \(sn/100\) bad rows since \(b_n\to\infty\).

After choosing \(k\) by F0497, the repeated labels can be drawn for all finite fibers before drawing the member or its ordering.
Conditional on the labels the alphabet has size at most \(n\) and the event and scores concern unordered marks.
For each fixed base at most \(n\sum_{j=0}^{2k}\binom nj\) comparisons need testing.
The uniform collision error raised to \(\lfloor b/\log(M_*+1)\rfloor\) beats each fixed inverse power, so averaging over bases costs no factor for their number.
Each packet replacement changes at most \(2k\) indicators relative to the base.
Thus success of both tests supplies actual permitted alternatives, allowing the auxiliary draws to be discarded.
The good rows and packets work before the set of centers is specified.
One side supplies at least \(sn/4\) good centers, each with at least \(b_n/(40k)\) distinct distinguished marks.
Their product exceeds \(2\theta n b_n\) for \(\theta=s/(400k)\), with one pool for that side.

### Response labels

Corner differences of the scaled adjugate give the coefficients of \(df,dg\) as expressions of degree \(O(n)\).
For the ordered pair and maximal reference the nine lower tests use F0492 (2) on \(D_1,D^+\).
The same estimate with log loss \(n/b\) applies to \(dD_i\) in the first usability test or to each of the thirteen product differences
\[
 (df_i^0)(dg_i^p)-(dg_i^0)(df_i^p)
\]
in the second, using their lower bounds at the specified point of \(D_1\).
All these degrees remain \(O(n)\) and the relative estimates are independent of the score.
The common cofactor and rank-four corner bounds in F0473 give matching error \(e^{o(n)}\sqrt{e^{-t}|dD_i|}\) after at most eight deletions for the pair.
The change identities are pointwise away from a null set of poles and zeros of the required denominators.
When \(|dD_i|\ge e^{-2\delta n}\), division by \(|D_i|\) costs at most the stated loss \(\delta n\) in the resulting exponent relative to \(-t/2\).
Otherwise the first usability test is excluded on the sampling event, and one of thirteen separating axes survives the four further deletions.
The separation \(e^{-t/2+\delta n-o(n)}\) dominates the matching error, including when \(dD_i=0\).
Thus the two substitutions give both response bounds on the same axes.

If a forbidden pair had collision probability bounded away from zero along a subsequence, fixed \(m\) would leave a uniformly positive probability with one exceptional set at each size.
Each response expression still has degree \(O(n)\) by constancy of the changes.
F0492 (1) adds \(O(n^{1-c})=o(n)\) on \(D_1\), within the remaining \(\delta n\) slack even at unbounded score.
The label construction uses only finite comparisons at the sample with fixed tie breaks and defaults.
A separate symbol for the remaining members makes mixed collisions impossible.

### Recovery and dimensions

For either direction and either weight orientation all signed lists of at most \(2k\) other leaves give at most \(n^{O(k)}\) coefficient vectors per edge before marking.
Their negative signs in F0522 give exactly (4) by the bilinear pairing with \((-Y_{i,2},Y_{i,1})^{\mathsf T}\).
The common pool and the test data can then depend on the marks.
The four graph bounds and the two packet and degree estimates fit \(n^{-B}\) eventually, without independence between directions.
The fractions in F0522 can be fixed independently of the chart and the degree constant.

Write \(Z=QH\) with \(H=(Z^*Z)^{1/2}\).
At the indicated points \(\|H^{-1}\|\le e^{g/4}\), so the residual of the isometry \(Q\) off the sources is at most \(e^{-\sigma+5g/4}\le e^{-b^4}\).
Each unit functional on the directions gives the first channel of \(Zc\) for a unit \(c\).
Since \(\|Hc\|\ge e^{-g/4}\), applying visibility to \(QHc/\|Hc\|\) gives the required spread as \(b^3<g/4\) eventually.
This normalization is used only at a point.
The algebraic test uses the original entries on \(D,D_1\), with the row norms bounded by \(e^g\) on \(D\).

F0522 gives both observations in the same space on each family and measures the total exception against \(D\).
Only the column being recovered needs a full residual bound, since its correction distance is then at most \(e^{-\sigma+g}\).
Equation (2) gives error at most \(e^{Cb^2}(e^{-\sigma+g}+e^{-\sigma+10g})\le e^{-\sigma+12g}\).
The sum of the extra spaces over all families has dimension \(O(n^{2/100+1/10+2/100})\le n^{3/20}\), paying for \(S\) once.
The point version uses one family with no area exception.

### Sources and scope

I checked the unchanged input coverage for [ordinary sites](Yin_R_F0506_v1.md#finding), [partial recovery](Yin_R_F0499_v1.md#finding), [marks](Yin_R_F0445_v1.md#finding), [packets](Yin_R_F0501_v1.md#finding), [annular sampling](Yin_R_F0496_v1.md#finding), [ordered responses](Yin_R_F0477_v1.md#finding) and [simultaneous recovery](Yin_R_F0526_v1.md#finding).
F0471 supplies only the collision hypothesis.
I found no unresolved source identification or external input in the new steps and did not re-audit external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Array tests](../../claims/Yin_C_F0523_v1.md#statement) | All hypotheses, (1)–(2), orientations, Borel tests and order of choices. |
| [Finding](#finding) | [Array argument](../../claims/Yin_C_F0523_v1.md#proof) | Site deletion, projection, restricted residuals, one copy and compactness. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0523_v1.md#selection) | Entire conditional probability assertion, ordered alternatives and pool in (3). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0523_v1.md#recovery) | Full implication (4)–(5), sources, common space, disk and point. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_F0523_v1.md#labels) | Both responses on sheets, all lower tests, transfer and mixed comparisons. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_F0523_v1.md#packets) | Conditioning, degree estimates, repeated labels, simultaneous counts and probability. |
| [Finding](#finding) | [Wedge argument](../../claims/Yin_C_F0523_v1.md#wedge) | Prescribed menus, spread, area, dimension and precision in both orientations. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Model, correction ranges, visibility, exclusions and both orientations. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_F0492_v1.md#statement) | Degree convention and both transfers (1)–(2) at unrestricted heights. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application only. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Single-color product representation, eligible cuts and reversed weights. |
| [Finding](#finding) | [Ordered labels](../../claims/Yin_C_F0471_v1.md#statement) | Fiberwise collision assumption (1) only. |
| [Finding](#finding) | [Responses](../../claims/Yin_C_F0473_v1.md#statement) | Meromorphic model, uniform assumptions, usability, scores and common exceptions. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0473_v1.md#proof) | Maximal reference, cofactor, deletions and matching after sampling. |
| [Finding](#finding) | [Change identities](../../claims/Yin_C_F0473_v1.md#responses) | Both pointwise substitutions, lower tests and remaining axes. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0473_v1.md#transfer) | Fixing the exceptions, polynomial expressions and score-independent loss. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0502_v1.md#spread) | Dependence on a correction lifted only off the sources. |
| [Finding](#finding) | [Partial observation](../../claims/Yin_C_F0495_v1.md#statement) | First-copy restriction, omissions, common axes and dimension exponent. |
| [Finding](#finding) | [Ordered grids](../../claims/Yin_C_F0497_v1.md#statement) | One part and one packet, ordering, common leaves and failure bound. |
| [Finding](#finding) | [All coordinates](../../claims/Yin_C_F0522_v1.md#statement) | Two coordinates, one direction per center, adaptive data, constants, families and point. |
