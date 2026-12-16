---
author: Yin
---

# Recovering a column from ordered changes in a scalar channel

<a id="statement"></a>
## The tests on the array

Use the [ordinary sites and arrays](Yin_C_F0502_v1.md#statement) with strictly expanding coefficients over the field there and some active noise.
Use both orientations of the ordinary operator
\[
       L=M_{O,O}-K,\qquad
       \operatorname{ran}K,\operatorname{ran}K^*
                      \subseteq\mathcal J\otimes\mathbb C^q .
\]
For the transpose use conjugated site ranges.
In both orientations use the first channel at a site for scalar observations and the [regular charts](Yin_C_F0492_v1.md#statement) for algebraic expressions.
Write
\[
     b=\log n,\quad g=n/b^6,\quad \gamma=1/2500,\quad
               D_1=n^\gamma D,\quad D^+=n^\gamma D_1
\]
for a disk \(D\) with \(D^+\) inside the chart.
The scalar channel will be used for [the almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

There are sites \(V_0\subseteq O\setminus A\), chosen using just the diagonals and edges meeting \(A\cup T\) in the order of the ordinary site construction, with \(n-|V_0|=o(n)\) at a deterministic rate on the site size event.
The next assertions are valid almost surely eventually for fixed choices of the tests, on compact regular charts off finitely many additional base points.

* Suppose \(|J|\) is bounded by a fixed constant and \(J\subseteq V_0\).
  If \((Ly)_{O\setminus J}=0\), then
\[
                                  \|Ly\|\le n^4\|y\| .                  \tag{1}
\]
  All channels at the indicated sites are allowed as sources.
* Take any fixed \(0<\kappa,\eta<1\).
  Use the ordinary visibility estimate at fraction \(\kappa\) also with residual sources in \(J\).
  For each orientation there is one set \(S\subseteq O\) of at most \(\epsilon n\) sites for any fixed \(\epsilon>0\) such that the following implication holds for any \(J'\subset O\) of at least \(\eta n\) sites and \(U\subseteq\mathbb C^{J'}\) a subspace.
  There is a level-independent subspace \(U'\subseteq(\mathbb C^q)^O\) of dimension at most \(C n^{1/10}\dim U\) with
\[
  \operatorname{dist}(y,(\mathbb C^q)^S+U')
  \le e^{C b^2}
   \left(\operatorname{dist}(M_{O,O}y,\mathcal J\otimes\mathbb C^q)
       +\operatorname{dist}((y_{l1})_{l\in J'},U)\right)                \tag{2}
\]
  simultaneously for all \(y\) and all levels of the compact chart.
  In the transposed test replace \(M\) and the range accordingly.
  Use spaces on subsets extended by zero.
  The finite exclusions are independent of \(\epsilon\).

These are Borel tests on the original arrays, with Borel choices of \(S\).
In (1) it suffices to impose the input norm and site tests below, and in visibility one can use the following sufficient version for any fixed bound on the number of sources.
Require the residual on \(O\setminus J\) of an isometry under \(M_{O,O}\) to have distance at most \(e^{-b^4}\) to the restriction of \(\mathcal J\otimes\mathbb C^q\).
Require then the visibility conclusion for this isometry.
All these tests may be included in an event **before** applying the selection below, even without single-size tail bounds on their failures.

<a id="selection"></a>
## Simultaneous choices at many centers

Use the [marks](Yin_C_F0441_v1.md#statement) on one specified color with scalar coefficient one there, with weights \(d_{il}\).
Use \(V=V_0\) or \(V_0\) minus one specified site.
For this assertion condition on all data outside the marks within \(V\), with the independent product law on those marks.
Assume \(|V|\ge0.9n\) and the eligible cut bound there with fraction \(s/100\) for fixed \(0<s<1\).
Use any event \(\mathcal F\) on the product space.
At each center \(i\in V\) give members of the event scores and a permitted relation for ordered pairs in each fiber fixing the entries off its star, under the [random label assumption (1)](Yin_C_F0471_v1.md#statement).
Equality of a member with itself is permitted.
Use any fixed alphabet size and uniform matching error \(o(1)\) for forbidden pairs.

For any fixed \(B\ge1\) there are a packet size \(k\), a fraction \(\theta>0\) and visibility and recovery fractions \(\kappa,\eta>0\) independent of the chart and array, such that except with conditional probability at most \(n^{-B}\), each member of \(\mathcal F\) has the following property for any set of at least \(sn\) centers in \(V\).

There are at least \(2\theta n b_n\) distinct ordered marks \(i\to l\) from these centers to leaves on the other side of one bipartition of \(V\), all in the same direction across the partition.
For each such mark there are two alternatives in \(\mathcal F\), changing only this center's star, with score there at least the member's score and permitted from it.
In row \(i\) of the chosen color the first alternative minus the second has entries given by
\[
            d_{il} e_l+\sum_{v\in U_*\setminus\{l\}}\beta_v d_{iv}e_v ,
       \qquad  \beta_v\in\{-1,0,1\},\quad |\operatorname{supp}\beta|\le2k .             \tag{3}
\]
Here \(e_l\) denotes a coordinate vector, all terms used are eligible and there is one common pool \(U_*\) of at most \(n^{1/100}\) leaves.
For the column use reversed weights.

<a id="recovery"></a>
## From two scalar coordinates to the original equations

At the same member assume the array tests above at these fractions.
The following consequence holds simultaneously with the preceding choices, also for the transpose.
Use any two-column matrix \(Z\) on the ordinary coordinates with polynomial entries on the sheet of degree \(O(n)\) with fixed constant, bounded in norm by \(e^g\) on \(D\).
Let \(Y_i=(Z_{i1,1},Z_{i1,2})^{\mathsf T}\).
At some \(\sigma\ge n/(4b^3)\) assume that on at least \(\theta n b_n\) of (3) one has
\[
        \sup_{D_1}
           \left|Y_i\wedge
             \left(Y_l+\sum_{v\ne l}\beta_v(d_{iv}/d_{il})Y_v\right)\right|
                                                          \le e^{-\sigma} .        \tag{4}
\]
Use the determinant for the wedge and reversed weights for the transpose.
Consider points in \(D\) where, with a bounded number of sites \(J\subseteq V_0\),
\[
        s_{\min}(Z)\ge e^{-g/4},\qquad
        \|(LZ)_{O\setminus J}\|\le e^{-\sigma+g}.
\]
For any individual columns \(y\) of \(Z\) having also \(\|Ly\|\le e^{-\sigma+g}\) at such points, one has
\[
        \operatorname{dist}(y,(\mathbb C^q)^S+V')\le e^{-\sigma+12g}                 \tag{5}
\]
outside a set of relative area \(O(n^{-\rho})\) measured against \(D\), with some fixed \(\rho>0\).
Here \(V'\) is one fixed space for the test with \(\dim V'\le n^{3/20}\).
Different pairs or disks may use separate such spaces.
In particular only one column need have small residual at the sources.
The same assertion holds for a single regular point, using point values and with no loss of points.

<a id="labels"></a>
## The two response tests on sheets

For clarity the [two ordered response tests](Yin_C_F0473_v1.md#statement) apply on the same charts with all polynomial hypotheses changed to polynomial expressions in the generators of degree \(O(n)\).
The matrix order may be any \(O(n)\).
They give the required random labels on the regular members of a star when the assumptions of that result hold.
One can use a separate label for all remaining members and permit all ordered comparisons between these remaining members.
Mixed comparisons can then be forbidden.

Indeed the [matching proof](Yin_C_F0473_v1.md#proof) uses only corner differences and pointwise algebra after obtaining lower bounds at the sampled point on three specified members.
Use (2) on the regular charts with annuli for \(D_1,D^+\), loss \(n/b\), for the nine scalar expressions there.
The [response equations](Yin_C_F0473_v1.md#responses) need no change since they use inverses only away from poles and the increments are constant.
In the [last transfer](Yin_C_F0473_v1.md#transfer) each retained test is a product difference of degree \(O(n)\) in the generators.
Use (1) on the regular charts on the same fixed positive probability event after fixing the exceptional axes.
The added logarithmic error is \(o(n)\) uniformly, independent of the score.
The pointwise matching and transfer thus have the same conclusion, including the common set of at most twelve exceptions.

<a id="proof"></a>
## Array estimates and choice of sites

Choose deterministic \(r_n\to\infty\) sufficiently slowly that \(r_n|T|=o(n)\) on the site size event.
Remove from \(O\setminus A\) sites with
\(\|\pi_{\mathcal J} e_i\|>1/(2\sqrt{r_n})\), at most \(4r_n\dim\mathcal J=o(n)\).
The remaining set is \(V_0\).
For vectors supported on at most \(r_n\) such sites the projection onto the correction range has norm at most half the original norm, by Cauchy–Schwarz in each channel.
This is unchanged by conjugation.
The zero-diagonal parts of all inputs have norm at most \(n^2\) eventually almost surely by their expected squared Hilbert–Schmidt norms \(O(n)\) and summability.
Thus \(\|M_{O,O}\|\le n^3\) eventually by the site and compactness conditions.
Apply the complementary projection to \(Ly\) for (1).

In the [ordinary visibility proof](Yin_C_F0502_v1.md#spread) one uses the correction only through a representation by values at \(T\) off the sources and the bound on the remaining residual.
The proposed distance test suffices since projecting onto the restricted range gives precisely such values, linearly over the frame.
Equation (2) follows by the [partial recovery estimate](Yin_C_F0495_v1.md#statement) with the sole nonzero copy in the first position, then projecting the resulting space back to that copy.
Choose its coordinate parameter less than \(\epsilon/2\).

For measurability of (2) one can test all \(J'\) and all possible dimensions, using compact Grassmannians for the subspaces with these dimensions and a finite union for the allowed dimension of \(U'\).
For each fixed \(S\), impose the inequality over the compact chart and the unit sphere, then existence of \(U'\) for each \(U\).
These are closed conditions in the matrix data treating the range projections as given, by compactness for the existential step and intersection for the universal steps.
The range projections are Borel in the data by rank strata.
Use the first eligible \(S\) in a fixed list with fallback to the empty set.
Likewise a failure of the visibility test at a fixed size uses weak inequalities on compact sets of frames, unit functionals and levels for a finite list of site sets and widths, again with Borel range projections.

<a id="packets"></a>
## Retaining enough comparisons

Divide \(V\) into halves by index.
In each direction keep as centers only sites with at least \(n/10\) eligible neighbors in the opposite half.
This omits fewer than \(sn/100\) on either side by the cut hypothesis.
For each direction condition on all remaining marks outside these rows across the partition, using only the eligible cross edges in them.
The event, labels and order restrict to this product space since each change fixes everything off its star.
All but fewer than \(sn/100\) additional centers in each direction have marked degree between \(b_n/20\) and \(2b_n\) on these edges except with probability \(O(e^{-c n b_n})\).
Indeed each row violates the bounds with probability \(O(e^{-c' b_n})\) by independent Bernoulli concentration, the rows are independent, and at most \(2^n\) subsets need testing.

Use [ordered packets](Yin_C_F0497_v1.md#statement) with exponent \(B+4\), one part and one packet, \(\xi=1/100\), and neighbor fraction \(1/10\).
This chooses a fixed \(k\).
To use the random labels of alphabet size at most \(M_*\), take
\(\lfloor b/\log(M_*+1)\rfloor\) independent copies on each fiber, independently of the marks and their order.
The resulting lists have at most \(n\) values.
For a given member, forbidden ordered comparisons from it within \(2k\) changed edges at one center number at most \(n^{O(k)+1}\).
The probability that any such comparison has matching lists is at most this count times
\(o(1)^{\lfloor b/\log(M_*+1)\rfloor}\), below \(n^{-B-4}\) eventually.
Average over the member and apply the packet result conditionally on the lists.
This gives existence of the required comparisons in the mark space alone, since a successful ordering and lists give actual permitted alternatives.
Each complete packet has one original distinguished mark.
At each retained center there are at least \(b_n/(40 k)\) complete packets for large \(n\).
At least \(sn/4\) such centers from the prescribed set occur in one direction.
Take \(\theta=s/(400k)\).
The packet differences give (3) with one pool for that direction.

<a id="wedge"></a>
## Observing a positive fraction of the leaves

On each eligible edge prescribe all coefficient vectors in (4) with at most \(2k\) other eligible leaves and all signs, taking negatives of their coefficients in the subtraction convention.
The menu size is at most \(n^{O(k)}\) and the weights are fixed before these marks.
Use the [recovery of all coordinates](Yin_C_F0522_v1.md#statement) on both rows and reversed weights, with \(d=2,\ \xi=\lambda=1/100,\ A=6\), the chosen \(\theta,\gamma\), and \(D_1\) as the larger disk.
This fixes \(\kappa,\eta,\rho\).
Take a union over the two directions across the partition as well.
All failure probabilities together are bounded by \(n^{-B}\) for large \(n\).
Use \(Y_l=0\) on sites outside \(O\) if needed and \(a_i=(-Y_{i,2},Y_{i,1})^{\mathsf T}\).

At a point in the recovery test orthonormalize \(Z\) by right multiplication by \((Z^* Z)^{-1/2}\).
The remaining residual off the sources has norm at most \(e^{-\sigma+5g/4}\le e^{-b^4}\).
A unit linear functional on the \(a_i\) uses the first channel of a unit combination of the original two columns, whose coefficient norm in the orthonormal frame is at least \(e^{-g/4}\).
Visibility gives modulus above \(e^{-g/4-b^3}>e^{-g/2}\) outside fewer than \(\kappa n\) sites for each such functional.
No separate orthonormalizations need to be regular in the level.
Thus (4) gives \(O(n^{2/100})\) families covering these points with the stated area loss.
For each family the first channels of **both** columns on a fixed \(J'\) of at least \(\eta n\) sites are within \(e^{-\sigma+10g}\) of one fixed space of dimension at most \(n^{2/100}\).

Use (2) on every family and sum their additional spaces.
Their total dimension is \(O(n^{14/100})\le n^{3/20}\).
Each column with small full residual has first distance on the right of (2) at most \(e^{-\sigma+g}\), giving (5).
At one point use the point version of the same recovery result.

## Current assessment

[Selected decision](#decision-packets-reviewed)

## Assessment history

### Decision packets-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:30 |
| status | open |
| reason | The ordered packet and label estimates can be applied on the same conditioned graph as the two-coordinate recovery. The source and observation tests use only the original arrays. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Array tests](#statement) | Ordinary and transposed tests, common axes, forces and measurability. |
| argument | [Ordinary sites](#proof) | Proof of the array assertions. |
| support | [Ordered alternatives](#selection) | Permitted comparisons and marked pairs for arbitrary events. |
| support | [Two-column test](#recovery) | Area and point implications, including one column with source residuals. |
| support | [Algebraic labels](#labels) | Both response estimates and their transfer on sheets. |
| support | [Selection proof](#packets) | Product restriction, label lists and ordering. |
| support | [Recovery proof](#wedge) | Direction spread, recovery on leaves and dimension bound. |
| dependency | [Ordinary sites and arrays](Yin_C_F0502_v1.md#statement) | Model, selection of sites, orientations and visibility. |
| dependency | [Regular charts](Yin_C_F0492_v1.md#statement) | Charts, degree and annulus estimates. |
| support | [The almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Eligible edges, candidate weights and marks. |
| dependency | [Random label assumption (1)](Yin_C_F0471_v1.md#statement) | Label assumption for ordered comparisons. |
| dependency | [Two ordered response tests](Yin_C_F0473_v1.md#statement) | Statement extended to algebraic expressions. |
| dependency | [Matching proof](Yin_C_F0473_v1.md#proof) | Three sampled members, corner tests and matching. |
| dependency | [Response equations](Yin_C_F0473_v1.md#responses) | Pointwise identities and the two response bounds. |
| dependency | [Last transfer](Yin_C_F0473_v1.md#transfer) | Fixed exceptions and the two smaller-disk tests. |
| dependency | [Ordinary visibility proof](Yin_C_F0502_v1.md#spread) | Restricted correction range in the visibility proof. |
| dependency | [Partial recovery estimate](Yin_C_F0495_v1.md#statement) | Fixed axes, one observed copy and selectable observations. |
| dependency | [Ordered packets](Yin_C_F0497_v1.md#statement) | Packets in a shared pool, order and failure estimate. |
| dependency | [Recovery of all coordinates](Yin_C_F0522_v1.md#statement) | All first-channel coordinates on fixed leaf sets. |

### Decision packets-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:37 |
| status | proved |
| reason | The inspection confirms the uniform choices on the remaining marks. For compactness take the additional space orthogonal to the coordinate axes by projection, and in the response estimates apply the same annulus bound also to the common cofactor or the thirteen product differences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Array tests](#statement) | Ordinary and transposed tests, common axes, forces and measurability. |
| argument | [Ordinary sites](#proof) | Proof of the array assertions. |
| support | [Ordered alternatives](#selection) | Permitted comparisons and marked pairs for arbitrary events. |
| support | [Two-column test](#recovery) | Area and point implications, including one column with source residuals. |
| support | [Algebraic labels](#labels) | Both response estimates and their transfer on sheets. |
| support | [Selection proof](#packets) | Product restriction, label lists and ordering. |
| support | [Recovery proof](#wedge) | Direction spread, recovery on leaves and dimension bound. |
| dependency | [Ordinary sites and arrays](Yin_C_F0502_v1.md#statement) | Model, selection of sites, orientations and visibility. |
| dependency | [Regular charts](Yin_C_F0492_v1.md#statement) | Charts, degree and annulus estimates. |
| support | [The almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Eligible edges, candidate weights and marks. |
| dependency | [Random label assumption (1)](Yin_C_F0471_v1.md#statement) | Label assumption for ordered comparisons. |
| dependency | [Two ordered response tests](Yin_C_F0473_v1.md#statement) | Statement extended to algebraic expressions. |
| dependency | [Matching proof](Yin_C_F0473_v1.md#proof) | Three sampled members, corner tests and matching. |
| dependency | [Response equations](Yin_C_F0473_v1.md#responses) | Pointwise identities and the two response bounds. |
| dependency | [Last transfer](Yin_C_F0473_v1.md#transfer) | Fixed exceptions and the two smaller-disk tests. |
| dependency | [Ordinary visibility proof](Yin_C_F0502_v1.md#spread) | Restricted correction range in the visibility proof. |
| dependency | [Partial recovery estimate](Yin_C_F0495_v1.md#statement) | Fixed axes, one observed copy and selectable observations. |
| dependency | [Ordered packets](Yin_C_F0497_v1.md#statement) | Packets in a shared pool, order and failure estimate. |
| dependency | [Recovery of all coordinates](Yin_C_F0522_v1.md#statement) | All first-channel coordinates on fixed leaf sets. |
| review | [Independent review](../audits/reviews/Yin_R_F0527_v1.md#finding) | All array and conditional assertions, including Borel choices, both ordered comparisons, point and area tests. |
