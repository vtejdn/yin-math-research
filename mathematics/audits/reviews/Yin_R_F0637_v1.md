---
author: Yin
---

# Independent review of the fixed probes and return argument for a separated numerator

## Finding

At 2026-12-26T16:43 UTC an isolated agent acting for Yin independently checked the full statement and argument of [Yin_C_F0633_v1](../../claims/Yin_C_F0633_v1.md#statement) as submitted at 2026-12-26T16:33.
The reviewer had no part in developing the proof and received the fixed candidate, its mathematical inputs, the relevant Task scope and the review instructions.
No development discussion, author defense or prior review finding was used.

**Verdict.** The proof establishes (1), weak convergence of the mean empirical measures and the stated centered potential modes under the given hypotheses.
I found no unresolved mathematical step in the assembly.
Two local clarifications about the constant in (6) and the notation for the omitted set are detailed below.
The argument applies along the sizes with the assumed separation, including a prescribed deterministic subsequence.
It requires neither eventual invertibility of the sampled denominator nor a prescribed decay rate for the probability of failure of (1).
The auxiliary estimates do use quantitative error bounds.

**Inputs and source scope.** I checked the cited project results at their indicated statements and proof interfaces, including the conditional estimate underlying the two extra rows.
I used these fixed results as inputs and found no missing substantive source for the assembly.
This review does not re-audit their full proofs or their underlying literature.
The hypotheses include generic strict expansion, active noise and inequivalence of the numerator tuple to a constant tuple over \(\mathbb C(z)\).
The signed separation test applies to the compatible signs of that numerator at generic levels, with the original normalized second moments.
The denominator requires free injectivity.
The asserted convergence in probability for this class settles only part of the singular evaluation question in Axis B.

### Visibility of the pivot

Use \(T=O^c\), \(O_1=O\setminus A_{\rm res}\) and \(\mathcal E=(\mathbb C^{O_1})^p\).
In \(\mathcal E\) the excluded spaces \(X_1,Y_1\) are the restricted channel images of \(\ker Q^*,\ker Q\), respectively.
The oblique projections have ranges \(X_1^\perp,Y_1^\perp\).
For a row \(e^*\) attaining the largest entry of \(\mathcal B\), let \(c'\) be the middle component of \(Z^*J_g e\).
Then \(P_Y^*I^*c'=\mathcal B^*e\).
Since \(P_Y^*\) kills \(Y_1\), the first height test gives
\[
 \|\pi_{Y_1^\perp}I^*c'\|
 \ \ge\ \frac{e^{v_1-w}}{\|P_Y\|\,|\Delta|}.
\]
The adjoint physical equations have source \(P_Xe\), a coordinate plus masked Gaussian columns, and the auxiliary kernel term killed by the projection belongs to the channel images of \(\ker Q\).
Thus the single-column lower bound (16) of the visibility argument applies after division by this projected norm.
The coordinate and the masks miss the reserved rows in the first range of (15).
In the second range the coordinate costs one test site and the masks remove \(o(n)\) rows.
For (18) one can omit the coordinate and reserved sites and take a fixed observation fraction smaller than \(1/100\).
These estimates use the Gaussian column spans, so the variable prefixes work with the common full lists.

On the conjugated adjoint column the row \((Av)^{\mathsf T}\) pairs with \(w_*\) to the nonzero constant \(w_*^{\mathsf T}Av\).
Taking \(4w\) in (13) costs \(e^{-w}\), and the polynomial loss in the displayed bound leaves at least \(e^{v_1-3w}\) after multiplication by \(\Delta\).
Conditionally the variance of the corresponding Gaussian row test is at least \(e^{2v_1-6w}/n\).
The probability of missing the threshold \(e^{v_1-4w}\) is at most \(ne^{-2w}\) per such site.
All these tests precede selection of a mark.
For the scalar, maximum norm and individual site deficits, the integrated loss divided by \(w\) is \(O(n^{-1/400+1/1000})\) on a fixed chart.
Averaging over the sites and using bounded overlap suffices for the \(0.9n\) requirement, since only \(o(n)\) sites are unavailable.
This also covers arbitrarily small nonzero determinants without bounding the auxiliary solution.

### Primary choices and returns

The omitted sites are determined by diagonals and edges touching the reserved interval.
The available set uses the omitted columns and full supplementary lists before any of the marks on the two disjoint cuts are fixed.
The remaining marks therefore have the product law.
On each cut a set of \(n/100\) centers below the eligibility threshold would contradict the cut bound against at least \(0.23n\) available neighbors.
The row degree tails and independent centers leave fewer than \(n/100\) further exceptions with probability tending to one.
Even deleting \(0.1n\) centers for the pivot test leaves more than enough primary marks at degree at least \(b_n/50\) for the stated \(10^{-3}nb_n\) bound.

A star change has rank at most \(2q\) on \(Q\).
Restricting to the common kernel and then taking the fixed images bounds the changes in the three labels by \(2q,2pq^2,2pq^2\).
Consequently the common residues imply equality for any two primary corners of one member, and for secondary neighbors at the common primary base.
No equality is needed for members differing at unrelated stars.
The three labels fix the slots and Gaussian prefixes even when the kernel subspaces change.
For \(k=0\) all three labels vanish and both oblique projections on \(\mathcal E\) are identities.

Fix the primary width for both orientations, the bounded common forms, the allowed deletions and up to \(2D_0^2\) extra scalar rows before taking the tolerance in the return argument.
The grouping length is then fixed.
If failure and goodness occur together with probability at least \(\delta\), imposing the common tests loses \(o(1)\) in probability and fixing the residues costs a bounded factor.
The primary cube estimate and the finite choice of grouping and base preserve a positive lower bound \(p_0\) on the remaining secondary product.
The coordinate lists can grow with \(n\), since the grouping at the two maxima uses one maximizing entry and pigeonholes only the finite grouping and base choices.
The base maximizes the determinant on the retained cube.
The two height comparisons at the specified point therefore imply (3).

For the reverse test the two prescribed responses are \(0\) and \(w_*v^{\mathsf T}A^{\mathsf T}\) in the order of the two site maps.
Both use the same coefficient vector.
The two extra maps give \(uZ_{t'}\beta\) and \((\alpha Z_{t'}v_0')^{\mathsf T}\).
The primary supports remain disjoint after grouping and their least stretch is at least \(1/(3n)\).
The common forms are fixed at \(t'\) before the proposed secondary exchange.
One counts failure for any allowed deletion, since the derivative estimate can require a particular deletion.
There are only finitely many deletion patterns at fixed width.
The prescribed precision, even with bounded target factors, fits inside \(e^{g_1}\).

The weighted argument is essential here.
After sampling one exchange per active center, a positive average failure gives a positive fraction of failed centers with probability bounded below.
For \(a=\lfloor\tau n\rfloor\) selected centers, keep the mark indicator at the present edge of each ordered pair.
Take the fresh column set disjoint from these centers and both of their chosen leaves.
The full records of those distinct present edges and of the proposed replacements can then be exposed with the old data.
Before introducing the interpolation selectors, the entries of the fresh rectangle are independent of those records.
For each fixed assignment the relaxed witness estimate costs \(e^{-A'n}\) conditionally, with the common input tests used to imply the relaxed conditions before dropping the other restrictions.
Integrating the mark indicators and summing the assignments costs at most
\[
 \left(n^2\,\frac{C}{nb_n}\,\frac{b_n}{n}\right)^a=C^a.
\]
Together with the fixed exponential cost of the remaining choices this is absorbed by taking \(A'\) large.
This use of the conditional estimate avoids assuming a simultaneous prescription for every array-dependent assignment of leaves.
It applies on the original sample before the event is restricted and uniformly in the subsequently selected primary data.

Integrating over levels and dividing the average bound by \(\lambda\) controls exchanges failing on relative area greater than \(\lambda\).
With at least \(n/6\) positive centers and the residues already fixed, the return bound is at least \(p_0/36\).
One can require the preceding error to be below \(p_0/288\) for any fixed \(\lambda>0\).
Reversibility then gives a single \(s\), at least \(cnb_n\) distinct removable marks and a common set of \(O(\log n)\) replacements.
The lower bound for \(c\) can be fixed independently of \(\lambda\) and \(\epsilon\).

### The comparison and its transfer

The submean inequality on the disk of twice the radius about \(z_*\) costs at most \(4w|D|\) for each logarithmic deficit.
It gives (4) outside relative area \(O(w/g_1)\).
For clarity, division using only the rounded exponents immediately after (6) gives \(C_b(e^{5g_1}+e^{7g_1})\).
The stated \(e^{7g_1}\) follows directly by retaining the slack in (3) and (4).
In fact the two maxima are bounded by \(e^{g_1+O(w)}\) and \(e^{t+g_1+O(w+\log n)}\), respectively.
With the pivot at least \(e^{t-2g_1}\) this bounds the left side of (6) by \(e^{5g_1+O_b(w+\log n)}\).
Here \(w/g_1\to0\), and \(t\) cancels regardless of sign.
The increment from \(s\) to \(t'\) gives \(d_{il}Y_l-d_{ij}Y_j\).
The loss of at most \(3n\) on dividing by \(d_{ij}\) fits in (7).

Take \(3\alpha<1/100\) small enough for the oscillation error, then \(\lambda\) sufficiently small.
Averaging the failed comparisons costs at most \(\delta/2\) in relative area when keeping half the list.
The point selected in each small disk controls its whole disk since any two points in it are within \(2\alpha\) times the original radius.
For \(\eta<c/20\), the incidence bound \(6\eta nb_n<cnb_n/2\) forces at least \(\eta n\) different leaves.
The chosen ratios define one fixed linear prediction map per small disk, of rank at most the size of the replacement set.
The Euclidean loss \(\sqrt n\) fits in (2).
Existence of such data is measurable by the finite choices and the closed area sublevel sets over compact Grassmannians.
This proves the required contradiction with failure at \(s\).

### Recovery, singular values and limits

Before the final two kernel exclusions the fixed cutoff uses only an additional output space.
Thus \(C_XP_X^*=C_X\) and the input range of \(P_Y\) is exactly the original orthogonal input complement on \(O_1\).
Factoring through the orthogonal compression gives (8) with only a polynomial loss.
The projection can be chosen measurably before \(F\) by approximating within \(X_1^\perp\) on compact sets away from the finite spectrum.
At a fixed level the leading \(r\) right coordinates of \(F\) form a square Gaussian matrix.
The union bound on its column distances at \(\sqrt r\,n^{-4}\) costs \(O_r(n^{-7})\).
Matching those coordinates for any unit vector costs at most \(n^4\) in coefficients and leaves an input of norm at most \(1+n^5\) in the tail.
This proves (9) simultaneously for every subsequent output projection, including one chosen from \(F\).

In the reconstruction paragraph \(T_0\cup A_{\rm res}\) denotes \(T\cup A_{\rm res}=[n]\setminus O_1\).
The subscript on \(T_0\) is a local notation slip.
The first \(s_n\) omitted sites supply the Gaussian columns on \(O_1\) from independent extra colors with zero pencil coefficients, also for the fixed number of fresh probes.
The right physical equations therefore have zero residual modulo the omitted ranges, including the terms in \(P_Y f_0-f_0\).
The trace of the copies scaled by \(\rho_l\phi\) is the observed scalar in (2).
The lifted middle image is \(\phi\rho(v)(c+E_r r_0)\), and \(C_X\) kills the restricted \(E_r r_0\) because \(r_0\in\ker Q^*\).
The remaining image is \(\phi\rho(v)\) times the corresponding column of \(B'F\).
All channel matrix units can be applied before \(C_X\) at fixed dimension cost.
The extra dimension per fixed cover is \(O(rN_* n^{1/100+1/20+1/10})=o(n)\) beyond the arbitrarily small common fraction.
The losses \(e^w\) from undoing \(\phi\) and \(e^{O((\log n)^2)}\) from reconstruction leave the \(e^{2\epsilon n}\) bound.

The resulting spaces lie in \(\operatorname{ran}C_X\), so \(C'C_X\) is an orthogonal projection.
On the input complement \(P_Y\) acts identically.
Adding \(P^*\ker Q\) to the output exclusions and \(J\ker Q^*\) to the input exclusions can only decrease the singular values.
The first \(r=2D_0\) normalized positive logarithms cost at most \(3r\epsilon\) in total.
Through the logarithmic cutoff the remaining cost is \(O((\log n)^{-3})\) by (8), and the rest through \(h+k\) vanishes in area by the logarithmic tail estimate.

Integrating the joint failure and goodness assertion in \(z_*\) bounds the expected discarded area on a fixed cover by \(O(r\delta)+o(1)\), with the cover constant fixed first.
One can impose the later finite exclusions at arbitrarily small area cost and choose the common dimension fraction after the finite covers.
On any subsequence, decreasing these allowances and \(\epsilon\) on increasing disks permits a further subsequence with summable failure probabilities.
The pathwise middle criterion applies to the resulting level-independent spaces.
The inverse minor bound gives exponential integrability after centering with a common positive exponent even as \(h+k\) varies.
Convergence to zero in area bounds the centering constants, hence yields local \(L^1\) convergence and the required vanishing oscillation.
The characteristic determinant has normalization \(1/(mn)\), giving weak convergence to the stated Brown probability almost surely on that further subsequence.
The weak convergence event involves only the original matrices, yielding convergence in probability for the initial sequence.
Bounded continuous tests give the mean measure assertion.
Continuity and boundedness of the centered kernel in each finite disk norm give convergence in probability in those norms and convergence of every positive finite moment of the error.

The counting example in the return estimate concerns abstract comparison failures on rare events.
It supplies no counterexample for the inverse equations.
Almost sure convergence for arbitrary couplings, removal of separation and completion of the full Task are outside this finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Yin_C_F0633_v1 statement](../../claims/Yin_C_F0633_v1.md#statement) | All assumptions, weak convergence in probability, mean probabilities and centered modes on exact and singular samples. |
| [Finding](#finding) | [Yin_C_F0633_v1 argument](../../claims/Yin_C_F0633_v1.md#argument) | Whole proof from the one-column test through the subsequence and moment conclusions. |
| [Finding](#finding) | [Reverse exchanges](../../claims/Yin_C_F0633_v1.md#exchange) | Weighted conditional count, order of choices, derivative and pivot estimate. |
| [Finding](#finding) | [Fixed probes](../../claims/Yin_C_F0633_v1.md#sketch) | Preselection, Gaussian matching, reconstruction, projections and limits. |
| [Finding](#finding) | [Yin_T_F0012_v4 Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Normalization and comparison with the regularized rational evaluation question only. |
| [Finding](#finding) | [F0623 v1](../../claims/Yin_C_F0623_v1.md#statement) | Array and numerator hypotheses, original spaces and logarithmic tail. |
| [Finding](#finding) | [F0561 v1](../../claims/Yin_C_F0561_v1.md#statement) | Signed separation on active colors. |
| [Finding](#finding) | [F0624 v1](../../claims/Yin_C_F0624_v1.md#statement) | Fixed-slot realization and deterministic derivative requirements. |
| [Finding](#finding) | [Square system](../../claims/Yin_C_F0624_v1.md#pencil) | Physical equations, adjoint, labels, projection and Gaussian column bounds. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0624_v1.md#derivative) | Common forms, deletions and (4) on the paired members. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0624_v1.md#selection) | Two maxima on one grouped cube. |
| [Finding](#finding) | [F0631 v1](../../claims/Yin_C_F0631_v1.md#statement) | Simultaneous responses for the same complex direction. |
| [Finding](#finding) | [Additional rows](../../claims/Yin_C_F0631_v1.md#changes) | Conditional bound for fixed supports, exposure and two extra constraints. |
| [Finding](#finding) | [Gaussian sources](../../claims/Yin_C_F0631_v1.md#gaussian) | Masks, common lists, available sites and both orientations. |
| [Finding](#finding) | [F0502 v1](../../claims/Yin_C_F0502_v1.md#ordinary) | Omitted set, reserved interval and two ranges. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_F0623_v1.md#active) | Trace recovery (10) and the active pairing (12). |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0623_v1.md#spread) | Single-column use of (13)–(18) and omitted Gaussian columns. |
| [Finding](#finding) | [F0504 v1 heights](../../claims/Yin_C_F0504_v1.md#heights) | Radii, overlap and number of disks. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0504_v1.md#application) | Product marks after the two exposures. |
| [Finding](#finding) | [F0500 v1](../../claims/Yin_C_F0500_v1.md#oscillation) | Local oscillation for site functions and maximum norms. |
| [Finding](#finding) | [F0441 v1](../../claims/Yin_C_F0441_v1.md#statement) | Single-color candidates, cut, difference and incidence bounds. |
| [Finding](#finding) | [F0630 v1 dimensions](../../claims/Yin_C_F0630_v1.md#dimensions) | Residues for a star and parameter integration. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0630_v1.md#grids) | Positive exterior mass and fixed primary axes. |
| [Finding](#finding) | [Weighted estimate](../../claims/Yin_C_F0630_v1.md#exchange) | One marked position per center and one replacement. |
| [Finding](#finding) | [Return](../../claims/Yin_C_F0630_v1.md#returns) | Reversibility, positive conditional mass and a common leaf pool. |
| [Finding](#finding) | [Counting limitation](../../claims/Yin_C_F0630_v1.md#obstruction) | Scope of the rare-event example. |
| [Finding](#finding) | [F0625 v1](../../claims/Yin_C_F0625_v1.md#statement) | Fixed singular cutoff (23). |
| [Finding](#finding) | [Coordinate visibility](../../claims/Yin_C_F0625_v1.md#oblique) | Adjoint coordinate normalization and masked columns. |
| [Finding](#finding) | [Output enlargement](../../claims/Yin_C_F0625_v1.md#last) | Original input space before the last two exclusions. |
| [Finding](#finding) | [F0622 v1](../../claims/Yin_C_F0622_v1.md#reconstruct) | Level-independent recovery with a common space and observation-dependent costs. |
| [Finding](#finding) | [F0621 v1](../../claims/Yin_C_F0621_v1.md#statement) | Pathwise middle criterion, kernel exclusions and cutoff on all sizes. |
| [Finding](#finding) | [F0506 v1 minors](../../claims/Yin_C_F0506_v1.md#inverse) | Uniform exponential bound after centering the projected inverse sums. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_F0506_v1.md#limit) | Passage from area to local powers. |
| [Finding](#finding) | [F0510 v1](../../claims/Yin_C_F0510_v1.md#centering) | Centered kernels, local norms and weak convergence. |
