---
author: Yin
---

# Independent additive noise with a finite positive logarithmic moment in the limiting singular law

## Finding

At 2026-12-15T22:06 UTC I independently checked the entire [F0460 v1 candidate dated 2026-12-15T22:01 UTC](../../claims/Yin_C_F0460_v1.md#decision-unbounded-candidate) for Yin.
I was a separate Codex reviewer outside proof development.
I formed my findings from the candidate, Task and necessary mathematical arguments before consulting earlier findings on the inputs.
I received no development discussion or proposer defense.

Both the comparison (2) and the conditional transfer (3) follow with the stated quantifiers.
The comparison needs neither a positive power moment of \(\nu\) nor a limit for the singular laws of \(X-zI\).
The transfer takes the almost-everywhere singular comparison and the Brown probability with the specified potential as inputs.
This finding leaves their verification for particular rational evaluations and completion of F0012 outside its scope.

### Splitting and conditional estimates

At each fixed \(C_j\) the bounded integrand is continuous except possibly at a \(\nu\)-null endpoint.
Thus every fixed index eventually qualifies on the same event.
The selected index diverges even if it moves backwards at some sizes.
The discarded rank fraction has limsup at most \(\nu((C_j,\infty))\) for each fixed \(j\).
The split uses spectral projections of \(|B_n|\), hence is Borel even at repeated singular values and preserves joint independence from the active strict uppers at that size.
The two positive log sums add exactly, counting zeros with contribution zero.
Writing \(a_n=J^+(A)/n\), the cutoff test gives \(a_n\to\ell_\nu\), and
\[
       \left|J^+(L)/n-d_n\right|\le |a_n-\ell_\nu|
\]
by contraction of the positive part.

The law for \(A\) has the same weak limit by the rank estimate.
For \(f(s)=\log(1+s)\) its means converge because \(f-\log^+\) is bounded continuous.
Subtracting the means of \(f\wedge t\) proves that the limiting mean excess above \(t\) tends to zero as \(t\to\infty\).
This yields uniform integrability along the path, including at an atom at zero.
The conditional probability estimates themselves need only the two bounds on \(A\) and the rank prerequisites on \(L\).

### Exterior estimates and the choice of sites

For fixed support \(F\), the new output space has dimension at most \(\operatorname{rank}L+M_0n/\log C\).
For the first range, use \(m=\lfloor\theta n\rfloor\) and at least \(m/40\) large coordinates.
After relaxing the coordinate tests the good-row probability is \(O(c+\eta_n/\sqrt\theta)\) at output threshold \(c\sqrt\theta\), where \(\eta_n\to0\) comes from the noise.
The translated outputs are linear in the supported vector and the extra range coordinates.
On \(N\ge\sigma n/2\) reserved exterior rows, the copied test with \(p\) copies costs at most
\(\binom{2N}{\lceil N/3\rceil}p^{-\lceil N/3\rceil}\) per pattern, up to a constant factor.
Take \(p\) large and \(c\) small independently of the fractions.
There are at most \(2(6\theta+\rho_\sigma)n\) real parameters for \(O(pn)\) hyperplanes.
The support and pattern cost therefore fits the exponential gain by taking \(\rho_\sigma\) sufficiently small and then \(\theta\) sufficiently small.
In particular \(\rho_\sigma\) need not be bounded by \(\theta\).

After choosing \(C=C(\sigma)\), exterior input energy at most \(d m\) contributes at most \(O_{\sigma,C}(\sqrt{d\theta})\) per row off \(\sigma n/10\) sites by leakage and the norm bound.
The remaining large outputs give energy of order at least \(\sigma c^2 m\) for small fixed \(d\).
The Gaussian combination at a first crossing still has at least \(m/8\) designated sites of variance at least one in one orientation.
It attains the \(m/40\) count with probability bounded below, and its expected exterior energy is below \(5c_\sigma m\).
The combined translation remains in the enlarged space.
This proves the greedy bound with \(c_\sigma>0\) independent of \(\theta\).
Adding \(L_C U\) to the translation gives exactly the inequality for the original \(Y,\mathcal L\), including the transpose with its own ranges.
A strict violation can be sought in dense coordinates at each finite width using only the reserved edges.

With all rows available, \(l>m\) gives the same probability estimate with \(l/n\) replacing \(\theta\).
At fixed \(\theta\) the vanishing error is uniform in this range.
The support size satisfies \(|F|\le6l\le6\xi_*n\), so small fixed \(\rho_*,\xi_*\) suffice against an exponent of order \(n\).
The resulting \(C_*,c_*\) work independently of \(\sigma,\theta\) for every allowed \(T\).
The full-row construction at a fixed small support fraction can also start at \(T\) once it fits within half the support budget.

The schedule retains \(\operatorname{rank}L\le m\) as well as the two added bounds.
Every fixed step eventually qualifies, giving \(m\to\infty\), \((1+c_\sigma^{-1})m/n\to0\) and the required failure powers.
Only the original ranges enter the force projections.
Their trace cost is at most \(8\lceil\theta^{-1/2}\rceil(|T|+\operatorname{rank}L)=o(n)\).
On vectors supported on any fixed number of surviving force sites each relevant projection eventually has norm at most \(1/2\).
The complementary projection kills the correction and leaves norm at most \(n^2+n+R\) under the separate noise norm test, whose failure probability is at most \((n-1)n^{-4}\).
For varying axes, projecting off the restricted original range kills \(L\) on the whole input.
The exterior inequality bounds the inverse rows by \(\sqrt{n/(cl)}\) and eliminates kernel rows outside fewer than \(l=\lceil |J|/4\rceil\) exceptions.
The norm bound on \(Y\) permits the same polynomial cost and dimension factor three per reduction.

### Spread, restoration and phase

On lifted columns the original exterior output is the residual plus the level times the input.
The recurrence thus costs \(e^{O_R((\log n)^2)}\) through a fixed small trimming fraction, with a bounded cost over the last half by the second range.
In F0456 the dimension condition \(4\delta+\eta+\tau<\gamma\) precedes the drift norm and coordinate thresholds.
One may fit both ranges into this allowance, then choose the trimming fraction within the erasure allowance.
After division by the trimmed norm, removing finitely many force sites costs \(O(1/n)\) in squared mass by the cap.
The remaining mass and cap give a fixed positive fraction of large coordinates.
The unbounded lifted terms enter exactly through \(-(L+L_C)u\), leaving the same vanishing residual.
This gives the one-column tests and the determinant maximizing normalization of two columns.

The same recurrence with residual energy at most \(d e^{-2t}\) for width \(d\) gives the original restoration thresholds.
The extra normalized threshold sum is \(O((1+c_\sigma^{-1})m/n)=o(1)\).
After revealing edges meeting the reserved interval and then \(T\), each reverse restoration tests a projection known before the fresh pairs are sampled.
The fixed drift contributes only translations.
Thus the count ratio \(2^{-\lfloor k/2\rfloor}\) for \(k>\lceil200\log n\rceil\) remains summable even after multiplying by \(n^{10}\) for area.

For F0458 v2, \(\delta<\min(\gamma/30,1/100)\) is available before the norm bound and the cap.
The new \(L+L_C\) therefore fits the rank allowance with a fixed \(C\).
The two lifts, residuals and minimizing phases are unchanged.
The bad set uses only \(A_C\), fixed phases and constants, so outside disks failing the quarter-area test the good fraction outside that set is at least \(3/4-(\log n)^{-60}\).
The deterministic point selection still retains at least half the alleged failure mass.
All conditional laws here concern one size before imposing success events.
If no positive rank fraction gave the required uniform failure bound, one could select increasing violating sizes with rank fraction tending to zero, also sending \(t/(n\log n)\) to zero for the isolated test.
This contradicts the deterministic sequence estimates.
Summing failures intersected with the eventual prerequisites therefore works for arbitrary cross-size couplings.

### Logarithms, recovered directions and endpoints

The zero-diagonal half-power bound gives uniform integrability of \(\log(1+s)\) for the noise.
For the sum the two positions \(2i-1,2i\) in decreasing order each cost at most the sum of the corresponding input logarithms at \(i\).
Restrictions decrease singular values, and a bounded level shift adds at most \(\log(1+R)\) per position.
Thus every \(o(n)\) leading list costs \(o(n)\) uniformly, including for the three error blocks in the bordered determinant.
Estimate (7) of F0398 v2 gives \(J^+(M)\le J^+(L)+O_R(n)\) and an \(o(n)\) error in the sum of the top \(k=|T|+\operatorname{rank}L\) positive logs of \(S=P-K\) compared with \(-K\).
Interlacing controls the remaining positive tail by that of \(P\).
Monicity bounds the disk \(L^2\) norm of \(\log^-|\det M|\) by \(O_R(n)\).
The compression of \(M^{-1}\) then bounds the norm of the sum of the ordinary negative logs by \(o(n\log n)\), enough for the exceptional area and the later integrated errors.

On the unit circle the bordered error costs \(o(n)\) in at most \(2k\) directions.
The Schur complement is still \(-K_{I,J}\), and the coefficient maximum includes the leading coefficient of \(\det H\), even for empty \(T\).
The degree and log binomial costs remain \(o(n)\).
Consequently the scalar from the coefficients lies between zero and \(d_n+o(1)\).
The \(O_R(n)\) logarithm sum for \(P\) bounds all but at most half its singular values by a pathwise constant.
Since \(k+(\log n)^6=o(n)\), the bottom values needed for the mesh are bounded after the rank change.
The subharmonic upper bound and the disk \(L^1\) norm of \(n^{-1}\log|\det M|\) are \(o(\log n)\), as required for rounding.

The selection of \(T,V_0\) fixes \(H,K\) before the interior marks are tested.
Star changes affect only the noise entries, preserving the bordered minor identities and the original increments in both orientations.
The central sample supplies the singular gap, and the alternative-row argument uses the unchanged deleted block and the two required upper bounds on the alternatives.
The second-direction argument uses the verified column estimates and the same lifting and exception reduction.
For the isolated direction the residuals of the response columns and inverse columns have the same support bounds.
The scaled lifts contradict the exclusion just checked when the marked ratios yield vanishing energy and agreement with the minimizing phases off \(o(n)\) sites.
Thus the fixed list of \(n^{1/100+o(1)}\) tests still permits summation.
For the two projected measurements \(K\) retains its presentation of size \(k\) and \(\|P\|\le n^3\) eventually.
Beyond the prescribed first-direction tolerance the integrated errors are \(o(n)\) by the negative log estimate and monotonicity at \(h+1\).
The area comparison, centered kernel bound and uniform integrability of the clipped approximation therefore give the same disk \(L^1\) comparison up to a scalar.

For the lower endpoint put \(s_i=s_i(Z+A)\).
On each annulus the extra average is bounded for every \(D>0\) by
\[
   \log(1+D/r)+n^{-1}\sum_{s_i>D}\log(1+s_i).
\]
First choose \(D\) by uniform integrability and then \(r\) large.
The circular mean of each root term is at least the log radius, so the common scalar has nonnegative liminf.
Projection to \([0,d_n]\) costs \(o(1)\), also when \(d_n=0\).
Restriction from integer disks gives (2) on one event.

### Transfer and source scope

Deleting \(L\) preserves weak singular limits by rank.
Upper clips followed by monotone convergence bound the limiting positive log integrals uniformly almost everywhere on each disk.
The negative integrals equal the positive ones minus \(U\) there, hence are integrable by the assumed potential identity and the centered kernel bound.
Integer clips therefore recover \(U\) in disk \(L^1\) after the fixed-clip limit.
Testing against \(\Delta\varphi\) for smooth compactly supported \(\varphi\) kills every scalar and gives convergence against \(2\pi\varphi\) of the root measures with multiplicities.
The limit has mass one, so compact cutoffs give tightness and weak convergence.

The centered kernels are continuous into each disk \(L^p\), uniformly bounded and vanishing at infinity.
Their integrals converge on the weak convergence event and have deterministically bounded norms, giving all positive finite moments of the centered errors.
Subtracting \(r_n\) from \(U_n\) adds the limiting log moment to the centered empirical kernel.
On the unit disk, comparison with (2) after removing the clips gives \(\pi\operatorname{dist}(r_n,[0,d_n])\to0\).
On any positive-radius disk both triangle inequalities compare the ordinary error with \(|r_n|\) times the area to power \(1/p\), up to the centered error.
This proves each equivalence, including moment orders below one by subadditivity of those powers.
Bounded continuous tests give convergence of the mean measures.

I found no unresolved source or attribution issue.
I checked the prior findings on [spread](Yin_R_F0460_v1.md#finding), [sites](Yin_R_F0461_v1.md#finding), [phase exclusion](Yin_R_F0462_v2.md#finding), [scalar comparison](Yin_R_F0463_v1.md#finding), [powers and kernels](Yin_R_F0397_v1.md#power-tests) and [perturbations](Yin_R_F0402_v2.md#finding) at their unchanged interfaces.
I used the recorded checks of [BCH24 v2, (4.8)–(4.10) and Lemma 4.1](../literature/BCH24/Yin_U001.md#section-by-section-verification) for the row arguments and [Den09 v1, Section 1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) for the one-variable circular mean including boundary roots.
The [affiliated logarithm convention](../literature/HS07/Yin_U001.md#affiliated-logarithms) agrees with the hypothesis on \(x\).
The transfer explicitly assumes the Brown potential identity.
I did not re-audit the underlying external proofs or the complete earlier project chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0460_v1.md#statement) | All hypotheses, couplings, excess, radii and order of limits in (1)–(2). |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_F0460_v1.md#proof) | Full argument beginning with measurable truncation, vanishing rank and convergence of log means. |
| [Finding](#finding) | [Brown conclusions](../../claims/Yin_C_F0460_v1.md#transfer) | Additional hypotheses, weak convergence, interval, all stated norms, moments and equivalences. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0460_v1.md#sites) | Both exterior ranges, scheduling, projections, axes, spread and conditional restoration. |
| [Finding](#finding) | [Logs and levels](../../claims/Yin_C_F0460_v1.md#logs) | Logarithm tails, bordered coefficients, mesh, recovered directions, conditional phase test, measurements and endpoints. |
| [Finding](#finding) | [Brown transfer](../../claims/Yin_C_F0460_v1.md#brown) | Removing clips, Laplacian, mass, centered kernels and scalar criterion. |
| [Finding](#finding) | [Noise](../../claims/Yin_C_F0456_v1.md#statement) | Active zero-diagonal inputs, joint independence, fixed data and orientations. |
| [Finding](#finding) | [Clipped comparison](../../claims/Yin_C_F0459_v1.md#statement) | Normalization, clipping at zero and scope of the earlier bounded-part argument. |
| [Finding](#finding) | [F0012](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated rational evaluations as motivation only. |
| [Finding](#finding) | [Sites](../../claims/Yin_C_F0457_v1.md#statement) | All three conclusions including the extra integrated-tail hypothesis. |
| [Finding](#finding) | [Exterior](../../claims/Yin_C_F0457_v1.md#proof) | Scalar tests, translated range, arbitrary widths, Gaussian combination and simultaneous supports. |
| [Finding](#finding) | [Schedule](../../claims/Yin_C_F0457_v1.md#schedule) | Shrinking fractions, exposure, force projections and noise norm test. |
| [Finding](#finding) | [Variable axes](../../claims/Yin_C_F0457_v1.md#axes) | Restricted original range, inverse and kernel rows, dimension and error growth. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0457_v1.md#normalization) | Lift, trimming recurrence, column tests, restored rows and uniform conditional estimates. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0456_v1.md#proof) | Dimension and erasure choices before drift bound, exact range error and cap. |
| [Finding](#finding) | [Ordinary logs](../../claims/Yin_C_F0459_v1.md#proof) | Formulas (3)–(5) with logarithmic uniform integrability, including the bordered polynomials. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0398_v2.md#proof) | Estimate (7) on all and on sublinear numbers of singular directions. |
| [Finding](#finding) | [Mesh](../../claims/Yin_C_F0459_v1.md#mesh) | Subharmonic estimates, conditional pivots, star changes and recovery from the second loss. |
| [Finding](#finding) | [Isolated loss](../../claims/Yin_C_F0459_v1.md#isolated) | Fixed bad levels, conditional point selection, marks, forces, scaled lifts and summability. |
| [Finding](#finding) | [Phase exclusion](../../claims/Yin_C_F0458_v2.md#proof) | Dimension before truncation, frozen bad set and both low-rank terms with arbitrary lifted entries. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_F0459_v1.md#variation) | Polynomial norm, unchanged rational presentation, dimensions, area and integrated errors. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_F0459_v1.md#interval) | Norm upgrade, common constants, annular estimate and interval clipping. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Boundedness, continuity and convergence for arbitrary probabilities with finite positive log moment. |
| [Finding](#finding) | [Input powers](../../claims/Yin_C_F0393_v1.md#paths) | Half power for the noise alone under arbitrary size coupling. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0456_v1.md#rectangle) | Translated copied rows and choice of dimension independently of coordinate thresholds. |
| [Finding](#finding) | [Row bounds](../../claims/Yin_C_F0398_v1.md#proof) | Equations (6)–(7) on independent sublists with translations. |
| [Finding](#finding) | [Last rectangle](../../claims/Yin_C_F0458_v2.md#test) | Dimension and residual after truncating the bounded part for the phase test alone. |
| [Finding](#finding) | [Circular means](../literature/Den09/Yin_U001.md#mahler-measure) | One-dimensional formula applied to each scaled linear factor. |
