---
author: Yin
---

# Preparing a small transpose defect before revealing the remaining edges

<a id="statement"></a>
## A single preparation valid at every numerical scale

Use the [independent Hermitian arrays and strict algebraic coefficients](Yin_C_F0502_v1.md#statement) there, under (L-off) and (D-trunc) with any coupling across sizes.
Let \(q\) be the channel size and write
\[
           M=I_n\otimes A_0+\sum_{j=1}^g W_j\otimes A_j,\qquad
           M+M^{\mathsf T}=\sum_{\nu=1}^a b_\nu F_\nu .
\]
Here \(b_\nu\) is a fixed complex vector space basis of the span of the entries of all \(A_j\), including \(A_0\), in the fixed field.
The \(F_\nu\) are numerical symmetric matrices of order \(qn\).
Take any deterministic integers \(r_n\ge0\), \(r_n=o(n)\), and let
\[
                    \epsilon=\max_\nu s_{r_n+1}^\downarrow(F_\nu)       \tag{1}
\]
in decreasing order with zero padding.
This is the actual sample value, with no restriction on its rate, including zero.
The construction below does not need to know it when selecting sites.

There is a choice of ordinary sites \(O=T^c\), with the initial interval \(A\), satisfying the ordinary estimates of the cited result and preserving the indicated revelation order.
In particular \(A,T\) have size \(o(n)\), the size tests have deterministic rates with failure \(O(n^{-B})\) for each fixed \(B\), and the edges within \(O\setminus A\) keep their independent laws after the preparation and exposure of the edges touching \(A\cup T\).
There is an ordinary site space \(\mathcal D\) of dimension \(o(n)\), containing
\[
         \mathcal J+\overline{\mathcal J},\qquad
                      \mathcal J=\sum_j\operatorname{ran} W_{j,O,T},
\]
with the following properties.
The space can use the entire sample and is independent of the algebraic level.
On the size events, except for further failures of probability \(O(n^{-4})\), on each compact regular patch
\[
         \|(\pi_{\mathcal D^\perp}\otimes I_q)
                       (M_{O,O}+M_{O,O}^{\mathsf T})\|\le C n\epsilon .   \tag{2}
\]
One may subtract from \(M_{O,O}\) any correction with both column range and transpose column range in \(\mathcal D\otimes\mathbb C^q\) in (2).

The [homogeneous polynomial estimate](Yin_C_F0539_v1.md#statement) holds with \(\mathcal J\) enlarged to \(\mathcal D\), with the same bounds, fixed-width and fixed-degree quantifiers, allowed sources, and almost-sure exceptional area conclusion.
One may take \(\mathcal D=\overline{\mathcal D}\).
For example this applies to an isometry of solutions of the original and transposed ordinary equations together, whenever their combined residual modulo the enlarged space off the sources is small enough.
This enlargement concerns the polynomial estimate only.
In the original singular tail, force and recovery estimates keep their original correction and exposure requirements.

If \(A_d=e_1e_1^{\mathsf T}\), use the [two-candidate construction](Yin_C_F0441_v1.md#statement) on this color.
One can retain a graph of eligible edges on which the same independent marks can be used, satisfying
\[
                 |d_{il}+d_{li}|\le C\epsilon                          \tag{3}
\]
simultaneously for all retained edges, with the same probability qualification as (2).
In fact the right side can use a deterministic number which is at most \(\epsilon\) on this event.
The graph is obtained from the original candidate data, including other colors, without reading the marks on retained edges.
It keeps the two lower cut estimates and both upper count estimates in the first two bullets of that construction with exponentially small failure for any fixed fraction.
No phase energy lower bound on this subgraph is asserted.

If \(\operatorname{rank}(M+M^{\mathsf T})\le h_n=o(n)\) over the field, for a prescribed deterministic sequence \(h_n\), then taking \(r_n=a h_n\) makes \(\epsilon=0\) on these sizes.
Indeed one can select \(a\) fixed regular evaluations at which the basis evaluation rows are independent, since no nonzero linear combination vanishes identically.
All evaluations of the matrix at such regular points have rank at most its field rank, by the minors.
Invert the evaluation matrix to obtain the asserted numerical rank bounds.
Thus the result includes a defect of small rank with arbitrarily large entries and without a specified deterministic range.
It is for the [unmodified array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Independent switches and a deterministic threshold

For each \(n\ge2\) take the least \(u\ge0\) for which \(\mathbb P(\epsilon\le u)\ge n^{-4}\).
It is finite, and \(\mathbb P(\epsilon<u)\le n^{-4}\).
Use independent copies of the off-diagonal data, keeping together the entire list of colors on one unordered edge.
Measure distances between the corresponding tuples \(((F_\nu)_{il})_\nu\) of \(q\)-square blocks by the largest operator norm.
Write \(p_{il}\) for the probability that the distance of two such copies exceeds \(2u\).
We claim
\[
              \min_{I\subseteq[n]}
                 \left(|I|+\sum_{i<l,\ i,l\notin I}p_{il}\right)=o(n).  \tag{4}
\]

Otherwise along a subsequence the minimum is at least \(\eta n\) for some \(\eta>0\).
The graph of pairs exceeding the distance threshold is an independent-edge graph.
For a small fixed \(\delta>0\) with \(2\delta<\eta/2\), the probability it has a vertex cover of size at most \(2\delta n\) is at most
\[
             \sum_{j\le 2\delta n}\binom nj \exp(-\eta n/2).
\]
Choose \(\delta\) so small that this is exponentially small, by the elementary bound \(\binom nj\le(en/j)^j\).
Except on this event a maximal matching has more than \(\delta n\) edges.
After revealing the two samples choose such a matching in fixed order.
Choose one version on every edge with independent fair bits, keeping the diagonal data fixed.
This still gives the original unconditional law.
Fix the bits outside the matching.

Any two assignments on the matching with \(\epsilon\le u\) differ on at most \(2 a r_n\) matching edges.
Indeed for each \(\nu\) the difference matrix has at most \(2r_n\) singular values strictly above \(2u\), by subtracting rank-\(r_n\) approximations.
Each changed edge contributes at least one such singular value for some \(\nu\), since the matching produces disjoint symmetric pairs of blocks and no other entries change.
Thus the successful assignments lie in one Hamming ball of radius \(2a r_n=o(n)\), if there are any.
Their conditional probability is exponentially small by the same binomial bound.
This contradicts the threshold probability and proves (4).

<a id="centers"></a>
## Replacing the off-diagonal blocks by fixed centers for the range estimate

Fix a minimizing \(I\) in (4).
Off \(I\) choose a deterministic tuple \(C_{il}\) on each edge such that
\[
      \mathbb P\!\left(\max_\nu\|(F_\nu)_{il}-(C_{il})_\nu\|>2u\right)
                                                             \le p_{il}.
\]
This follows by averaging over the second copy.
Let \(P\) be the set of endpoints of edges off \(I\) failing the test.
In particular \(P\cap A\) is determined by the edges touching \(A\) for any initial interval \(A\).
There are integers \(p_n=o(n)\) with \(|P|\le p_n\) outside probability \(O(n^{-B})\) for every fixed \(B\).
Indeed the edge count is a sum of independent indicators with mean \(o(n)\).
At each fixed positive fraction of \(n\) the exponential Markov bound with exponent one gives exponentially small failure, so one can decrease the fraction sufficiently slowly.

Form symmetric matrices \(D_\nu\) with the fixed centers in the indicated upper blocks, the original diagonal blocks outside \(I\), and zeros in all rows and columns touching \(I\).
These depend only on independent diagonal data and deterministic specifications.
On \(|P|\le p_n\) the difference from \(F_\nu\) compressed off \(I\) and extended by zero is a sum of a matrix supported on \(P\times P\) in sites and a matrix of norm at most \(2nu\), by the block row and column sums.
Consequently
\[
                 s_{r_n+q p_n+1}^\downarrow(D_\nu)
                                            \le\epsilon+2nu .
\]
Let \(\mathcal L\subset\mathbb C^n\) contain all site vectors in the \(q\) channel components of the first \(r_n+q p_n\) left singular vectors for all \(D_\nu\), and their conjugates.
Take precisely their span, using zero padding if necessary and Borel choices in ties.
It has deterministic dimension bound \(o(n)\) and is specified independently of the off-diagonal data.

For any \(T\supseteq I\) use on \(O=T^c\)
\[
       \mathcal D=\pi_O(\mathcal L+\mathbb C^P)
                               +\mathcal J+\overline{\mathcal J}.        \tag{5}
\]
The two approximation errors give (2) when \(u\le\epsilon\) and \(|P|\le p_n\), by bounding each \(b_\nu\) on the compact patch.
The use of the centers has only supplied the range in (5).
All ordinary equations and probabilities still use the original inputs.

For the mark assertion drop edges touching \(I\) and all candidate pairs on which either choice fails the center test.
On retained pairs the change of the upper block of \(M+M^{\mathsf T}\) is \((d_{il}+d_{li}) e_1 e_1^{\mathsf T}\).
The coefficient changes have norms at most \(4u\), which proves the deterministic version of (3) by evaluating at any one fixed regular point.
Since either candidate has conditional probability at least \(b_n/n\) for all large \(n\), the expected number of eligible edges lost off \(I\) is at most
\[
                               (n/b_n)\sum_{i<l,\ i,l\notin I}p_{il}
                                                    =o(n^2).
\]
All these retentions are independent over unordered edges.
The [eligibility margin](Yin_C_F0441_v1.md#sampling) before thinning is at least \(0.49\) on all but \(o(n^2)\) pairs.
Thus for any fixed fraction the expected retained count in every required ordered cut is at least \(0.48|I_1||I_2|\) for large \(n\), for the two cut sets \(I_1,I_2\).
Bounded independent concentration with weights at most two and a union over at most \(4^n\) cuts give the eligible lower bound.
Conditional independent mark concentration then gives the marked lower bound, with rate at least a constant times \(n b_n\) before the union.
Upper counts follow by domination.

<a id="sites"></a>
## Enlarged ordinary tests with summable exceptions

We give details justifying the almost-sure and polynomial conclusions, since the [earlier enlarged output theorem](Yin_C_F0419_v1.md#statement) by itself uses convergence in probability and a different visibility test.
Use the [two enlarged exterior estimates](Yin_C_F0419_v1.md#exterior) from its proof, with just the identity diagonal multiplier, the space \(\mathcal L\) above and the endpoint set \(P\).
Start with \(I\), the prescribed fixed initial interval if present, and the large diagonal sites from the ordinary construction.
The proof of those two estimates is for arbitrary stacked inputs on the zero-diagonal arrays, without a tuple or drift hypothesis.
In particular we do not need to turn the drift into an identity.

At fixed first-row fraction \(\sigma\) and sufficiently small fixed \(\theta\) use \(A=[\lfloor\sigma n\rfloor]\) and \(m=\lfloor\theta n\rfloor\).
Both estimates hold with exponentially small failure at these fixed fractions.
Indeed condition on the independent diagonal specifications, including \(\mathcal L\).
The [copied-row count](Yin_C_F0419_v1.md#direction) takes a fixed number of copies and pays for all supports with exponential room in both tests.
The additional real dimension \(2\dim\mathcal L=o(n)\) leaves that room, uniformly in the independent specifications.
The weighted cutoffs there fail on only deterministic \(o(n)\) rows or positions per good row in their respective tests.
The [exterior combination](Yin_C_F0419_v1.md#exterior) needs only these simultaneous tests, the [uniform leakage estimate](Yin_C_F0399_v1.md#proof) with exponentially small failure at each fixed tolerance, and an upper bound on the number of coordinate translations.
At each fixed positive fraction the count of such sites, as well as that of the initial sites, exceeds the fraction only with exponentially small probability, by (4) and independent bounded diagonal concentration.
The deterministic \(p_n\) bound can instead be charged separately with its stated failure probability.
The Gaussian combinations in that proof decide existence on a fixed sample and cost no additional exceptional event.
No conditioning on \(P\) was used in the copied-row tests.

Use the [ordinary schedule](Yin_C_F0502_v1.md#ordinary), taking the steps sufficiently slowly for the same size, diagonal and probability bounds, including \(1+c_\sigma^{-1}\le\log n\) and \(\theta(1+c_\sigma^{-1})\to0\) for the first exterior constant.
The second exterior constant and upper fraction stay fixed.
Choose the first admissible \(T\) in the enlarged first estimate using \(P\cap A\), since the first test uses output only on \(A\).
This is determined by the diagonals and edges touching \(A\) and deterministic specifications.
The original two exterior estimates follow by dropping the extra output terms.
Therefore the [ordinary recurrence](Yin_C_F0502_v1.md#spread) and the tail proof of the same result apply with their original hypotheses.
In particular the remaining edges keep their independent laws by the [exposure argument](Yin_C_F0419_v1.md#compatibility).
This also leaves the original force and observation tests available by their [proof using the unexpanded range](Yin_C_F0523_v1.md#proof).

<a id="visibility"></a>
## Polynomial observations with the extra output directions

Take the notation of the [polynomial site estimate](Yin_C_F0539_v1.md#statement), including fixed width \(h\), fixed homogeneous degree, \(b=\log n\), a bounded set of source sites outside \(A\) and residual bound \(e^{-b^4}\).
Test the distance off the sources to the restricted space in (5), in the \(q\) channels.
This is equivalent to allowing arbitrary additive columns in this space, since the tested frame is an isometry.
For the recurrence use the enlarged exterior estimates with those columns as translations.
The sites for the first range miss the sources in the output, and in the second range the bounded source set can be added to the erased sites.
The factors and initial residual are unchanged, so the stretch off any sufficiently small fixed fraction is still at least \(e^{-C b^2}\).

In the [Gram determinant minimization](Yin_C_F0539_v1.md#whitening) include \(P\) along with \(T\) and the sources in the initial erasure, before adding the \(\lfloor\theta' n\rfloor\) further sites for a sufficiently small fixed \(\theta'>0\).
The initial erasure is \(o(n)\).
At this last index the erased ordinary set has size between the index and four times it.
The enlarged second exterior bound on the stacked inputs applies after normalization with translations in (5).
Thus the same swap proves the cap, and the diagonal term outside the erasure is still \(o(1)\).
For the positive covariance lower bound use the same fixed-width comparison with arbitrary drift, with the [extra old output projection](Yin_C_F0419_v1.md#frames) there.
For fixed erasure, \(T\) inside it and a disjoint fresh set, the old output rows of \(X_j\mathbb C^T\) and \(\bar X_j\mathbb C^T\), for the zero-diagonal arrays \(X_j\), are known on revealing the old submatrix.
The translate in \(\mathcal L\) is known from the independent data.
No row from \(P\) remains in the output.
The projection loses at most \(qh(2g|T|+\dim\mathcal L)=o(n)\) dimensions.
This fits inside the fixed positive projected noise margin in the [arbitrary drift comparison](Yin_C_F0417_v2.md#flat).
One can union over all possible \(T\) of the stated size at cost \(\exp(o(n))\).
The preliminary high singular counts used for this comparison are imposed once as in the original polynomial estimate.
The fixed-width exponential bounds for the remaining tests thus give the same covariance conclusion almost surely.

For the [polynomial zero argument](Yin_C_F0539_v1.md#cross) keep the enlarged erasure and again enumerate \(T\) inside it.
Use the same cross group disjoint from that erasure.
The only new terms in the old linear image are the additional free output directions just counted.
There is no conditioning on success of the erasure choice, the endpoint selection or any test of the fresh rows.
In particular the extra variables in the old map cost at most \(qh(2g|T|+\dim\mathcal L)\), and none is used in the constrained site polynomials.
The old complex dimension deficit of at least \(\eta n/4\) therefore remains at least \(\eta n/5\) for the required missing fraction \(\eta\).
The Gaussian tube bound applies with this smaller fixed margin.
The leakage and cross net estimates use the same cap, the fresh rows have their original law, and the arbitrary exponential room there pays for the extra set choices.
This proves the same almost-sure polynomial conclusion at each fixed regular point.
All spaces in (5) are Borel by the constructions and rank strata, and can be fixed throughout the level variable.
The [projection and area argument](Yin_C_F0539_v1.md#area) therefore gives the stated simultaneous sheet version.
Conjugation preserves (5) and the exterior estimates, giving the transpose version as well.

## Current assessment

[Selected decision](#decision-preparation-reviewed)

## Assessment history

### Decision preparation-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:05 |
| status | open |
| reason | Independent switching on a matching permits an enlarged range fixed without reading the remaining marks. The scale, summability and observation conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous preparation](#statement) | Actual numerical scale, exact field rank, ordinary tests, polynomial observations and marked cuts. |
| argument | [Matching argument](#argument) | A deterministic threshold for all concentrations including atoms. |
| support | [Centers](#centers) | Endpoint count, independent space and candidate thinning. |
| support | [Sites](#sites) | Two ranges, exceptional probability and exposure. |
| support | [Polynomial observations](#visibility) | Recurrence, cap, covariance, tube bound and areas. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array hypotheses and arbitrary couplings. |
| dependency | [Ordinary estimates](Yin_C_F0502_v1.md#statement) | Strict algebraic tuple, site and singular tail conventions. |
| dependency | [Polynomial estimate](Yin_C_F0539_v1.md#statement) | Fixed-point and area conclusions to extend. |
| dependency | [Candidate representation](Yin_C_F0441_v1.md#statement) | Independent pairs and mark laws. |
| dependency | [Eligibility margin](Yin_C_F0441_v1.md#sampling) | Probability at least 0.49 on retained positions. |
| dependency | [Copied-row count](Yin_C_F0419_v1.md#direction) | Simultaneous tests with exponential room. |
| dependency | [Enlarged exterior estimates](Yin_C_F0419_v1.md#exterior) | Both ranges with conjugate inputs and additional translations. |
| dependency | [Old projection](Yin_C_F0419_v1.md#frames) | Dimension loss and independence with enlarged output. |
| dependency | [Exposure](Yin_C_F0419_v1.md#compatibility) | Remaining edge laws. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform trimmed norm estimate. |
| dependency | [Schedule](Yin_C_F0502_v1.md#ordinary) | Summable choices of fractions and bounds. |
| dependency | [Recurrence](Yin_C_F0502_v1.md#spread) | Spread off small erasures. |
| dependency | [Force and observations](Yin_C_F0523_v1.md#proof) | Original range tests only. |
| dependency | [Capping](Yin_C_F0539_v1.md#whitening) | Gram minimization, covariance lower bound and common events. |
| dependency | [Arbitrary drift](Yin_C_F0417_v2.md#flat) | Positive margin in the fixed-width comparison. |
| dependency | [Cross rows](Yin_C_F0539_v1.md#cross) | Tube estimate, net and exponential summability. |
| dependency | [Area conclusion](Yin_C_F0539_v1.md#area) | Compact tests and integration. |

### Decision preparation-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:10 |
| status | proved |
| reason | The independent review verifies the switching argument and the simultaneous preparation at the sample scale. It also checks the exceptional probabilities, the original exposure order and the enlarged polynomial test, with residuals in one common orientation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous preparation](#statement) | Actual numerical scale, exact field rank, ordinary tests, polynomial observations and marked cuts. |
| argument | [Matching argument](#argument) | A deterministic threshold for all concentrations including atoms. |
| support | [Centers](#centers) | Endpoint count, independent space and candidate thinning. |
| support | [Sites](#sites) | Two ranges, exceptional probability and exposure. |
| support | [Polynomial observations](#visibility) | Recurrence, cap, covariance, tube bound and areas. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array hypotheses and arbitrary couplings. |
| dependency | [Ordinary estimates](Yin_C_F0502_v1.md#statement) | Strict algebraic tuple, site and singular tail conventions. |
| dependency | [Polynomial estimate](Yin_C_F0539_v1.md#statement) | Fixed-point and area conclusions to extend. |
| dependency | [Candidate representation](Yin_C_F0441_v1.md#statement) | Independent pairs and mark laws. |
| dependency | [Eligibility margin](Yin_C_F0441_v1.md#sampling) | Probability at least 0.49 on retained positions. |
| dependency | [Copied-row count](Yin_C_F0419_v1.md#direction) | Simultaneous tests with exponential room. |
| dependency | [Enlarged exterior estimates](Yin_C_F0419_v1.md#exterior) | Both ranges with conjugate inputs and additional translations. |
| dependency | [Old projection](Yin_C_F0419_v1.md#frames) | Dimension loss and independence with enlarged output. |
| dependency | [Exposure](Yin_C_F0419_v1.md#compatibility) | Remaining edge laws. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform trimmed norm estimate. |
| dependency | [Schedule](Yin_C_F0502_v1.md#ordinary) | Summable choices of fractions and bounds. |
| dependency | [Recurrence](Yin_C_F0502_v1.md#spread) | Spread off small erasures. |
| dependency | [Force and observations](Yin_C_F0523_v1.md#proof) | Original range tests only. |
| dependency | [Capping](Yin_C_F0539_v1.md#whitening) | Gram minimization, covariance lower bound and common events. |
| dependency | [Arbitrary drift](Yin_C_F0417_v2.md#flat) | Positive margin in the fixed-width comparison. |
| dependency | [Cross rows](Yin_C_F0539_v1.md#cross) | Tube estimate, net and exponential summability. |
| dependency | [Area conclusion](Yin_C_F0539_v1.md#area) | Compact tests and integration. |
| review | [Independent review](../audits/reviews/Yin_R_F0548_v1.md#finding) | Independent review of numerical transpose defect preparation and polynomial observations. |
