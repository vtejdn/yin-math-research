---
author: Yin
---

# Independent review of the first singular logarithm and Brown convergence for Wigner sums

<a id="finding"></a>
## Independent finding

At 2026-12-15T20:52 UTC I reviewed the statement and complete proof of the [F0446 v1 candidate of 2026-12-15T20:49 UTC](../../claims/Yin_C_F0446_v1.md#decision-affine-candidate) for Yin.
I worked in a separate Codex context outside proof development.
I formed my initial findings from the candidate, the relevant Task scope, the mathematical inputs and the applicable rules before comparing the earlier reviews of those inputs.
I received no development dialogue or proposer defenses.

The proof establishes both limits in (2), almost-sure weak convergence of the empirical probabilities, weak convergence of their means and both equivalences for the unshifted potentials under (1).
The common event is for each fixed choice of coefficients and coupling.
The proof allows arbitrary pseudovariances and needs the stated truncated logarithm condition on the combined diagonal.
It gives no necessity claim for that condition, no general polynomial result and no completion finding for F0012.

### Product law and selection

Deleting inactive colors preserves the independent array hypotheses of F0436 and F0444.
The disk test converts failure in the given coupling to a sequence of Borel tests of individual matrices with deterministic centers and uniform coordinate thresholds.
The representation of F0441 preserves those probabilities separately at every size.
In particular it requires no change to the coupling in the almost-sure hypothesis.

The eligible graph and weights are fixed before the eligible marks are drawn.
Conditional on the data revealed through any one stage, the next set of edges to expose is known, so exposing them preserves the product law on the rest.
The choices of \(T,Z\) in F0439 use only the indicated diagonals and edges touching \(A,T\), respectively.
Thus \(V_0\), its induced graph and the diagonal normalizer \(L\) are fixed at the last stage.
All success tests, including the visibility conclusions and marked cuts, may still involve the unexposed marks.
Their intersection with \(\mathcal A_n\) has mass at least \(n^{-6}-O(e^{-cn})>n^{-8}\) for fixed parameters.
Averaging gives a revealed history with at least this latter probability in its remaining product law.
The finite counts, designated subsets and coordinate comparisons in both applications are Borel.

The exponent \(t_0\) in F0437 depends only on \(a\).
For fixed \(s\), F0445 allows \(m_0,\lambda,\rho\) to precede \(m,k,r_*,B_*\) and the polynomial bounds.
The loss in forming \(V_0\) is at most \(|A|+(1+4r_*)|T|\), so the two fractions can be fixed in the prescribed order even for the resulting large \(r_*\).
The disk lies inside the radius \(R+1\) used in F0439.
The norm test there already holds at every successful corner.

F0442 allows designations depending on the entire configuration and gives a fixed row and fixed choices with common exterior probability at least \(n^{-B_*}\).
The two differences on each axis have equal positive sizes at most \(k\), with disjoint unions across axes.
Their union with \(j\) thus uses at most \(r_*\) sites in \(V_0\).
Both increments change sign together on removal, and the minimum modulus of an active coefficient is positive.
Hence all required edge weights and the norms of the column increments have inverse-polynomial lower bounds.
Every corner has a designation from \(j\), so \(j\) is regular there.
The eligible cut bound persists on \(V_0\setminus\{j\}\) at the same threshold \(\lambda n\).
The response and basis estimates hold at the base throughout the disk, including the weaker lower singular test with factor \(1/K\).
F0445 bounds the mass of successful cubes with at least \(sn\) usable sites at the base by \(n^{-(B_*+1)}\) in that same exterior law.
Subtracting leaves positive mass without conditioning the exterior estimate on any success.
Uniformity holds along any sequence of selected histories and cubes, as required for this contradiction argument.

At each corner the central adjugate entry divided by \(L\) is \(d=\det Y/L=c y_j w_j+O(e^{-an})\), with the scalar \(c\) of F0444.
Thus \(e^{-o(n)}\le |d|\le e^{o(n)}\).
The order \(n-2\) exterior bound controls every entry of \(\operatorname{adj}(Y)/L\), giving \(\|H\|\le e^{o(n)}\).
Dividing the normalized central adjugate column and row by \(d\) gives (3) with the ordinary transpose.
In particular all four coordinate lower bounds needed to form the ratio at a regular partner hold at that corner.

### From ordinary pairs to actual marks

If \(\omega n^2\) pairs are large, fewer than \(\omega n/2\) rows of degree at least \(\omega n/2\) would give a total below \(\omega n^2\).
Removing irregular sites leaves the stated \(\omega n/3\) bounds.
At least \(0.3\omega n\) such rows remain in \(V_0\), so the marked cut to \(V_0\) supplies at least \(0.3^2\omega(1-\rho')b_n n>(\omega/40)b_n n\) designations.
For the chosen row each regular large partner yields \(|H_{ii}|\ge e^{-t_0 n/2-o(n)}>e^{-t_0 n}\) by the principal cofactor formula.
These partners alone exceed \(sn\) for \(s=\omega/10\).
Taking a decreasing sequence of fixed \(\omega\)'s in successive ranges loses at most \(n^{-6}\) at each size.
The square-root threshold on partner counts then omits only \(o(n)\) rows, uniformly on \(\mathcal F'_n\).

For fixed \(\gamma\) the second selection loses at most \(6\gamma b_n n/40\) ordered marks incident to the complement of \(G\cap V_0\).
The retained designations impose both the discrepancy and the correct corner membership for every occupied half \(J_p^d\).
There is no assumption that a small fraction of all ordered pairs contains few marks.
In the deletion test for \(l\in G(x)\) the deleted pair is \((l,i)\), keeping \(j\).
The ratio to \(\det Y\) is bounded by \(e^{-t_0 n/2+o(n)}\) off \(o(n)\) partners for each such \(l\).
This bound and the Schur bound \(e^{-an+o(n)}\) both suffice at \(t=\min(t_0/4,a/2)\).
At the base, fewer than \(10^{-5}n\) usable sites and \(o(n)\) irregular sites fit the enlarged second exception allowance.
The tests on \(-c_p\) and separately on coordinate vectors in each group leave more than \(0.9n\) visible sites even after dropping \(j\).

I checked the change of exceptional fractions through the proof of F0440.
At most \(12n\) alignment failures exclude at most 600 directions at threshold \(0.02n\).
For three remaining directions the common set has size at least \(n-1-(10^{-3}+0.06+8\epsilon)n>0.92n\) eventually.
For each changed position the three relevant corners cost at most \(3\epsilon n+1\) further sites.
For a unit vector \(\lambda\) annihilating the two triples at that position, the coefficients of the resulting combination include \(\sum_b\lambda_b,\lambda_2,\lambda_3\).
Their norm is bounded below uniformly because these three values recover \(\lambda\) by a fixed linear map.
The visibility set of the normalized combination intersects the retained sites.
Hence the diagonal estimate and the comparison of opposite entries continue to hold.
Intersecting within one group costs at most \(r_*(3\epsilon n+1)=0.003n+r_*\), leaving more than \(0.9n\) sites for the final coordinate-column test.
Only the smaller exception allowance from hypothesis 3 is multiplied by \(r_*\).
Thus the cancellation holds on a nonempty \(J_p^0\) with both signs reversed on removal.
There \(g_l^0/f_l^0=R_l/R_j+O(e^{-an+o(n)})\), and dividing by \(d_{jl}\) bounds the discrepancy by \(n^{O(1)}e^{-tn/2}+e^{-an+o(n)}<\gamma\), a contradiction.

### Phase, cap and limits

The energy and its chosen minimizer use the original laws and are deterministic before sample selection.
For each fixed step the one discrepancy exception and finitely many exponential failures cost less than \(n^{-4}-n^{-6}\) eventually.
Including the annulus exclusion whenever its deterministic energy hypothesis holds is therefore legitimate.
Successive steps produce a sequence to which F0441 applies for every fixed rational cut fraction, with a vanishing exceptional fraction of ordered marks.
The median of the ratio moduli and its reciprocal are subexponential because both unit vectors are regular on a common majority of sites.
The resulting energy tends to zero, so the exclusion eventually holds at every selected size.

F0443 permits choosing the deletion fraction before the cap.
If the original capped norm is \(b_{\rm cap}\), removing \(o(n)\) additional sites costs at most \(o(n)K_{k_1}^2 b_{\rm cap}^2/n=o(b_{\rm cap}^2)\) in squared mass.
Thus \(b/b_{\rm cap}\to1\) even if \(b_{\rm cap}\to0\), and the doubled cap and deletion budget suffice.
Both residuals after rescaling are bounded by \(e^{-an+o(n)}\).
The phase error on \(I\) is at most \(\max_{i\in I}|\mu_n R_i-q_i^{(n)}|\) since \(\|y_I/b\|=1\).
The unrestricted coordinates outside \(I\) cause no further condition in F0443.
This contradicts its simultaneous exclusion at the nonzero center.

Subtracting the vanishing first loss from F0436 (3) gives precisely the determinant limit with offset \(d_n\).
Integer radii and integer higher powers suffice by restriction to finite area.
The distributional Laplacian divided by \(2\pi\) removes the offset and counts roots with multiplicities by \(\Delta\log|z-\lambda|=2\pi\delta_\lambda\).
The limiting potential gives the Brown probability in the same normalization.
Local \(L^1\) convergence gives convergence against every compactly supported smooth test on that path, and mass one of the limit gives tightness by smooth cutoffs.
Bounded continuous tests then also converge in expectation.
For a disk \(D\) of positive finite area, the unshifted error norm differs from \(|D|^{1/p}d_n\) by at most the shifted error norm.
This proves both directions almost surely and in probability by disk exhaustion, with no integrability requirement on \(d_n\).
A fixed scalar term translates the planar argument.

### Sources and limits of review

I found no missing substantive source or attribution for the new deductions.
I checked all direct inputs at the interfaces below and compared the independent findings for their unchanged proofs.
I used the deterministic Laplacian argument of F0418 only.
I did not repeat the audits of the underlying publications or the entire chains behind the input Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0446_v1.md#statement) | All hypotheses, coupling, common event, limits, offset criteria and translation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0446_v1.md#proof) | Entire proof beginning with the disk, exposure, parameter order, cube and cofactors. |
| [Finding](#finding) | [Ordinary pairs](../../claims/Yin_C_F0446_v1.md#pairs) | Large partners, marked cut, usability, uniform thinning and exceptional rows. |
| [Finding](#finding) | [Actual marks](../../claims/Yin_C_F0446_v1.md#marked) | Incidence, second selection, modified fractions, corner tests, signs and cancellation. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_F0446_v1.md#phase) | Deterministic minimizer, simultaneous selection, relative cap and both residuals. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0446_v1.md#limits) | All local powers, probability mass, weak and mean convergence and unshifted criteria. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within sizes, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar affine scope under the extra combined logarithm condition only. |
| [Finding](#finding) | [Disk test](../../claims/Yin_C_F0444_v1.md#statement) | Single-size failure events, uniform rates, exclusion, coordinates and cap. |
| [Finding](#finding) | [Row classes](../../claims/Yin_C_F0437_v1.md#statement) | Exponent independent of cube dimension and both usability tests. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Preserved laws, independent marks, weights, cuts, incidence and energy. |
| [Finding](#finding) | [Exterior probability](../../claims/Yin_C_F0445_v1.md#statement) | Both applications with frozen choices, common hypotheses and original product law. |
| [Finding](#finding) | [Reserved sets](../../claims/Yin_C_F0439_v1.md#statement) | Exposed edges, fraction choices and simultaneous estimates subject to the norm test. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_F0442_v1.md#statement) | Adaptive designations, fixed central choices, support differences and common exterior mass. |
| [Finding](#finding) | [Responses](../../claims/Yin_C_F0439_v1.md#response) | Disjoint column increments, individual coordinate columns and loss of the central site. |
| [Finding](#finding) | [Basis](../../claims/Yin_C_F0439_v1.md#basis) | Simultaneous normalization and the weaker lower singular hypothesis for F0445. |
| [Finding](#finding) | [Cofactors](../../claims/Yin_C_F0445_v1.md#proof) | Central row and column ratios at every corner, inverse and common minor. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_F0440_v1.md#statement) | All four hypotheses, modified second fraction and removed marks. |
| [Finding](#finding) | [Three directions](../../claims/Yin_C_F0440_v1.md#minor) | Exceptional counts, three-corner restriction and visibility of the combination. |
| [Finding](#finding) | [Opposite ends](../../claims/Yin_C_F0440_v1.md#change) | Intersection within one group, response comparison and signs. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_F0443_v1.md#statement) | Deterministic phase, deletion fraction before cap, energy condition and unrestricted discarded coordinates. |
| [Finding](#finding) | [Ratios](../../claims/Yin_C_F0441_v1.md#ratios) | Pathwise transfer on the subsequence and median normalization. |
| [Finding](#finding) | [Singular tail](../../claims/Yin_C_F0436_v1.md#statement) | Matching model, offset, first loss and simultaneous convergence in (3). |
| [Finding](#finding) | [Planar transfer](../../claims/Yin_C_F0418_v1.md#two) | Deterministic distributional Laplacian and full mass argument only. |
| [Finding](#finding) | [Disk review](Yin_R_F0448_v1.md#finding) | Uniform failure tests and subsequence. |
| [Finding](#finding) | [Row review](Yin_R_F0441_v1.md#finding) | Usability thresholds and uniformity. |
| [Finding](#finding) | [Mark review](Yin_R_F0445_v1.md#finding) | Representation, graph bounds and phase recovery. |
| [Finding](#finding) | [Exterior review](Yin_R_F0449_v1.md#finding) | Product-law probability, parameter order and central ratios. |
| [Finding](#finding) | [Visibility review](Yin_R_F0443_v1.md#finding) | Exposure, simultaneous estimates and normalizations. |
| [Finding](#finding) | [Cube review](Yin_R_F0446_v1.md#finding) | Common exterior event and designated positions. |
| [Finding](#finding) | [Cancellation review](Yin_R_F0444_v1.md#finding) | Unchanged algebra and visibility argument, with new exception counts checked above. |
| [Finding](#finding) | [Annulus review](Yin_R_F0447_v1.md#finding) | Fixed phase sequence and simultaneous exclusion. |
| [Finding](#finding) | [Tail review](Yin_R_F0440_v1.md#finding) | Modified potential and common event. |
| [Finding](#finding) | [Transfer review](Yin_R_F0422_v1.md#finding) | Deterministic measure transfer only. |
