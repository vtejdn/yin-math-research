---
author: Yin
---

# Independent review of the cutoff at \(r-2\) for separated blocks

## Finding

At 2026-12-26T07:59 UTC I independently checked the full statement and argument of [Yin_C_F0568_v1](../../claims/Yin_C_F0568_v1.md#statement) as fixed in the [candidate decision](../../claims/Yin_C_F0568_v1.md#decision-index-candidate) of 2026-12-26T07:55 UTC.
I was the isolated reviewing agent for Yin and had no role in developing the proof.
I received the fixed candidate, the scope of its mathematical inputs, the applicable rules and the review assignment.
I read the cited mathematics at the interfaces below without development discussions, author defenses or prior review findings.

**Verdict.** The proof establishes (1) with both extra inclusions and the stated affine consequences.
I found no gap requiring repair or further verification for this Claim.
I checked the uses and adaptations of the fixed input results, taking their established conclusions as inputs.
This finding covers neither a fresh audit of their entire dependency chains nor completion of the planar Task.
In particular one projected logarithm remains at separated rank three.

### Rectangular responses and common scales

On the kernel of \(F\), each argument splits as \(z+JW\) with \(Y(z)=0\) and \(Y(JW)=W\).
In the polarization of \(\Delta\) the cross term then gives \(WU(z)\), and the section alone gives \(WU(JW)\).
The two mixed row terms in (2) detect the two summands of the linear map separately, so the latter polynomial controls each column of \(U(JW)\) with a fixed inverse bound.
The disjoint sections still recover the diagonal coefficients lost on Boolean reduction, since the polarization vanishes on the common kernel.
These checks justify the two column bounds before the unequal scalings.

After normalization the linear test gives \(U'(z)\operatorname{adj}L(z)D=O_*(\lambda)\).
Multiplication on the left by \(\operatorname{adj}(WU'(z))W\) costs only a polynomial in the test bound for bounded \(W\).
The tested upper left entry of \(L\) gives the needed lower bound on \(\|\operatorname{adj}L(z)D\|\) proportional to \(|\det D|\).
This controls the quadratic determinant term even for unbounded \(a/c\).
The quadratic pairing and fourth-degree determinant tests thus apply to the same order-two matrix \(DW\mathcal T(W)\).
The nondegenerate orthogonal line gives the square root bound, and (2) recovers \(\mathcal T\) after removing \(D\).
The cubic difference under projection onto \(\ker F\) factors through the \(2r\) entries of \(F\) with quadratic multipliers.
The remaining adjugate is linear in the order-two remainder, as required for the quotient estimate.

For each retained pair of rows and columns the determinant pairing identities are scalar consequences of differences of that minor.
Using maximum-volume bases before restriction gives bounded coordinates for all pairs even if some restrictions lose rank.
Interpolating the union of the scalar factors with common weights reproduces each pairing, including the pairing against the interpolated coefficient itself used to estimate its determinant.
The resulting completion has common first row and first column across the pairs.
Both unions of deletions have sizes bounded in terms of \(r\) alone, and the first deletion and linear map can be fixed before any comparison.
The sections onto a pair are obtained by extending the prescribed values by zeros.

For the right estimate \(T H_j(ST)=H_j(S)\) cancels the column addition and the row additions preserve the first row.
The phase has unit modulus, and the transposed operations give the same base data with the two scales exchanged.
Taking a maximizing row for \(c_i\) bounds every right rate by \(\min(b,\sqrt{a\epsilon b/c})\) by monotonicity in \(b_j\).
Taking a maximizing column for \(b_j\) bounds every left rate by \(\min(c,\sqrt{a\epsilon c/b})\).
Their product is at most \(a\epsilon\) with the common base tolerance.
The product space for each pair is contained in the full product space, so passage to the latter can only decrease the distance.

### Exterior heights and the two choices of precision

At a good specified point (5) gives a gap only at the boundary of the first \(r-1\) directions, which suffices for the leading exterior term.
Its designated coordinate contains the two determinants of the frames, each of modulus at least \(e^{-b^3}\), while the relative operator norm of the remainder is at most \(s_{r-1}/s_r\).
The full deletion estimate at \(r\) bounds the products at both indices \(r-1,r\) up to \(e^{O_r(b^4)}\), since it uses the positive inverse factors.
This gives \(u\ge-O_r(w)\).
After grouping the axes, the large entry at every retained corner compares the one-border heights.
Maximizing \(v_{r-2}^x\) then bounds every two-border minor on the enlarged disk, since \(t+u=v_r-v_{r-2}\).
The central permutations preserve the two exterior force tests when the central input and output bases are permuted accordingly.
At a sampled good parameter each remaining base entry \(\nu_{ij}\) after elimination has modulus at most \(e^{-t+g_0+O_r(w)}\) by dividing its scaled minor by the scaled pivot.
Thus \(\epsilon=e^{-t+10g_0}<a\) works before any mixed comparison costs enter the medians.

I checked the counts for the \(r^2\) affine forms in the cubic test and the \(2r^2\) forms in the mixed comparison.
Sufficient axis counts are \(6r^2+3\) for separating one cubic, \(10r^2\) for the entry list and \(4\binom{r}{2}^2+16r^2\) for the minor list.
The stated choices cover these counts, two disjoint sections after losing one axis, and \(2r^2\) directions in the kernel of the common map.
The force bound gives minimum stretch at least \(n^{-6}\) for the unscaled lists by testing the disjoint positive forces and the zero-coordinate central identity.
The diagonal polynomial tests therefore apply after orthonormalization.
For each parameter, the bases, restrictions and directions can all be chosen on the individual members before pairing them.
Products of the mixed tests have bounded rank by expansion in the two finite lists, with the discrete choices separated.

The two medians use only the base rates and their product, so the capped thresholds satisfy \(m_R+m_L\ge t-o(n)\) even for arbitrarily large \(t\).
The two packet selections apply to the same exterior event with failure probabilities smaller in sum than its retained probability.
The second deletion removes at most the allowed fraction for all columns together.
A conditional average of at least \(0.4\) gives more than \(1/4\) of the subsets with conditional mass at least \(1/10\).
The covering argument thus permits one common list for the alternatives at each mark.
After the finite loss over lists, the marked test still uses a single direction at each center in its orientation.
Each alternative can have its own set of parameters because annulus transfer precedes subtraction.
Only the original cubic observations, multiplied by \(e^u d_*^2\) and tested with \(A(d_*F_i)\), undergo that transfer.
Their degrees are \(O(n)\) and the sampled smallness absorbs the mixed costs by choosing \(\xi\) after fixing all dimensions.

### Recovery and the final cutoff

The zero coefficients give the stated \(Z_j\).
The central rows \(2,\ldots,r\) together form the scalar \(e^u d_*^2 S_{11}(e_0)\) times the identity, so one submean bound suffices for the minimum stretch.
The central residuals are precisely the scaled minors, with row one zero.
This gives \(\|LZ\|\le e^{-t+O_r(w)}\), which suffices at both capped thresholds.
The marked families and the ordinary recovery inequality cost \(O_r(n^{14/100})\) dimensions per orientation per disk in addition to the common axes.
Taking the sum over columns preserves the estimates on the intersection of their good sets.

Let \(\Pi\) project onto the leading \(r-1\) right directions.
The unprojected error \(s_r^{-1}\|LZ\|\) is small enough by (5) for \(\Pi Z\) to retain minimum stretch \(e^{-g_0}/2\) or larger.
For the sharper estimate one has
\[
 P(I-\Pi)Z=\left(\sum_{i\ge r}s_i^{-1}P y_i\tilde y_i^{\mathsf T}\right)LZ .
\]
The one-sided estimate at \(r\), those through \(h\) and the orthogonal tail give \(e^{-t+\alpha n+o(n)}\) for this error.
Lifting through \(\Pi Z\) now gives the claimed right bound, including the trivial range \(m_R\le4\alpha n\).
The same calculation with the reversed weights gives the left bound.
Their product has slack in the disk test.
Off (5) the initial estimates alone give \(\ell_{r-1}-2\ell_r+2\alpha n\le102\alpha n+O(w)\) in the logarithmic bound for the paired summand.

The specified-point probability is summable after the grid count and integration.
The annulus averaging bound controls the disks lost to the joint tests, and the extra dimensions summed over disks are \(o(n)\).
Discarding \(r-2\) rank-one summands thus bounds the decreasing singular value at \(r-1\).
The principal change within one and bounded channel factors preserve its vanishing normalized positive logarithm in area.
The transpose space is conjugated on return to the input restriction.
The measurable minimization retains the preceding statistics with their original weights and adds the new one with weight \(1/n\).
Monotonicity carries the estimate to every allowed enlargement, and the centered exponential estimates apply by Hölder to \((J_{r-1}-J_{r-2})/n\).
The area limit fixes the centering and gives the asserted local powers on all sheets.

In the affine sum the rank-one and separated rank-two terms can be absorbed into the scalar terms.
The remaining centered errors use the single-size choices on the indicated events, giving sufficiency by summability in every coupling and necessity by independence across sizes.
Normalized Gaussian noise replaces each pseudovariance by its multiple \(1/(1+t_n^2)\), preserving the positive separation bound by the stated convex combination.
The Taylor criterion uses the summably accurate deterministic perturbations for weak convergence, with no simultaneous event over all noise sequences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0568_v1.md#statement) | Entire comparison, hypotheses, quantifiers and affine uses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0568_v1.md#argument) | Whole proof from the rectangular variant through the affine conclusion. |
| [Finding](#finding) | [Common completion](../../claims/Yin_C_F0568_v1.md#simultaneous) | All pairs around the pivot and both rates. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_F0568_v1.md#disk) | Gaps, grouping, exponents and bordered minors. |
| [Finding](#finding) | [Members](../../claims/Yin_C_F0568_v1.md#members) | Common restrictions, mixed comparisons and parameter sets. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0568_v1.md#recovery) | Simultaneous columns, residuals and leading planes. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_F0568_v1.md#area) | Area, singular index, norms, selections and applications. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope and remaining loss only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, truncations and cross-size coupling. |
| [Finding](#finding) | [Space conventions](../../claims/Yin_C_F0509_v1.md#statement) | Definitions of the omitted axes, exterior data and prescribed minor term. |
| [Finding](#finding) | [Strict conventions](../../claims/Yin_C_F0540_v1.md#statement) | Allowed spaces, rank and normalization. |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0540_v1.md#ordinary) | Principal change, singular bases and estimates above rank. |
| [Finding](#finding) | [Exterior grid](../../claims/Yin_C_F0540_v1.md#columns) | Good fraction and adjacent height errors through \(h\). |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0561_v1.md#statement) | Both signs, active colors, frames and exceptional area. |
| [Finding](#finding) | [Prior cutoff](../../claims/Yin_C_F0542_v1.md#statement) | Both extra inclusions and comparison at \(r-1\). |
| [Finding](#finding) | [Prior selection](../../claims/Yin_C_F0542_v1.md#area) | Retention of the two-sided statistic at \(r\). |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0510_v1.md#statement) | Centering, exact and projective events, summability and Taylor comparison. |
| [Finding](#finding) | [Rank two](../../claims/Yin_C_F0566_v1.md#statement) | Separated scalar comparison. |
| [Finding](#finding) | [Rank one](../../claims/Yin_C_F0560_v1.md#statement) | Scalar comparison without separation. |
| [Finding](#finding) | [Order-two estimate](../../claims/Yin_C_F0565_v1.md#statement) | Tests, entry comparisons and quotient. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0565_v1.md#argument) | Pairing identities and common scalar weights. |
| [Finding](#finding) | [Extension](../../claims/Yin_C_F0565_v1.md#extension) | Extrapolation and the two deletion counts. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_F0565_v1.md#scales) | Separate maxima and product control. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_F0565_v1.md#control) | Diagonal coefficients and control on the kernel. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0565_v1.md#normalization) | Three test arguments and the orthogonal line. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0565_v1.md#polarization) | Section expansion and unequal scales. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_F0565_v1.md#quotient) | Cubic reduction and transpose. |
| [Finding](#finding) | [Full exponent](../../claims/Yin_C_F0562_v1.md#statement) | Initial one-sided estimates at \(r\). |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0566_v1.md#argument) | Disk qualifications, Borel spaces and relative areas. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_F0502_v1.md#statement) | Ordinary corrections and the tail beyond \(h\). |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0566_v1.md#primary) | Member tests, exposure, grouping and scaling. |
| [Finding](#finding) | [Separate observations](../../claims/Yin_C_F0539_v1.md#statement) | Leading exterior coordinates and polynomial directions. |
| [Finding](#finding) | [Deletion conventions](../../claims/Yin_C_F0563_v1.md#statement) | Definition of the deleted coordinates and allowed principal change. |
| [Finding](#finding) | [Full deletion](../../claims/Yin_C_F0563_v2.md#statement) | Principal minor and positive inverse product at \(r\). |
| [Finding](#finding) | [Direction](../../claims/Yin_C_F0566_v1.md#directions) | One homogeneous detector for all cubics. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_F0566_v1.md#choices) | Axis counts, source counts, menus and mark fractions. |
| [Finding](#finding) | [Corner comparison](../../claims/Yin_C_F0564_v1.md#statement) | Entry and minor lists and their dimensions. |
| [Finding](#finding) | [Paired changes](../../claims/Yin_C_F0564_v1.md#ordered) | Bounded rank and the two-star polynomial difference. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_F0566_v1.md#parameters) | Two medians and capped thresholds. |
| [Finding](#finding) | [Mixed tests](../../claims/Yin_C_F0566_v1.md#mixed) | Simultaneous comparisons and right inverses. |
| [Finding](#finding) | [Packet rule](../../claims/Yin_C_F0566_v1.md#packets) | Positive parameter mass and common member. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0566_v1.md#transfer) | Restricting the two alternatives to one list. |
| [Finding](#finding) | [Cubic observations](../../claims/Yin_C_F0566_v1.md#recovery) | Scaling, submean bounds and observed coefficients. |
| [Finding](#finding) | [Annuli](../../claims/Yin_C_F0492_v1.md#statement) | Sampling and uniform transfer at degree \(O(n)\). |
| [Finding](#finding) | [Force and recovery](../../claims/Yin_C_F0523_v1.md#statement) | Both orientations, source sites and dimension costs. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0522_v1.md#statement) | Observation exponents, uniform directions and family sizes. |
| [Finding](#finding) | [Integration](../../claims/Yin_C_F0566_v1.md#area) | Specified points, annulus overlap and countable exhaustion. |
| [Finding](#finding) | [Projection transfer](../../claims/Yin_C_F0540_v1.md#projection) | Principal approximation and two channel changes. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0540_v1.md#measurable) | Single-size Borel minimization. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0508_v1.md#statement) | Degree conventions, scalar replacement and consecutive sums. |
| [Finding](#finding) | [Norm upgrade](../../claims/Yin_C_F0506_v1.md#limit) | Passage from area to finite local powers. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_F0566_v1.md#assembly) | Persistence of separation under input noise. |
