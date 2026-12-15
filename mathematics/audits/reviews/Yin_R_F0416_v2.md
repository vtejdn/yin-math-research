---
author: Yin
---

# Independent review of the common physical space at a random threshold

## Finding

At 2026-12-15T18:02 a separate Codex reviewer for Yin checked the full statement and proof of [Yin_C_F0412_v2](../../claims/Yin_C_F0412_v2.md#statement) at its relative-candidate revision.
The reviewer had no role in developing the proof and formed the finding from the candidate, its necessary inputs, the Task and the applicable rules, without prior review conclusions, development discussion or proposer defenses.

**Mathematical conclusion.** The proof establishes the claim.
After the common extraction the choices work for each further subsequence and each deterministic sequence of gauges and rank bounds, with the probability estimate for that test and simultaneous control of all its \(H\).
The matrices \(K_j\) are the prescribed random tuple independent of the arrays.
No independence of \(\theta\) is needed.
The conclusion is an intermediate estimate for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), without a conclusion on Brown measures or Task completion.

### Switching and synchronization

At a deterministic tolerance \(t\), test existence of \(H\) after dropping the random threshold event.
On each closed ball in \(H\) the minimum of the relevant singular value is continuous in the data, so the union over integer radii gives a measurable success test.
The same argument applies to a variable positive tolerance.
For one color the two-copy greedy matching has variance at most \(4n\), since deleting one vertex moves at most one discrepancy in the free sites and changing its outgoing samples costs at most two matches.
If its expected size were linear along a subsequence, resampling the independent choices on the matching would change a linear number of edges with probability tending to one.
The two successes have joint probability bounded below by the square of the single success probability, by conditioning on the pairs, the remaining choices, the other inputs and the coefficients.
Between the disjoint sets of smaller and larger endpoints the difference eliminates both scalar site terms and has at least one singular value above \(4t\) per changed block by the lower bound \(c\).
This contradicts a rank \(o(n)\) approximation at error \(2t\).
Outside the vertices matched with probability at least \(1/4\), acceptance has conditional probability at least \(1/2\) given a mark, since the earlier decisions are independent of that mark.
This gives the required \(o(n)\) probability sum.

The discarded rows and columns cost \(o(n)\) in expected squared defect norm since each off-diagonal second moment is at most \(4/n\).
On the remaining edges the unmarked squared differences sum to \(O(n^2t^2)\), and marks with bounded copies cost \(o(n)\).
The contribution from a copy of modulus above one is \(o(n)\) by (L-off) at a fixed positive cutoff for the original entry, with the independent copy contributing at most its second moment times the tail probability.
Centering makes the two-copy second moment twice the one-copy value.
The one-dimensional median inequalities apply also to the imaginary coordinate for the skew sign, giving the claimed squared norm and endpoint estimates.

For the first color alone, (L-off) gives a slowly decreasing \(\eta_n\ge n^{-1/4}\) with tail second moments \(o(1/n)\) uniformly off \(o(n^2)\) pairs.
The difference has second moment \(2/n\).
Removing either large copy costs \(o(1/n)\) there by independence and the tail bound, and cutting below \(1/n\) costs at most \(1/n^2\).
Thus the directional weight is at most \(4n\eta_n^2\) after normalization, so the weighted mark probabilities tend uniformly to zero outside \(o(n^2)\) pairs by the probability sum.
On the retained unmarked differences the defect magnitude equals
\[
  |\Delta|\,|\sigma_1\overline{\beta_i}\beta_h\omega^2-1|.
\]
This gives the median rectangle in the claimed orientation.
Projection to the unit circle loses at most a factor two by comparison with the target unit number.
The finite order statistic is continuous and the true \(\beta\) is a competitor.
Intersecting the minimizing \(99\%\) of pairs with the good pairs leaves at least \(98\%\) for large \(n\).
A dense row therefore puts at least \(98\%\) of the ratios within \(O(nt)\) of a common phase, and all but \(o(n)\) rows agree to that precision on a strict majority for the final coordinate medians.
All these deterministic choices can be fixed from the first color and sign before any threshold law is used.

For a fixed permitted fraction of exceptional sites, phase success is measurable by a finite union over subsets and compact minimization over the unit circle.
If joint failure of the phase estimate and success of (1) had probability bounded away from zero along a subsequence, conditioning on this event would give a deterministic positive median \(t\le e^{-an}\) of \(\theta\).
The lower half would give a positive lower bound on deterministic rank success, forcing the phase error \(O(nt)\) off \(o(n)\) sites.
This meets \(n^3\theta\) on the upper half, even with an atom at the median.
Taking the fraction to zero slowly gives deterministic exceptional counts for each test.
The discrepancy after conjugation has zero diagonal and phase coefficient of modulus \(|\Gamma_{ii}^2-\Gamma_{hh}^2|\) on each edge.
The good square therefore costs at most \(2gCn^5\theta\) on the stated norm event, whose complement has probability \(O(n^{-3})\) by the second moments.
The exceptional rows and columns cost at most twice their site count times \(q\) in rank.
This proves (6) for every witness with a deterministic rank bound.

