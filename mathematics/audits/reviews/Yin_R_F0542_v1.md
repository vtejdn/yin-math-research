---
author: Yin
---

# Independent review of polynomial observations on ordinary sites

## Finding

At 2026-12-26T03:10 UTC an isolated agent for Yin reviewed the entire statement and argument of Yin_C_F0539_v1, as presented at 2026-12-26T03:06 UTC.
The reviewer had no part in development and received the fixed candidate, Task scope and necessary mathematical inputs without proposer discussion or prior review conclusions.
I find the proof complete at its stated fixed widths, degrees and source counts, including both orientations, the minor tests and the area conclusion.
I checked the established inputs at their uses and the changes to the estimates here.
This finding covers neither the full earlier proof chains nor completion of the planar convergence problem.

### Geometry and source check

For any finite packing, the line through each witness has a nonzero leading coefficient in a suitable direction in each block.
Openness and disjointness of the blocks permit one common small nonzero level for all witnesses.
Euler's identity then gives independent differentials even when the original polynomials have repeated factors.
The scaled graph embedding is proper for every positive scale, chosen after the finitely many approximations.
Thus no conditioning bound on the affine map or compactness of its fibers is needed.

With the specified \(d^c\), \(dd^c|z|^2=(i/2)\sum_a dz_a\wedge d\bar z_a\) restricts to the Euclidean Kähler form.
On a regular sphere each of the \(l\) boundary factors contributes \(r^{-2}\) upon passing to the logarithm.
Stokes on compact shells gives a nonnegative difference because the logarithmic Hessian is positive semidefinite.
The tangent density and approximation by smaller regular radii give the asserted lower bound.
I also verified the attribution against the Numdam edition of Dem82, printed pp. 43–44, Definition 1 and Theorem 3, formula (6).
Integration on the closed submanifold gives a closed positive current.
The squared distance extends to the ambient space with plurisubharmonic logarithm and the relevant sublevels are relatively compact.
The source parameter is \(r^2\) and its form \(\beta\) is twice the form above.
The smooth proof stands on its own and the general current proof was outside this review.

At a regular preimage of a coordinate projection, the affine fiber directions in \(\mathbb C^s\) complement the tangent space of the perturbed level set, so the restricted \(u\) equations have invertible differential.
Every finite collection of these solutions persists under the indicated perturbation.
Reducing total degree leaves at most \((D+1)^u\) monomials, and interpolation bounds that collection by the same number.
The squared minors sum to one, so the projected volumes with multiplicity bound the full volume.
The packing balls are disjoint since their centers remain at least \(6\delta\sqrt N\) apart.
The imaginary radius contributes \(\delta^l\) to the upper volume bound, while the lower volume per ball scales as \(\delta^{2l}\) at fixed \(N\).
After cancellation of the powers of \(\sqrt N\) and use of \(v_l^2/v_{2l}\le 2^l\), the Gaussian bound inside the cutoff is \(C_R^N\delta^{N-l}\) with the dimension and degree bounds fixed.
This also works for \(l=0\) by counting and for \(u=0\) by affine injectivity at regular fibers.
The tail and the deficit \(N-l\ge\alpha N\) allow any prescribed exponential rate.
For each Gaussian row the determinant bound selects a complex basis of uniformly bounded inverse norm since \(p\) is fixed.
Conditioning on the complementary independent real coordinates leaves exactly \(N\) standard real coordinates after the affine change, even for singular real covariance.

### Frames and random rows

The exterior recurrence needs only the columns of the correction applied to the frame, representable with arbitrary values on \(T\).
The sources miss the first test interval and can be added to the largest sites in the second range since the cutoff diverges.
The recurrence product is bounded by \(\exp(O(b^2))\), leaving the stated minimum stretch after any allowed erasure.
The trimming index \(\lfloor\theta n\rfloor\) for fixed \(\theta>0\) eventually exceeds the cutoff \(m_n=o(n)\).
Among the further sites at least one has squared norm \(O(1/m_0)\) by the stacked estimate and joint injectivity.
All competing Gram matrices are positive definite, so the determinant ratio for the swap bounds every retained site by this same cap.
The diagonal error squared is then bounded by a fixed multiple of the normalized truncated diagonal sum.

I checked the summability argument for (5) since a conclusion in probability alone would be insufficient.
For covariance divided by \(h\), evaluation at any unit column direction has squared mass \(1/h\).
At a proper leading plane with next eigenvalue at most \(1/(4ph)\), the discarded contribution is at most \(q/(4ph)\), giving the required amplified expansion margin.
For \(p=1\) normalization suffices.
The extra images of the erased inputs are known on the old rows and cost at most \(pg|F|\) dimensions.
With sufficiently small erasure fractions the projection still removes less than half the old row count beyond the leading plane's images.
After truncating old singular directions above three the annihilation identity bounds drift trace by \(9g\) times noise trace.
Thus the linear noise margin and exponential comparison of the fixed-width test survive with the same order of parameter choices.
The separate high singular counts hold eventually also for zero diagonals and pass to every principal compression.
These common events incur no net multiplicity.

