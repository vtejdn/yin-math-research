---
author: Yin
---

# Relative singular loss with a possibly singular drift

## Finding

At 2026-12-15T18:51 UTC I independently checked the entire [F0421 v3 candidate](../../claims/Yin_C_F0421_v3.md#decision-drift-candidate) dated 2026-12-15T18:46 UTC for Yin.
I worked in an isolated Codex context outside proof development.
I first examined the candidate, its necessary mathematical inputs, the Task scope and applicable rules without prior review conclusions, strategy notes, proposer defenses or development discussion.
After forming my findings I compared the selected independent reviews of the inputs at the scopes used below.

The argument proves the exclusion of \(\tau=1\) and the two inequalities in (2) on subevents of positive lower probability along a further subsequence.
The estimate uses a second elimination, and the choice can depend on the joint law of the threshold.
It allows singular or zero drift and either parity of the channel size.
This finding concerns an intermediate implication for [F0012](../../tasks/Yin_T_F0012_v4.md#contract) and makes no Task completion assessment.

### Channel data and the two ordinary sets

Multiplication by \(S\) preserves strict expansion.
The two noise Gram sums are uniformly positive by the compact strict family and the inverse bounds on \(S\), including for \(q=1\) by activity.
At zero shifts the maps in (3) intertwine the whole tuple with itself.
Applying the dimension inequalities to the image and kernel of the first map forces equal ranks and rules out intermediate rank.
Subtracting an eigenvalue therefore leaves the zero pair.
The scalar line is detected by the \(11\) entry, so a square subsystem exists without inverting \(K_0\).
The finite selections and positive margins give Borel exhaustions.
Over the stated field one regular evaluation supplies both nonzero determinants.
The multiplication determinants in the field exclude only finitely many additional base points for those two choices and the nonzero transformed entries.
Compactness over the remaining compact sets gives the bounds on all sheets.

The principal invertibility assumption applies simultaneously at each size by finiteness, hence also on the random sets containing the first \(n_0\) sites.
The empty ordinary case has vanishing probability.
On the common sites the inverse Schur complements compress to the same block of \(M^{-1}\).
When \(t_0=t(T_0)\le e^{-\alpha N}\) for fixed \(\alpha>0\), the first inverse term retains norm at least \(t_0^{-1}e^{-2\delta N}\) for each small fixed \(\delta>0\) outside vanishing probability.
The two spread tests can detect different sites since the compressed norm uses the product of the two retained vector norms.
The remaining inverse has norm \(e^{o(N)}\) or less by the second index.
Taking \(2\delta<\alpha\) permits subtraction.
Reversing the roles, then decreasing the exponents, gives (5) even for unbounded normalized losses.

The threshold \(\theta=t_0 e^{\epsilon N/2}\) is positive and at most \(e^{-aN}\) on the specified events.
Its joint law with the inputs and coefficients suffices to choose the deterministic exceptional sites and recording cutoff.
The additional physical space and shifts use the diagonals, and endpoint membership on the reserved rows is determined by their incident edges.
The expected number of large diagonal sites is \(o(N)\) by (D-trunc).
These choices preserve joint independence of the new set and the arrays from the level, and require no exposure of \(T_0\).
The two border frames and the full correction space each have expected dimension \(o(N)\) by their bounds in probability and dimension at most \(qN\).
Summing their expected squared row norms and the membership costs gives two deterministic good rows of vanishing cost.
The first phase conjugation has total expected squared discrepancy \(2N d_N(\sigma)\).
At good positions the truncated copy differences have mass \((2+o(1))/N\), so the weighted first-row median phases tend to one outside \(o(N)\) positions.
Rotating these choices by the first color gives \(p_{i1}=1\) and retains the mean discrepancy bound.

### Conditioning and relative row tests

After revealing the reserved and eliminated edges, freezing the old square, internal pair and excluded entries leaves the original independent laws at \(N-o(N)\) eligible positions.
The internal drift is frozen.
The full correction space can depend on fresh edges, so its frame erasure need only be imposed in the ambient law.
At conditional event mass at least \(c>0\), both closed halves at the conditional median \(t_*\) have mass at least \(c/2\) intersected with the event, including at an atom.
Lifting on the lower half preserves the residual and weakly increases the input norm.
This gives the probability premise of the two-site test before imposing the event.
The upper half retains \(t_*\le t(T)\).
The old second index, offsets, spread and cap implications can be imposed on slowly increasing finite lists while retaining positive mass.
Failure of uniformity at a fixed exponent would give a deterministic sequence violating the two-site test.
Thus its bounds cost only \(e^{o(N)}\) relative to \(t_*\), with no exponential lower cutoff.

Correcting the last equation costs at most twice its residual and leaves the ordinary norms at least inverse polynomial by the opposite frame bound.
Exact extension on \(T\) gives the two original equations with polynomial loss.
In particular \(U_1 z=\tau M_0^{\mathsf T}\bar W'\), and \(B_j^{\mathsf T}S^{\mathsf T}=\tau\sigma_j K_j\) gives the stated probe after multiplication by \(S,\tau\) on the two projections.
Neither identity uses a transpose sign for \(S\).
A basis of the lower projection at inverse cost \(e^{\delta N}\) gives volume at least \(e^{-q\delta N}\).
The extra column then has graph residual at most \(t_* e^{(q+1)\delta N+o(N)}\) on the successful probe test.
A separate upper basis bounds the inverse of \(G\) by perturbation since \((q+2)\delta<b/2\) is available.
Averaging first at fixed \(\delta\) and then decreasing it slowly retains vanishing failure probability.
The median box estimate at success mass \(3/4\) and the bounded stacked left inverse give the site prediction off \(o(n)\) sites.

On the deterministic old restriction \(n=N-2\), scaling inputs by \(\sqrt{N/n}\) and noise coefficients reciprocally preserves the products, strict expansion and truncation hypotheses.
The capped normalization of \(\bar W'\) costs \(e^{o(n)}\) and gives covariance between \(\kappa 1_q\) and \(1_q\) on the retained sites.
Removing one partition cell costs at most \(L_0^2|J|/n<\kappa/2\) for a sufficiently fine fixed partition and cap \(L_0/\sqrt n\).
Both families have fixed parameter dimension, degree at most one and at most a fixed multiple of \(2^n\) choices.
The frozen count applies simultaneously to every positive threshold on the original transpose equations.
At each fixed excess fraction its reciprocal tolerance costs a constant, so a slow choice preserves relative precision.

Each large site block in the first family contributes at least one singular value, giving (6) after bounded right multiplication and enlargement of the exception set.
In the second family the two projections remove both cut and uncut column ranges on that set, even after a sitewise input change.
Off the set only polynomially bounded columns multiply the prediction error.
Thus the test needs no bound on the extended vector on \(T\).
Undoing the projections costs at most \(4q|F|\) in rank.
The second group after multiplication by \(G^{-1}\) has the column phases \(p_{lj}\) up to the error in (6) and exceptional columns.
In the reflected group the drift is \(\tau K_0^{\mathsf T}=K_0\) and the noise coefficients are \(\tau K_j^{\mathsf T}=\sigma_j K_j\).
The simultaneous stacked row test allows the actual diagonal blocks and the random threshold, which still lies below \(e^{-bn/4}\) eventually after subexponential costs.
This proves (7).

### Singular drift and the normalized pair

On good sites the column basis makes \(D_i\) uniformly invertible, and the stacked margin in (6) bounds \(T_i^{-1}\) subexponentially.
Transposition preserves the phases in \(K_jD_i^{\mathsf T}\), so the products \(T_iD_i^{-\mathsf T}\) agree to \(O_*(t_*)\) by applying the same stacked margin to their differences.
After congruence the noise errors are products of small block diagonals with bounded cut inputs up to polynomial factors.
On an entry absent from every noise matrix the residual thus compresses to the claimed diagonal test.
A rank \(o(n)\) approximation at this tolerance leaves at most \(o(n)\) larger diagonal entries, simultaneously over the fixed channel pairs.

A disconnected support graph would map a component of dimension between one and \(q-1\) into itself under every transformed coefficient, violating strict expansion.
On a noise edge both phases differ from the same prescribed phase by \(O_*(t_*)\).
On a drift-only edge subtraction at the reference site cancels \(B'_{hl}\) exactly, leaving the phase difference times a nonzero drift entry and a unit scalar.
The lower margins permit division without losing the relative scale.
The first-color entry fixes one ratio even for a loop, so propagation also covers \(q=1\).
Replacing the site maps by their constants costs rank \(o(n)\) and relative error \(O_*(t_*)\).
The left multiplier is \(D_r^{-1}G^{-1}=(GD_r)^{-1}\).
Restoring the unbounded diagonals and two sites costs at most \(q|T|+4q\) ranks.
The ordinary vector normalization costs a polynomial, giving (8) at tolerance \(\theta\) since \(t_*\le t(T)=t_0 e^{o(N)}\).

For \(H=G_1^{-1}K_0R-K_0\), the exact identity
\[
 D_1R-G_1\widetilde D_1
 =G_1\left(H+\sum_j(1-\sigma_j)d_jK_j\right)
    +\sum_j d_j(K_jR-G_1K_j)
\]
gives error \(O_*(\theta)\) from the rank test on all sites and the shift theorem.
The normalized solution is uniformly near the identity pair.
Bounded inversion gives the scalar multiple \(R_{11}\) with the same error, and the lower bound on \(R\) gives \(|R_{11}|\ge e^{-o(N)}\).
Thus the normalized pair satisfies all equations to relative precision.
Transpose interchange maps each residual to its transpose times a sign by (1) and \(D_1^{\mathsf T}=\tau\widetilde D_1\).
Its proportionality factor tends to one and squares to \(1+O_*(\theta)\), so averaging preserves this precision and yields \(R_*=G_*^{\mathsf T}\) exactly.
The formula for \(C\) uses rational operations only on the small-shift set.

### Records, graph distance and the signed ratio

Under the two gauges the right and transpose residuals rotate by \(\Gamma\) and \(\bar\Gamma\).
In the second one \(G_*^{\mathsf T}\) cancels the inverse transpose in \(C^{\mathsf T}\) exactly.
Only the comparison of the vectors uses the scalar phase and approximate channel identity.
Solving (3) on the right by \(R_*^{-1}\) gives the drift term \(G_*^{-1}(K_0+\sum_j(1-\sigma_j)d_j K_j)\) up to \(O_*(\theta)\).
This verifies the sign in (10) on the polynomially bounded ordinary square.

The unrecorded entry errors cost \(O(N^{13}\theta)\).
Restriction carries the common left range into the listed space and the marked corrections are supported on the endpoint coordinates.
The transpose sign and conjugation invariance give the right projection estimate as well.
Both ranges of the Schur correction lie in the space by Hermitian reflection.
Pulling the hatted cross ranges back gives the original columns and \(\widehat U_O^2\) times their conjugates up to right unitary factors.
The inverse channel change preserves the containing space.
Dividing a discrepancy above \(\theta e^{\delta N}\) by its norm would make both the residual modulo that space and the norm off \(F\) at most \(e^{-\delta N/2}\), violating spread at detection exponent \(\delta/4\).
This proves full vector agreement to \(O_*(\theta)\).

The recorded test uses \(-R_0,-E\) in \(P_0\) and the unrestricted correction \(H_0\).
Freezing edges at the two deletions preserves the remaining trial laws.
Default records reproduce the actual data on trials missing the marked endpoints without conditioning on default values.
The residuals at exponent \(a/2\) exclude \(\tau=1\) and give \(\delta_0\le e^{-aN/8}\) and \(q|I|+h_0\) odd in the skew case.
An empty correction space is compatible with this parity when \(q|I|\) is odd.

On a violation of the relative pairing estimate, the cutoff \(\xi\) uses only the recorded graph and leaves a proper small singular space.
Testing the two graphs at their respective inputs avoids any factor \(\|H_0\|\).
Projection costs \(O_*(\theta)/\xi\) and the polar correction costs \(O(\xi)e^{o(N)}\), both exponentially small since \(\theta/\xi\le e^{-7aN/8}+2e^{-\delta N}\).
The spare direction permits either vertical parity and the large invertible skew block has even size.
The even border would therefore have an exponentially small first singular value, contrary to the recorded exclusion.
Decreasing \(\delta\) slowly proves \(\delta_0=O_*(\theta)\), including zero.

The full polar frame now has error \(O_*(\theta)\) with the already determined parity.
The erased frame bound gives \(J^*J=1+o(1)\) for restriction on \(\mathcal D\).
Its real extension \(J_e\) satisfies \((H_0)_{I,I}\oplus0_{2q}=J_e H_0 J_e^*\).
The change \((x,v)\mapsto(J_e^*x,J_e^{-1}v)\) preserves the form and the vertical dimension at bounded distance cost, and \(d=q|I|+2q\).
The skew shear costs at most a polynomial factor and adding \(E\) costs at most \(\|E\|\).
The graph distance thus meets the signed ratio test with \(d+h_0\) odd.
The ordinary part has polynomial norm and the Schur term factors through \(q|T|\) coordinates.
The two inequalities for \(\rho\) give lower bound \(t_0e^{-o(N)}\) and upper bound \(t_0e^{\epsilon N/2+o(N)}\), proving (2) with positive probability retained.

### Source scope

The new argument uses the fixed project inputs below and direct finite-dimensional and probability estimates.
I found no unresolved source use or missing attribution.
I checked the changed interfaces against the [strict expansion](Yin_R_F0428_v1.md#finding), [drift estimates](Yin_R_F0421_v2.md#finding), [relative comparison](Yin_R_F0422_v3.md#finding), [alignment](Yin_R_F0425_v2.md#finding) and [signed ratio](Yin_R_F0426_v2.md#finding) reviews after the initial inspection.
The earlier monic proofs supply only the indicated local arguments.
For a singular drift, the channel size can be odd.
For the field zero test I used the [checked power-basis presentation](Yin_R_F0427_v1.md#finding) and the multiplication determinant argument.
This review does not repeat the external proof audits underlying the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Relative loss](../../claims/Yin_C_F0421_v3.md#statement) | All hypotheses, quantifiers, sign exclusion and relative estimate on positive subevents. |
| [Finding](#finding) | [Channel choices](../../claims/Yin_C_F0421_v3.md#basis) | Entire argument from the basis choice and normalized rational map through the signed ratio. |
| [Finding](#finding) | [Independent choices](../../claims/Yin_C_F0421_v3.md#preparation) | Two choices of sites, inverse comparison, prior specifications, phases and conditioning. |
| [Finding](#finding) | [Row constraints](../../claims/Yin_C_F0421_v3.md#rows) | Corrected probes, both frozen tests and the simultaneous rank estimates. |
| [Finding](#finding) | [Constant pair](../../claims/Yin_C_F0421_v3.md#connectivity) | Product reduction, graph with drift edges and restoration of the rank test on all sites. |
| [Finding](#finding) | [Alignment](../../claims/Yin_C_F0421_v3.md#alignment) | Shift signs, transpose interchange, residuals, recorded correction and full vector estimate. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_F0421_v3.md#parity) | Adaptive pairing test, vertical parity, return to all ordinary sites and both inequalities. |
| [Finding](#finding) | [Independent Hermitian triangular arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance normalization, heterogeneous laws, (L-off) and (D-trunc). |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Strict expansion, dual noise margins and the phase distance convention. |
| [Finding](#finding) | [Ordinary elimination](../../claims/Yin_C_F0417_v2.md#statement) | Arbitrary drift, eligible site and range conditions, and both extensions used in the proof. |
| [Finding](#finding) | [Ratio for both parities](../../claims/Yin_C_F0422_v2.md#statement) | Signs, rank allowance, polynomial factors and the condition on the sum of dimensions. |
| [Finding](#finding) | [Pair argument](../../claims/Yin_C_F0424_v1.md#pairs) | Endomorphism line for the multiplied tuple, including dimension one. |
| [Finding](#finding) | [Zero test](../../claims/Yin_C_F0423_v1.md#curve) | Finitely many exceptional base points for each nonzero field element. |
| [Finding](#finding) | [Preparation for a random threshold](../../claims/Yin_C_F0421_v2.md#preparation) | Prior lists, exact rotations of residuals and the normalized pair argument. |
| [Finding](#finding) | [Common space and shift theorem](../../claims/Yin_C_F0412_v2.md#statement) | Advance choice from the law, random threshold, arbitrary constant witness and both shift bounds. |
| [Finding](#finding) | [Extra lists](../../claims/Yin_C_F0419_v1.md#statement) | Endpoint membership, pulled-back physical spaces and compatibility with ordinary elimination. |
| [Finding](#finding) | [The inverse comparison](../../claims/Yin_C_F0418_v3.md#intersection) | Compression of both inverses, no nesting and the two-sided probability estimate. |
| [Finding](#finding) | [Ordinary estimates with drift](../../claims/Yin_C_F0417_v2.md#spread) | Visibility, second index, bounded enlargement and restoration at fixed prefixes. |
| [Finding](#finding) | [The preparation for fresh rows](../../claims/Yin_C_F0418_v2.md#preparation) | Trace costs, two deterministic eligible sites and the two phase changes. |
| [Finding](#finding) | [Full correction space](../../claims/Yin_C_F0421_v2.md#ordinary) | Conjugation-invariant space on all ordinary sites, records and the two-sided projection. |
| [Finding](#finding) | [Median phases](../../claims/Yin_C_F0406_v4.md#phase) | Weighted differences, rotated medians and signed mean discrepancy. |
| [Finding](#finding) | [Conditional median argument](../../claims/Yin_C_F0418_v3.md#selection) | Median at positive conditional mass, old data tests and the direction of the comparison. |
| [Finding](#finding) | [Old normalization and probe setting](../../claims/Yin_C_F0417_v2.md#signed) | Normalization, covariance, unrestricted extension and reciprocal rescaling. |
| [Finding](#finding) | [Relative two-site test](../../claims/Yin_C_F0407_v2.md#statement) | Both conclusions with frozen offsets and no positive lower cutoff. |
| [Finding](#finding) | [The ordinary correction](../../claims/Yin_C_F0417_v1.md#adjust) | Residual correction and ordinary norm on either side of the restricted enlargement. |
| [Finding](#finding) | [The relative row argument](../../claims/Yin_C_F0418_v3.md#rows) | Volume comparison, relative costs, polynomial families and both projected ranges. |
| [Finding](#finding) | [Basis selection](../../claims/Yin_C_F0407_v1.md#witnesses) | Separate bases under the weighted direction law at arbitrarily small fixed exponents. |
| [Finding](#finding) | [Frozen constraints with drift](../../claims/Yin_C_F0417_v2.md#frozen) | Simultaneous transpose count with a prescribed erased set and all positive thresholds. |
| [Finding](#finding) | [Stacked row estimate](../../claims/Yin_C_F0414_v2.md#statement) | Deterministic partition, both off-diagonal patterns, arbitrary diagonal blocks and all scales. |
| [Finding](#finding) | [Coordinate comparison](../../claims/Yin_C_F0415_v2.md#coordinates) | Site products, channel congruence and diagonal compression of missing noise entries. |
| [Finding](#finding) | [Connected index argument](../../claims/Yin_C_F0415_v2.md#connectivity) | Comparison on each type of edge, first-color normalization and constant maps. |
| [Finding](#finding) | [Permitted records](../../claims/Yin_C_F0420_v1.md#data) | Default records, revealed data, sparse endpoints and unrestricted error. |
| [Finding](#finding) | [The recorded graph test with drift](../../claims/Yin_C_F0417_v2.md#records) | Trial laws, both transpose exclusions and parity of the full graph modification. |
| [Finding](#finding) | [The tests after deletion](../../claims/Yin_C_F0421_v1.md#extension) | Freezing the deleted sites and retaining spread and trial independence on the rest. |
| [Finding](#finding) | [Relative pairing argument](../../claims/Yin_C_F0421_v2.md#pairing) | Recorded cutoff, relative projection and polar costs and shear. |
| [Finding](#finding) | [Projection and bounded border argument](../../claims/Yin_C_F0420_v1.md#relation) | Distance to the second graph and the lift with bounded auxiliary blocks. |
| [Finding](#finding) | [Extension of a proper space](../../claims/Yin_C_F0420_v1.md#extension) | Proper-space completion with a choice of either vertical parity. |
| [Finding](#finding) | [Real change for the restriction](../../claims/Yin_C_F0418_v2.md#return) | Exact real change for the full correction, bounded distortion and unchanged vertical dimension. |
