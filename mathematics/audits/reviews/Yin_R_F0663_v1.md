---
author: Yin
---

# Independent review of convergence through noiseless triangular factors

## Finding

At 2026-12-26T20:06 UTC I completed an initial independent mathematical review for Yin of the [candidate dated 2026-12-26T19:59](../../claims/Yin_C_F0659_v1.md#decision-noiseless-candidate).
I worked in a separate agent context with no role in developing the proof.
I read the statement and argument, their specified fixed mathematical inputs, the necessary linked definitions and results, and the indicated [Axis B question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).
I used no development discussion, author defenses or prior review findings.

**Verdict.** The full argument establishes (2), including the assertions on means and centered potentials, under either of the two stated phase hypotheses and the corresponding concentration tests.
I found no mathematical gap requiring repair.
The conclusion holds for each fixed realization and flag with arbitrary fixed multiplicities, for every given coupling of the sizes, along the sequence or deterministic subsequence satisfying the hypotheses.
This is a sufficient condition for Moore–Penrose convergence on actual samples, including singular sizes.
It leaves open the unrestricted feasibility boundary in Axis B and gives no eventual invertibility assertion for the finite denominators.

### Which equations hold before compression

I checked the [border equations](../../claims/Yin_C_F0621_v1.md#border) after the [triangular changes](../../claims/Yin_C_F0628_v1.md#actions).
In the order \((u',c,r')\) the border \(UV^*\) is in position \((3,1)\).
Undoing the output change on \(JI f\) leaves the third source zero, so
\[
                    Q^*r'+UV^*u'=0.
\]
Projection onto \(K=\ker Q\) kills \(Q^*r'\) and \(\pi_K U\) is invertible onto \(K\), giving \(V^*u'=0\).
For \(G^{\mathsf T}JI g\) the first source after undoing the transposed input change is zero.
In the original group order its first equation has blocks \(\overline Q,\overline V U^{\mathsf T}\), and projection onto \(\overline{\ker Q^*}\) gives the other vanishing by transversality of \(V\).
This works with arbitrary induced source in the opposite outer group, also at \(k=0\).
The identity drives for the separate prescriptions can have border terms, which belong to the allowed Gaussian spans.

The [initial rank argument](../../claims/Yin_C_F0647_v1.md#probes) applies since multiplying \(X\) on the two sides by the oblique maps cannot increase rank.
The constant diagonal types have total nullity \(o(n)\), completion costs \(O(k)\) ranks, and the initial site and projection losses are \(o(n)\).
Thus \(\dim\ker X=o(n)\).
Only after the final common exclusion are the middle equations identified with the completed inverse.
There the induced outer source is perpendicular to \(K\), the component \(r'\) in \(\ker Q^*\) is killed at extraction and the kernel filling disappears by the [middle calculation](../../claims/Yin_C_F0628_v1.md#middle).
The [smaller signed system](../../claims/Yin_C_F0655_v1.md#unprojected) has exactly these slots.
For the signed comparison the exclusion includes the conjugate spaces as well.

### First matching on actual columns

The [ordinary units](../../claims/Yin_C_F0628_v1.md#units) and [paired units](../../claims/Yin_C_F0653_v1.md#statement) put the sum of nonconstant output selectors in every power of the output noise ideal.
It fixes the raw sources of the solution stacks used for (4).
In the separate transpose the requisite selectors are the transposed input selectors.
Acting on the marked input selector exhibits \(N_*\mathcal V\ne0\) even if a signed group is empty.
The joint stack has one common mask \(1_{O_1}\) and site-independent channel maps on distinct Gaussian columns, including a column used in both roles.
In the separated tests the conjugated left probes are again circular Gaussians.
The adjugate supplies the common multiplier \(\Delta\) and degree \(O(n)\) on regular sheets.

I checked the hypotheses of the [actual-column estimate](../../claims/Yin_C_F0657_v1.md#statement) for each mark and each indicated tuple, with active letters taken on the whole tuple.
The [iteration](../../claims/Yin_C_F0657_v1.md#forcing) uses all sites on the right, so the bound on the largest diagonal is needed in that argument even if large diagonals are excluded from the center pool.
Under [test (2b)](../../claims/Yin_C_F0657_v1.md#partial) the marked equation needs only one iteration on an ordinary row.
The signed transpose equation there remains exact on the crossing rectangles, including the columns of the exceptional sites.
One may consequently omit the diagonal bound in (1) and allow the stated \(o(n)\) negative-sign diagonal exceptions when (2b) holds throughout.

For the aggregate test, the colors with a large transformed component at a selected site must meet every spanning set in (2a), by the uniform lower bound for each of the finitely many injective stacks.
Their removal therefore qualifies for (2c).
The cap in (2c) limits the loss from deleting a fraction \(\eta+\xi\) of exterior rows to \(O((\eta+\xi)l\log n)\) for \(l\) selected sites.
The strict margin above two in the [sparse estimate](../../claims/Yin_C_F0657_v1.md#sparse) leaves summable bounds even after counting the sets of sites and the polylogarithmic probe lists.
The iteration loss \(O((v_n+\log n)\log n)\) is \(o(g_1)\).
Conjugation and deterministic site phases preserve the concentration radii and probabilities.

In the separated prescription, let \(e\) be the lifted noisy idempotent.
Its generated ideal lies in every noise power.
Modulo that ideal each normalized noise generator \(L\) is represented by \((I-e)L(I-e)\), strictly upper triangular on the flag.
Intervening algebra factors are upper triangular, so a fixed power of the noise ideal vanishes in this quotient.
This proves the reverse inclusion for the stable power.
Thus the [two-list argument](../../claims/Yin_C_F0643_v1.md#separation) and its [extension to constant types](../../claims/Yin_C_F0649_v1.md#argument) test only covered pairs, including noisy constant types and equal pairs.
The [signed prescription](../../claims/Yin_C_F0655_v1.md#actions) uses the combined identity drives independently of the old identity (3) there.

For the [site selection](../../claims/Yin_C_F0657_v1.md#visibility) the full column matrix includes even the omitted sites.
A normalized row has at least \(\lfloor\xi n/2\rfloor\) sites within the spread loss of its maximum, leaving a positive fraction at each of the boundedly many pivot steps.
The resulting exterior volume loss has logarithm \(o(g_1)\).
The submean loss \(g_1/10^5\) still costs \(O(w/g_1)\) relative area and gives (4) with log cost at most \(g_1/1000\) after the [stable expansion](../../claims/Yin_C_F0657_v1.md#representation).
Zero rank uses zero coefficients.
On each list one can impose the common conditions and an arbitrary additional row while prescribing the required matrix, with zero opposite response in the separated construction.
In the signed construction \(d_l=\sigma_j\bar d_l\), so the second block of \(N_j\) supplies exactly the sign required for [both matching equations](../../claims/Yin_C_F0643_v1.md#matching).
Costs sum to at most \(e^{g_1/100}\).
A vector \((1,x)\) with the extra row killing \(x\) gives the restriction bound \(e^{-g_1/20}\) by normalization.
Exceptions can depend on that row.
Neither the extra row nor the solution coefficients enter the kernel.

### Second directions and the probability bounds

On the separate left tests the [simultaneous rows](../../claims/Yin_C_F0647_v1.md#sampling) use an invertible triangular multiplicity matrix at one nonzero entry.
The inverse in its corner and the pure units recover the same rows with the physical projection equal to identity.
The Gaussian comparison for the metric uses \(X\) itself.
The [concatenated rows](../../claims/Yin_C_F0648_v1.md#volume) work for all placements before extracting a polynomial derivative.
For the indicated [other insertions](../../claims/Yin_C_F0648_v1.md#offdiagonal) the two colors give \(H_{j_a} C_a M' D_b H_{j_b}\) as in the [two-color calculation](../../claims/Yin_C_F0649_v1.md#colors), with first matching for \(j_b\).

In the signed case the [stable multipliers](../../claims/Yin_C_F0653_v1.md#recovery) recover the observation itself and the signed coordinate rows in the same combination.
For the [linked second directions](../../claims/Yin_C_F0655_v1.md#second), the two terms after extracting the forward weight are \(\tau(P^-)^{\mathsf T}L^+ + (L^-)^{\mathsf T}P^+\) per occurrence.
The recovered minus primary row carries \(\tau\), canceling the first sign, and the minus leaf row supplies \(\tau\) in the second term.
This gives the paired insertion also for a fixed point or a missing partner.
The [ordered cancellation](../../claims/Yin_C_F0636_v1.md#cancellation) removes the two unspecified leaf responses before taking moduli.
In the [polynomial calculation](../../claims/Yin_C_F0648_v1.md#determinant) every first variation in \(x\) vanishes entrywise, so no second differential of the polynomial remains.
The total channel width and the pairing list bound the first common count.
After fixing the first axis count one can bound the second common count and the permitted deletions.

The [cut estimate](../../claims/Yin_C_F0441_v1.md#statement) supplies the required eligibility since \(0.4\xi/32>\xi/200\).
After exposing the omitted data, binomial tails and independence of rows in each cut give the asserted \(o(n^{-6})\) cost for a fixed positive fraction of degree failures.
Dividing tolerances among the finitely many cuts gives total missing fraction at most \(3\xi/32+\xi/16+o(1)<\xi/4\).
The [product cube](../../claims/Yin_C_F0643_v1.md#selection) can therefore start after fixing all sites and \(k\) on a common good event at cost \(O(n^{h'+1})\).
The slots, border prefixes and prescribed coefficients are fixed throughout this comparison.
The witnessing coefficients in (4) can differ across corners since the good event tests the actual member at each corner.
A change on \(h'\) stars has rank at most \(2dh'\) by its row and column supports.
Thus the [height comparison](../../claims/Yin_C_F0647_v1.md#cubes) uses bounded primary degree even for a fixed product of cofactors.
The integrated deficit bound \(O(n^{1-1/400}/w)\) absorbs \(O(1+(\log n)^{22})\) probes.

For the [secondary test](../../claims/Yin_C_F0647_v1.md#secondary) the eligible rows can be fixed before exposing the secondary marks, leaving a product law on them.
The positive labels use only the alternative member's second prescriptions.
At least \(n/6\) positive centers of the required degrees give at least \(n\xi b_n/(12000k')\) complete packets eventually, exceeding \(4\theta n b_n\).
The [prescribed-coordinate estimate](../../claims/Yin_C_F0635_v1.md#statement) permits unused centers with full kernel.
The first representation covers all ordinary target centers regardless of their use as pivots, so the small tolerance chosen after \(k'\) is available.
Subtracting the alternatives uses a common kernel and loses at most \(6n\) including division by the distinguished weight.
The [signed selection](../../claims/Yin_C_F0655_v1.md#selection) uses the same counts with the identified polynomial coefficients in its heights.

### Transfer, uniformity and the limit

In the [forcing argument](../../claims/Yin_C_F0647_v1.md#forcing) and [signed weighted argument](../../claims/Yin_C_F0655_v1.md#transfer) the tested probes stay out of the correction ranges.
Each fixed menu pair gives recovery spaces before drawing those probes.
For \(l_n=\lceil(\log n)^9\rceil\), the filter exponent of order \(g_1 l_n\) absorbs the \(\exp(O(n\log n))\) individual choices.
The sparse input step uses \(O(l_n+n^{2/100})\) sites with logarithmic minor loss \(o(g_1)\).
The [many-probe estimate](../../claims/Yin_C_F0647_v1.md#assembly) and [two coefficient recoveries](../../claims/Yin_C_F0648_v1.md#interpolation) use all successful subsets of at least half the tuples.
In the [two-role version](../../claims/Yin_C_F0655_v1.md#interpolation) each weight omits exactly the group restored by its own leaf factor after polarization.
This keeps both interpolation polynomials of degree at most one per scalar variable.
The additional dimensions beyond the common recovery space are \(O((\log n)^{22}n^{16/100})=o(n)\).
At fixed area and dimension tolerances the integrated \(n^{-6}\) disk failures and \(O(n^{-20})\) Gaussian exceptions are summable after Markov's inequality at area \(n^{-2}\).
The other tests hold eventually almost surely or lose vanishing area.
A countable exhaustion on the regular sheets then sends the common dimension fraction and the area tolerances to zero.
The final projection can depend on the tested tuples.
The finite family of possible exclusions is independent of the positive threshold, allowing [threshold removal](../../claims/Yin_C_F0648_v1.md#polynomials) even at zero norm.
These estimates use fixed finite lists prescribed before the varying marks and fresh probes, with uniformity on the probe balls and allowed insertions.

The [endpoint reversal](../../claims/Yin_C_F0648_v1.md#dual) uses the other tested orientation, interchanging the slots and conjugating the exclusion.
Since every initial single-copy dimension has order \(n\), the nullity bound gives the nonvanishing needed by the [power trace criterion](../../claims/Yin_C_F0650_v1.md#trace).
Its finite list and [array application](../../claims/Yin_C_F0650_v1.md#arrays) give log maximum \(O(g_1)\) at the fixed rank.
For the [signed conclusion](../../claims/Yin_C_F0655_v1.md#conclusion), the final real common isometry preserves the diagonal transpose identities.
Removing at most one more real dimension ensures even alternating orders.
The compressed inverse supplies nonvanishing by the triangular comparison up to rank \(o(n)\), and interchanging partners reverses the endpoint.
Both comparisons use fixed ranks independently of \(n\), and their exceptional spaces are independent of the level.
For the empty list the common maximum is one.

The [common comparison](../../claims/Yin_C_F0628_v1.md#statement) uses the injective free denominator with affiliated inverse and normalized channel trace.
The factor \(m\) in the limit with normalization \(1/n\) gives weight \(1/(mn)\) per eigenvalue.
The [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) has uniformly bounded disk norms, and subtracting the unit disk mean cancels the scalar offset.
Bounded convergence gives every positive finite moment of those errors and weak convergence of the mean measures on bounded continuous tests.
No independence across sizes or uncentered potential convergence is used.

**Source scope.** I found the fixed project references sufficient for the uses above.
I checked the invoked arguments and their interfaces at the changed scope, taking unchanged underlying array estimates, free determinant results and fixed-rank comparisons at their linked statements.
This review makes no separate assessment of the original proofs of those background results or of Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0659_v1.md#statement) | Both phase regimes, concentration variants, arbitrary fixed multiplicities, weak limits, means and centered moments. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0659_v1.md#argument) | Whole proof from the bordered equations and stable forcing through the final compressions and limits. |
| [Finding](#finding) | [First directions](../../claims/Yin_C_F0659_v1.md#stacks) | Joint reproduction on actual solution columns and its use in the common kernel. |
| [Finding](#finding) | [Second directions and selection](../../claims/Yin_C_F0659_v1.md#second) | Mixed cancellation, common primary lists, dimensions, packet counts and area estimates. |
| [Finding](#finding) | [Transfer and conclusion](../../claims/Yin_C_F0659_v1.md#conclusion) | Gaussian recovery, relative derivatives, endpoint reversal and the two determinant comparisons. |