### Choosing the precision and the space

For \(k\ge2\), \(v_n\le1/k\) imposes exactly the exponential cutoff and a hatted rank bound \(\lfloor n/k\rfloor\).
After extraction a slowly increasing \(k\) attains the limiting infimum \(p\) in probability mass.
For any fixed \(k\), both \(\mathcal B_n\) and the success event at any other deterministic \(o(n)\) rank eventually lie in this fixed test.
Subtracting \(\mathbb P(\mathcal B_n)\) and then taking the infimum proves (7), including on every further subsequence.
If \(p=0\), (1) has vanishing probability and the zero records with cutoff \(n^3\) have expected endpoint count \(O(n^{-5})\).
Otherwise the two inequalities defining the lower quantile handle atoms and give deterministic success probability at least \(\delta\) at tolerance \(n^8t_\delta\le e^{-an/2}\) for large \(n\).
For each fixed \(\delta\) the matching and median estimates apply.
Taking \(\delta\) to zero in sufficiently long successive size ranges preserves the three vanishing normalized bounds on discarded sites, median energy and expected endpoints, with lost probability at most \(\delta\) on \(\mathcal B_n\).
The only shared extraction for countably many specifications concerns countably many fixed rank tests.

On the retained event, compression and replacement cost \(q m_n'\) in rank and \(Cgn b_n\) in norm, so each channel has error at most \(u=n^{14}\theta\) at rank \(r'=o(n)\).
After division by \(u\) the next singular value is at most one and each coefficient \(z_j\) of \(F_j\) has modulus at most \(C/(n^{14}t_\delta)\).
Both inequalities leave strict room for rational approximation at the specified tests.
Since \(r'<|O_0|\), the bound on \(h\) follows by testing a unit vector with image of norm at most two.
Consequently the supremal basis volume is finite and positive in positive dimension.
Replacing one column with any closure member bounds the corresponding coefficient by two.
The dimension, supremum and first qualifying tuple are measurable by countable tests, and spectral projections with successive coordinate choices give measurable singular directions even at ties.
The leading left directions and their conjugates span a space of dimension at most \(2(g+1)r'\).
Projection onto its orthogonal complement costs at most \(4(g+1)u\) per channel, uniformly in the parameters.

The median energy and (D-trunc) bound the large singular counts of every \(F_j\) by \(o(n)\) in probability at fixed positive cutoffs, hence also at a sufficiently slowly vanishing common cutoff.
Excluding the corresponding right directions, their conjugates and \(\mathcal L\) leaves a real unit vector with probability tending to one by conjugation invariance.
Projecting coordinate vectors gives a measurable choice from diagonal data alone.
The quadratic forms vanish for the skew sign and give twice the real shifts for the other sign, with absolute values bounded by the cutoff.
Testing the projected estimates on this vector and subtracting the resulting scalar term gives bounds \(4q(g+1)u\) and \(8q(g+1)u\).
Finally \((H-B)\otimes 1_n\) has a rank less than \(n\) approximation at error \(2n^8\theta\) by subtraction.
Each singular value of \(H-B\) occurs \(n\) times in the tensor product, giving the required norm bound and leaving room in \(n^{16}\theta\).
Neither witness requires a measurable selection.

**Source completeness.** The cited project arguments supply the matching, median, cutoff, range and shift steps at the scopes below.
Only the truncated difference law from the directional argument is used.
Its concentration inequality and later elimination arguments are unnecessary here.
The remaining steps are direct probability and finite-dimensional estimates, with no unresolved external input identified.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0412_v2.md#statement) | Full hypotheses, advance choices, subsequences, random threshold and all witnesses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0412_v2.md#matching) | Full proof beginning with deterministic switching, measurability and expected squared defect bounds. |
| [Finding](#finding) | [Gauge](../../claims/Yin_C_F0412_v2.md#gauge) | First-color synchronization, random median comparison and conjugation. |
| [Finding](#finding) | [Quantile](../../claims/Yin_C_F0412_v2.md#quantile) | All rank rates, zero-mass case, deterministic lower quantiles and median records. |
| [Finding](#finding) | [Space](../../claims/Yin_C_F0412_v2.md#space) | Scaling, measurable common space, real shifts, all witnesses and countable extraction. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within size, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Switch](../../claims/Yin_C_F0412_v1.md#matching) | Greedy count, two trials, disjoint compression, deterministic exclusions and scalar medians. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0419_v1.md#direction) | Truncated weighted difference law and normalization on good pairs only. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_F0398_v1.md#proof) | Slow cutoff and exceptional positions from the Lindeberg average. |
| [Finding](#finding) | [Weight](../../claims/Yin_C_F0405_v1.md#signs) | Upper and lower difference cutoffs and squared weight only. |
| [Finding](#finding) | [Range](../../claims/Yin_C_F0412_v1.md#space) | Rational parameter closure, bounded basis coefficients and measurable leading directions. |
| [Finding](#finding) | [Shift](../../claims/Yin_C_F0412_v1.md#shift) | Common real vector from the diagonals, vanishing shifts and scalar tests. |