The inverse substitution on degree \(D\) costs at most \(\exp(O_D(b^2))\), which leaves the small values in (6) tending to zero.
One coefficient net point works throughout \(S\) by the cap and the product of the roots on a maximizing complex line.
For the sampled cross covariance the mean squared deviation is at most \(s_0 L^2 h/n\), and the size bound holds simultaneously with positive probability.
Fixing the sets and centers before exposing the old principal blocks leaves disjoint independent cross edges.
The factor \(\sqrt n\) cancels the entry variance scale in the covariance, giving \(\sum_j\mathcal A_j Q_J\mathcal A_j^*\) for center covariance \(Q_J\).
After division of the rows by \(\sqrt{s_0}\) both covariance bounds are uniform.
The cap and (L-off) give the row Lindeberg bound outside \(o(n)\) deterministic sites.
For any small fixed per-row coupling error probability \(a\), the chance of too many discards is eventually at most \(2^n a^{\tau n/2}\).

The two leakage erasures and the comparison discards cost at most \(3\tau n\) rows up to rounding.
Even if a row of \(S\) is discarded, its polynomial equation remains on the input side.
Thus \(N-l\ge |S|-p((g+1)|F|+3\tau n+O(1))\ge\eta n/4\).
At \(\epsilon=c_1s_0\) the scaled tube error divided by \(\sqrt N\) is \(O_\tau(c_1\sqrt{s_0})\), and the cross net costs \(O(s_0\log(1/s_0)n)\) in logarithm.
The prescribed exponential rates pay for all four sets and the nets.
The comparison bounds the necessary distance event for each fixed test on the original rows, without conditioning on adaptive erasures or requiring a common coupling for different tests.
Summability therefore applies under arbitrary coupling across sizes.

The restricted orthogonal projection minimizes the residual in operator norm by contraction onto its orthogonal complement.
Lifting the fitted columns and multiplying by \(Z^*\) realizes an allowed correction.
The rank strata and compact parameter minima give measurable failures, so Fubini and dominated convergence give vanishing exceptional area across finitely many sheets.
Conjugating the inputs preserves the exterior test and transposition preserves strict expansion.
The signed minors have disjoint monomials and a unit combination has coefficient norm \(\sqrt{r!}\ge1\), with the exceptional set allowed to vary with the combination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0539_v1.md#statement) | All hypotheses and conclusions, including minors, transpose and area. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0539_v1.md#argument) | Whole argument through the sheet conclusion, including the affine image bound (3). |
| [Finding](#finding) | [Volume](../../claims/Yin_C_F0539_v1.md#volume) | Smoothing, volume bounds, multiplicity, packing and Gaussian rate. |
| [Finding](#finding) | [Gaussian rows](../../claims/Yin_C_F0539_v1.md#gaussian) | Uniform basis selection and conditional change of coordinates. |
| [Finding](#finding) | [Whitening](../../claims/Yin_C_F0539_v1.md#whitening) | One-sided correction, trimming, diagonal error and summability of (5). |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0539_v1.md#cross) | Substitution, sampling, nets, comparison, dimension deficit and union. |
| [Finding](#finding) | [Sheet conclusion](../../claims/Yin_C_F0539_v1.md#area) | Projected residual, measurability and exceptional area. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_F0012_v4.md#contract) | Scope comparison and limitations of the local test. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original-law sufficiency and coupling quantifiers. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off), (D-trunc) and arbitrary support geometry. |
| [Finding](#finding) | [Dem82 overview](../literature/Dem82/readme.md#unaudited-discovery-overview) | Smooth monotonicity attribution and sublevel convention. |
| [Finding](#finding) | [Dem82 scan](../../literature/pdf/Dem82--numdam.pdf) | Numdam edition, cover and title, printed pp. 43–44, standing assumptions, Definition 1 and Theorem 3 (6). |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Dem82 identification only. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Pencil, random site sets and original correction conditions. |
| [Finding](#finding) | [Regular evaluations](../../claims/Yin_C_F0493_v1.md#statement) | Finite extension, strict expansion and active noise assumptions only. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0502_v1.md#ordinary) | Both ranges of (4), shrinking schedule and diagonal control. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Unit combinations and retained mass using only the output range. |
| [Finding](#finding) | [Gram choice](../../claims/Yin_C_F0404_v1.md#choice) | Determinant minimization and site exchange. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Strict expansion and transpose convention. |
| [Finding](#finding) | [Noise margins](../../claims/Yin_C_F0424_v1.md#pairs) | Both joint lower bounds and duality. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0424_v1.md#amplification) | Proper planes with no common right kernel. |
| [Finding](#finding) | [Sheets](../../claims/Yin_C_F0424_v1.md#flag) | Strictness and activity at regular specializations. |
| [Finding](#finding) | [Repeated copies](../../claims/Yin_C_F0404_v1.md#flat) | Normalization, covariance tiers and exponential fixed-cap estimate. |
| [Finding](#finding) | [Erased inputs](../../claims/Yin_C_F0411_v1.md#flat) | Arbitrary extra columns on erased sites with zero additional output space. |
| [Finding](#finding) | [Drift assumptions](../../claims/Yin_C_F0417_v2.md#statement) | Deterministic strictly expanding tuple with active noise and zero-diagonal inputs. |
| [Finding](#finding) | [General drift](../../claims/Yin_C_F0417_v2.md#flat) | Amplified trace margin without an inverse drift. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Uniform scalar bounds and finite channel extension. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0399_v1.md#flat) | Tier meshes, rank budget and drift comparison. |
| [Finding](#finding) | [Row coupling](../../claims/Yin_C_F0399_v1.md#cross) | Lindeberg comparison, singular real covariances and fixed-test probability costs. |
| [Finding](#finding) | [Singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Eventual high singular counts for each zero-diagonal input. |
